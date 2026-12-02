"""Master entry point: generates the brown-hand GIF, picture-first PPTX, and offline Smartboard HTML5 app."""

from pathlib import Path
from pptx import Presentation
from pptx.util import Inches

from draw_anim_gen import build_drawing_gif, build_hand_sprite, build_socks_icon
from html_presenter import build_offline_html
from slides_intro import build_intro_slides
from slides_p16_desc import build_p16_desc_slides
from slides_p17_dice import build_p17_dice_slides
from slides_p17_vocab import build_p17_vocab_slides
from slides_p17_wrap import build_p17_wrap_slides

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
PPTX_OUT = BASE_DIR / "Fun_Skills_3_Unit3_Cool_Clothes_Lesson.pptx"
HTML_OUT = BASE_DIR / "Fun_Skills_3_Unit3_Cool_Clothes_OFFLINE_PRESENTER.html"


def main():
    hand_png = build_hand_sprite(ASSETS_DIR / "brown_hand_pencil.png")
    build_drawing_gif(hand_png, ASSETS_DIR / "drawing_demo.gif")
    build_socks_icon(ASSETS_DIR / "tiles" / "socks_icon.png")

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    build_intro_slides(prs, ASSETS_DIR)
    build_p16_desc_slides(prs, ASSETS_DIR)
    build_p17_vocab_slides(prs, ASSETS_DIR)
    build_p17_dice_slides(prs, ASSETS_DIR)
    build_p17_wrap_slides(prs, ASSETS_DIR)

    prs.save(str(PPTX_OUT))
    print(f"Generated {PPTX_OUT} ({len(prs.slides)} slides)")

    build_offline_html(ASSETS_DIR, HTML_OUT)
    print(f"Generated {HTML_OUT} ({HTML_OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
