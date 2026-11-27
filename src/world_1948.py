"""1947 World baseline generator: CVP, REGIONINCL, WMDATA, OOF, and REGIONSCEN."""

from __future__ import annotations

import re
from typing import Dict, List, Set, Tuple

from schema_inspector import (
    CZECH_REGION_ID,
    CYPRUS_REGION_ID,
    EGYPT_REGION_ID,
    FRANCE_REGION_ID,
    GERMANY_REGION_ID,
    IRAQ_REGION_ID,
    ISRAEL_REGION_ID,
    ITALY_REGION_ID,
    JORDAN_REGION_ID,
    LEBANON_REGION_ID,
    PALESTINE_REGION_ID,
    SAUDI_REGION_ID,
    SR2030_DIR,
    SRCW_DIR,
    SUEZ_REGION_ID,
    SYRIA_REGION_ID,
    TURKEY_REGION_ID,
    UK_REGION_ID,
    USA_REGION_ID,
    USSR_REGION_ID,
    YEMEN_REGION_ID,
    YUGOSLAVIA_REGION_ID,
    format_csv_row,
    julian_day_number,
    load_vanilla_ttrx,
    load_vanilla_unit_templates,
    parse_csv_row,
)
from techs_israel import ISRAELI_TECHS
from units_israel import ISRAELI_UNITS
from mod_config import load_mod_config

# Map World2030 Region ID -> ColdWar.CVP Region ID where BattleGoat renumbered regions
W2030_TO_SRCW_REGION: Dict[int, int] = {
    1399: 1389,  # UK
    1699: 1689,  # France
    1599: 1579,  # Italy
    1499: 1489,  # Germany
    699: 609,    # Turkey
    694: 607,    # Syria
    696: 611,    # Yemen
    1109: 1189,  # Czech Republic / Czechoslovakia
    1108: 1189,  # Slovakia -> Czechoslovakia
    1798: 1788,  # Portugal
    1799: 1789,  # Spain
    1999: 1989,  # China
    2499: 2489,  # Canada
    1697: 1604,  # Netherlands
    1199: 1114,  # Greece
    2297: 2289,  # Australia
    2299: 2201,  # New Zealand
    1299: 1202,  # Norway
    1298: 1201,  # Denmark
    1196: 889,   # Ukraine -> USSR baseline
    1101: 889,   # Belarus -> USSR baseline
}

