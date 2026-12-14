"""Build 3 print-shop-ready PDFs for Year 2 'Goldie Loves Gold':
1. 5 Full-Color Storybook Visuals (A4/B4/A3 scalable landscape, School split into 2 scenes!)
2. 6 Full-Color Flashcards (2-up per landscape page: gold, star, snowman, tree, santa, bell)
3. Crisp B&W 'My Favourite Colour Crayon!' Year 2 Craft Sheet (replaces mismatched pre-K sheet)
"""

from pathlib import Path
import fitz

BASE_DIR = Path(__file__).resolve().parent
STORY_DIR = BASE_DIR / "assets" / "story"
FC_DIR = BASE_DIR / "assets" / "flashcards"

# Standard A4 landscape/portrait in points (72 dpi) — high-res images scale razor-sharp to B4/A3 via Fit-to-Page!
LAND_W, LAND_H = 842, 595
PORT_W, PORT_H = 595, 842

GOLD_DARK = (0.71, 0.33, 0.04)
GOLD_MID = (0.96, 0.62, 0.04)
GOLD_BG = (1.0, 0.98, 0.92)
NAVY = (0.12, 0.16, 0.23)
SLATE = (0.38, 0.45, 0.54)
WHITE = (1.0, 1.0, 1.0)
BLACK = (0.0, 0.0, 0.0)


def build_storybook_pdf():
    """5 full-page color storybook cards (1 per landscape page, ideal for A4/B4/A3 color print!)."""
    scenes = [
        ("goldie_1_morning.jpg", "1 / 5  •  Meet Goldie!",
         "\"Hi! I'm Goldie, and I love GOLD! In the morning, I eat honey gold jam on toasted gold bread, and I put a gold bow right on my head!\""),
        ("goldie_2a_school_snowman.jpg", "2 / 5  •  Goldie at School (Part A: Snowman!)",
         "\"At school, we all drew a snowy white snowman and I gave mine a gold hat with gold buttons too! I like gold so much there was nothing else I could do.\""),
        ("goldie_2b_school_snack.jpg", "3 / 5  •  Goldie at School (Part B: Snack & Gold Bag!)",
         "\"Even at snack, I eat chocolate that looks like gold bars! And I have a gold bag for all my school books - all filled with gold stars!\""),
        ("goldie_3_tree.jpg", "4 / 5  •  The Christmas Tree!",
         "\"I'm so happy, this year Mom and Dad covered our Christmas tree in gold jingle bells, and all our presents have gold ribbon and gold wrapping as well!\""),
        ("goldie_4_santa.jpg", "5 / 5  •  Dear Santa...",
         "\"I like gold, but I really love presents too! I hope this year Santa brings me gold shoes with gold bells like the ones on the Christmas tree. They'll match my gold dress and be so cute and comfy!\""),
    ]
    doc = fitz.open()
    for fname, title, caption in scenes:
        page = doc.new_page(width=LAND_W, height=LAND_H)
        # Warm cream storybook background + rich gold double border
        page.draw_rect(fitz.Rect(0, 0, LAND_W, LAND_H), fill=GOLD_BG)
        page.draw_rect(fitz.Rect(16, 16, LAND_W - 16, LAND_H - 16), color=GOLD_MID, width=4.0)
        page.draw_rect(fitz.Rect(24, 24, LAND_W - 24, LAND_H - 24), color=GOLD_DARK, width=1.2)

        # Giant centered full-color illustration (4:3 ratio fills main stage cleanly!)
        img_rect = fitz.Rect(108, 32, LAND_W - 108, LAND_H - 96)
        page.insert_image(img_rect, filename=str(STORY_DIR / fname), keep_proportion=True)

        # Clean bottom storybook caption bar (supports 2 wrapped lines comfortably!)
        bar = fitz.Rect(34, LAND_H - 90, LAND_W - 34, LAND_H - 30)
        page.draw_rect(bar, color=GOLD_MID, fill=WHITE, width=1.8)
        page.insert_text((48, LAND_H - 72), title, fontsize=13, fontname="hebo", color=GOLD_DARK)
        page.insert_textbox(fitz.Rect(48, LAND_H - 66, LAND_W - 48, LAND_H - 32), caption, fontsize=11, fontname="helv", color=NAVY)

    out = BASE_DIR / "Year2_Goldie_Storybook_5_Visuals_COLOR_PRINTABLE.pdf"
    doc.save(str(out), deflate=True)
    doc.close()
    print(f"Created {out.name} ({out.stat().st_size:,} B, 5 pages)")


