"""Master build script compiling the Israel 1948 Supreme Ruler 2030 DLC Mod into dist/."""

from __future__ import annotations

import pathlib
import shutil
import sys

WORKSPACE_ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WORKSPACE_ROOT / "tools"))
sys.path.insert(0, str(WORKSPACE_ROOT / "src"))

from dlc_graphics import (  # noqa: E402
    build_dlc_splash,
    build_event_imagery,
    build_frontend_override,
    build_leader_portraits,
    build_styles_csv,
    build_ui_skin,
)
from events_1948_2025 import (  # noqa: E402
    CUSTOM_NEWS,
    build_localization_text,
    build_newsitems_and_loc,
    build_scenario_definition,
    build_scenario_events_and_rel,
)
from leaders_and_oob import build_all_oobs, build_pplx  # noqa: E402
from mod_config import THEMES, load_mod_config  # noqa: E402
from schema_inspector import DIST_DIR, write_sr_file  # noqa: E402
from techs_israel import ISRAELI_TECHS, build_ttrx_files  # noqa: E402
from units_israel import ISRAELI_UNITS, build_unit_files  # noqa: E402
from world_1948 import (  # noqa: E402
    build_cvp_and_regionincl,
    build_oof,
    build_regions_csv,
    build_wmdata,
)


def main() -> None:
    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    DIST_DIR.mkdir(parents=True, exist_ok=True)

    cfg = load_mod_config()
    theme_key = str(cfg.get("ui_theme", "tactical_blue"))
    color_portraits = bool(cfg.get("color_portraits", True))

    ttrx_txt, _ = build_ttrx_files()
    unit_txt, _ = build_unit_files()
    cvp_txt, incl_txt, active_rids = build_cvp_and_regionincl()
    wmdata_txt = build_wmdata()
    oof_txt = build_oof()
    reg_txt = build_regions_csv(active_rids)
    pplx_txt = build_pplx()
    oob_idx, orbats = build_all_oobs()
    news_txt, _ = build_newsitems_and_loc()
    sevts_txt = build_scenario_events_and_rel()
    loc_txt = build_localization_text()
    scen_txt = build_scenario_definition()
    styles_txt = build_styles_csv(theme_key)

    write_sr_file("Sandbox/Israel 1948.scenario", scen_txt)
    write_sr_file("Sandbox/Israel 1948/Israel1948.csv", sevts_txt)
    write_sr_file("Sandbox/Israel 1948/Israel1948_Regions.csv", reg_txt)
    write_sr_file("Sandbox/Israel 1948/Israel1948-Styles.csv", styles_txt)
    # Place localization in both scenario local dir and global LOCALEN (mirrors SRGOZombiesSB)
    write_sr_file("Sandbox/Israel 1948/Localize/LOCALEN/Israel1948-Text.csv", loc_txt)
    write_sr_file("Localize/LOCALEN/Israel1948-Text.csv", loc_txt)

    write_sr_file("Maps/Israel1948.CVP", cvp_txt)
    write_sr_file("Maps/Israel1948.REGIONINCL", incl_txt)
    write_sr_file("Maps/Israel1948.OOF", oof_txt)

    write_sr_file("Maps/DATA/Israel1948.UNIT", unit_txt)
    write_sr_file("Maps/DATA/Israel1948.TTRX", ttrx_txt)
    write_sr_file("Maps/DATA/Israel1948.PPLX", pplx_txt)
    write_sr_file("Maps/DATA/Israel1948.NEWSITEMS", news_txt)
    write_sr_file("Maps/DATA/Israel1948.WMDATA", wmdata_txt)

    write_sr_file("Maps/ORBATS/Israel1948.OOB", oob_idx)
    for rel_orbat, content in orbats.items():
        write_sr_file(f"Maps/ORBATS/{rel_orbat}", content)

    skin_count = build_ui_skin(theme_key)
    build_dlc_splash(theme_key)
    imagery_count = build_event_imagery(theme_key)
    portrait_count = build_leader_portraits(theme_key, color_portraits)
    frontend_override = bool(cfg.get("frontend_override", True))
    frontend_count = build_frontend_override(theme_key) if frontend_override else 0

    sevt_count = sum(1 for ln in sevts_txt.splitlines() if ln and ln[0].isdigit())
    batt_count = sum(
        sum(1 for ln in c.splitlines() if ln and ln[0].isdigit())
        for c in orbats.values()
    )
    theme_name = THEMES.get(theme_key, THEMES["tactical_blue"])["name"]
    print(
        f"Build complete in {DIST_DIR} [Theme: {theme_name}]:\n"
        f"  Regions: {len(active_rids)} | Custom Techs: {len(ISRAELI_TECHS)} | Custom Units: {len(ISRAELI_UNITS)}\n"
        f"  OOB Files: {len(orbats)} ({batt_count} battalions) | Events: {sevt_count} | News/Decisions: {len(CUSTOM_NEWS)}\n"
        f"  DLC Graphics: Skin4={skin_count} sheets | Splash=1 | EventArt={imagery_count} | Portraits={portrait_count} | FrontEnd={frontend_count} files"
    )


if __name__ == "__main__":
    main()
