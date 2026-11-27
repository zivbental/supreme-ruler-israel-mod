"""Historical 1947-1990 leaders (Israel1948.PPLX) and 1947 Orders of Battle (Israel1948.OOB + ORBATS48)."""

from __future__ import annotations

import pathlib
import re
from typing import Dict, List, Tuple

from schema_inspector import (
    EGYPT_REGION_ID,
    IRAQ_REGION_ID,
    ISRAEL_REGION_ID,
    JORDAN_REGION_ID,
    LEBANON_REGION_ID,
    PALESTINE_REGION_ID,
    SAUDI_REGION_ID,
    SR2030_DIR,
    SRCW_DIR,
    SYRIA_REGION_ID,
    format_csv_row,
    julian_day_number,
    load_valid_people_picnums,
    load_vanilla_pplx,
    load_vanilla_unit_templates,
    parse_csv_row,
)
from units_israel import ISRAELI_UNITS

# Custom leaders appended to DEFAULT.PPLX (IDs 4500..4515, < 32767 and > vanilla max 4340)
# Each uses a bespoke DLC 512x96 RGBA 4-expression portrait strip (pic29480..pic29495.png).
CUSTOM_LEADERS = [
    # id, first, last, title, party, gender, race, pic_num, politic, birth_ymd, region
    (4500, "Moshe", "Sharett", "Prime Minister", "Mapai", 0, 3, 29480, 0.30, (1894, 10, 15), 501),
    (4501, "Levi", "Eshkol", "Prime Minister", "Alignment", 0, 3, 29481, 0.25, (1895, 10, 25), 501),
    (4502, "Yitzhak", "Rabin", "Prime Minister", "Labor", 0, 3, 29482, 0.30, (1922, 3, 1), 501),
    (4503, "Shimon", "Peres", "Prime Minister", "Labor", 0, 3, 29483, 0.32, (1923, 8, 2), 501),
    (4504, "Chaim", "Weizmann", "President", "General Zionists", 0, 3, 29484, 0.45, (1874, 11, 27), 501),
    (4505, "Yaakov", "Dori", "Chief of Staff", "IDF", 0, 3, 29485, 0.45, (1899, 10, 8), 501),
    (4506, "Yigael", "Yadin", "Chief of Staff", "IDF", 0, 3, 29486, 0.45, (1917, 3, 21), 501),
    (4507, "Moshe", "Dayan", "Defense Minister", "Mapai", 0, 3, 29487, 0.40, (1915, 5, 20), 501),
    (4508, "Amin", "al-Husseini", "Chairman", "Arab Higher Committee", 0, 4, 29488, 0.78, (1897, 1, 1), 599),
    (4509, "Shukri", "al-Quwatli", "President", "National Bloc", 0, 4, 29489, 0.60, (1891, 10, 21), 694),
    (4510, "Hafez", "al-Assad", "President", "Ba'ath", 0, 4, 29490, 0.20, (1930, 10, 6), 694),
    (4511, "Bechara", "El Khoury", "President", "Constitutional Bloc", 0, 4, 29491, 0.55, (1890, 8, 10), 608),
    (4512, "Ariel", "Sharon", "Prime Minister", "Likud", 0, 3, 29492, 0.65, (1928, 2, 26), 501),
    (4513, "Ehud", "Barak", "Prime Minister", "One Israel", 0, 3, 29493, 0.35, (1942, 2, 12), 501),
    (4514, "Ehud", "Olmert", "Prime Minister", "Kadima", 0, 3, 29494, 0.45, (1945, 9, 30), 501),
    (4515, "Yasser", "Arafat", "Chairman", "PLO", 0, 4, 29495, 0.60, (1929, 8, 24), 599),
]


