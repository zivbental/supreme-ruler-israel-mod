"""Local HTTP server & backend API for the Israel 1948 DLC Studio & Launcher."""

from __future__ import annotations

import argparse
import http.server
import json
import mimetypes
import os
import pathlib
import subprocess
import sys
import urllib.parse
import webbrowser
from typing import Any, Dict

WORKSPACE_ROOT = pathlib.Path(__file__).resolve().parents[1]
STUDIO_DIR = WORKSPACE_ROOT / "studio"
sys.path.insert(0, str(WORKSPACE_ROOT / "tools"))
sys.path.insert(0, str(WORKSPACE_ROOT / "src"))

from dlc_graphics import EVENT_ART_SPECS, LEADER_PORTRAIT_SPECS  # noqa: E402
from events_1948_2025 import CUSTOM_NEWS  # noqa: E402
from leaders_and_oob import CUSTOM_LEADERS  # noqa: E402
from mod_config import THEMES, VANILLA_BACKUP_DIR, load_mod_config, save_mod_config  # noqa: E402
from schema_inspector import DIST_DIR, SR2030_DIR  # noqa: E402
from techs_israel import ISRAELI_TECHS  # noqa: E402
from units_israel import ISRAELI_UNITS  # noqa: E402

MANIFEST_PATH = WORKSPACE_ROOT / ".deployed_manifest.json"
CATEGORY_NAMES = {
    1: "Ground, Armor, AD & Naval",
    2: "Aerospace, Drones & Missiles",
    3: "Mossad, Shabak & Unit 8200",
    4: "Industry, Gas, Water & Quantum",
    5: "Bio, Agritech & Trauma Med",
    6: "Civic, Reserves & Coalitions",
}


def _collect_status() -> Dict[str, Any]:
    cfg = load_mod_config()
    dist_files = [p for p in DIST_DIR.rglob("*") if p.is_file()] if DIST_DIR.exists() else []
    deployed_files = []
    frontend_overrides = []
    deployed_at = None
    if MANIFEST_PATH.exists():
        try:
            m = json.loads(MANIFEST_PATH.read_text(encoding="utf-8-sig"))
            deployed_files = m.get("files", [])
            frontend_overrides = m.get("frontendOverrides", [])
            deployed_at = m.get("deployedAt")
        except (OSError, json.JSONDecodeError):
            pass
    vanilla_backups = [p for p in VANILLA_BACKUP_DIR.rglob("*") if p.is_file()] if VANILLA_BACKUP_DIR.exists() else []
    sav_path = SR2030_DIR / "Cache/Israel1948.SAV"
    exe_candidates = sorted(SR2030_DIR.glob("SupremeRuler*.exe"))
    return {
        "config": cfg,
        "themes": THEMES,
        "distBuilt": len(dist_files) > 0,
        "distFileCount": len(dist_files),
        "deployedCount": len(deployed_files) + len(frontend_overrides),
        "frontendOverridesActive": len(frontend_overrides),
        "vanillaBackupCount": len(vanilla_backups),
        "deployedAt": deployed_at,
        "cacheExists": sav_path.exists(),
        "cacheSizeMB": round(sav_path.stat().st_size / (1024 * 1024), 2) if sav_path.exists() else 0.0,
        "gameExe": str(exe_candidates[0]) if exe_candidates else "",
        "counts": {
            "units": len(ISRAELI_UNITS),
            "israeliUnits": sum(1 for u in ISRAELI_UNITS if u.regions == "I"),
            "regionalUnits": sum(1 for u in ISRAELI_UNITS if u.regions != "I"),
            "techs": len(ISRAELI_TECHS),
            "israeliTechs": sum(1 for t in ISRAELI_TECHS if t.regavail == 501),
            "regionalTechs": sum(1 for t in ISRAELI_TECHS if t.regavail != 501),
            "events": len(CUSTOM_NEWS),
            "leaders": len(CUSTOM_LEADERS),
            "artworks": len(EVENT_ART_SPECS),
            "portraits": len(LEADER_PORTRAIT_SPECS),
        },
    }


def _collect_codex() -> Dict[str, Any]:
    units = []
    for u in ISRAELI_UNITS:
        flags = [
            lbl
            for lbl, val in (
                ("ECM", u.ecm),
                ("Airdrop", u.airdrop),
                ("AirTanker", u.air_tanker),
                ("AirRefuel", u.air_refuel),
                ("Amphib", u.amphibious),
                ("Bridge", u.bridge_build),
                ("Engineer", u.engineering),
                ("Standoff", u.standoff),
                ("GuidedMis", u.guided_mis),
                ("StratNuke", u.strat_nuke),
            )
            if val == 1
        ]
        units.append({
            "id": u.unit_id,
            "name": u.name,
            "year": 1900 + u.year_avail,
            "side": "Israel" if u.regions == "I" else "Regional",
            "regions": u.regions,
            "tech1": u.tech1,
            "flags": flags,
            "abm": (u.spot1_override is not None or u.low_air_override is not None or u.mid_air_override is not None or u.high_air_override is not None),
            "description": u.description,
        })

    techs = [
        {
            "id": t.tech_id,
            "title": t.title,
            "category": CATEGORY_NAMES.get(t.category, f"Cat {t.category}"),
            "year": 1900 + t.tech_level,
            "side": "Israel" if t.regavail == 501 else f"Region {t.regavail}",
            "effects": [f"Eff {eid} ({val:+g})" for eid, val in t.effects],
            "description": t.description,
        }
        for t in ISRAELI_TECHS
    ]

    events = [
        {
            "id": n.news_id,
            "headline": n.headline,
            "status": n.status_line,
            "body": n.body,
            "picNum": n.pic_num,
            "kind": (
                "Objective" if n.news_type == 8 and n.btn2_code == 0
                else ("Decision / Covert Op" if n.news_type == 8 else "Historical Event")
            ),
        }
        for n in CUSTOM_NEWS
    ]

    leaders = [
        {
            "id": pid,
            "name": f"{first} {last}",
            "title": title,
            "party": party,
            "region": reg,
            "portraitFile": f"pic{pic}.png",
        }
        for pid, first, last, title, party, _g, _r, pic, _pol, _by, reg in CUSTOM_LEADERS
    ]
    return {"units": units, "techs": techs, "events": events, "leaders": leaders}


