"""Shared lesson data, Cambridge British English word banks, and PPTX drawing helpers for Class III C Day 2."""

from pathlib import Path
from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets"
FC_DIR = ASSETS / "flashcards"
BOB_DIR = ASSETS / "bobbie"

# Shared high-contrast classroom palette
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
SLATE = RGBColor(0x47, 0x55, 0x69)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x0F, 0x17, 0x2A)

# 18-Word Approved Cambridge British English Spelling Bank (grouped into 4 buckets!)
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
        ("raspberry", "ras", "p", "berry", "🫐"),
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

# 12 Official Cambridge Pre A1 Starters Classroom Flashcards
SCHOOL_CARDS = [
    ("bag", "bag"), ("book", "book"), ("pencil", "pencil"), ("rubber", "rubber / eraser"),
    ("ruler", "ruler"), ("desk", "desk"), ("chair", "chair"), ("board", "board"),
    ("bookcase", "bookcase"), ("cupboard", "cupboard"), ("computer", "computer"), ("teacher", "teacher"),
]

# Missing Letters Game — ALL 30 WORDS (12 School Flashcards + ALL 18 Spelling Bank Words!)
# Tuple: (word, masked_spaced, missing_letters, img_filename_or_None, category)
MISSING_ITEMS = [
    # 12 Classroom Flashcards
    ("bag", "b _ g", ["a"], "bag.jpg", "school"),
    ("book", "b _ _ k", ["o", "o"], "book.jpg", "school"),
    ("pencil", "p _ n c _ l", ["e", "i"], "pencil.jpg", "school"),
    ("rubber", "r _ b b _ r", ["u", "e"], "rubber.jpg", "school"),
    ("ruler", "r _ l _ r", ["u", "e"], "ruler.jpg", "school"),
    ("desk", "d _ s k", ["e"], "desk.jpg", "school"),
    ("chair", "c h _ _ r", ["a", "i"], "chair.jpg", "school"),
    ("board", "b _ _ r d", ["o", "a"], "board.jpg", "school"),
    ("bookcase", "b _ _ k c _ s e", ["o", "o", "a"], "bookcase.jpg", "school"),
    ("cupboard", "c _ p b _ _ r d", ["u", "o", "a"], "cupboard.jpg", "school"),
    ("computer", "c _ m p _ t _ r", ["o", "u", "e"], "computer.jpg", "school"),
    ("teacher", "t _ _ c h _ r", ["e", "a", "e"], "teacher.jpg", "school"),
    # All 18 Spelling Bank Words
    ("three", "t h r _ _", ["e", "e"], None, "bank"),
    ("blue", "b l _ _", ["u", "e"], None, "bank"),
    ("pink", "p _ n k", ["i"], None, "bank"),
    ("green", "g r _ _ n", ["e", "e"], None, "bank"),
    ("black", "b l a _ _", ["c", "k"], None, "bank"),
    ("yellow", "y _ l l _ w", ["e", "o"], None, "bank"),
    ("apple", "a _ _ l e", ["p", "p"], None, "bank"),
    ("cherry", "c h e _ _ y", ["r", "r"], None, "bank"),
    ("strawberry", "s t r _ w b _ r r y", ["a", "e"], None, "bank"),
    ("raspberry", "r a s _ b e r r y", ["p"], None, "bank"),
    ("blueberry", "b l _ _ b e r r y", ["u", "e"], None, "bank"),
    ("coconut", "c _ c _ n _ t", ["o", "o", "u"], None, "bank"),
    ("sushi", "s u _ _ i", ["s", "h"], None, "bank"),
    ("ice cream", "i c _   c r _ _ m", ["e", "e", "a"], None, "bank"),
    ("hi", "_ i", ["h"], None, "bank"),
    ("hello", "h _ l l _", ["e", "o"], None, "bank"),
    ("waving", "w a v _ _ g", ["i", "n"], None, "bank"),
    ("saying", "s a y _ _ g", ["i", "n"], None, "bank"),
]

# A-Z Phonics Chart (letter, phonics cue, anchor word, emoji, is_vowel)
ABC_DATA = [
    ("A", "/æ/", "apple", "🍎", True), ("B", "/b/", "bag", "🎒", False), ("C", "/k/", "coconut", "🥥", False),
    ("D", "/d/", "desk", "🪑", False), ("E", "/e/", "egg", "🥚", True), ("F", "/f/", "five", "🖐️", False),
    ("G", "/g/", "green", "🟢", False), ("H", "/h/", "hello", "👋", False), ("I", "/ɪ/", "ice cream", "🍦", True),
    ("J", "/dʒ/", "jam", "🍓", False), ("K", "/k/", "kite", "🪁", False), ("L", "/l/", "lemon", "🍋", False),
    ("M", "/m/", "milk", "🥛", False), ("N", "/n/", "nine", "9️⃣", False), ("O", "/ɒ/", "orange", "🍊", True),
    ("P", "/p/", "pink", "🩷", False), ("Q", "/kw/", "queen", "👑", False), ("R", "/r/", "ruler", "📏", False),
    ("S", "/s/", "sushi", "🍣", False), ("T", "/t/", "tree", "🌲", False), ("U", "/ʌ/", "up", "⬆️", True),
    ("V", "/v/", "van", "🚐", False), ("W", "/w/", "waving", "🙋", False), ("X", "/ks/", "box", "📦", False),
    ("Y", "/j/", "yellow", "🟡", False), ("Z", "/z/", "zoo", "🦓", False),
]

