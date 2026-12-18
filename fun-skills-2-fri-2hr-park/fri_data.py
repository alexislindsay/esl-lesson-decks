"""Shared data & PPTX helpers for Class IV C Friday All-in-One 2-Hour Deck (Unit 1 Finish + Unit 2 Park + Kite Day Drama)."""

from pathlib import Path
from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets"
FC_DIR = ASSETS / "park_fc"
ACT_DIR = ASSETS / "actions"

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

# Fixed Track 2 Bags (A, B, C, D — zero clash with numbered students 1..4!)
BAG_ANSWERS = [
    ("Bag A (Pink & Blue)", "Tom  (T - O - M)", "#db2777", False),
    ("Bag B (Green)", "Sue  (S - U - E)", "#059669", False),
    ("Bag C (Orange · Ex.)", "Eva  (E - V - A) ✅", "#d97706", True),
    ("Bag D (Yellow)", "Ben  (B - E - N)", "#ca8a04", False),
]

# Unit 1 Spelling Check-Up (from Wednesday — 7 Dictation + 8 Missing Letters)
SPELL_PART1 = [
    ("1.", "pen"), ("2.", "book"), ("3.", "desk"), ("4.", "wall"),
    ("5.", "ruler"), ("6.", "mouse"), ("7.", "crayon"),
]
SPELL_PART2 = [
    ("1.", "p o s t _ _", "poster"),
    ("2.", "b o o k _ _ _ _", "bookcase"),
    ("3.", "c _ p b _ a r d", "cupboard"),
    ("4.", "c _ m p _ t e r", "computer"),
    ("5.", "k e y _ _ _ _ _", "keyboard"),
    ("6.", "n o t e _ _ _ _", "notebook"),
    ("7.", "p _ n c _ l", "pencil"),
    ("8.", "r _ b b _ r", "rubber"),
]

# 12 Official Cambridge Pre A1 Starters Park Flashcards
PARK_FC = [
    ("dog", "dog", "#d97706"), ("duck", "duck", "#0284c7"), ("fish", "fish", "#0ea5e9"),
    ("monkey", "monkey", "#b45309"), ("crocodile", "crocodile", "#059669"), ("tree", "tree", "#16a34a"),
    ("flower", "flower", "#db2777"), ("bike", "bike", "#4f46e5"), ("boat", "boat", "#0284c7"),
    ("kite", "kite", "#ea580c"), ("football", "football", "#1e293b"), ("camera", "camera", "#7c3aed"),
]

# 6 Full-Scene Pixar Action Cards starring Roxie, Paulie, Larry & Rainy!
ACTION_SCENES = [
    ("flying_kite", "flying a kite", "Roxie and Paulie are flying kites!", "#7c3aed"),
    ("riding_bike", "riding a bike", "Larry Lizard is riding a bike!", "#059669"),
    ("playing_football", "playing football", "Paulie Pigeon is playing football!", "#0284c7"),
    ("reading_book", "reading a book", "Rainy Rabbit is reading a book!", "#db2777"),
    ("eating_apple", "eating an apple", "Roxie Raccoon is eating an apple!", "#d97706"),
    ("walking", "walking", "Rainy and Larry are walking in the park!", "#4f46e5"),
]

# 8 Calm Silent YES / NO Statements (referencing our 4 friends + Park vocab!)
YES_NO_QS = [
    ("flying_kite", "Roxie and Paulie are flying kites!", True, "YES! They are flying kites!"),
    ("riding_bike", "Larry Lizard is riding a boat!", False, "NO! Larry is riding a bike!"),
    ("playing_football", "Paulie Pigeon is playing football!", True, "YES! Paulie is playing football!"),
    ("reading_book", "Rainy Rabbit is eating an apple!", False, "NO! Rainy is reading a book!"),
    ("eating_apple", "Roxie Raccoon is eating an apple!", True, "YES! Roxie is eating an apple!"),
    ("walking", "Rainy and Larry are walking in the park!", True, "YES! They are walking!"),
    ("playing_football", "A fish is playing football!", False, "NO! Fish swim in water!"),
    ("riding_bike", "Larry Lizard is riding a red bike!", True, "YES! It's a red bike!"),
]

