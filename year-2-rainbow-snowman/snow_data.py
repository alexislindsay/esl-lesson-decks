"""Shared data, 12 flashcards, 7-page Sammy the Rainbow Snowman shout-out story & PPTX helpers for Year 2 (II A, II C, II B)."""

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
ORANGE = RGBColor(0xEA, 0x58, 0x0C)
YELLOW = RGBColor(0xCA, 0x8A, 0x04)
CREAM = RGBColor(0xFF, 0xFB, 0xEB)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x0F, 0x17, 0x2A)

# 12 Play-Based Flashcards: 6 Colours + 6 Snowman Words (IMG_* uses crisp custom art!)
SNOW_CARDS = [
    ("🔴", "red", "#dc2626"), ("🔵", "blue", "#2563eb"), ("🟡", "yellow", "#eab308"),
    ("🟢", "green", "#16a34a"), ("🟠", "orange", "#ea580c"), ("🟣", "purple", "#7c3aed"),
    ("⛄", "snowman", "#0284c7"), ("IMG_HAT", "hat", "#dc2626"), ("🧣", "scarf", "#2563eb"),
    ("IMG_NOSE", "nose", "#ea580c"), ("IMG_MITTENS", "mittens", "#16a34a"), ("IMG_BUTTONS", "buttons", "#7c3aed"),
]

# 7-Page Interactive Shout-Out Story: "Sammy the Rainbow Snowman!"
# (page_title, shout_word, shout_hex, icon_or_img, story_line)
STORY_PAGES = [
    ("Page 1 · Meet Sammy!", "WHITE!", "#64748b", "IMG_WHITE", 'This is Sammy. Sammy is a WHITE snowman. He is sad: "I want colours!"'),
    ("Page 2 · Put on a Hat!", "RED!", "#dc2626", "IMG_HAT", 'Put on a RED hat! Everyone shout: "RED!"'),
    ("Page 3 · Put on a Scarf!", "BLUE!", "#2563eb", "🧣", 'Put on a BLUE scarf! Everyone shout: "BLUE!"'),
    ("Page 4 · Put on a Nose!", "ORANGE!", "#ea580c", "IMG_NOSE", 'Put on an ORANGE nose! Everyone shout: "ORANGE!"'),
    ("Page 5 · Put on Mittens!", "GREEN!", "#16a34a", "IMG_MITTENS", 'Put on GREEN mittens! Everyone shout: "GREEN!"'),
    ("Page 6 · Put on Buttons!", "YELLOW & PURPLE!", "#7c3aed", "IMG_BUTTONS", 'Put on YELLOW and PURPLE buttons! Shout: "YELLOW! PURPLE!"'),
    ("Page 7 · Happy Sammy!", "RAINBOW!", "#db2777", "IMG_RAINBOW", 'LOOK! Now Sammy is a happy RAINBOW snowman! "I like colours!"'),
]

TOUCH_COLOURS = [
    ("RED!", "#dc2626", "🔴 Touch something RED!"),
    ("BLUE!", "#2563eb", "🔵 Touch something BLUE!"),
    ("YELLOW!", "#eab308", "🟡 Touch something YELLOW!"),
    ("GREEN!", "#16a34a", "🟢 Touch something GREEN!"),
    ("ORANGE!", "#ea580c", "🟠 Touch something ORANGE!"),
    ("PURPLE!", "#7c3aed", "🟣 Touch something PURPLE!"),
]

TEACHER_NOTES = [
    "SLIDE 1 (Hello Song + Plan, 5 min): Works for ALL THREE Year 2 classes (II A, II C, II B)! Press Play on Super Simple Songs 'Hello!' MP4 and get everyone clapping! (Count-up class clock starts automatically!)",
    "SLIDE 2 (Year 2 Rule + Head, Shoulders, Knees & Toes, 7 min): Quick 'STOP! LOOK! THINK!' reminder, then stand up for 2-3 rounds of Head, Shoulders, Knees and Toes (slow -> normal -> fast!) to burn energy safely!",
    "SLIDE 3 (12 Giant Spotlight Flashcards, 10 min): Tap any card -> pops up HUGE -> elicit the word -> tap again to reveal & hear! Drill the 6 colours + 6 snowman words.",
    "SLIDE 4 (Interactive Shout-Out Story: Sammy the Rainbow Snowman!, 12 min): Just like 'GOLD!' on Monday — EVERY time a giant colour appears on Pages 1-7, the whole class YELLS the colour! Tap Next Page to transform sad white Sammy into happy Rainbow Sammy!",
    "SLIDE 5 (Active Game: Touch a Colour!, 8 min): Zero rules to explain! Tap 'Next Colour!' -> shout 'TOUCH BLUE!' -> kids touch anything blue (clothes, pencil case, desk) and FREEZE! Repeat 6-8 times!",
    "SLIDE 6 (Calm Craft Part 1: Draw & Colour YOUR Rainbow Snowman!, 15 min): Hand out paper & coloured pencils. Kids draw Sammy + hat + scarf + nose + mittens + buttons in ANY colours they like!",
    "SLIDE 7 (Calm Craft Part 2: Draw YOURSELF in Winter Clothes!, 15 min): Finished Sammy early? Flip the paper over (or use the bottom half) and draw YOURSELF wearing a colourful winter hat, scarf, mittens & buttons! Zero new words — keeps everyone calmly colouring until the bell!",
    "SLIDE 8 (Show Your Drawings + Goodbye Song, 3 min): Everyone holds up their drawings! Play your custom Goodbye Chant Song!",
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