def _run_action(cmd: str) -> Dict[str, Any]:
    if cmd == "build":
        proc = subprocess.run([sys.executable, "tools/build_mod.py"], cwd=WORKSPACE_ROOT, capture_output=True, text=True)
        return {"ok": proc.returncode == 0, "exitCode": proc.returncode, "output": (proc.stdout + "\n" + proc.stderr).strip()}
    if cmd == "validate":
        proc = subprocess.run([sys.executable, "tools/validate_mod.py"], cwd=WORKSPACE_ROOT, capture_output=True, text=True)
        return {"ok": proc.returncode == 0, "exitCode": proc.returncode, "output": (proc.stdout + "\n" + proc.stderr).strip()}
    if cmd == "deploy":
        proc = subprocess.run(
            ["powershell", "-ExecutionPolicy", "Bypass", "-File", "scripts/deploy.ps1"],
            cwd=WORKSPACE_ROOT, capture_output=True, text=True,
        )
        return {"ok": proc.returncode == 0, "exitCode": proc.returncode, "output": (proc.stdout + "\n" + proc.stderr).strip()}
    if cmd == "undeploy":
        proc = subprocess.run(
            ["powershell", "-ExecutionPolicy", "Bypass", "-File", "scripts/undeploy.ps1"],
            cwd=WORKSPACE_ROOT, capture_output=True, text=True,
        )
        return {"ok": proc.returncode == 0, "exitCode": proc.returncode, "output": (proc.stdout + "\n" + proc.stderr).strip()}
    if cmd == "clear-cache":
        sav = SR2030_DIR / "Cache/Israel1948.SAV"
        if sav.exists():
            sav.unlink()
            return {"ok": True, "exitCode": 0, "output": f"Removed {sav}"}
        return {"ok": True, "exitCode": 0, "output": "Cache/Israel1948.SAV already clean."}
    if cmd == "launch-game":
        exes = sorted(SR2030_DIR.glob("SupremeRuler*.exe"))
        if not exes:
            return {"ok": False, "exitCode": 1, "output": f"No SupremeRuler*.exe found in {SR2030_DIR}"}
        os.startfile(str(exes[0]))  # type: ignore[attr-defined]
        return {"ok": True, "exitCode": 0, "output": f"Launched {exes[0]}"}
    return {"ok": False, "exitCode": 400, "output": f"Unknown action: {cmd}"}


class StudioHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        return

    def _send_json(self, data: Any, status: int = 200) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _send_file(self, path: pathlib.Path, content_type: str | None = None) -> None:
        if not path.exists() or not path.is_file():
            self.send_error(404, "Not Found")
            return
        data = path.read_bytes()
        ctype = content_type or mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        if path in ("/", "/index.html"):
            self._send_file(STUDIO_DIR / "index.html", "text/html; charset=utf-8")
            return
        if path == "/api/config":
            self._send_json({"config": load_mod_config(), "themes": THEMES})
            return
        if path == "/api/status":
            self._send_json(_collect_status())
            return
        if path == "/api/codex":
            self._send_json(_collect_codex())
            return
        if path.startswith("/api/gallery/"):
            parts = path.split("/")
            if len(parts) == 5:
                kind, fname = parts[3], pathlib.Path(parts[4]).name
                folder_map = {
                    "splash": DIST_DIR / "Graphics/Splash",
                    "imagery": DIST_DIR / "Graphics/Imagery",
                    "people": DIST_DIR / "Graphics/People",
                    "skin": DIST_DIR / "Graphics/Skin4",
                    "menu": DIST_DIR / "Graphics",
                    "loading": DIST_DIR / "Graphics/Loading",
                }
                allowed_files = {
                    "menu": {"Menu.png", "BKGND.png"},
                    "loading": {"LOADT1.png"},
                }
                base = folder_map.get(kind)
                if base is not None:
                    if kind in allowed_files and fname not in allowed_files[kind]:
                        self.send_error(404, "Not Found")
                        return
                    self._send_file(base / fname)
                    return
        self.send_error(404, "Not Found")

    def do_POST(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        length = int(self.headers.get("Content-Length", "0") or 0)
        raw = self.rfile.read(length) if length > 0 else b"{}"
        if path == "/api/config":
            try:
                updates = json.loads(raw.decode("utf-8"))
                new_cfg = save_mod_config(updates)
                self._send_json({"ok": True, "config": new_cfg})
            except Exception as exc:
                self._send_json({"ok": False, "error": str(exc)}, status=400)
            return
        if path.startswith("/api/action/"):
            cmd = path.split("/")[-1]
            res = _run_action(cmd)
            self._send_json(res, status=200 if res["ok"] else 500)
            return
        self.send_error(404, "Not Found")


def main() -> None:
    ap = argparse.ArgumentParser(description="Israel 1948 DLC Studio Server")
    ap.add_argument("--port", type=int, default=8748)
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", args.port), StudioHandler)
    url = f"http://127.0.0.1:{args.port}/"
    print(f"Israel 1948 DLC Studio listening on {url}")
    if not args.no_browser:
        webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


if __name__ == "__main__":
    main()
