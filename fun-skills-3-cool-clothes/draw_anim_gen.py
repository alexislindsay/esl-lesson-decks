"""Generate high-res transparent brown woman's hand + looping animated drawing GIF."""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SKIN = (133, 76, 40, 255)
SKIN_HI = (162, 98, 56, 255)
SKIN_SH = (98, 52, 24, 255)
OUTLINE = (62, 31, 14, 255)
NAIL = (242, 168, 184, 255)
GOLD = (250, 204, 21, 255)
SLEEVE = (124, 58, 237, 255)
SLEEVE_DARK = (88, 28, 135, 255)


def _rot_pt(x, y, cx, cy, deg):
    r = math.radians(deg)
    dx, dy = x - cx, y - cy
    return (cx + dx * math.cos(r) - dy * math.sin(r), cy + dx * math.sin(r) + dy * math.cos(r))


def _poly(draw, pts, fill, outline=OUTLINE, width=6):
    draw.polygon(pts, fill=fill)
    if outline:
        draw.line(pts + [pts[0]], fill=outline, width=width, joint="curve")


def _capsule(draw, p1, p2, rad, fill, outline=OUTLINE, width=6):
    x1, y1 = p1
    x2, y2 = p2
    ang = math.atan2(y2 - y1, x2 - x1)
    nx, ny = -math.sin(ang) * rad, math.cos(ang) * rad
    pts = [(x1 + nx, y1 + ny), (x2 + nx, y2 + ny), (x2 - nx, y2 - ny), (x1 - nx, y1 - ny)]
    draw.polygon(pts, fill=fill)
    for px, py in (p1, p2):
        draw.ellipse((px - rad, py - rad, px + rad, py + rad), fill=fill)
    if outline:
        draw.line([(x1 + nx, y1 + ny), (x2 + nx, y2 + ny)], fill=outline, width=width)
        draw.line([(x1 - nx, y1 - ny), (x2 - nx, y2 - ny)], fill=outline, width=width)
        deg = math.degrees(ang)
        draw.arc((x2 - rad, y2 - rad, x2 + rad, y2 + rad), deg - 90, deg + 90, fill=outline, width=width)
        draw.arc((x1 - rad, y1 - rad, x1 + rad, y1 + rad), deg + 90, deg + 270, fill=outline, width=width)


def build_hand_sprite(out_path: Path):
    """Render warm brown woman's hand gripping a yellow pencil, tip anchored at (20, 340)."""
    S = 720  # 2x supersampled -> downscaled to 360x360
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    # Pencil runs from tip (40, 680) up-right to eraser (520, 150)
    tip = (40, 680)
    wood_end = (128, 582)
    shaft_end = (470, 206)
    ferrule_end = (504, 168)
    eraser_end = (536, 134)

    # 1. Back fingers curled gently behind pencil
    _capsule(d, (290, 500), (415, 495), 34, SKIN_SH, OUTLINE, 6)
    _capsule(d, (315, 558), (430, 540), 30, SKIN_SH, OUTLINE, 6)

    # 2. Purple sleeve cuff + wrist + gold bangle (upper-right diagonal)
    _poly(d, [(510, 320), (705, 195), (715, 425), (565, 520)], SLEEVE, SLEEVE_DARK, 7)
    _capsule(d, (430, 425), (565, 355), 74, SKIN, OUTLINE, 6)
    # Gold bracelet bangle on wrist
    _capsule(d, (505, 318), (578, 438), 16, GOLD, (180, 120, 10, 255), 5)

    # 3. Palm & back of hand
    d.ellipse((230, 310, 515, 545), fill=SKIN, outline=OUTLINE, width=6)
    d.ellipse((285, 335, 465, 465), fill=SKIN_HI)  # soft warm highlight

    # 4. Yellow wooden pencil (sits cleanly between fingers & thumb)
    _capsule(d, wood_end, shaft_end, 26, (250, 204, 21, 255), (161, 98, 7, 255), 6)
    _capsule(d, shaft_end, ferrule_end, 27, (203, 213, 225, 255), (100, 116, 139, 255), 5)
    _capsule(d, ferrule_end, eraser_end, 26, (244, 114, 182, 255), (190, 24, 93, 255), 5)
    # Sharpened wood cone & dark graphite tip
    _poly(d, [tip, (110, 562), (148, 598)], (245, 212, 168, 255), (146, 98, 48, 255), 5)
    _poly(d, [tip, (66, 636), (82, 652)], (30, 41, 59, 255), (15, 23, 42, 255), 4)

    # 5. Graceful curved index finger resting along top of pencil
    _capsule(d, (320, 342), (175, 462), 34, SKIN, OUTLINE, 6)
    _capsule(d, (230, 412), (166, 476), 28, SKIN_HI, None, 0)
    # Manicured pink fingernail on index finger
    d.ellipse((142, 460, 188, 502), fill=NAIL, outline=OUTLINE, width=4)

    # 6. Warm thumb wrapping cleanly across front of pencil
    _capsule(d, (355, 445), (218, 515), 38, SKIN, OUTLINE, 6)
    _capsule(d, (325, 452), (242, 496), 24, SKIN_HI, None, 0)
    d.ellipse((188, 496, 234, 538), fill=NAIL, outline=OUTLINE, width=4)

    im = im.resize((360, 360), Image.LANCZOS)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    im.save(out_path)
    return out_path


