"""Shared schema parser, constants, and formatting helpers for Supreme Ruler 2030 Israel 1948 mod."""

from __future__ import annotations

import csv
import datetime as dt
import io
import pathlib
import re
from typing import Iterable

WORKSPACE_ROOT = pathlib.Path(__file__).resolve().parents[1]
DIST_DIR = WORKSPACE_ROOT / "dist"

SR2030_DIR = pathlib.Path(r"C:\Program Files (x86)\Steam\steamapps\common\Supreme Ruler 2030")
SRCW_DIR = pathlib.Path(r"C:\Program Files (x86)\Steam\steamapps\common\Supreme Ruler Cold War")

START_DATE = dt.date(1947, 11, 29)
ISRAEL_REGION_ID = 501
PALESTINE_REGION_ID = 599
JORDAN_REGION_ID = 503
EGYPT_REGION_ID = 101
SUEZ_REGION_ID = 109
SYRIA_REGION_ID = 694
LEBANON_REGION_ID = 608
IRAQ_REGION_ID = 602
IRAN_REGION_ID = 601
SAUDI_REGION_ID = 606
TURKEY_REGION_ID = 699
YEMEN_REGION_ID = 696
UK_REGION_ID = 1399
USA_REGION_ID = 2989
USSR_REGION_ID = 889
CZECH_REGION_ID = 1109
FRANCE_REGION_ID = 1699
ITALY_REGION_ID = 1599
GERMANY_REGION_ID = 1499
W_GERMANY_REGION_ID = 1401
E_GERMANY_REGION_ID = 1402
YUGOSLAVIA_REGION_ID = 1004
CYPRUS_REGION_ID = 1116
UAE_REGION_ID = 610
BAHRAIN_REGION_ID = 613
QATAR_REGION_ID = 605
KUWAIT_REGION_ID = 603
MOROCCO_REGION_ID = 104
SUDAN_REGION_ID = 308
LIBYA_REGION_ID = 102
ALGERIA_REGION_ID = 103
TUNISIA_REGION_ID = 106
PAKISTAN_REGION_ID = 910

# Map non-ASCII punctuation to clean cp1252-safe ASCII so SR2030 never displays mojibake
_PUNCT_MAP = str.maketrans({
    "\u2018": "'",
    "\u2019": "'",
    "\u201c": '"',
    "\u201d": '"',
    "\u2013": "-",
    "\u2014": "-",
    "\u2026": "...",
    "\u00a0": " ",
})


def sanitize_ascii(text: str) -> str:
    """Normalize punctuation and strip unsupported characters for cp1252 SR2030 files."""
    cleaned = text.translate(_PUNCT_MAP)
    return cleaned.encode("cp1252", errors="replace").decode("cp1252")


def write_sr_file(rel_path: str | pathlib.Path, content: str, base_dir: pathlib.Path = DIST_DIR) -> pathlib.Path:
    """Write a file into dist/ with strict cp1252 encoding and CRLF line endings."""
    out_path = base_dir / rel_path
    out_path.parent.mkdir(parents=True, exist_ok=True)
    normalized = sanitize_ascii(content).replace("\r\n", "\n").replace("\r", "\n").replace("\n", "\r\n")
    if not normalized.endswith("\r\n"):
        normalized += "\r\n"
    out_path.write_bytes(normalized.encode("cp1252"))
    return out_path


def event_minutes(year: int, month: int, day: int, hour: int = 0) -> int:
    """Convert calendar date to SR2030 &&SEVENTS minutes since 1947-11-29."""
    delta = dt.date(year, month, day) - START_DATE
    if delta.days < 0:
        raise ValueError(f"Date {year}-{month:02d}-{day:02d} precedes scenario start {START_DATE}")
    return delta.days * 1440 + hour * 60


def julian_day_number(year: int, month: int, day: int) -> int:
    """Return astronomical Julian Day Number used by SR2030 BirthDate/electiondate fields."""
    a = (14 - month) // 12
    y = year + 4800 - a
    m = month + 12 * a - 3
    return day + (153 * m + 2) // 5 + 365 * y + y // 4 - y // 100 + y // 400 - 32045


def parse_csv_row(line: str) -> list[str]:
    """Parse one CSV line respecting quoted strings and SR2030 comma-space padding."""
    return next(csv.reader([line], skipinitialspace=True))


def format_csv_row(fields: Iterable[object]) -> str:
    """Serialize fields into SR2030 comma-space CSV style where quotes are preserved when needed."""
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="", quoting=csv.QUOTE_MINIMAL)
    writer.writerow(["" if f is None else str(f) for f in fields])
    return buf.getvalue()


