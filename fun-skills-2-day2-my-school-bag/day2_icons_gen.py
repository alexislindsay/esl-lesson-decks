"""Generate crisp, playful high-res transparent PNG icons for Day 2 PPTX & Backup PDF."""

from pathlib import Path
from PIL import Image, ImageDraw

INK = (30, 41, 59, 255)
BLUE = (59, 130, 246, 255)
INDIGO = (79, 70, 229, 255)
YELLOW = (250, 204, 21, 255)
GREEN = (16, 185, 129, 255)
PINK = (244, 114, 182, 255)
SKY = (56, 189, 248, 255)
RED = (239, 68, 68, 255)
BROWN = (180, 83, 9, 255)
WHITE = (255, 255, 255, 255)


def _new(w=220, h=220):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def build_all_icons(out_dir: Path):
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. Backpack
    im, d = _new()
    d.arc((74, 16, 146, 70), 180, 360, fill=INK, width=8)
    d.rounded_rectangle((22, 72, 52, 178), radius=14, fill=INDIGO, outline=INK, width=6)
    d.rounded_rectangle((168, 72, 198, 178), radius=14, fill=INDIGO, outline=INK, width=6)
    d.rounded_rectangle((42, 46, 178, 198), radius=36, fill=BLUE, outline=INK, width=7)
    d.rounded_rectangle((62, 118, 158, 180), radius=18, fill=YELLOW, outline=INK, width=6)
    d.line([(74, 134), (146, 134)], fill=INK, width=5)
    im.save(out_dir / "bag.png")

    # 2. Ruler
    im, d = _new()
    d.rounded_rectangle((20, 74, 200, 146), radius=12, fill=YELLOW, outline=INK, width=7)
    for tx in range(38, 190, 20):
        d.line([(tx, 74), (tx, 108 if (tx // 20) % 2 == 0 else 96)], fill=INK, width=5)
    im.save(out_dir / "ruler.png")

    # 3. Eraser
    im, d = _new()
    d.rounded_rectangle((24, 62, 196, 158), radius=18, fill=PINK, outline=INK, width=7)
    d.rectangle((126, 65, 193, 155), fill=SKY, outline=INK, width=6)
    im.save(out_dir / "eraser.png")

    # 4. 3 Crayons
    im, d = _new()
    for i, col in enumerate([RED, BLUE, GREEN]):
        x = 34 + i * 56
        d.rectangle((x, 66, x + 38, 196), fill=col, outline=INK, width=6)
        d.polygon([(x, 66), (x + 19, 24), (x + 38, 66)], fill=col, outline=INK)
        d.line([(x, 66), (x + 19, 24), (x + 38, 66)], fill=INK, width=6)
        d.rectangle((x + 3, 102, x + 35, 118), fill=INK)
        d.rectangle((x + 3, 154, x + 35, 170), fill=INK)
    im.save(out_dir / "crayons3.png")

    # 5. Pencil
    im, d = _new()
    d.rounded_rectangle((22, 86, 54, 134), radius=8, fill=PINK, outline=INK, width=6)
    d.rectangle((54, 86, 156, 134), fill=YELLOW, outline=INK, width=6)
    d.polygon([(156, 86), (200, 110), (156, 134)], fill=(245, 212, 168, 255), outline=INK)
    d.line([(156, 86), (200, 110), (156, 134)], fill=INK, width=6)
    d.polygon([(182, 100), (200, 110), (182, 120)], fill=INK)
    im.save(out_dir / "pencil.png")

    # 6. 2 Books
    im, d = _new()
    d.rounded_rectangle((24, 116, 186, 178), radius=10, fill=BLUE, outline=INK, width=6)
    d.line([(36, 148), (176, 148)], fill=WHITE, width=7)
    d.rounded_rectangle((36, 48, 198, 112), radius=10, fill=GREEN, outline=INK, width=6)
    d.line([(48, 80), (188, 80)], fill=WHITE, width=7)
    im.save(out_dir / "books2.png")

    # 7. Apple
    im, d = _new()
    d.ellipse((46, 58, 174, 186), fill=RED, outline=INK, width=7)
    d.line([(110, 62), (116, 26)], fill=BROWN, width=9)
    d.ellipse((118, 24, 164, 52), fill=GREEN, outline=INK, width=5)
    im.save(out_dir / "apple.png")

    # 8. Weather (Sun + Cloud)
    im, d = _new(340, 140)
    d.ellipse((24, 24, 114, 114), fill=YELLOW, outline=INK, width=6)
    d.ellipse((172, 46, 236, 110), fill=SKY, outline=INK, width=6)
    d.ellipse((208, 26, 286, 104), fill=SKY, outline=INK, width=6)
    d.ellipse((256, 50, 314, 108), fill=SKY, outline=INK, width=6)
    d.rectangle((196, 62, 286, 106), fill=SKY)
    d.line([(190, 108), (294, 108)], fill=INK, width=6)
    im.save(out_dir / "weather.png")

    # 9. IN the bag diagram
    im, d = _new(240, 180)
    d.rounded_rectangle((56, 78, 184, 168), radius=24, fill=GREEN, outline=INK, width=6)
    d.rounded_rectangle((76, 118, 164, 152), radius=10, fill=(52, 211, 153, 255), outline=INK, width=5)
    d.rounded_rectangle((106, 18, 134, 96), radius=6, fill=YELLOW, outline=INK, width=5)
    d.polygon([(120, 114), (102, 92), (138, 92)], fill=RED)
    im.save(out_dir / "in_bag.png")

    # 10. ON the desk diagram
    im, d = _new(240, 180)
    d.rounded_rectangle((24, 104, 216, 126), radius=6, fill=BROWN, outline=INK, width=5)
    d.rectangle((42, 126, 58, 170), fill=(120, 53, 15, 255), outline=INK, width=4)
    d.rectangle((182, 126, 198, 170), fill=(120, 53, 15, 255), outline=INK, width=4)
    d.rounded_rectangle((68, 66, 172, 102), radius=8, fill=BLUE, outline=INK, width=5)
    d.line([(78, 84), (162, 84)], fill=WHITE, width=6)
    d.polygon([(120, 62), (104, 42), (136, 42)], fill=RED)
    im.save(out_dir / "on_desk.png")

    # 11. Celebration Star
    im, d = _new()
    import math
    pts = []
    for k in range(10):
        r = 86 if k % 2 == 0 else 40
        a = math.radians(-90 + k * 36)
        pts.append((110 + r * math.cos(a), 112 + r * math.sin(a)))
    d.polygon(pts, fill=YELLOW)
    d.line(pts + [pts[0]], fill=INK, width=6, joint="curve")
    im.save(out_dir / "star.png")

    # 12. Pen
    im, d = _new()
    d.rounded_rectangle((28, 88, 160, 132), radius=14, fill=INDIGO, outline=INK, width=6)
    d.rounded_rectangle((46, 74, 108, 90), radius=6, fill=SKY, outline=INK, width=5)
    d.polygon([(160, 90), (200, 110), (160, 130)], fill=WHITE, outline=INK)
    d.line([(160, 90), (200, 110), (160, 130)], fill=INK, width=6)
    d.polygon([(184, 102), (200, 110), (184, 118)], fill=INK)
    im.save(out_dir / "pen.png")

    # 13. Notebook
    im, d = _new()
    d.rounded_rectangle((44, 30, 186, 192), radius=16, fill=GREEN, outline=INK, width=7)
    d.rounded_rectangle((74, 58, 160, 104), radius=10, fill=WHITE, outline=INK, width=5)
    for ry in range(48, 180, 26):
        d.ellipse((28, ry, 58, ry + 18), fill=YELLOW, outline=INK, width=5)
    im.save(out_dir / "notebook.png")

    # 14. Pencil Case
    im, d = _new()
    d.rounded_rectangle((24, 68, 196, 158), radius=26, fill=PINK, outline=INK, width=7)
    d.line([(36, 98), (184, 98)], fill=INK, width=6)
    d.rounded_rectangle((158, 86, 182, 110), radius=6, fill=YELLOW, outline=INK, width=5)
    im.save(out_dir / "pencil_case.png")

    # 15-16. Human Talking Head Silhouettes Facing Each Other (Right & Left)
    for fname, flip, col in [("talk_right.png", False, (217, 119, 6, 255)), ("talk_left.png", True, (2, 132, 199, 255))]:
        im, d = _new(260, 184)
        pts = [(44, 172), (46, 138), (64, 124), (80, 118), (80, 106), (56, 94), (48, 60),
               (62, 26), (102, 12), (138, 26), (150, 56), (160, 72), (148, 78),
               (148, 86), (130, 92), (148, 98), (144, 112), (118, 118), (118, 126), (146, 140), (152, 172)]
        d.polygon(pts, fill=col, outline=INK)
        d.line(pts + [pts[0]], fill=INK, width=7, joint="curve")
        d.line([(176, 62), (228, 38)], fill=INK, width=10)
        d.line([(180, 90), (240, 90)], fill=INK, width=10)
        d.line([(176, 118), (228, 142)], fill=INK, width=10)
        if flip:
            im = im.transpose(Image.FLIP_LEFT_RIGHT)
        im.save(out_dir / fname)

    # 17. Desk
    im, d = _new()
    d.rounded_rectangle((22, 64, 198, 92), radius=8, fill=BROWN, outline=INK, width=6)
    d.rectangle((36, 92, 56, 188), fill=(146, 64, 14, 255), outline=INK, width=6)
    d.rectangle((164, 92, 184, 188), fill=(146, 64, 14, 255), outline=INK, width=6)
    d.rectangle((56, 92, 164, 128), fill=(217, 119, 6, 255), outline=INK, width=5)
    d.ellipse((104, 106, 116, 118), fill=YELLOW, outline=INK, width=3)
    im.save(out_dir / "desk.png")

    # 18. Chair
    im, d = _new()
    d.rounded_rectangle((56, 28, 164, 96), radius=12, fill=BLUE, outline=INK, width=6)
    d.rounded_rectangle((48, 108, 172, 134), radius=8, fill=SKY, outline=INK, width=6)
    d.rectangle((58, 134, 74, 194), fill=INK)
    d.rectangle((146, 134, 162, 194), fill=INK)
    d.rectangle((66, 96, 80, 110), fill=INK)
    d.rectangle((140, 96, 154, 110), fill=INK)
    im.save(out_dir / "chair.png")

    # 19. Whiteboard / Smartboard
    im, d = _new()
    d.rounded_rectangle((20, 36, 200, 162), radius=12, fill=INDIGO, outline=INK, width=6)
    d.rounded_rectangle((32, 48, 188, 146), radius=6, fill=WHITE, outline=INK, width=5)
    d.line([(48, 76), (132, 76)], fill=BLUE, width=8)
    d.line([(48, 104), (162, 104)], fill=GREEN, width=8)
    d.rectangle((128, 148, 178, 162), fill=YELLOW, outline=INK, width=4)
    im.save(out_dir / "board.png")
    print(f"Generated 19 PNG icons in {out_dir}")


if __name__ == "__main__":
    build_all_icons(Path(__file__).resolve().parent / "assets" / "icons")
