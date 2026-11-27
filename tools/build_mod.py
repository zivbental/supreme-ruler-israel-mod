"""Master build script compiling the Israel 1948 Supreme Ruler 2030 mod into dist/."""

from __future__ import annotations

import pathlib
import shutil
import sys

from PIL import Image, ImageOps

WORKSPACE_ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WORKSPACE_ROOT / "tools"))
sys.path.insert(0, str(WORKSPACE_ROOT / "src"))

from events_1948_2025 import (  # noqa: E402
    build_localization_text,
    build_newsitems_and_loc,
    build_scenario_definition,
    build_scenario_events_and_rel,
)
from leaders_and_oob import build_all_oobs, build_pplx  # noqa: E402
from schema_inspector import DIST_DIR, write_sr_file  # noqa: E402
from techs_israel import ISRAELI_TECHS, build_ttrx_files  # noqa: E402
from units_israel import ISRAELI_UNITS, build_unit_files  # noqa: E402
from world_1948 import (  # noqa: E402
    build_cvp_and_regionincl,
    build_oof,
    build_regions_csv,
    build_wmdata,
)

ASSETS_RAW_DIR = WORKSPACE_ROOT / "assets" / "raw"


def _find_raw_image(stem: str) -> pathlib.Path:
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        p = ASSETS_RAW_DIR / f"{stem}{ext}"
        if p.exists():
            return p
    matches = sorted(ASSETS_RAW_DIR.glob(f"{stem}*"))
    if matches:
        return matches[0]
    raise FileNotFoundError(f"Missing raw artwork matching {stem!r} in {ASSETS_RAW_DIR}")


def build_artwork() -> int:
    """Resize/convert raw generated illustrations into exact SR2030 Graphics formats."""
    count = 0
    splash_src = _find_raw_image("spl0948_raw")
    splash_dst = DIST_DIR / "Graphics/Splash/spl0948.png"
    splash_dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(splash_src) as im:
        fitted = ImageOps.fit(im.convert("RGB"), (546, 358), method=Image.Resampling.LANCZOS)
        fitted.save(splash_dst, format="PNG")
    count += 1

    for idx in range(1, 5):
        img_src = _find_raw_image(f"w00948{idx}_raw")
        img_dst = DIST_DIR / f"Graphics/Imagery/w00948{idx}.jpg"
        img_dst.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(img_src) as im:
            fitted = ImageOps.fit(im.convert("RGB"), (1024, 1024), method=Image.Resampling.LANCZOS)
            fitted.save(img_dst, format="JPEG", quality=90)
        count += 1
    return count


def main() -> None:
    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    DIST_DIR.mkdir(parents=True, exist_ok=True)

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

    write_sr_file("Sandbox/Israel 1948.scenario", scen_txt)
    write_sr_file("Sandbox/Israel 1948/Israel1948.csv", sevts_txt)
    write_sr_file("Sandbox/Israel 1948/Israel1948_Regions.csv", reg_txt)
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

    art_count = build_artwork()
    sevt_count = sum(1 for ln in sevts_txt.splitlines() if ln and ln[0].isdigit())
    batt_count = sum(
        sum(1 for ln in c.splitlines() if ln and ln[0].isdigit())
        for c in orbats.values()
    )
    print(
        f"Build complete in {DIST_DIR}:\n"
        f"  Regions: {len(active_rids)} | Custom Techs: {len(ISRAELI_TECHS)} | Custom Units: {len(ISRAELI_UNITS)}\n"
        f"  OOB Files: {len(orbats)} ({batt_count} battalions) | Events: {sevt_count} | Artwork: {art_count} files"
    )


if __name__ == "__main__":
    main()
