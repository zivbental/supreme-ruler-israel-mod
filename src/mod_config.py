"""Shared DLC configuration and theme palettes for Israel 1948."""

from __future__ import annotations

import json
import pathlib
from typing import Any, Dict

WORKSPACE_ROOT = pathlib.Path(__file__).resolve().parents[1]
CONFIG_PATH = WORKSPACE_ROOT / "mod_config.json"
VANILLA_BACKUP_DIR = WORKSPACE_ROOT / ".vanilla_backup"

FRONTEND_OVERRIDE_FILES = (
    "Graphics/Menu.png",
    "Graphics/BKGND.png",
    "Graphics/Loading/LOADT1.png",
    "Graphics/Skin5/SRBITSK.png",
    "Localize/LOCALEN/Graphics/Skin5/SRBITS5.png",
)

DEFAULT_CONFIG: Dict[str, Any] = {
    "ui_theme": "tactical_blue",
    "color_portraits": True,
    "frontend_override": True,
    "difficulty": "historic",
    "arms_embargo": True,
    "missile_shield_mode": "realistic",
    "starting_treasury_mult": 1.0,
    "map_music": 0,
}

# Theme definitions used by build_ui_skin(), build_styles_csv(), splash, imagery, portraits & Studio UI
THEMES: Dict[str, Dict[str, Any]] = {
    "tactical_blue": {
        "name": "Tactical Blue & Steel",
        "subtitle": "Modern IDF Command HUD",
        "accent_rgb": (48, 152, 232),
        "gold_rgb": (218, 174, 72),
        "panel_rgb": (16, 30, 52),
        "tint_rgb": (0.86, 0.96, 1.15),   # RGB channel multipliers on Skin5
        "styles_fill": "0xFF102038",
        "styles_bord": "0xFF3898E8",
        "styles_sel_bord": "0xFFE6B84C",
        "styles_text": "0xFFEAF2FA",
        "styles_hi_text": "0xFF7FD0FF",
        "styles_sel_text": "0xFFFFD86B",
        "styles_mo_text": "0xFFFFFFFF",
    },
    "desert_gold": {
        "name": "Jerusalem Gold & Desert Command",
        "subtitle": "Levant Grand Strategy Brass & Sand",
        "accent_rgb": (222, 168, 64),
        "gold_rgb": (70, 148, 212),
        "panel_rgb": (36, 30, 22),
        "tint_rgb": (1.10, 1.00, 0.84),
        "styles_fill": "0xFF282016",
        "styles_bord": "0xFFD8A43C",
        "styles_sel_bord": "0xFF4BA3E3",
        "styles_text": "0xFFF7EFE0",
        "styles_hi_text": "0xFFFFCA62",
        "styles_sel_text": "0xFF7AD0FF",
        "styles_mo_text": "0xFFFFFFFF",
    },
    "archival_1948": {
        "name": "1948 Archival War Room",
        "subtitle": "Cold War Vintage Command Briefing",
        "accent_rgb": (212, 148, 56),
        "gold_rgb": (176, 190, 160),
        "panel_rgb": (28, 32, 26),
        "tint_rgb": (1.02, 1.00, 0.88),
        "styles_fill": "0xFF1F241D",
        "styles_bord": "0xFFC89B4B",
        "styles_sel_bord": "0xFFE0B45A",
        "styles_text": "0xFFEBE6D8",
        "styles_hi_text": "0xFFE8C06E",
        "styles_sel_text": "0xFFFFE092",
        "styles_mo_text": "0xFFFFFFFF",
    },
}

SHIELD_MODE_MULTS: Dict[str, float] = {
    "realistic": 1.00,
    "fortress": 1.35,
    "attrition": 0.80,
}

DIFFICULTY_MAP: Dict[str, str] = {
    "sandbox": "1, 1, 1",
    "historic": "2, 2, 2",
    "hardcore": "3, 3, 3",
}


def load_mod_config() -> Dict[str, Any]:
    """Load mod_config.json merged with safe defaults."""
    cfg = dict(DEFAULT_CONFIG)
    if CONFIG_PATH.exists():
        try:
            raw = json.loads(CONFIG_PATH.read_text(encoding="utf-8-sig"))
            if isinstance(raw, dict):
                cfg.update(raw)
        except (OSError, json.JSONDecodeError):
            pass
    if cfg.get("ui_theme") not in THEMES:
        cfg["ui_theme"] = DEFAULT_CONFIG["ui_theme"]
    if cfg.get("difficulty") not in DIFFICULTY_MAP:
        cfg["difficulty"] = DEFAULT_CONFIG["difficulty"]
    if cfg.get("missile_shield_mode") not in SHIELD_MODE_MULTS:
        cfg["missile_shield_mode"] = DEFAULT_CONFIG["missile_shield_mode"]
    try:
        cfg["starting_treasury_mult"] = max(0.25, min(5.0, float(cfg.get("starting_treasury_mult", 1.0))))
    except (TypeError, ValueError):
        cfg["starting_treasury_mult"] = 1.0
    cfg["color_portraits"] = bool(cfg.get("color_portraits", True))
    cfg["frontend_override"] = bool(cfg.get("frontend_override", True))
    cfg["arms_embargo"] = bool(cfg.get("arms_embargo", True))
    try:
        cfg["map_music"] = int(cfg.get("map_music", 0))
    except (TypeError, ValueError):
        cfg["map_music"] = 0
    return cfg


def save_mod_config(updates: Dict[str, Any]) -> Dict[str, Any]:
    """Persist validated mod_config.json updates to workspace root."""
    merged = load_mod_config()
    merged.update(updates)
    CONFIG_PATH.write_text(json.dumps(merged, indent=2) + "\n", encoding="utf-8")
    return load_mod_config()