def build_pplx() -> str:
    """Create Israel1948.PPLX with 45-column rows and verified portrait PicNums."""
    vanilla = load_vanilla_pplx()
    custom_pics = {29480 + i for i in range(len(CUSTOM_LEADERS))}
    valid_pics = load_valid_people_picnums() | custom_pics
    fallback_pic = 318 if 318 in valid_pics else sorted(valid_pics)[0]

    lines = [
        "// People data - Israel 1948 Historical Leaders",
        "// PeopleID, PType, PFirstName, PName, PTitle, PartyName, Gender, Race, Age, PicNum, Politic, Popularity, Fanaticism, Integrity, Stance, Regionnum, Regionnum2, RegionPref, IQ, Initiative, BirthDate, DeathDate, SpecialtyDept1, PriorityDept0, PriorityDept1, PriorityDept2, PriorityDept3, PriorityDept4, PriorityDept5, SpecialtyDept2, SpecialtyDept3, Bonus1, BonusAmt1, Bonus2, BonusAmt2, Bonus3, BonusAmt3, Bonus4, BonusAmt4, Bonus5, BonusAmt5, Bonus6, BonusAmt6, ppartyname, Timestamp",
        "&&PEOPLE",
    ]
    for pid, first, last, title, party, gender, race, pic_pref, politic, (by, bm, bd), reg in CUSTOM_LEADERS:
        if pid in vanilla:
            raise ValueError(f"Leader ID {pid} collides with DEFAULT.PPLX")
        pic = pic_pref if pic_pref in valid_pics else fallback_pic
        row = [""] * 45
        row[0] = str(pid)
        row[1] = "1"
        row[2] = first
        row[3] = last
        row[4] = title
        row[5] = party
        row[6] = str(gender)
        row[7] = str(race)
        row[9] = str(pic)
        row[10] = f"{politic:g}"
        row[15] = str(reg)
        row[20] = str(julian_day_number(by, bm, bd))
        row[31] = "0"
        row[32] = "1"
        row[44] = "11/29/2025 12:00:00"
        lines.append(format_csv_row(row))
    lines.append("&&END")
    return "\n".join(lines)


# Map SRCW ORBAT file region codes -> World2030 Region IDs
SRCW_FILE_REGION_REMAP: Dict[int, int] = {
    1389: 1399,
    1689: 1699,
    1579: 1599,
    1489: 1499,
    609: 699,
    607: 694,
    611: 696,
    1189: 1109,
    1989: 1999,
    1788: 1798,
    1789: 1799,
    2489: 2499,
    1604: 1697,
    1114: 1199,
    2289: 2297,
    2201: 2299,
    1202: 1299,
    1201: 1298,
}

# Fallback mapping from SRCW unit IDs absent in SR2030 DEFAULT.UNIT -> verified SR2030 IDs
SRCW_MISSING_UNIT_MAP: Dict[int, int] = {
    16: 1, 20: 1, 63: 1,                   # Militia / Fortress
    21: 2, 59: 2, 100: 2, 175: 2, 177: 2, 178: 2,  # Standard / Mountain Infantry
    18: 6, 22: 6, 65: 6,                   # Engineers
    19: 64 if False else 2, 64: 2, 156: 2, # Marines -> Infantry
    45: 7, 46: 7,                          # Motorized Engineers
    49: 8, 80: 8, 95: 8,                   # Paratroops
    62: 3, 153: 3,                         # Mounted Infantry
    66: 180, 71: 180, 167: 180,            # Half-track / Motorized Inf
    1016: 1064, 1035: 1022, 1037: 2088,    # Recon / Light armor
    3027: 3085, 3038: 3085, 3079: 3085, 3118: 3085,  # AT Guns
    4048: 4043, 4051: 4043, 4053: 4043, 4067: 4043, 4070: 4043,
    4075: 4043, 4076: 4043, 4080: 4043, 4092: 4043, 4094: 4043,
    4113: 4012, 4129: 4012, 4134: 4012, 4141: 4158, 4160: 4158, 4172: 4158,
    6507: 6002, 6508: 6467,
    13366: 13021,
    18068: 18060,
}

# Class-level fallback for any remaining uncommon SRCW IDs
CLASS_FALLBACK_UNIT: Dict[str, int] = {
    "0": 2, "1": 1064, "2": 2106, "3": 3085, "4": 4043, "5": 5106,
    "6": 6002, "9": 9977, "10": 9756, "11": 9049, "12": 12119,
    "13": 13021, "14": 14051, "15": 15192, "16": 16101,
    "17": 17136, "18": 17136, "19": 18060,
}


def _oob_row(uid: int, x: int | str, y: int | str, loc: str, qty: int | float, name: str, status: str = "A", batt_str: str = "") -> str:
    # Standard SR2030 22-column ORBAT row
    cols = [""] * 22
    cols[0] = str(uid)
    cols[1] = str(x)
    cols[2] = str(y)
    cols[3] = loc
    cols[4] = str(qty)
    cols[5] = status
    cols[7] = name
    cols[12] = batt_str
    cols[21] = name
    return format_csv_row(cols)


