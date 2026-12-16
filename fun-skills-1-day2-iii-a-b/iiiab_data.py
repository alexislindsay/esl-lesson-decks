"""Shared data, 18-word Bobbie Spelling Bank (with real raspberry!), ABC list, Missing Letters prompts & PPTX helpers for Classes III A & III B."""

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
CREAM = RGBColor(0xFF, 0xFB, 0xEB)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x0F, 0x17, 0x2A)

# 18-Word Bobbie Spelling Detective Bank (ico == "RASPBERRY" uses real pink-red raspberry.png!)
SPELLING_GROUPS = [
    ("🎨 Colours & Number (6)", AMBER, AMBER_LT, [
        ("three", "thr", "ee", "", "3️⃣"),
        ("blue", "bl", "ue", "", "🔵"),
        ("pink", "p", "ink", "", "🩷"),
        ("green", "gr", "ee", "n", "🟢"),
        ("black", "bla", "ck", "", "⚫"),
        ("yellow", "ye", "ll", "ow", "🟡"),
    ]),
    ("🍓 Fruits & Berries (6)", PINK, PINK_LT, [
        ("apple", "a", "pp", "le", "🍎"),
        ("cherry", "che", "rr", "y", "🍒"),
        ("strawberry", "straw", "berry", "", "🍓"),
        ("raspberry", "ras", "p", "berry", "RASPBERRY"),
        ("blueberry", "blue", "berry", "", "🫐"),
        ("coconut", "coco", "nut", "", "🥥"),
    ]),
    ("🍣 Yummy Food (2)", SKY, SKY_LT, [
        ("sushi", "su", "sh", "i", "🍣"),
        ("ice cream", "ice ", "cream", "", "🍦"),
    ]),
    ("👋 Greetings & Actions (4)", EMERALD, EMERALD_LT, [
        ("hi", "h", "i", "", "👋"),
        ("hello", "he", "ll", "o", "🗣️"),
        ("waving", "wav", "ing", "", "🙋"),
        ("saying", "say", "ing", "", "💬"),
    ]),
]

ABC_LIST = [
    ("A", "/eɪ/", True), ("B", "/biː/", False), ("C", "/siː/", False), ("D", "/diː/", False),
    ("E", "/iː/", True), ("F", "/ef/", False), ("G", "/dʒiː/", False), ("H", "/eɪtʃ/", False),
    ("I", "/aɪ/", True), ("J", "/dʒeɪ/", False), ("K", "/keɪ/", False), ("L", "/el/", False),
    ("M", "/em/", False), ("N", "/en/", False), ("O", "/əʊ/", True), ("P", "/piː/", False),
    ("Q", "/kjuː/", False), ("R", "/ɑː/", False), ("S", "/es/", False), ("T", "/tiː/", False),
    ("U", "/juː/", True), ("V", "/viː/", False), ("W", "/ˈdʌb.əl.juː/", False), ("X", "/eks/", False),
    ("Y", "/waɪ/", False), ("Z", "/zed/", False),
]

# Plain Missing Letters Team Game — All 18 Bobbie Spelling Bank words (zero extra twists!)
MISSING_WORDS = [
    ("three", [3, 4], "3️⃣"),
    ("blue", [2, 3], "🔵"),
    ("pink", [1, 2], "🩷"),
    ("green", [2, 3], "🟢"),
    ("black", [3, 4], "⚫"),
    ("yellow", [2, 3], "🟡"),
    ("apple", [1, 2], "🍎"),
    ("cherry", [3, 4], "🍒"),
    ("strawberry", [2, 5, 7], "🍓"),
    ("raspberry", [3, 4, 7], "RASPBERRY"),
    ("blueberry", [2, 4, 7], "🫐"),
    ("coconut", [2, 4, 6], "🥥"),
    ("sushi", [2, 3], "🍣"),
    ("ice cream", [1, 4, 6], "🍦"),
    ("hi", [1], "👋"),
    ("hello", [2, 3], "🗣️"),
    ("waving", [3, 4], "🙋"),
    ("saying", [3, 4], "💬"),
]

# Secret Message Spelling Dictation (Slide 7 — Teacher spells aloud letter by letter!)
SECRET_LINE1 = [("I", 1), ("LIKE", 4), ("ICE", 3), ("CREAM!", 5)]
SECRET_LINE2 = [("I", 1), ("DON'T", 4), ("LIKE", 4), ("PEAS!", 4)]

TEACHER_NOTES = [
    "SLIDE 1 (Plan + Super Simple Songs Hello!, 4 min): Show today's 4 big squares. Press Play on the embedded Super Simple Songs 'Hello!' MP4 and get everyone moving! (HTML5 class count-up timer starts automatically!)",
    "SLIDE 2 (Date, 2-Part Weather & Class Hello, 6 min): Pick today's date (Wednesday, 16 December) and 2-part weather combo ('Today is sunny and cold!'). Then split the room Left vs Right for the classic shouting-heads Call & Response Hello!",
    "SLIDE 3 (Year 3 Rule — LOOK -> READ -> ASK!, 2 min): Quick visual reminder before handing back Bobbie worksheets: 1. LOOK at the board -> 2. READ the word -> 3. Sit & RAISE YOUR HAND! No line at the teacher's desk!",
    "SLIDE 4 (Bobbie Spelling Detective Bank — 18 Words, 14 min): Hand back each student's actual Meet Bobbie worksheet with misspelled words circled. Students hunt for their circled words in the 4 buckets on the board and write the correct British English spelling on their paper!",
    "SLIDE 5 (ABC Alphabet Phonics + 'How do you spell that?', 8 min): Chant A-Z together (tap any letter to hear it!). Then hit the KEY UNIT 1 GOAL using Backchaining: '...spell that?' -> '...you spell that?' -> 'How do you spell that?'. Run 3 Open Pairs across the room: 'What's your name?' -> 'Marco.' -> 'How do you spell that?' -> 'M-A-R-C-O!'",
    "SLIDE 6 (Solo Challenge: Missing Letters — 30s or 45s per word!, 12 min): INDIVIDUAL GAME! Show the word with missing letters & hit Start (30s or 45s). Every student writes the FULL word in their notebook before time runs out! When the timer hits 0, reveal the word together -> anyone who spelled it right gives themselves +1 star in their notebook! Move straight to the next word even if someone isn't finished!",
    "SLIDE 7 (Unit 1 p. 7 Listening — Track 2 Classroom Scene, 10 min): Play Track 2 twice! Students listen and point to each child on the board: Hugo (drawing on board), Alice (computer), Bill (putting book in bookcase), Sam (tablet), Sue (sitting at desk), Lucy (in front of window). Tap the 6 grey pills on the scene to reveal each name!",
    "SLIDE 8 (Track 2 Answer Key — Who Is Who?, 2 min): Check all 6 children together: 1. Hugo (board), 2. Alice (computer), 3. Bill (bookcase), 4. Sam (tablet), 5. Sue (desk), 6. Lucy (window).",
    "SLIDE 9 (BONUS Secret Message Spelling Dictation!, If Time!): Tell students to open their notebook — 'LISTEN to the letters and crack the SECRET MESSAGE!' Spell slowly twice: LINE 1: I | L-I-K-E | I-C-E | C-R-E-A-M!  LINE 2: I | D-O-N-apostrophe-T | L-I-K-E | P-E-A-S! Tap Reveal at the end!",
    "SLIDE 10 (Your Turn Closer + Goodbye Song, 5 min): If there is time left, students write their own 2 sentences: 'I like ____.' and 'I don't like ____.' Finish with your custom Goodbye Chant Song!",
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
