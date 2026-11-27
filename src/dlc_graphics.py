"""DLC Visuals Generator: Custom UI Skin4, Styles.csv, DLC Splash, 20 Event Artworks, and 16 Leader Portraits."""

from __future__ import annotations

import math
import pathlib
from typing import Dict, List, Tuple

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

from mod_config import FRONTEND_OVERRIDE_FILES, THEMES, VANILLA_BACKUP_DIR, WORKSPACE_ROOT
from schema_inspector import DIST_DIR, SR2030_DIR

ASSETS_RAW_DIR = WORKSPACE_ROOT / "assets" / "raw"

# 16 custom portrait IDs (29480..29495) mapped 1:1 to base SR2030 512x96 strips and leader metadata
LEADER_PORTRAIT_SPECS: List[Tuple[int, int, int, bool, str]] = [
    # custom_pic, leader_id, base_sr_pic, is_israeli, label
    (29480, 4500, 24101, True, "Moshe Sharett"),
    (29481, 4501, 24102, True, "Levi Eshkol"),
    (29482, 4502, 24103, True, "Yitzhak Rabin"),
    (29483, 4503, 24104, True, "Shimon Peres"),
    (29484, 4504, 24105, True, "Chaim Weizmann"),
    (29485, 4505, 24106, True, "Yaakov Dori"),
    (29486, 4506, 24107, True, "Yigael Yadin"),
    (29487, 4507, 24108, True, "Moshe Dayan"),
    (29488, 4508, 25120, False, "Amin al-Husseini"),
    (29489, 4509, 25121, False, "Shukri al-Quwatli"),
    (29490, 4510, 25122, False, "Hafez al-Assad"),
    (29491, 4511, 25123, False, "Bechara El Khoury"),
    (29492, 4512, 24109, True, "Ariel Sharon"),
    (29493, 4513, 24110, True, "Ehud Barak"),
    (29494, 4514, 24111, True, "Ehud Olmert"),
    (29495, 4515, 25124, False, "Yasser Arafat"),
]

# 20 DLC Event Illustrations (w009481..w009500): fallback base stem + distinct studio palette & title tag
EVENT_ART_SPECS: Dict[int, Tuple[str, Tuple[int, int, int], str, str]] = {
    9481: ("w009481_raw", (48, 152, 232), "1947-1949", "STATEHOOD & DIPLOMACY"),
    9482: ("w009482_raw", (212, 148, 64), "WAR OF INDEPENDENCE", "IDF GROUND FORCES"),
    9483: ("w009483_raw", (68, 168, 242), "ISRAELI AIR FORCE", "AIR & STRATEGIC STRIKE"),
    9484: ("w009484_raw", (222, 174, 72), "SPECIAL OPERATIONS", "ELITE COMMANDOS"),
    9485: ("w009482_raw", (204, 156, 82), "1948", "JERUSALEM CORRIDOR CONVOY"),
    9486: ("w009483_raw", (232, 164, 72), "1948", "OPERATION BALAK & 101 SQN"),
    9487: ("w009481_raw", (96, 176, 224), "ALIYAH", "INGATHERING OF EXILES"),
    9488: ("w009484_raw", (226, 176, 94), "1956", "OPERATION KADESH & MITLA PASS"),
    9489: ("w009481_raw", (184, 142, 76), "DIMONA", "NEGEV STRATEGIC DETERRENCE"),
    9490: ("w009483_raw", (240, 152, 62), "JUNE 1967", "OPERATION FOCUS"),
    9491: ("w009483_raw", (42, 168, 218), "ISRAELI NAVY", "CHERBOURG & SA'AR FLOTILLA"),
    9492: ("w009482_raw", (196, 128, 72), "OCTOBER 1973", "GOLAN & SUEZ DEFENSE"),
    9493: ("w009481_raw", (72, 192, 156), "DIPLOMACY", "HISTORIC PEACE ACCORDS"),
    9494: ("w009484_raw", (188, 158, 92), "MOSSAD & SHABAK", "CLANDESTINE OPERATIONS"),
    9495: ("w009483_raw", (52, 212, 232), "UNIT 8200", "SIGINT & CYBER WARFARE"),
    9496: ("w009481_raw", (62, 186, 238), "SILICON WADI", "ENERGY & HIGH-TECH BOOM"),
    9497: ("w009483_raw", (255, 196, 68), "IRON DOME & BEAM", "MULTI-TIER MISSILE SHIELD"),
    9498: ("w009483_raw", (92, 166, 240), "21ST CENTURY IAF", "F-35I ADIR & ARMED UAVS"),
    9499: ("w009482_raw", (214, 162, 82), "MODERN IDF", "MERKAVA MK V BARAK"),
    9500: ("w009483_raw", (110, 196, 255), "IRON SHIELD", "EXO-ATMOSPHERIC INTERCEPT"),
}