def _levant_handcrafted_oobs() -> Dict[int, str]:
    """Historically accurate Nov 29, 1947 Orders of Battle for Israel & neighbors."""
    oobs: Dict[int, List[str]] = {}

    # 501: Israel (Haganah, Palmach, Sherut Avir, Palyam) - Nov 29, 1947
    # Deliberately light on heavy armor/fighters at start; relies on production & 1948 events!
    oobs[ISRAEL_REGION_ID] = [
        ", // Location X,Y, LocName, Quantity, Status, BattNum, BattName, Entrench, Eff, Exp, Special, Str, MaxStr, DaysLeft, Facing, Group#, TargetRole, StatustoBattC, StatustoBattN,Class,Name",
        "&&OOB 501,// Israel (Haganah & Palmach - Nov 1947)",
        # Tel Aviv & Coastal Plain
        _oob_row(871, 1046, 255, "Tel Aviv", 2, "Kiryati Brigade (Hish)", "A"),
        _oob_row(870, 1046, 255, "Tel Aviv", 2, "Tel Aviv Guard (Him)", "A"),
        _oob_row(878, 1046, 255, "Tel Aviv", 1, "Bab el-Wad Sandwich Convoy", "A"),
        _oob_row(4873, 1046, 255, "Tel Aviv", 1, "TAAS Davidka Mortar Section", "A"),
        _oob_row(13911, 1046, 255, "Sde Dov", 1, "1st Squadron Sherut Avir (Auster)", "A"),
        _oob_row(871, 1046, 254, "Netanya", 2, "Alexandroni Brigade (Hish)", "A"),
        _oob_row(871, 1046, 256, "Rehovot", 2, "Givati Brigade (Hish)", "A"),
        # Haifa & Galilee
        _oob_row(871, 1046, 251, "Haifa", 2, "Carmeli Brigade (Hish)", "A"),
        _oob_row(870, 1046, 251, "Haifa", 2, "Haifa Settlement Guard", "A"),
        _oob_row(19863, 1045, 251, "Haifa", 1, "INS Eilat (A-16 Gunboat)", "A"),
        _oob_row(872, 1047, 252, "Jezreel", 1, "Golani Brigade (Levanoni)", "A"),
        _oob_row(872, 1048, 251, "Tiberias", 1, "Yiftach Palmach 1st Bn", "A"),
        _oob_row(870, 1048, 250, "Safed", 1, "Upper Galilee Guard", "A"),
        # Besieged West Jerusalem & Negev Outposts
        _oob_row(871, 1048, 257, "West Jerusalem", 2, "Etzioni Brigade (Hish)", "A"),
        _oob_row(872, 1048, 257, "West Jerusalem", 1, "Harel Palmach 4th Bn", "A"),
        _oob_row(872, 1049, 261, "Negev", 1, "Negev Palmach 2nd Bn", "A"),
        _oob_row(870, 1049, 268, "Umm Rashrash", 1, "Southern Negev Guard", "A"),
    ]

    # 599: Palestine (Jaysh al-Jihad al-Muqaddas & Local Committees)
    oobs[PALESTINE_REGION_ID] = [
        ", // Location X,Y, LocName, Quantity, Status, BattNum, BattName, Entrench, Eff, Exp, Special, Str, MaxStr, DaysLeft, Facing, Group#, TargetRole, StatustoBattC, StatustoBattN,Class,Name",
        "&&OOB 599,// Palestine (Arab Higher Committee Militias - Nov 1947)",
        _oob_row(2, 1049, 256, "East Jerusalem", 2, "Jaysh al-Jihad al-Muqaddas", "A"),
        _oob_row(1, 1049, 255, "Ramallah", 2, "Central Samaria Militia", "A"),
        _oob_row(2, 1048, 255, "Nablus", 2, "Nablus Arab Regiment", "A"),
        _oob_row(1, 1048, 259, "Hebron", 2, "Hebron Hills Militia", "A"),
        _oob_row(2, 1044, 259, "Gaza", 2, "Gaza Coastal Militia", "A"),
        _oob_row(1, 1047, 260, "Beersheba", 2, "Negev Bedouin Irregulars", "A"),
        _oob_row(2, 1047, 251, "Nazareth", 2, "Galilee Arab Forces", "A"),
        _oob_row(1, 1045, 256, "Isdud", 1, "Southern Coastal Guard", "A"),
        _oob_row(4043, 1049, 256, "East Jerusalem", 1, "Artillery Battery", "A"),
    ]

    # 503: Transjordan (Arab Legion)
    oobs[JORDAN_REGION_ID] = [
        ", // Location X,Y, LocName, Quantity, Status, BattNum, BattName, Entrench, Eff, Exp, Special, Str, MaxStr, DaysLeft, Facing, Group#, TargetRole, StatustoBattC, StatustoBattN,Class,Name",
        "&&OOB 503,// Transjordan (Arab Legion - Nov 1947)",
        _oob_row(886, 1052, 256, "Amman", 3, "Arab Legion 1st & 2nd Regiments", "A"),
        _oob_row(886, 1053, 255, "Zarqa", 2, "Arab Legion 3rd & 4th Regiments", "A"),
        _oob_row(1863, 1052, 256, "Amman", 2, "Arab Legion Armored Car Sqn", "A"),
        _oob_row(4043, 1052, 256, "Amman", 2, "Arab Legion 25-pdr Battery", "A"),
        _oob_row(6467, 1052, 256, "Amman", 1, "Arab Legion Supply Column", "A"),
    ]

    # 101: Egypt
    oobs[EGYPT_REGION_ID] = [
        ", // Location X,Y, LocName, Quantity, Status, BattNum, BattName, Entrench, Eff, Exp, Special, Str, MaxStr, DaysLeft, Facing, Group#, TargetRole, StatustoBattC, StatustoBattN,Class,Name",
        "&&OOB 101,// Kingdom of Egypt (1947)",
        _oob_row(2, 1041, 261, "El Arish", 3, "Egyptian Sinai Brigade", "A"),
        _oob_row(2, 1027, 266, "Cairo", 5, "Royal Egyptian Infantry", "A"),
        _oob_row(2106, 1041, 261, "El Arish", 1, "Egyptian Sherman Squadron", "A"),
        _oob_row(4043, 1041, 261, "El Arish", 2, "Egyptian 25-pdr Artillery", "A"),
        _oob_row(9977, 1027, 266, "Cairo", 2, "REAF Spitfire Wing", "A"),
        _oob_row(14051, 1027, 266, "Cairo", 1, "REAF C-47 Transport Sqn", "A"),
        _oob_row(18060, 1032, 260, "Port Said", 1, "Egyptian Escort Flotilla", "A"),
    ]

    # 694: Syria
    oobs[SYRIA_REGION_ID] = [
        ", // Location X,Y, LocName, Quantity, Status, BattNum, BattName, Entrench, Eff, Exp, Special, Str, MaxStr, DaysLeft, Facing, Group#, TargetRole, StatustoBattC, StatustoBattN,Class,Name",
        "&&OOB 694,// Syrian Republic (1947)",
        _oob_row(2, 1052, 246, "Damascus", 4, "Syrian 1st & 2nd Infantry Brigades", "A"),
        _oob_row(2088, 1052, 247, "Quneitra Approach", 1, "Syrian Light Tank Battalion", "A"),
        _oob_row(4043, 1052, 247, "Damascus", 2, "Syrian Field Artillery", "A"),
        _oob_row(9977, 1052, 246, "Damascus", 1, "Syrian Air Force Fighter Flight", "A"),
    ]

    # 608: Lebanon
    oobs[LEBANON_REGION_ID] = [
        ", // Location X,Y, LocName, Quantity, Status, BattNum, BattName, Entrench, Eff, Exp, Special, Str, MaxStr, DaysLeft, Facing, Group#, TargetRole, StatustoBattC, StatustoBattN,Class,Name",
        "&&OOB 608,// Lebanon (1947)",
        _oob_row(2, 1047, 245, "Beirut", 2, "Lebanese Army Regiment", "A"),
        _oob_row(4043, 1046, 248, "Tyre", 1, "Lebanese Artillery Battery", "A"),
    ]

    # 602: Iraq
    oobs[IRAQ_REGION_ID] = [
        ", // Location X,Y, LocName, Quantity, Status, BattNum, BattName, Entrench, Eff, Exp, Special, Str, MaxStr, DaysLeft, Facing, Group#, TargetRole, StatustoBattC, StatustoBattN,Class,Name",
        "&&OOB 602,// Kingdom of Iraq (1947)",
        _oob_row(2, 1100, 247, "Baghdad", 6, "Royal Iraqi Infantry Divisions", "A"),
        _oob_row(1064, 1100, 247, "Baghdad", 2, "Iraqi Armored Car Regiments", "A"),
        _oob_row(4043, 1100, 247, "Baghdad", 2, "Iraqi Artillery Brigades", "A"),
        _oob_row(9977, 1100, 247, "Baghdad", 2, "Royal Iraqi Air Force Squadron", "A"),
    ]

    # 606: Saudi Arabia
    oobs[SAUDI_REGION_ID] = [
        ", // Location X,Y, LocName, Quantity, Status, BattNum, BattName, Entrench, Eff, Exp, Special, Str, MaxStr, DaysLeft, Facing, Group#, TargetRole, StatustoBattC, StatustoBattN,Class,Name",
        "&&OOB 606,// Saudi Arabia (1947)",
        _oob_row(2, 1124, 293, "Riyadh", 3, "Saudi Royal Guard & Expeditionary Bn", "A"),
    ]

    return {rid: "\n".join(rows) for rid, rows in oobs.items()}


