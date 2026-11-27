"""Strict validation suite for the built Israel 1948 Supreme Ruler 2030 mod."""

from __future__ import annotations

import json
import pathlib
import re
import sys

from PIL import Image

WORKSPACE_ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WORKSPACE_ROOT / "tools"))
sys.path.insert(0, str(WORKSPACE_ROOT / "src"))

from mod_config import FRONTEND_OVERRIDE_FILES, load_mod_config  # noqa: E402
from schema_inspector import (  # noqa: E402
    DIST_DIR,
    SR2030_DIR,
    load_valid_mesh_picnums,
    load_valid_people_picnums,
    load_vanilla_newsitems,
    load_vanilla_pplx,
    load_vanilla_ttrx,
    load_vanilla_unit_templates,
    parse_csv_row,
)

MANIFEST_PATH = WORKSPACE_ROOT / ".deployed_manifest.json"


def _iter_section_rows(path: pathlib.Path, section: str, strip_comment: bool = False):
    in_sec = False
    for idx, ln in enumerate(path.read_text(encoding="cp1252").splitlines(), start=1):
        s = ln.strip()
        if not in_sec:
            if s.startswith(section):
                in_sec = True
            continue
        if not s or s.startswith("//"):
            continue
        if s.startswith("&&"):
            break
        code = ln.split("//")[0] if strip_comment else ln
        yield idx, ln, [c.strip() for c in parse_csv_row(code)]