def _load_font(size):
    for p in [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def build_drawing_gif(hand_path: Path, gif_path: Path):
    """Build 50-frame looping animated GIF of the brown woman's hand drawing & labeling."""
    W, H = 640, 380
    hand = Image.open(hand_path).convert("RGBA").resize((190, 190), Image.LANCZOS)
    TIP_X, TIP_Y = 10, 180  # scaled pencil tip offset inside 190x190 sprite
    f_step = _load_font(22)
    f_lbl = _load_font(23)

    # Path segments: (start_frame, end_frame, kind, coords)
    frames = []
    TOTAL = 54
    for f in range(TOTAL):
        canvas = Image.new("RGBA", (W, H), (255, 253, 245, 255))
        d = ImageDraw.Draw(canvas)
        # Sketchbook paper margin + subtle notebook lines
        for ly in range(56, H - 14, 34):
            d.line([(24, ly), (W - 24, ly)], fill=(226, 232, 240, 255), width=2)
        d.rectangle((8, 8, W - 8, H - 8), outline=(124, 58, 237, 255), width=5)

        # Top visual badge (1 word + icon feel)
        if f < 20:
            badge_col, badge_txt = (124, 58, 237, 255), "1. DRAW!"
        elif f < 34:
            badge_col, badge_txt = (225, 29, 72, 255), "2. COLOR!"
        else:
            badge_col, badge_txt = (37, 99, 235, 255), "3. LABEL!"
        d.rounded_rectangle((20, 16, 175, 52), radius=16, fill=badge_col)
        d.text((40, 21), badge_txt, fill=(255, 255, 255, 255), font=f_step)

        hx, hy = 310, 120  # default hand pencil-tip position

        # --- STAGE 1: DRAW OUTLINE (frames 0..19) ---
        if f >= 0:  # Head & smile
            p = min(1.0, (f + 1) / 5.0)
            d.arc((272, 92, 358, 172), 0, int(360 * p), fill=(30, 41, 59, 255), width=5)
            ang = math.radians(360 * p)
            if f < 5:
                hx, hy = int(315 + 43 * math.cos(ang)), int(132 + 40 * math.sin(ang))
            if f >= 4:
                d.ellipse((295, 118, 305, 128), fill=(30, 41, 59, 255))
                d.ellipse((325, 118, 335, 128), fill=(30, 41, 59, 255))
                d.arc((296, 132, 334, 156), 15, 165, fill=(30, 41, 59, 255), width=4)

        if f >= 5:  # Cap on head
            fill_c = (30, 41, 59, 255) if f >= 21 else None
            d.chord((266, 68, 360, 134), 180, 360, fill=fill_c, outline=(15, 23, 42, 255), width=5)
            d.rounded_rectangle((335, 92, 392, 108), radius=6, fill=fill_c, outline=(15, 23, 42, 255), width=4)
            if 5 <= f < 9:
                t = (f - 5) / 4.0
                hx, hy = int(268 + 120 * t), int(98 - 22 * math.sin(t * math.pi))

        if f >= 9:  # Pirate jacket & legs
            fill_j = (225, 29, 72, 255) if f >= 25 else None
            d.polygon([(268, 172), (362, 172), (382, 272), (248, 272)], fill=fill_j, outline=(15, 23, 42, 255), width=5)
            d.line([(268, 178), (225, 232)], fill=(15, 23, 42, 255), width=6)
            d.line([(362, 178), (408, 232)], fill=(15, 23, 42, 255), width=6)
            if f >= 26:  # gold buttons
                for by in (198, 222, 246):
                    d.ellipse((308, by, 322, by + 12), fill=(250, 204, 21, 255))
            d.line([(290, 272), (288, 318)], fill=(15, 23, 42, 255), width=6)
            d.line([(340, 272), (344, 318)], fill=(15, 23, 42, 255), width=6)
            if 9 <= f < 14:
                t = (f - 9) / 5.0
                hx, hy = int(258 + 118 * t), int(180 + 85 * (t % 0.6))

        if f >= 14:  # Dance shoes
            fill_s = (124, 58, 237, 255) if f >= 29 else None
            d.rounded_rectangle((250, 316, 304, 344), radius=12, fill=fill_s, outline=(15, 23, 42, 255), width=4)
            d.rounded_rectangle((328, 316, 384, 344), radius=12, fill=fill_s, outline=(15, 23, 42, 255), width=4)
            if 14 <= f < 17:
                t = (f - 14) / 3.0
                hx, hy = int(256 + 120 * t), 330

        if f >= 17:  # Skateboard
            fill_b = (37, 99, 235, 255) if f >= 32 else None
            d.rounded_rectangle((402, 232, 488, 256), radius=10, fill=fill_b, outline=(15, 23, 42, 255), width=4)
            d.ellipse((414, 254, 430, 270), fill=(250, 204, 21, 255), outline=(15, 23, 42, 255), width=3)
            d.ellipse((460, 254, 476, 270), fill=(250, 204, 21, 255), outline=(15, 23, 42, 255), width=3)
            if 17 <= f < 20:
                t = (f - 17) / 3.0
                hx, hy = int(406 + 78 * t), 244

        # --- STAGE 2: COLOR SWEEP MOTION (frames 20..33) ---
        if 20 <= f < 24:
            hx, hy = 290 + (f - 20) * 20, 96
        elif 24 <= f < 28:
            hx, hy = 280 + ((f - 24) % 2) * 65, 195 + (f - 24) * 16
        elif 28 <= f < 31:
            hx, hy = 272 + (f - 28) * 35, 328
        elif 31 <= f < 34:
            hx, hy = 415 + (f - 31) * 22, 244

        # --- STAGE 3: ARROWS + SIMPLE A1 LABELS (frames 34..53) ---
        labels = [
            (34, (170, 94), (258, 94), (105, 78), "cap", (15, 23, 42, 255)),
            (38, (170, 218), (252, 218), (82, 202), "jacket", (225, 29, 72, 255)),
            (42, (170, 330), (242, 330), (86, 314), "shoes", (124, 58, 237, 255)),
            (46, (508, 178), (464, 224), (470, 142), "skateboard", (37, 99, 235, 255)),
        ]
        for sf, p1, p2, tpos, txt, col in labels:
            if f >= sf:
                d.line([p1, p2], fill=col, width=5)
                ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
                a1 = (p2[0] - 14 * math.cos(ang - 0.5), p2[1] - 14 * math.sin(ang - 0.5))
                a2 = (p2[0] - 14 * math.cos(ang + 0.5), p2[1] - 14 * math.sin(ang + 0.5))
                d.polygon([p2, a1, a2], fill=col)
                d.text(tpos, txt, fill=col, font=f_lbl)
                if sf <= f < sf + 4:
                    hx, hy = tpos[0] + (f - sf) * 22, tpos[1] + 22
        if f >= 50:
            hx, hy = 550, 325  # hand rests cheerfully to the side on final hold

        canvas.alpha_composite(hand, (hx - TIP_X, hy - TIP_Y))
        frames.append(canvas.convert("P", palette=Image.ADAPTIVE, colors=128))

    frames[0].save(
        gif_path,
        save_all=True,
        append_images=frames[1:],
        duration=[130] * (TOTAL - 4) + [450, 450, 450, 650],
        loop=0,
        optimize=True,
    )
    return gif_path


def build_socks_icon(out_path: Path):
    """Draw a crisp pair of bright red-and-white striped socks for Slide 2 (zero emoji dependency)."""
    im = Image.new("RGBA", (220, 220), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for ox, oy, col in [(25, 18, (225, 29, 72, 255)), (108, 30, (124, 58, 237, 255))]:
        d.rounded_rectangle((ox + 18, oy, ox + 74, oy + 125), radius=14, fill=col, outline=OUTLINE, width=5)
        d.rounded_rectangle((ox, oy + 102, ox + 76, oy + 156), radius=24, fill=col, outline=OUTLINE, width=5)
        for sy in (oy + 22, oy + 46, oy + 70):
            d.rectangle((ox + 21, sy, ox + 71, sy + 12), fill=(255, 255, 255, 255))
        d.ellipse((ox + 3, oy + 106, ox + 36, oy + 152), fill=(250, 204, 21, 255))
    im.save(out_path)
    return out_path


if __name__ == "__main__":
    assets = Path(__file__).resolve().parent / "assets"
    hp = build_hand_sprite(assets / "brown_hand_pencil.png")
    gp = build_drawing_gif(hp, assets / "drawing_demo.gif")
    sp = build_socks_icon(assets / "tiles" / "socks_icon.png")
    print(f"Created {hp} ({hp.stat().st_size:,} B), {gp} ({gp.stat().st_size:,} B), {sp}")