def _convert_srcw_orbat_file(src_path: pathlib.Path, target_rid: int, valid_units: set[int]) -> str | None:
    """Convert an SRCW *CW.csv OOB file to clean 22-column SR2030 ORBATS48 format."""
    lines = src_path.read_text(encoding="latin-1", errors="ignore").splitlines()
    out_rows: List[str] = [
        ", // Location X,Y, LocName, Quantity, Status, BattNum, BattName, Entrench, Eff, Exp, Special, Str, MaxStr, DaysLeft, Facing, Group#, TargetRole, StatustoBattC, StatustoBattN,Class,Name",
        f"&&OOB {target_rid},// Ported from {src_path.name}",
    ]
    kept = 0
    for ln in lines:
        s = ln.strip()
        if not s or s.startswith("//") or s.startswith("&&") or s.startswith(","):
            continue
        cols = [c.strip() for c in parse_csv_row(ln)]
        if not cols or not cols[0].isdigit():
            continue
        raw_uid = int(cols[0])
        uid = raw_uid if raw_uid in valid_units else SRCW_MISSING_UNIT_MAP.get(raw_uid)
        if uid is None:
            cls_raw = (cols[20].split()[0] if len(cols) > 20 and cols[20] else "0")
            uid = CLASS_FALLBACK_UNIT.get(cls_raw, 2)
        if uid not in valid_units:
            continue

        # Normalize to 22 columns (preserve coordinates/quantities/names where valid)
        row = (cols + [""] * 22)[:22]
        row[0] = str(uid)
        # Ensure coordinates are either both empty or both digits
        if not (row[1].isdigit() and row[2].isdigit()):
            row[1], row[2] = "", ""
        if not row[4]:
            row[4] = "1"
        if row[5] not in ("A", "R", "U", ""):
            row[5] = "A"
        out_rows.append(format_csv_row(row))
        kept += 1

    if kept == 0:
        return None
    return "\n".join(out_rows)