# Explicit 1947 overrides for key world & Middle East powers
EXPLICIT_1947_CVP: Dict[int, Dict[str, str]] = {
    ISRAEL_REGION_ID: {
        "regionname": '"Israel"',
        "prefixname": '"Israeli"',
        "refpopulation": "0.65",
        "poptotalarmy": "18000",
        "popminreserve": "45000",
        "gdpc": "1450",
        "techlevel": "44",
        "govtype": "1",
        "politic": "0.28",
        "civapproval": "0.62",
        "milapproval": "0.72",
        "fanaticism": "0.22",
        "defcon": "1",
        "bconscript": "1",
        "worldavail": "I",
        "armsavail": "I",
        "nonplayable": "0",
        "keepregion": "1",
        "capitalx": "1046",
        "capitaly": "255",
        "leadernum": "318",
        "oppositionnum": "320",
        "treasury": "180000000",
        "nationaldebtgdp": "0.18",
    },
    PALESTINE_REGION_ID: {
        "regionname": '"Palestine"',
        "prefixname": '"Palestinian"',
        "refpopulation": "1.25",
        "poptotalarmy": "14000",
        "popminreserve": "25000",
        "gdpc": "620",
        "techlevel": "38",
        "govtype": "5",
        "politic": "0.65",
        "civapproval": "0.52",
        "milapproval": "0.60",
        "fanaticism": "0.45",
        "defcon": "1",
        "bconscript": "0",
        "worldavail": "Z",
        "armsavail": "ZM",
        "nonplayable": "0",
        "keepregion": "1",
        "capitalx": "1049",
        "capitaly": "256",
        "leadernum": "4508",
        "treasury": "85000000",
    },
    JORDAN_REGION_ID: {
        "regionname": '"Transjordan"',
        "prefixname": '"Jordanian"',
        "refpopulation": "0.45",
        "poptotalarmy": "12000",
        "popminreserve": "15000",
        "gdpc": "580",
        "techlevel": "40",
        "govtype": "2",
        "politic": "0.72",
        "bconscript": "0",
        "worldavail": "Z",
        "armsavail": "MZ",
        "nonplayable": "0",
        "keepregion": "1",
        "capitalx": "1052",
        "capitaly": "256",
        "leadernum": "648",
    },
    EGYPT_REGION_ID: {
        "refpopulation": "19.50",
        "poptotalarmy": "55000",
        "popminreserve": "60000",
        "gdpc": "740",
        "techlevel": "40",
        "govtype": "2",
        "politic": "0.70",
        "leadernum": "413",
        "armsavail": "MZ",
    },
    SUEZ_REGION_ID: {
        "refpopulation": "0.25",
        "poptotalarmy": "14000",
        "techlevel": "45",
        "parentregion": str(UK_REGION_ID),
    },
    CYPRUS_REGION_ID: {
        "refpopulation": "0.47",
        "poptotalarmy": "2000",
        "gdpc": "950",
        "techlevel": "41",
        "parentregion": str(UK_REGION_ID),
    },
    SYRIA_REGION_ID: {
        "regionname": '"Syria"',
        "prefixname": '"Syrian"',
        "refpopulation": "3.25",
        "poptotalarmy": "22000",
        "popminreserve": "25000",
        "gdpc": "720",
        "techlevel": "40",
        "govtype": "1",
        "leadernum": "4509",
        "armsavail": "FZ",
    },
    LEBANON_REGION_ID: {
        "refpopulation": "1.28",
        "poptotalarmy": "8000",
        "gdpc": "980",
        "techlevel": "40",
        "govtype": "1",
        "leadernum": "4511",
        "armsavail": "FZ",
    },
    IRAQ_REGION_ID: {
        "refpopulation": "4.95",
        "poptotalarmy": "38000",
        "popminreserve": "40000",
        "gdpc": "840",
        "techlevel": "40",
        "govtype": "2",
        "leadernum": "388",
        "armsavail": "MZ",
    },
    SAUDI_REGION_ID: {
        "refpopulation": "3.65",
        "poptotalarmy": "15000",
        "gdpc": "680",
        "techlevel": "38",
        "govtype": "2",
        "leadernum": "404",
    },
    UK_REGION_ID: {
        "refpopulation": "49.50",
        "poptotalarmy": "420000",
        "popminreserve": "250000",
        "gdpc": "2480",
        "techlevel": "46",
        "govtype": "1",
        "leadernum": "410",
        "oppositionnum": "300",
    },
    USA_REGION_ID: {
        "refpopulation": "144.80",
        "poptotalarmy": "680000",
        "popminreserve": "400000",
        "gdpc": "3250",
        "techlevel": "47",
        "govtype": "1",
        "leadernum": "100",
    },
    USSR_REGION_ID: {
        "regionname": '"Soviet Union"',
        "prefixname": '"Soviet"',
        "refpopulation": "174.00",
        "poptotalarmy": "1450000",
        "popminreserve": "800000",
        "gdpc": "1650",
        "techlevel": "45",
        "govtype": "4",
        "politic": "0.05",
        "leadernum": "200",
    },
    FRANCE_REGION_ID: {
        "refpopulation": "41.20",
        "poptotalarmy": "290000",
        "popminreserve": "180000",
        "gdpc": "2150",
        "techlevel": "45",
        "govtype": "1",
    },
    CZECH_REGION_ID: {
        "regionname": '"Czechoslovakia"',
        "prefixname": '"Czechoslovak"',
        "refpopulation": "12.30",
        "poptotalarmy": "110000",
        "gdpc": "1750",
        "techlevel": "44",
        "govtype": "4",
        "leadernum": "352",
        "armsavail": "RT",
    },
    GERMANY_REGION_ID: {
        "refpopulation": "66.50",
        "poptotalarmy": "40000",
        "gdpc": "1550",
        "techlevel": "45",
        "govtype": "1",
        "leadernum": "305",
    },
    YUGOSLAVIA_REGION_ID: {
        "regionname": '"Yugoslavia"',
        "prefixname": '"Yugoslav"',
        "refpopulation": "15.80",
        "poptotalarmy": "220000",
        "popminreserve": "200000",
        "gdpc": "1150",
        "techlevel": "42",
        "govtype": "4",
        "politic": "0.10",
        "leadernum": "336",
        "keepregion": "1",
    },
    1999: {
        "refpopulation": "535.00",
        "poptotalarmy": "1200000",
        "gdpc": "420",
        "techlevel": "38",
        "govtype": "4",
        "leadernum": "310",
    },
    1901: {
        "refpopulation": "7.20",
        "poptotalarmy": "180000",
        "gdpc": "510",
        "techlevel": "40",
        "govtype": "3",
        "leadernum": "313",
    },
    989: {
        "refpopulation": "345.00",
        "poptotalarmy": "320000",
        "gdpc": "410",
        "techlevel": "39",
        "govtype": "1",
        "leadernum": "341",
    },
}

