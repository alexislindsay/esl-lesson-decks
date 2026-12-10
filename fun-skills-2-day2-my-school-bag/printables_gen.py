"""Generate unified 1-page B&W student handout (Skit top + 2-col Reading Match & Flipped Read/Write bottom)."""

from pathlib import Path
import fitz

OUT_DIR = Path(__file__).resolve().parent
A4_W, A4_H = 595, 842
BLACK = (0.0, 0.0, 0.0)
DARK = (0.15, 0.15, 0.15)
GRAY = (0.42, 0.42, 0.42)
LINE = (0.62, 0.62, 0.62)
PALE = (0.93, 0.93, 0.93)
WHITE = (1.0, 1.0, 1.0)


def _draw_unified_page(page):
    """One cohesive A4 B&W student handout: Top = Group Skit, Bottom = 2-Col Match + Flipped Read & Write."""
    m = 28
    # Outer clean page frame + single unified top header
    page.draw_rect(fitz.Rect(m, 20, A4_W - m, A4_H - 22), color=BLACK, width=1.6)
    page.draw_rect(fitz.Rect(m, 20, A4_W - m, 64), color=BLACK, fill=PALE, width=1.3)
    page.insert_text((m + 14, 41), "CLASS IV C  •  MY SCHOOL BAG (SKIT & READING CHECK-UP)", fontsize=14, fontname="hebo", color=BLACK)
    page.insert_text((m + 14, 57), "Name: ___________________________     Group: _____     Date: Friday, 11 December", fontsize=9.8, fontname="hebo", color=DARK)

    # --- SECTION 1: GROUP SKIT ("THAT'S MY BAG!") ---
    y = 84
    page.insert_text((m + 14, y), "1. GROUP SKIT: \"THAT'S MY BAG!\"   (Roles — A: ________  B: ________  C: ________  D: ________)", fontsize=10.5, fontname="hebo", color=BLACK)
    page.draw_line((m + 12, y + 6), (A4_W - m - 12, y + 6), color=LINE, width=0.8)

    lines = [
        ("A:", "Hi!"),
        ("B:", "Hi! How are you?"),
        ("A:", "I'm fine, thanks! How about you?"),
        ("B:", "I'm fine also!"),
        ("C:", "Look! I've got a ________________ bag! Inside the bag:"),
        ("C:", "   1. This is a _______________________.   (1 item: ruler / pencil / book / desk)"),
        ("C:", "   2. This is an ______________________.   (vowel: eraser / apple)"),
        ("C:", "   3. These are ______________________.   (2+ items: three crayons / two books)"),
        ("D:", "Hey! That's my ________________ bag!"),
        ("D:", "Put the ______________________ IN the bag, please!"),
        ("C:", "Yes! Here you are!"),
        ("D:", "Thank you!"),
        ("ALL:", "Goodbye!   (Wave!)"),
    ]
    y += 22
    for idx, (spk, txt) in enumerate(lines):
        page.insert_text((m + 14, y), spk, fontsize=11, fontname="hebo", color=BLACK)
        page.insert_text((m + 48, y), txt, fontsize=11, fontname="helv", color=DARK)
        if idx == 4:
            page.insert_text((m + 158, y + 8), "colour", fontsize=7.5, fontname="hebi", color=GRAY)
            y += 22.5
        elif idx == 8:
            page.insert_text((m + 152, y + 8), "colour", fontsize=7.5, fontname="hebi", color=GRAY)
            y += 22.5
        else:
            y += 18.5

    wb = fitz.Rect(m + 12, y + 2, A4_W - m - 12, y + 32)
    page.draw_rect(wb, color=BLACK, fill=PALE, width=1.0)
    page.insert_text((m + 20, y + 14), "WORD BANK  •  Colours: red, blue, green, yellow, pink, purple, orange, black", fontsize=8.5, fontname="hebo", color=BLACK)
    page.insert_text((m + 20, y + 26.5), "Items: book • pen • pencil • ruler • notebook • crayon • eraser • pencil case • desk • chair", fontsize=8.5, fontname="helv", color=DARK)

    # Clean section divider (one unified handout — no scissors!)
    div_y = y + 43
    page.draw_line((m, div_y), (A4_W - m, div_y), color=BLACK, width=1.6)

    # --- SECTION 2: STREAMLINED 2-COLUMN READ & MATCH (3 SINGULAR + 3 PLURAL!) ---
    y2 = div_y + 20
    page.insert_text((m + 14, y2), "2. READ & MATCH!   Draw a line from the starter to each matching word.", fontsize=11.5, fontname="hebo", color=BLACK)
    y2 += 10

    left_starters = [(y2 + 8, "This is a"), (y2 + 64, "This is an"), (y2 + 120, "These are")]
    right_nouns = ["crayons.", "ruler.", "apples.", "eraser.", "books.", "pencil."]

    lx = m + 42
    for by, txt in left_starters:
        page.draw_rect(fitz.Rect(lx, by, lx + 148, by + 34), color=BLACK, fill=PALE, width=1.5)
        page.insert_text((lx + 38, by + 22), txt, fontsize=13, fontname="hebo", color=BLACK)
        page.draw_circle((lx + 156, by + 17), 3.5, color=BLACK, fill=BLACK)

    rx = A4_W - m - 196
    for i, word in enumerate(right_nouns):
        ry = y2 + i * 27
        page.draw_circle((rx - 8, ry + 11), 3.5, color=BLACK, fill=BLACK)
        page.draw_rect(fitz.Rect(rx, ry, rx + 154, ry + 22), color=BLACK, fill=WHITE, width=1.1)
        page.insert_text((rx + 24, ry + 15), word, fontsize=11.5, fontname="hebo", color=BLACK)

    # --- SECTION 3: READ & WRITE (100% INVERTED SINGULAR <-> PLURAL FROM SECTION 2!) ---
    y3 = y2 + 180
    page.draw_line((m + 12, y3 - 13), (A4_W - m - 12, y3 - 13), color=LINE, width=0.9)
    page.insert_text((m + 14, y3), "3. READ & WRITE!   Use:   It's a    /    It's an    /    They're", fontsize=11.5, fontname="hebo", color=BLACK)
    y3 += 10
    prompts3 = [
        "1.  (3 pencils)    ____________________________________   pencils.",
        "2.  (1 book)       ____________________________________   book.",
        "3.  (1 apple)      ____________________________________   apple.",
        "4.  (2 erasers)    ____________________________________   erasers.",
        "5.  (1 crayon)     ____________________________________   crayon.",
        "6.  (2 rulers)     ____________________________________   rulers.",
    ]
    for i, txt in enumerate(prompts3):
        ry = y3 + i * 25.5
        page.draw_rect(fitz.Rect(m + 14, ry, A4_W - m - 14, ry + 21), color=LINE, fill=WHITE, width=0.9)
        page.insert_text((m + 24, ry + 14.5), txt, fontsize=10.8, fontname="helv", color=BLACK)


def main():
    doc = fitz.open()
    page = doc.new_page(width=A4_W, height=A4_H)
    _draw_unified_page(page)
    out = OUT_DIR / "Class_IV_C_Day2_ALL_IN_ONE_BW_PRINTABLE.pdf"
    doc.save(str(out), deflate=True)
    doc.close()
    print(f"Created unified 1-page handout {out.name} ({out.stat().st_size:,} B)")


if __name__ == "__main__":
    main()
