"""Generate unified 1-page B&W A4 handout: Skit (with What's this/these) + Match + Inverted Write + Open-Ended."""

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
    m = 26
    page.draw_rect(fitz.Rect(m, 16, A4_W - m, A4_H - 16), color=BLACK, width=1.5)
    page.draw_rect(fitz.Rect(m, 16, A4_W - m, 56), color=BLACK, fill=PALE, width=1.2)
    page.insert_text((m + 12, 35), "CLASS IV C  •  MY SCHOOL BAG (SKIT & READING CHECK-UP)", fontsize=13.5, fontname="hebo", color=BLACK)
    page.insert_text((m + 12, 50), "Name: ___________________________     Group: _____     Date: Friday, 11 December", fontsize=9.5, fontname="hebo", color=DARK)

    # --- SECTION 1: GROUP SKIT (EVERY SPEAKER BOLDED ON THEIR OWN LINE!) ---
    y = 71
    page.insert_text((m + 12, y), "1. GROUP SKIT: \"THAT'S MY BAG!\"   (A: _______  B: _______  C: _______  D: _______)", fontsize=10, fontname="hebo", color=BLACK)
    page.draw_line((m + 10, y + 5), (A4_W - m - 10, y + 5), color=LINE, width=0.8)

    lines = [
        ("A:", "Hi!"),
        ("B:", "Hi! How are you?"),
        ("A:", "I'm fine, thanks! How about you?"),
        ("B:", "I'm fine also!"),
        ("C:", "Look! I've got a ______________ bag!"),
        ("A:", "What's this inside the bag?"),
        ("C:", "This is a ______________.   This is an ______________.   What are these?"),
        ("D:", "These are ______________!   Hey, that's my ______________ bag!"),
        ("", "Put the ______________ IN the bag, please!"),
        ("C:", "Yes! Here you are!"),
        ("D:", "Thank you!"),
        ("ALL:", "Goodbye!  (Wave!)"),
    ]
    y += 18
    for idx, (spk, txt) in enumerate(lines):
        if spk:
            page.insert_text((m + 12, y), spk, fontsize=10.3, fontname="hebo", color=BLACK)
        page.insert_text((m + 42, y), txt, fontsize=10.3, fontname="helv", color=DARK)
        if idx == 4:
            page.insert_text((m + 144, y + 7.2), "colour", fontsize=7.2, fontname="hebi", color=GRAY)
            y += 20
        elif idx == 7:
            page.insert_text((m + 294, y + 7.2), "colour", fontsize=7.2, fontname="hebi", color=GRAY)
            y += 20
        else:
            y += 15.8

    wb = fitz.Rect(m + 10, y + 1, A4_W - m - 10, y + 29)
    page.draw_rect(wb, color=BLACK, fill=PALE, width=0.9)
    page.insert_text((m + 18, y + 12.5), "WORD BANK  •  Colours: red, blue, green, yellow, pink, purple, orange, black", fontsize=8.2, fontname="hebo", color=BLACK)
    page.insert_text((m + 18, y + 24), "Items: book • pen • pencil • ruler • notebook • crayon • eraser • pencil case • desk • chair", fontsize=8.2, fontname="helv", color=DARK)

    div_y = y + 36
    page.draw_line((m, div_y), (A4_W - m, div_y), color=BLACK, width=1.4)

    # --- SECTION 2: 2-COLUMN READ & MATCH (3 SINGULAR + 3 PLURAL) ---
    y2 = div_y + 18
    page.insert_text((m + 12, y2), "2. READ & MATCH!   Draw a line from the starter to each matching word.", fontsize=10.8, fontname="hebo", color=BLACK)
    y2 += 9
    left_starters = [(y2 + 6, "This is a"), (y2 + 56, "This is an"), (y2 + 106, "These are")]
    right_nouns = ["crayons.", "ruler.", "apples.", "eraser.", "books.", "pencil."]

    lx = m + 42
    for by, txt in left_starters:
        page.draw_rect(fitz.Rect(lx, by, lx + 146, by + 31), color=BLACK, fill=PALE, width=1.3)
        page.insert_text((lx + 38, by + 20), txt, fontsize=12.5, fontname="hebo", color=BLACK)
        page.draw_circle((lx + 154, by + 15.5), 3.2, color=BLACK, fill=BLACK)

    rx = A4_W - m - 194
    for i, word in enumerate(right_nouns):
        ry = y2 + i * 24.5
        page.draw_circle((rx - 8, ry + 10), 3.2, color=BLACK, fill=BLACK)
        page.draw_rect(fitz.Rect(rx, ry, rx + 152, ry + 20), color=BLACK, fill=WHITE, width=1.0)
        page.insert_text((rx + 22, ry + 13.8), word, fontsize=11, fontname="hebo", color=BLACK)

    # --- SECTION 3: READ & WRITE (100% INVERTED SINGULAR <-> PLURAL!) ---
    y3 = y2 + 162
    page.draw_line((m + 10, y3 - 11), (A4_W - m - 10, y3 - 11), color=LINE, width=0.8)
    page.insert_text((m + 12, y3), "3. READ & WRITE!   Answer 'What's this? / What are these?'   (It's a  /  It's an  /  They're)", fontsize=10.5, fontname="hebo", color=BLACK)
    y3 += 9
    prompts3 = [
        "1.  (3 pencils)    ____________________________________   pencils.",
        "2.  (1 book)       ____________________________________   book.",
        "3.  (1 apple)      ____________________________________   apple.",
        "4.  (2 erasers)    ____________________________________   erasers.",
        "5.  (1 crayon)     ____________________________________   crayon.",
        "6.  (2 rulers)     ____________________________________   rulers.",
    ]
    for i, txt in enumerate(prompts3):
        ry = y3 + i * 23.5
        page.draw_rect(fitz.Rect(m + 12, ry, A4_W - m - 12, ry + 19.5), color=LINE, fill=WHITE, width=0.85)
        page.insert_text((m + 22, ry + 13.5), txt, fontsize=10.5, fontname="helv", color=BLACK)

    # --- SECTION 4: OPEN-ENDED COMPLETE SENTENCE ("WHAT'S IN YOUR BAG?") ---
    y4 = y3 + 155
    page.draw_line((m + 10, y4 - 10), (A4_W - m - 10, y4 - 10), color=BLACK, width=1.1)
    page.insert_text((m + 12, y4), "4. WHAT'S IN YOUR BAG?   Write ONE complete sentence!   (Use: a / an / -s)", fontsize=10.8, fontname="hebo", color=BLACK)
    box4 = fitz.Rect(m + 12, y4 + 7, A4_W - m - 12, A4_H - 26)
    page.draw_rect(box4, color=BLACK, fill=WHITE, width=1.1)
    page.insert_text((m + 22, y4 + 31), "In my bag, I've got  ________________________________________________________", fontsize=11, fontname="hebo", color=BLACK)
    page.insert_text((m + 22, y4 + 59), "____________________________________________________________________________ .", fontsize=11, fontname="helv", color=DARK)


def main():
    doc = fitz.open()
    page = doc.new_page(width=A4_W, height=A4_H)
    _draw_unified_page(page)
    out = OUT_DIR / "Class_IV_C_Day2_ALL_IN_ONE_BW_PRINTABLE.pdf"
    doc.save(str(out), deflate=True)
    doc.close()
    print(f"Created unified 4-section handout {out.name} ({out.stat().st_size:,} B)")


if __name__ == "__main__":
    main()
