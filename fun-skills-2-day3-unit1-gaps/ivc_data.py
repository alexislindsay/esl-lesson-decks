"""Shared lesson data, Cambridge British English vocab, 1-min team game prompts, Q&A pairs, and PPTX helpers for Class IV C Day 3."""

from pathlib import Path
from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets"
FC_DIR = ASSETS / "flashcards"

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

# 12 Flashcards: 7 NEW Unit 1 Classroom Words + 5 Core Review Words
VOCAB_CARDS = [
    ("computer", "computer", True),
    ("keyboard", "keyboard", True),
    ("mouse", "mouse", True),
    ("bookcase", "bookcase", True),
    ("cupboard", "cupboard", True),
    ("poster", "poster", True),
    ("wall", "wall", True),
    ("desk", "desk", False),
    ("chair", "chair", False),
    ("ruler", "ruler", False),
    ("crayon", "crayon", False),
    ("rubber", "rubber / eraser", False),
]

# 1-Minute Team Grammar Game (Purely visual item counts — NO text clues! Includes NEW vocab + core items!)
# (slug_or_emoji, count, question, valid_starters, valid_art, valid_obj)
BUILDER_QS = [
    ("computer", 1, "What's this?", ["This is", "It's"], "a", "computer."),
    ("keyboard", 2, "What are these?", ["These are", "They're"], "— (none)", "keyboards."),
    ("mouse", 1, "What's this?", ["This is", "It's"], "a", "mouse."),
    ("bookcase", 1, "What's this?", ["This is", "It's"], "a", "bookcase."),
    ("cupboard", 2, "What are these?", ["These are", "They're"], "— (none)", "cupboards."),
    ("poster", 3, "What are these?", ["These are", "They're"], "— (none)", "posters."),
    ("rubber", 1, "What's this?", ["This is", "It's"], "an", "eraser."),
    ("rubber", 2, "What are these?", ["These are", "They're"], "— (none)", "erasers."),
    ("ruler", 1, "What's this?", ["This is", "It's"], "a", "ruler."),
    ("ruler", 3, "What are these?", ["These are", "They're"], "— (none)", "rulers."),
    ("crayon", 3, "What are these?", ["These are", "They're"], "— (none)", "crayons."),
    ("crayon", 1, "What's this?", ["This is", "It's"], "a", "crayon."),
    ("desk", 2, "What are these?", ["These are", "They're"], "— (none)", "desks."),
    ("desk", 1, "What's this?", ["This is", "It's"], "a", "desk."),
    ("chair", 1, "What's this?", ["This is", "It's"], "a", "chair."),
    ("chair", 3, "What are these?", ["These are", "They're"], "— (none)", "chairs."),
    ("computer", 2, "What are these?", ["These are", "They're"], "— (none)", "computers."),
    ("keyboard", 1, "What's this?", ["This is", "It's"], "a", "keyboard."),
]

# A-Z Alphabet (focused on spelling names like E-V-A, S-U-E, B-E-N, T-O-M!)
ABC_LIST = [
    ("A", "/eɪ/", True), ("B", "/biː/", False), ("C", "/siː/", False), ("D", "/diː/", False),
    ("E", "/iː/", True), ("F", "/ef/", False), ("G", "/dʒiː/", False), ("H", "/eɪtʃ/", False),
    ("I", "/aɪ/", True), ("J", "/dʒeɪ/", False), ("K", "/keɪ/", False), ("L", "/el/", False),
    ("M", "/em/", False), ("N", "/en/", False), ("O", "/əʊ/", True), ("P", "/piː/", False),
    ("Q", "/kjuː/", False), ("R", "/ɑː/", False), ("S", "/es/", False), ("T", "/tiː/", False),
    ("U", "/juː/", True), ("V", "/viː/", False), ("W", "/ˈdʌb.əl.juː/", False), ("X", "/eks/", False),
    ("Y", "/waɪ/", False), ("Z", "/zed/", False),
]

# Unit 1 Spelling & Missing-Letters Check-Up (All 15 Core Words: 7 Dictation + 8 Missing Letters!)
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