# Key regions that must not remain subordinated to 2030 parents
CLEAR_PARENT_REGIONS = {ISRAEL_REGION_ID, PALESTINE_REGION_ID, 502, 504}
FORCE_PLAYABLE_REGIONS = {
    ISRAEL_REGION_ID, PALESTINE_REGION_ID, JORDAN_REGION_ID, YUGOSLAVIA_REGION_ID,
    CYPRUS_REGION_ID, 502, 504, 607, 694, 611, 696,
}

# Regions merged directly on Day 0 into USSR/Pakistan (must NOT inherit parentregion)
COLONY_EXCLUDE_REGIONS = {
    ISRAEL_REGION_ID, PALESTINE_REGION_ID, 502, 504, SUEZ_REGION_ID,
    701, 702, 703, 704, 705, 706, 707, 708, 799,
    912,
    1101, 1102, 1103, 1110, 1111, 1112, 1113,
}

SRCW_MASTER_REMAP: Dict[int, int] = {
    1389: UK_REGION_ID,
    1689: FRANCE_REGION_ID,
    1789: 1799,
    1788: 1798,
    1604: 1697,
    1603: 1603,
    1579: ITALY_REGION_ID,
    2989: USA_REGION_ID,
    2289: 2297,
    101: EGYPT_REGION_ID,
}

NUKE_WEAPONS_TECHS = {756, 963, 968}
JET_TECHS = {1548, 1549, 1604}
MISSILE_TECHS = {950, 1111, 1624, 1625}
JET_POWERS = {USA_REGION_ID, UK_REGION_ID, USSR_REGION_ID, GERMANY_REGION_ID}
BALLISTIC_POWERS = {USA_REGION_ID, USSR_REGION_ID, GERMANY_REGION_ID}


def _parse_coldwar_cvp_stats() -> Dict[int, Dict[str, str]]:
    """Extract scalar attributes and colonial parentregion per region from ColdWar.CVP."""
    txt = (SRCW_DIR / "Maps/ColdWar.CVP").read_text(encoding="latin-1")
    out: Dict[int, Dict[str, str]] = {}
    want_keys = {
        "refpopulation", "poptotalarmy", "popminreserve", "gdpc", "techlevel",
        "politic", "govtype", "fanaticism", "literacy", "lifeexp", "crimerate",
        "unemployment", "inflation", "bconscript", "worldavail", "armsavail", "parentregion",
    }
    for m in re.finditer(r"^&&CVP\s+(\d+)\b(.*?)(?=^&&CVP\s+\d+\b|\Z)", txt, re.M | re.S):
        rid = int(m.group(1))
        header_part = re.split(r"(?=^&&[A-Z]+)", m.group(2), flags=re.M)[0]
        d: Dict[str, str] = {}
        for ln in header_part.splitlines():
            parts = ln.strip().split(None, 1)
            if len(parts) == 2 and parts[0] in want_keys and parts[1].strip():
                d[parts[0]] = parts[1].strip()
        if d:
            out[rid] = d
    return out


