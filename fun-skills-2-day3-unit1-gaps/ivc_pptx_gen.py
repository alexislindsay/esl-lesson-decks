"""Build Android-Smartboard-safe 10-slide PowerPoint for Class IV C Day 3 (55 min, notebooks only!).
PPTX-first workflow -> LibreOffice exports the illustrated Backup PDF directly from this file!
"""

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches

from ivc_data import (
    ABC_LIST, AMBER, AMBER_LT, ASSETS, BASE_DIR, CREAM, DARK, EMERALD,
    EMERALD_LT, FC_DIR, INDIGO, INDIGO_LT, NAVY, PINK, PINK_LT, QA_PAIRS,
    RED, RED_LT, SKY, SKY_LT, SPELL_PART1, SPELL_PART2, VOCAB_CARDS, WHITE,
    add_bg, add_header, add_img_fit, add_rect, add_txt, set_notes,
)


def build_pptx():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    play_ico = str(ASSETS / "play_audio_icon.png")

    # SLIDE 1: 55-MIN SQUARE AGENDA + SUPER SIMPLE SONGS HELLO MP4
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Class IV C — Fun Skills 2 · Today's Plan", "Wed 16 Dec · 55 min", INDIGO)
    tiles = [
        ("1. Weather & Pair Hello", "5m", AMBER), ("2. Class Rule (3 Before Me)", "1m", PINK),
        ("3. 12 Classroom Cards", "7m", SKY), ("4. 1-Min Team Game (5 Rds)", "9m", INDIGO),
        ("5. ABC, Bags & Spelling", "19m", EMERALD), ("6. Q&A Challenge & Bye", "10m", RED),
    ]
    for i, (lbl, m, col) in enumerate(tiles):
        ci, ri = i % 3, i // 3
        x, y = 0.45 + ci * 4.22, 1.24 + ri * 2.12
        add_rect(s, x, y, 3.98, 1.92, WHITE, col, 2.8)
        add_txt(s, x + 0.16, y + 0.18, 3.66, 1.00, lbl, 19, NAVY, True, PP_ALIGN.CENTER)
        add_rect(s, x + 1.35, y + 1.28, 1.28, 0.44, col)
        add_txt(s, x + 1.35, y + 1.28, 1.28, 0.44, m, 14, WHITE, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.66, 12.63, 1.52, NAVY, AMBER, 2.8)
    add_txt(s, 0.62, 5.84, 8.80, 1.15, "HELLO SONG!  (Super Simple Songs — Press Play!)\n\"Hello! Hello! Can you clap your hands?\"", 19, WHITE)
    s.shapes.add_movie(str(ASSETS / "hello_song.mp4"), Inches(10.50), Inches(5.76), Inches(1.32), Inches(1.32), poster_frame_image=play_ico, mime_type="video/mp4")
    set_notes(s, 0)

    # SLIDE 2: DATE, WEATHER COMBOS & PAIR GREETING EXCHANGE
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "1. Date, Weather Combos & PAIR Hello!", "6 min · Work in Pairs!", AMBER)
    add_rect(s, 0.35, 1.16, 4.30, 0.94, WHITE, INDIGO, 2.4)
    add_txt(s, 0.48, 1.24, 4.04, 0.78, "Wednesday, 16 December", 21, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 4.82, 1.16, 8.16, 0.94, SKY_LT, SKY, 2.4)
    add_txt(s, 4.98, 1.20, 7.84, 0.86, "WEATHER:  Sunny & cold  |  Sunny & warm  |  Rainy & cold  |  Cloudy & cold\nClass check first -> Then turn to your DESK PARTNER!", 15, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 2.28, 6.18, 4.84, AMBER_LT, AMBER, 3.0)
    add_rect(s, 0.58, 2.46, 2.00, 0.54, AMBER)
    add_txt(s, 0.58, 2.46, 2.00, 0.54, "PARTNER A", 17, WHITE, True, PP_ALIGN.CENTER)
    add_img_fit(s, ASSETS / "talk_right.png", 2.75, 2.38, 1.95, 1.12)
    add_rect(s, 0.58, 3.74, 5.72, 1.40, WHITE, AMBER, 2.2)
    add_txt(s, 0.72, 3.82, 5.44, 1.24, '1. "Hi! Hello! How are you?"', 23, DARK)
    add_rect(s, 0.58, 5.36, 5.72, 1.50, WHITE, AMBER, 2.2)
    add_txt(s, 0.72, 5.44, 5.44, 1.34, '3. "Fine also!\nHow\'s the weather today?"', 22, DARK)
    add_rect(s, 6.80, 2.28, 6.18, 4.84, SKY_LT, SKY, 3.0)
    add_img_fit(s, ASSETS / "talk_left.png", 8.55, 2.38, 1.95, 1.12)
    add_rect(s, 10.75, 2.46, 2.00, 0.54, SKY)
    add_txt(s, 10.75, 2.46, 2.00, 0.54, "PARTNER B", 17, WHITE, True, PP_ALIGN.CENTER)
    add_rect(s, 7.03, 3.74, 5.72, 1.40, WHITE, SKY, 2.2)
    add_txt(s, 7.17, 3.82, 5.44, 1.24, '2. "Hi! Hello! I\'m fine, thanks!\nHow about you?"', 21, DARK)
    add_rect(s, 7.03, 5.36, 5.72, 1.50, WHITE, SKY, 2.2)
    add_txt(s, 7.17, 5.44, 5.44, 1.34, '4. "The weather today is\n________ and ________!"', 22, SKY)
    set_notes(s, 1)

    # SLIDE 3: YEAR 4 CLASSROOM RULE — READ FIRST, THEN ASK! ("3 BEFORE ME")
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Class IV C Rule: READ FIRST, THEN ASK! (3 Before Me)", "1 min · Habit", PINK)
    steps = [
        ("1. READ", "Read the directions &\ncheck Example #1 first!", INDIGO, INDIGO_LT),
        ("2. ASK PARTNER", 'Ask your desk partner\nquietly: "What do we do?"', AMBER, AMBER_LT),
        ("3. RAISE HAND", 'Still stuck? Stay seated!\n"Excuse me, I don\'t understand."', EMERALD, EMERALD_LT),
    ]
    for i, (t, body, col, lt) in enumerate(steps):
        x = 0.45 + i * 4.22
        add_rect(s, x, 1.30, 3.96, 3.72, lt, col, 3.2)
        add_rect(s, x + 0.48, 1.54, 3.00, 0.68, col)
        add_txt(s, x + 0.48, 1.54, 3.00, 0.68, t, 22, WHITE, True, PP_ALIGN.CENTER)
        add_txt(s, x + 0.20, 2.48, 3.56, 2.20, body, 20, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.45, 5.36, 5.95, 1.65, RED_LT, RED, 3.2)
    add_txt(s, 0.65, 5.48, 5.55, 1.40, "X   NO LINE AT TEACHER'S DESK!\nStay in your seat.", 22, RED, True, PP_ALIGN.CENTER)
    add_rect(s, 6.90, 5.36, 5.95, 1.65, EMERALD_LT, EMERALD, 3.2)
    add_txt(s, 7.10, 5.48, 5.55, 1.40, "YES!   SIT & RAISE YOUR HAND!\nTeacher comes to YOU!", 22, EMERALD, True, PP_ALIGN.CENTER)
    set_notes(s, 2)

    # SLIDE 4: 12 CLASSROOM FLASHCARDS (7 NEW UNIT 1 + 5 REVIEW + "NEXT TO"!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Classroom Flashcards! 7 NEW Words + 5 Review", "8 min · Repeat!", SKY)
    for i, (slug, lbl, is_new) in enumerate(VOCAB_CARDS):
        ci, ri = i % 4, i // 4
        x, y = 0.35 + ci * 3.20, 1.14 + ri * 1.78
        col = INDIGO if is_new else SKY
        add_rect(s, x, y, 3.02, 1.66, WHITE, col, 2.4)
        add_img_fit(s, FC_DIR / f"{slug}.jpg", x + 0.14, y + 0.06, 2.74, 1.10)
        tag = "NEW: " + lbl if is_new else lbl
        add_rect(s, x + 0.10, y + 1.20, 2.82, 0.38, col)
        add_txt(s, x + 0.12, y + 1.20, 2.78, 0.38, tag, 14.5, WHITE, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 6.56, 12.63, 0.64, EMERALD_LT, EMERALD, 2.4)
    add_txt(s, 0.55, 6.60, 12.23, 0.56, 'NEW PREPOSITION:   IN (inside)   |   ON (on top)   |   NEXT TO (beside!)  ->  "Put your pen NEXT TO your book!"', 16, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 3)

    # SLIDE 5: 1-MINUTE TEAM GRAMMAR GAME (5 ROUNDS, 2 TEAMS!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "1-Minute Team Grammar Game! (2 Teams · 5 Rounds)", "10 min · Team Game!", INDIGO)
    add_rect(s, 0.35, 1.20, 6.18, 2.72, EMERALD_LT, EMERALD, 3.0)
    add_txt(s, 0.55, 1.32, 5.78, 0.55, '1 THING:   "What\'s this?"', 23, EMERALD, True, PP_ALIGN.CENTER)
    add_txt(s, 0.55, 1.94, 5.78, 1.80, '->  "This is a computer."\n->  "It\'s an eraser."\n->  "It\'s a mouse / keyboard."', 22, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 6.80, 1.20, 6.18, 2.72, SKY_LT, SKY, 3.0)
    add_txt(s, 7.00, 1.32, 5.78, 0.55, '2+ THINGS:   "What are these?"', 23, SKY, True, PP_ALIGN.CENTER)
    add_txt(s, 7.00, 1.94, 5.78, 1.80, '->  "These are keyboards."\n->  "They\'re posters."\n->  "They\'re cupboards / crayons."', 22, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 4.16, 12.63, 2.95, WHITE, INDIGO, 2.8)
    add_txt(s, 0.60, 4.30, 12.13, 0.54, "RULES:  1:00 per round · Team 1 vs Team 2 · 5 Rounds · Count the pictures & build the sentence!", 17, INDIGO, True, PP_ALIGN.CENTER)
    add_txt(s, 0.60, 4.96, 12.13, 2.00, "STARTERS:   This is   |   These are   |   It's   |   They're\nARTICLES:   a   |   an (vowels!)   |   none (2+)\nOBJECTS:   computer(s), keyboard(s), mouse, bookcase(s), cupboard(s), poster(s), ruler(s), eraser(s), crayon(s), desk(s), chair(s)", 17.5, DARK, True, PP_ALIGN.CENTER)
    set_notes(s, 4)

    # SLIDE 6: QUICK ABC ALPHABET REVIEW (BEFORE LISTENING SPELLING!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Quick ABC Alphabet Check! (Ready for Spelling!)", "4 min · Say A-Z!", PINK)
    for i, (ltr, ph, is_v) in enumerate(ABC_LIST):
        ci, ri = i % 7, i // 7
        x, y = 0.35 + ci * 1.82, 1.18 + ri * 1.24
        col, lt = (PINK, PINK_LT) if is_v else (INDIGO, WHITE)
        add_rect(s, x, y, 1.70, 1.12, lt, col, 2.2)
        add_txt(s, x + 0.06, y + 0.06, 1.58, 0.62, f"{ltr}  {ltr.lower()}", 25, col, True, PP_ALIGN.CENTER)
        add_txt(s, x + 0.06, y + 0.68, 1.58, 0.36, ph, 13, DARK, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 6.24, 12.63, 0.96, AMBER_LT, AMBER, 2.8)
    add_txt(s, 0.55, 6.30, 12.23, 0.84, "TRICKY SPELLING LETTERS:    A (/eɪ/)  ·  E (/iː/)  ·  I (/aɪ/)  ·  U (/juː/)    |    G vs J    |    V vs W", 18, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 5)

    # SLIDE 7: TRACK 2 LISTENING — 4 SCHOOL BAGS (NOTEBOOKS ONLY!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Listening (Track 2): Match the 4 School Bags! (Notebooks!)", "9 min · Track 2", EMERALD)
    add_rect(s, 0.35, 1.16, 8.65, 5.96, WHITE, EMERALD, 2.6)
    add_img_fit(s, ASSETS / "p6_bags_numbered.png", 0.48, 1.28, 8.39, 5.72)
    add_img_fit(s, ASSETS / "notebook_write.gif", 9.05, 0.27, 1.05, 0.72)
    add_rect(s, 9.20, 1.16, 3.78, 5.96, NAVY, AMBER, 2.8)
    add_txt(s, 9.34, 1.28, 3.50, 1.75, "IN YOUR NOTEBOOK:\nWrite Bag Number + Name!\n\nBag 3 = Eva (Example)\nBag 1 = _____   Bag 2 = _____\nBag 4 = _____", 16, WHITE, True, PP_ALIGN.CENTER)
    s.shapes.add_movie(str(ASSETS / "track2_bags.mp3"), Inches(10.35), Inches(3.26), Inches(1.48), Inches(1.48), poster_frame_image=play_ico, mime_type="audio/mpeg")
    add_rect(s, 9.36, 5.04, 3.46, 1.88, AMBER_LT, AMBER, 2.0)
    add_txt(s, 9.44, 5.10, 3.30, 1.76, 'Need a replay? Ask:\n"Can you say that\nagain, please?"', 16.5, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 6)

    # SLIDE 8: UNIT 1 SPELLING & MISSING-LETTERS CHECK-UP (ALL 15 WORDS — COLLECT PAPER!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Unit 1 Spelling Check-Up! Write Your NAME on Paper!", "8 min · Collect!", AMBER)
    add_rect(s, 0.35, 1.14, 6.15, 5.36, INDIGO_LT, INDIGO, 2.6)
    add_rect(s, 0.55, 1.28, 5.75, 0.48, INDIGO)
    add_txt(s, 0.55, 1.28, 5.75, 0.48, "PART 1: Listen to Teacher & Write (7 Words)", 16, WHITE, True, PP_ALIGN.CENTER)
    for i, (num, _w) in enumerate(SPELL_PART1):
        y = 1.88 + i * 0.63
        add_rect(s, 0.55, y, 5.75, 0.54, WHITE, INDIGO, 1.8)
        add_txt(s, 0.72, y + 0.04, 5.40, 0.46, f"{num}   __________________________", 18, NAVY, True, PP_ALIGN.LEFT)
    add_rect(s, 6.83, 1.14, 6.15, 5.36, AMBER_LT, AMBER, 2.6)
    add_rect(s, 7.03, 1.28, 5.75, 0.48, AMBER)
    add_txt(s, 7.03, 1.28, 5.75, 0.48, "PART 2: Copy & Fill Missing Letters (8 Words)", 16, WHITE, True, PP_ALIGN.CENTER)
    for i, (num, clue, _w) in enumerate(SPELL_PART2):
        y = 1.86 + i * 0.56
        add_rect(s, 7.03, y, 5.75, 0.49, WHITE, AMBER, 1.8)
        add_txt(s, 7.20, y + 0.02, 5.40, 0.44, f"{num}    {clue}", 18, NAVY, True, PP_ALIGN.LEFT)
    add_rect(s, 0.35, 6.62, 12.63, 0.58, EMERALD_LT, EMERALD, 2.2)
    add_txt(s, 0.55, 6.65, 10.60, 0.52, "Write your NAME at the top of your paper -> Hand it in to your teacher when finished!", 17, NAVY, True, PP_ALIGN.CENTER)
    add_img_fit(s, ASSETS / "notebook_write.gif", 11.40, 6.42, 1.45, 0.92)
    set_notes(s, 7)

    # SLIDE 9: QUESTION -> ANSWER CONNECTION BOARD!
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Quick Question -> Answer Match! What Answer Fits?", "4 min · Q & A!", INDIGO)
    col_map = [EMERALD, SKY, PINK, AMBER]
    lt_map = [EMERALD_LT, SKY_LT, PINK_LT, AMBER_LT]
    for i, (_qid, q, a, hint, _hc, _hlt) in enumerate(QA_PAIRS):
        y = 1.18 + i * 1.26
        c, lt = col_map[i], lt_map[i]
        add_rect(s, 0.35, y, 5.20, 1.10, lt, c, 2.6)
        add_txt(s, 0.55, y + 0.08, 4.80, 0.94, q, 22, NAVY, True, PP_ALIGN.CENTER)
        add_txt(s, 5.62, y + 0.14, 0.85, 0.80, "->", 28, c, True, PP_ALIGN.CENTER)
        add_rect(s, 6.52, y, 6.46, 1.10, WHITE, c, 2.6)
        add_txt(s, 6.72, y + 0.04, 6.06, 0.62, a, 20, c, True, PP_ALIGN.CENTER)
        add_txt(s, 6.72, y + 0.66, 6.06, 0.38, hint, 13, DARK, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 6.28, 12.63, 0.86, AMBER_LT, AMBER, 2.8)
    add_txt(s, 0.55, 6.32, 12.23, 0.78, 'DIDN\'T HEAR THE QUESTION?   Say:   "Can you say that again, please?"', 20, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 8)

    # SLIDE 10: PAIR Q&A DESK CHALLENGE (ALL 4 QUESTIONS ON BOARD!)
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Pair Q&A Challenge! Ask 1 -> 2 -> 3 -> 4 in Pairs!", "4 min · Take Turns!", SKY)
    add_rect(s, 0.35, 1.14, 12.63, 0.62, INDIGO_LT, INDIGO, 2.2)
    add_txt(s, 0.55, 1.18, 12.23, 0.54, "PARTNER A asks 1-4  ->  PARTNER B answers  ->  SWAP! (Then B asks 1-4!)", 18, NAVY, True, PP_ALIGN.CENTER)
    prompts = [
        ("1. Point to 1 thing", 'A: "What\'s this?"', 'B: "It\'s a / an ________!"', EMERALD, EMERALD_LT),
        ("2. Point to 2+ things", 'A: "What are these?"', 'B: "They\'re ________s!"', SKY, SKY_LT),
        ("3. Count on desk", 'A: "How many ____s?"', 'B: "There are ___ ____s!"', PINK, PINK_LT),
        ("4. Look in bag", 'A: "What\'s in your bag?"', 'B: "I\'ve got a / an ____!"', AMBER, AMBER_LT),
    ]
    for i, (tag, q, a, col, lt) in enumerate(prompts):
        ci, ri = i % 2, i // 2
        x, y = 0.35 + ci * 6.45, 1.92 + ri * 2.18
        add_rect(s, x, y, 6.18, 2.02, lt, col, 2.8)
        add_rect(s, x + 0.18, y + 0.14, 2.75, 0.42, col)
        add_txt(s, x + 0.18, y + 0.14, 2.75, 0.42, tag, 14, WHITE, True, PP_ALIGN.CENTER)
        add_txt(s, x + 0.22, y + 0.62, 5.74, 0.54, q, 22, NAVY, True, PP_ALIGN.LEFT)
        add_rect(s, x + 0.20, y + 1.22, 5.78, 0.64, WHITE, col, 2.0)
        add_txt(s, x + 0.32, y + 1.26, 5.54, 0.56, a, 20, col, True, PP_ALIGN.LEFT)
    add_rect(s, 0.35, 6.32, 12.63, 0.84, AMBER_LT, AMBER, 2.6)
    add_txt(s, 0.55, 6.36, 12.23, 0.76, 'Didn\'t hear? Say:   "Can you say that again, please?"', 20, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 9)

    # SLIDE 11: GOODBYE SONG & WRAP-UP
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Amazing Work, Class IV C! Goodbye Song!", "2 min · Wrap-Up", RED)
    cards = [("Tidy Up!", "Clean your desk!", EMERALD), ("Great Job!", "Super Q&A & listening!", AMBER), ("Friday!", "Bring Fun Skills 2 book!", SKY)]
    for i, (t, sub, col) in enumerate(cards):
        x = 0.35 + i * 4.30
        add_rect(s, x, 1.24, 4.02, 1.65, col)
        add_txt(s, x + 0.15, 1.38, 3.72, 1.36, f"{t}\n{sub}", 21, WHITE, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 3.16, 12.63, 2.26, WHITE, INDIGO, 2.8)
    add_txt(s, 0.65, 3.34, 12.03, 1.90, '"1, 2, 3, let\'s go!\nGoodbye, goodbye... Hope to see you next time!"', 30, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.66, 12.63, 1.50, NAVY, RED, 2.8)
    add_txt(s, 0.65, 5.86, 8.80, 1.10, "GOODBYE CHANT SONG (Your Custom Audio — Press Play!)", 20, WHITE)
    s.shapes.add_movie(str(ASSETS / "goodbye_chant.mp3"), Inches(10.50), Inches(5.78), Inches(1.26), Inches(1.26), poster_frame_image=play_ico, mime_type="audio/mpeg")
    set_notes(s, 10)

    out = BASE_DIR / "Class_IV_C_Day3_Unit1_Gaps_Listening.pptx"
    prs.save(str(out))
    print(f"Created {out.name} ({out.stat().st_size:,} B, {len(prs.slides)} slides)")


if __name__ == "__main__":
    build_pptx()
