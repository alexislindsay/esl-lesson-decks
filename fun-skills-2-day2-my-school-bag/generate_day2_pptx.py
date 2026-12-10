"""Build Android-Smartboard-safe 10-slide Native PowerPoint (.pptx) for Class IV C Day 2."""

from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

BASE_DIR = Path(__file__).resolve().parent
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


def _box(s, x, y, w, h, fill=WHITE, border=INDIGO, text="", pt=20, col=NAVY, bold=True, align=PP_ALIGN.CENTER):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.08; sh.shadow.inherit = False
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    sh.line.color.rgb = border; sh.line.width = Pt(2.4)
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.14)
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(pt), bold, col
    return sh


def _hdr(s, badge, title, sub=""):
    _box(s, 0.55, 0.30, 3.8, 0.42, fill=INDIGO, border=INDIGO, text=badge, pt=13, col=WHITE)
    tb = s.shapes.add_textbox(Inches(0.55), Inches(0.80), Inches(12.23), Inches(0.95))
    tf = tb.text_frame; tf.word_wrap = True
    r = tf.paragraphs[0].add_run(); r.text = title
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(31), True, INDIGO
    if sub:
        r2 = tf.add_paragraph().add_run(); r2.text = sub
        r2.font.name, r2.font.size, r2.font.bold, r2.font.color.rgb = "Segoe UI", Pt(16), True, SLATE


