"""Prepare assets for Class IV C Friday 2-Hour All-in-One Deck (Bag A-D listening + Unit 2 Park + Kite Day Drama)."""

import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets"
REPO = BASE_DIR.parent
DAY3_ASSETS = REPO / "fun-skills-2-day3-unit1-gaps" / "assets"
PARK_ASSETS = REPO / "fun-skills-2-unit2-park" / "assets"
BRAIN_DIR = Path(r"C:\Users\Utente\.gemini\antigravity\brain\af50cdef-6958-4303-87b9-42f578f75d6a")
UPLOAD_CUR = BRAIN_DIR / ".user_uploaded"


def build_abcd_bags():
    """Replace 1-4 badges on p6_bags_numbered.png with crisp A, B, C, D badges (no clash with numbered kids!)."""
    src = Image.open(DAY3_ASSETS / "p6_bags_numbered.png").convert("RGB")
    nw, sh = src.size
    # Strip original 64px top bar that held 1, 2, 3, 4
    body = src.crop((0, 64, nw, sh))
    pad_top = 74
    canvas = Image.new("RGB", (nw, body.height + pad_top), (255, 255, 255))
    canvas.paste(body, (0, pad_top))
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 38)
    except Exception:
        font = ImageFont.load_default()
    badges = [
        (int(nw * 0.175), "A", (219, 39, 119)),
        (int(nw * 0.410), "B", (5, 150, 105)),
        (int(nw * 0.650), "C", (217, 119, 6)),
        (int(nw * 0.875), "D", (202, 138, 4)),
    ]
    for cx, ltr, col in badges:
        r, cy = 29, 37
        draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=(30, 27, 75), width=3)
        tw, th = draw.textsize(ltr, font=font)
        draw.text((cx - tw / 2, cy - th / 2 - 2), ltr, fill=(255, 255, 255), font=font)
    canvas.save(str(ASSETS / "p6_bags_abcd.png"), optimize=True)
    print("Built p6_bags_abcd.png (Bags A, B, C, D).")


def copy_assets():
    (ASSETS / "park_fc").mkdir(parents=True, exist_ok=True)
    (ASSETS / "actions").mkdir(parents=True, exist_ok=True)
    for name in ("hello_song.mp4", "track2_bags.mp3", "goodbye_chant.mp3", "notebook_write.gif", "play_audio_icon.png"):
        src = DAY3_ASSETS / name
        dst = ASSETS / name
        if src.exists() and not dst.exists():
            shutil.copy2(src, dst)
    for fc in (PARK_ASSETS / "park_fc").glob("*.jpg"):
        dst = ASSETS / "park_fc" / fc.name
        if not dst.exists():
            shutil.copy2(fc, dst)
    poster = UPLOAD_CUR / "media_1797545801949_b6ba8790.jpg"
    if poster.exists():
        im = Image.open(poster).convert("RGB")
        im.thumbnail((1280, 720), Image.LANCZOS)
        im.save(str(ASSETS / "kite_day_poster.jpg"), quality=88, optimize=True)
    for slug in ("flying_kite", "riding_bike", "playing_football", "reading_book", "eating_apple", "walking"):
        matches = sorted(BRAIN_DIR.glob(f"action_{slug}*.jpg"))
        if matches:
            im = Image.open(matches[-1]).convert("RGB")
            im.thumbnail((960, 540), Image.LANCZOS)
            im.save(str(ASSETS / "actions" / f"{slug}.jpg"), quality=86, optimize=True)
            print(f"Saved action scene: {slug}.jpg")
    print("Copied shared media, 12 park flashcards, and Kite Day poster.")


if __name__ == "__main__":
    ASSETS.mkdir(parents=True, exist_ok=True)
    copy_assets()
    build_abcd_bags()