def _find_raw_image(stem: str) -> pathlib.Path | None:
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        p = ASSETS_RAW_DIR / f"{stem}{ext}"
        if p.exists():
            return p
    matches = sorted(ASSETS_RAW_DIR.glob(f"{stem}*"))
    return matches[0] if matches else None


def _load_font(size: int, bold: bool = True) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\ebrimabd.ttf" if bold else r"C:\Windows\Fonts\ebrima.ttf",
    ]
    for c in candidates:
        if pathlib.Path(c).exists():
            try:
                return ImageFont.truetype(c, size=size)
            except OSError:
                pass
    return ImageFont.load_default()


def _draw_magen_david(draw: ImageDraw.ImageDraw, cx: int, cy: int, radius: int, color: Tuple[int, ...], width: int = 2) -> None:
    """Draw clean vector Star of David emblem centered at (cx, cy)."""
    for offset_deg in (-90, 90):
        pts = []
        for k in range(3):
            ang = math.radians(offset_deg + k * 120)
            pts.append((cx + radius * math.cos(ang), cy + radius * math.sin(ang)))
        draw.polygon(pts, outline=color, width=width)


def _resolve_vanilla_source(rel_path: str) -> pathlib.Path:
    """Read pristine BattleGoat assets from .vanilla_backup first, else SR2030_DIR."""
    backup = VANILLA_BACKUP_DIR / rel_path
    if backup.exists():
        return backup
    return SR2030_DIR / rel_path


def _draw_centered_text(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    text: str,
    font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
    fill: Tuple[int, ...],
    shadow_fill: Tuple[int, ...] = (0, 0, 0, 210),
    shadow_offset: int = 2,
) -> None:
    """Draw text centered at (cx, cy) with a crisp drop shadow."""
    l, t, r, b = draw.textbbox((0, 0), text, font=font)
    tx = cx - (r - l) // 2 - l
    ty = cy - (b - t) // 2 - t
    if shadow_offset:
        draw.text((tx + shadow_offset, ty + shadow_offset), text, font=font, fill=shadow_fill)
    draw.text((tx, ty), text, font=font, fill=fill)


def _grade_theme_rgb(im: Image.Image, theme_key: str) -> Image.Image:
    """Apply consistent theme color grading to an RGB illustration."""
    if theme_key == "archival_1948":
        return ImageOps.colorize(im.convert("L"), (18, 16, 12), (240, 224, 192))
    if theme_key == "tactical_blue":
        graded = ImageEnhance.Contrast(im).enhance(1.12)
        arr = np.asarray(graded, dtype=np.float32)
        arr[..., 0] *= 0.90
        arr[..., 1] *= 0.96
        arr[..., 2] = np.clip(arr[..., 2] * 1.10, 0, 255)
        return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), mode="RGB")
    return ImageEnhance.Color(im).enhance(1.14)


