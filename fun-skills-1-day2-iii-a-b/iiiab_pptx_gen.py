"""Build Android-Smartboard-safe 7-slide PowerPoint for Classes III A & III B Day 2 (55 min, Bobbie Spelling + ABC + Missing Letters)."""

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches

from iiiab_data import (
    ABC_LIST, AMBER, AMBER_LT, ASSETS, BASE_DIR, CREAM, DARK, EMERALD,
    EMERALD_LT, INDIGO, INDIGO_LT, MISSING_WORDS, NAVY, PINK, PINK_LT,
    RED, RED_LT, SKY, SKY_LT, SPELLING_GROUPS, WHITE, add_bg, add_header,
    add_img_fit, add_rect, add_txt, set_notes,
)


def build_pptx():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    play_ico = str(ASSETS / "play_audio_icon.png")
    rasp_img = ASSETS / "raspberry.png"

    # SLIDE 1: 55-MIN PLAN (4 BIG SQUARES) + SUPER SIMPLE SONGS HELLO MP4
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Classes III A & III B — Today's Plan!", "Wed 16 Dec · 55 min", INDIGO)
    tiles = [
        ("1. Weather & Class Hello", "6 min", AMBER),
        ("2. Bobbie Spelling Bank", "14 min", PINK),
        ("3. ABC & Missing Letters", "18 min", SKY),
        ("4. Secret Message & Bye!", "11 min", EMERALD),
    ]
    for i, (lbl, m, col) in enumerate(tiles):
        ci, ri = i % 2, i // 2
        x, y = 0.45 + ci * 6.32, 1.24 + ri * 2.10
        add_rect(s, x, y, 6.08, 1.90, WHITE, col, 3.0)
        add_txt(s, x + 0.25, y + 0.22, 5.58, 0.90, lbl, 24, NAVY, True, PP_ALIGN.CENTER)
        add_rect(s, x + 2.18, y + 1.22, 1.72, 0.48, col)
        add_txt(s, x + 2.18, y + 1.22, 1.72, 0.48, m, 15, WHITE, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.62, 12.63, 1.54, NAVY, AMBER, 2.8)
    add_txt(s, 0.62, 5.80, 8.80, 1.18, 'HELLO SONG!  (Super Simple Songs — Press Play!)\n"Hello! Hello! Can you clap your hands?"', 19, WHITE)
    s.shapes.add_movie(str(ASSETS / "hello_song.mp4"), Inches(10.50), Inches(5.73), Inches(1.32), Inches(1.32), poster_frame_image=play_ico, mime_type="video/mp4")
    set_notes(s, 0)

    # SLIDE 2: DATE, 2-PART WEATHER COMBOS & CLASS CALL-AND-RESPONSE HELLO
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "1. Date, Weather & Class Hello!", "6 min · Call & Response", AMBER)
    add_rect(s, 0.35, 1.16, 4.30, 0.94, WHITE, INDIGO, 2.4)
    add_txt(s, 0.48, 1.24, 4.04, 0.78, "Wednesday, 16 December", 21, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 4.82, 1.16, 8.16, 0.94, SKY_LT, SKY, 2.4)
    add_txt(s, 4.98, 1.20, 7.84, 0.86, "WEATHER:  Sunny & cold  |  Sunny & warm  |  Rainy & cold  |  Cloudy & cold\nSay it together:  \"Today is ________ and ________!\"", 15.5, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 2.28, 6.18, 4.84, AMBER_LT, AMBER, 3.0)
    add_rect(s, 0.58, 2.46, 2.40, 0.54, AMBER)
    add_txt(s, 0.58, 2.46, 2.40, 0.54, "LEFT HALF", 17, WHITE, True, PP_ALIGN.CENTER)
    add_img_fit(s, ASSETS / "talk_right.png", 3.15, 2.38, 1.95, 1.12)
    add_rect(s, 0.58, 3.74, 5.72, 1.40, WHITE, AMBER, 2.2)
    add_txt(s, 0.72, 3.82, 5.44, 1.24, '1. "Hi! Hello! How are you?"', 23, DARK)
    add_rect(s, 0.58, 5.36, 5.72, 1.50, WHITE, AMBER, 2.2)
    add_txt(s, 0.72, 5.44, 5.44, 1.34, '3. "Fine also!\nHow\'s the weather today?"', 22, DARK)
    add_rect(s, 6.80, 2.28, 6.18, 4.84, SKY_LT, SKY, 3.0)
    add_img_fit(s, ASSETS / "talk_left.png", 8.20, 2.38, 1.95, 1.12)
    add_rect(s, 10.35, 2.46, 2.40, 0.54, SKY)
    add_txt(s, 10.35, 2.46, 2.40, 0.54, "RIGHT HALF", 17, WHITE, True, PP_ALIGN.CENTER)
    add_rect(s, 7.03, 3.74, 5.72, 1.40, WHITE, SKY, 2.2)
    add_txt(s, 7.17, 3.82, 5.44, 1.24, '2. "Hi! Hello! I\'m fine, thanks!\nHow about you?"', 21, DARK)
    add_rect(s, 7.03, 5.36, 5.72, 1.50, WHITE, SKY, 2.2)
    add_txt(s, 7.17, 5.44, 5.44, 1.34, '4. "The weather today is\n________ and ________!"', 22, SKY)
    set_notes(s, 1)

    # SLIDE 3: YEAR 3 CLASSROOM RULE — LOOK -> READ -> ASK!
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Class Rule: LOOK -> READ -> ASK!", "2 min · Class Habit", PINK)
    steps = [
        ("1. LOOK", "Look at the board &\nthe Spelling Bank first!", INDIGO, INDIGO_LT),
        ("2. READ", "Find your circled word\nand check every letter!", AMBER, AMBER_LT),
        ("3. ASK", 'Still stuck? Stay seated!\nRaise your hand quietly!', EMERALD, EMERALD_LT),
    ]
    for i, (t, body, col, lt) in enumerate(steps):
        x = 0.45 + i * 4.22
        add_rect(s, x, 1.30, 3.96, 3.72, lt, col, 3.2)
        add_rect(s, x + 0.48, 1.54, 3.00, 0.68, col)
        add_txt(s, x + 0.48, 1.54, 3.00, 0.68, t, 23, WHITE, True, PP_ALIGN.CENTER)
        add_txt(s, x + 0.20, 2.48, 3.56, 2.20, body, 20, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.45, 5.36, 5.95, 1.65, RED_LT, RED, 3.2)
    add_txt(s, 0.65, 5.48, 5.55, 1.40, "X   NO LINE AT TEACHER'S DESK!\nStay in your seat.", 22, RED, True, PP_ALIGN.CENTER)
    add_rect(s, 6.90, 5.36, 5.95, 1.65, EMERALD_LT, EMERALD, 3.2)
    add_txt(s, 7.10, 5.48, 5.55, 1.40, "YES!   SIT & RAISE YOUR HAND!\nTeacher comes to YOU!", 22, EMERALD, True, PP_ALIGN.CENTER)
    set_notes(s, 2)

    # SLIDE 4: BOBBIE SPELLING DETECTIVE BANK — 18 WORDS (WITH REAL RASPBERRY.PNG!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Bobbie Spelling Detective Bank! Fix Your Circled Words!", "15 min · 18 Words", PINK)
    box_pos = [(0.35, 1.14, 6.18, 2.94), (6.80, 1.14, 6.18, 2.94), (0.35, 4.24, 6.18, 2.90), (6.80, 4.24, 6.18, 2.90)]
    for (g_title, col, lt, words), (bx, by, bw, bh) in zip(SPELLING_GROUPS, box_pos):
        add_rect(s, bx, by, bw, bh, lt, col, 2.6)
        add_rect(s, bx + 0.16, by + 0.12, bw - 0.32, 0.44, col)
        add_txt(s, bx + 0.20, by + 0.12, bw - 0.40, 0.44, g_title, 15.5, WHITE, True, PP_ALIGN.CENTER)
        cols = 2
        cw = (bw - 0.46) / cols
        for idx, (word, _a, _b, _c, ico) in enumerate(words):
            ci, ri = idx % cols, idx // cols
            wx, wy = bx + 0.18 + ci * (cw + 0.10), by + 0.68 + ri * 0.72
            add_rect(s, wx, wy, cw, 0.62, WHITE, col, 1.8)
            if ico == "RASPBERRY":
                add_img_fit(s, rasp_img, wx + 0.14, wy + 0.08, 0.46, 0.46)
                add_txt(s, wx + 0.66, wy + 0.04, cw - 0.74, 0.54, word, 20, NAVY, True, PP_ALIGN.LEFT)
            else:
                add_txt(s, wx + 0.12, wy + 0.04, cw - 0.24, 0.54, f"{ico}  {word}", 20, NAVY, True, PP_ALIGN.LEFT)
    set_notes(s, 3)

    # SLIDE 5: ABC ALPHABET PHONICS BOARD
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "ABC Alphabet Phonics! Let's Say A to Z!", "8 min · Say A-Z!", INDIGO)
    for i, (ltr, ph, is_v) in enumerate(ABC_LIST):
        ci, ri = i % 7, i // 7
        x, y = 0.35 + ci * 1.82, 1.18 + ri * 1.24
        col, lt = (PINK, PINK_LT) if is_v else (INDIGO, WHITE)
        add_rect(s, x, y, 1.70, 1.12, lt, col, 2.2)
        add_txt(s, x + 0.06, y + 0.06, 1.58, 0.62, f"{ltr}  {ltr.lower()}", 25, col, True, PP_ALIGN.CENTER)
        add_txt(s, x + 0.06, y + 0.68, 1.58, 0.36, ph, 13, DARK, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 6.24, 12.63, 0.96, AMBER_LT, AMBER, 2.8)
    add_txt(s, 0.55, 6.30, 12.23, 0.84, "TRICKY LETTERS:    A (/eɪ/)  ·  E (/iː/)  ·  I (/aɪ/)  ·  U (/juː/)    |    G vs J    |    V vs W", 18, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 4)

    # SLIDE 6: PLAIN MISSING LETTERS TEAM GAME (ALL 18 BOBBIE WORDS!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Team Game: Missing Letters! (All 18 Bobbie Words!)", "15 min · 2 Teams!", SKY)
    for idx, (word, gaps, ico) in enumerate(MISSING_WORDS):
        ci, ri = idx % 3, idx // 3
        x, y = 0.35 + ci * 4.28, 1.18 + ri * 0.98
        masked = " ".join("_" if i in gaps else ch for i, ch in enumerate(word))
        add_rect(s, x, y, 4.08, 0.86, WHITE, SKY, 2.2)
        if ico == "RASPBERRY":
            add_img_fit(s, rasp_img, x + 0.14, y + 0.16, 0.52, 0.52)
            add_txt(s, x + 0.72, y + 0.10, 3.24, 0.66, masked, 21, NAVY, True, PP_ALIGN.LEFT)
        else:
            add_txt(s, x + 0.14, y + 0.10, 3.80, 0.66, f"{ico}   {masked}", 21, NAVY, True, PP_ALIGN.LEFT)
    set_notes(s, 5)

    # SLIDE 7: SECRET MESSAGE SPELLING DICTATION! ("I LIKE ICE CREAM! I DON'T LIKE PEAS!")
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "BONUS: Secret Message! Listen & Write!", "BONUS · If Time!", INDIGO)
    add_rect(s, 0.35, 1.24, 12.63, 2.25, EMERALD_LT, EMERALD, 3.0)
    add_txt(s, 0.55, 1.36, 12.23, 0.54, "LINE 1:  Listen carefully and write every letter!", 18, EMERALD, True, PP_ALIGN.CENTER)
    add_txt(s, 0.55, 2.04, 12.23, 1.24, "_    _ _ _ _    _ _ _    _ _ _ _ _ !", 40, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 3.74, 12.63, 2.25, PINK_LT, PINK, 3.0)
    add_txt(s, 0.55, 3.86, 12.23, 0.54, "LINE 2:  Watch out for the apostrophe ( ' )!", 18, PINK, True, PP_ALIGN.CENTER)
    add_txt(s, 0.55, 4.54, 12.23, 1.24, "_    _ _ _ ' _    _ _ _ _    _ _ _ _ !", 40, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 6.24, 12.63, 0.88, AMBER_LT, AMBER, 2.6)
    add_txt(s, 0.55, 6.28, 12.23, 0.80, "Shhh! Can you crack the SECRET MESSAGE? Write it in your notebook!", 20, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 6)

    # SLIDE 8: SIMPLE CLOSER (I LIKE / I DON'T LIKE) + CUSTOM GOODBYE SONG MP3
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Your Turn! Notebook Closer & Goodbye Song!", "5 min · Wrap-Up", EMERALD)
    add_rect(s, 0.35, 1.22, 12.63, 1.85, EMERALD_LT, EMERALD, 3.0)
    add_txt(s, 0.60, 1.34, 12.13, 1.60, "😊   I like ____________________________ .", 34, EMERALD, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 3.26, 12.63, 1.85, RED_LT, RED, 3.0)
    add_txt(s, 0.60, 3.38, 12.13, 1.60, "🙅   I don't like ________________________ .", 34, RED, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.42, 12.63, 1.74, NAVY, AMBER, 2.8)
    add_txt(s, 0.65, 5.62, 8.80, 1.34, 'GOODBYE CHANT SONG (Your Custom Audio — Press Play!)\n"1, 2, 3, let\'s go! Goodbye, goodbye... Hope to see you next time!"', 19, WHITE)
    s.shapes.add_movie(str(ASSETS / "goodbye_chant.mp3"), Inches(10.50), Inches(5.66), Inches(1.26), Inches(1.26), poster_frame_image=play_ico, mime_type="audio/mpeg")
    set_notes(s, 7)

    out = BASE_DIR / "Classes_III_A_B_Day2_Bobbie_Spelling.pptx"
    prs.save(str(out))
    print(f"Created {out.name} ({out.stat().st_size:,} B, {len(prs.slides)} slides)")


if __name__ == "__main__":
    build_pptx()
