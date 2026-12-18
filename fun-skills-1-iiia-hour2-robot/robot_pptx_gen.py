"""Build Android-Smartboard-safe 6-slide PowerPoint for Class III A Hour 2 (60 min · Fun Skills 1 Unit 3: Colourful Robot!)."""

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches

from robot_data import (
    AMBER, AMBER_LT, ASSETS, BASE_DIR, BODY_FC, CREAM, DARK, EMERALD, EMERALD_LT,
    INDIGO, INDIGO_LT, NAVY, PINK, PINK_LT, PURPLE, PURPLE_LT, RED, RED_LT,
    ROBOT_PARTS, SIMON_CARDS, SKY, SKY_LT, WHITE, add_bg, add_header,
    add_img_fit, add_rect, add_txt, set_notes,
)


def build_pptx():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    play_ico = str(ASSETS / "play_audio_icon.png")

    # SLIDE 1: HELLO SONG MP4 + PLAN
    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "Move Your Body! Songs, Flashcards & Colourful Robot!", "55 min · Fun Skills 1", INDIGO)
    for i, (t, m, c) in enumerate([("1. Hello, Doctor & Body Songs", "15 min", AMBER), ("2. 8 Body Parts Flashcards", "8 min", SKY), ("3. Simon Says & Robot", "12 min", EMERALD), ("4. Draw & Label Robot!", "25 min", PINK)]):
        ci, ri = i % 2, i // 2; x, y = 0.45 + ci * 6.32, 1.24 + ri * 2.10
        add_rect(s, x, y, 6.08, 1.90, WHITE, c, 3.0)
        add_txt(s, x + 0.20, y + 0.22, 5.68, 0.90, t, 23, NAVY, True, PP_ALIGN.CENTER)
        add_rect(s, x + 2.18, y + 1.22, 1.72, 0.48, c)
        add_txt(s, x + 2.18, y + 1.22, 1.72, 0.48, m, 15, WHITE, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.62, 12.63, 1.54, NAVY, AMBER, 2.8)
    add_txt(s, 0.62, 5.80, 9.40, 1.18, 'HELLO SONG!  (Super Simple Songs — TAP PLAY ->)\n"Hello! Hello! How are you?"', 19, WHITE)
    s.shapes.add_movie(str(ASSETS / "hello_song.mp4"), Inches(10.65), Inches(5.70), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="video/mp4")
    set_notes(s, 0)

    # SLIDE 2: SONG-HEAVY ENERGIZER — DOCTOR DOCTOR + HEAD SHOULDERS KNEES & TOES MP4s
    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "Body Songs! Doctor, Doctor & Head, Shoulders, Knees & Toes!", "10 min · Stand Up!", INDIGO)
    add_rect(s, 0.35, 1.35, 12.63, 2.55, NAVY, AMBER, 2.8)
    add_txt(s, 0.62, 1.65, 9.40, 1.95, "SONG 1: DOCTOR, DOCTOR!  (Super Simple Songs — TAP PLAY ->)\nStand up & act it out!", 21, WHITE)
    s.shapes.add_movie(str(ASSETS / "doctor_doctor.mp4"), Inches(10.65), Inches(1.92), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="video/mp4")
    add_rect(s, 0.35, 4.30, 12.63, 2.55, NAVY, INDIGO, 2.8)
    add_txt(s, 0.62, 4.60, 9.40, 1.95, "SONG 2: HEAD, SHOULDERS, KNEES & TOES!  (TAP PLAY ->)\nRound 1: SLOW -> Round 2: NORMAL -> Round 3: SUPER FAST!", 20, WHITE)
    s.shapes.add_movie(str(ASSETS / "head_shoulders.mp4"), Inches(10.65), Inches(4.88), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="video/mp4")
    set_notes(s, 1)

    # SLIDE 3: 8 BODY PARTS FLASHCARDS (CAMBRIDGE STARTERS!)
    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "Body Parts Flashcards! Say & Point!", "8 min · Vocab!", SKY)
    fc_cols = [SKY, PURPLE, AMBER, RED, EMERALD, INDIGO, PINK, AMBER]
    for i, (ico, lbl, _h) in enumerate(BODY_FC):
        ci, ri = i % 4, i // 4; x, y = 0.35 + ci * 3.22, 1.24 + ri * 2.85; c = fc_cols[i]
        add_rect(s, x, y, 3.00, 2.65, WHITE, c, 2.8)
        if ico.startswith("IMG_"):
            add_img_fit(s, ASSETS / "body_fc" / f"{ico[4:]}.jpg", x + 0.16, y + 0.10, 2.68, 1.78)
        else:
            add_txt(s, x + 0.10, y + 0.15, 2.80, 1.70, ico, 74, c, True, PP_ALIGN.CENTER)
        add_rect(s, x + 0.14, y + 1.98, 2.72, 0.52, c)
        add_txt(s, x + 0.14, y + 1.98, 2.72, 0.52, lbl.upper(), 17, WHITE, True, PP_ALIGN.CENTER)
    set_notes(s, 2)

    # SLIDE 2: SIMON SAYS! BODY PARTS GAME
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Game: SIMON SAYS! Listen Carefully!", "7 min · Active!", SKY)
    cols_map = [SKY, INDIGO, EMERALD, AMBER, PINK, PURPLE, RED, EMERALD]
    for i, (ico, word, cmd, _hex) in enumerate(SIMON_CARDS):
        ci, ri = i % 4, i // 4
        x, y = 0.35 + ci * 3.22, 1.24 + ri * 2.42
        c = cols_map[i]
        add_rect(s, x, y, 3.00, 2.22, WHITE, c, 2.8)
        add_txt(s, x + 0.10, y + 0.12, 2.80, 0.88, ico, 46, c, True, PP_ALIGN.CENTER)
        add_txt(s, x + 0.10, y + 1.04, 2.80, 0.50, word, 22, NAVY, True, PP_ALIGN.CENTER)
        add_txt(s, x + 0.10, y + 1.58, 2.80, 0.50, cmd, 13.5, DARK, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 6.18, 12.63, 0.92, PINK_LT, PINK, 2.6)
    add_txt(s, 0.55, 6.24, 12.23, 0.80, 'ONLY move if Teacher says "SIMON SAYS..."!  Freeze if NOT!', 21, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 3)

    # SLIDE 5A & 5B: LABEL THE COLOURFUL ROBOT (Blank Lines -> Answers!)
    slots_l = [("head", 1.85, SKY), ("arms", 3.45, RED), ("legs", 5.05, EMERALD)]
    slots_r = [("body", 2.75, AMBER), ("hands", 4.10, AMBER), ("feet", 5.55, PURPLE)]
    for revealed in (False, True):
        s = prs.slides.add_slide(blank); add_bg(s, CREAM)
        add_header(s, "Label the Colourful Robot!" + (" — ANSWERS" if revealed else " (Drag / Match Labels!)"), "8 min · 6 Parts", EMERALD)
        add_rect(s, 0.35, 1.15, 12.63, 5.10, WHITE, EMERALD, 3.0)
        add_img_fit(s, ASSETS / "robot_parts.jpg", 4.05, 1.25, 5.20, 4.90)
        for lbl, y, col in slots_l:
            add_rect(s, 0.65, y, 2.75, 0.68, EMERALD_LT if revealed else CREAM, EMERALD if revealed else col, 2.4)
            add_txt(s, 0.70, y + 0.04, 2.65, 0.60, lbl.upper() if revealed else "____________", 20, EMERALD if revealed else DARK, True, PP_ALIGN.CENTER)
            add_rect(s, 3.45, y + 0.32, 0.95, 0.05, col, rounded=False)
        for lbl, y, col in slots_r:
            add_rect(s, 8.95, y + 0.32, 0.95, 0.05, col, rounded=False)
            add_rect(s, 9.95, y, 2.75, 0.68, EMERALD_LT if revealed else CREAM, EMERALD if revealed else col, 2.4)
            add_txt(s, 10.00, y + 0.04, 2.65, 0.60, lbl.upper() if revealed else "____________", 20, EMERALD if revealed else DARK, True, PP_ALIGN.CENTER)
        add_rect(s, 0.35, 6.38, 12.63, 0.78, INDIGO_LT, INDIGO, 2.4)
        add_txt(s, 0.55, 6.44, 12.23, 0.66, "LABELS:   feet   ·   head   ·   hands   ·   body   ·   legs   ·   arms", 21, NAVY, True, PP_ALIGN.CENTER)
        set_notes(s, 4)

    # SLIDE 6: MODEL SENTENCES — "IT'S GOT A ___ ___!"
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Describe Your Robot: \"It's got...\"", "5 min · Model!", PINK)
    add_rect(s, 0.35, 1.24, 12.63, 1.55, SKY_LT, SKY, 2.8)
    add_txt(s, 0.60, 1.34, 12.13, 1.35, '1 THING:   "It\'s got a [COLOUR] head / body!"', 28, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 3.00, 12.63, 1.55, EMERALD_LT, EMERALD, 2.8)
    add_txt(s, 0.60, 3.10, 12.13, 1.35, '2 THINGS:   "It\'s got [COLOUR] arms / hands / legs / feet!"', 27, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 4.78, 12.63, 2.28, AMBER_LT, AMBER, 2.8)
    add_txt(s, 0.60, 4.92, 12.13, 2.00, "CHOOSE YOUR OWN COLOURS!\nred  ·  blue  ·  yellow  ·  green  ·  orange  ·  purple  ·  pink  ·  black", 24, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 5)

    # SLIDE 7: 30-MIN CALM CRAFT — DRAW, COLOUR & LABEL YOUR ROBOT!
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "30-Min Craft: Draw, Colour & Label YOUR Robot!", "30 min · Quiet Craft!", INDIGO)
    add_rect(s, 0.35, 1.18, 5.20, 5.94, INDIGO_LT, INDIGO, 2.8)
    add_txt(s, 0.55, 1.32, 4.80, 0.55, "3 EASY STEPS:", 22, INDIGO, True, PP_ALIGN.CENTER)
    add_txt(s, 0.55, 1.98, 4.80, 2.90, "1. DRAW a big robot on paper!\n\n2. COLOUR each part your favourite colours!\n\n3. LABEL all 6 body parts in English!", 20, NAVY, True, PP_ALIGN.LEFT)
    add_img_fit(s, ASSETS / "notebook_write.gif", 1.35, 5.05, 3.20, 1.90)
    add_rect(s, 5.75, 1.18, 7.23, 5.94, WHITE, EMERALD, 2.8)
    add_rect(s, 5.95, 1.34, 6.83, 0.56, EMERALD)
    add_txt(s, 5.95, 1.34, 6.83, 0.56, "WORD BANK — COPY THE SPELLING!", 19, WHITE, True, PP_ALIGN.CENTER)
    add_txt(s, 6.05, 2.08, 6.63, 2.30, "BODY PARTS (6):\nhead   ·   body   ·   arms\nhands   ·   legs   ·   feet", 26, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 6.05, 4.58, 6.63, 2.28, AMBER_LT, AMBER, 2.4)
    add_txt(s, 6.18, 4.68, 6.37, 2.08, "COLOURS:\nred  ·  blue  ·  yellow  ·  green\norange  ·  purple  ·  pink  ·  black", 23, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 6)

    # SLIDE 8: SHOW & TELL + GOODBYE SONG MP3
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Awesome Robots, Class III A! Goodbye Song!", "5 min · Wrap-Up", RED)
    add_rect(s, 0.35, 1.24, 12.63, 3.85, EMERALD_LT, EMERALD, 3.0)
    add_txt(s, 0.65, 1.48, 12.03, 3.35, 'HOLD UP YOUR ROBOT!\n\n"This is my robot!\nIt\'s got a ________ head and ________ arms!"', 31, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.38, 12.63, 1.76, NAVY, RED, 2.8)
    add_txt(s, 0.65, 5.58, 9.40, 1.36, 'GOODBYE CHANT SONG (Your Custom Audio — TAP PLAY ICON ->)\n"1, 2, 3, let\'s go! Goodbye, goodbye... Hope to see you next time!"', 19, WHITE)
    s.shapes.add_movie(str(ASSETS / "goodbye_chant.mp3"), Inches(10.65), Inches(5.56), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="audio/mpeg")
    set_notes(s, 7)

    out = BASE_DIR / "Class_III_A_Hour2_Colourful_Robot.pptx"
    prs.save(str(out))
    print(f"Created {out.name} ({out.stat().st_size:,} B, {len(prs.slides)} slides)")


if __name__ == "__main__":
    build_pptx()
