"""Generate two print-shop-ready A4 PDFs for Class IV C Day 2: Skit Half-Sheets & Matching Worksheet."""

from pathlib import Path
import fitz

OUT_DIR = Path(__file__).resolve().parent
A4_W, A4_H = 595, 842  # Standard A4 in points (72 dpi)
INK = (0.12, 0.16, 0.23)
SLATE = (0.38, 0.45, 0.54)
INDIGO = (0.31, 0.27, 0.90)
TEAL = (0.05, 0.58, 0.53)
PINK = (0.86, 0.15, 0.47)
AMBER = (0.85, 0.47, 0.02)
LIGHT_BG = (0.96, 0.97, 0.99)
LINE_COL = (0.58, 0.64, 0.72)


def _draw_skit_half(page, y0):
    """Draw one clean half-A4 skit script (410 pt tall) so 2 copies fit per A4 sheet."""
    m = 28
    # Outer crisp border
    page.draw_rect(fitz.Rect(m, y0 + 10, A4_W - m, y0 + 402), color=INDIGO, width=1.8, radius=0.02)
    # Header bar
    page.draw_rect(fitz.Rect(m, y0 + 10, A4_W - m, y0 + 46), color=INDIGO, fill=INDIGO)
    page.insert_text((m + 14, y0 + 34), "CLASS IV C  •  GROUP SKIT:  \"THAT'S MY BAG!\"", fontsize=14, fontname="hebo", color=(1, 1, 1))
    page.insert_text((A4_W - m - 145, y0 + 34), "Group: _______", fontsize=11, fontname="hebo", color=(1, 0.95, 0.6))

    # Roles line
    y = y0 + 66
    page.insert_text((m + 14, y), "Names:   A: ____________   B: ____________   C: ____________   D: ____________", fontsize=10, fontname="hebo", color=SLATE)
    page.draw_line((m + 12, y + 8), (A4_W - m - 12, y + 8), color=LINE_COL, width=0.8)

    # Dialogue lines with big clear fill-in blanks
    lines = [
        ("A:", "Hi!", INDIGO),
        ("B:", "Hi! How are you?", TEAL),
        ("A:", "I'm fine, thanks! How about you?", INDIGO),
        ("B:", "I'm fine also!", TEAL),
        ("C:", "Look! I've got a ________________ (colour) bag! Inside the bag:", AMBER),
        ("C:", "   1.  This is a _________________________.   (1 item: ruler / pencil / book / pen)", AMBER),
        ("C:", "   2.  This is an ________________________.   (vowel: eraser / apple)", PINK),
        ("C:", "   3.  These are ________________________.   (2+ items: three crayons / two books)", TEAL),
        ("D:", "Hey! That's my ________________ (colour) bag!", PINK),
        ("D:", "Put the ________________________  IN the bag, please!", PINK),
        ("C:", "Yes! Here you are!", AMBER),
        ("D:", "Thank you!", PINK),
        ("ALL:", "Goodbye!   (Wave!)", INDIGO),
    ]
    y += 26
    for spk, txt, col in lines:
        page.insert_text((m + 14, y), spk, fontsize=11.5, fontname="hebo", color=col)
        page.insert_text((m + 48, y), txt, fontsize=11.5, fontname="helv", color=INK)
        y += 20.5

    # Mini Word Bank footer box
    wb = fitz.Rect(m + 12, y0 + 362, A4_W - m - 12, y0 + 394)
    page.draw_rect(wb, color=TEAL, fill=LIGHT_BG, width=1.1)
    page.insert_text(
        (m + 20, y0 + 375),
        "WORD BANK:   Colours: red, blue, green, yellow, pink, purple, orange, black",
        fontsize=9, fontname="hebo", color=INDIGO,
    )
    page.insert_text(
        (m + 20, y0 + 388),
        "School Bag:  a book • a pen • a pencil • a ruler • a notebook • a crayon • an eraser • two/three ___s",
        fontsize=9, fontname="helv", color=INK,
    )


