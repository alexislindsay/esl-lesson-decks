"""Extract official Cambridge flashcards, Page 8/9 crops (mouse, poster, crayon), numbered Page 6 bags, and offline media."""

import shutil
from pathlib import Path
import fitz
from PIL import Image, ImageChops, ImageDraw, ImageFont

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets"
FC_OUT = ASSETS / "flashcards"
REPO = BASE_DIR.parent
UPLOAD_DIR = Path(r"C:\Users\Utente\.gemini\antigravity\brain\8cc62e31-6960-4e1e-a6e9-c9047af8d502\.user_uploaded")
FC_PDF_DIR = Path(r"C:\Users\Utente\.gemini\antigravity\brain\8cc62e31-6960-4e1e-a6e9-c9047af8d502\scratch\fc_inspect")


def trim_white(img: Image.Image, pad: int = 12) -> Image.Image:
    rgb = img.convert("RGB")
    bg = Image.new("RGB", rgb.size, (255, 255, 255))
    bbox = ImageChops.difference(rgb, bg).getbbox()
    if not bbox:
        return rgb
    return rgb.crop((max(0, bbox[0] - pad), max(0, bbox[1] - pad), min(rgb.width, bbox[2] + pad), min(rgb.height, bbox[3] + pad)))


def extract_flashcards():
    FC_OUT.mkdir(parents=True, exist_ok=True)
    d1 = fitz.open(FC_PDF_DIR / "Flashcards_Pre A1 Starters_part1.pdf")
    d2 = fitz.open(FC_PDF_DIR / "Flashcards_Pre A1 Starters_part2.pdf")
    targets = [
        ("computer", d1, 75), ("keyboard", d2, 8), ("bookcase", d1, 45), ("cupboard", d1, 79),
        ("desk", d1, 81), ("chair", d1, 65), ("ruler", d2, 84), ("rubber", d1, 103),
    ]
    for slug, doc, pnum in targets:
        page = doc[pnum - 1]
        w, h = page.rect.width, page.rect.height
        pix = page.get_pixmap(matrix=fitz.Matrix(2.0, 2.0), clip=fitz.Rect(w * 0.08, h * 0.08, w * 0.92, h * 0.73))
        img = trim_white(Image.frombytes("RGB", [pix.width, pix.height], pix.samples), pad=14)
        img.thumbnail((420, 420), Image.LANCZOS)
        img.save(str(FC_OUT / f"{slug}.jpg"), quality=88, optimize=True)
    d1.close()
    d2.close()

    # Crop crisp computer mouse & crayons directly from uploaded Page 9!
    p9 = Image.open(UPLOAD_DIR / "media_1797370781328_5b223719.jpg").convert("RGB")
    pw, ph = p9.size
    mouse = p9.crop((int(pw * 0.175), int(ph * 0.798), int(pw * 0.405), int(ph * 0.898)))
    mouse.thumbnail((420, 420), Image.LANCZOS)
    mouse.save(str(FC_OUT / "mouse.jpg"), quality=90)

    crayon = p9.crop((int(pw * 0.175), int(ph * 0.675), int(pw * 0.415), int(ph * 0.768)))
    crayon.thumbnail((420, 420), Image.LANCZOS)
    crayon.save(str(FC_OUT / "crayon.jpg"), quality=90)

    # Crop poster (girl holding wildlife poster) & classroom wall (photo B) directly from uploaded Page 8!
    p8 = Image.open(UPLOAD_DIR / "media_1797370788386_39e9ea34.jpg").convert("RGB")
    w8, h8 = p8.size
    poster = p8.crop((int(w8 * 0.11), int(h8 * 0.385), int(w8 * 0.295), int(h8 * 0.485)))
    poster.thumbnail((420, 420), Image.LANCZOS)
    poster.save(str(FC_OUT / "poster.jpg"), quality=90)

    wall = p8.crop((int(w8 * 0.43), int(h8 * 0.18), int(w8 * 0.68), int(h8 * 0.35)))
    wall.thumbnail((420, 420), Image.LANCZOS)
    wall.save(str(FC_OUT / "wall.jpg"), quality=90)
    print("Extracted 12 classroom flashcards (8 Cambridge Starters + 4 Student's Book crops).")


def build_numbered_bags():
    """Add big clear 1, 2, 3, 4 numbered badges above the 4 school bags on Page 6 for zero-book notebook listening!"""
    src = Image.open(UPLOAD_DIR / "media_1797370800313_9554b455.png").convert("RGB")
    # Upscale 2x cleanly + add a crisp top header strip for Bag 1..4 badges!
    sw, sh = src.size
    scale = 2
    img = src.resize((sw * scale, sh * scale), Image.LANCZOS)
    nw, nh = img.size
    pad_top = 64
    canvas = Image.new("RGB", (nw, nh + pad_top), (255, 255, 255))
    canvas.paste(img, (0, pad_top))
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 34)
    except Exception:
        font = ImageFont.load_default()
    # X centers aligned over the 4 bags: Pink/Blue (1), Green (2), Orange/Eva (3), Yellow (4)
    centers = [
        (int(nw * 0.175), "1", (219, 39, 119)),
        (int(nw * 0.410), "2", (5, 150, 105)),
        (int(nw * 0.650), "3", (217, 119, 6)),
        (int(nw * 0.875), "4", (202, 138, 4)),
    ]
    for cx, num, col in centers:
        r = 25
        cy = 32
        draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=(30, 27, 75), width=3)
        tw, th = draw.textsize(num, font=font)
        draw.text((cx - tw / 2, cy - th / 2 - 2), num, fill=(255, 255, 255), font=font)
    canvas.save(str(ASSETS / "p6_bags_numbered.png"), optimize=True)
    print("Created p6_bags_numbered.png")


def copy_media():
    ASSETS.mkdir(parents=True, exist_ok=True)
    copies = [
        (REPO / "fun-skills-1-day2-bobbie-school" / "assets" / "hello_song.mp4", ASSETS / "hello_song.mp4"),
        (REPO / "fun-skills-1-meet-bobbie" / "assets" / "goodbye_chant.mp3", ASSETS / "goodbye_chant.mp3"),
        (UPLOAD_DIR / "uploaded_media_1797371048034.mp3", ASSETS / "track2_bags.mp3"),
        (REPO / "fun-skills-2-day2-my-school-bag" / "assets" / "icons" / "talk_right.png", ASSETS / "talk_right.png"),
        (REPO / "fun-skills-2-day2-my-school-bag" / "assets" / "icons" / "talk_left.png", ASSETS / "talk_left.png"),
        (REPO / "fun-skills-1-meet-bobbie" / "assets" / "play_audio_icon.png", ASSETS / "play_audio_icon.png"),
    ]
    for src, dst in copies:
        if not dst.exists():
            shutil.copy2(src, dst)
    print("Copied offline media assets.")


if __name__ == "__main__":
    copy_media()
    extract_flashcards()
    build_numbered_bags()
