"""Shared data, 12 official Cambridge Starters Park flashcards, 6 -ing actions & Silent YES/NO game for Class IV C Unit 2."""

from pathlib import Path
from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets"
FC_DIR = ASSETS / "park_fc"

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

# 12 Official Cambridge Pre A1 Starters Flashcards for Unit 2: Fun in the park!
PARK_FC = [
    ("dog", "dog", "#d97706"), ("duck", "duck", "#0284c7"), ("fish", "fish", "#0ea5e9"),
    ("monkey", "monkey", "#b45309"), ("crocodile", "crocodile", "#059669"), ("tree", "tree", "#16a34a"),
    ("flower", "flower", "#db2777"), ("bike", "bike", "#4f46e5"), ("boat", "boat", "#0284c7"),
    ("kite", "kite", "#ea580c"), ("football", "football", "#1e293b"), ("camera", "camera", "#7c3aed"),
]

# 6 Core Unit 2 Park Action Verbs (-ing!)
PARK_VERBS = [
    ("🚴", "riding a bike", "She's riding a bike!", "#4f46e5"),
    ("🛹", "riding a skateboard", "He's riding a skateboard!", "#0284c7"),
    ("⚾", "throwing a ball", "She's throwing a ball!", "#db2777"),
    ("⚽", "kicking a football", "He's kicking a football!", "#059669"),
    ("🏃", "running", "He's running with his dog!", "#ea580c"),
    ("🪁", "flying a kite", "She's flying a kite!", "#7c3aed"),
]

# 8 Silent YES / NO True-False Park Statements (Unit 2 Teacher's Book p. 9!)
# (emoji_scene, statement, is_yes, correction)
YES_NO_QS = [
    ("🚴", "She is riding a bike!", True, "YES! She's riding a bike!"),
    ("🐊", "A crocodile is flying a kite!", False, "NO! Crocodiles can't fly kites!"),
    ("⚽", "He is kicking a football!", True, "YES! He's kicking a football!"),
    ("🐟", "A fish is riding a bike!", False, "NO! Fish swim in water!"),
    ("🐕🏃", "He is running with his dog!", True, "YES! He's running with his dog!"),
    ("🐒🌳", "A monkey is in the tree!", True, "YES! A monkey is in the tree!"),
    ("🦆📷", "A duck is taking a photo with a camera!", False, "NO! Ducks don't use cameras!"),
    ("🪁🌸", "She is flying a kite near the flowers!", True, "YES! She's flying a kite!"),
]

TEACHER_NOTES = [
    "SLIDE 1 (Hour 2 Launch: Unit 2 — Fun in the park!, 4 min): After finishing Unit 1 in Hour 1, welcome Class IV C to Unit 2: Fun in the park! Ask: 'What can you see in a park?'",
    "SLIDE 2 (12 Giant Spotlight Park Flashcards, 10 min): Official Cambridge Pre A1 Starters flashcards! Tap any card -> pops up HUGE (picture only!) -> elicit the word -> tap again to reveal & hear in British English!",
    "SLIDE 3 (6 Park Action Verbs + -ing, 7 min): Tap each card to hear & mime the action! Spotlight double-letter spelling in 'running' and 'kicking' (direct Unit 2 Writing objective!).",
    "SLIDE 4 (Calm Silent YES / NO Card Game, 12 min): Straight from Fun Skills 2 Unit 2 p. 9! Every student writes big YES on one side of a sheet of paper and big NO on the other. Show each statement -> kids SILENTLY hold up YES or NO -> tap Reveal!",
    "SLIDE 5 (22-Min CALM CRAFT: Draw & Label YOUR Park Scene!, 22 min): PEACEFUL FRIDAY FINISH! Start the 20-min timer. Students draw a park scene, label at least 5 park things from the Word Bank, and write 1 '-ing' sentence at the bottom ('A dog is running!').",
    "SLIDE 6 (Show Your Park + Goodbye Song, 3 min): Volunteers hold up their park scene & read their sentence -> play your custom Goodbye Chant Song!",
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
    add_txt(slide, 0.55, 0.28, 9.6, 0.70, title, size=23, color=NAVY, bold=True)
    add_rect(slide, 10.25, 0.37, 2.52, 0.52, accent)
    add_txt(slide, 10.28, 0.37, 2.46, 0.52, badge, size=13, color=WHITE, bold=True, align=PP_ALIGN.CENTER)


def set_notes(slide, idx: int):
    slide.notes_slide.notes_text_frame.text = TEACHER_NOTES[idx]