def _techs_for_region_1947(rid: int, tl: int, ttrx: dict) -> List[int]:
    """Return strict historical November 1947 SR2030 DEFAULT.TTRX IDs for region rid."""
    ids: List[int] = []
    for tid, (cols, _) in sorted(ttrx.items()):
        lvl = int(cols[2]) if cols[2].isdigit() else 999
        excl = cols[26].strip()
        regavail = cols[30].strip()
        if lvl > tl or excl == "1" or regavail:
            continue
        if tid in NUKE_WEAPONS_TECHS:
            if rid == USA_REGION_ID:
                pass  # USA keeps 963, 968, 756 in Nov 1947
            elif rid in (USSR_REGION_ID, UK_REGION_ID) and tid == 963:
                pass  # USSR & UK have nuclear weapons research only until 1949/1952
            else:
                continue
        if tid in JET_TECHS and rid not in JET_POWERS:
            continue
        if tid in MISSILE_TECHS:
            continue
        if tid == 178 and rid not in BALLISTIC_POWERS:
            continue
        ids.append(tid)
    if rid == ISRAEL_REGION_ID:
        ids.extend([2600, 2601])
    elif rid == JORDAN_REGION_ID:
        ids.append(2662)
    return ids


def build_cvp_and_regionincl() -> Tuple[str, str, Set[int]]:
    """Generate Israel1948.CVP and Israel1948.REGIONINCL from W2030 + ColdWar.CVP."""
    wtxt = (SR2030_DIR / "Maps/W2030.CVP").read_text(encoding="latin-1")
    cw_stats = _parse_coldwar_cvp_stats()
    ttrx = load_vanilla_ttrx()
    units = load_vanilla_unit_templates()
    cfg = load_mod_config()

    matches = list(re.finditer(r"^&&CVP\s+(\d+)\b.*?(?=^&&CVP\s+\d+\b|\Z)", wtxt, re.M | re.S))
    active_rids: Set[int] = {int(m.group(1)) for m in matches}

    valid_1947_designs_basic: Set[int] = set()
    valid_1947_designs_major: Set[int] = set()
    gated_unit_techs = {"1548", "1549", "1604", "950", "1111", "968"}
    for uid, row in units.items():
        if row[4].isdigit() and int(row[4]) <= 47 and row[2] != "21":
            valid_1947_designs_major.add(uid)
            if row[2] != "8" and row[23] not in gated_unit_techs and row[24] not in gated_unit_techs:
                valid_1947_designs_basic.add(uid)

    jdn_election_1949 = julian_day_number(1949, 1, 25)
    preamble = wtxt[:matches[0].start()].rstrip() if matches else ""
    out_blocks: List[str] = [preamble] if preamble else []

    for m in matches:
        rid = int(m.group(1))
        block = m.group(0)
        sec_parts = [s for s in re.split(r"(?=^&&[A-Z]+)", block, flags=re.M) if s.strip()]
        cvp_lines = sec_parts[0].splitlines()

        cw_rid = W2030_TO_SRCW_REGION.get(rid, rid)
        cw = cw_stats.get(cw_rid, {})
        overrides: Dict[str, str] = {}

        if "refpopulation" in cw:
            try:
                pop = max(0.01, float(cw["refpopulation"]) * 0.96)
                overrides["refpopulation"] = f"{pop:.4f}".rstrip("0").rstrip(".")
            except ValueError:
                pass
        if "gdpc" in cw:
            try:
                gdpc = max(180.0, float(cw["gdpc"]) * 0.92)
                overrides["gdpc"] = f"{gdpc:.1f}".rstrip("0").rstrip(".")
            except ValueError:
                pass
        for k in ("politic", "govtype", "fanaticism", "literacy", "lifeexp", "crimerate", "unemployment", "inflation", "bconscript"):
            if k in cw:
                val = cw[k]
                if val in ("True", "False"):
                    val = "1" if val == "True" else "0"
                overrides[k] = val

        # Restore 1947 colonial dependencies from ColdWar.CVP (excluding annexed USSR states & Mandate Palestine)
        if rid not in COLONY_EXCLUDE_REGIONS and "parentregion" in cw and cw["parentregion"].isdigit():
            raw_par = int(cw["parentregion"])
            mapped_par = SRCW_MASTER_REMAP.get(raw_par, raw_par)
            if mapped_par in active_rids and mapped_par != rid:
                overrides["parentregion"] = str(mapped_par)

        # Strict Nov 1947 techlevel baseline (32..45) for all regions before explicit overrides
        raw_tl = cw.get("techlevel", "")
        tl = max(32, min(45, int(raw_tl) - 4)) if raw_tl.isdigit() else 38
        overrides["techlevel"] = str(tl)
        overrides["electiondate"] = str(jdn_election_1949)
        if rid in FORCE_PLAYABLE_REGIONS:
            overrides["nonplayable"] = "0"

        if rid in EXPLICIT_1947_CVP:
            overrides.update(EXPLICIT_1947_CVP[rid])
            if rid == ISRAEL_REGION_ID:
                if not cfg.get("arms_embargo", True):
                    overrides["armsavail"] = "IMUWZ"
                t_mult = float(cfg.get("starting_treasury_mult", 1.0))
                overrides["treasury"] = str(int(round(180000000 * t_mult)))
            if "techlevel" in EXPLICIT_1947_CVP[rid]:
                tl = int(EXPLICIT_1947_CVP[rid]["techlevel"])

        updated_keys: Set[str] = set()
        new_cvp_lines: List[str] = []
        for ln in cvp_lines:
            parts = ln.strip().split(None, 1)
            if not parts:
                continue
            key = parts[0]
            if key == "parentregion" and rid in CLEAR_PARENT_REGIONS:
                continue
            if key in overrides:
                new_cvp_lines.append(f"{key} {overrides[key]}")
                updated_keys.add(key)
            else:
                new_cvp_lines.append(ln)
        for k, v in overrides.items():
            if k not in updated_keys:
                new_cvp_lines.append(f"{k} {v}")

        rebuilt_sections = ["\n".join(new_cvp_lines)]
        allowed_designs = valid_1947_designs_major if rid in JET_POWERS else valid_1947_designs_basic
        for sub in sec_parts[1:]:
            if sub.startswith("&&REGIONTECHS"):
                t_list = _techs_for_region_1947(rid, tl, ttrx)
                lines = [f"&&REGIONTECHS {rid}"] + [f"{tid}," for tid in t_list]
                rebuilt_sections.append("\n".join(lines))
            elif sub.startswith("&&REGIONUNITDESIGNS"):
                if rid == ISRAEL_REGION_ID:
                    designs = [870, 871, 872, 878, 4873, 13911, 19863]
                elif rid == PALESTINE_REGION_ID:
                    designs = [1, 2, 6, 4043]
                elif rid == JORDAN_REGION_ID:
                    designs = [886, 1863, 4043, 6467]
                else:
                    raw_ids = [
                        int(x.strip().rstrip(","))
                        for x in sub.splitlines()[1:]
                        if x.strip().rstrip(",").isdigit()
                    ]
                    designs = [uid for uid in raw_ids if uid in allowed_designs]
                lines = [f"&&REGIONUNITDESIGNS {rid}"] + [f"{uid}," for uid in designs]
                rebuilt_sections.append("\n".join(lines))
            else:
                rebuilt_sections.append(sub.rstrip())

        out_blocks.append("\n\n".join(rebuilt_sections))

    cvp_text = "\n\n".join(out_blocks) + "\n"
    regionincl_text = (SR2030_DIR / "Maps/W2030.REGIONINCL").read_text(encoding="latin-1")
    return cvp_text, regionincl_text, active_rids


