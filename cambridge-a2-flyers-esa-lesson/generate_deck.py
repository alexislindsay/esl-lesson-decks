"""Generate Cambridge_A2_Flyers_ESA_Lesson_Alexis_Lindsay.pptx with custom illustrations."""

from pathlib import Path
from pptx import Presentation
from pptx.util import Inches

from slides_activate import build_activate_and_wrapup
from slides_engage import build_title_and_engage
from slides_study import build_study_slides

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
OUTPUT_PATH = BASE_DIR / "Cambridge_A2_Flyers_ESA_Lesson_Alexis_Lindsay.pptx"


def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    slide2_image = ASSETS_DIR / "slide2_lost_letter.jpg"
    slide3_image = ASSETS_DIR / "slide3_garden_rabbit.jpg"

    build_title_and_engage(prs, blank_layout, slide2_image, slide3_image)
    build_study_slides(prs, blank_layout)
    build_activate_and_wrapup(prs, blank_layout)

    prs.save(str(OUTPUT_PATH))
    print(f"Generated {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
