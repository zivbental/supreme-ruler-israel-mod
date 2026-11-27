param(
    [string]$GameDir = "C:\Program Files (x86)\Steam\steamapps\common\Supreme Ruler 2030"
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$ManifestPath = Join-Path $RepoRoot ".deployed_manifest.json"
$BackupDir = Join-Path $RepoRoot ".vanilla_backup"

if (-not (Test-Path $ManifestPath)) {
    Write-Host "No .deployed_manifest.json found; nothing to undeploy."
    exit 0
}

$manifest = Get-Content $ManifestPath -Raw | ConvertFrom-Json
if ($manifest.gameDir) { $GameDir = $manifest.gameDir }

$removed = 0
$restored = 0
try {
    foreach ($rel in $manifest.files) {
        $dst = Join-Path $GameDir $rel
        if (Test-Path $dst) {
            Remove-Item -Path $dst -Force
            $removed++
        }
    }
    if ($manifest.frontendOverrides) {
        foreach ($rel in $manifest.frontendOverrides) {
            $bkp = Join-Path $BackupDir $rel
            $dst = Join-Path $GameDir $rel
            if (Test-Path $bkp) {
                $dstParent = Split-Path -Parent $dst
                if (-not (Test-Path $dstParent)) {
                    New-Item -ItemType Directory -Path $dstParent -Force | Out-Null
                }
                Copy-Item -Path $bkp -Destination $dst -Force
                $restored++
                Write-Host "RESTORED VANILLA: $rel" -ForegroundColor Cyan
            }
        }
    }
    foreach ($cacheFile in @("Cache\Israel1948.SAV", "Cache\.SAV")) {
        $cp = Join-Path $GameDir $cacheFile
        if (Test-Path $cp) {
            Remove-Item -Path $cp -Force
            $removed++
        }
    }
    foreach ($dirRel in @(
        "Sandbox\Israel 1948\Localize\LOCALEN",
        "Sandbox\Israel 1948\Localize",
        "Sandbox\Israel 1948",
        "Maps\ORBATS\ORBATS48",
        "Graphics\Skin4",
        "Graphics\Skin4c",
        "Localize\LOCALEN\Graphics\Skin4"
    )) {
        $d = Join-Path $GameDir $dirRel
        if ((Test-Path $d) -and ((Get-ChildItem $d -Force).Count -eq 0)) {
            Remove-Item -Path $d -Force
        }
    }
    Remove-Item -Path $ManifestPath -Force
    Write-Host "UNDEPLOYED: Removed $removed mod files and restored $restored vanilla front-end files cleanly in '$GameDir'." -ForegroundColor Green
}
catch [System.UnauthorizedAccessException] {
    Write-Host "PERMISSION REQUIRED: Run this in an Administrator PowerShell window:" -ForegroundColor Yellow
    Write-Host "  powershell -ExecutionPolicy Bypass -File `"$PSCommandPath`""
    exit 2
}