def build_wmdata() -> str:
    """Create Israel1948.WMDATA referencing SR2030's historical _SR1942.WMDATA baseline."""
    return "\n".join([
        "// World Market Data - Israel 1948 (1940s global pricing and unit scale)",
        "&&WMDATA, 1",
        "// This comment is required",
        '#include "_SR1942.WMDATA"',
    ])


def build_oof() -> str:
    """Create 21-column Israel1948.OOF from World2030.OOF scaled to 1947 technology/urbanization."""
    lines = (SR2030_DIR / "Maps/World2030.OOF").read_text(encoding="latin-1").replace("\x00", "").splitlines()
    skip_ids = {21045, 21046, 21105, 21155, 21156, 21157, 21158, 21223, 21224, 21300, 21301, 21302, 21303, 21304, 21305, 21306}
    # Remove anachronistic 2030 military/missile/aircraft complexes across 1947 Levant
    skip_levant_ids = {21213, 21211, 21101, 21006, 21202}
    levant_renames = {
        (1047, 250): "ACRE",
        (1045, 256): "ISDUD",
        (1045, 257): "AL-MAJDAL",
        (1046, 258): "AL-FALUJA",
        (1049, 261): "KURNUB",
        (1053, 254): "MAFRAQ",
        (1049, 268): "UMM RASHRASH",
        (1046, 257): "RISHON SOUTH",
        (1048, 264): "NEGEV OUTPOST",
        (1049, 256): "EAST JERUSALEM",
        (1048, 257): "WEST JERUSALEM",
    }
    downgrade_map = {
        21539: 21537,
        21538: 21536,
        21537: 21535,
        21536: 21534,
        21043: 21041,
        21044: 21042,
        21066: 21065,
        21320: 21057,
        21321: 21056,
        21072: 21071,
        21073: 21070,
        21077: 21076,
        21078: 21075,
    }

    out: List[str] = []
    seen_levant_key: Set[Tuple[int, int, int]] = set()
    for ln in lines:
        s = ln.strip()
        if not s or s.startswith("//") or s.startswith("&&"):
            out.append(ln)
            continue
        cols = [c.strip().strip('"') for c in parse_csv_row(ln)]
        if not cols or not cols[0].isdigit():
            if s:
                out.append(ln)
            continue
        uid = int(cols[0])
        if uid in skip_ids:
            continue
        uid = downgrade_map.get(uid, uid)
        cols[0] = str(uid)
        x, y = int(cols[1]), int(cols[2])

        if 1042 <= x <= 1054 and 245 <= y <= 269:
            if uid in skip_levant_ids:
                continue
            if uid == 21210 and (x, y) == (1047, 253):
                continue  # Remove Hadera modern heavy factory
            if (x, y) in levant_renames and cols[3]:
                cols[3] = levant_renames[(x, y)]

        seen_levant_key.add((uid, x, y))
        out.append(", ".join(
            f'"{c}"' if i == 3 and c != "" else c
            for i, c in enumerate(cols[:21])
        ))

    extra_facilities = [
        (21204, 1046, 255, "SDE DOV AIRFIELD", 1),
        (21210, 1046, 255, "TEL AVIV TAAS", 2),
        (21204, 1047, 252, "RAMAT DAVID AIRFIELD", 2),
        (21201, 1048, 257, "WEST JERUSALEM", 4),
        (21201, 1049, 256, "EAST JERUSALEM", 1),
        (21201, 1047, 260, "BEER SHEVA", 1),
        (21203, 1049, 268, "UMM RASHRASH", 1),
        (21532, 1049, 268, "UMM RASHRASH", 6),
        (21204, 1052, 256, "AMMAN", 2),
    ]
    end_idx = next((i for i, l in enumerate(out) if l.strip().startswith("&&END")), len(out))
    ins_lines: List[str] = []
    for uid, x, y, nm, layer in extra_facilities:
        if (uid, x, y) not in seen_levant_key:
            seen_levant_key.add((uid, x, y))
            ins_lines.append(
                f'{uid}, {x}, {y}, "{nm}", 0.000000, 0, 0, , {layer}, 0.800000, 0.000000, 0, 1.000000, 1.000000, 0.000000, 0.000000, 0, 0, 0, 0, '
            )
    out[end_idx:end_idx] = ins_lines
    return "\n".join(out)