def _compose_dlc_logo(theme_key: str) -> Image.Image:
    """Compose the (724, 410) RGBA DLC Title Emblem for SRBITSK slot 153."""
    theme = THEMES.get(theme_key, THEMES["tactical_blue"])
    accent = theme["accent_rgb"]
    gold = theme["gold_rgb"]
    panel = theme["panel_rgb"]

    w, h = 724, 410
    cx, cy = w // 2, h // 2
    r = 178

    logo = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(logo)

    # Central globe medallion
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*panel, 225), outline=(*gold, 225), width=3)
    d.ellipse((cx - r + 7, cy - r + 7, cx + r - 7, cy + r - 7), outline=(*accent, 185), width=2)

    # Subtle geographic graticule arcs inside medallion
    grid_col = (*accent, 58)
    for rx in (52, 108, 152):
        d.arc((cx - rx, cy - r + 10, cx + rx, cy + r - 10), start=0, end=360, fill=grid_col, width=1)
    for ry in (48, 104):
        d.line([(cx - r + 14, cy - ry), (cx + r - 14, cy - ry)], fill=grid_col, width=1)
        d.line([(cx - r + 14, cy + ry), (cx + r - 14, cy + ry)], fill=grid_col, width=1)
    d.line([(cx, cy - r + 10), (cx, cy + r - 10)], fill=grid_col, width=1)
    d.line([(cx - r + 10, cy), (cx + r - 10, cy)], fill=grid_col, width=1)

    # Center horizontal banner backing so main typography stays razor sharp
    d.rectangle([(24, 118), (w - 24, 290)], fill=(8, 14, 24, 215))
    d.line([(20, 118), (w - 20, 118)], fill=(*gold, 235), width=3)
    d.line([(20, 124), (w - 20, 124)], fill=(*accent, 180), width=1)
    d.line([(20, 284), (w - 20, 284)], fill=(*accent, 180), width=1)
    d.line([(20, 290), (w - 20, 290)], fill=(*gold, 235), width=3)

    # Crest: twin accent pips + centered gold Star of David
    _draw_magen_david(d, cx, 60, 22, (*gold, 245), width=3)
    _draw_magen_david(d, cx, 60, 12, (*accent, 210), width=1)

    f_top = _load_font(54, bold=True)
    f_main = _load_font(70, bold=True)
    f_sub = _load_font(20, bold=True)

    _draw_centered_text(d, cx, 162, "SUPREME RULER", f_top, (245, 248, 255, 255), shadow_offset=3)
    _draw_centered_text(d, cx, 236, "ISRAEL 1948", f_main, (*gold, 255), shadow_offset=3)

    # Bottom subtitle plaque inside medallion
    d.rectangle([(cx - 196, 314), (cx + 196, 344)], fill=(8, 14, 24, 220), outline=(*accent, 190), width=1)
    _draw_centered_text(d, cx, 329, "2030  •  GRAND CAMPAIGN", f_sub, (226, 238, 252, 250), shadow_offset=2)
    return logo


def build_ui_skin(theme_key: str) -> int:
    """Create non-destructive Skin4 / Skin4c / LOCALEN Skin4 UI atlases from pristine Skin5."""
    theme = THEMES.get(theme_key, THEMES["tactical_blue"])
    r_m, g_m, b_m = theme["tint_rgb"]
    accent = theme["accent_rgb"]

    sheet_pairs: List[Tuple[str, pathlib.Path]] = [
        ("Graphics/Skin5/SRBITSK.png", DIST_DIR / "Graphics/Skin4/SRBITSK.png"),
        ("Localize/LOCALEN/Graphics/Skin5/SRBITS5.png", DIST_DIR / "Localize/LOCALEN/Graphics/Skin4/SRBITS5.png"),
    ]
    for sc in ("6", "9", "A", "G", "H", "I"):
        sheet_pairs.append(
            (f"Graphics/Skin5c/SRBITS{sc}.png", DIST_DIR / f"Graphics/Skin4c/SRBITS{sc}.png")
        )

    count = 0
    for src_rel, dst in sheet_pairs:
        src = _resolve_vanilla_source(src_rel)
        dst.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(src) as im:
            rgba = im.convert("RGBA")
            arr = np.asarray(rgba, dtype=np.float32)

            # Separate neutral dark UI chrome vs colorful indicators so pure text/icons stay crisp
            rgb = arr[..., :3]
            max_c = rgb.max(axis=2, keepdims=True)
            min_c = rgb.min(axis=2, keepdims=True)
            chroma = max_c - min_c
            alpha = arr[..., 3:4]

            # Apply stronger theme grading on low/mid-chroma dark panels & chrome
            luma = rgb.mean(axis=2, keepdims=True)
            mask = ((chroma < 52.0) & (luma < 185.0) & (alpha > 8.0)).astype(np.float32)

            tinted = np.empty_like(rgb)
            tinted[..., 0] = np.clip(rgb[..., 0] * r_m + (accent[0] * 0.045), 0, 255)
            tinted[..., 1] = np.clip(rgb[..., 1] * g_m + (accent[1] * 0.045), 0, 255)
            tinted[..., 2] = np.clip(rgb[..., 2] * b_m + (accent[2] * 0.055), 0, 255)

            out_rgb = rgb * (1.0 - mask) + tinted * mask
            arr[..., :3] = np.clip(out_rgb, 0, 255)
            out_img = Image.fromarray(arr.astype(np.uint8), mode="RGBA")
            if src_rel == "Graphics/Skin5/SRBITSK.png":
                out_img.paste(Image.new("RGBA", (724, 410), (0, 0, 0, 0)), (1322, 2))
                logo = _compose_dlc_logo(theme_key)
                out_img.paste(logo, (1322, 2), logo)
            out_img.save(dst, format="PNG")
            count += 1
    return count


