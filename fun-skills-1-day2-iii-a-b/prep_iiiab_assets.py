"""Copy shared media and draw a crisp, unmistakable pink-red raspberry PNG for Classes III A & III B Day 2."""

import shutil
from pathlib import Path
from PIL import Image, ImageDraw

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

REPO = BASE_DIR.parent
SRC_FS1 = REPO / "fun-skills-1-day2-bobbie-school" / "assets"
SRC_IVC = REPO / "fun-skills-2-day3-unit1-gaps" / "assets"


def draw_raspberry(out_path: Path):
    """Draw a bright, unmistakable pink-red clustered raspberry with green leafy crown."""
    im = Image.new("RGBA", (220, 220), (255, 255, 255, 0))
    d = ImageDraw.Draw(im)
    # Green calyx / crown leaves at top
    d.polygon([(110, 48), (62, 24), (82, 58)], fill=(22, 163, 74, 255), outline=(20, 83, 45, 255))
    d.polygon([(110, 48), (158, 24), (138, 58)], fill=(22, 163, 74, 255), outline=(20, 83, 45, 255))
    d.polygon([(110, 44), (96, 12), (124, 12)], fill=(34, 197, 94, 255), outline=(20, 83, 45, 255))
    d.line([(110, 12), (110, 44)], fill=(20, 83, 45, 255), width=5)

    # Clustered berry drupelets (pink-red raspberry silhouette: wide top, tapered bottom)
    drupelets = [
        # Row 1 (top)
        (78, 72, 22), (110, 68, 23), (142, 72, 22),
        # Row 2 (widest)
        (64, 102, 23), (94, 100, 24), (126, 100, 24), (156, 102, 23),
        # Row 3
        (74, 134, 23), (104, 134, 24), (134, 134, 23),
        # Row 4
        (88, 164, 22), (120, 164, 22),
        # Row 5 (tip)
        (104, 188, 20),
    ]
    for cx, cy, r in drupelets:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(225, 29, 72, 255), outline=(159, 18, 57, 255), width=4)
        # Cute specular highlight dot on each drupelet
        d.ellipse([cx - r // 2, cy - r // 2, cx - r // 6, cy - r // 6], fill=(253, 164, 175, 235))
    im.save(out_path)


def main():
    for name in ("hello_song.mp4", "goodbye_chant.mp3", "play_audio_icon.png", "track2_blank.jpg", "track2_answers.jpg", "track2_classroom.mp3"):
        shutil.copy2(SRC_FS1 / name, ASSETS / name)
    for name in ("talk_right.png", "talk_left.png"):
        shutil.copy2(SRC_IVC / name, ASSETS / name)
    draw_raspberry(ASSETS / "raspberry.png")
    print("Copied shared media & generated raspberry.png!")


if __name__ == "__main__":
    main()
