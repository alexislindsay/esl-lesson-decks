"""Slides 5–6: Page 20 Unit 8 School Subjects (Activity A Vowels & Activity B Clues)."""

from pptx.enum.text import MSO_ANCHOR
from pptx.util import Inches, Pt

from ooxml_media import add_click_animations
from theme import (
    AMBER,
    BG,
    BLUE,
    BORDER,
    CORAL,
    MINT,
    MINT_BG,
    NAVY,
    PURPLE,
    SKY_BG,
    SLATE,
    WHITE,
    add_answer_pill,
    add_badge,
    add_card,
    add_fit_picture,
    add_header,
    add_notes,
    set_bg,
)


def _add_vowel_word_card(slide, num, segments, left, top, width, height, fill=MINT_BG, border=MINT):
    """Render a subject spelling card with missing vowels highlighted in bold color."""
    card = add_card(slide, left, top, width, height, fill=fill, border=border, border_pt=2.2, radius=0.16, anchor=MSO_ANCHOR.MIDDLE)
    card.text_frame.margin_left = Inches(0.18)
    p = card.text_frame.paragraphs[0]
    rn = p.add_run()
    rn.text = f"{num}. "
    rn.font.name = "Segoe UI"
    rn.font.size = Pt(22)
    rn.font.bold = True
    rn.font.color.rgb = SLATE
    for txt, is_vowel in segments:
        r = p.add_run()
        r.text = txt
        r.font.name = "Segoe UI"
        r.font.size = Pt(24)
        r.font.bold = True
        r.font.color.rgb = CORAL if is_vowel else NAVY
    return card


