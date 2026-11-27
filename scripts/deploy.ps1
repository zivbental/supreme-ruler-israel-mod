param(
    [switch]$VerifyOnly,
    [string]$GameDir = "C:\Program Files (x86)\Steam\steamapps\common\Supreme Ruler 2030"
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$DistDir = Join-Path $RepoRoot "dist"
$ManifestPath = Join-Path $RepoRoot ".deployed_manifest.json"

if (-not (Test-Path $DistDir)) {
    throw "dist/ folder not found. Run 'python tools/build_mod.py' first."
}
if (-not (Test-Path $GameDir)) {
    throw "Supreme Ruler 2030 directory not found at: $GameDir"
}

$ExistingOwned = New-Object 'System.Collections.Generic.HashSet[string]' ([System.StringComparer]::OrdinalIgnoreCase)
if (Test-Path $ManifestPath) {
    $prev = Get-Content $ManifestPath -Raw | ConvertFrom-Json
    foreach ($f in $prev.files) { [void]$ExistingOwned.Add($f) }
}

$DistFiles = Get-ChildItem -Path $DistDir -Recurse -File
$RelFiles = @()
$Collisions = @()

foreach ($f in $DistFiles) {
    $rel = $f.FullName.Substring($DistDir.Length).TrimStart('\', '/')
    $RelFiles += $rel
    $dst = Join-Path $GameDir $rel
    if ((Test-Path $dst) -and (-not $ExistingOwned.Contains($rel))) {
        $Collisions += $rel
    }
}

if ($Collisions.Count -gt 0) {
    Write-Host "ERROR: Refusing to overwrite existing non-mod files:" -ForegroundColor Red
    $Collisions | ForEach-Object { Write-Host "  - $_" -ForegroundColor Red }
    exit 1
}

if ($VerifyOnly) {
    Write-Host "VERIFY OK: $($RelFiles.Count) mod files ready, 0 vanilla collisions." -ForegroundColor Green
    $deployedPresent = ($RelFiles | Where-Object { Test-Path (Join-Path $GameDir $_) }).Count
    Write-Host "Currently deployed in GameDir: $deployedPresent / $($RelFiles.Count)"
    exit 0
}

try {
    $CachedDataChanged = $false
    foreach ($rel in $RelFiles) {
        $src = Join-Path $DistDir $rel
        $dst = Join-Path $GameDir $rel
        $dstParent = Split-Path -Parent $dst
        if (-not (Test-Path $dstParent)) {
            New-Item -ItemType Directory -Path $dstParent -Force | Out-Null
        }
        $needsCopy = $true
        if (Test-Path $dst) {
            $srcHash = (Get-FileHash -Path $src -Algorithm SHA256).Hash
            $dstHash = (Get-FileHash -Path $dst -Algorithm SHA256).Hash
            if ($srcHash -eq $dstHash) {
                $needsCopy = $false
            }
        }
        if ($needsCopy) {
            Copy-Item -Path $src -Destination $dst -Force
            if ($rel.StartsWith("Maps\", [System.StringComparison]::OrdinalIgnoreCase) -or
                $rel.Equals("Sandbox\Israel 1948\Israel1948.csv", [System.StringComparison]::OrdinalIgnoreCase)) {
                $CachedDataChanged = $true
            }
        }
    }

    $CacheDir = Join-Path $GameDir "Cache"
    $NamelessSav = Join-Path $CacheDir ".SAV"
    $TargetSav = Join-Path $CacheDir "Israel1948.SAV"
    if ((Test-Path $NamelessSav) -and (-not $CachedDataChanged) -and (-not (Test-Path $TargetSav)) -and ((Get-Item $NamelessSav).Length -gt 1000000)) {
        Move-Item -Path $NamelessSav -Destination $TargetSav -Force
        Write-Host "MIGRATED CACHE: Renamed valid Cache\.SAV to Cache\Israel1948.SAV." -ForegroundColor Cyan
    }
    if (Test-Path $NamelessSav) {
        Remove-Item -Path $NamelessSav -Force
        Write-Host "CLEANED UP: Removed orphaned Cache\.SAV." -ForegroundColor Yellow
    }
    if ($CachedDataChanged -and (Test-Path $TargetSav)) {
        Remove-Item -Path $TargetSav -Force
        Write-Host "INVALIDATED CACHE: Removed stale Cache\Israel1948.SAV (will recache once on next launch)." -ForegroundColor Yellow
    }
    elseif ((-not $CachedDataChanged) -and (Test-Path $TargetSav)) {
        (Get-Item $TargetSav).LastWriteTime = Get-Date
    }

    $manifest = [ordered]@{
        gameDir = $GameDir
        deployedAt = (Get-Date).ToString("o")
        files = $RelFiles
    }
    $manifest | ConvertTo-Json -Depth 3 | Set-Content -Path $ManifestPath -Encoding UTF8
    Write-Host "DEPLOYED SUCCESSFULLY: $($RelFiles.Count) files synced to '$GameDir' (0 vanilla files overwritten)." -ForegroundColor Green
}
catch [System.UnauthorizedAccessException] {
    Write-Host "PERMISSION REQUIRED: Windows denied write access to '$GameDir'." -ForegroundColor Yellow
    Write-Host "Run this single command in an Administrator PowerShell window:" -ForegroundColor Cyan
    Write-Host "  powershell -ExecutionPolicy Bypass -File `"$PSCommandPath`""
    exit 2
}