def build_styles_csv(theme_key: str) -> str:
    """Create harmonized Israel1948-Styles.csv (&&OBSTYLES) preserving exact 20-column schema."""
    theme = THEMES.get(theme_key, THEMES["tactical_blue"])
    raw_lines = (SR2030_DIR / "INI/Styles.csv").read_text(encoding="latin-1", errors="replace").splitlines()
    out_lines: List[str] = []
    for ln in raw_lines:
        s = ln.strip()
        if not s or s.startswith("//") or s.startswith("&&"):
            out_lines.append(ln)
            continue
        cols = ln.split(",")
        if len(cols) >= 14 and cols[0].strip().isdigit():
            sid = int(cols[0].strip())
            # Harmonize key selection / border / highlight colors on HUD text & list rows without hurting dark/light readability
            if sid in (1, 3):
                cols[9] = theme["styles_sel_bord"]
                cols[10] = theme["styles_bord"]
                cols[11] = theme["styles_hi_text"]
                cols[12] = theme["styles_sel_text"]
                cols[13] = theme["styles_mo_text"]
            elif sid in (0, 2, 4, 5, 6, 7, 8):
                cols[9] = theme["styles_sel_bord"]
                cols[12] = theme["styles_sel_text"]
            out_lines.append(",".join(cols))
        else:
            out_lines.append(ln)
    return "\n".join(out_lines)


def build_dlc_splash(theme_key: str) -> pathlib.Path:
    """Build polished (546, 358) DLC key-art cover splash with typography and emblem."""
    theme = THEMES.get(theme_key, THEMES["tactical_blue"])
    accent = theme["accent_rgb"]
    gold = theme["gold_rgb"]

    src = _find_raw_image("spl0948_raw")
    if src is None:
        raise FileNotFoundError("Missing assets/raw/spl0948_raw.*")

    with Image.open(src) as im:
        base = ImageOps.fit(im.convert("RGB"), (546, 358), method=Image.Resampling.LANCZOS)

    if theme_key == "archival_1948":
        base = ImageOps.colorize(base.convert("L"), (18, 16, 12), (242, 224, 192))
    elif theme_key == "tactical_blue":
        base = ImageEnhance.Contrast(base).enhance(1.12)
    else:
        base = ImageEnhance.Color(base).enhance(1.15)

    canvas = base.convert("RGBA")
    overlay = Image.new("RGBA", (546, 358), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)

    # Bottom cinematic gradient + top subtle bar
    for y in range(215, 358):
        alpha = int(225 * ((y - 215) / 143.0) ** 0.85)
        od.line([(0, y), (546, y)], fill=(8, 14, 24, alpha))
    for y in range(0, 46):
        alpha = int(155 * (1.0 - y / 46.0))
        od.line([(0, y), (546, y)], fill=(8, 14, 24, alpha))

    # Crisp DLC border & top-right Star of David emblem
    od.rectangle([(2, 2), (543, 355)], outline=(*accent, 210), width=2)
    od.rectangle([(6, 6), (539, 351)], outline=(*gold, 115), width=1)
    od.line([(16, 266), (530, 266)], fill=(*gold, 195), width=2)
    _draw_magen_david(od, 508, 30, 14, (*gold, 220), width=2)

    # Typography
    f_tag = _load_font(12, bold=True)
    f_title = _load_font(31, bold=True)
    f_sub = _load_font(15, bold=True)

    od.text((18, 14), "SUPREME RULER 2030  |  GRAND CAMPAIGN EXPANSION", font=f_tag, fill=(*gold, 235))
    od.text((20, 274), "ISRAEL 1948", font=f_title, fill=(246, 250, 255, 255))
    od.text((20, 314), "PARTITION TO STATEHOOD  (1947 - 2035+)", font=f_sub, fill=(*accent, 255))
    od.text((20, 334), "164 UNITS  •  85 TECHS  •  MOSSAD & SHABAK  •  LAYERED ABM SHIELD", font=f_tag, fill=(205, 218, 232, 220))

    composed = Image.alpha_composite(canvas, overlay).convert("RGB")
    dst = DIST_DIR / "Graphics/Splash/spl0948.png"
    dst.parent.mkdir(parents=True, exist_ok=True)
    composed.save(dst, format="PNG")
    return dst