def build_p20_ab_slides(prs, blank, assets_dir):
    # ==========================================================================
    # SLIDE 5: PAGE 20 — ACTIVITY A: SCHOOL SUBJECTS (0:25 – 0:33 | 8 mins)
    # ==========================================================================
    s5 = prs.slides.add_slide(blank)
    set_bg(s5, BG)
    add_badge(s5, "PAGE 20 • UNIT 8 • ACTIVITY A", BLUE, width=Inches(3.4))
    add_header(s5, "Page 20, Activity A: Write a, e, i, o or u", "Fill in the missing vowels in your book, then click to check!")

    add_fit_picture(s5, assets_dir / "page20_act_a.png", Inches(0.55), Inches(2.0), Inches(6.2), Inches(4.9), border=BLUE, border_pt=2.0)

    subjects = [
        ("1", "a r t", [("a", True), ("rt", False)], True),
        ("2", "g _ _ gr _ phy", [("g", False), ("eo", True), ("gr", False), ("a", True), ("phy", False)], False),
        ("3", "h _ st _ ry", [("h", False), ("i", True), ("st", False), ("o", True), ("ry", False)], False),
        ("4", "sp _ rt", [("sp", False), ("o", True), ("rt", False)], False),
        ("5", "l _ ng _ _ g _ s", [("l", False), ("a", True), ("ng", False), ("ua", True), ("g", False), ("e", True), ("s", False)], False),
        ("6", "m _ ths", [("m", False), ("a", True), ("ths", False)], False),
        ("7", "m _ s _ c", [("m", False), ("u", True), ("s", False), ("i", True), ("c", False)], False),
        ("8", "sc _ _ nc _", [("sc", False), ("ie", True), ("nc", False), ("e", True)], False),
    ]

    clicks_s5 = []
    for idx, (num, blank_txt, segs, is_example) in enumerate(subjects):
        col = idx % 2
        row = idx // 2
        x = Inches(7.0 + col * 2.95)
        y = Inches(2.0 + row * 1.24)
        w, h = Inches(2.8), Inches(1.06)

        if is_example:
            _add_vowel_word_card(s5, num, segs, x, y, w, h, fill=SKY_BG, border=BLUE)
        else:
            base = add_card(s5, x, y, w, h, WHITE, BORDER, 1.5, radius=0.16, anchor=MSO_ANCHOR.MIDDLE)
            base.text_frame.margin_left = Inches(0.18)
            pb = base.text_frame.paragraphs[0]
            rb = pb.add_run()
            rb.text = f"{num}. {blank_txt}"
            rb.font.name = "Segoe UI"
            rb.font.size = Pt(21)
            rb.font.bold = True
            rb.font.color.rgb = SLATE

            rev = _add_vowel_word_card(s5, num, segs, x, y, w, h, fill=MINT_BG, border=MINT)
            clicks_s5.append(rev)

    add_click_animations(s5, clicks_s5)
    add_notes(s5, """
SLIDE 5: PAGE 20 — UNIT 8: SCHOOL SUBJECTS, ACTIVITY A (0:25 – 0:33 | 8 mins)
• PROCEDURE:
  1. Give students 3 minutes to write the missing vowels (a, e, i, o, u) in their books on Page 20.
  2. Click through items 2–8 one by one (Clicks 1–7). Missing vowels appear in bright red for easy checking!
  3. CHORAL DRILL: Have the whole class repeat pronunciation after each reveal — pay special attention to:
     - geography (/dʒiˈɒɡrəfi/)
     - languages (/ˈlæŋɡwɪdʒɪz/)
     - science (/ˈsaɪəns/)
• ANSWER KEY: 1. art (Ex) | 2. geography | 3. history | 4. sport | 5. languages | 6. maths | 7. music | 8. science
""")

    # ==========================================================================
    # SLIDE 6: PAGE 20 — ACTIVITY B: MATCH THE SUBJECT CLUES (0:33 – 0:40 | 7 mins)
    # ==========================================================================
    s6 = prs.slides.add_slide(blank)
    set_bg(s6, BG)
    add_badge(s6, "PAGE 20 • ACTIVITY B • CLICK TO REVEAL", BLUE, width=Inches(3.9))
    add_header(s6, "Page 20, Activity B: Choose the Correct Words from A", "Read the clue, name the school subject, and click to check!")

    clues = [
        ("1.", "Famous facts about the past", "history", AMBER),
        ("2.", "Count and add numbers together", "maths", BLUE),
        ("3.", "Learn about rocks or caves", "geography", MINT),
        ("4.", "Practise talking / listening and learn new words", "languages", PURPLE),
        ("5.", "Play different instruments and tunes", "music", CORAL),
    ]
    clicks_s6 = []
    for idx, (num, clue, ans, col) in enumerate(clues):
        y = Inches(2.02 + idx * 1.02)
        card = add_card(s6, Inches(0.55), y, Inches(9.25), Inches(0.86), WHITE, BORDER, 1.5, radius=0.14, anchor=MSO_ANCHOR.MIDDLE)
        card.text_frame.margin_left = Inches(0.28)
        p = card.text_frame.paragraphs[0]
        r1 = p.add_run()
        r1.text = f"{num}  "
        r1.font.name = "Segoe UI"
        r1.font.size = Pt(24)
        r1.font.bold = True
        r1.font.color.rgb = BLUE
        r2 = p.add_run()
        r2.text = f"{clue}   →"
        r2.font.name = "Segoe UI"
        r2.font.size = Pt(24)
        r2.font.color.rgb = NAVY

        pill = add_answer_pill(s6, ans, Inches(10.0), y, Inches(2.78), Inches(0.86), fill=col, text_color=WHITE, font_pt=24)
        clicks_s6.append(pill)

    add_click_animations(s6, clicks_s6)
    add_notes(s6, """
SLIDE 6: PAGE 20 — MATCH THE SUBJECT CLUES, ACTIVITY B (0:33 – 0:40 | 7 mins)
• PROCEDURE:
  1. Read each clue aloud (or nominate a student to read the full sentence from Page 20 Activity B).
  2. Elicit the subject word from the class, then click to reveal the color-coded answer pill!
• ANSWER KEY (Clicks 1–5):
  - Click 1 → (1) history
  - Click 2 → (2) maths
  - Click 3 → (3) geography
  - Click 4 → (4) languages
  - Click 5 → (5) music
""")
