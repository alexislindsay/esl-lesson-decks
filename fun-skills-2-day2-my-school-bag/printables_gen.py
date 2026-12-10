"""Generate crisp Black & White print-shop A4 half-sheet PDFs for Class IV C Day 2 (saves 50% paper!)."""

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


def _draw_cut_line(page):
    page.draw_line((18, A4_H / 2), (A4_W - 18, A4_H / 2), color=GRAY, width=1.0, dashes="[5 5]")
    page.insert_text((A4_W / 2 - 44, A4_H / 2 - 3), "- - -  CUT HERE  - - -", fontsize=8, fontname="hebo", color=GRAY)


def _draw_skit_half(page, y0):
    """Crisp B&W half-A4 Group Skit Script with 'colour' prompt underneath colour blanks."""
    m = 26
    page.draw_rect(fitz.Rect(m, y0 + 10, A4_W - m, y0 + 404), color=BLACK, width=1.5)
    page.draw_rect(fitz.Rect(m, y0 + 10, A4_W - m, y0 + 42), color=BLACK, fill=PALE, width=1.2)
    page.insert_text((m + 12, y0 + 31), "CLASS IV C  •  GROUP SKIT:  \"THAT'S MY BAG!\"", fontsize=13.5, fontname="hebo", color=BLACK)
    page.insert_text((A4_W - m - 115, y0 + 31), "Group: _______", fontsize=10.5, fontname="hebo", color=DARK)

    y = y0 + 58
    page.insert_text((m + 12, y), "Names:   A: ___________   B: ___________   C: ___________   D: ___________", fontsize=9.5, fontname="hebo", color=DARK)
    page.draw_line((m + 10, y + 6), (A4_W - m - 10, y + 6), color=LINE, width=0.8)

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
        page.insert_text((m + 12, y), spk, fontsize=11, fontname="hebo", color=BLACK)
        page.insert_text((m + 46, y), txt, fontsize=11, fontname="helv", color=DARK)
        # Put 'colour' prompt directly underneath the two colour blanks!
        if idx == 4:
            page.insert_text((m + 156, y + 8.5), "colour", fontsize=7.5, fontname="hebi", color=GRAY)
            y += 24
        elif idx == 8:
            page.insert_text((m + 150, y + 8.5), "colour", fontsize=7.5, fontname="hebi", color=GRAY)
            y += 24
        else:
            y += 20.5

    wb = fitz.Rect(m + 10, y0 + 365, A4_W - m - 10, y0 + 397)
    page.draw_rect(wb, color=BLACK, fill=PALE, width=1.0)
    page.insert_text((m + 18, y0 + 378), "WORD BANK  •  Colours: red, blue, green, yellow, pink, purple, orange, black", fontsize=8.5, fontname="hebo", color=BLACK)
    page.insert_text((m + 18, y0 + 391), "Items: book • pen • pencil • ruler • notebook • crayon • eraser • pencil case • desk • chair", fontsize=8.5, fontname="helv", color=DARK)


