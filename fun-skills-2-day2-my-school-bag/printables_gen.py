"""Generate unified 1-page B&W A4 handout: Skit + 8-item Match (Ex #1) + 8-item Inverted Write (Ex #1) + Finish Conversation."""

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
    m = 24
    page.draw_rect(fitz.Rect(m, 14, A4_W - m, A4_H - 14), color=BLACK, width=1.5)
    page.draw_rect(fitz.Rect(m, 14, A4_W - m, 52), color=BLACK, fill=PALE, width=1.2)
    page.insert_text((m + 12, 32), "CLASS IV C  •  MY SCHOOL BAG (SKIT & READING CHECK-UP)", fontsize=13.2, fontname="hebo", color=BLACK)
    page.insert_text((m + 12, 46.5), "Name: ___________________________     Group: _____     Date: Friday, 11 December", fontsize=9.2, fontname="hebo", color=DARK)

    # --- SECTION 1: GROUP SKIT (ROXY RACCOON, PAULIE PIGEON, LARRY LIZARD, REENIE RABBIT!) ---
    y = 67
    page.insert_text((m + 12, y), "1. GROUP SKIT: \"THAT'S MY BAG!\"   (Roxy: ______  Paulie: ______  Larry: ______  Reenie: ______)", fontsize=9.2, fontname="hebo", color=BLACK)
    page.draw_line((m + 10, y + 4.5), (A4_W - m - 10, y + 4.5), color=LINE, width=0.8)

    lines = [
        ("Roxy:", "Hi!   (Roxy Raccoon)"),
        ("Paulie:", "Hi! How are you?   (Paulie Pigeon)"),
        ("Roxy:", "I'm fine, thanks! How about you?"),
        ("Paulie:", "I'm fine also!"),
        ("Larry:", "Look! I've got a ______________ bag!   (Larry Lizard)"),
        ("Roxy:", "What's this inside the bag?"),
        ("Larry:", "This is a ______________.   This is an ______________.   What are these?"),
        ("Reenie:", "These are ______________!   Hey, that's my ______________ bag!   (Reenie Rabbit)"),
        ("", "Put the ______________ IN the bag, please!"),
        ("Larry:", "Yes! Here you are!"),
        ("Reenie:", "Thank you!"),
        ("ALL:", "Goodbye!  (Wave!)"),
    ]
    y += 16.5
    for idx, (spk, txt) in enumerate(lines):
        if spk:
            page.insert_text((m + 12, y), spk, fontsize=9.8, fontname="hebo", color=BLACK)
        page.insert_text((m + 58, y), txt, fontsize=9.8, fontname="helv", color=DARK)
        if idx == 4:
            page.insert_text((m + 155, y + 6.8), "colour", fontsize=7.0, fontname="hebi", color=GRAY)
            y += 19
        elif idx == 7:
            page.insert_text((m + 298, y + 6.8), "colour", fontsize=7.0, fontname="hebi", color=GRAY)
            y += 19
        else:
            y += 14.8

    wb = fitz.Rect(m + 10, y, A4_W - m - 10, y + 26)
    page.draw_rect(wb, color=BLACK, fill=PALE, width=0.9)
    page.insert_text((m + 16, y + 11), "WORD BANK  •  Colours: red, blue, green, yellow, pink, purple, orange, black", fontsize=8.0, fontname="hebo", color=BLACK)
    page.insert_text((m + 16, y + 22), "Items: book • pen • pencil • ruler • notebook • crayon • eraser • pencil case • desk • chair", fontsize=8.0, fontname="helv", color=DARK)

    div_y = y + 33
    page.draw_line((m, div_y), (A4_W - m, div_y), color=BLACK, width=1.4)

    # --- SECTION 2: 8-ITEM 2-COLUMN READ & MATCH (4 SING / 4 PLUR + #1 PRE-MATCHED!) ---
    y2 = div_y + 16
    page.insert_text((m + 12, y2), "2. READ & MATCH!   Draw a line from the starter to each word.  (Number 1 is an example!)", fontsize=10.2, fontname="hebo", color=BLACK)
    y2 += 8

    left_starters = [(y2 + 10, "This is a"), (y2 + 66, "This is an"), (y2 + 122, "These are")]
    right_nouns = ["1. ruler.  (Ex.)", "2. crayons.", "3. eraser.", "4. books.", "5. pencil.", "6. apples.", "7. desk.", "8. chairs."]

    lx = m + 36
    for by, txt in left_starters:
        page.draw_rect(fitz.Rect(lx, by, lx + 140, by + 30), color=BLACK, fill=PALE, width=1.3)
        page.insert_text((lx + 36, by + 19.5), txt, fontsize=12, fontname="hebo", color=BLACK)
        page.draw_circle((lx + 148, by + 15), 3.0, color=BLACK, fill=BLACK)

    rx = A4_W - m - 196
    for i, word in enumerate(right_nouns):
        ry = y2 + i * 20.5
        page.draw_circle((rx - 8, ry + 9), 3.0, color=BLACK, fill=BLACK)
        fill_c = PALE if i == 0 else WHITE
        page.draw_rect(fitz.Rect(rx, ry, rx + 160, ry + 17.5), color=BLACK, fill=fill_c, width=1.0)
        page.insert_text((rx + 14, ry + 12.2), word, fontsize=10.2, fontname="hebo", color=BLACK)

    # Pre-drawn example line: "This is a" -> "1. ruler. (Ex.)"
    page.draw_line((lx + 151, y2 + 25), (rx - 11, y2 + 9), color=BLACK, width=1.5, dashes="[4 2]")
    page.insert_text((lx + 198, y2 + 13), "Example", fontsize=7.8, fontname="hebi", color=GRAY)

    # --- SECTION 3: 8-ITEM INVERTED READ & WRITE (2-COL GRID + #1 PRE-FILLED EXAMPLE!) ---
    y3 = y2 + 180
    page.draw_line((m + 10, y3 - 10), (A4_W - m - 10, y3 - 10), color=LINE, width=0.8)
    page.insert_text((m + 12, y3), "3. READ & WRITE!   Use:  It's a  /  It's an  /  They're   (Number 1 is an example!)", fontsize=10.2, fontname="hebo", color=BLACK)
    y3 += 8

    prompts3 = [
        ("1. (2 rulers)", "They're", "rulers. (Ex.)", True),
        ("2. (1 crayon)", "____________", "crayon.", False),
        ("3. (2 erasers)", "____________", "erasers.", False),
        ("4. (1 book)", "____________", "book.", False),
        ("5. (3 pencils)", "____________", "pencils.", False),
        ("6. (1 apple)", "____________", "apple.", False),
        ("7. (2 desks)", "____________", "desks.", False),
        ("8. (1 chair)", "____________", "chair.", False),
    ]
    col_w = (A4_W - 2 * m - 30) / 2
    for i, (qty, mid, noun, is_ex) in enumerate(prompts3):
        cx = m + 12 + (i // 4) * (col_w + 8)
        ry = y3 + (i % 4) * 23.5
        page.draw_rect(fitz.Rect(cx, ry, cx + col_w, ry + 19.5), color=LINE, fill=(PALE if is_ex else WHITE), width=0.85)
        page.insert_text((cx + 7, ry + 13.5), qty, fontsize=9.5, fontname="hebo", color=BLACK)
        if is_ex:
            page.insert_text((cx + 80, ry + 13.5), f"{mid}  {noun}", fontsize=9.8, fontname="hebi", color=DARK)
        else:
            page.insert_text((cx + 80, ry + 13.5), f"{mid}  {noun}", fontsize=9.8, fontname="helv", color=BLACK)

    # --- SECTION 4: FINISH THE CONVERSATION! (MODEL DIALOGUE + BLANK RESPONSE!) ---
    y4 = y3 + 112
    page.draw_line((m + 10, y4 - 10), (A4_W - m - 10, y4 - 10), color=BLACK, width=1.1)
    page.insert_text((m + 12, y4), "4. FINISH THE CONVERSATION!   Read the example, then answer in a complete sentence!", fontsize=10.2, fontname="hebo", color=BLACK)
    box4 = fitz.Rect(m + 12, y4 + 7, A4_W - m - 12, A4_H - 22)
    page.draw_rect(box4, color=BLACK, fill=WHITE, width=1.1)
    page.insert_text((m + 20, y4 + 24), "A:  What's on your desk?", fontsize=10.2, fontname="hebo", color=BLACK)
    page.insert_text((m + 20, y4 + 41), "B:  I've got a book, an apple, and pens on my desk.  What's in your bag?", fontsize=10.2, fontname="hebi", color=DARK)
    page.insert_text((m + 20, y4 + 65), "A:  ________________________________________________________________________", fontsize=10.5, fontname="hebo", color=BLACK)
    page.insert_text((m + 38, y4 + 89), "________________________________________________________________________ .", fontsize=10.5, fontname="helv", color=DARK)


def main():
    doc = fitz.open()
    page = doc.new_page(width=A4_W, height=A4_H)
    _draw_unified_page(page)
    out = OUT_DIR / "Class_IV_C_Day2_ALL_IN_ONE_BW_PRINTABLE.pdf"
    doc.save(str(out), deflate=True)
    doc.close()
    print(f"Created 8+8 unified handout {out.name} ({out.stat().st_size:,} B)")


if __name__ == "__main__":
    main()
