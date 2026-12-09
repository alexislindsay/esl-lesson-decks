"""Generate clean, Smartboard-ready backup PDFs for both Fun Skills 1 & Fun Skills 2 lessons."""

from pathlib import Path
import fitz
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent
INDIGO = RGBColor(49, 46, 129)
PURPLE = RGBColor(124, 58, 237)
TEAL = RGBColor(13, 148, 136)
BLUE = RGBColor(37, 99, 235)
AMBER = RGBColor(217, 119, 6)
CORAL = RGBColor(225, 29, 72)
GREEN = RGBColor(16, 185, 129)
NAVY = RGBColor(30, 41, 59)
SLATE = RGBColor(100, 116, 139)
WHITE = RGBColor(255, 255, 255)
BG = RGBColor(255, 251, 235)


def build_meet_bobbie_pdf():
    """Assemble crisp 8-page 16:9 PDF from Meet Bobbie slide images (+ Draw 4 Favourites model on Slide 6)."""
    d = ROOT / "fun-skills-1-meet-bobbie"
    out = d / "Classes_III_A_B_Fun_Skills_1_Meet_Bobbie_BACKUP.pdf"
    gif = Image.open(d / "assets" / "draw_4_favourites.gif")
    gif.seek(52)
    fav_png = d / "assets" / "_tmp_fav52.png"
    gif.convert("RGB").save(fav_png)

    doc = fitz.open()
    for i in range(1, 9):
        page = doc.new_page(width=960, height=540)
        page.insert_image(fitz.Rect(0, 0, 960, 540), filename=str(d / "assets" / "slides" / f"slide_{i:02d}.jpg"))
        if i == 6:
            page.insert_image(fitz.Rect(615, 392, 855, 524), filename=str(fav_png))
    doc.save(str(out), deflate=True)
    doc.close()
    fav_png.unlink(missing_ok=True)
    print(f"Built {out.name} ({out.stat().st_size:,} B, 8 pages)")


def _bg(slide, col=BG):
    f = slide.background.fill
    f.solid()
    f.fore_color.rgb = col


def _card(slide, x, y, w, h, fill=WHITE, border=INDIGO, text="", pt=20, col=NAVY, bold=True, align=PP_ALIGN.CENTER):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.10
    sh.shadow.inherit = False
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    sh.line.color.rgb = border
    sh.line.width = Pt(2.5)
    tf = sh.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.14)
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(pt), bold, col
    return sh


def _hdr(slide, step, title, sub=""):
    _card(slide, 0.55, 0.35, 3.6, 0.44, fill=INDIGO, border=INDIGO, text=step, pt=13, col=WHITE)
    tb = slide.shapes.add_textbox(Inches(0.55), Inches(0.86), Inches(12.2), Inches(0.95))
    tf = tb.text_frame
    tf.word_wrap = True
    r = tf.paragraphs[0].add_run()
    r.text = title
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(32), True, INDIGO
    if sub:
        r2 = tf.add_paragraph().add_run()
        r2.text = sub
        r2.font.name, r2.font.size, r2.font.bold, r2.font.color.rgb = "Segoe UI", Pt(16), True, SLATE


