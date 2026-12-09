"""Generate 56-frame looping GIF of brown woman's hand drawing, coloring & labeling 4 Favourite Fruits."""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

INK = (30, 41, 59, 255)
PURPLE = (124, 58, 237, 255)
RED = (239, 68, 68, 255)
YELLOW = (250, 204, 21, 255)
GREEN = (34, 197, 94, 255)
GRAPE = (147, 51, 234, 255)
STEM = (120, 53, 15, 255)


def _load_font(size):
    for p in [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def build_favourites_gif(hand_path: Path, gif_path: Path):
    """56-frame looping GIF: 4 boxes (apple, banana, grapes, pear) -> Draw -> Color -> Label."""
    W, H = 640, 380
    hand = Image.open(hand_path).convert("RGBA").resize((180, 180), Image.LANCZOS)
    TIP_X, TIP_Y = 10, 170
    f_step = _load_font(21)
    f_lbl = _load_font(22)

    # 4 worksheet-style boxes (2x2)
    boxes = [
        (36, 66, 306, 208),
        (334, 66, 604, 208),
        (36, 224, 306, 362),
        (334, 224, 604, 362),
    ]
    frames = []
    TOTAL = 56
    for f in range(TOTAL):
        canvas = Image.new("RGBA", (W, H), (255, 254, 247, 255))
        d = ImageDraw.Draw(canvas)
        d.rectangle((6, 6, W - 6, H - 6), outline=PURPLE, width=5)

        if f < 20:
            b_col, b_txt = PURPLE, "1. DRAW 4!"
        elif f < 36:
            b_col, b_txt = (225, 29, 72, 255), "2. COLOR!"
        else:
            b_col, b_txt = (37, 99, 235, 255), "3. LABEL!"
        d.rounded_rectangle((20, 14, 185, 50), radius=15, fill=b_col)
        d.text((38, 19), b_txt, fill=(255, 255, 255, 255), font=f_step)

        for bx0, by0, bx1, by1 in boxes:
            d.rounded_rectangle((bx0, by0, bx1, by1), radius=14, fill=(255, 255, 255, 255), outline=(148, 163, 184, 255), width=3)

        hx, hy = 170, 130

        # Box 1: RED APPLE (f >= 0, colored f >= 21)
        if f >= 0:
            af = RED if f >= 21 else None
            d.ellipse((128, 92, 212, 166), fill=af, outline=INK, width=4)
            d.line([(170, 94), (174, 76)], fill=STEM, width=5)
            d.ellipse((175, 76, 198, 90), fill=GREEN if f >= 21 else None, outline=INK, width=3)
            if f < 5:
                ang = math.radians(f * 72)
                hx, hy = int(170 + 38 * math.cos(ang)), int(130 + 34 * math.sin(ang))

        # Box 2: YELLOW BANANA (curved crescent!) (f >= 5, colored f >= 25)
        if f >= 5:
            bf = YELLOW if f >= 25 else None
            bpts = [
                (416, 134), (434, 154), (464, 160), (496, 150), (520, 126),
                (524, 96), (512, 92), (502, 114), (482, 132), (456, 138), (430, 132),
            ]
            d.polygon(bpts, fill=bf)
            d.line(bpts + [bpts[0]], fill=INK, width=4, joint="curve")
            if 5 <= f < 10:
                t = (f - 5) / 5.0
                hx, hy = int(420 + 96 * t), int(146 - 48 * t)

        # Box 3: PURPLE GRAPES (f >= 10, colored f >= 29)
        if f >= 10:
            gf = GRAPE if f >= 29 else None
            pts = [(150, 254), (170, 254), (190, 254), (160, 274), (180, 274), (170, 294)]
            for gx, gy in pts:
                d.ellipse((gx - 12, gy - 12, gx + 12, gy + 12), fill=gf, outline=INK, width=3)
            d.line([(170, 242), (174, 230)], fill=STEM, width=4)
            if 10 <= f < 15:
                gx, gy = pts[min(len(pts) - 1, f - 10)]
                hx, hy = gx, gy

        # Box 4: GREEN PEAR (f >= 15, colored f >= 33)
        if f >= 15:
            pf = GREEN if f >= 33 else None
            d.ellipse((446, 244, 492, 286), fill=pf, outline=INK, width=4)
            d.ellipse((436, 268, 502, 316), fill=pf, outline=INK, width=4)
            if pf:
                d.ellipse((448, 250, 490, 290), fill=pf)
            d.line([(469, 244), (473, 230)], fill=STEM, width=4)
            if 15 <= f < 20:
                t = (f - 15) / 5.0
                hx, hy = int(450 + 44 * math.sin(t * math.pi)), int(248 + 64 * t)

        # Stage 2 color sweep motion
        if 20 <= f < 24:
            hx, hy = 148 + (f - 20) * 16, 128
        elif 24 <= f < 28:
            hx, hy = 438 + (f - 24) * 18, 130 - (f - 24) * 8
        elif 28 <= f < 32:
            hx, hy = 154 + (f - 28) * 12, 262 + (f - 28) * 8
        elif 32 <= f < 36:
            hx, hy = 452 + (f - 32) * 12, 278

        # Stage 3 labels inside each box
        labels = [
            (36, (140, 174), "apple", RED),
            (40, (430, 174), "banana", (202, 138, 4, 255)),
            (44, (134, 326), "grapes", GRAPE),
            (48, (444, 326), "pear", (21, 128, 61, 255)),
        ]
        for sf, pos, txt, col in labels:
            if f >= sf:
                d.text(pos, txt, fill=col, font=f_lbl)
                if sf <= f < sf + 4:
                    hx, hy = pos[0] + (f - sf) * 20, pos[1] + 20
        if f >= 52:
            hx, hy = 576, 336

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
    base = Path(__file__).resolve().parent
    hand = base.parent / "fun-skills-2-my-school-bag" / "assets" / "brown_hand_pencil.png"
    out = base / "assets" / "draw_4_favourites.gif"
    build_favourites_gif(hand, out)
    print(f"Created {out} ({out.stat().st_size:,} B)")
