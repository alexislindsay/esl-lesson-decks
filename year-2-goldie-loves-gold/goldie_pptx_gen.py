"""Build Android-Smartboard-safe 11-slide PowerPoint for Year 2 'Goldie Loves Gold!' (embedded story art + flashcards)."""

from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

BASE_DIR = Path(__file__).resolve().parent
STORY_DIR = BASE_DIR / "assets" / "story"
FC_DIR = BASE_DIR / "assets" / "flashcards"
OUT_PPTX = BASE_DIR / "Year2_Goldie_Loves_Gold.pptx"

GOLD_DARK = RGBColor(180, 83, 9)
GOLD = RGBColor(217, 119, 6)
GOLD_BG = RGBColor(255, 251, 235)
NAVY = RGBColor(15, 23, 42)
BLUE = RGBColor(37, 99, 235)
GREEN = RGBColor(5, 150, 105)
RED = RGBColor(220, 38, 38)
PURPLE = RGBColor(124, 58, 237)
WHITE = RGBColor(255, 255, 255)


def _bg(s, col=GOLD_BG):
    f = s.background.fill; f.solid(); f.fore_color.rgb = col


def _box(s, x, y, w, h, fill=WHITE, border=GOLD, text="", pt=20, col=NAVY, align=PP_ALIGN.CENTER):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.08; sh.shadow.inherit = False
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    sh.line.color.rgb = border; sh.line.width = Pt(2.6)
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(pt), True, col
    return sh


def _hdr(s, badge, title):
    _box(s, 0.55, 0.28, 3.8, 0.42, fill=GOLD, border=GOLD, text=badge, pt=13, col=WHITE)
    tb = s.shapes.add_textbox(Inches(0.55), Inches(0.76), Inches(12.2), Inches(0.75))
    r = tb.text_frame.paragraphs[0].add_run(); r.text = title
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(31), True, NAVY


