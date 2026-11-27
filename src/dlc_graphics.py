"""DLC Visuals Generator: Custom UI Skin4, Styles.csv, DLC Splash, 20 Event Artworks, and 16 Leader Portraits."""

from __future__ import annotations

import pathlib
from typing import Dict, List, Tuple

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

from mod_config import THEMES, WORKSPACE_ROOT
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
    import math
    for offset_deg in (-90, 90):
        pts = []
        for k in range(3):
            ang = math.radians(offset_deg + k * 120)
            pts.append((cx + radius * math.cos(ang), cy + radius * math.sin(ang)))
        draw.polygon(pts, outline=color, width=width)


def build_ui_skin(theme_key: str) -> int:
    """Create non-destructive Skin4 / Skin4c / LOCALEN Skin4 UI atlases from Skin5."""
    theme = THEMES.get(theme_key, THEMES["tactical_blue"])
    r_m, g_m, b_m = theme["tint_rgb"]
    accent = theme["accent_rgb"]

    sheet_pairs: List[Tuple[pathlib.Path, pathlib.Path]] = [
        (SR2030_DIR / "Graphics/Skin5/SRBITSK.png", DIST_DIR / "Graphics/Skin4/SRBITSK.png"),
        (SR2030_DIR / "Localize/LOCALEN/Graphics/Skin5/SRBITS5.png", DIST_DIR / "Localize/LOCALEN/Graphics/Skin4/SRBITS5.png"),
    ]
    for sc in ("6", "9", "A", "G", "H", "I"):
        sheet_pairs.append(
            (SR2030_DIR / f"Graphics/Skin5c/SRBITS{sc}.png", DIST_DIR / f"Graphics/Skin4c/SRBITS{sc}.png")
        )

    count = 0
    for src, dst in sheet_pairs:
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

            # Apply stronger theme grading on low/mid-chroma dark panels & chrome (chroma < 45 & luma < 175)
            luma = rgb.mean(axis=2, keepdims=True)
            mask = ((chroma < 52.0) & (luma < 185.0) & (alpha > 8.0)).astype(np.float32)

            tinted = np.empty_like(rgb)
            tinted[..., 0] = np.clip(rgb[..., 0] * r_m + (accent[0] * 0.045), 0, 255)
            tinted[..., 1] = np.clip(rgb[..., 1] * g_m + (accent[1] * 0.045), 0, 255)
            tinted[..., 2] = np.clip(rgb[..., 2] * b_m + (accent[2] * 0.055), 0, 255)

            out_rgb = rgb * (1.0 - mask) + tinted * mask
            arr[..., :3] = np.clip(out_rgb, 0, 255)
            out_img = Image.fromarray(arr.astype(np.uint8), mode="RGBA")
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
