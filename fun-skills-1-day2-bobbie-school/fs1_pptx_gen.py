"""Build Android-Smartboard-safe 12-slide PowerPoint for Class III C Day 2 (Slides 1-6 + delegates 7-12 to fs1_pptx_p2)."""

from pptx import Presentation
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

from fs1_pptx_helpers import (
    AMBER, AMBER_LT, ASSETS, BASE_DIR, BOB_DIR, CREAM, DARK, EMERALD,
    EMERALD_LT, INDIGO, INDIGO_LT, NAVY, PINK, RED, RED_LT, SKY, SKY_LT,
    SLATE, SPELLING_GROUPS, WHITE, add_bg, add_header, add_img_fit,
    add_rect, add_txt, set_notes,
)
from fs1_pptx_p2 import build_pptx_p2


def _add_word_runs(p, pre, hi, post, hi_col, size=20):
    for txt, col in [(pre, DARK), (hi, hi_col), (post, DARK)]:
        if not txt:
            continue
        r = p.add_run()
        r.text = txt
        r.font.name = "Arial"
        r.font.size = Pt(size)
        r.font.bold = True
        r.font.color.rgb = col


def build_pptx():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    play_ico = str(ASSETS / "play_audio_icon.png")

    # SLIDE 1: 2-HOUR SQUARE AGENDA + EMBEDDED SUPER SIMPLE SONGS HELLO MP4
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Class III C — Fun Skills 1 · 2-Hour Plan", "Tue 15 Dec · 110 min", INDIGO)
    add_rect(s, 0.35, 1.15, 6.20, 4.35, INDIGO_LT, INDIGO, 2.2)
    add_txt(s, 0.55, 1.24, 5.80, 0.40, "HOUR 1 (55 min) · Review, Spelling & ABC Phonics", 15, INDIGO)
    h1 = [("1. Weather & Hello", "8m", AMBER), ("2. Classroom Rule", "2m", PINK), ("3. Bobbie Ex. 1-4", "18m", SKY),
          ("4. 18-Word Bank", "14m", EMERALD), ("5. ABC Phonics", "8m", INDIGO)]
    for i, (lbl, m, c) in enumerate(h1):
        col_i, row_i = i % 3, i // 3
        x, y = 0.55 + col_i * 1.97, 1.74 + row_i * 1.78
        add_rect(s, x, y, 1.84, 1.62, WHITE, c, 2.5)
        add_txt(s, x + 0.08, y + 0.18, 1.68, 0.86, lbl, 15, NAVY, True, PP_ALIGN.CENTER)
        add_rect(s, x + 0.42, y + 1.12, 1.00, 0.36, c)
        add_txt(s, x + 0.42, y + 1.12, 1.00, 0.36, m, 12, WHITE, True, PP_ALIGN.CENTER)
    add_rect(s, 6.78, 1.15, 6.20, 4.35, EMERALD_LT, EMERALD, 2.2)
    add_txt(s, 6.98, 1.24, 5.80, 0.40, "HOUR 2 (55 min) · School Flashcards & Pair Skit!", 15, EMERALD)
    h2 = [("6. School Cards", "8m", SKY), ("7. 30-Word Game", "12m", PINK), ("8. Track 2 Listen", "13m", EMERALD),
          ("9. Greeting Video", "8m", AMBER), ("10. 10 Pairs Show!", "14m", INDIGO), ("11. Goodbye Song", "5m", RED)]
    for i, (lbl, m, c) in enumerate(h2):
        col_i, row_i = i % 3, i // 3
        x, y = 6.98 + col_i * 1.97, 1.74 + row_i * 1.78
        add_rect(s, x, y, 1.84, 1.62, WHITE, c, 2.5)
        add_txt(s, x + 0.08, y + 0.18, 1.68, 0.86, lbl, 15, NAVY, True, PP_ALIGN.CENTER)
        add_rect(s, x + 0.42, y + 1.12, 1.00, 0.36, c)
        add_txt(s, x + 0.42, y + 1.12, 1.00, 0.36, m, 12, WHITE, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.68, 12.63, 1.52, NAVY, AMBER, 2.8)
    add_txt(s, 0.60, 5.86, 8.80, 1.15, "HELLO SONG!  (Super Simple Songs — Press Play on right!)\n\"Hello! Hello! Can you clap your hands?\"", 19, WHITE)
    s.shapes.add_movie(str(ASSETS / "hello_song.mp4"), Inches(10.50), Inches(5.78), Inches(1.32), Inches(1.32), poster_frame_image=play_ico, mime_type="video/mp4")
    set_notes(s, 0)

    # SLIDE 2: DATE, UPDATED WEATHER COMBOS & FACING SHOUTING HEADS
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "1. Date, Weather Combos & Hello Greeting!", "Hour 1 · 8 min", AMBER)
    add_rect(s, 0.35, 1.16, 4.10, 0.96, WHITE, INDIGO, 2.5)
    add_txt(s, 0.48, 1.24, 3.85, 0.80, "DATE:  Tuesday, 15 December", 20, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 4.62, 1.16, 8.36, 0.96, SKY_LT, SKY, 2.5)
    add_txt(s, 4.80, 1.20, 8.00, 0.88, "WEATHER COMBOS:   Sunny & cold   |   Sunny & warm   |   Rainy & cold\nCloudy & cold   |   Windy & cold   ->   \"Today is _____ and _____!\"", 15, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 2.30, 6.18, 4.82, AMBER_LT, AMBER, 3.0)
    add_rect(s, 0.58, 2.50, 1.50, 0.56, AMBER)
    add_txt(s, 0.58, 2.50, 1.50, 0.56, "LEFT: A", 18, WHITE, True, PP_ALIGN.CENTER)
    add_img_fit(s, ASSETS / "talk_right.png", 2.30, 2.40, 2.10, 1.20)
    add_rect(s, 0.58, 3.80, 5.72, 1.35, WHITE, AMBER, 2.2)
    add_txt(s, 0.72, 3.88, 5.45, 1.20, '1. "Hello, hello! How are you today?"', 23, DARK)
    add_rect(s, 0.58, 5.36, 5.72, 1.48, WHITE, AMBER, 2.2)
    add_txt(s, 0.72, 5.44, 5.45, 1.32, '3. "Fine also!\nHow\'s the weather today?"', 22, DARK)
    add_rect(s, 6.80, 2.30, 6.18, 4.82, SKY_LT, SKY, 3.0)
    add_img_fit(s, ASSETS / "talk_left.png", 8.85, 2.40, 2.10, 1.20)
    add_rect(s, 11.20, 2.50, 1.50, 0.56, SKY)
    add_txt(s, 11.20, 2.50, 1.50, 0.56, "RIGHT: B", 18, WHITE, True, PP_ALIGN.CENTER)
    add_rect(s, 7.03, 3.80, 5.72, 1.35, WHITE, SKY, 2.2)
    add_txt(s, 7.17, 3.88, 5.45, 1.20, '2. "Hi, hello! I\'m fine, thanks!\nHow about you?"', 21, DARK)
    add_rect(s, 7.03, 5.36, 5.72, 1.48, WHITE, SKY, 2.2)
    add_txt(s, 7.17, 5.44, 5.45, 1.32, '4. "The weather today is\n________ and ________!"', 22, SKY)
    set_notes(s, 1)

    # SLIDE 3: YEAR 3 CLASSROOM RULE — LOOK -> READ -> ASK!
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Class III C Rule: LOOK -> READ -> ASK!", "Before Worksheets", PINK)
    steps = [
        ("1. LOOK", "Look at the picture\nand Example #1 first!", INDIGO, INDIGO_LT),
        ("2. READ", "Read the bold\nEnglish words!", AMBER, AMBER_LT),
        ("3. RAISE HAND", 'Still stuck? Stay seated!\n"Teacher, help please!"', EMERALD, EMERALD_LT),
    ]
    for i, (t, body, col, lt) in enumerate(steps):
        x = 0.45 + i * 4.22
        add_rect(s, x, 1.32, 3.96, 3.70, lt, col, 3.2)
        add_rect(s, x + 0.58, 1.56, 2.80, 0.68, col)
        add_txt(s, x + 0.58, 1.56, 2.80, 0.68, t, 24, WHITE, True, PP_ALIGN.CENTER)
        add_txt(s, x + 0.22, 2.50, 3.52, 2.20, body, 22, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.45, 5.36, 5.95, 1.65, RED_LT, RED, 3.2)
    add_txt(s, 0.65, 5.48, 5.55, 1.40, "X   NO LINE AT TEACHER'S DESK!\nStay in your chair.", 22, RED, True, PP_ALIGN.CENTER)
    add_rect(s, 6.90, 5.36, 5.95, 1.65, EMERALD_LT, EMERALD, 3.2)
    add_txt(s, 7.10, 5.48, 5.55, 1.40, "YES!   SIT & RAISE YOUR HAND!\nTeacher comes to YOU!", 22, EMERALD, True, PP_ALIGN.CENTER)
    set_notes(s, 2)

    # SLIDE 4: MEET BOBBIE REVIEW — PAGE 1 (EX. 1 ANSWER KEY + EX. 2!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Meet Bobbie! Check Page 1 (Ex. 1 & Ex. 2)", "Hour 1 · 10 min", SKY)
    add_rect(s, 0.35, 1.18, 6.90, 5.95, WHITE, SKY, 2.6)
    add_txt(s, 0.55, 1.28, 6.50, 0.44, "Exercise 1 — Check Your Colour Lines! (Answer Key)", 16, SKY, True, PP_ALIGN.CENTER)
    add_img_fit(s, BOB_DIR / "bobbie_ak_ex1.png", 0.50, 1.78, 6.60, 5.15)
    add_rect(s, 7.46, 1.18, 5.52, 5.95, INDIGO_LT, INDIGO, 2.6)
    add_txt(s, 7.66, 1.28, 5.12, 0.46, "Exercise 2 — Write One-Word Answers", 17, INDIGO)
    ex2 = [
        ("Example: What colour are Bobbie's arms?", "brown", SLATE),
        ("1. What colours are on Bobbie's body?", "green  and  pink", EMERALD),
        ("2. How many eyes has Bobbie got?", "3  /  three", PINK),
        ("3. What's Bobbie doing?", "waving / saying hi / saying hello", AMBER),
    ]
    for i, (q, a, col) in enumerate(ex2):
        y = 1.84 + i * 1.18
        add_rect(s, 7.64, y, 5.16, 1.05, WHITE, col, 2.0)
        add_txt(s, 7.78, y + 0.05, 4.90, 0.44, q, 13.5, DARK)
        add_txt(s, 7.78, y + 0.48, 4.90, 0.48, "->  " + a, 16.5 if len(a) > 20 else 19, col)
    add_img_fit(s, BOB_DIR / "bobbie_waving.png", 5.85, 5.72, 1.25, 1.25)
    set_notes(s, 3)

    # SLIDE 5: MEET BOBBIE REVIEW — PAGE 2 (EX. 3 FILL BLANKS + EX. 4)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Meet Bobbie! Check Page 2 (Ex. 3 & Ex. 4)", "Hour 1 · 8 min", EMERALD)
    add_rect(s, 0.35, 1.18, 7.60, 5.95, WHITE, EMERALD, 2.6)
    add_txt(s, 0.55, 1.28, 7.20, 0.44, "Exercise 3 — Read & Check the 3 Blanks!", 18, EMERALD)
    add_img_fit(s, BOB_DIR / "bobbie_p2_ex3_tiles.png", 0.55, 1.78, 7.20, 1.65)
    add_rect(s, 0.55, 3.60, 7.20, 3.30, EMERALD_LT, EMERALD, 2.2)
    story = (
        'Bobbie likes the colour   [ green ] .\n'
        'He likes eating  (1)  [ peas ]  and chicken for lunch.\n'
        'His favourite fruit is  (2)  [ grapes ] .\n'
        'Bobbie loves looking at the big  (3)  [ tree ]  in the garden.'
    )
    add_txt(s, 0.78, 3.74, 6.76, 3.00, story, 20, NAVY)
    add_rect(s, 8.16, 1.18, 4.82, 5.95, AMBER_LT, AMBER, 2.6)
    add_txt(s, 8.34, 1.30, 4.46, 0.50, "Exercise 4 — Your 4 Favourites!", 18, AMBER, True, PP_ALIGN.CENTER)
    favs = ["1. I like the colour ________ .", "2. My favourite fruit is ________ .",
            "3. I like eating ________ .", "4. I love looking at ________ ."]
    for i, f in enumerate(favs):
        add_rect(s, 8.36, 1.96 + i * 0.98, 4.42, 0.82, WHITE, AMBER, 1.8)
        add_txt(s, 8.50, 2.02 + i * 0.98, 4.14, 0.70, f, 16, DARK)
    add_rect(s, 8.36, 5.98, 4.42, 0.96, PINK)
    add_txt(s, 8.46, 6.02, 4.22, 0.88, "NEXT: Check your CIRCLED words\non Slide 6 Spelling Bank!", 15, WHITE, True, PP_ALIGN.CENTER)
    set_notes(s, 4)

    # SLIDE 6: 18-WORD SPELLING DETECTIVE BANK
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Spelling Detective! Fix Your Circled Words (18 Words)", "Hour 1 · 14 min", PINK)
    coords = [(0.35, 1.18, 6.22, 2.86), (6.76, 1.18, 6.22, 2.86),
              (0.35, 4.22, 6.22, 2.90), (6.76, 4.22, 6.22, 2.90)]
    for (g_title, col, lt, words), (gx, gy, gw, gh) in zip(SPELLING_GROUPS, coords):
        add_rect(s, gx, gy, gw, gh, lt, col, 2.6)
        add_rect(s, gx + 0.16, gy + 0.12, gw - 0.32, 0.44, col)
        add_txt(s, gx + 0.24, gy + 0.12, gw - 0.48, 0.44, g_title, 15, WHITE)
        cols = 2 if len(words) > 2 else 1
        cw = (gw - 0.46) / cols
        for wi, (full, pre, hi, post, _ico) in enumerate(words):
            ci, ri = wi % cols, wi // cols
            wx = gx + 0.18 + ci * (cw + 0.10)
            wy = gy + 0.68 + ri * 0.68
            sh = add_rect(s, wx, wy, cw, 0.56, WHITE, col, 1.5)
            tf = sh.text_frame
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            _add_word_runs(p, pre, hi, post, col, size=21)
    set_notes(s, 5)

    build_pptx_p2(prs, blank, play_ico)
    out = BASE_DIR / "Class_III_C_Day2_Bobbie_Spelling_School.pptx"
    prs.save(str(out))
    print(f"Created {out.name} ({out.stat().st_size:,} B, {len(prs.slides)} slides)")


if __name__ == "__main__":
    build_pptx()