def build_skit_pdf():
    """2-up printable A4 half-sheet PDF (cut along middle dashed line -> 2 handouts per sheet!)."""
    doc = fitz.open()
    page = doc.new_page(width=A4_W, height=A4_H)
    _draw_skit_half(page, 0)
    # Dashed scissors cut line across center
    page.draw_line((18, A4_H / 2), (A4_W - 18, A4_H / 2), color=SLATE, width=1.0, dashes="[5 5]")
    page.insert_text((A4_W / 2 - 42, A4_H / 2 - 3), "- - -  CUT HERE  - - -", fontsize=8, fontname="hebo", color=SLATE)
    _draw_skit_half(page, A4_H / 2)
    out = OUT_DIR / "Class_IV_C_Day2_Skit_Script_PRINTABLE.pdf"
    doc.save(str(out), deflate=True)
    doc.close()
    print(f"Created {out.name} ({out.stat().st_size:,} B)")


def _draw_mini_icon(page, kind, x, y):
    """Draw crisp vector school object icons that print razor-sharp in B&W or color."""
    if kind == "ruler":
        page.draw_rect(fitz.Rect(x, y + 6, x + 46, y + 20), color=INK, fill=(0.98, 0.85, 0.25), width=1.3)
        for tx in range(x + 6, x + 44, 6):
            page.draw_line((tx, y + 6), (tx, y + 12), color=INK, width=0.9)
    elif kind == "eraser":
        page.draw_rect(fitz.Rect(x + 6, y + 5, x + 28, y + 21), color=INK, fill=(0.96, 0.55, 0.72), width=1.3)
        page.draw_rect(fitz.Rect(x + 28, y + 5, x + 42, y + 21), color=INK, fill=(0.55, 0.82, 0.98), width=1.3)
    elif kind == "crayons":
        for i, col in enumerate([(0.94, 0.30, 0.30), (0.25, 0.65, 0.96), (0.20, 0.78, 0.45)]):
            cx = x + 6 + i * 13
            page.draw_rect(fitz.Rect(cx, y + 7, cx + 8, y + 24), color=INK, fill=col, width=1.1)
            page.draw_polyline([(cx, y + 7), (cx + 4, y + 1), (cx + 8, y + 7)], color=INK, fill=col, width=1.1)
    elif kind == "pencil":
        page.draw_rect(fitz.Rect(x + 6, y + 9, x + 36, y + 18), color=INK, fill=(0.98, 0.82, 0.20), width=1.2)
        page.draw_polyline([(x + 36, y + 9), (x + 46, y + 13.5), (x + 36, y + 18)], color=INK, fill=(0.95, 0.84, 0.68), width=1.2)
    elif kind == "books":
        page.draw_rect(fitz.Rect(x + 4, y + 12, x + 42, y + 22), color=INK, fill=(0.30, 0.55, 0.95), width=1.2)
        page.draw_rect(fitz.Rect(x + 8, y + 3, x + 46, y + 13), color=INK, fill=(0.20, 0.76, 0.52), width=1.2)
    elif kind == "apple":
        page.draw_circle((x + 24, y + 15), 10, color=INK, fill=(0.94, 0.28, 0.30), width=1.3)
        page.draw_line((x + 24, y + 5), (x + 26, y + 1), color=INK, width=1.5)