def main():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    b = prs.slide_layouts[6]

    # SLIDE 1: Today's Plan + Embedded Offline Hello Song Video!
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "YEAR 2  •  MONDAY, 14 DECEMBER  •  55 MIN", "Welcome to English! — Goldie Loves Gold!")
    steps = [("1. Hello & Monday (6m)", RED), ("2. Elf Greeting (5m)", BLUE), ("3. Goldie Story (13m)", GOLD),
             ("4. Point & Play (9m)", GREEN), ("5. Big Crayon Craft (17m)", PURPLE), ("6. Goodbye (5m)", RED)]
    for i, (t, c) in enumerate(steps):
        _box(s, 0.55 + (i % 2) * 3.40, 1.80 + (i // 2) * 1.48, 3.22, 1.30, fill=WHITE, border=c, text=t, pt=18, col=c)
    _box(s, 7.45, 1.80, 5.33, 4.26, fill=NAVY, border=GOLD)
    _box(s, 7.62, 1.92, 5.00, 0.42, fill=GOLD, border=GOLD, text="HELLO SONG (CLICK TO PLAY OFFLINE!)", pt=13, col=WHITE)
    s.shapes.add_movie(
        str(BASE_DIR / "assets" / "hello_song.mp4"),
        Inches(7.62), Inches(2.48), Inches(5.00), Inches(3.40),
        poster_frame_image=str(STORY_DIR / "goldie_1_morning.jpg"),
        mime_type="video/mp4",
    )
    _box(s, 0.55, 6.25, 12.23, 0.80, fill=GOLD, border=GOLD_DARK, text="TODAY IS MONDAY!  •  Hello Song & Days of the Week", pt=22, col=WHITE)

    # SLIDE 2: Half-and-Half Greeting (With Facing Shouting Heads!)
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "STEP 2  •  5 MIN", "Half-and-Half Greeting! (Loud / Swap / Whisper)")
    talk_dir = BASE_DIR.parent / "fun-skills-2-day2-my-school-bag" / "assets" / "icons"
    _box(s, 0.55, 1.85, 5.95, 5.10, fill=RGBColor(219, 234, 254), border=BLUE)
    s.shapes.add_picture(str(talk_dir / "talk_right.png"), Inches(2.55), Inches(2.05), height=Inches(1.40))
    _box(s, 0.85, 3.70, 5.35, 2.95, fill=BLUE, border=BLUE, text="\"Hello, hello!\nHow are you?\"", pt=32, col=WHITE)
    _box(s, 6.83, 1.85, 5.95, 5.10, fill=RGBColor(209, 250, 229), border=GREEN)
    s.shapes.add_picture(str(talk_dir / "talk_left.png"), Inches(8.85), Inches(2.05), height=Inches(1.40))
    _box(s, 7.13, 3.70, 5.35, 2.95, fill=GREEN, border=GREEN, text="\"I'm fine, thank you!\nHow about you?\"", pt=30, col=WHITE)

    # SLIDES 3–7: 5-Part Goldie Story (School Split Into Two Visuals!)
    story = [
        ("STORY  •  1 OF 5", "Meet Goldie!", "goldie_1_morning.jpg",
         "\"Hi! I'm Goldie, and I love GOLD!\n\nIn the morning, I eat honey gold jam on toasted gold bread, and I put a gold bow right on my head!\""),
        ("STORY  •  2 OF 5", "Goldie at School (Snowman!)", "goldie_2a_school_snowman.jpg",
         "\"At school, we all drew a snowy white snowman and I gave mine a GOLD hat with GOLD buttons too!\n\nI like gold so much there was nothing else I could do!\""),
        ("STORY  •  3 OF 5", "Goldie at School (Snack & Bag!)", "goldie_2b_school_snack.jpg",
         "\"Even at snack, I eat chocolate that looks like GOLD bars!\n\nAnd I have a GOLD bag for all my school books - all filled with GOLD stars!\""),
        ("STORY  •  4 OF 5", "The Christmas Tree!", "goldie_3_tree.jpg",
         "\"I'm so happy! This year Mom and Dad covered our Christmas tree in GOLD jingle bells, and all our presents have GOLD ribbon and GOLD wrapping as well!\""),
        ("STORY  •  5 OF 5", "Dear Santa...", "goldie_4_santa.jpg",
         "\"I like gold, but I really love presents too!\n\nI hope this year Santa brings me gold shoes with gold bells like the ones on the Christmas tree.\n\nThey'll match my gold dress and be so cute and comfy!\""),
    ]
    for badge, title, fname, txt in story:
        s = prs.slides.add_slide(b); _bg(s)
        _hdr(s, badge, title)
        _box(s, 0.55, 1.72, 6.60, 5.25, fill=WHITE, border=GOLD)
        s.shapes.add_picture(str(STORY_DIR / fname), Inches(0.70), Inches(1.86), width=Inches(6.30))
        _box(s, 7.38, 1.72, 5.40, 5.25, fill=WHITE, border=GOLD, text=txt, pt=22, col=NAVY, align=PP_ALIGN.LEFT)

    # SLIDE 8: 6 Christmas Flashcards Grid
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "STEP 4A  •  6 MIN", "Point to the Christmas Word!")
    fcs = [("gold.jpg", "GOLD", GOLD), ("star.jpg", "STAR", GOLD), ("snowman.jpg", "SNOWMAN", BLUE),
           ("tree.jpg", "TREE", GREEN), ("santa.jpg", "SANTA", RED), ("bell.jpg", "BELL", GOLD_DARK)]
    for i, (fn, w, c) in enumerate(fcs):
        x, y = 0.55 + (i % 3) * 4.18, 1.72 + (i // 3) * 2.75
        _box(s, x, y, 3.92, 2.55, fill=WHITE, border=c)
        s.shapes.add_picture(str(FC_DIR / fn), Inches(x + 1.05), Inches(y + 0.10), height=Inches(1.75))
        _box(s, x + 0.25, y + 1.92, 3.42, 0.52, fill=c, border=c, text=w, pt=19, col=WHITE)

    # SLIDE 9: Show Me the Colour!
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "STEP 4B  •  3 MIN", "Show Me the Colour!")
    cols = [("RED", RED, WHITE), ("BLUE", BLUE, WHITE), ("GREEN", GREEN, WHITE),
            ("YELLOW", RGBColor(250, 204, 21), NAVY), ("WHITE", WHITE, NAVY), ("GOLD!", GOLD, WHITE)]
    for i, (w, bgc, tc) in enumerate(cols):
        _box(s, 0.55 + (i % 3) * 4.18, 1.80 + (i // 3) * 2.70, 3.92, 2.40, fill=bgc, border=NAVY, text=w, pt=36, col=tc)

    # SLIDE 10: Big Crayon Craft
    s = prs.slides.add_slide(b); _bg(s)
    _hdr(s, "STEP 5  •  17 MIN", "My Favourite Colour Crayon! (Goldie likes GOLD! What do YOU like?)")
    for i, (t, c) in enumerate([("STEP 1\n\nColour your crayon\nin YOUR favourite colour!", RED),
                                ("STEP 2\n\nWrite your name!\n\"Hi! I'm ___! I like ___!\"", BLUE),
                                ("STEP 3\n\nTell Teacher:\n\"Hello, I'm ___!\"", GREEN)]):
        _box(s, 0.55 + i * 4.18, 1.90, 3.92, 4.95, fill=WHITE, border=c, text=t, pt=24, col=c)

    # SLIDE 11: Goodbye + Embedded Offline Bye Bye Goodbye Video!
    s = prs.slides.add_slide(b); _bg(s, NAVY)
    _box(s, 0.55, 0.45, 12.23, 0.90, fill=GOLD, border=GOLD, text="GREAT JOB, YEAR 2!  •  TIDY UP  •  STICKERS  •  BYE BYE GOODBYE!", pt=22, col=WHITE)
    s.shapes.add_movie(
        str(BASE_DIR / "assets" / "goodbye_song.mp4"),
        Inches(2.45), Inches(1.58), Inches(8.43), Inches(5.35),
        poster_frame_image=str(STORY_DIR / "goldie_4_santa.jpg"),
        mime_type="video/mp4",
    )

    prs.save(str(OUT_PPTX))
    print(f"Generated {OUT_PPTX.name} ({len(prs.slides)} slides, {OUT_PPTX.stat().st_size:,} B)")


if __name__ == "__main__":
    main()