def main() -> int:
    errors: list[str] = []

    if not DIST_DIR.exists():
        print("ERROR: dist/ does not exist. Run python tools/build_mod.py first.")
        return 1

    cfg = load_mod_config()
    frontend_enabled = bool(cfg.get("frontend_override", True))
    allowed_frontend = {p.replace("/", "\\").lower() for p in FRONTEND_OVERRIDE_FILES}

    deployed_rel: set[str] = set()
    if MANIFEST_PATH.exists():
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8-sig"))
        deployed_rel = {
            p.replace("/", "\\").lower()
            for p in (data.get("files", []) + data.get("frontendOverrides", []))
        }

    # 1. Non-destructive check + cp1252/CRLF check across all dist files
    dist_files = [p for p in DIST_DIR.rglob("*") if p.is_file()]
    for p in dist_files:
        rel = str(p.relative_to(DIST_DIR))
        rel_l = rel.replace("/", "\\").lower()
        vanilla_target = SR2030_DIR / rel
        if vanilla_target.exists() and rel_l not in deployed_rel and not (frontend_enabled and rel_l in allowed_frontend):
            errors.append(f"Vanilla collision detected: {rel} already exists in SR2030")
        if p.suffix.lower() in {".scenario", ".csv", ".cvp", ".regionincl", ".oof", ".oob", ".unit", ".ttrx", ".pplx", ".newsitems", ".wmdata"}:
            raw = p.read_bytes()
            if b"\n" in raw and b"\r\n" not in raw:
                errors.append(f"Missing CRLF line endings: {rel}")
            try:
                raw.decode("cp1252")
            except UnicodeDecodeError as exc:
                errors.append(f"Invalid cp1252 byte in {rel}: {exc}")

    # 2. Load vanilla baselines
    v_units = load_vanilla_unit_templates()
    v_ttrx = load_vanilla_ttrx()
    v_pplx = load_vanilla_pplx()
    v_news = load_vanilla_newsitems()
    v_meshes = load_valid_mesh_picnums()
    v_people_pics = load_valid_people_picnums() | {
        int(m.group(1))
        for f in (DIST_DIR / "Graphics/People").glob("pic*.png")
        if (m := re.match(r"pic(\d+)\.png", f.name, re.I))
    }
    v_imagery_pics = {
        int(m.group(1))
        for f in (SR2030_DIR / "Graphics/Imagery").glob("w*.jpg")
        if (m := re.match(r"w(\d+)\.jpg", f.name, re.I))
    } | {
        int(m.group(1))
        for f in (DIST_DIR / "Graphics/Imagery").glob("w*.jpg")
        if (m := re.match(r"w(\d+)\.jpg", f.name, re.I))
    }

    # 3. Validate Israel1948.TTRX
    c_techs: set[int] = set()
    c_tech_cats: set[int] = set()
    c_tech_effects: set[int] = set()
    isr_techs = 0
    adv_techs = 0
    for lno, raw_ln, cols in _iter_section_rows(DIST_DIR / "Maps/DATA/Israel1948.TTRX", "&&TTR", strip_comment=True):
        if len(cols) != 33:
            errors.append(f"Israel1948.TTRX:{lno} expected 33 cols, got {len(cols)}")
            continue
        tid = int(cols[0])
        if tid in v_ttrx or tid in c_techs or tid >= 32767:
            errors.append(f"Israel1948.TTRX:{lno} invalid/colliding TechID {tid}")
        c_techs.add(tid)
        if cols[1].isdigit():
            c_tech_cats.add(int(cols[1]))
        for ecol in (6, 7, 8, 9):
            if cols[ecol].isdigit():
                c_tech_effects.add(int(cols[ecol]))
        if cols[30] == "501":
            isr_techs += 1
        elif cols[30]:
            adv_techs += 1

    if c_tech_cats != {1, 2, 3, 4, 5, 6}:
        errors.append(f"Israel1948.TTRX expected all 6 categories {{1..6}}, got {sorted(c_tech_cats)}")
    if isr_techs == 0 or adv_techs == 0:
        errors.append(f"Israel1948.TTRX expected both Israeli and regional techs (got {isr_techs} ISR, {adv_techs} REG)")
    for req_eff, eff_lbl in ((6, "Counter-Intel"), (7, "Intel Efficiency"), (209, "Cyber Attack")):
        if req_eff not in c_tech_effects:
            errors.append(f"Israel1948.TTRX missing required espionage/cyber Effect {req_eff} ({eff_lbl})")

    all_techs = set(v_ttrx.keys()) | c_techs
    for lno, raw_ln, cols in _iter_section_rows(DIST_DIR / "Maps/DATA/Israel1948.TTRX", "&&TTR", strip_comment=True):
        for idx in (4, 5):
            if cols[idx] and int(cols[idx]) not in all_techs:
                errors.append(f"Israel1948.TTRX:{lno} unknown prereq {cols[idx]}")

    # 4. Validate Israel1948.UNIT
    c_units: set[int] = set()
    isr_units = 0
    adv_units = 0
    intel_facilities_seen: set[int] = set()
    abm_facilities_seen: set[int] = set()
    intercept_missiles_seen: set[int] = set()
    special_flag_cols = (65, 69, 70, 71, 72, 75, 78, 79, 80, 82, 100, 103)
    for lno, _, cols in _iter_section_rows(DIST_DIR / "Maps/DATA/Israel1948.UNIT", "&&UNITS"):
        if len(cols) != 155:
            errors.append(f"Israel1948.UNIT:{lno} expected 155 cols, got {len(cols)}")
            continue
        uid = int(cols[0])
        if uid in v_units or uid in c_units or uid >= 32767:
            errors.append(f"Israel1948.UNIT:{lno} invalid/colliding UnitID {uid}")
        c_units.add(uid)
        if uid in (21905, 21906, 21907):
            intel_facilities_seen.add(uid)
            if cols[2] != "21" or cols[113] != "4":
                errors.append(f"Israel1948.UNIT:{lno} intel facility {uid} expected ClassNum=21, uSpecialty=4 (got {cols[2]}, {cols[113]})")
        if uid in (21908, 21909, 21910, 21911):
            abm_facilities_seen.add(uid)
            if cols[2] != "21":
                errors.append(f"Israel1948.UNIT:{lno} ABM facility {uid} expected ClassNum=21 (got {cols[2]})")
            if uid == 21908 and cols[21] != "225":
                errors.append(f"Israel1948.UNIT:{lno} Green Pine radar {uid} expected SpotType1=225 (got {cols[21]})")
            if uid in (21909, 21910, 21911) and (not cols[51] or cols[51] == "0"):
                errors.append(f"Israel1948.UNIT:{lno} ABM dome {uid} expected non-zero AirAttRange (got {cols[51]})")
        if uid in (9001, 8851, 8852, 8853):
            intercept_missiles_seen.add(uid)
            if cols[2] != "8" or cols[55] != "1":
                errors.append(f"Israel1948.UNIT:{lno} interceptable missile {uid} expected ClassNum=8, MISSILEUnit=1 (got {cols[2]}, {cols[55]})")
        if cols[12] == "I":
            isr_units += 1
        else:
            adv_units += 1
        if not cols[3].isdigit() or int(cols[3]) not in v_meshes:
            errors.append(f"Israel1948.UNIT:{lno} invalid PicNum mesh {cols[3]}")
        for tid_col in (23, 24):
            if cols[tid_col] and int(cols[tid_col]) not in all_techs:
                errors.append(f"Israel1948.UNIT:{lno} unknown tech {cols[tid_col]}")
        for fcol in special_flag_cols:
            if cols[fcol] not in ("", "0", "1"):
                errors.append(f"Israel1948.UNIT:{lno} col {fcol} expected flag 0/1/empty, got {cols[fcol]!r}")
    if intel_facilities_seen != {21905, 21906, 21907}:
        errors.append(f"Israel1948.UNIT missing custom espionage facilities (seen {sorted(intel_facilities_seen)})")
    if abm_facilities_seen != {21908, 21909, 21910, 21911}:
        errors.append(f"Israel1948.UNIT missing custom ABM facilities (seen {sorted(abm_facilities_seen)})")
    if intercept_missiles_seen != {9001, 8851, 8852, 8853}:
        errors.append(f"Israel1948.UNIT missing interceptable Class 8 missiles (seen {sorted(intercept_missiles_seen)})")

    all_units = set(v_units.keys()) | c_units
    for lno, _, cols in _iter_section_rows(DIST_DIR / "Maps/DATA/Israel1948.UNIT", "&&UNITS"):
        for ref_col in (15, 16):
            if cols[ref_col] and int(cols[ref_col]) not in all_units:
                errors.append(f"Israel1948.UNIT:{lno} unknown UGTo/ReplaceBy {cols[ref_col]}")

    # 5. Validate Israel1948.PPLX
    c_leaders: set[int] = set()
    seen_custom_pics: set[int] = set()
    for lno, _, cols in _iter_section_rows(DIST_DIR / "Maps/DATA/Israel1948.PPLX", "&&PEOPLE"):
        if len(cols) != 45:
            errors.append(f"Israel1948.PPLX:{lno} expected 45 cols, got {len(cols)}")
            continue
        pid = int(cols[0])
        if pid in v_pplx or pid in c_leaders or pid >= 32767:
            errors.append(f"Israel1948.PPLX:{lno} invalid/colliding LeaderID {pid}")
        c_leaders.add(pid)
        if not cols[9].isdigit() or int(cols[9]) not in v_people_pics:
            errors.append(f"Israel1948.PPLX:{lno} invalid portrait PicNum {cols[9]}")
        else:
            pnum = int(cols[9])
            if pnum in seen_custom_pics:
                errors.append(f"Israel1948.PPLX:{lno} duplicate custom portrait PicNum {pnum}")
            seen_custom_pics.add(pnum)
    all_leaders = set(v_pplx.keys()) | c_leaders

    # 6. Validate Israel1948.NEWSITEMS
    c_news: set[int] = set()
    c_news_meta: dict[int, tuple[str, str, str]] = {}
    for lno, _, cols in _iter_section_rows(DIST_DIR / "Maps/DATA/Israel1948.NEWSITEMS", "&&NEWSITEMS", strip_comment=True):
        if len(cols) != 38:
            errors.append(f"Israel1948.NEWSITEMS:{lno} expected 38 cols, got {len(cols)}")
            continue
        nid = int(cols[0])
        if nid in v_news or nid in c_news or nid >= 32767:
            errors.append(f"Israel1948.NEWSITEMS:{lno} invalid/colliding NewsID {nid}")
        c_news.add(nid)
        c_news_meta[nid] = (cols[1], cols[31], cols[32])
        if cols[12] and int(cols[12]) not in v_imagery_pics:
            errors.append(f"Israel1948.NEWSITEMS:{lno} missing PicNum imagery {cols[12]}")
    all_news = set(v_news.keys()) | c_news

    # 7. Validate Israel1948.CVP (all 375 regions, tech levels <= 47, strict 1947 tech gating, unit designs, leaders)
    cvp_txt = (DIST_DIR / "Maps/Israel1948.CVP").read_text(encoding="cp1252")
    cvp_regions: set[int] = set()
    jet_powers = {2989, 1399, 889, 1499}
    for m_blk in re.finditer(r"^&&CVP\s+(\d+)\b(.*?)(?=^&&CVP\s+\d+\b|\Z)", cvp_txt, re.M | re.S):
        rid = int(m_blk.group(1))
        block = m_blk.group(0)
        cvp_regions.add(rid)
        tl_m = re.search(r"^techlevel\s+(\d+)", block, re.M)
        if not tl_m or int(tl_m.group(1)) > 47:
            errors.append(f"Israel1948.CVP region {rid} missing or future techlevel: {tl_m.group(1) if tl_m else None}")
        if rid == 501:
            for exp_k, exp_v in [("armsavail", "I"), ("techlevel", "44"), ("refpopulation", "0.65"), ("leadernum", "318")]:
                km = re.search(rf"^{exp_k}\s+(\S+)", block, re.M)
                if not km or km.group(1) != exp_v:
                    errors.append(f"Israel1948.CVP region 501 {exp_k} expected {exp_v}, got {km.group(1) if km else None}")
        lm = re.search(r"^leadernum\s+(\d+)", block, re.M)
        if lm and int(lm.group(1)) not in all_leaders:
            errors.append(f"Israel1948.CVP region {rid} references missing leadernum {lm.group(1)}")
        tr_m = re.search(r"^\s*treasury\s+([0-9.\-]+)", block, re.M)
        if tr_m:
            tr_val = float(tr_m.group(1))
            if tr_val > 50000:
                errors.append(f"Israel1948.CVP region {rid} treasury {tr_m.group(1)} exceeds 50000 ($M unit expected, not raw dollars)")
        m_tech = re.search(rf"&&REGIONTECHS\s+{rid}\s*\n(.*?)(?=\n&&|\Z)", block, re.S)
        if m_tech:
            for ln in m_tech.group(1).splitlines():
                t_str = ln.strip().rstrip(",")
                if t_str.isdigit():
                    tid = int(t_str)
                    if tid not in all_techs:
                        errors.append(f"CVP {rid} unknown tech {tid}")
                    elif tid in v_ttrx:
                        lvl = int(v_ttrx[tid][0][2]) if v_ttrx[tid][0][2].isdigit() else 999
                        if lvl > 47:
                            errors.append(f"CVP {rid} has future tech {tid} (lvl {lvl} > 47)")
                    if tid in (968, 756) and rid != 2989:
                        errors.append(f"CVP {rid} should not start with nuclear weapon tech {tid} in 1947")
                    if tid in (1548, 1549) and rid not in jet_powers:
                        errors.append(f"CVP {rid} should not start with jet tech {tid} in 1947")
        m_ud = re.search(rf"&&REGIONUNITDESIGNS\s+{rid}\s*\n(.*?)(?=\n&&|\Z)", block, re.S)
        if m_ud:
            for ln in m_ud.group(1).splitlines():
                u_str = ln.strip().rstrip(",")
                if u_str.isdigit() and int(u_str) not in all_units:
                    errors.append(f"CVP {rid} unknown unit design {u_str}")
    if len(cvp_regions) != 375:
        errors.append(f"Israel1948.CVP expected 375 regions, got {len(cvp_regions)}")

    # 8. Validate Israel1948.OOF
    for lno, _, cols in _iter_section_rows(DIST_DIR / "Maps/Israel1948.OOF", "&&OOF"):
        if len(cols) != 21:
            errors.append(f"Israel1948.OOF:{lno} expected 21 cols, got {len(cols)}")
            continue
        if not cols[0].isdigit() or int(cols[0]) not in all_units:
            errors.append(f"Israel1948.OOF:{lno} unknown facility ID {cols[0]}")

    # 9. Validate Israel1948.OOB & ORBATS48/*.csv
    oob_index = (DIST_DIR / "Maps/ORBATS/Israel1948.OOB").read_text(encoding="cp1252")
    for ln in oob_index.splitlines():
        m = re.match(r"^\s*#include\s+(\S+)", ln)
        if m:
            inc_path = DIST_DIR / "Maps/ORBATS" / m.group(1).replace("\\", "/")
            if not inc_path.exists():
                errors.append(f"Israel1948.OOB missing include {m.group(1)}")
    for orbat_file in (DIST_DIR / "Maps/ORBATS/ORBATS48").glob("*.csv"):
        for lno, raw_ln in enumerate(orbat_file.read_text(encoding="cp1252").splitlines(), start=1):
            s = raw_ln.strip()
            if not s or s.startswith("//") or s.startswith("&&") or s.startswith(","):
                continue
            cols = [c.strip() for c in parse_csv_row(raw_ln)]
            if len(cols) != 22:
                errors.append(f"{orbat_file.name}:{lno} expected 22 cols, got {len(cols)}")
                continue
            if not cols[0].isdigit() or int(cols[0]) not in all_units:
                errors.append(f"{orbat_file.name}:{lno} unknown UnitID {cols[0]}")

    # 10. Validate &&SEVENTS in Israel1948.csv
    ev_rows = list(_iter_section_rows(DIST_DIR / "Sandbox/Israel 1948/Israel1948.csv", "&&SEVENTS"))
    ev_ids = {int(cols[0]) for _, _, cols in ev_rows}
    ev59_ids = {int(cols[0]) for _, _, cols in ev_rows if len(cols) >= 4 and cols[3] == "59"}
    for lno, _, cols in ev_rows:
        if len(cols) != 35:
            errors.append(f"Israel1948.csv:{lno} expected 35 fields (34 cols + comment), got {len(cols)}")
            continue
        eid, ev_type, param, reg, oreg = int(cols[0]), int(cols[3]), cols[4], cols[5], cols[6]
        if eid >= 32767:
            errors.append(f"Israel1948.csv:{lno} EventID {eid} >= 32767")
        for r in (reg, oreg):
            if r and r not in ("-1", "0") and int(r) not in cvp_regions:
                errors.append(f"Israel1948.csv:{lno} unknown region {r}")
        for c_col in (27, 29):
            if cols[c_col] and cols[c_col] != "0":
                if int(cols[c_col]) not in ev_ids:
                    errors.append(f"Israel1948.csv:{lno} unknown cond ID {cols[c_col]}")
                if cols[22] != "1":
                    errors.append(f"Israel1948.csv:{lno} conditional event missing persist=1")
        if ev_type == 1 and param and int(param) not in all_news:
            errors.append(f"Israel1948.csv:{lno} unknown NewsID {param}")
        elif ev_type == 59:
            if not param or int(param) not in all_news:
                errors.append(f"Israel1948.csv:{lno} ev_type=59 unknown NewsID {param}")
            elif int(param) in c_news_meta:
                ntype, b1, _ = c_news_meta[int(param)]
                if ntype != "8" or b1 != "59":
                    errors.append(f"Israel1948.csv:{lno} ev_type=59 NewsID {param} must have type=8 and Button1=59 (got type={ntype}, btn1={b1})")
        elif ev_type == 61:
            if not cols[12] or int(cols[12]) not in ev59_ids:
                errors.append(f"Israel1948.csv:{lno} ev_type=61 references unknown objective ev_type=59 ID {cols[12]}")
        elif ev_type == 10 and param and int(param) not in all_units:
            errors.append(f"Israel1948.csv:{lno} unknown spawn UnitID {param}")
        elif ev_type == 20 and cols[12] and int(cols[12]) not in all_leaders:
            errors.append(f"Israel1948.csv:{lno} unknown LeaderID {cols[12]}")
        elif ev_type == 22 and cols[12] and int(cols[12]) not in all_techs:
            errors.append(f"Israel1948.csv:{lno} unknown TechID {cols[12]}")
        elif ev_type == 34 and param and int(param) not in all_units:
            errors.append(f"Israel1948.csv:{lno} unknown facility UnitID {param}")
        elif ev_type == 44 and ((cols[14] and cols[14] != "0") or (cols[15] and cols[15] != "0")):
            errors.append(f"Israel1948.csv:{lno} ev_type=44 must transfer single hex (i2/i3 empty or 0), got ({cols[14]}, {cols[15]})")

    # 11. Validate DLC Artwork, Skin4 UI Sheets, Styles & Scenario #includes
    splash = DIST_DIR / "Graphics/Splash/spl0948.png"
    if not splash.exists():
        errors.append("Missing dist/Graphics/Splash/spl0948.png")
    else:
        with Image.open(splash) as im:
            if im.size != (546, 358):
                errors.append(f"spl0948.png expected (546, 358), got {im.size}")

    for i in range(9481, 9501):
        img = DIST_DIR / f"Graphics/Imagery/w00{i}.jpg"
        if not img.exists():
            errors.append(f"Missing {img.name}")
        else:
            with Image.open(img) as im:
                if im.size != (1024, 1024):
                    errors.append(f"{img.name} expected (1024, 1024), got {im.size}")

    for pnum in range(29480, 29496):
        pfile = DIST_DIR / f"Graphics/People/pic{pnum}.png"
        if not pfile.exists():
            errors.append(f"Missing custom portrait {pfile.name}")
        else:
            with Image.open(pfile) as im:
                if im.size != (512, 96):
                    errors.append(f"{pfile.name} expected (512, 96), got {im.size}")

    skin_files = [
        DIST_DIR / "Graphics/Skin4/SRBITSK.png",
        DIST_DIR / "Localize/LOCALEN/Graphics/Skin4/SRBITS5.png",
    ] + [DIST_DIR / f"Graphics/Skin4c/SRBITS{sc}.png" for sc in ("6", "9", "A", "G", "H", "I")]
    for sf in skin_files:
        if not sf.exists():
            errors.append(f"Missing UI Skin4 sheet {sf.relative_to(DIST_DIR)}")
        else:
            with Image.open(sf) as im:
                if im.size != (2048, 2048):
                    errors.append(f"{sf.name} expected (2048, 2048), got {im.size}")

    styles_path = DIST_DIR / "Sandbox/Israel 1948/Israel1948-Styles.csv"
    if not styles_path.exists():
        errors.append("Missing Sandbox/Israel 1948/Israel1948-Styles.csv")
    elif "&&OBSTYLES" not in styles_path.read_text(encoding="cp1252"):
        errors.append("Israel1948-Styles.csv missing &&OBSTYLES section")

    if frontend_enabled:
        fe_specs = [
            ("Graphics/Menu.png", (2048, 2048), None),
            ("Graphics/BKGND.png", (1024, 1024), None),
            ("Graphics/Loading/LOADT1.png", (2048, 2048), None),
            ("Graphics/Skin5/SRBITSK.png", (2048, 2048), "RGBA"),
            ("Localize/LOCALEN/Graphics/Skin5/SRBITS5.png", (2048, 2048), "RGBA"),
        ]
        for rel_fe, exp_size, exp_mode in fe_specs:
            fep = DIST_DIR / rel_fe
            if not fep.exists():
                errors.append(f"Missing Option A front-end override file: {rel_fe}")
            else:
                with Image.open(fep) as im:
                    if im.size != exp_size:
                        errors.append(f"{rel_fe} expected size {exp_size}, got {im.size}")
                    if exp_mode and im.mode != exp_mode:
                        errors.append(f"{rel_fe} expected mode {exp_mode}, got {im.mode}")

    scen_txt = (DIST_DIR / "Sandbox/Israel 1948.scenario").read_text(encoding="cp1252")
    if re.search(r"^\s*ignorecache\s*:\s*1\b", scen_txt, re.I | re.M):
        errors.append("Scenario must not set ignorecache: 1 (forces recache on every launch)")
    if not re.search(r'#ifset\s+0x04\s+&&SAV\s+savfile\s+"Israel1948"\s+&&END\s+#endifset', scen_txt):
        errors.append('Scenario missing #ifset 0x04 &&SAV savfile "Israel1948" block')
    news_inc_count = len(re.findall(r'^#include\s+"Israel1948\.NEWSITEMS"\s*,\s*"MAPS\\DATA\\"', scen_txt, re.M))
    if news_inc_count < 2:
        errors.append(f'Scenario must include "Israel1948.NEWSITEMS" in both 0x02 and 0x04 (found {news_inc_count})')
    styles_inc_count = len(re.findall(r'^#include\s+"Israel1948-Styles\.csv"', scen_txt, re.M))
    if styles_inc_count < 2:
        errors.append(f'Scenario must include "Israel1948-Styles.csv" in both 0x02 and 0x04 (found {styles_inc_count})')
    for inc, folder in re.findall(r'^#include\s+"([^"]+)"(?:\s*,\s*"([^"]*)")?', scen_txt, re.M):
        if inc.startswith(("DEFAULT.", "Theatres", "AllSource", "AllLoad", "LocalText-Regions")):
            continue
        if inc == "Israel1948-Text.csv":
            if not (DIST_DIR / "Localize/LOCALEN/Israel1948-Text.csv").exists() or not (DIST_DIR / "Sandbox/Israel 1948/Localize/LOCALEN/Israel1948-Text.csv").exists():
                errors.append("Missing Israel1948-Text.csv in LOCALEN locations")
            continue
        norm_folder = folder.replace("\\", "/").strip("/")
        candidate = (DIST_DIR / norm_folder / inc) if norm_folder else (DIST_DIR / "Sandbox/Israel 1948" / inc)
        if not candidate.exists():
            errors.append(f"Scenario #include missing in dist/: {candidate}")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} errors):")
        for e in errors[:50]:
            print("  -", e)
        return 1

    print(
        f"ALL VALIDATION CHECKS PASSED (0 errors)! "
        f"Checked {len(dist_files)} dist files, {len(c_techs)} techs ({isr_techs} ISR + {adv_techs} REG), "
        f"{len(c_units)} units ({isr_units} ISR + {adv_units} REG), "
        f"{len(c_leaders)} leaders, {len(c_news)} news, {len(cvp_regions)} regions, {len(ev_rows)} events."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