def build_event_imagery(theme_key: str) -> int:
    """Build all 20 cohesive (1024, 1024) DLC event artworks w009481..w009500.jpg."""
    theme = THEMES.get(theme_key, THEMES["tactical_blue"])
    dst_dir = DIST_DIR / "Graphics/Imagery"
    dst_dir.mkdir(parents=True, exist_ok=True)

    f_era = _load_font(22, bold=True)
    f_cat = _load_font(30, bold=True)

    count = 0
    for img_id, (fallback_stem, badge_rgb, era_tag, cat_tag) in sorted(EVENT_ART_SPECS.items()):
        own_raw = _find_raw_image(f"w00{img_id}_raw")
        used_own = own_raw is not None
        src = own_raw if own_raw is not None else _find_raw_image(fallback_stem)
        if src is None:
            raise FileNotFoundError(f"No raw image source for w00{img_id}")

        with Image.open(src) as im:
            work = ImageOps.fit(im.convert("RGB"), (1024, 1024), method=Image.Resampling.LANCZOS)

        # Distinguish studio-composed secondary artworks when bespoke raw wasn't generated
        if not used_own:
            crop_shift = (img_id % 5) * 28
            if crop_shift:
                crop_box = (crop_shift, crop_shift // 2, 1024 - crop_shift // 2, 1024 - crop_shift)
                work = work.crop(crop_box).resize((1024, 1024), Image.Resampling.LANCZOS)
            arr = np.asarray(work, dtype=np.float32)
            # Subtle thematic color wash toward badge color so each event series feels distinct
            tint = np.array(badge_rgb, dtype=np.float32)
            arr = arr * 0.80 + tint * 0.20
            work = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), mode="RGB")
            work = ImageEnhance.Contrast(work).enhance(1.12)

        if theme_key == "archival_1948" and img_id < 9494:
            work = ImageOps.colorize(work.convert("L"), (18, 16, 12), (240, 224, 192))

        rgba = work.convert("RGBA")
        ov = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)

        # Clean studio bottom ribbon & thin frame
        for y in range(880, 1024):
            alpha = int(205 * ((y - 880) / 144.0))
            od.line([(0, y), (1024, y)], fill=(8, 12, 20, alpha))

        od.rectangle([(6, 6), (1017, 1017)], outline=(*badge_rgb, 185), width=3)
        od.line([(28, 938), (996, 938)], fill=(*badge_rgb, 210), width=3)
        od.text((32, 902), era_tag, font=f_era, fill=(*badge_rgb, 240))
        od.text((32, 952), cat_tag, font=f_cat, fill=(242, 248, 255, 245))
        _draw_magen_david(od, 976, 974, 20, (*theme["gold_rgb"], 210), width=2)

        final = Image.alpha_composite(rgba, ov).convert("RGB")
        final.save(dst_dir / f"w00{img_id}.jpg", format="JPEG", quality=90)
        count += 1
    return count