def _draw_worksheet_half(page, y0):
    """Crisp B&W half-A4 Reading Comprehension Worksheet (NO pictures, NO Part 3)."""
    m = 26
    page.draw_rect(fitz.Rect(m, y0 + 10, A4_W - m, y0 + 404), color=BLACK, width=1.5)
    page.draw_rect(fitz.Rect(m, y0 + 10, A4_W - m, y0 + 44), color=BLACK, fill=PALE, width=1.2)
    page.insert_text((m + 12, y0 + 27), "CLASS IV C  •  MY SCHOOL BAG READING CHECK-UP", fontsize=12.5, fontname="hebo", color=BLACK)
    page.insert_text((m + 12, y0 + 40), "Name: ___________________________     Date: Friday, 11 December", fontsize=9.5, fontname="hebo", color=DARK)

    # PART 1: Reading Matching (No pictures — pure reading comprehension!)
    y = y0 + 62
    page.insert_text((m + 12, y), "1. READ & MATCH!  Draw lines to connect the 3 columns.", fontsize=11, fontname="hebo", color=BLACK)
    y += 10

    left_txt = ["1.  1 ruler", "2.  1 eraser", "3.  3 crayons", "4.  1 pencil", "5.  2 books", "6.  1 apple"]
    right_txt = ["crayons.", "ruler.", "apple.", "books.", "eraser.", "pencil."]
    mid_boxes = [(y + 8, "This is a"), (y + 62, "This is an"), (y + 116, "These are")]

    for i in range(6):
        ry = y + i * 26
        page.draw_rect(fitz.Rect(m + 12, ry, m + 140, ry + 21), color=BLACK, fill=WHITE, width=1.0)
        page.insert_text((m + 22, ry + 14.5), left_txt[i], fontsize=10.5, fontname="hebo", color=BLACK)
        page.draw_circle((m + 146, ry + 10.5), 3.0, color=BLACK, fill=BLACK)

        rx = A4_W - m - 132
        page.draw_circle((rx - 6, ry + 10.5), 3.0, color=BLACK, fill=BLACK)
        page.draw_rect(fitz.Rect(rx, ry, A4_W - m - 12, ry + 21), color=BLACK, fill=WHITE, width=1.0)
        page.insert_text((rx + 16, ry + 14.5), right_txt[i], fontsize=10.5, fontname="hebo", color=BLACK)

    mx = m + 210
    for by, txt in mid_boxes:
        page.draw_circle((mx - 6, by + 16), 3.0, color=BLACK, fill=BLACK)
        page.draw_rect(fitz.Rect(mx, by, mx + 112, by + 32), color=BLACK, fill=PALE, width=1.4)
        page.insert_text((mx + 22, by + 20.5), txt, fontsize=11.5, fontname="hebo", color=BLACK)
        page.draw_circle((mx + 118, by + 16), 3.0, color=BLACK, fill=BLACK)

    # PART 2: Read & Write (It's a / It's an / They're)
    y2 = y0 + 244
    page.draw_line((m + 10, y2 - 12), (A4_W - m - 10, y2 - 12), color=LINE, width=0.8)
    page.insert_text((m + 12, y2), "2. READ & WRITE!   Use:   It's a    /    It's an    /    They're", fontsize=11, fontname="hebo", color=BLACK)
    y2 += 12
    prompts2 = [
        "1.  (1 pencil)      ___________________________________   pencil.",
        "2.  (2 books)       ___________________________________   books.",
        "3.  (1 eraser)      ___________________________________   eraser.",
        "4.  (3 crayons)     ___________________________________   crayons.",
        "5.  (1 apple)       ___________________________________   apple.",
    ]
    for i, txt in enumerate(prompts2):
        ry = y2 + i * 28
        page.draw_rect(fitz.Rect(m + 12, ry, A4_W - m - 12, ry + 23), color=LINE, fill=WHITE, width=0.9)
        page.insert_text((m + 22, ry + 15.5), txt, fontsize=10.5, fontname="helv", color=BLACK)


def _save_pdf(name: str, top_fn, bot_fn):
    doc = fitz.open()
    page = doc.new_page(width=A4_W, height=A4_H)
    top_fn(page, 0)
    _draw_cut_line(page)
    bot_fn(page, A4_H / 2)
    out = OUT_DIR / name
    doc.save(str(out), deflate=True)
    doc.close()
    print(f"Created {out.name} ({out.stat().st_size:,} B)")


def main():
    _save_pdf("Class_IV_C_Day2_ALL_IN_ONE_BW_PRINTABLE.pdf", _draw_skit_half, _draw_worksheet_half)
    _save_pdf("Class_IV_C_Day2_Skit_Script_PRINTABLE.pdf", _draw_skit_half, _draw_skit_half)
    _save_pdf("Class_IV_C_Day2_Checkup_Worksheet_PRINTABLE.pdf", _draw_worksheet_half, _draw_worksheet_half)


if __name__ == "__main__":
    main()
