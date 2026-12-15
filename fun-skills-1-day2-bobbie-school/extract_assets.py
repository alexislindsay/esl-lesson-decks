"""Extract Meet Bobbie Answer Key crops, 12 Official Cambridge Starters Classroom flashcards, and offline media."""

import shutil
from pathlib import Path
import fitz
from PIL import Image, ImageChops

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets"
FC_OUT = ASSETS / "flashcards"
BOBBIE_OUT = ASSETS / "bobbie"
REPO = BASE_DIR.parent

UPLOAD_DIR = Path(r"C:\Users\Utente\.gemini\antigravity\brain\8cc62e31-6960-4e1e-a6e9-c9047af8d502\.user_uploaded")
FC_PDF_DIR = Path(r"C:\Users\Utente\.gemini\antigravity\brain\8cc62e31-6960-4e1e-a6e9-c9047af8d502\scratch\fc_inspect")


def trim_white(img: Image.Image, pad: int = 10) -> Image.Image:
    rgb = img.convert("RGB")
    bg = Image.new("RGB", rgb.size, (255, 255, 255))
    diff = ImageChops.difference(rgb, bg)
    bbox = diff.getbbox()
    if not bbox:
        return rgb
    x0 = max(0, bbox[0] - pad)
    y0 = max(0, bbox[1] - pad)
    x1 = min(rgb.width, bbox[2] + pad)
    y1 = min(rgb.height, bbox[3] + pad)
    return rgb.crop((x0, y0, x1, y1))


def extract_bobbie():
    BOBBIE_OUT.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(UPLOAD_DIR / "media_1797325653314_d94cbc3f.pdf")
    # Page 3 (idx 2): Answer Key Ex. 1 (Bobbie head + all 9 matching colour lines!)
    p3 = doc[2]
    w, h = p3.rect.width, p3.rect.height
    pix = p3.get_pixmap(matrix=fitz.Matrix(2.2, 2.2), clip=fitz.Rect(w * 0.08, h * 0.264, w * 0.94, h * 0.575))
    pix.save(str(BOBBIE_OUT / "bobbie_ak_ex1.png"))

    # Page 2 (idx 1): Ex. 3 green picture word cards (green, peas, grapes, tree)
    p2 = doc[1]
    pix2 = p2.get_pixmap(matrix=fitz.Matrix(2.2, 2.2), clip=fitz.Rect(w * 0.09, h * 0.445, w * 0.87, h * 0.585))
    pix2.save(str(BOBBIE_OUT / "bobbie_p2_ex3_tiles.png"))

    # Page 1 (idx 0): Bobbie waving mascot (bottom right)
    p1 = doc[0]
    pix3 = p1.get_pixmap(matrix=fitz.Matrix(2.2, 2.2), clip=fitz.Rect(w * 0.72, h * 0.69, w * 0.97, h * 0.94))
    pix3.save(str(BOBBIE_OUT / "bobbie_waving.png"))
    doc.close()
    print("Extracted 3 Meet Bobbie crops.")


def extract_cambridge_flashcards():
    FC_OUT.mkdir(parents=True, exist_ok=True)
    d1 = fitz.open(FC_PDF_DIR / "Flashcards_Pre A1 Starters_part1.pdf")
    d2 = fitz.open(FC_PDF_DIR / "Flashcards_Pre A1 Starters_part2.pdf")

    # (slug, doc_obj, 1-based art page index) — verified against Word list mapping!
    targets = [
        ("bag", d1, 11),
        ("book", d1, 43),
        ("pencil", d2, 58),
        ("rubber", d1, 103),
        ("ruler", d2, 84),
        ("desk", d1, 81),
        ("chair", d1, 65),
        ("board", d1, 37),
        ("bookcase", d1, 45),
        ("cupboard", d1, 79),
        ("computer", d1, 75),
        ("teacher", d2, 124),
    ]

    for slug, doc, pnum in targets:
        page = doc[pnum - 1]
        w, h = page.rect.width, page.rect.height
        # Crop cleanly above the bottom pastel wave ribbon so the object art fills the card HUGE!
        clip = fitz.Rect(w * 0.08, h * 0.08, w * 0.92, h * 0.73)
        pix = page.get_pixmap(matrix=fitz.Matrix(2.0, 2.0), clip=clip)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        img = trim_white(img, pad=14)
        # Fit nicely inside 420x420 crisp JPEG for fast PPTX + HTML embedding!
        img.thumbnail((420, 420), Image.LANCZOS)
        img.save(str(FC_OUT / f"{slug}.jpg"), quality=88, optimize=True)

    d1.close()
    d2.close()
    print(f"Extracted {len(targets)} official Cambridge Starters classroom flashcards.")


def copy_media():
    ASSETS.mkdir(parents=True, exist_ok=True)
    copies = [
        (UPLOAD_DIR / "media_1797325653343_998532a6.mp4", ASSETS / "hello_song.mp4"),
        (REPO / "fun-skills-1-meet-bobbie" / "assets" / "goodbye_chant.mp3", ASSETS / "goodbye_chant.mp3"),
        (REPO / "fun-skills-2-day2-my-school-bag" / "assets" / "thats_my_bag.mp4", ASSETS / "thats_my_bag.mp4"),
        (REPO / "fun-skills-2-day2-my-school-bag" / "assets" / "icons" / "talk_right.png", ASSETS / "talk_right.png"),
        (REPO / "fun-skills-2-day2-my-school-bag" / "assets" / "icons" / "talk_left.png", ASSETS / "talk_left.png"),
        (REPO / "fun-skills-1-meet-bobbie" / "assets" / "play_audio_icon.png", ASSETS / "play_audio_icon.png"),
    ]
    for src, dst in copies:
        if not dst.exists():
            shutil.copy2(src, dst)
    print("Copied offline media & icon assets.")


if __name__ == "__main__":
    extract_bobbie()
    extract_cambridge_flashcards()
    copy_media()