def build_leader_portraits(theme_key: str, color_portraits: bool) -> int:
    """Build 16 custom (512, 96) RGBA portrait strips pic29480..pic29495.png."""
    theme = THEMES.get(theme_key, THEMES["tactical_blue"])
    dst_dir = DIST_DIR / "Graphics/People"
    dst_dir.mkdir(parents=True, exist_ok=True)

    count = 0
    for custom_pic, leader_id, base_sr_pic, is_isr, _label in LEADER_PORTRAIT_SPECS:
        raw_p = _find_raw_image(f"leader_{leader_id}")
        if raw_p is not None:
            with Image.open(raw_p) as im:
                cell = ImageOps.fit(im.convert("RGBA"), (128, 96), method=Image.Resampling.LANCZOS)
            strip = Image.new("RGBA", (512, 96), (0, 0, 0, 0))
            for idx, b_factor in enumerate((1.0, 1.08, 0.94, 0.85)):
                frame = ImageEnhance.Brightness(cell).enhance(b_factor)
                strip.paste(frame, (idx * 128, 0))
        else:
            src_strip = SR2030_DIR / f"Graphics/People/pic{base_sr_pic}.png"
            with Image.open(src_strip) as im:
                strip = im.convert("RGBA")
                if strip.size != (512, 96):
                    strip = strip.resize((512, 96), Image.Resampling.LANCZOS)

        # Studio polish: slight sharpness + national border trim per 128x96 portrait cell
        rgb_part = strip.convert("RGB")
        if not color_portraits or theme_key == "archival_1948":
            rgb_part = ImageOps.colorize(rgb_part.convert("L"), (20, 18, 14), (240, 228, 204))
        else:
            rgb_part = ImageEnhance.Color(rgb_part).enhance(1.12)
            rgb_part = ImageEnhance.Contrast(rgb_part).enhance(1.08)

        alpha_ch = strip.split()[3]
        out_strip = rgb_part.convert("RGBA")
        out_strip.putalpha(alpha_ch)

        border_rgb = theme["accent_rgb"] if is_isr else theme["gold_rgb"]
        bd = ImageDraw.Draw(out_strip)
        for frame_i in range(4):
            x0 = frame_i * 128
            bd.rectangle([(x0 + 1, 1), (x0 + 126, 94)], outline=(*border_rgb, 190), width=2)

        out_strip.save(dst_dir / f"pic{custom_pic}.png", format="PNG")
        count += 1
    return count