def build_worksheet_pdf():
    """Crisp single-page A4 Matching + Sentence Builder + Open Question Check-Up Worksheet."""
    doc = fitz.open()
    page = doc.new_page(width=A4_W, height=A4_H)
    m = 34

    # Header Banner
    page.draw_rect(fitz.Rect(m, 26, A4_W - m, 76), color=INDIGO, fill=INDIGO)
    page.insert_text((m + 16, 52), "CLASS IV C  •  MY SCHOOL BAG CHECK-UP", fontsize=17, fontname="hebo", color=(1, 1, 1))
    page.insert_text((m + 16, 68), "Name: ___________________________     Date: Friday, 11 December", fontsize=10.5, fontname="hebo", color=(1, 0.95, 0.7))

    # --- PART 1: TRUE 3-COLUMN MATCHING (Draw lines: Picture -> Starter -> Word!) ---
    y = 104
    page.insert_text((m, y), "1. MATCH!  Draw lines to connect the picture, the starter, and the word.", fontsize=12.5, fontname="hebo", color=INDIGO)
    y += 14

    left_items = [
        ("1.", "ruler", "1 ruler"),
        ("2.", "eraser", "1 eraser"),
        ("3.", "crayons", "3 crayons"),
        ("4.", "pencil", "1 pencil"),
        ("5.", "books", "2 books"),
        ("6.", "apple", "1 apple"),
    ]
    mid_boxes = [
        (y + 18, "This is a", TEAL),
        (y + 98, "This is an", PINK),
        (y + 178, "These are", INDIGO),
    ]
    right_words = ["crayons.", "ruler.", "apple.", "books.", "eraser.", "pencil."]

    # Left column (6 picture cards) + Right column (6 shuffled word cards)
    for i, (num, icon, lbl) in enumerate(left_items):
        ry = y + i * 42
        page.draw_rect(fitz.Rect(m, ry, m + 150, ry + 34), color=LINE_COL, fill=LIGHT_BG, width=1.2)
        page.insert_text((m + 7, ry + 21), num, fontsize=11, fontname="hebo", color=INDIGO)
        _draw_mini_icon(page, icon, m + 22, ry + 4)
        page.insert_text((m + 76, ry + 21), lbl, fontsize=11, fontname="hebo", color=INK)
        page.draw_circle((m + 156, ry + 17), 3.5, color=INDIGO, fill=INDIGO)

        # Right word box
        rx = A4_W - m - 135
        page.draw_circle((rx - 6, ry + 17), 3.5, color=INDIGO, fill=INDIGO)
        page.draw_rect(fitz.Rect(rx, ry, A4_W - m, ry + 34), color=LINE_COL, fill=(1, 1, 1), width=1.2)
        page.insert_text((rx + 14, ry + 21), right_words[i], fontsize=12, fontname="hebo", color=INK)

    # Middle column (3 starter boxes with dots on both left & right!)
    mx = m + 206
    for by, txt, col in mid_boxes:
        page.draw_circle((mx - 6, by + 22), 3.5, color=col, fill=col)
        page.draw_rect(fitz.Rect(mx, by, mx + 116, by + 44), color=col, fill=(1, 1, 1), width=1.8)
        page.insert_text((mx + 20, by + 27), txt, fontsize=13, fontname="hebo", color=col)
        page.draw_circle((mx + 122, by + 22), 3.5, color=col, fill=col)

    # --- PART 2: WRITE THE SENTENCE (It's a / It's an / They're) ---
    y2 = 388
    page.insert_text((m, y2), "2. BUILD THE SENTENCE!  Write:   It's a   /   It's an   /   They're", fontsize=12.5, fontname="hebo", color=TEAL)
    y2 += 14
    prompts2 = [
        ("pencil", "1.  (1 pencil)      ______________________________________________  pencil."),
        ("books", "2.  (2 books)       ______________________________________________  books."),
        ("eraser", "3.  (1 eraser)      ______________________________________________  eraser."),
        ("crayons", "4.  (3 crayons)     ______________________________________________  crayons."),
        ("apple", "5.  (1 apple)       ______________________________________________  apple."),
    ]
    for i, (icon, txt) in enumerate(prompts2):
        ry = y2 + i * 38
        page.draw_rect(fitz.Rect(m, ry, A4_W - m, ry + 32), color=LINE_COL, fill=(1, 1, 1), width=1.0)
        _draw_mini_icon(page, icon, m + 8, ry + 3)
        page.insert_text((m + 66, ry + 21), txt, fontsize=11.5, fontname="hebo", color=INK)

    # --- PART 3: MY SCHOOL BAG (DRAW & WRITE!) ---
    y3 = 602
    page.insert_text((m, y3), "3. WHAT IS IN YOUR SCHOOL BAG?  Write & draw 3 things!", fontsize=12.5, fontname="hebo", color=AMBER)
    box3 = fitz.Rect(m, y3 + 12, A4_W - m, 804)
    page.draw_rect(box3, color=AMBER, fill=LIGHT_BG, width=1.6)
    page.insert_text((m + 14, y3 + 38), "I've got  a  _________________________,  an  _________________________", fontsize=12.5, fontname="hebo", color=INK)
    page.insert_text((m + 14, y3 + 66), "and  ____________________________________  in my school bag!", fontsize=12.5, fontname="hebo", color=INK)
    # Drawing area inside Part 3
    page.draw_rect(fitz.Rect(m + 14, y3 + 82, A4_W - m - 14, 792), color=LINE_COL, fill=(1, 1, 1), width=1.1)
    page.insert_text((m + 24, y3 + 98), "Draw your 3 items here:", fontsize=9.5, fontname="hebo", color=SLATE)

    out = OUT_DIR / "Class_IV_C_Day2_Checkup_Worksheet_PRINTABLE.pdf"
    doc.save(str(out), deflate=True)
    doc.close()
    print(f"Created {out.name} ({out.stat().st_size:,} B)")


if __name__ == "__main__":
    build_skit_pdf()
    build_worksheet_pdf()