TEACHER_NOTES = [
    "SLIDE 1 (Agenda + Hello Song, 5 min): Point to today's Hour 1 & Hour 2 squares. Press Play on the embedded Super Simple Songs 'Hello!' video and do the hand actions together.",
    "SLIDE 2 (Date, Weather Combos & Call-and-Response, 8 min): Tap today's date (Tuesday, 15 December). Pick TWO weather parts (e.g., Sunny + Cold -> 'Today is sunny and cold!'). Split room into A (left) and B (right) for the 4-line chant, then hit Swap!",
    "SLIDE 3 (Classroom Rule — LOOK, READ, ASK!, 2 min): Point silently to the 3 icons BEFORE handing back worksheets! Zero line at Teacher's desk — stay in your seat, look & read first, then raise your hand and say 'Teacher, help please!'",
    "SLIDE 4 (Meet Bobbie Review Page 1, 10 min): Hand back their Meet Bobbie sheets. Check Ex. 1 colour lines using the official Answer Key on the left, then tap to reveal Ex. 2 answers (green & pink, 3/three, waving / saying hi / saying hello).",
    "SLIDE 5 (Meet Bobbie Review Page 2, 8 min): Read Bobbie's short story aloud together and tap blanks (1: peas, 2: grapes, 3: tree). Invite 3-4 volunteers to share one favourite from Ex. 4 before moving to Spelling Detective!",
    "SLIDE 6 (18-Word Spelling Detective Bank, 14 min): Leave this 4-box bank on screen! Students find their circled words on Meet Bobbie and write the correct British English spelling. Fast finishers copy 6 words + mini doodles into their notebook. Circulate to help individual one-off words (e.g. aeroplane, telescope).",
    "SLIDE 7 (ABC Phonics Check, 8 min — End of Hour 1): Drill A-Z sounds quickly! Spend 2 extra minutes on Italian traps: A (/eɪ/) vs E (/iː/) vs I (/aɪ/), G vs J, pronounced H ('hello!'), and W ('waving').",
    "SLIDE 8 (Hour 2 — 12 Official Cambridge Classroom Flashcards, 8 min): Say each classroom item aloud and tap to flip & check! Play quick 'Point to the desk / chair / board / door!' around the room (works even with NO books!).",
    "SLIDE 9 (Missing Letters Team Game — ALL 30 WORDS!, 12 min): All 12 school words + all 18 spelling-bank words! Split into Team 1 vs Team 2. Use filter buttons (All 30 / School 12 / Bank 18) or Shuffle! Students spell the missing letter(s) aloud using ABC phonics.",
    "SLIDE 10 (Track 2 Listening — Unit 1 Page 7, 10 min): First read the 6 names aloud together (Hugo, Alice, Bill, Sam, Sue, Lucy). Play Track 2 once just listening! Then play again, pausing after each name so students point to the child on screen and tap the box to check!",
    "SLIDE 11 (Track 2 Answer Key Check, 3 min): Review all 6 children together: Hugo (drawing on the board), Alice (playing on the computer), Bill (putting a book in the bookcase), Sam (learning English on a tablet), Sue (sitting at her desk), Lucy (standing in front of the window).",
    "SLIDE 12 (Pair Greeting Skit + Video Clip, 8 min): Press 'Play Greetings Only (0:00-0:07)' so students watch Roxy & Paulie greet each other. Put students into pairs of 2 (10 pairs) to practise the 4-line dialogue for 4-5 minutes!",
    "SLIDE 13 (Showtime Stage — 10 Pairs Perform!, 14 min): Leave the 4-line script big on screen for confidence. Call pairs 1 to 10 up to the front and tap each pair's star badge after they bow!",
    "SLIDE 14 (Goodbye Song & Wrap-Up, 5 min): Tidy desks, remind students to bring Fun Skills 1 books next time, and play your embedded Goodbye Chant Song!",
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
    add_txt(slide, 0.55, 0.28, 9.6, 0.70, title, size=24, color=NAVY, bold=True)
    add_rect(slide, 10.25, 0.37, 2.52, 0.52, accent)
    add_txt(slide, 10.28, 0.37, 2.46, 0.52, badge, size=13, color=WHITE, bold=True, align=PP_ALIGN.CENTER)


def set_notes(slide, idx: int):
    slide.notes_slide.notes_text_frame.text = TEACHER_NOTES[idx]