# Question -> Answer Connection Board (Slide 9!)
QA_PAIRS = [
    ("q1", "☝️ What's this?", "It's a keyboard! / It's an eraser!", "1 thing -> It's a / an ...", "#059669", "#ecfdf5"),
    ("q2", "🖐️ What are these?", "They're crayons! / These are desks!", "2+ things -> They're / These are ...s", "#0284c7", "#e0f2fe"),
    ("q3", "🔢 How many desks?", "There are three desks! / Three!", "Count! -> Number + item", "#db2777", "#fdf2f8"),
    ("q4", "🔤 How do you spell Sue?", "S - U - E !", "Letters! -> Spell each letter", "#d97706", "#fef3c7"),
]

TEACHER_NOTES = [
    "SLIDE 1 (Plan + Super Simple Songs Hello!, 4 min): Show today's 6 squares. Play the embedded Super Simple Songs 'Hello!' MP4 and get everyone moving!",
    "SLIDE 2 (Weather Combos + PAIR Greeting Exchange, 5 min): Pick today's weather combo together as a class ('Today is sunny and cold!'). Then put students into PAIRS at their desks for a 2-minute partner greeting exchange!",
    "SLIDE 3 (Year 4 Rule — 3 Before Me, 1 min): Quick reminder before notebook work: 1. Read directions & Example #1 -> 2. Ask your desk partner -> 3. Stay seated & raise your hand ('Excuse me, I don't understand.'). No desk queue!",
    "SLIDE 4 (Classroom Flashcards — 7 NEW + 5 Review, 7 min): Introduce the 7 missing Unit 1 words (computer, keyboard, mouse, bookcase, cupboard, poster, wall) + review 5 core items. Tap to 3D-flip each card! Finish with a 1-min TPR check of 'next to' ('Put your pen NEXT TO your book!').",
    "SLIDE 5 (1-MINUTE Team Grammar Game — 5 Rounds, 9 min): Same Drag/Tap Sentence Combo Builder from Friday, now with 1:00 timer, 5 rounds, and NEW classroom items! Point to 'What's this?' vs 'What are these?' on every turn so they connect Question -> Answer!",
    "SLIDE 6 (Quick ABC Alphabet Check, 3 min): Rapid A-Z chant before Track 2 & Spelling Check! Spotlight tricky vowels A/E/I/U and G/J, V/W.",
    "SLIDE 7 (Unit 1 Track 2 Listening — 4 School Bags, 8 min): NO BOOK NEEDED! Students open notebooks and write: Bag 1 = ___, Bag 2 = ___, Bag 3 = Eva (Ex.), Bag 4 = ___. Play Track 2 twice! Remind them to say 'Can you say that again, please?' if they need a replay! Answers: 1=Tom (pink & blue), 2=Sue (green), 3=Eva (orange), 4=Ben (yellow).",
    "SLIDE 8 (Unit 1 Spelling & Missing-Letters Check-Up — COLLECT PAPER!, 8 min): Students tear out 1 sheet of notebook paper and write their NAME at the top. PART 1 (Listen & Write — 7 words, 3.5 min): Spell each word aloud slowly twice (do NOT show answers!): 1. P-E-N (pen) | 2. B-O-O-K (book) | 3. D-E-S-K (desk) | 4. W-A-L-L (wall) | 5. R-U-L-E-R (ruler) | 6. M-O-U-S-E (mouse) | 7. C-R-A-Y-O-N (crayon). PART 2 (Missing Letters — 8 words, 4.5 min): Students copy & complete 1-8 from the board (poster, bookcase, cupboard, computer, keyboard, notebook, pencil, rubber). COLLECT ALL PAPERS to correct! (Optional: tap 'Show Answers' ONLY after collecting!)",
    "SLIDE 9 (Quick Question -> Answer Connection Board, 4 min): Rapid whole-class check! Tap a Question on the left -> students shout the matching Answer on the right. Drill: 'Can you say that again, please?'",
    "SLIDE 10 (Pair Q&A Desk Challenge — ZERO-CONFUSION LAUNCH, 4 min): DO NOT explain in long sentences! (1) SEAT SPLIT: 'Window side = A! Hands up A! Door side = B! Hands up B!' (2) FISHBOWL DEMO: Point to 1 confident pair to do ONLY Card 1 aloud. (3) LOCKSTEP START: 'All A's, touch 1 thing and ask Card 1... GO!' (4) After 1:30, tap 🔄 SWAP A/B so B asks 1-4!",
    "SLIDE 11 (Goodbye Song & Wrap-Up, 2 min): Tidy up desks, remind them to bring Fun Skills 2 books on Friday, and play your custom Goodbye Chant Song!",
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