# Reference script for teacher's optional peek toggle on the blank whiteboard slide
DRAMA_SCRIPT = [
    ("R (Roxie):", "Hello! We're here for Kite Day at the park.", "#db2777"),
    ("H (Ranger):", "Oh, okay! What are your names?", "#059669"),
    ("R (Roxie):", "Roxie Raccoon.", "#db2777"),
    ("P (Paulie):", "And I'm Paulie Pigeon.", "#0284c7"),
    ("H (Ranger):", "Can you spell your names, please?", "#059669"),
    ("R (Roxie):", "R-O-X-I-E  R-A-C-C-O-O-N.", "#db2777"),
    ("P (Paulie):", "P-A-U-L-I-E  P-I-G-E-O-N.", "#0284c7"),
    ("H (Ranger):", "Thanks! Go over there, on the grass, next to the apple tree.", "#059669"),
    ("R & P (Together):", "Thanks! Goodbye!", "#7c3aed"),
]

TEACHER_NOTES = [
    "SLIDE 1 (Today's Agenda, 2 min): Briefly walk Class IV C through today's 6 goals before launching the Friday pop opener: 1. Friday Song, Days & Weather -> 2. Bags A-D Listening -> 3. Unit 1 Spelling Check-Up -> 4. Unit 2 Park & Character Actions -> 5. Silent YES/NO -> 6. Kite Day Drama & Acting!",
    "SLIDE 2 (Friday! Pop Opener + Days of the Week + Weather & How Are You?, 6 min): Play Rebecca Black's 'Friday' MP4 — mission: 'Hands up every time you hear a DAY of the week!' Then tap Mon-Sun to lay the groundwork for January's calendar review, pick today's weather combo, and ask 'How are you?'",
    "SLIDE 2 (FIXED Track 2 Listening — Bags A, B, C, D!, 10 min): Bags are now labelled A, B, C, D so there is ZERO clash with numbered kids! Students write in notebooks: Bag A = ___, Bag B = ___, Bag C = Eva (Ex.), Bag D = ___. Play Track 2 twice! Answers: A=Tom, B=Sue, C=Eva, D=Ben.",
    "SLIDE 3 (Unit 1 Spelling Check-Up — COLLECT PAPER!, 12 min): From Wednesday! Tear out 1 sheet of notebook paper + write NAME. Part 1 (Dictate 7 words slowly twice): pen, book, desk, wall, ruler, mouse, crayon. Part 2 (Copy & complete 8 words): poster, bookcase, cupboard, computer, keyboard, notebook, pencil, rubber. Collect all papers!",
    "SLIDE 4 (Unit 2 Park Flashcards — 12 Giant Spotlight Cards, 10 min): Official Cambridge Pre A1 Starters cards! Tap any card to zoom HUGE (picture only) -> elicit -> tap again for British English word + audio.",
    "SLIDE 5 (6 Pixar Park Action Scenes — Roxie, Paulie, Larry & Rainy!, 12 min): Tap any scene to zoom HUGE! Elicit what each character is doing ('Larry Lizard is riding a bike!'). Drill '-ing' sentences!",
    "SLIDE 6 (Calm Silent YES / NO Game, 10 min): Students write YES on one side of paper and NO on the other. Show each Pixar scene + statement -> students SILENTLY hold up YES or NO -> tap Reveal!",
    "SLIDE 7 (Kite Day at the Park — Drama Video!, 8 min): Press Play to watch the finished Kite Day at the Park cartoon with Roxie Raccoon, Paulie Pigeon, and the Alligator Park Ranger! Watch twice — remind them to listen for the spelling and the unison 'Thanks! Goodbye!' at the end!",
    "SLIDE 8 (Live Whiteboard / Lavagna — Copy the Script!, 15 min): QUIET WRITING TIME! Write the Kite Day script directly on the clean whiteboard (using Smartboard annotation OR the built-in marker pen!). Students copy it into their notebooks. Tap 'Script Peek' in the corner only if you want a quick reference.",
    "SLIDE 9 (Drama Time! Act It Out in Groups of 3, 20 min): Cast groups of 3: Ranger + Roxie Raccoon + Paulie Pigeon. Practise reading from notebooks (keep character names!) -> volunteers perform in front of the class!",
    "SLIDE 10 (BONUS — If Time: Draw & Label Your Park!, 0-15 min): Optional calm closer if drama wraps early! If drama & speaking take the whole block, skip straight to Goodbye!",
    "SLIDE 11 (Goodbye Song, 3 min): Tidy up notebooks & play your custom Goodbye Chant MP3!",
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
    add_txt(slide, 10.28, 0.37, 2.46, 0.52, badge, size=12.5, color=WHITE, bold=True, align=PP_ALIGN.CENTER)


def set_notes(slide, idx: int):
    slide.notes_slide.notes_text_frame.text = TEACHER_NOTES[idx]