def build_school_bag_pptx():
    """Build clean 10-slide PPTX for Class IV C My School Bag (to export cleanly to backup PDF)."""
    d = ROOT / "fun-skills-2-my-school-bag"
    gif = Image.open(d / "assets" / "draw_school_bag.gif")
    gif.seek(54)
    model_png = d / "assets" / "_tmp_bag54.png"
    gif.convert("RGB").save(model_png)

    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    b = prs.slide_layouts[6]

    # 1. Plan
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "CLASS IV C • FS2 • 55 MIN", "Today's English Plan", "Wednesday, 9 December • Day 1: My School Bag")
    plan = [
        ("1. Hello & Rules\n(7 min)", AMBER), ("2. Pass the Elf\n(7 min)", GREEN), ("3. Colours & Fruits\n(6 min)", CORAL),
        ("4. School Bag & Game\n(9 min)", BLUE), ("5. 1. DRAW! & Write\n(15 min)", PURPLE), ("6. Stand Up & Bye\n(11 min)", TEAL),
    ]
    for i, (t, c) in enumerate(plan):
        _card(s, 0.55 + (i % 3) * 4.18, 2.05 + (i // 3) * 2.15, 3.92, 1.92, fill=WHITE, border=c, text=t, pt=24, col=c)
    _card(s, 0.55, 6.42, 12.23, 0.72, fill=INDIGO, border=AMBER, text="HELLO CHANT: \"1, 2, 3, come on! Hello, hello, how are you? I'm fine, how about you?\"", pt=17, col=WHITE)

    # 2. Welcome & Routine
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "STEP 1 • 4 MIN", "Welcome, Class IV C!", "Hello! How are you today?")
    _card(s, 0.55, 2.05, 12.23, 1.85, fill=WHITE, border=INDIGO, text="TODAY'S DATE:\nWednesday, 9 December", pt=30, col=INDIGO)
    for i, w in enumerate(["SUNNY", "CLOUDY", "RAINY", "WINDY", "COLD"]):
        _card(s, 0.55 + i * 2.48, 4.35, 2.30, 2.25, fill=WHITE, border=BLUE, text=w, pt=22, col=NAVY)

    # 3. Classroom Commands
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "STEP 1B • 3 MIN", "Classroom Commands!", "Listen, look & DO the action together!")
    cmds = ["1. Stand up!", "2. Sit down!", "3. Listen!", "4. Look!", "5. Quiet!", "6. Hands up!", "7. Open your book!", "8. Draw & Write!"]
    for i, c in enumerate(cmds):
        _card(s, 0.55 + (i % 4) * 3.10, 2.05 + (i // 4) * 2.45, 2.92, 2.18, fill=WHITE, border=PURPLE, text=c, pt=23, col=INDIGO)

    # 4. Pass the Elf
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "STEP 2 • 7 MIN", "Pass the Elf! Names & Spelling", "Catch the Elf & introduce yourself!")
    for i, (t, c) in enumerate([
        ("STEP 1\n\nStand at your desk", GREEN),
        ("STEP 2 • ROUND 1\n\nCatch the Elf!\n\"Hello, I'm ___!\"", AMBER),
        ("STEP 3 • ROUND 2\n\n\"How do you spell your name?\"\nA - L - E - X", INDIGO),
    ]):
        _card(s, 0.55 + i * 4.18, 2.10, 3.92, 4.75, fill=WHITE, border=c, text=t, pt=22, col=NAVY)

    # 5. Colour Touch & Felt Fruits
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "STEP 3 • 6 MIN", "Colour Touch & Felt Fruit Pass!", "Round 1: Touch the Colour!  •  Round 2: Pass 3-4 Felt Fruits!")
    cols = [("BLUE", BLUE), ("GREEN", GREEN), ("ORANGE", RGBColor(249, 115, 22)), ("PINK", RGBColor(236, 72, 153)), ("PURPLE", PURPLE), ("RED", CORAL), ("YELLOW", AMBER)]
    for i, (n, c) in enumerate(cols):
        _card(s, 0.55 + i * 1.76, 2.15, 1.62, 1.15, fill=c, border=c, text=n, pt=18, col=WHITE)
    _card(s, 0.55, 3.70, 12.23, 3.20, fill=WHITE, border=AMBER, text="FELT FRUIT PASS (18-20 Students):\nPass 3-4 felt fruits while music plays!\nMusic stops -> Hold it up & say COLOUR + FRUIT:\n\"A RED apple!\"   •   \"A YELLOW banana!\"   •   \"An ORANGE orange!\"", pt=23, col=NAVY)

    # 6. Meet My School Bag (Vocab Intro)
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "STEP 4A • 4 MIN", "Meet My School Bag!", "Listen, repeat & hold up your item!")
    items = ["book", "pen", "pencil", "rubber / eraser", "ruler", "crayon", "notebook", "pencil case", "bag"]
    for i, w in enumerate(items):
        _card(s, 0.55 + (i % 3) * 4.18, 2.00 + (i // 3) * 1.72, 3.92, 1.50, fill=WHITE, border=AMBER, text=w, pt=28, col=INDIGO)

    # 7. 30-Second Bag Brainstorm
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "STEP 4B • 5 MIN", "30-Second Bag Brainstorm!", "Shout as many school bag words as you can in 30 seconds!")
    _card(s, 0.55, 2.10, 12.23, 4.80, fill=WHITE, border=BLUE, text="CHECKLIST (9 TARGET WORDS):\n\nbook   •   pen   •   pencil\nrubber / eraser   •   ruler   •   crayon\nnotebook   •   pencil case   •   bag", pt=28, col=NAVY)

    # 8. 1. DRAW! My School Bag (with final labeled brown-hand model frame!)
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "STEP 5 • 15 MIN", "1. DRAW! My School Bag", "1. Draw & label your bag   •   2. Write your sentence!")
    s.shapes.add_picture(str(model_png), Inches(0.55), Inches(2.05), width=Inches(6.80), height=Inches(4.04))
    _card(s, 7.60, 2.05, 5.18, 4.04, fill=WHITE, border=AMBER, text="WRITE UNDER YOUR DRAWING:\n\n\"I've got a ____,\nan ____\nand ____\nin my school bag.\"", pt=25, col=NAVY)
    _card(s, 0.55, 6.28, 12.23, 0.78, fill=PURPLE, border=PURPLE, text="1. Draw & colour your bag + objects   |   2. Label & write your sentence!", pt=19, col=WHITE)

    # 9. Stand Up If It's True!
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "STEP 6 • 7 MIN", "Stand Up If It's True!", "In your drawing? STAND UP!  •  Not in your drawing? SIT DOWN!")
    stmts = [
        "1. \"I've got a RULER in my school bag!\"", "2. \"I've got a PENCIL!\"", "3. \"I've got an ERASER!\"",
        "4. \"I've got a NOTEBOOK!\"", "5. \"I've got a RED PEN!\"", "6. \"I've got THREE PENCILS!\"",
        "7. \"I've got an ELEPHANT in my school bag!\" (Silly!)",
    ]
    _card(s, 0.55, 2.05, 12.23, 4.95, fill=WHITE, border=CORAL, text="\n".join(stmts), pt=23, col=NAVY, align=PP_ALIGN.LEFT)

    # 10. Goodbye & Pack Up!
    s = prs.slides.add_slide(b); _bg(s, INDIGO)
    _card(s, 0.55, 0.65, 12.23, 0.90, fill=AMBER, border=AMBER, text="STEP 7 • LAST 4 MINUTES • GOODBYE & PACK UP!", pt=22, col=NAVY)
    _card(s, 0.55, 1.95, 12.23, 3.20, fill=WHITE, border=AMBER, text="\"1, 2, 3, let's go!\"\n\n\"Goodbye, goodbye,\nhope to see you next time!\"", pt=34, col=INDIGO)
    _card(s, 0.55, 5.50, 5.95, 1.35, fill=GREEN, border=WHITE, text="Tidy Up!", pt=28, col=WHITE)
    _card(s, 6.83, 5.50, 5.95, 1.35, fill=BLUE, border=WHITE, text="Bring Your Book on Friday!", pt=28, col=WHITE)

    tmp_pptx = d / "_tmp_bag_backup.pptx"
    prs.save(str(tmp_pptx))
    model_png.unlink(missing_ok=True)
    print(f"Built temp PPTX {tmp_pptx.name} (10 slides)")


if __name__ == "__main__":
    build_meet_bobbie_pdf()
    build_school_bag_pptx()
