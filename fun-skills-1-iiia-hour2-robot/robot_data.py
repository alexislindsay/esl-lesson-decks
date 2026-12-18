"""Shared data, Unit 3 body parts, colours, Simon Says prompts & PPTX helpers for Class III A Hour 2 (Colourful Robot!)."""

from pathlib import Path
from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets"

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
PURPLE = RGBColor(0x7C, 0x3A, 0xED)
PURPLE_LT = RGBColor(0xF3, 0xE8, 0xFF)
CREAM = RGBColor(0xFF, 0xFB, 0xEB)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x0F, 0x17, 0x2A)

SIMON_CARDS = [
    ("🧠", "HEAD", "Touch your head!", "#0284c7"),
    ("🤷", "SHOULDERS", "Touch your shoulders!", "#4f46e5"),
    ("🦵", "KNEES", "Touch your knees!", "#059669"),
    ("🦶", "TOES", "Touch your toes!", "#d97706"),
    ("👃", "NOSE", "Touch your nose!", "#db2777"),
    ("👂", "EARS", "Touch your ears!", "#7c3aed"),
    ("💪", "ARMS", "Wave your arms!", "#dc2626"),
    ("🙌", "HANDS", "Clap your hands!", "#0d9488"),
]

# 6 Official Fun Skills 1 Unit 3 Robot Body Parts
ROBOT_PARTS = [
    ("head", "blue head", "#0284c7"),
    ("body", "yellow body", "#ca8a04"),
    ("arms", "red arms", "#dc2626"),
    ("hands", "orange hands", "#ea580c"),
    ("legs", "green legs", "#059669"),
    ("feet", "purple feet", "#7c3aed"),
]

COLOURS = [
    ("red", "#dc2626"), ("blue", "#2563eb"), ("yellow", "#eab308"),
    ("green", "#16a34a"), ("orange", "#ea580c"), ("purple", "#7c3aed"),
    ("pink", "#db2777"), ("black", "#1e293b"),
]

# 8 Body Parts Flashcards (5 Official Cambridge Starters cards + 3 big icons!)
BODY_FC = [
    ("IMG_eye", "eye / eyes", "#0284c7"),
    ("IMG_ear", "ear / ears", "#7c3aed"),
    ("IMG_nose", "nose", "#ea580c"),
    ("IMG_arm", "arm / arms", "#dc2626"),
    ("IMG_foot", "foot / feet", "#059669"),
    ("IMG_head", "head", "#4f46e5"),
    ("✋", "hand / hands", "#db2777"),
    ("🦵", "leg / legs", "#d97706"),
]

TEACHER_NOTES = [
    "SLIDE 1 (Hello Song + Plan, 5 min): Play Super Simple Songs 'Hello!' MP4! Auto-start count-up class timer begins automatically!",
    "SLIDE 2 (Song-Heavy Body Energizer, 10 min): Stand up! Play BOTH 'Doctor, Doctor!' MP4 AND 'Head, Shoulders, Knees & Toes!' MP4 — zero prep, huge engagement!",
    "SLIDE 3 (8 Giant Spotlight Body-Parts Flashcards, 8 min): Tap any card -> pops up HUGE (picture only!) -> elicit the word -> tap again to reveal & hear in British English!",
    "SLIDE 4 (Simon Says! Body Parts Game, 6 min): Tap any card to spotlight it! Say 'Simon says, touch your head!' -> everyone touches. Freeze if NO 'Simon says!'",
    "SLIDE 5 (Drag, Drop & Label the Colourful Robot!, 8 min): Invite volunteers to drag (or tap-to-place!) the 6 labels (head, body, arms, hands, legs, feet) onto the blank lines pointing to the robot!",
    "SLIDE 6 (Unit 3 Model: 'It's got a ___ ___!', 4 min): Tap 'Change Colours!' so students see every robot can have DIFFERENT colours!",
    "SLIDE 7 (25-Min CALM CRAFT: Draw, Colour & Label YOUR Robot!, 25 min): PEACEFUL TIME FOR YOU! Start the 25-min timer. Kids draw, colour & label all 6 body parts from the Word Bank!",
    "SLIDE 8 (Show & Tell + Goodbye Song, 4 min): Volunteers hold up their robot ('It's got a green head!') -> play your custom Goodbye Chant Song!",
]


def add_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill_c, line_c=None, line_pt=2.0, rounded=True):
    st = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(st, Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded and sh.adjustments:
        sh.adjustments[0] = 0.08
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_c
    if line_c:
        sh.line.color.rgb = line_c
        sh.line.width = Pt(line_pt)
    else:
        sh.line.fill.background()
    return sh


def add_txt(slide, x, y, w, h, text, size=18, color=DARK, bold=True, align=PP_ALIGN.LEFT):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.06)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = "Arial"
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    return tb


def add_img_fit(slide, img_path: Path, x, y, max_w, max_h):
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = min(max_w / iw, max_h / ih)
    nw, nh = iw * ratio, ih * ratio
    ox = x + (max_w - nw) / 2
    oy = y + (max_h - nh) / 2
    return slide.shapes.add_picture(str(img_path), Inches(ox), Inches(oy), width=Inches(nw), height=Inches(nh))


def add_header(slide, title: str, badge: str, accent):
    add_rect(slide, 0.35, 0.24, 12.63, 0.78, WHITE, accent, 2.4)
    add_txt(slide, 0.55, 0.28, 9.6, 0.70, title, size=23, color=NAVY, bold=True)
    add_rect(slide, 10.25, 0.37, 2.52, 0.52, accent)
    add_txt(slide, 10.28, 0.37, 2.46, 0.52, badge, size=13, color=WHITE, bold=True, align=PP_ALIGN.CENTER)


def set_notes(slide, idx: int):
    slide.notes_slide.notes_text_frame.text = TEACHER_NOTES[idx]
