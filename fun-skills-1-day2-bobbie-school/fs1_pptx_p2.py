"""Slides 7-14 builder for Class III C Day 2 PowerPoint (ABC, 12 Cards, 30-Word Game, Track 2 Listen & AK, Skit, Showtime, Goodbye)."""

from pptx.enum.text import PP_ALIGN
from pptx.util import Inches

from fs1_pptx_helpers import (
    ABC_DATA, AMBER, AMBER_LT, ASSETS, CREAM, DARK, EMERALD, EMERALD_LT,
    FC_DIR, INDIGO, INDIGO_LT, MISSING_ITEMS, NAVY, PINK, PINK_LT, RED,
    SCHOOL_CARDS, SKY, SKY_LT, WHITE, add_bg, add_header, add_img_fit,
    add_rect, add_txt, set_notes,
)


def build_pptx_p2(prs, blank, play_ico: str):
    # SLIDE 7: ABC PHONICS & SOUND FAMILIES (END OF HOUR 1!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "ABC Phonics Check! Say the Letter & Sound", "Hour 1 · 8 min", INDIGO)
    for i, (ltr, ph, word, _e, is_v) in enumerate(ABC_DATA):
        c_i, r_i = i % 7, i // 7
        x, y = 0.35 + c_i * 1.82, 1.18 + r_i * 1.24
        col, lt = (PINK, PINK_LT) if is_v else (INDIGO, WHITE)
        add_rect(s, x, y, 1.70, 1.12, lt, col, 2.2)
        add_txt(s, x + 0.06, y + 0.04, 1.58, 0.56, f"{ltr} {ltr.lower()}  {ph}", 18, col, True, PP_ALIGN.CENTER)
        add_txt(s, x + 0.06, y + 0.62, 1.58, 0.42, word, 14, DARK, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 6.24, 12.63, 0.96, AMBER_LT, AMBER, 2.8)
    add_txt(s, 0.55, 6.30, 12.23, 0.84, "WATCH OUT FOR SNEAKY LETTERS:    A (/eɪ/) vs E (/iː/) vs I (/aɪ/)    |    G vs J    |    H (hello!)    |    W (waving!)", 17, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 6)

    # SLIDE 8: HOUR 2 — 12 OFFICIAL CAMBRIDGE STARTERS CLASSROOM FLASHCARDS
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Hour 2: Classroom Vocabulary! (Cambridge Flashcards)", "Hour 2 · 8 min", SKY)
    for i, (slug, lbl) in enumerate(SCHOOL_CARDS):
        c_i, r_i = i % 4, i // 4
        x, y = 0.35 + c_i * 3.20, 1.16 + r_i * 2.04
        add_rect(s, x, y, 3.02, 1.90, WHITE, SKY, 2.2)
        add_img_fit(s, FC_DIR / f"{slug}.jpg", x + 0.14, y + 0.08, 2.74, 1.28)
        add_rect(s, x + 0.12, y + 1.40, 2.78, 0.42, SKY)
        add_txt(s, x + 0.14, y + 1.40, 2.74, 0.42, lbl, 16, WHITE, True, PP_ALIGN.CENTER)
    set_notes(s, 7)

    # SLIDE 9: MISSING LETTERS TEAM GAME (MIX OF SCHOOL + SPELLING BANK — ALL 30 IN HTML5!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Missing Letters Team Game! (All 30 Words!)", "Hour 2 · 12 min", PINK)
    sample10 = [MISSING_ITEMS[2], MISSING_ITEMS[4], MISSING_ITEMS[6], MISSING_ITEMS[7], MISSING_ITEMS[11],
                MISSING_ITEMS[12], MISSING_ITEMS[17], MISSING_ITEMS[20], MISSING_ITEMS[21], MISSING_ITEMS[27]]
    for i, (full, masked, _miss, img_name, _cat) in enumerate(sample10):
        c_i, r_i = i % 2, i // 2
        x, y = 0.35 + c_i * 6.45, 1.20 + r_i * 1.18
        add_rect(s, x, y, 6.18, 1.04, WHITE, PINK, 2.2)
        if img_name:
            add_img_fit(s, FC_DIR / img_name, x + 0.14, y + 0.08, 1.00, 0.88)
        else:
            add_rect(s, x + 0.16, y + 0.14, 0.96, 0.76, AMBER_LT, AMBER, 1.8)
            add_txt(s, x + 0.16, y + 0.14, 0.96, 0.76, "BANK", 16, AMBER, True, PP_ALIGN.CENTER)
        add_txt(s, x + 1.30, y + 0.14, 4.70, 0.76, f"{i+1}.   {masked}", 24, NAVY, True)
    set_notes(s, 8)

    # SLIDE 10: UNIT 1 LISTENING (TRACK 2 — BLANK SCENE + 6 NAMES + EMBEDDED TRACK 2 MP3!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Unit 1 Listening (Track 2): Listen & Match the Names!", "Hour 2 · 10 min", EMERALD)
    add_rect(s, 0.35, 1.14, 12.63, 0.62, EMERALD_LT, EMERALD, 2.2)
    add_txt(s, 0.55, 1.16, 12.23, 0.58, "6 NAMES TO LISTEN FOR:     Hugo   ·   Alice   ·   Bill   ·   Sam   ·   Sue   ·   Lucy", 19, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 1.88, 9.60, 5.26, WHITE, EMERALD, 2.6)
    add_img_fit(s, ASSETS / "track2_blank.jpg", 0.48, 1.98, 9.34, 5.06)
    # Right Track 2 audio box
    add_rect(s, 10.14, 1.88, 2.84, 5.26, NAVY, AMBER, 2.8)
    add_txt(s, 10.24, 2.02, 2.64, 1.10, "TRACK 2 AUDIO\nUnit 1, Page 7\nListen 2 times!", 17, WHITE, True, PP_ALIGN.CENTER)
    s.shapes.add_movie(str(ASSETS / "track2_classroom.mp3"), Inches(10.80), Inches(3.38), Inches(1.52), Inches(1.52), poster_frame_image=play_ico, mime_type="audio/mpeg")
    add_txt(s, 10.24, 5.16, 2.64, 1.80, "1. Read names\n2. Listen once\n3. Pause & point!\n(Next slide: Key)", 14.5, AMBER_LT, True, PP_ALIGN.CENTER)
    set_notes(s, 9)

    # SLIDE 11: TRACK 2 ANSWER KEY (OFFICIAL FILLED SCENE + 6 SENTENCES!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Track 2 Answer Key — Who Is Who in the Classroom?", "Hour 2 · 3 min", SKY)
    add_rect(s, 0.35, 1.18, 7.65, 5.95, WHITE, SKY, 2.6)
    add_img_fit(s, ASSETS / "track2_answers.jpg", 0.48, 1.32, 7.39, 5.67)
    add_rect(s, 8.20, 1.18, 4.78, 5.95, SKY_LT, SKY, 2.6)
    ans_list = [
        ("Hugo", "drawing on the board"), ("Alice", "playing on the computer"),
        ("Bill", "putting a book in the bookcase"), ("Sam", "learning English on a tablet"),
        ("Sue", "sitting at her desk"), ("Lucy", "standing by the window"),
    ]
    for i, (nm, act) in enumerate(ans_list):
        y = 1.34 + i * 0.94
        add_rect(s, 8.38, y, 4.42, 0.80, WHITE, SKY, 1.8)
        add_txt(s, 8.50, y + 0.04, 4.18, 0.72, f"{i+1}. {nm} — {act}", 14.5, NAVY)
    set_notes(s, 10)

    # SLIDE 12: PAIR GREETING SKIT — WATCH VIDEO CLIP (0:00-0:07) & PRACTISE!
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Pair Greeting Skit! Watch & Practise in Pairs (2)", "Hour 2 · 8 min", AMBER)
    add_rect(s, 0.35, 1.18, 6.55, 5.95, WHITE, AMBER, 2.8)
    add_txt(s, 0.55, 1.32, 6.15, 0.48, "Act Out This Greeting With Your Partner!", 18, AMBER, True, PP_ALIGN.CENTER)
    lines = [
        ("A:", '"Hi! / Hello!"', AMBER), ("B:", '"Hi! How are you?"', SKY),
        ("A:", '"I\'m fine, thanks! How about you?"', AMBER), ("B:", '"I\'m fine also!"', SKY),
    ]
    for i, (spk, txt, col) in enumerate(lines):
        y = 1.94 + i * 1.05
        add_rect(s, 0.55, y, 6.15, 0.88, AMBER_LT if col == AMBER else SKY_LT, col, 2.0)
        add_txt(s, 0.72, y + 0.08, 5.82, 0.72, f"{spk}   {txt}", 22, NAVY)
    add_rect(s, 0.55, 6.16, 6.15, 0.76, EMERALD_LT, EMERALD, 2.0)
    add_txt(s, 0.68, 6.20, 5.90, 0.68, 'Bonus: "How\'s the weather today?" -> "It\'s sunny and cold!"', 15, EMERALD, True, PP_ALIGN.CENTER)
    add_rect(s, 7.12, 1.18, 5.86, 5.95, NAVY, AMBER, 3.0)
    add_txt(s, 7.32, 1.34, 5.46, 0.62, "Watch the Greeting Clip! (0:00 - 0:07)\nPause right after \"I'm fine also!\"", 16, WHITE, True, PP_ALIGN.CENTER)
    s.shapes.add_movie(str(ASSETS / "thats_my_bag.mp4"), Inches(8.25), Inches(2.22), Inches(3.60), Inches(3.60), poster_frame_image=play_ico, mime_type="video/mp4")
    add_txt(s, 7.32, 6.16, 5.46, 0.70, "Roxy & Paulie Greeting Model\n(Offline MP4 embedded!)", 14, AMBER_LT, True, PP_ALIGN.CENTER)
    set_notes(s, 11)

    # SLIDE 13: SHOWTIME STAGE — 10 PAIRS PERFORM!
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Showtime! Come to the Front in Pairs (10 Pairs!)", "Hour 2 · 14 min", INDIGO)
    add_rect(s, 0.35, 1.18, 12.63, 2.86, WHITE, INDIGO, 2.8)
    add_txt(s, 0.60, 1.28, 12.13, 0.42, "GREETING SCRIPT (Read together loudly & wave!)", 15, INDIGO, True, PP_ALIGN.CENTER)
    add_txt(s, 0.60, 1.74, 5.95, 2.15, 'A:  "Hi! / Hello!"\n\nA:  "I\'m fine, thanks! How about you?"', 23, AMBER)
    add_txt(s, 6.75, 1.74, 5.95, 2.15, 'B:  "Hi! How are you?"\n\nB:  "I\'m fine also!"', 23, SKY)
    for i in range(10):
        c_i, r_i = i % 5, i // 5
        x, y = 0.35 + c_i * 2.56, 4.30 + r_i * 1.44
        col = INDIGO if i % 2 == 0 else EMERALD
        add_rect(s, x, y, 2.38, 1.24, INDIGO_LT if i % 2 == 0 else EMERALD_LT, col, 2.4)
        add_txt(s, x + 0.08, y + 0.18, 2.22, 0.88, f"Pair {i+1}\n* * *", 21, col, True, PP_ALIGN.CENTER)
    set_notes(s, 12)

    # SLIDE 14: GOODBYE SONG & WRAP-UP (EMBEDDED CUSTOM GOODBYE MP3!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Amazing Work, Class III C! Goodbye Song!", "Hour 2 · 5 min", RED)
    cards = [("Tidy Up!", "Clean your desk!", EMERALD), ("Great Job!", "Super spelling & listening!", AMBER), ("Next Class!", "Bring Fun Skills 1 book!", SKY)]
    for i, (t, sub, col) in enumerate(cards):
        x = 0.35 + i * 4.30
        add_rect(s, x, 1.24, 4.02, 1.65, col)
        add_txt(s, x + 0.15, 1.38, 3.72, 1.36, f"{t}\n{sub}", 21, WHITE, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 3.16, 12.63, 2.26, WHITE, INDIGO, 2.8)
    add_txt(s, 0.65, 3.34, 12.03, 1.90, '"1, 2, 3, let\'s go!\nGoodbye, goodbye... Hope to see you next time!"', 30, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.66, 12.63, 1.50, NAVY, RED, 2.8)
    add_txt(s, 0.65, 5.86, 8.80, 1.10, "GOODBYE CHANT SONG (Your Custom Audio — Press Play!)", 20, WHITE)
    s.shapes.add_movie(str(ASSETS / "goodbye_chant.mp3"), Inches(10.50), Inches(5.78), Inches(1.26), Inches(1.26), poster_frame_image=play_ico, mime_type="audio/mpeg")
    set_notes(s, 13)
