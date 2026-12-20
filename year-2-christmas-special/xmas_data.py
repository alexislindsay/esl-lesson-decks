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

# 5 Chronological Frosty Story Stills for Interactive Post-Movie Recap ("Happy or Sad?" / Spotlight!)
FROSTY_RECAP = [
    ("01_snowy_town.jpg", "1. Snowy Town!", "It's snowy! Look at the Christmas tree!", "❄️ SNOWY!", "#0284c7"),
    ("02_children_dancing.jpg", "2. Frosty & Friends!", "Frosty is dancing! Is Frosty happy or sad?", "😊 HAPPY!", "#059669"),
    ("03_hinkle_greenhouse.jpg", "3. Oh No! The Magician!", "Frosty is locked inside! Happy or sad?", "😟 OH NO!", "#d97706"),
    ("04_melted_hat.jpg", "4. Frosty Melted!", "Look at the magic hat! Is Karen happy or sad?", "😢 SAD!", "#dc2626"),
    ("05_santa_dance.jpg", "5. Santa Saves Frosty!", "Santa is here! Hooray! Happy or sad?", "🎅 HAPPY!", "#db2777"),
]

TEACHER_NOTES = [
    "SLIDE 1 (Lesson Plan — 55 Min): Preview today's Christmas Special! Keep all 3 MP4s in the same USB folder as the HTML: we_wish_you.mp4, miss_linky_christmas.mp4, frosty_the_snowman.mp4.",
    "SLIDE 2 (Hello & Weather, 5 min): Greet the class ('Hello! How are you?'). Tap the feelings & weather cards to hear British English and choose today's weather!",
    "SLIDE 3 (We Wish You a Merry Christmas, 5 min): Stand up & sing along with Super Simple Songs! Plays directly from we_wish_you.mp4 in your folder.",
    "SLIDE 4 (Miss Linky Christmas Freeze Dance, 10 min): Burn off energy BEFORE the movie! 4 moves: Santa Boogie, Reindeer Gallop, Elf Dance, Snowman Shuffle. Drop miss_linky_christmas.mp4 in the folder or tap 'Load Video'.",
    "SLIDE 5 (Frosty the Snowman 1969, 25 min): Teach the 3 movie TPR actions for 30s before pressing Play: HAT -> touch head, SNOW -> wiggle fingers, FROSTY -> hug yourself! Plays frosty_the_snowman.mp4.",
    "SLIDE 6 (Frosty Picture Recap — Happy or Sad?, 5 min): Zero writing! Tap any of the 5 Frosty movie stills to zoom HUGE -> kids shout HAPPY / SAD / SNOWY / SANTA! -> tap again to reveal!",
    "SLIDE 7 (Did You Like Frosty? + Goodbye Song, 5 min): Quick thumbs-up / thumbs-down vote + play your embedded Goodbye Chant MP3! Merry Christmas!",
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
