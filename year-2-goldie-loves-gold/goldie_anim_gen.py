"""Generate looping male-hand modeling GIF for Year 2 'My Favourite Colour Crayon!' handout."""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(__file__).resolve().parent
HAND_SRC = BASE_DIR / "assets" / "male_hand_crayon.png"
OUT_GIF = BASE_DIR / "assets" / "draw_crayon_craft.gif"
FONT_B = r"C:\Windows\Fonts\segoeuib.ttf"

INK = (30, 41, 59)
BLUE = (59, 130, 246)
GOLD = (245, 158, 11)
PURPLE = (124, 58, 237)
WHITE = (255, 255, 255)


def _prep_hand(path: Path) -> Image.Image:
    im = Image.open(path).convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if r > 236 and g > 236 and b > 236:
                px[x, y] = (255, 255, 255, 0)
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    im.thumbnail((170, 170), Image.LANCZOS)
    return im


def _draw_sheet_base(d: ImageDraw.Draw, f_sm, f_md, color_pct: float, write_step: int, gold_step: int):
    # Outer mini worksheet card
    d.rounded_rectangle((10, 10, 550, 390), radius=16, fill=WHITE, outline=PURPLE, width=5)
    # Phase badge at top
    if write_step == 0:
        lbl, bc = "1. COLOUR YOUR CRAYON!", (220, 38, 38)
    elif gold_step == 0:
        lbl, bc = "2. WRITE YOUR NAME!", (37, 99, 235)
    else:
        lbl, bc = "3. BONUS: COLOUR IN GOLD!", (217, 119, 6)
    d.rounded_rectangle((22, 20, 310, 52), radius=14, fill=bc)
    d.text((36, 26), lbl, font=f_sm, fill=WHITE)

    # Name & I like lines
    d.text((34, 66), "Hi! I'm _________________", font=f_md, fill=INK)
    d.text((34, 102), "I like __________________", font=f_md, fill=INK)
    if write_step >= 1:
        d.text((126, 63), "Leo!", font=f_md, fill=(37, 99, 235))
    if write_step >= 2:
        d.text((112, 99), "blue!", font=f_md, fill=(37, 99, 235))

    # Big horizontal crayon outline + progressive blue colouring fill!
    x0, y0, x1, y1 = 68, 146, 378, 252
    if color_pct > 0:
        fx = int(x0 + (454 - x0) * color_pct)
        d.rectangle((x0 + 3, y0 + 3, min(fx, x1), y1 - 3), fill=BLUE)
        if fx > x1:
            t_frac = min(1.0, (fx - x1) / 76.0)
            tip_x = x1 + int(76 * t_frac)
            dy = int(38 * t_frac)
            d.polygon([(x1, y0 + 3), (tip_x, y0 + 3 + dy), (tip_x, y1 - 3 - dy), (x1, y1 - 3)], fill=BLUE)
    # Crisp crayon outline & wrapper bands on top
    d.rectangle((x0, y0, x1, y1), outline=INK, width=4)
    d.polygon([(x1, y0), (454, y0 + 38), (454, y1 - 38), (x1, y1)], outline=INK, width=4)
    for bx in [104, 122, 324, 342]:
        d.line([(bx, y0), (bx, y1)], fill=INK, width=4)
    d.ellipse((158, y0 + 18, 288, y1 - 18), fill=WHITE, outline=INK, width=4)

    # Bottom bonus doodles: Star, Classic Bell, Snowman
    d.line([(26, 272), (534, 272)], fill=(203, 213, 225), width=2)
    # Star
    spts = [(115 + (34 if k % 2 == 0 else 15) * math.cos(math.radians(-90 + k * 36)),
             332 + (34 if k % 2 == 0 else 15) * math.sin(math.radians(-90 + k * 36))) for k in range(10)]
    d.polygon(spts, fill=(GOLD if gold_step >= 1 else WHITE), outline=INK)
    d.line(spts + [spts[0]], fill=INK, width=3)
    # Classic Bell
    bx, by = 280, 334
    bpts = [(bx - 16, by - 26), (bx + 16, by - 26), (bx + 24, by + 6), (bx + 34, by + 24), (bx - 34, by + 24), (bx - 24, by + 6)]
    d.polygon(bpts, fill=(GOLD if gold_step >= 2 else WHITE), outline=INK)
    d.line(bpts + [bpts[0]], fill=INK, width=3)
    d.ellipse((bx - 7, by + 22, bx + 7, by + 35), fill=(GOLD if gold_step >= 2 else WHITE), outline=INK, width=3)
    # Snowman with gold hat
    mx = 445
    d.ellipse((mx - 22, 336, mx + 22, 376), fill=WHITE, outline=INK, width=3)
    d.ellipse((mx - 15, 310, mx + 15, 338), fill=WHITE, outline=INK, width=3)
    d.rectangle((mx - 14, 290, mx + 14, 310), fill=(GOLD if gold_step >= 3 else WHITE), outline=INK, width=3)
    d.line([(mx - 22, 310), (mx + 22, 310)], fill=INK, width=3)


def build_crayon_gif():
    hand = _prep_hand(HAND_SRC)
    f_sm = ImageFont.truetype(FONT_B, 17)
    f_md = ImageFont.truetype(FONT_B, 22)
    frames, durs = [], []

    # Step 1: Colour crayon smoothly (10 frames)
    for i in range(1, 11):
        im = Image.new("RGB", (560, 400), WHITE)
        d = ImageDraw.Draw(im)
        pct = i / 10.0
        _draw_sheet_base(d, f_sm, f_md, pct, 0, 0)
        hx = int(68 + 370 * pct) - 10
        hy = 195 + (14 if i % 2 == 0 else -14) - hand.height + 24
        im.paste(hand, (hx, max(0, hy)), hand)
        frames.append(im); durs.append(160)

    # Step 2: Write Leo! & blue! (4 frames)
    for ws, hx, hy in [(1, 155, 65), (1, 185, 65), (2, 140, 102), (2, 175, 102)]:
        im = Image.new("RGB", (560, 400), WHITE)
        _draw_sheet_base(ImageDraw.Draw(im), f_sm, f_md, 1.0, ws, 0)
        im.paste(hand, (hx, max(0, hy - hand.height + 24)), hand)
        frames.append(im); durs.append(360)

    # Step 3: Gold bonus doodles (3 frames + hold frame)
    for gs, hx, hy in [(1, 115, 330), (2, 280, 330), (3, 445, 300)]:
        im = Image.new("RGB", (560, 400), WHITE)
        _draw_sheet_base(ImageDraw.Draw(im), f_sm, f_md, 1.0, 2, gs)
        im.paste(hand, (hx - 10, max(0, hy - hand.height + 24)), hand)
        frames.append(im); durs.append(480)

    # Final clean reveal hold
    im = Image.new("RGB", (560, 400), WHITE)
    _draw_sheet_base(ImageDraw.Draw(im), f_sm, f_md, 1.0, 2, 3)
    frames.append(im); durs.append(1200)

    frames[0].save(OUT_GIF, save_all=True, append_images=frames[1:], duration=durs, loop=0, optimize=True)
    print(f"Generated {OUT_GIF.name} ({len(frames)} frames, {OUT_GIF.stat().st_size:,} B)")


if __name__ == "__main__":
    build_crayon_gif()
