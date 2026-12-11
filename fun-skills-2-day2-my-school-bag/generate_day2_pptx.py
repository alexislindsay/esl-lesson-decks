"""Build illustrated, Android-Smartboard-safe 11-slide PPTX (+ PDF) for Class IV C Day 2."""

from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt
from day2_icons_gen import build_all_icons

BASE_DIR = Path(__file__).resolve().parent
ICONS = BASE_DIR / "assets" / "icons"
OUT_PPTX = BASE_DIR / "Class_IV_C_Day2_My_School_Bag.pptx"

INDIGO = RGBColor(49, 46, 129)
PURPLE = RGBColor(124, 58, 237)
BLUE = RGBColor(2, 132, 199)
GREEN = RGBColor(16, 185, 129)
AMBER = RGBColor(217, 119, 6)
PINK = RGBColor(219, 39, 119)
CORAL = RGBColor(225, 29, 72)
ORANGE = RGBColor(234, 88, 12)
NAVY = RGBColor(30, 41, 59)
SLATE = RGBColor(100, 116, 139)
WHITE = RGBColor(255, 255, 255)
BG = RGBColor(248, 250, 252)


def _bg(s, col=BG):
    f = s.background.fill; f.solid(); f.fore_color.rgb = col


def _pic(s, name, x, y, w=None, h=None):
    kw = {}
    if w: kw["width"] = Inches(w)
    if h: kw["height"] = Inches(h)
    return s.shapes.add_picture(str(ICONS / f"{name}.png"), Inches(x), Inches(y), **kw)


def _box(s, x, y, w, h, fill=WHITE, border=INDIGO, text="", pt=20, col=NAVY, bold=True, align=PP_ALIGN.CENTER, pad_l=0.14):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.08; sh.shadow.inherit = False
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    sh.line.color.rgb = border; sh.line.width = Pt(2.4)
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(pad_l); tf.margin_right = Inches(0.14)
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(pt), bold, col
    return sh


def _hdr(s, badge, title, sub=""):
    _box(s, 0.55, 0.28, 3.9, 0.42, fill=INDIGO, border=INDIGO, text=badge, pt=13, col=WHITE)
    tb = s.shapes.add_textbox(Inches(0.55), Inches(0.78), Inches(11.0), Inches(0.95))
    tf = tb.text_frame; tf.word_wrap = True
    r = tf.paragraphs[0].add_run(); r.text = title
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(31), True, INDIGO
    if sub:
        r2 = tf.add_paragraph().add_run(); r2.text = sub
        r2.font.name, r2.font.size, r2.font.bold, r2.font.color.rgb = "Segoe UI", Pt(16), True, SLATE


