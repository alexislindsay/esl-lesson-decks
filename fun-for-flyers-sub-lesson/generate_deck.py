"""Generate both the 15-slide PPTX and the 100% offline USB-ready HTML5 Presenter."""

from pathlib import Path
from pptx import Presentation
from pptx.util import Inches

from html_presenter import build_offline_html_presenter
from slides_listening_game import build_listening_and_game_slides
from slides_p19 import build_p19_slides
from slides_p20_ab import build_p20_ab_slides
from slides_p20_c import build_p20_c_slide
from slides_p20_esa import build_p20_esa_slides
from slides_p21_writing import build_p21_writing_slides

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
OUTPUT_PPTX = BASE_DIR / "Fun_for_Flyers_Pages_19_21_Substitute_Lesson.pptx"
OUTPUT_HTML = BASE_DIR / "Fun_for_Flyers_Pages_19_21_OFFLINE_PRESENTER.html"


def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    build_p19_slides(prs, blank, ASSETS_DIR)
    build_p20_ab_slides(prs, blank, ASSETS_DIR)
    build_p20_esa_slides(prs, blank)
    build_p20_c_slide(prs, blank, ASSETS_DIR)
    build_p21_writing_slides(prs, blank)
    build_listening_and_game_slides(prs, blank, ASSETS_DIR)

    prs.save(str(OUTPUT_PPTX))
    print(f"Generated {OUTPUT_PPTX} ({len(prs.slides)} slides)")

    notes_list = [s.notes_slide.notes_text_frame.text.strip() for s in prs.slides]
    build_offline_html_presenter(ASSETS_DIR, notes_list, OUTPUT_HTML)


if __name__ == "__main__":
    main()
