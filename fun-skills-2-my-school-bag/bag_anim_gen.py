"""Generate looping animated GIF of brown woman's hand drawing & labeling My School Bag."""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

INK = (30, 41, 59, 255)
PURPLE = (124, 58, 237, 255)
BLUE = (59, 130, 246, 255)
BLUE_DARK = (37, 99, 235, 255)
YELLOW = (250, 204, 21, 255)
GREEN = (16, 185, 129, 255)
PINK = (244, 114, 182, 255)
SKY = (56, 189, 248, 255)
AMBER = (217, 119, 6, 255)


def _load_font(size):
    for p in [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def _arrow(d, p1, p2, col, width=5):
    d.line([p1, p2], fill=col, width=width)
    ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    a1 = (p2[0] - 13 * math.cos(ang - 0.5), p2[1] - 13 * math.sin(ang - 0.5))
    a2 = (p2[0] - 13 * math.cos(ang + 0.5), p2[1] - 13 * math.sin(ang + 0.5))
    d.polygon([p2, a1, a2], fill=col)


def build_school_bag_gif(hand_path: Path, gif_path: Path):
    """58-frame looping GIF: 1. DRAW -> 2. COLOR -> 3. WRITE (bag, notebook, eraser, 3 pencils)."""
    W, H = 640, 380
    hand = Image.open(hand_path).convert("RGBA").resize((190, 190), Image.LANCZOS)
    TIP_X, TIP_Y = 10, 180
    f_step = _load_font(22)
    f_lbl = _load_font(22)

    frames = []
    TOTAL = 58
    for f in range(TOTAL):
        canvas = Image.new("RGBA", (W, H), (255, 254, 247, 255))
        d = ImageDraw.Draw(canvas)

        # Cream lined notebook paper + purple border (matches Slide 6!)
        for ly in range(56, H - 14, 34):
            d.line([(24, ly), (W - 24, ly)], fill=(226, 232, 240, 255), width=2)
        d.rectangle((8, 8, W - 8, H - 8), outline=PURPLE, width=5)

        if f < 23:
            b_col, b_txt = PURPLE, "1. DRAW!"
        elif f < 38:
            b_col, b_txt = (225, 29, 72, 255), "2. COLOR!"
        else:
            b_col, b_txt = BLUE_DARK, "3. LABEL!"
        d.rounded_rectangle((20, 16, 175, 52), radius=16, fill=b_col)
        d.text((38, 21), b_txt, fill=(255, 255, 255, 255), font=f_step)

        hx, hy = 180, 180

        # --- ITEM 1: SCHOOL BAG (BACKPACK) on left (frames 0..8, colored at f>=23) ---
        if f >= 0:
            bag_fill = BLUE if f >= 24 else None
            pkt_fill = YELLOW if f >= 26 else None
            # Handle loop
            d.arc((105, 86, 169, 134), 180, 360, fill=INK, width=5)
            # Straps
            d.rounded_rectangle((46, 140, 74, 248), radius=12, fill=BLUE_DARK if f >= 24 else None, outline=INK, width=4)
            d.rounded_rectangle((200, 140, 228, 248), radius=12, fill=BLUE_DARK if f >= 24 else None, outline=INK, width=4)
            # Main backpack body
            d.rounded_rectangle((64, 114, 210, 276), radius=34, fill=bag_fill, outline=INK, width=5)
            if f >= 4:
                # Front pocket + zipper
                d.rounded_rectangle((84, 188, 190, 258), radius=16, fill=pkt_fill, outline=INK, width=4)
                d.line([(96, 204), (178, 204)], fill=INK, width=4)
                d.ellipse((131, 198, 143, 210), fill=YELLOW if f >= 26 else INK)
            if f < 8:
                t = f / 7.0
                hx, hy = int(75 + 130 * math.sin(t * math.pi)), int(115 + 145 * t)

        # --- ITEM 2: A NOTEBOOK (top middle, frames 8..13, colored at f>=28) ---
        if f >= 8:
            nb_fill = GREEN if f >= 29 else None
            d.rounded_rectangle((268, 88, 356, 188), radius=10, fill=nb_fill, outline=INK, width=5)
            # Spiral rings
            for sy in range(100, 180, 18):
                d.ellipse((258, sy, 276, sy + 10), fill=(255, 255, 255, 255), outline=INK, width=3)
            # White cover label
            d.rounded_rectangle((286, 112, 342, 144), radius=6, fill=(255, 255, 255, 255), outline=INK, width=3)
            if 8 <= f < 13:
                t = (f - 8) / 5.0
                hx, hy = int(268 + 88 * t), int(92 + 90 * ((f - 8) % 2))

        # --- ITEM 3: AN ERASER (bottom middle, frames 13..17, colored at f>=32) ---
        if f >= 13:
            er1 = PINK if f >= 32 else None
            er2 = SKY if f >= 33 else None
            d.rounded_rectangle((264, 224, 358, 274), radius=10, fill=er1, outline=INK, width=5)
            d.rectangle((318, 226, 356, 272), fill=er2, outline=INK, width=4)
            if 13 <= f < 17:
                t = (f - 13) / 4.0
                hx, hy = int(268 + 86 * t), 248

        # --- ITEM 4: THREE PENCILS (right, frames 17..22, colored at f>=35) ---
        if f >= 17:
            n_pencils = min(3, (f - 17) // 2 + 1)
            for pi in range(n_pencils):
                px = 416 + pi * 36
                p_fill = YELLOW if f >= 35 else None
                e_fill = PINK if f >= 36 else None
                d.rectangle((px, 126, px + 20, 238), fill=p_fill, outline=INK, width=4)
                d.rounded_rectangle((px, 108, px + 20, 128), radius=4, fill=e_fill, outline=INK, width=3)
                d.polygon([(px, 238), (px + 20, 238), (px + 10, 266)], fill=(245, 212, 168, 255) if f >= 35 else None, outline=INK)
                d.polygon([(px + 6, 254), (px + 14, 254), (px + 10, 266)], fill=INK)
            if 17 <= f < 23:
                t = (f - 17) / 6.0
                hx, hy = int(420 + 82 * t), int(130 + 125 * ((f - 17) % 2))

        # --- STAGE 2: COLOR SWEEP MOTION (frames 23..37) ---
        if 23 <= f < 28:
            hx, hy = 95 + ((f - 23) % 2) * 85, 145 + (f - 23) * 22
        elif 28 <= f < 32:
            hx, hy = 285 + ((f - 28) % 2) * 52, 108 + (f - 28) * 18
        elif 32 <= f < 35:
            hx, hy = 278 + (f - 32) * 28, 248
        elif 35 <= f < 38:
            hx, hy = 426 + (f - 35) * 34, 185

        # --- STAGE 3: CLEAN LABELS + ARROWS (frames 38..57) ---
        labels = [
            (38, (136, 310), (136, 280), (76, 316), "my bag", BLUE_DARK),
            (42, (312, 62), (312, 86), (254, 34), "a notebook", (5, 150, 105, 255)),
            (46, (312, 310), (312, 278), (262, 316), "an eraser", (219, 39, 119, 255)),
            (50, (462, 310), (462, 272), (402, 316), "three pencils", AMBER),
        ]
        for sf, p1, p2, tpos, txt, col in labels:
            if f >= sf:
                _arrow(d, p1, p2, col)
                d.text(tpos, txt, fill=col, font=f_lbl)
                if sf <= f < sf + 4:
                    hx, hy = tpos[0] + (f - sf) * 26, tpos[1] + 22
        if f >= 54:
            hx, hy = 562, 326

        canvas.alpha_composite(hand, (hx - TIP_X, hy - TIP_Y))
        frames.append(canvas.convert("P", palette=Image.ADAPTIVE, colors=128))

    frames[0].save(
        gif_path,
        save_all=True,
        append_images=frames[1:],
        duration=[130] * (TOTAL - 4) + [450, 450, 450, 700],
        loop=0,
        optimize=True,
    )
    return gif_path


if __name__ == "__main__":
    assets = Path(__file__).resolve().parent / "assets"
    gp = build_school_bag_gif(assets / "brown_hand_pencil.png", assets / "draw_school_bag.gif")
    print(f"Created {gp} ({gp.stat().st_size:,} B)")
