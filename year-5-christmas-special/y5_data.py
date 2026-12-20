"""Shared data & PPTX helpers for Year 5 Christmas Double-Period Special (5B, 5C & PET · 100–110 min)."""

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
    "friendship", "snow", "giving", "presents", "family",
    "kindness", "Christmas tree", "hot chocolate", "lights", "Santa",
]

# Film 1: Prep & Landing: The Snowball Protocol (4 chronological scenes)
PL_ORDER = [
    (1, "pl_01_santa.jpg", "First!"),
    (2, "pl_02_magee.jpg", "Next!"),
    (3, "pl_03_snowy_house.jpg", "Then!"),
    (4, "pl_04_tropical_beach.jpg", "Last!"),
]

# Film 2: A Charlie Brown Christmas — 3 Discussion Questions + Sentence Starters
CB_QUESTIONS = [
    ("1. What was wrong with Charlie Brown's tree?", "It was small / bare / sad, and...", "#059669", "#ecfdf5"),
    ("2. Why was Charlie Brown so determined to use that tree?", "I think he chose it because...", "#4f46e5", "#eef2ff"),
    ("3. Would YOU have used the tree anyway? Why or why not?", "Yes, I would because... / No, I wouldn't because...", "#db2777", "#fdf2f8"),
]

# Film 3: Phineas & Ferb Christmas Vacation! (4 chronological scenes)
PF_ORDER = [
    (1, "pf_01_dear_santa.jpg", "First!"),
    (2, "pf_02_elves_tree.jpg", "Next!"),
    (3, "pf_03_doof_santa.jpg", "Then!"),
    (4, "pf_04_real_santa.jpg", "Last!"),
]

TEACHER_NOTES = [
    "SLIDE 1 (Agenda — 100-110 Min): Year 5 Christmas Film Festival for 5B, 5C & PET! Keep the 3 MP4s in the same USB folder as the HTML.",
    "SLIDE 2 (Quick Greetings, Date & Weather, 3 min): No Hello song for Year 5s! Quick 'How are you?' check + tap 2 weather words ('Today is ___ and ___!').",
    "SLIDE 3 (Christmas Word Cloud, 7 min): Ask 'What do you think of when you think about Christmas?' Type students' answers live into the Word Cloud (elicit friendship, snow, giving, presents, family!).",
    "SLIDE 4 (Film 1 — Prep & Landing: The Snowball Protocol, 22 min): Plays prep_and_landing.mp4 directly from your USB folder!",
    "SLIDE 5 (Prep & Landing Story Order 1-4 + Snow!, 6 min): Drag (or tap) the 4 shuffled scenes into 1 -> 4 as a class! Triggers falling snow when all 4 are right!",
    "SLIDE 6 (Film 2 — A Charlie Brown Christmas, 25 min): Plays charlie_brown_christmas.mp4 directly from your USB folder!",
    "SLIDE 7 (Charlie Brown Tree Discussion, 8 min): Tap any question to spotlight it! Encourage full sentences using the starters below each question.",
    "SLIDE 8 (Film 3 — Phineas & Ferb Christmas Vacation, 22 min): Plays phineas_and_ferb_christmas.mp4 directly from your USB folder!",
    "SLIDE 9 (Phineas & Ferb Story Order 1-4 + Snow!, 6 min): Drag (or tap) the 4 shuffled scenes into 1 -> 4 as a class! Triggers falling snow when all 4 are right!",
    "SLIDE 10 (Film Poll & Favourite Film Discussion, 8 min): Vote live for each film + ask 'Which film was your favourite and why?' Merry Christmas!",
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
