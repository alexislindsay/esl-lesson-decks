"""Shared data & PPTX helpers for Year 3 Christmas Special (3B · 2x55 min Split & 3C · 110 min Double)."""

from pathlib import Path
from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets"
STILLS_DIR = ASSETS / "stills"

NAVY = RGBColor(0x1E, 0x1B, 0x4B)
INDIGO = RGBColor(0x4F, 0x46, 0xE5)
INDIGO_LT = RGBColor(0xEE, 0xF2, 0xFF)
AMBER = RGBColor(0xD9, 0x77, 0x06)
AMBER_LT = RGBColor(0xFE, 0xF3, 0xC7)
SKY = RGBColor(0x02, 0x84, 0xC7)
SKY_LT = RGBColor(0xE0, 0xF2, 0xFE)
EMERALD = RGBColor(0x05, 0x96, 0x69)
EMERALD_LT = RGBColor(0xEC, 0xFD, 0xF5)
PINK = RGBColor(0xDB, 0x27, 0x77)
PINK_LT = RGBColor(0xFD, 0xF2, 0xF8)
RED = RGBColor(0xDC, 0x26, 0x26)
RED_LT = RGBColor(0xFE, 0xF2, 0xF2)
CREAM = RGBColor(0xFF, 0xFB, 0xEB)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x0F, 0x17, 0x2A)

WORD_CLOUD_STARTERS = [
    "snow", "presents", "Santa", "Christmas tree", "family",
    "friendship", "giving", "snowman", "lights", "cookies",
]

# Part 1, Film 1: Frosty the Snowman (4 chronological scenes)
FROSTY_ORDER = [
    (1, "02_children_dancing.jpg", "First!"),
    (2, "03_hinkle_greenhouse.jpg", "Next!"),
    (3, "04_melted_hat.jpg", "Then!"),
    (4, "05_santa_dance.jpg", "Last!"),
]

# Part 1, Film 2: Prep & Landing: The Snowball Protocol (corrected chronological order)
PL_ORDER = [
    (1, "pl_01_santa.jpg", "First!"),
    (2, "pl_04_tropical_beach.jpg", "Next!"),
    (3, "pl_02_magee.jpg", "Then!"),
    (4, "pl_03_snowy_house.jpg", "Last!"),
]

# Part 2, Film 4: Phineas & Ferb Christmas Vacation! (corrected chronological order)
PF_ORDER = [
    (1, "pf_01_dear_santa.jpg", "First!"),
    (2, "pf_03_doof_santa.jpg", "Next!"),
    (3, "pf_02_elves_tree.jpg", "Then!"),
    (4, "pf_04_real_santa.jpg", "Last!"),
]

TEACHER_NOTES = [
    "SLIDE 1 (Agenda — 3B Split 2x55m / 3C Double 110m): One deck for both classes! 3B stops cleanly after Slide 7 on Day 1 and resumes on Slide 8 on Day 2.",
    "SLIDE 2 (Hello & Weather, 3 min): Quick 'How are you?' mood tap + 2-blank weather ('Today is ___ and ___!'). No Hello Song so you stay right on time!",
    "SLIDE 3 (Optional Song — We Wish You a Merry Christmas, 2 min): Play if you have a spare 2 minutes, or hit the next arrow to skip straight to Frosty!",
    "SLIDE 4 (Part 1 · Film 1 — Frosty the Snowman, 25 min): Plays frosty_the_snowman.mp4 directly from your USB folder!",
    "SLIDE 5 (Frosty Story Order 1-4 + Snow!, 4 min): Drag or tap the 4 Frosty scenes into 1 -> 4 as a class! Triggers falling snow when all 4 match.",
    "SLIDE 6 (Part 1 · Film 2 — Prep & Landing, 22 min): Plays prep_and_landing.mp4 directly from your USB folder!",
    "SLIDE 7 (Prep & Landing Story Order 1-4 + Snow!, 4 min): Drag or tap 1 -> 4! END OF DAY 1 FOR 3B (3C continues straight to Slide 8!).",
    "SLIDE 8 (Part 2 · Film 3 — A Charlie Brown Christmas, 25 min): DAY 2 START FOR 3B! (Tip: click Agenda -> Slide 2 first for a 2-min Day 2 weather check.)",
    "SLIDE 9 (Christmas Word Cloud, 6 min): Ask 'What do you think of when you think of Christmas?' Type students' words live or tap starter chips!",
    "SLIDE 10 (Part 2 · Film 4 — Phineas & Ferb Christmas Vacation, 22 min): Plays phineas_and_ferb_christmas.mp4 directly from your USB folder!",
    "SLIDE 11 (Phineas & Ferb Story Order 1-4 + Snow!, 4 min): Final 1 -> 4 story order + falling snow celebration! Merry Christmas, Year 3!",
]


def add_bg(slide, color):
    fill = slide.background.fill; fill.solid(); fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill_c, line_c=None, line_pt=2.0, rounded=True):
    st = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(st, Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded and sh.adjustments:
        sh.adjustments[0] = 0.08
    sh.fill.solid(); sh.fill.fore_color.rgb = fill_c
    if line_c:
        sh.line.color.rgb = line_c; sh.line.width = Pt(line_pt)
    else:
        sh.line.fill.background()
    return sh


def add_txt(slide, x, y, w, h, text, size=18, color=DARK, bold=True, align=PP_ALIGN.LEFT):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.06); tf.margin_top = tf.margin_bottom = Inches(0.03)
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text; r.font.name = "Arial"; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color
    return tb


def add_img_fit(slide, img_path: Path, x, y, max_w, max_h):
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = min(max_w / iw, max_h / ih)
    nw, nh = iw * ratio, ih * ratio
    return slide.shapes.add_picture(str(img_path), Inches(x + (max_w - nw) / 2), Inches(y + (max_h - nh) / 2), width=Inches(nw), height=Inches(nh))


def add_header(slide, title: str, badge: str, accent):
    add_rect(slide, 0.35, 0.24, 12.63, 0.78, WHITE, accent, 2.4)
    add_txt(slide, 0.55, 0.28, 9.6, 0.70, title, size=22, color=NAVY, bold=True)
    add_rect(slide, 10.25, 0.37, 2.52, 0.52, accent)
    add_txt(slide, 10.28, 0.37, 2.46, 0.52, badge, size=13, color=WHITE, bold=True, align=PP_ALIGN.CENTER)


def set_notes(slide, idx: int):
    slide.notes_slide.notes_text_frame.text = TEACHER_NOTES[idx]
