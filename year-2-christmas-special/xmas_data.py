"""Shared data & PPTX helpers for Year 2 Christmas Special (Classes 2A & 2C · 55 min)."""

from pathlib import Path
from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets"
STILLS_DIR = ASSETS / "frosty_stills"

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

# 3 "Point to...!" Vocab Cards (reinforcing Scarf, Snowman, Santa!)
POINT_TO_CARDS = [
    ("01_snowy_town.jpg", "🧣 Point to the red and orange scarf!", "#ea580c"),
    ("frosty_closeup.jpg", "⛄ Point to the snowman!", "#0284c7"),
    ("05_santa_dance.jpg", "🎅 Point to Santa!", "#db2777"),
]

# 4 Chronological Frosty Story Order Cards (Drag & Drop 1 -> 4 + Falling Snow!)
STORY_ORDER = [
    (1, "02_children_dancing.jpg", "First!"),
    (2, "03_hinkle_greenhouse.jpg", "Next!"),
    (3, "04_melted_hat.jpg", "Then!"),
    (4, "05_santa_dance.jpg", "Last!"),
]

TEACHER_NOTES = [
    "SLIDE 1 (Lesson Plan — 55 Min): Preview today's Christmas Special! All 3 MP4s are in your USB folder: we_wish_you.mp4, miss_linky_christmas.mp4, frosty_the_snowman.mp4.",
    "SLIDE 2 (Hello & Weather, 5 min): Greet the class ('Hello! How are you?'). Tap the feelings & weather cards to hear British English and choose today's weather!",
    "SLIDE 3 (We Wish You a Merry Christmas, 5 min): Stand up & sing along with Super Simple Songs! Plays directly from we_wish_you.mp4.",
    "SLIDE 4 (Miss Linky Christmas Freeze Dance, 10 min): Burn off energy BEFORE the movie! 4 moves: Santa Boogie, Reindeer Gallop, Elf Dance, Snowman Shuffle. Plays miss_linky_christmas.mp4!",
    "SLIDE 5 (Frosty the Snowman 1969, 25 min): Teach the 3 movie TPR actions for 30s before pressing Play: HAT -> touch head, SNOW -> wiggle fingers, FROSTY -> hug yourself! Plays frosty_the_snowman.mp4.",
    "SLIDE 6 (Point to the...! Vocab Check, 4 min): Tap each picture to zoom HUGE! Ask kids to come point: 'Point to the red and orange scarf!', 'Point to the snowman!', 'Point to Santa!'",
    "SLIDE 7 (Put Frosty's Story in Order 1-4 + FALLING SNOW!, 6 min): Do it together as a class! Drag (or tap) the 4 shuffled scenes into slots 1, 2, 3, 4. When all 4 are right, snow falls right over the pictures!",
    "SLIDE 8 (Did You Like Frosty? + Goodbye Song, 5 min): Quick thumbs-up / thumbs-down vote + play your embedded Goodbye Chant MP3! Merry Christmas!",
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