def build_all_oobs() -> Tuple[str, Dict[str, str]]:
    """Build Israel1948.OOB and dict of relative ORBATS48/<file> -> text."""
    valid_units = set(load_vanilla_unit_templates().keys()) | {u.unit_id for u in ISRAELI_UNITS}
    levant = _levant_handcrafted_oobs()
    orbats: Dict[str, str] = {}
    includes: List[str] = ["// Israel 1948 Global Orders of Battle"]

    # First emit our handcrafted 1947 Middle East OOBs
    for rid, content in sorted(levant.items()):
        rel = f"ORBATS48/{rid}.csv"
        orbats[rel] = content
        includes.append(f"#include\t {rel}")

    # Convert all other countries from Supreme Ruler Cold War
    seen_targets = set(levant.keys())
    for f in sorted((SRCW_DIR / "Maps/ORBATS").glob("*CW.csv")):
        m = re.match(r"^(\d+)(?:_(\d+))?CW\.csv$", f.name, re.I)
        if not m:
            continue
        raw_rid = int(m.group(2) if m.group(2) else m.group(1))
        target_rid = SRCW_FILE_REGION_REMAP.get(raw_rid, raw_rid)
        if target_rid in seen_targets:
            continue
        converted = _convert_srcw_orbat_file(f, target_rid, valid_units)
        if converted:
            seen_targets.add(target_rid)
            rel = f"ORBATS48/{f.stem}.csv"
            orbats[rel] = converted
            includes.append(f"#include\t {rel}")

    return "\n".join(includes), orbats