def main():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    b = prs.slide_layouts[6]

    # SLIDE 1: SQUARE-GRID 2-HOUR AGENDA (Clean 3x2 + 2x2 squares — NO skinny rectangles!)
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "CLASS IV C  •  FUN SKILLS 2  •  110 MIN", "My School Bag — 2-Hour Plan", "Friday Double Lesson (Hour 1: 55 min  +  Hour 2: 55 min)")
    _box(s, 0.55, 1.92, 6.85, 4.45, fill=RGBColor(238, 242, 255), border=INDIGO, text="")
    _box(s, 0.72, 2.06, 2.40, 0.40, fill=INDIGO, border=INDIGO, text="HOUR 1  •  55 MIN", pt=13, col=WHITE)
    h1 = [("1. Hello\n10m", AMBER), ("2. Bag Check\n8m", GREEN), ("3. Story\n15m", BLUE), ("4. Grammar\n8m", PURPLE), ("5. Match Game\n7m", PINK), ("6. Tidy TPR\n7m", ORANGE)]
    for i, (t, c) in enumerate(h1):
        _box(s, 0.75 + (i % 3) * 2.18, 2.62 + (i // 3) * 1.80, 2.02, 1.62, fill=WHITE, border=c, text=t, pt=18, col=c)

    _box(s, 7.62, 1.92, 5.16, 4.45, fill=RGBColor(236, 253, 245), border=GREEN, text="")
    _box(s, 7.80, 2.06, 2.40, 0.40, fill=GREEN, border=GREEN, text="HOUR 2  •  55 MIN", pt=13, col=WHITE)
    h2 = [("7. Skit Prep\n10m", AMBER), ("8. Show Time!\n25m", ORANGE), ("9. Worksheet\n15m", BLUE), ("10. Goodbye\n5m", CORAL)]
    for i, (t, c) in enumerate(h2):
        _box(s, 7.82 + (i % 2) * 2.42, 2.62 + (i // 2) * 1.80, 2.26, 1.62, fill=WHITE, border=c, text=t, pt=18, col=c)
    _box(s, 0.55, 6.52, 12.23, 0.68, fill=INDIGO, border=AMBER, text="HELLO CHANT: \"1, 2, 3, come on! Hello, hello, how are you? I'm fine, thanks! How about you?\"", pt=16.5, col=WHITE)

    # SLIDE 2: Warm-Up Greeting Swap
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 1  •  STEP 1  •  10 MIN", "Date, Weather & Room Greeting!", "Friday, 11 December  •  Sunny / Cloudy / Rainy / Windy / Cold")
    _box(s, 0.55, 2.10, 5.95, 4.75, fill=RGBColor(254, 243, 199), border=AMBER, text="LEFT HALF OF ROOM ASKS:\n\n\"Hello, hello!\nHow are you today?\"\n\n\"Fine also!\"", pt=26, col=NAVY)
    _box(s, 6.83, 2.10, 5.95, 4.75, fill=RGBColor(224, 242, 254), border=BLUE, text="RIGHT HALF OF ROOM ANSWERS:\n\n\"I'm fine, thanks!\nHow about you?\"\n\n(Then SWAP SIDES!)", pt=26, col=NAVY)

    # SLIDE 3: Day 1 Drawing Check
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 1  •  STEP 2  •  8 MIN", "Check Your School Bag Drawing!", "Check a / an / plural -s in your notebook!")
    _box(s, 0.55, 2.05, 12.23, 2.25, fill=RGBColor(255, 251, 235), border=AMBER, text="\"I've got  A  ruler,  AN  eraser,\nand three pencil-S  in my school bag.\"", pt=30, col=INDIGO)
    for i, (t, c) in enumerate([("A\n1 consonant item\n(a ruler, a pencil)", GREEN), ("AN\n1 vowel (a, e, i, o, u)\n(an eraser, an apple)", PINK), ("-S\n2+ items (plural)\n(three pencils)", BLUE)]):
        _box(s, 0.55 + i * 4.18, 4.60, 3.92, 2.35, fill=WHITE, border=c, text=t, pt=21, col=c)

    # SLIDE 4: Shared Reading "That's My Bag!"
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 1  •  STEP 3  •  15 MIN", "Story Read-Along: \"That's My Bag!\"", "Follow along on your printed half-sheet script!")
    script = (
        "A: Hi!     B: Hi! How are you?     A: I'm fine, thanks! How about you?     B: I'm fine also!\n\n"
        "C: Look! I've got a [colour] bag! Inside the bag:\n"
        "     1. This is a [ruler / pencil].     2. This is an [eraser / apple].     3. These are [three crayons].\n\n"
        "D: Hey, that's my [colour] bag!  Put the [item] IN the bag, please!\n"
        "C: Yes! Here you are!     D: Thank you!     ALL: Goodbye!"
    )
    _box(s, 0.55, 2.00, 12.23, 5.05, fill=WHITE, border=INDIGO, text=script, pt=21, col=NAVY, align=PP_ALIGN.LEFT)

    # SLIDE 5: Mini-ESA Grammar Discovery
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 1  •  STEP 4  •  8 MIN", "Grammar Discovery: 1 vs. 2+  &  a vs. an", "Singular (1 thing) vs. Plural (2+ things)")
    _box(s, 0.55, 2.05, 5.95, 2.35, fill=RGBColor(236, 253, 245), border=GREEN, text="1 THING (Singular):\nThis is a ruler.  /  It's a ruler.", pt=24, col=NAVY)
    _box(s, 6.83, 2.05, 5.95, 2.35, fill=RGBColor(240, 249, 255), border=BLUE, text="2+ THINGS (Plural):\nThese are crayons.  /  They're crayons.", pt=24, col=NAVY)
    _box(s, 0.55, 4.65, 5.95, 2.35, fill=RGBColor(253, 242, 248), border=PINK, text="VOWELS (A, E, I, O, U) -> AN:\nan eraser  •  an apple", pt=24, col=PINK)
    _box(s, 6.83, 4.65, 5.95, 2.35, fill=WHITE, border=INDIGO, text="QUICK CHECK:\n1 eraser -> It's an eraser!\n2 books -> They're books!", pt=22, col=INDIGO)

    # SLIDE 6: Team Matching Game
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 1  •  STEP 5  •  7 MIN", "Team Matching Game! (Team 1 vs. Team 2)", "Match each item with: This is a / This is an / These are!")
    items6 = ["1 pencil -> This is a", "3 crayons -> These are", "1 eraser -> This is an", "2 books -> These are", "1 apple -> This is an", "4 rulers -> These are"]
    for i, t in enumerate(items6):
        _box(s, 0.55 + (i % 2) * 6.22, 2.05 + (i // 2) * 1.72, 6.00, 1.48, fill=WHITE, border=PURPLE, text=t, pt=24, col=NAVY)

    # SLIDE 7: Imperative TPR ("Let's Tidy Up!")
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 1  •  STEP 6  •  7 MIN", "Let's Tidy Up! (IN vs. ON)", "Listen and do the action with your school objects!")
    _box(s, 0.55, 2.05, 5.95, 1.55, fill=RGBColor(236, 253, 245), border=GREEN, text="IN (Inside):\n\"Put the ruler IN the bag!\"", pt=23, col=NAVY)
    _box(s, 6.83, 2.05, 5.95, 1.55, fill=RGBColor(240, 249, 255), border=BLUE, text="ON (On Top):\n\"Put the book ON the desk!\"", pt=23, col=NAVY)
    cmds7 = "1. Put the pencil IN the bag, please!\n2. Put the ruler ON the chair, please!\n3. Put the eraser IN the pencil case!\n4. Put the book ON your head!\n5. Put the crayons IN the bag!"
    _box(s, 0.55, 3.85, 12.23, 3.15, fill=WHITE, border=PINK, text=cmds7, pt=22, col=NAVY, align=PP_ALIGN.LEFT)

    # SLIDE 8: Hour 2 Skit Prep & Performances
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 2  •  STEPS 7-8  •  35 MIN", "Act Out \"That's My Bag!\"", "10 min Prep  +  25 min Group Performances (Groups 1-6)")
    for i, (t, c) in enumerate([("STEP 1\nGroups of 4\n(A, B, C, D)", INDIGO), ("STEP 2\nPut 3-4 items\nin 1 bag", GREEN), ("STEP 3\nFill blanks on\nyour script", PINK), ("STEP 4\nPerform at\nthe front!", ORANGE)]):
        _box(s, 0.55 + i * 3.10, 2.15, 2.92, 3.55, fill=WHITE, border=c, text=t, pt=22, col=c)
    _box(s, 0.55, 6.00, 12.23, 0.95, fill=INDIGO, border=AMBER, text="GROUPS:   Group 1  •  Group 2  •  Group 3  •  Group 4  •  Group 5  •  Group 6", pt=21, col=WHITE)

    # SLIDE 9: Worksheet Check-Up & Sentence Building Key
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "HOUR 2  •  STEP 9  •  15 MIN", "Worksheet Check-Up: Build the Sentences!", "Check Part 1 (Matching) & Part 2 (It's a / It's an / They're) together!")
    ans1 = "PART 1 (MATCHING):\n1. This is a ruler.\n2. This is an eraser.\n3. These are crayons.\n4. This is a pencil.\n5. These are books.\n6. This is an apple."
    ans2 = "PART 2 (SENTENCES):\n1. It's a pencil.\n2. They're books.\n3. It's an eraser.\n4. They're crayons.\n5. It's an apple.\n\nPART 3: \"I've got a ___, an ___ and ___!\""
    _box(s, 0.55, 2.05, 5.95, 5.00, fill=WHITE, border=GREEN, text=ans1, pt=21, col=NAVY, align=PP_ALIGN.LEFT)
    _box(s, 6.83, 2.05, 5.95, 5.00, fill=WHITE, border=BLUE, text=ans2, pt=20, col=NAVY, align=PP_ALIGN.LEFT)

    # SLIDE 10: Goodbye & Wrap-Up
    s = prs.slides.add_slide(b); _bg(s, INDIGO)
    _box(s, 0.55, 0.55, 12.23, 0.90, fill=AMBER, border=AMBER, text="AMAZING WORK, CLASS IV C!  •  LAST 5 MINUTES", pt=22, col=NAVY)
    _box(s, 0.55, 1.80, 12.23, 3.30, fill=WHITE, border=AMBER, text="\"1, 2, 3, let's go!\"\n\n\"Goodbye, goodbye...\nHope to see you next time!\"", pt=34, col=INDIGO)
    for i, (t, c) in enumerate([("Tidy Up!", GREEN), ("Great Job!", AMBER), ("Bring Your Book!", BLUE)]):
        _box(s, 0.55 + i * 4.18, 5.45, 3.92, 1.45, fill=c, border=WHITE, text=t, pt=26, col=WHITE)

    prs.save(str(OUT_PPTX))
    print(f"Generated {OUT_PPTX.name} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