def build_flashcards_pdf():
    """6 giant 2-sided A4 flashcards (12 pages: Odd = Picture Front ONLY, Even = Giant Word Back!)."""
    cards = [
        ("gold.jpg", "GOLD", (0.85, 0.47, 0.02), (1.0, 0.97, 0.88)),
        ("star.jpg", "STAR", (0.92, 0.58, 0.04), (1.0, 0.98, 0.90)),
        ("snowman.jpg", "SNOWMAN", (0.02, 0.52, 0.78), (0.94, 0.98, 1.0)),
        ("tree.jpg", "TREE", (0.06, 0.56, 0.34), (0.93, 0.99, 0.95)),
        ("santa.jpg", "SANTA", (0.84, 0.14, 0.18), (1.0, 0.95, 0.95)),
        ("bell.jpg", "BELL", (0.76, 0.42, 0.04), (1.0, 0.97, 0.90)),
    ]
    doc = fitz.open()
    for fname, word, border_col, bg_col in cards:
        # FRONT PAGE (Odd): Giant full-A4 picture ONLY (no text!)
        front = doc.new_page(width=PORT_W, height=PORT_H)
        front.draw_rect(fitz.Rect(0, 0, PORT_W, PORT_H), fill=bg_col)
        front.draw_rect(fitz.Rect(24, 24, PORT_W - 24, PORT_H - 24), color=border_col, fill=WHITE, width=7.0)
        front.insert_image(fitz.Rect(48, 145, PORT_W - 48, PORT_H - 145), filename=str(FC_DIR / fname), keep_proportion=True)

        # BACK PAGE (Even): Giant bold word centered (print 2-sided, flip on long edge!)
        back = doc.new_page(width=PORT_W, height=PORT_H)
        back.draw_rect(fitz.Rect(0, 0, PORT_W, PORT_H), fill=bg_col)
        back.draw_rect(fitz.Rect(24, 24, PORT_W - 24, PORT_H - 24), color=border_col, fill=WHITE, width=7.0)
        # Centered colored word pill + giant bold white word
        pill = fitz.Rect(46, 315, PORT_W - 46, 527)
        back.draw_rect(pill, color=border_col, fill=border_col)
        fsize = 82 if len(word) <= 5 else 68
        tw = fitz.get_text_length(word, fontname="hebo", fontsize=fsize)
        back.insert_text(((PORT_W - tw) / 2, 421 + fsize * 0.34), word, fontsize=fsize, fontname="hebo", color=WHITE)
        # Small matching mini-icon at top & bottom of back so teacher always knows card orientation
        back.insert_image(fitz.Rect(PORT_W / 2 - 60, 62, PORT_W / 2 + 60, 182), filename=str(FC_DIR / fname), keep_proportion=True)
        cue = "Year 2 English  •  Goldie Loves Gold!"
        cw = fitz.get_text_length(cue, fontname="hebo", fontsize=14)
        back.insert_text(((PORT_W - cw) / 2, PORT_H - 64), cue, fontsize=14, fontname="hebo", color=border_col)

    out = BASE_DIR / "Year2_Goldie_6_Flashcards_COLOR_PRINTABLE.pdf"
    doc.save(str(out), deflate=True)
    doc.close()
    print(f"Created {out.name} ({out.stat().st_size:,} B, 12 pages / 6 duplex A4 cards)")