def load_section_rows(path: pathlib.Path, section: str, strip_inline_comment: bool = False) -> tuple[list[str], dict[int, list[str]]]:
    """Load integer-keyed rows from a vanilla SR2030 &&SECTION file."""
    lines = path.read_text(encoding="latin-1", errors="replace").splitlines()
    in_sec = False
    headers: list[str] = []
    rows: dict[int, list[str]] = {}
    for ln in lines:
        s = ln.strip()
        if not in_sec:
            if s.startswith("//"):
                headers.append(ln)
            if s.startswith(section):
                in_sec = True
            continue
        if not s or s.startswith("//"):
            continue
        if s.startswith("&&"):
            break
        code = ln.split("//")[0] if strip_inline_comment else ln
        cols = [c.strip() for c in parse_csv_row(code)]
        if cols and cols[0].isdigit():
            rows[int(cols[0])] = cols
    return headers, rows


def load_vanilla_unit_templates() -> dict[int, list[str]]:
    """Load raw 155-column rows from SR2030 DEFAULT.UNIT keyed by SR5ID."""
    lines = (SR2030_DIR / "Maps/DATA/DEFAULT.UNIT").read_text(encoding="latin-1").splitlines()
    in_sec = False
    out: dict[int, list[str]] = {}
    for ln in lines:
        s = ln.strip()
        if not in_sec:
            if s.startswith("&&UNITS"):
                in_sec = True
            continue
        if not s or s.startswith("//"):
            continue
        if s.startswith("&&"):
            break
        cols = [c.strip() for c in parse_csv_row(ln)]
        if len(cols) >= 155 and cols[0].isdigit():
            out[int(cols[0])] = cols[:155]
    return out


def load_vanilla_ttrx() -> dict[int, tuple[list[str], str]]:
    """Load 33-column rows and short titles from SR2030 DEFAULT.TTRX."""
    lines = (SR2030_DIR / "Maps/DATA/DEFAULT.TTRX").read_text(encoding="latin-1").splitlines()
    in_sec = False
    out: dict[int, tuple[list[str], str]] = {}
    for ln in lines:
        s = ln.strip()
        if not in_sec:
            if s.startswith("&&TTR"):
                in_sec = True
            continue
        if not s or s.startswith("//"):
            continue
        if s.startswith("&&"):
            break
        code, _, comment = ln.partition("//")
        cols = [c.strip() for c in parse_csv_row(code)]
        if cols and cols[0].isdigit():
            # Pad anomalous 4-col rows so every record has full 33 columns if inspected
            while len(cols) < 33:
                cols.append("")
            out[int(cols[0])] = (cols[:33], comment.strip())
    return out


def load_vanilla_pplx() -> dict[int, list[str]]:
    """Load 45-column rows from SR2030 DEFAULT.PPLX."""
    _, rows = load_section_rows(SR2030_DIR / "Maps/DATA/DEFAULT.PPLX", "&&PEOPLE")
    return rows


def load_vanilla_newsitems() -> dict[int, list[str]]:
    """Load 38-column rows from SR2030 DEFAULT.NEWSITEMS."""
    _, rows = load_section_rows(SR2030_DIR / "Maps/DATA/DEFAULT.NEWSITEMS", "&&NEWSITEMS", strip_inline_comment=True)
    return rows


def load_valid_people_picnums() -> set[int]:
    """Return all valid portrait PicNum integers present in Graphics/People/pic*.png."""
    out: set[int] = set()
    for p in (SR2030_DIR / "Graphics/People").glob("pic*.png"):
        m = re.match(r"pic(\d+)\.png", p.name, re.I)
        if m:
            out.add(int(m.group(1)))
    return out


def load_valid_mesh_picnums() -> set[int]:
    """Return all valid 3D mesh PicNum integers in Graphics/Meshes/DEFAULT.PICNUMS."""
    out: set[int] = set()
    for ln in (SR2030_DIR / "Graphics/Meshes/DEFAULT.PICNUMS").read_text(encoding="latin-1").splitlines():
        s = ln.strip()
        if s and s[0].isdigit():
            first = s.split(",")[0].strip()
            if first.isdigit():
                out.add(int(first))
    return out


if __name__ == "__main__":
    units = load_vanilla_unit_templates()
    ttrx = load_vanilla_ttrx()
    pplx = load_vanilla_pplx()
    news = load_vanilla_newsitems()
    pics = load_valid_people_picnums()
    meshes = load_valid_mesh_picnums()
    print(
        f"Loaded vanilla SR2030 schemas: units={len(units)}, ttrx={len(ttrx)}, "
        f"pplx={len(pplx)}, news={len(news)}, people_pics={len(pics)}, meshes={len(meshes)}"
    )
