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
    nb_gif = ASSETS / "notebook_write.gif"

    # SLIDE 1: 55-MIN PLAN (4 BIG SQUARES) + SUPER SIMPLE SONGS HELLO MP4
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Classes III A & III B — Today's Plan!", "Wed 16 Dec · 55 min", INDIGO)
    tiles = [
        ("1. Weather & Class Hello", "6 min", AMBER),
        ("2. Bobbie Spelling Bank", "12 min", PINK),
        ("3. ABC & Missing Letters", "18 min", SKY),
        ("4. Track 2 Listening & Bye!", "15 min", EMERALD),
    ]
    for i, (lbl, m, col) in enumerate(tiles):
        ci, ri = i % 2, i // 2
        x, y = 0.45 + ci * 6.32, 1.24 + ri * 2.10
        add_rect(s, x, y, 6.08, 1.90, WHITE, col, 3.0)
        add_txt(s, x + 0.25, y + 0.22, 5.58, 0.90, lbl, 24, NAVY, True, PP_ALIGN.CENTER)
        add_rect(s, x + 2.18, y + 1.22, 1.72, 0.48, col)
        add_txt(s, x + 2.18, y + 1.22, 1.72, 0.48, m, 15, WHITE, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.62, 12.63, 1.54, NAVY, AMBER, 2.8)
    add_txt(s, 0.62, 5.80, 9.40, 1.18, 'HELLO SONG!  (Super Simple Songs — TAP PLAY ICON ->)\n"Hello! Hello! Can you clap your hands?"', 19, WHITE)
    s.shapes.add_movie(str(ASSETS / "hello_song.mp4"), Inches(10.65), Inches(5.70), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="video/mp4")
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
    add_txt(s, 0.55, 6.30, 12.23, 0.84, '🗣️  "What\'s your name?" -> "How do you spell that?"   |   Tricky: A · E · I · U · G/J · V/W', 17.5, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 4)

    # SLIDES 6A-6R: PROGRESSIVE CLICK-TO-REVEAL MISSING LETTERS GAME (18 QUESTION -> ANSWER PAIRS!)
    for idx, (word, gaps, ico) in enumerate(MISSING_WORDS, 1):
        masked = "  ".join("_" if i in gaps else ch for i, ch in enumerate(word))
        spaced = "  ".join(word)
        for is_ans in (False, True):
            s = prs.slides.add_slide(blank)
            add_bg(s, CREAM)
            accent = EMERALD if is_ans else SKY
            badge = f"Word {idx} / 18 · ANSWER!" if is_ans else f"Word {idx} / 18 · Tap Next!"
            add_header(s, "Solo Challenge: Missing Letters! (30-45s per word!)", badge, accent)
            card_bg = EMERALD_LT if is_ans else WHITE
            add_rect(s, 0.55, 1.28, 12.23, 5.00, card_bg, accent, 3.6)
            if not is_ans:
                add_img_fit(s, nb_gif, 0.80, 1.48, 2.35, 1.78)
            if ico == "RASPBERRY":
                add_img_fit(s, rasp_img, 5.72, 1.55, 1.90, 1.90)
            else:
                add_txt(s, 0.75, 1.48, 11.83, 1.90, ico, 84, NAVY, True, PP_ALIGN.CENTER)
            txt_col = EMERALD if is_ans else NAVY
            disp = f"{spaced}   ✅" if is_ans else masked
            add_txt(s, 0.75, 3.65, 11.83, 1.70, disp, 54, txt_col, True, PP_ALIGN.CENTER)
            foot_txt = "Got it right? Give yourself +1 ⭐!  Tap Next ->" if is_ans else "Write the FULL word in your notebook! (30-45s -> Tap Next!)"
            add_rect(s, 0.55, 6.46, 12.23, 0.72, AMBER_LT, AMBER, 2.4)
            add_txt(s, 0.75, 6.50, 11.83, 0.64, foot_txt, 18, NAVY, True, PP_ALIGN.CENTER)
            set_notes(s, 5)

    # SLIDE 7A: TRACK 2 GAP-FILL (QUIET NOTEBOOK FOCUS — WRITE 1-6 + NAME!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Listening (Track 2): Listen & Write 1-6 in Your Notebook!", "10 min · Gap-Fill!", EMERALD)
    add_rect(s, 0.35, 1.14, 12.63, 0.64, AMBER_LT, AMBER, 2.4)
    add_txt(s, 0.55, 1.18, 12.23, 0.56, "WORD BANK:    Hugo   ·   Alice   ·   Bill   ·   Sam   ·   Sue   ·   Lucy", 20, NAVY, True, PP_ALIGN.CENTER)
    gap_lines = [
        "1.   ____________  is drawing on the board.",
        "2.   ____________  is playing on the computer.",
        "3.   ____________  is putting a book in the bookcase.",
        "4.   ____________  is learning English on a tablet.",
        "5.   ____________  is sitting at her desk.",
        "6.   ____________  is standing in front of the window.",
    ]
    for i, line in enumerate(gap_lines):
        y = 1.92 + i * 0.86
        add_rect(s, 0.35, y, 10.65, 0.74, WHITE, EMERALD, 2.0)
        add_txt(s, 0.58, y + 0.04, 10.20, 0.66, line, 21, NAVY, True, PP_ALIGN.LEFT)
    add_rect(s, 11.18, 1.92, 1.80, 5.04, NAVY, AMBER, 2.6)
    add_img_fit(s, nb_gif, 11.24, 2.02, 1.68, 1.28)
    add_txt(s, 11.24, 3.34, 1.68, 0.55, "PLAY TRACK 2!", 13.5, WHITE, True, PP_ALIGN.CENTER)
    s.shapes.add_movie(str(ASSETS / "track2_classroom.mp3"), Inches(11.43), Inches(3.96), Inches(1.30), Inches(1.30), poster_frame_image=play_ico, mime_type="audio/mpeg")
    add_txt(s, 11.24, 5.42, 1.68, 1.30, "Next:\nClassroom\nPicture!", 14, AMBER_LT, True, PP_ALIGN.CENTER)
    set_notes(s, 6)

    # SLIDE 7B: UNIT 1 P. 7 TRACK 2 LISTENING — CLASSROOM SCENE (EMBEDDED MP3!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Listening (Track 2): Who Is Who in the Classroom?", "10 min · Track 2", EMERALD)
    add_rect(s, 0.35, 1.16, 9.15, 5.98, WHITE, EMERALD, 2.6)
    add_img_fit(s, ASSETS / "track2_blank.jpg", 0.48, 1.28, 8.89, 5.74)
    add_rect(s, 9.68, 1.16, 3.30, 5.98, NAVY, AMBER, 2.8)
    add_txt(s, 9.80, 1.32, 3.06, 2.40, "LISTEN & POINT!\n\nHugo  ·  Alice\nBill  ·  Sam\nSue  ·  Lucy\n\nTAP PLAY ICON ->", 18, WHITE, True, PP_ALIGN.CENTER)
    s.shapes.add_movie(str(ASSETS / "track2_classroom.mp3"), Inches(10.63), Inches(4.05), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="audio/mpeg")
    add_txt(s, 9.80, 5.70, 3.06, 1.25, "Tap Next slide\nfor Answer Key!", 16, AMBER_LT, True, PP_ALIGN.CENTER)
    set_notes(s, 6)

    # SLIDE 8: TRACK 2 ANSWER KEY
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Track 2 Answer Key — Check Every Student!", "2 min · Answers!", SKY)
    add_rect(s, 0.35, 1.16, 8.20, 5.98, WHITE, SKY, 2.6)
    add_img_fit(s, ASSETS / "track2_answers.jpg", 0.48, 1.28, 7.94, 5.74)
    ans_list = [
        "1. Hugo — drawing on the board", "2. Alice — playing on the computer",
        "3. Bill — putting a book in bookcase", "4. Sam — learning on a tablet",
        "5. Sue — sitting at her desk", "6. Lucy — in front of the window",
    ]
    add_rect(s, 8.72, 1.16, 4.26, 5.98, SKY_LT, SKY, 2.6)
    for i, line in enumerate(ans_list):
        y = 1.32 + i * 0.94
        add_rect(s, 8.90, y, 3.90, 0.80, WHITE, SKY, 1.8)
        add_txt(s, 9.02, y + 0.04, 3.66, 0.72, line, 14.5, NAVY, True, PP_ALIGN.LEFT)
    set_notes(s, 7)

    # SLIDE 9A & 9B: BONUS SECRET MESSAGE DICTATION (BLANK -> TAP TO REVEAL!)
    for is_ans in (False, True):
        s = prs.slides.add_slide(blank)
        add_bg(s, CREAM)
        accent = EMERALD if is_ans else INDIGO
        add_header(s, "BONUS: Secret Message! Listen & Write!", "REVEALED!" if is_ans else "BONUS · If Time!", accent)
        add_rect(s, 0.35, 1.24, 12.63, 2.25, EMERALD_LT, EMERALD, 3.0)
        add_txt(s, 0.55, 1.36, 12.23, 0.54, "LINE 1:  🍦" if is_ans else "LINE 1:  Listen carefully and write every letter!", 18, EMERALD, True, PP_ALIGN.CENTER)
        l1 = "I   LIKE   ICE   CREAM !   🍦" if is_ans else "_    _ _ _ _    _ _ _    _ _ _ _ _ !"
        add_txt(s, 0.55, 2.04, 12.23, 1.24, l1, 40, EMERALD if is_ans else NAVY, True, PP_ALIGN.CENTER)
        add_rect(s, 0.35, 3.74, 12.63, 2.25, PINK_LT, PINK, 3.0)
        add_txt(s, 0.55, 3.86, 12.23, 0.54, "LINE 2:  🫛" if is_ans else "LINE 2:  Watch out for the apostrophe ( ' )!", 18, PINK, True, PP_ALIGN.CENTER)
        l2 = "I   DON'T   LIKE   PEAS !   🫛" if is_ans else "_    _ _ _ ' _    _ _ _ _    _ _ _ _ !"
        add_txt(s, 0.55, 4.54, 12.23, 1.24, l2, 40, PINK if is_ans else NAVY, True, PP_ALIGN.CENTER)
        add_rect(s, 0.35, 6.24, 12.63, 0.88, AMBER_LT, AMBER, 2.6)
        ft = "HAHA! Read the secret message aloud together!" if is_ans else "Shhh! Can you crack the SECRET MESSAGE? (Tap Next to reveal!)"
        add_txt(s, 0.55, 6.28, 12.23, 0.80, ft, 20, NAVY, True, PP_ALIGN.CENTER)
        set_notes(s, 8)

    # FINAL SLIDE: SIMPLE CLOSER (I LIKE / I DON'T LIKE) + STILL NOTEBOOK + CUSTOM GOODBYE SONG MP3
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Your Turn! Write in Your Notebook & Goodbye Song!", "5 min · Wrap-Up", EMERALD)
    add_rect(s, 0.35, 1.22, 9.55, 1.85, EMERALD_LT, EMERALD, 3.0)
    add_txt(s, 0.55, 1.34, 9.15, 1.60, "😊   I like ______________________ .", 32, EMERALD, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 3.26, 9.55, 1.85, RED_LT, RED, 3.0)
    add_txt(s, 0.55, 3.38, 9.15, 1.60, "🙅   I don't like __________________ .", 32, RED, True, PP_ALIGN.CENTER)
    add_rect(s, 10.10, 1.22, 2.88, 3.89, WHITE, EMERALD, 2.8)
    add_img_fit(s, ASSETS / "notebook_still.png", 10.24, 1.40, 2.60, 2.15)
    add_txt(s, 10.22, 3.68, 2.64, 1.25, "Write 2 sentences\nin your notebook!", 17, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.42, 12.63, 1.74, NAVY, AMBER, 2.8)
    add_txt(s, 0.65, 5.62, 9.40, 1.34, 'GOODBYE CHANT SONG (Your Custom Audio — TAP PLAY ICON ->)\n"1, 2, 3, let\'s go! Goodbye, goodbye... Hope to see you next time!"', 19, WHITE)
    s.shapes.add_movie(str(ASSETS / "goodbye_chant.mp3"), Inches(10.65), Inches(5.60), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="audio/mpeg")
    set_notes(s, 9)

    out = BASE_DIR / "Classes_III_A_B_Day2_Bobbie_Spelling.pptx"
    prs.save(str(out))
    print(f"Created {out.name} ({out.stat().st_size:,} B, {len(prs.slides)} slides)")


if __name__ == "__main__":
    build_pptx()