def build_crayon_craft_pdf():
    """Crisp B&W Year 2 'My Favourite Colour Crayon!' coloring + name-tag sheet (with 3 GOLD bonus doodles!)."""
    doc = fitz.open()
    page = doc.new_page(width=PORT_W, height=PORT_H)
    m = 32
    page.draw_rect(fitz.Rect(m, 24, PORT_W - m, PORT_H - 24), color=BLACK, width=2.0)

    # Clean B&W Title Banner
    page.draw_rect(fitz.Rect(m, 24, PORT_W - m, 90), color=BLACK, fill=(0.94, 0.94, 0.94), width=1.6)
    page.insert_text((m + 20, 56), "MY FAVOURITE COLOUR CRAYON!", fontsize=21, fontname="hebo", color=BLACK)
    page.insert_text((m + 20, 77), "Goldie likes GOLD!  What colour do YOU like?  Colour your crayon!", fontsize=11.5, fontname="hebo", color=(0.2, 0.2, 0.2))

    # Name & Favourite Colour writing lines
    page.insert_text((m + 24, 130), "Hi!  I'm  ______________________________________ !", fontsize=16, fontname="hebo", color=BLACK)
    page.insert_text((m + 24, 168), "I like  ________________________________________ !", fontsize=16, fontname="hebo", color=BLACK)

    # GIANT Bold Crayon Outline (horizontal across the middle, tons of room to color!)
    cy = 340
    # Body rectangle
    page.draw_rect(fitz.Rect(85, cy - 86, 405, cy + 86), color=BLACK, fill=WHITE, width=3.5)
    # Tapered crayon tip on right
    tip_pts = [(405, cy - 86), (518, cy - 20), (518, cy + 20), (405, cy + 86)]
    page.draw_polyline(tip_pts, color=BLACK, width=3.5)
    page.draw_line((518, cy - 20), (518, cy + 20), color=BLACK, width=3.5)
    # Classic crayon wrapper bands + center oval for name/colour!
    for bx in [125, 145, 345, 365]:
        page.draw_line((bx, cy - 86), (bx, cy + 86), color=BLACK, width=3.0)
    page.draw_oval(fitz.Rect(175, cy - 52, 315, cy + 52), color=BLACK, fill=WHITE, width=3.0)
    page.insert_text((208, cy + 7), "MY COLOUR", fontsize=12, fontname="hebo", color=(0.45, 0.45, 0.45))

    # Step checklist strip
    page.draw_line((m + 14, 485), (PORT_W - m - 14, 485), color=BLACK, width=1.2)
    page.insert_text((m + 24, 514), "1. Colour your crayon!       2. Write your name!       3. Tell Teacher: \"Hello, I'm ___!\"", fontsize=11.5, fontname="hebo", color=BLACK)

    # Bonus Fast-Finisher Box: Colour Goldie's 3 Christmas Things in GOLD!
    page.draw_rect(fitz.Rect(m + 18, 540, PORT_W - m - 18, PORT_H - 44), color=BLACK, fill=WHITE, width=1.6)
    page.insert_text((m + 32, 566), "FAST FINISHERS:  Colour Goldie's Christmas things in GOLD!", fontsize=12, fontname="hebo", color=BLACK)

    # Doodle 1: Bold 5-pointed Star
    import math
    sx, sy = 135, 675
    spts = []
    for k in range(10):
        r = 56 if k % 2 == 0 else 24
        a = math.radians(-90 + k * 36)
        spts.append((sx + r * math.cos(a), sy + r * math.sin(a)))
    page.draw_polyline(spts + [spts[0]], color=BLACK, width=2.8)
    page.insert_text((sx - 18, 764), "STAR", fontsize=13, fontname="hebo", color=BLACK)

    # Doodle 2: Classic Curved Christmas Bell with Bow & Clapper (Bezier smooth bell!)
    bx, by = 298, 676
    sh = page.new_shape()
    # Smooth curved bell dome & flared bottom lip
    sh.draw_bezier((bx - 28, by - 12), (bx - 26, by - 46), (bx + 26, by - 46), (bx + 28, by - 12))
    sh.draw_bezier((bx + 28, by - 12), (bx + 30, by + 10), (bx + 42, by + 22), (bx + 48, by + 32))
    sh.draw_bezier((bx + 48, by + 32), (bx + 24, by + 40), (bx - 24, by + 40), (bx - 48, by + 32))
    sh.draw_bezier((bx - 48, by + 32), (bx - 42, by + 22), (bx - 30, by + 10), (bx - 28, by - 12))
    sh.finish(color=BLACK, fill=WHITE, width=2.8)
    sh.commit()
    # Inner decorative rim band + round clapper + cute top bow
    page.draw_line((bx - 38, by + 23), (bx + 38, by + 23), color=BLACK, width=1.8)
    page.draw_circle((bx, by + 42), 9, color=BLACK, fill=WHITE, width=2.6)
    page.draw_oval(fitz.Rect(bx - 26, by - 56, bx - 4, by - 36), color=BLACK, fill=WHITE, width=2.4)
    page.draw_oval(fitz.Rect(bx + 4, by - 56, bx + 26, by - 36), color=BLACK, fill=WHITE, width=2.4)
    page.draw_circle((bx, by - 46), 6, color=BLACK, fill=WHITE, width=2.4)
    page.insert_text((bx - 18, 764), "BELL", fontsize=13, fontname="hebo", color=BLACK)

    # Doodle 3: Cute Snowman with Top Hat
    mx = 458
    page.draw_circle((mx, 712), 34, color=BLACK, width=2.8)
    page.draw_circle((mx, 662), 24, color=BLACK, width=2.8)
    page.draw_rect(fitz.Rect(mx - 22, 610, mx + 22, 636), color=BLACK, width=2.5)
    page.draw_line((mx - 32, 636), (mx + 32, 636), color=BLACK, width=3.0)
    page.draw_circle((mx - 8, 658), 2.5, color=BLACK, fill=BLACK)
    page.draw_circle((mx + 8, 658), 2.5, color=BLACK, fill=BLACK)
    page.draw_circle((mx, 696), 4, color=BLACK, width=2.0)
    page.draw_circle((mx, 714), 4, color=BLACK, width=2.0)
    page.insert_text((mx - 38, 764), "SNOWMAN", fontsize=13, fontname="hebo", color=BLACK)

    out = BASE_DIR / "Year2_Goldie_Crayon_Craft_BW_PRINTABLE.pdf"
    doc.save(str(out), deflate=True)
    doc.close()
    print(f"Created {out.name} ({out.stat().st_size:,} B)")


if __name__ == "__main__":
    build_storybook_pdf()
    build_flashcards_pdf()
    build_crayon_craft_pdf()