def build_regions_csv(active_rids: Set[int]) -> str:
    """Generate Israel1948_Regions.csv enabling all active 1947 map regions."""
    lines = [
        "// SCENARIO ADJUSTMENTS - Israel 1948",
        "// RegionID, inscenario, timeoutvictory, lossforceend, spawncmdunit, nocapland, nonplayable",
        "&&REGIONSCEN",
    ]
    extra = {
        501, 502, 503, 504, 599, 607, 694, 611, 619, 620, 696, 612, 617, 618, 109,
        1108, 1109, 1401, 1402, 1403, 1499, 1004, 1116,
    }
    w_reg_lines = (SR2030_DIR / "Sandbox/World2030/World 2030 Regions.csv").read_text(encoding="latin-1").splitlines()
    base_rids: Set[int] = set()
    for ln in w_reg_lines:
        m = re.match(r"^\s*(\d+)\s*,", ln)
        if m:
            base_rids.add(int(m.group(1)))

    nonplayable_merged = {
        502, 504, 612, 617, 618, 620, 912, 1001, 1002, 1003, 1005, 1006, 1008, 1098,
        1102, 1115, 1117, 1121, 1122,
    }
    for rid in sorted((base_rids | extra) & active_rids):
        nonplay = 1 if rid in nonplayable_merged else 0
        lines.append(f"{rid},1,0,0,0,0,{nonplay}")
    lines.append("&&END")
    return "\n".join(lines)
