"""Build Android-Smartboard-safe 8-slide PowerPoint for Fun Skills 1: Meet Bobbie! (embedded MP3s + GIF)."""

from pathlib import Path
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.util import Inches

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets"
SLIDES_DIR = ASSETS / "slides"
OUT_PPTX = BASE_DIR / "Classes_III_A_B_Fun_Skills_1_Meet_Bobbie.pptx"


def _make_audio_icon(path: Path):
    """Create a crisp navy-backed circular play-audio icon matching Slides 1 & 8."""
    im = Image.new("RGB", (180, 180), (28, 49, 86))
    d = ImageDraw.Draw(im)
    d.ellipse((14, 14, 166, 166), fill=(16, 185, 129), outline=(255, 255, 255), width=9)
    d.polygon([(70, 54), (130, 90), (70, 126)], fill=(255, 255, 255))
    im.save(path)
    return path


def main():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    blank = prs.slide_layouts[6]
    play_ico = _make_audio_icon(ASSETS / "play_audio_icon.png")

    for i in range(1, 9):
        slide = prs.slides.add_slide(blank)
        slide.shapes.add_picture(
            str(SLIDES_DIR / f"slide_{i:02d}.jpg"),
            Inches(0), Inches(0), width=Inches(13.333), height=Inches(7.5),
        )

        # Slide 1: Embed Hello Chant MP3 cleanly beside the HELLO! card (zero text overlap!)
        if i == 1:
            slide.shapes.add_movie(
                str(ASSETS / "hello_chant.mp3"),
                Inches(8.25), Inches(1.55), Inches(0.88), Inches(0.88),
                poster_frame_image=str(play_ico),
                mime_type="audio/mpeg",
            )

        # Slide 6: Overlay animated brown-hand 4-Favourites drawing GIF cleanly below Box 4
        if i == 6:
            slide.shapes.add_picture(
                str(ASSETS / "draw_4_favourites.gif"),
                Inches(8.68), Inches(5.40), width=Inches(3.05),
            )

        # Slide 8: Embed Goodbye Chant MP3 cleanly beside the GOODBYE! card
        if i == 8:
            slide.shapes.add_movie(
                str(ASSETS / "goodbye_chant.mp3"),
                Inches(7.70), Inches(1.85), Inches(0.88), Inches(0.88),
                poster_frame_image=str(play_ico),
                mime_type="audio/mpeg",
            )

    prs.save(str(OUT_PPTX))
    print(f"Generated {OUT_PPTX.name} ({len(prs.slides)} slides, {OUT_PPTX.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