def main():
    build_all_icons(ICONS)
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    b = prs.slide_layouts[6]

    # SLIDE 1: SQUARE-GRID 2-HOUR AGENDA + ILLUSTRATED ICONS
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "CLASS IV C  •  FUN SKILLS 2  •  110 MIN", "My School Bag — 2-Hour Plan", "Friday Double Lesson (Hour 1: 55 min  +  Hour 2: 55 min)")
    _pic(s, "bag", 11.45, 0.32, h=1.35)
    _box(s, 0.55, 1.92, 6.85, 4.45, fill=RGBColor(238, 242, 255), border=INDIGO)
    _box(s, 0.72, 2.04, 2.40, 0.40, fill=INDIGO, border=INDIGO, text="HOUR 1  •  55 MIN", pt=13, col=WHITE)
    h1 = [("1. Hello (8m)", "weather", AMBER), ("2. Vocab Flash (3m)", "bag", ORANGE), ("3. a / an / -s (8m)", "eraser", PURPLE), ("4. Check Drawing (8m)", "pencil", GREEN), ("5. Story (14m)", "books2", BLUE), ("6. 30s Game & Tidy", "in_bag", PINK)]
    for i, (t, ic, c) in enumerate(h1):
        x, y = 0.75 + (i % 3) * 2.18, 2.58 + (i // 3) * 1.84
        _box(s, x, y, 2.02, 1.66, fill=WHITE, border=c)
        if ic == "weather":
            _pic(s, ic, x + 0.22, y + 0.20, h=0.66)
        else:
            _pic(s, ic, x + 0.58, y + 0.12, h=0.82)
        _box(s, x + 0.10, y + 1.04, 1.82, 0.50, fill=c, border=c, text=t, pt=13.5, col=WHITE)

    _box(s, 7.62, 1.92, 5.16, 4.45, fill=RGBColor(236, 253, 245), border=GREEN)
    _box(s, 7.80, 2.04, 2.40, 0.40, fill=GREEN, border=GREEN, text="HOUR 2  •  55 MIN", pt=13, col=WHITE)
    h2 = [("7. Skit Prep (10m)", "pencil", AMBER), ("8. Show Time! (25m)", "star", ORANGE), ("9. Worksheet (15m)", "eraser", BLUE), ("10. Goodbye (5m)", "apple", CORAL)]
    for i, (t, ic, c) in enumerate(h2):
        x, y = 7.82 + (i % 2) * 2.42, 2.58 + (i // 2) * 1.84
        _box(s, x, y, 2.26, 1.66, fill=WHITE, border=c)
        _pic(s, ic, x + 0.70, y + 0.12, h=0.82)
        _box(s, x + 0.10, y + 1.04, 2.06, 0.50, fill=c, border=c, text=t, pt=13.5, col=WHITE)
    _box(s, 0.55, 6.52, 12.23, 0.68, fill=INDIGO, border=AMBER, text="HELLO CHANT: \"1, 2, 3, come on! Hello, hello, how are you? I'm fine, thanks! How about you?\"", pt=16.5, col=WHITE)

    # SLIDE 2: Warm-Up Greeting Swap + Two Talking Heads Facing Each Other!
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 1  •  STEP 1  •  8 MIN", "Date, Weather & Greeting!", "Friday, 11 December  •  sunny / cloudy / rainy / windy / cold")
    _pic(s, "weather", 9.85, 0.42, h=1.25)
    _box(s, 0.55, 2.02, 5.95, 4.95, fill=RGBColor(254, 243, 199), border=AMBER)
    _pic(s, "talk_right", 2.55, 2.15, h=1.32)
    _box(s, 0.80, 3.60, 5.45, 1.48, fill=WHITE, border=AMBER, text="1. \"Hello, hello!\nHow are you today?\"", pt=23, col=NAVY)
    _box(s, 0.80, 5.26, 5.45, 1.48, fill=RGBColor(253, 230, 138), border=AMBER, text="3. \"Fine also!\nHow's the weather today?\"", pt=23, col=NAVY)
    _box(s, 6.83, 2.02, 5.95, 4.95, fill=RGBColor(224, 242, 254), border=BLUE)
    _pic(s, "talk_left", 8.85, 2.15, h=1.32)
    _box(s, 7.08, 3.60, 5.45, 1.48, fill=WHITE, border=BLUE, text="2. \"Hi, hello! I'm fine, thanks!\nHow about you?\"", pt=23, col=NAVY)
    _box(s, 7.08, 5.26, 5.45, 1.48, fill=RGBColor(186, 230, 253), border=BLUE, text="4. \"The weather today is\n[sunny / cloudy / rainy / cold]!\"", pt=23, col=NAVY)

    # SLIDE 3: Quick Vocab Refresher (12 Items = 9 Bag + Desk, Chair, Whiteboard/Smartboard!)
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 1  •  STEP 2  •  3 MIN", "Quick Flash: School Bag + 3 NEW Words!", "Listen, repeat & point to YOUR item! (Includes desk, chair, whiteboard/smartboard)")
    vocab12 = [
        ("books2", "book", AMBER), ("pen", "pen", AMBER), ("pencil", "pencil", AMBER), ("eraser", "rubber / eraser", AMBER),
        ("ruler", "ruler", AMBER), ("crayons3", "crayon", AMBER), ("notebook", "notebook", AMBER), ("pencil_case", "pencil case", AMBER),
        ("bag", "bag", AMBER), ("desk", "desk (NEW!)", INDIGO), ("chair", "chair (NEW!)", INDIGO), ("board", "whiteboard /\nsmartboard", INDIGO),
    ]
    for i, (ic, w, bd) in enumerate(vocab12):
        x, y = 0.55 + (i % 4) * 3.10, 2.02 + (i // 4) * 1.72
        _box(s, x, y, 2.94, 1.50, fill=WHITE, border=bd, text=w, pt=19, col=NAVY, pad_l=1.18, align=PP_ALIGN.LEFT)
        _pic(s, ic, x + 0.14, y + 0.28, h=0.94)

    # SLIDE 4: GRAMMAR FIRST! (a vs. an & 1 vs. 2+ BEFORE Checking Drawings!)
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 1  •  STEP 3  •  8 MIN", "Grammar First: a vs. an  &  1 vs. 2+", "Learn the rule first, then check YOUR Day 1 school bag drawing!")
    _box(s, 0.55, 2.05, 5.95, 2.35, fill=RGBColor(253, 242, 248), border=PINK, text="VOWELS (A, E, I, O, U) -> AN!\nan eraser  •  an apple", pt=23, col=PINK, pad_l=1.85, align=PP_ALIGN.LEFT)
    _pic(s, "eraser", 0.78, 2.55, h=1.32)
    _box(s, 6.83, 2.05, 5.95, 2.35, fill=RGBColor(236, 253, 245), border=GREEN, text="OTHER LETTERS (B, C, P, R...) -> A!\na pencil  •  a ruler  •  a book", pt=22, col=GREEN, pad_l=1.85, align=PP_ALIGN.LEFT)
    _pic(s, "pencil", 7.05, 2.55, h=1.32)
    _box(s, 0.55, 4.65, 5.95, 2.35, fill=WHITE, border=GREEN, text="\"What's this?\" (1 Thing):\nThis is a ruler.  /  It's a ruler.", pt=21, col=NAVY, pad_l=1.85, align=PP_ALIGN.LEFT)
    _pic(s, "ruler", 0.78, 5.15, h=1.32)
    _box(s, 6.83, 4.65, 5.95, 2.35, fill=RGBColor(240, 249, 255), border=BLUE, text="\"What are these?\" (2+):\nThese are crayons.  /  They're crayons.", pt=20, col=NAVY, pad_l=1.85, align=PP_ALIGN.LEFT)
    _pic(s, "crayons3", 7.05, 5.12, h=1.38)

    # SLIDE 5: NOW Check & Label YOUR Day 1 School Bag Drawing (With Drawing Visual!)
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 1  •  STEP 4  •  8 MIN", "Now Check & Label YOUR Day 1 Drawing!", "1. Open YOUR drawing  •  2. Label YOUR items (a / an / -s)  •  3. Check your sentence!")
    draw_gif = BASE_DIR.parent / "fun-skills-2-my-school-bag" / "assets" / "draw_school_bag.gif"
    _box(s, 0.55, 2.02, 4.75, 2.50, fill=RGBColor(250, 245, 255), border=PURPLE)
    s.shapes.add_picture(str(draw_gif), Inches(0.75), Inches(2.14), height=Inches(2.26))
    _box(s, 5.55, 2.02, 7.23, 2.50, fill=RGBColor(255, 251, 235), border=AMBER, text="\"I've got  A  _____,  AN  _____,\nand _____-S  in my school bag.\"", pt=25, col=INDIGO)
    for i, (t, ic, c) in enumerate([("A  (1 consonant)\na ruler · a book", "ruler", GREEN), ("AN  (vowel a,e,i,o,u)\nan eraser · an apple", "eraser", PINK), ("-S  (2+ plural)\ntwo books · three pencils", "crayons3", BLUE)]):
        x = 0.55 + i * 4.18
        _box(s, x, 4.74, 3.92, 2.25, fill=WHITE, border=c, text=t, pt=18, col=c, pad_l=1.35, align=PP_ALIGN.LEFT)
        _pic(s, ic, x + 0.18, 5.28, h=1.08)

    # SLIDE 6: Dual Listening & Reading "That's My Bag!" (Script Left + Embedded Offline MP4 Video Right!)
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 1  •  STEP 5  •  14 MIN", "Listen & Read: \"That's My Bag!\"", "Click the video on the right to play offline!  (Backup: youtu.be/iLNFzLZ1lNg)")
    script = (
        "Roxy (Raccoon): Hi!\n"
        "Paulie (Pigeon): Hi! How are you?\n"
        "Roxy: I'm fine, thanks! How about you?\n"
        "Paulie: I'm fine also!\n"
        "Larry (Lizard): Look! I've got a _______ (colour) bag!\n"
        "Roxy: What's this inside the bag?\n"
        "Larry: This is a _______.  This is an _______.  What are these?\n"
        "Reenie (Rabbit): These are _______!  Hey, that's my _______ (colour) bag!\n"
        "Put the _______ IN the bag, please!\n"
        "Larry: Yes! Here you are!\n"
        "Reenie: Thank you!\n"
        "ALL: Goodbye!"
    )
    _box(s, 0.55, 1.95, 7.65, 5.15, fill=WHITE, border=INDIGO, text=script, pt=15.5, col=NAVY, align=PP_ALIGN.LEFT)
    _box(s, 8.38, 1.95, 4.40, 5.15, fill=INDIGO, border=AMBER)
    _box(s, 8.55, 2.08, 4.06, 0.44, fill=AMBER, border=AMBER, text="CLICK TO PLAY VIDEO!", pt=14, col=NAVY)
    s.shapes.add_movie(
        str(BASE_DIR / "assets" / "thats_my_bag.mp4"),
        Inches(8.55), Inches(2.68), Inches(4.06), Inches(3.80),
        poster_frame_image=str(ICONS / "bag.png"),
        mime_type="video/mp4",
    )

    # SLIDE 7: 30-Second Team Combo Builder Game (Singular & Plural Pairs!)
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 1  •  STEP 6A  •  7 MIN", "30-Second Team Combo Game! (Team 1 vs. Team 2)", "Look at the picture count & build as many combos as you can in 30 seconds!")
    cols7 = [
        ("1. STARTER\n\nThis is\nThese are\nIt's\nThey're", INDIGO),
        ("2. ARTICLE\n\na\nan\n— (none)", PINK),
        ("3. OBJECT (1 vs. 2+)\n\nruler / rulers   •   eraser / erasers\ncrayon / crayons   •   pencil / pencils\nbook / books   •   apple / apples\ndesk / desks   •   chair / chairs", GREEN),
    ]
    for i, (t, c) in enumerate(cols7):
        _box(s, 0.55 + i * 4.18, 2.08, 3.92, 4.90, fill=WHITE, border=c, text=t, pt=(17 if i == 2 else 23), col=c, pad_l=0.28, align=PP_ALIGN.LEFT)

    # SLIDE 8: Imperative TPR ("Let's Tidy Up!") + IN / ON Visual Diagrams!
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 1  •  STEP 6B  •  7 MIN", "Let's Tidy Up! (IN vs. ON)", "Listen and do the action with your school objects!")
    _box(s, 0.55, 2.02, 5.95, 1.85, fill=RGBColor(236, 253, 245), border=GREEN, text="IN (Inside):\n\"Put the ruler IN\nthe bag!\"", pt=22, col=NAVY, pad_l=2.25, align=PP_ALIGN.LEFT)
    _pic(s, "in_bag", 0.72, 2.18, h=1.50)
    _box(s, 6.83, 2.02, 5.95, 1.85, fill=RGBColor(240, 249, 255), border=BLUE, text="ON (On Top):\n\"Put the book ON\nthe desk!\"", pt=22, col=NAVY, pad_l=2.25, align=PP_ALIGN.LEFT)
    _pic(s, "on_desk", 7.00, 2.18, h=1.50)
    cmds7 = "1. Put the pencil IN the bag, please!\n2. Put the ruler ON the chair, please!\n3. Put the eraser IN the pencil case!\n4. Put the book ON your head!     5. Put the crayons IN the bag!"
    _box(s, 0.55, 4.10, 12.23, 2.95, fill=WHITE, border=PINK, text=cmds7, pt=22, col=NAVY, align=PP_ALIGN.LEFT)

    # SLIDE 8: Hour 2 Skit Prep & Performances + Icons
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 2  •  STEPS 7-8  •  35 MIN", "Act Out \"That's My Bag!\"", "10 min Prep  +  25 min Group Performances (Groups 1-6)")
    for i, (t, ic, c) in enumerate([("STEP 1\nGroups of 4\nRoxy, Paulie,\nLarry, Reenie", "books2", INDIGO), ("STEP 2\nPut 3-4 items\nin 1 bag", "bag", GREEN), ("STEP 3\nFill blanks on\nyour script", "pencil", PINK), ("STEP 4\nPerform at\nthe front!", "star", ORANGE)]):
        x = 0.55 + i * 3.10
        _box(s, x, 2.05, 2.92, 3.68, fill=WHITE, border=c)
        _pic(s, ic, x + 0.84, 2.25, h=1.22)
        _box(s, x + 0.14, 3.65, 2.64, 1.92, fill=RGBColor(248, 250, 252), border=c, text=t, pt=19, col=c)
    _box(s, 0.55, 6.00, 12.23, 0.95, fill=INDIGO, border=AMBER, text="GROUPS:   Group 1  •  Group 2  •  Group 3  •  Group 4  •  Group 5  •  Group 6", pt=21, col=WHITE)

    # SLIDE 10: Reading Worksheet Check-Up Key (8+8 with Examples + Finish Conversation!)
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 2  •  STEP 9  •  15 MIN", "Worksheet Check-Up: Read & Match!", "Matches your unified B&W handout (8 + 8 with Examples  +  Finish the Conversation!)")
    ans1 = "PART 2 (READ & MATCH — 8 Items):\n1. This is a ruler. (Ex.)   5. This is a pencil.\n2. These are crayons.    6. These are apples.\n3. This is an eraser.      7. This is a desk.\n4. These are books.      8. These are chairs."
    ans2 = "PART 3 (READ & WRITE — 8 Inverted):\n1. They're rulers. (Ex.)   5. They're pencils.\n2. It's a crayon.            6. It's an apple.\n3. They're erasers.       7. They're desks.\n4. It's a book.              8. It's a chair.\n\nPART 4: Finish the Conversation! (What's in your bag?)"
    _box(s, 0.55, 2.05, 5.95, 5.00, fill=WHITE, border=GREEN, text=ans1, pt=19, col=NAVY, align=PP_ALIGN.LEFT)
    _box(s, 6.83, 2.05, 5.95, 5.00, fill=WHITE, border=BLUE, text=ans2, pt=19, col=NAVY, align=PP_ALIGN.LEFT)

    # SLIDE 10: Goodbye & Wrap-Up + Celebration Stars & Bag
    s = prs.slides.add_slide(b); _bg(s, INDIGO)
    _box(s, 0.55, 0.50, 12.23, 0.90, fill=AMBER, border=AMBER, text="AMAZING WORK, CLASS IV C!  •  LAST 5 MINUTES", pt=22, col=NAVY)
    gb = _box(s, 0.55, 1.75, 12.23, 3.30, fill=WHITE, border=AMBER, text="")
    tf = gb.text_frame
    for idx_l, (line, sz) in enumerate([("\"1, 2, 3, let's go!\"", 28), ("\"Goodbye, goodbye...", 34), ("Hope to see you next time!\"", 34)]):
        p = tf.paragraphs[0] if idx_l == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = line
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(sz), True, INDIGO
    _pic(s, "star", 0.85, 2.72, h=1.35)
    _pic(s, "star", 11.10, 2.72, h=1.35)
    for i, (t, ic, c) in enumerate([("Tidy Up!", "in_bag", GREEN), ("Great Job!", "star", AMBER), ("Bring Your Book!", "books2", BLUE)]):
        x = 0.55 + i * 4.18
        _box(s, x, 5.38, 3.92, 1.55, fill=c, border=WHITE, text=t, pt=23, col=WHITE, pad_l=1.25, align=PP_ALIGN.LEFT)
        _pic(s, ic, x + 0.16, 5.64, h=1.02)

    prs.save(str(OUT_PPTX))
    print(f"Generated illustrated {OUT_PPTX.name} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