def _make_menu_card(
    art_src: pathlib.Path,
    label: str,
    theme_key: str,
    state: str,
    ribbon_text: str | None = None,
) -> Image.Image:
    """Create a (180, 260) RGBA main-menu button card matching Bitmaps.csv row 826."""
    theme = THEMES.get(theme_key, THEMES["tactical_blue"])
    accent = theme["accent_rgb"]
    gold = theme["gold_rgb"]
    panel = theme["panel_rgb"]

    card = Image.new("RGBA", (180, 260), (0, 0, 0, 0))
    # Leave 2px transparent outer gutter around (2, 2, 178, 258) -> 176x256 body
    bw, bh = 176, 256
    with Image.open(art_src) as im:
        art = ImageOps.fit(im.convert("RGB"), (bw, bh), method=Image.Resampling.LANCZOS)

    art = _grade_theme_rgb(art, theme_key)
    if state == "disabled":
        art = ImageOps.grayscale(art).convert("RGB")
        art = ImageEnhance.Brightness(art).enhance(0.55)
        art = ImageEnhance.Contrast(art).enhance(0.95)
    elif state == "hover":
        art = ImageEnhance.Brightness(art).enhance(1.16)
        art = ImageEnhance.Contrast(art).enhance(1.12)
    else:
        art = ImageEnhance.Brightness(art).enhance(0.92)

    body = art.convert("RGBA")
    ov = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    # Bottom footer gradient + solid label plaque
    for y in range(bh - 78, bh):
        alpha = int(230 * ((y - (bh - 78)) / 78.0))
        d.line([(0, y), (bw, y)], fill=(8, 12, 20, alpha))

    footer_fill = (*panel, 232) if state != "disabled" else (24, 26, 30, 235)
    d.rectangle([(4, bh - 44), (bw - 5, bh - 5)], fill=footer_fill)

    if state == "hover":
        outer_c = (*gold, 250)
        inner_c = (*accent, 235)
        line_c = (*gold, 240)
        txt_c = (*gold, 255)
    elif state == "disabled":
        outer_c = (96, 102, 112, 210)
        inner_c = (68, 74, 84, 180)
        line_c = (110, 116, 124, 180)
        txt_c = (176, 182, 190, 230)
    else:
        outer_c = (*accent, 215)
        inner_c = (*gold, 150)
        line_c = (*accent, 200)
        txt_c = (242, 248, 255, 255)

    if ribbon_text and state != "disabled":
        d.rectangle([(6, 8), (bw - 7, 27)], fill=(*gold, 235))
        _draw_centered_text(d, bw // 2, 17, ribbon_text, _load_font(11, bold=True), (14, 18, 26, 255), shadow_offset=0)

    d.line([(4, bh - 44), (bw - 5, bh - 44)], fill=line_c, width=2)
    d.rectangle([(0, 0), (bw - 1, bh - 1)], outline=outer_c, width=2)
    d.rectangle([(3, 3), (bw - 4, bh - 4)], outline=inner_c, width=1)

    _draw_centered_text(d, bw // 2, bh - 25, label, _load_font(16, bold=True), txt_c, shadow_offset=2)

    composed = Image.alpha_composite(body, ov)
    card.paste(composed, (2, 2), composed)
    return card


def build_frontend_override(theme_key: str) -> int:
    """Build all 5 reversible Option A front-end files in dist/ (read vanilla sources cleanly)."""
    theme = THEMES.get(theme_key, THEMES["tactical_blue"])
    accent = theme["accent_rgb"]
    gold = theme["gold_rgb"]
    panel = theme["panel_rgb"]

    splash_raw = _find_raw_image("spl0948_raw")
    art97 = _find_raw_image("w009497_raw") or splash_raw
    art99 = _find_raw_image("w009499_raw") or splash_raw
    if splash_raw is None or art97 is None or art99 is None:
        raise FileNotFoundError("Missing raw imagery assets in assets/raw/ for front-end override")

    # 1. Graphics/Menu.png (2048x2048 RGB)
    menu_dst = DIST_DIR / "Graphics/Menu.png"
    menu_dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(splash_raw) as im:
        menu_rgb = ImageOps.fit(im.convert("RGB"), (2048, 2048), method=Image.Resampling.LANCZOS)
    menu_rgb = ImageEnhance.Brightness(_grade_theme_rgb(menu_rgb, theme_key)).enhance(0.84)
    menu_rgba = menu_rgb.convert("RGBA")
    ov = Image.new("RGBA", (2048, 2048), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for y in range(0, 760):
        alpha = int(175 * (1.0 - y / 760.0) ** 1.1)
        od.line([(0, y), (2048, y)], fill=(*panel, alpha))
    for y in range(1260, 2048):
        alpha = int(205 * ((y - 1260) / 788.0) ** 0.9)
        od.line([(0, y), (2048, y)], fill=(8, 12, 22, alpha))
    od.line([(96, 1324), (1952, 1324)], fill=(*gold, 150), width=3)
    od.line([(96, 2006), (1952, 2006)], fill=(*accent, 145), width=2)
    Image.alpha_composite(menu_rgba, ov).convert("RGB").save(menu_dst, format="PNG")

    # 2. Graphics/BKGND.png (1024x1024 RGB)
    bkgnd_dst = DIST_DIR / "Graphics/BKGND.png"
    with Image.open(art97) as im:
        bg_rgb = ImageOps.fit(im.convert("RGB"), (1024, 1024), method=Image.Resampling.LANCZOS)
    bg_rgb = _grade_theme_rgb(bg_rgb, theme_key)
    bg_arr = np.asarray(bg_rgb, dtype=np.float32) * 0.34 + np.array(panel, dtype=np.float32) * 0.66
    bg_rgba = Image.fromarray(np.clip(bg_arr, 0, 255).astype(np.uint8), mode="RGB").convert("RGBA")
    bg_ov = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    bg_d = ImageDraw.Draw(bg_ov)
    for gxy in range(0, 1024, 32):
        bg_d.line([(gxy, 0), (gxy, 1024)], fill=(*accent, 24), width=1)
        bg_d.line([(0, gxy), (1024, gxy)], fill=(*accent, 24), width=1)
    _draw_magen_david(bg_d, 916, 916, 56, (*gold, 42), width=3)
    Image.alpha_composite(bg_rgba, bg_ov).convert("RGB").save(bkgnd_dst, format="PNG")

    # 3. Graphics/Loading/LOADT1.png (2048x2048 RGB)
    load_dst = DIST_DIR / "Graphics/Loading/LOADT1.png"
    load_dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(art99) as im:
        load_rgb = ImageOps.fit(im.convert("RGB"), (2048, 2048), method=Image.Resampling.LANCZOS)
    load_rgb = ImageEnhance.Brightness(_grade_theme_rgb(load_rgb, theme_key)).enhance(0.92)
    load_rgba = load_rgb.convert("RGBA")
    lov = Image.new("RGBA", (2048, 2048), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lov)
    # Place title banner in the widescreen-safe middle-lower band (y=1300..1690)
    for y in range(1220, 1780):
        dist_center = abs(y - 1500) / 280.0
        alpha = int(218 * max(0.0, 1.0 - dist_center ** 1.6))
        ld.line([(0, y), (2048, y)], fill=(8, 14, 24, alpha))
    ld.line([(160, 1344), (1888, 1344)], fill=(*gold, 210), width=4)
    ld.line([(160, 1656), (1888, 1656)], fill=(*accent, 195), width=3)
    _draw_magen_david(ld, 1812, 1500, 62, (*gold, 210), width=4)
    _draw_centered_text(ld, 1024, 1388, "SUPREME RULER 2030   |   GRAND CAMPAIGN EXPANSION", _load_font(30, bold=True), (*gold, 245), shadow_offset=3)
    _draw_centered_text(ld, 1024, 1492, "ISRAEL 1948", _load_font(96, bold=True), (248, 250, 255, 255), shadow_offset=4)
    _draw_centered_text(ld, 1024, 1602, "PARTITION TO STATEHOOD (1947 - 2035+)   •   LOADING THEATRE", _load_font(34, bold=True), (*accent, 255), shadow_offset=3)
    Image.alpha_composite(load_rgba, lov).convert("RGB").save(load_dst, format="PNG")

    # 4. Graphics/Skin5/SRBITSK.png (2048x2048 RGBA) — replace slot 153 logo cleanly
    srk_dst = DIST_DIR / "Graphics/Skin5/SRBITSK.png"
    srk_dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(_resolve_vanilla_source("Graphics/Skin5/SRBITSK.png")) as im:
        srk = im.convert("RGBA")
    srk.paste(Image.new("RGBA", (724, 410), (0, 0, 0, 0)), (1322, 2))
    logo = _compose_dlc_logo(theme_key)
    srk.paste(logo, (1322, 2), logo)
    srk.save(srk_dst, format="PNG")

    # 5. Localize/LOCALEN/Graphics/Skin5/SRBITS5.png (2048x2048 RGBA) — replace 5 main menu cards
    sr5_dst = DIST_DIR / "Localize/LOCALEN/Graphics/Skin5/SRBITS5.png"
    sr5_dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(_resolve_vanilla_source("Localize/LOCALEN/Graphics/Skin5/SRBITS5.png")) as im:
        sr5 = im.convert("RGBA")

    card_specs = [
        ("TUTORIAL", _find_raw_image("w009486_raw") or splash_raw, None),
        ("SANDBOX", splash_raw, "ISRAEL 1948"),
        ("LOAD", _find_raw_image("w009494_raw") or art97, None),
        ("ONLINE", _find_raw_image("w009495_raw") or art97, None),
        ("CAMPAIGN", art99, None),
    ]
    clear_box = Image.new("RGBA", (180, 260), (0, 0, 0, 0))
    for idx, (lbl, art_path, ribbon) in enumerate(card_specs):
        nx = 2 + idx * 182
        dx = 912 + idx * 182
        for state, x_pos, y_pos in (
            ("normal", nx, 1524),
            ("hover", nx, 1786),
            ("disabled", dx, 1524),
        ):
            card_im = _make_menu_card(art_path, lbl, theme_key, state, ribbon_text=ribbon)
            sr5.paste(clear_box, (x_pos, y_pos))
            sr5.paste(card_im, (x_pos, y_pos), card_im)
    sr5.save(sr5_dst, format="PNG")

    return len(FRONTEND_OVERRIDE_FILES)
