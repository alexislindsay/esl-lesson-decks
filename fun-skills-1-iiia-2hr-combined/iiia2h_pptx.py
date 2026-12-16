"""Build Android-Smartboard-safe unified 2-Hour PowerPoint for Class III A (11 core sections + progressive Missing Letters)."""

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches

from iiia2h_data import (
    AMBER, AMBER_LT, ASSETS, BASE_DIR, CREAM, DARK, EMERALD, EMERALD_LT,
    INDIGO, INDIGO_LT, MISSING_WORDS, NAVY, PINK, PINK_LT, PURPLE, RED,
    RED_LT, ROBOT_PARTS, SIMON_CARDS, SKY, SKY_LT, WHITE, add_bg, add_header,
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

    # 1. PLAN + HELLO MP4
    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "Class III A — 2-Hour Plan! (08:00 - 10:00)", "Thu 17 Dec · 2 Hrs", INDIGO)
    tiles = [
        ("1. Weather & Solo Spelling", "25 min", AMBER), ("2. Track 2 & Secret Message", "28 min", EMERALD),
        ("3. Body Song & Simon Says", "15 min", SKY), ("4. Colourful Robot Craft!", "45 min", PINK),
    ]
    for i, (lbl, m, col) in enumerate(tiles):
        ci, ri = i % 2, i // 2
        x, y = 0.45 + ci * 6.32, 1.24 + ri * 2.10
        add_rect(s, x, y, 6.08, 1.90, WHITE, col, 3.0)
        add_txt(s, x + 0.20, y + 0.22, 5.68, 0.90, lbl, 24, NAVY, True, PP_ALIGN.CENTER)
        add_rect(s, x + 2.18, y + 1.22, 1.72, 0.48, col)
        add_txt(s, x + 2.18, y + 1.22, 1.72, 0.48, m, 15, WHITE, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.62, 12.63, 1.54, NAVY, AMBER, 2.8)
    add_txt(s, 0.62, 5.80, 9.40, 1.18, 'HELLO SONG!  (Super Simple Songs — TAP PLAY ICON ->)\n"Hello! Hello! Can you clap your hands?"', 19, WHITE)
    s.shapes.add_movie(str(ASSETS / "hello_song.mp4"), Inches(10.65), Inches(5.70), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="video/mp4")
    set_notes(s, 0)

    # 2. DATE, WEATHER & CLASS HELLO
    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "1. Date, Weather & Class Hello!", "6 min · Call & Response", AMBER)
    add_rect(s, 0.35, 1.16, 4.30, 0.94, WHITE, INDIGO, 2.4)
    add_txt(s, 0.48, 1.24, 4.04, 0.78, "Thursday, 17 December", 21, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 4.82, 1.16, 8.16, 0.94, SKY_LT, SKY, 2.4)
    add_txt(s, 4.98, 1.20, 7.84, 0.86, 'WEATHER:  Sunny & cold  |  Sunny & warm  |  Rainy & cold  |  Cloudy & cold\n"Today is ________ and ________!"', 15.5, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 2.28, 6.18, 4.84, AMBER_LT, AMBER, 3.0)
    add_txt(s, 0.58, 2.46, 5.72, 0.54, "LEFT HALF", 19, AMBER, True, PP_ALIGN.CENTER)
    add_txt(s, 0.72, 3.40, 5.44, 3.30, '1. "Hi! Hello! How are you?"\n\n3. "Fine also! How\'s the weather today?"', 23, DARK, True, PP_ALIGN.CENTER)
    add_rect(s, 6.80, 2.28, 6.18, 4.84, SKY_LT, SKY, 3.0)
    add_txt(s, 7.03, 2.46, 5.72, 0.54, "RIGHT HALF", 19, SKY, True, PP_ALIGN.CENTER)
    add_txt(s, 7.17, 3.40, 5.44, 3.30, '2. "Hi! Hello! I\'m fine, thanks! How about you?"\n\n4. "The weather today is ____ and ____!"', 22, DARK, True, PP_ALIGN.CENTER)
    set_notes(s, 1)

    # 3. SOLO MISSING LETTERS (10 CORE WORDS AS PROGRESSIVE QUESTION -> ANSWER REVEALS!)
    for idx, (word, gaps, ico) in enumerate(MISSING_WORDS[:12], 1):
        masked = "  ".join("_" if i in gaps else ch for i, ch in enumerate(word))
        spaced = "  ".join(word)
        for is_ans in (False, True):
            s = prs.slides.add_slide(blank); add_bg(s, CREAM)
            ac = EMERALD if is_ans else SKY
            add_header(s, "Solo Challenge: Missing Letters! (30-45s)", f"Word {idx}/12 · {'ANSWER' if is_ans else 'Write!'}", ac)
            add_rect(s, 0.55, 1.28, 12.23, 5.00, EMERALD_LT if is_ans else WHITE, ac, 3.4)
            if not is_ans:
                add_img_fit(s, nb_gif, 0.80, 1.48, 2.30, 1.75)
            if ico == "RASPBERRY":
                add_img_fit(s, rasp_img, 5.72, 1.55, 1.90, 1.90)
            else:
                add_txt(s, 0.75, 1.48, 11.83, 1.90, ico, 82, NAVY, True, PP_ALIGN.CENTER)
            add_txt(s, 0.75, 3.65, 11.83, 1.70, f"{spaced}  ✅" if is_ans else masked, 52, EMERALD if is_ans else NAVY, True, PP_ALIGN.CENTER)
            set_notes(s, 2)

    # 4. TRACK 2 GAP-FILL + ANSWER KEY
    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "Listening (Track 2): Listen & Write 1-6 in Your Notebook!", "15 min · Gap-Fill!", EMERALD)
    add_rect(s, 0.35, 1.14, 12.63, 0.64, AMBER_LT, AMBER, 2.4)
    add_txt(s, 0.55, 1.18, 12.23, 0.56, "WORD BANK:   Hugo  ·  Alice  ·  Bill  ·  Sam  ·  Sue  ·  Lucy", 20, NAVY, True, PP_ALIGN.CENTER)
    for i, ln in enumerate([
        "1.  __________ is drawing on the board.", "2.  __________ is playing on the computer.",
        "3.  __________ is putting a book in the bookcase.", "4.  __________ is learning English on a tablet.",
        "5.  __________ is sitting at her desk.", "6.  __________ is standing in front of the window.",
    ]):
        y = 1.92 + i * 0.86
        add_rect(s, 0.35, y, 10.65, 0.74, WHITE, EMERALD, 2.0)
        add_txt(s, 0.58, y + 0.04, 10.20, 0.66, ln, 21, NAVY, True, PP_ALIGN.LEFT)
    add_rect(s, 11.18, 1.92, 1.80, 5.04, NAVY, AMBER, 2.6)
    add_img_fit(s, nb_gif, 11.24, 2.02, 1.68, 1.28)
    s.shapes.add_movie(str(ASSETS / "track2_classroom.mp3"), Inches(11.38), Inches(3.85), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="audio/mpeg")
    set_notes(s, 3)

    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "Track 2 Answer Key — Who Is Who?", "3 min · Check!", SKY)
    add_rect(s, 0.35, 1.16, 8.20, 5.98, WHITE, SKY, 2.6)
    add_img_fit(s, ASSETS / "track2_answers.jpg", 0.48, 1.28, 7.94, 5.74)
    add_rect(s, 8.72, 1.16, 4.26, 5.98, SKY_LT, SKY, 2.6)
    add_txt(s, 8.92, 1.38, 3.86, 5.54, "1. Hugo — board\n2. Alice — computer\n3. Bill — bookcase\n4. Sam — tablet\n5. Sue — desk\n6. Lucy — window", 21, NAVY, True, PP_ALIGN.LEFT)
    set_notes(s, 4)

    # 5. SECRET MESSAGE (BLANK -> REVEAL) + I LIKE / I DON'T LIKE
    for is_ans in (False, True):
        s = prs.slides.add_slide(blank); add_bg(s, CREAM)
        add_header(s, "Secret Message + Your Turn (I like / I don't like)", "REVEALED!" if is_ans else "10 min · Spelling!", EMERALD if is_ans else INDIGO)
        add_rect(s, 0.35, 1.22, 12.63, 2.15, EMERALD_LT, EMERALD, 2.8)
        add_txt(s, 0.55, 1.38, 12.23, 1.80, "I  LIKE  ICE  CREAM !  🍦" if is_ans else "_   _ _ _ _   _ _ _   _ _ _ _ _ !", 40, EMERALD if is_ans else NAVY, True, PP_ALIGN.CENTER)
        add_rect(s, 0.35, 3.56, 12.63, 2.15, PINK_LT, PINK, 2.8)
        add_txt(s, 0.55, 3.72, 12.23, 1.80, "I  DON'T  LIKE  PEAS !  🫛" if is_ans else "_   _ _ _ ' _   _ _ _ _   _ _ _ _ !", 40, PINK if is_ans else NAVY, True, PP_ALIGN.CENTER)
        add_rect(s, 0.35, 5.92, 12.63, 1.20, AMBER_LT, AMBER, 2.4)
        add_txt(s, 0.55, 5.98, 12.23, 1.08, "YOUR TURN:  😊 I like _________.   |   🙅 I don't like _________.", 22, NAVY, True, PP_ALIGN.CENTER)
        set_notes(s, 5)

    # 6. HOUR 2: DOCTOR DOCTOR + HEAD SHOULDERS MP4s -> SIMON SAYS -> ROBOT -> 30-MIN CRAFT -> GOODBYE
    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "Hour 2 Energizer: Doctor Doctor & Head, Shoulders!", "10 min · Stand Up!", INDIGO)
    add_rect(s, 0.35, 1.35, 12.63, 2.55, NAVY, AMBER, 2.8)
    add_txt(s, 0.62, 1.65, 9.40, 1.95, "SONG 1: DOCTOR, DOCTOR!  (Super Simple Songs — TAP PLAY ->)\nStand up & act it out!", 21, WHITE)
    s.shapes.add_movie(str(ASSETS / "doctor_doctor.mp4"), Inches(10.65), Inches(1.92), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="video/mp4")
    add_rect(s, 0.35, 4.30, 12.63, 2.55, NAVY, INDIGO, 2.8)
    add_txt(s, 0.62, 4.60, 9.40, 1.95, "SONG 2: HEAD, SHOULDERS, KNEES & TOES!  (TAP PLAY ->)\nRound 1: SLOW -> Round 2: NORMAL -> Round 3: SUPER FAST!", 20, WHITE)
    s.shapes.add_movie(str(ASSETS / "head_shoulders.mp4"), Inches(10.65), Inches(4.88), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="video/mp4")
    set_notes(s, 6)

    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "Game: SIMON SAYS! Body Parts", "7 min · Active!", SKY)
    for i, (ico, w, cmd, _h) in enumerate(SIMON_CARDS):
        ci, ri = i % 4, i // 4
        x, y = 0.35 + ci * 3.22, 1.24 + ri * 2.65
        add_rect(s, x, y, 3.00, 2.42, WHITE, INDIGO, 2.6)
        add_txt(s, x + 0.10, y + 0.12, 2.80, 0.90, ico, 46, INDIGO, True, PP_ALIGN.CENTER)
        add_txt(s, x + 0.10, y + 1.08, 2.80, 0.55, w, 22, NAVY, True, PP_ALIGN.CENTER)
        add_txt(s, x + 0.10, y + 1.68, 2.80, 0.55, cmd, 14, DARK, True, PP_ALIGN.CENTER)
    set_notes(s, 7)

    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "Meet the Colourful Robot! (6 Unit 3 Body Parts)", "8 min · Vocab!", EMERALD)
    add_rect(s, 0.35, 1.18, 6.45, 5.95, WHITE, EMERALD, 3.0)
    add_img_fit(s, ASSETS / "robot_parts.jpg", 0.55, 1.32, 6.05, 5.65)
    for i, (p, d, _h) in enumerate(ROBOT_PARTS):
        y = 1.18 + i * 1.00
        add_rect(s, 7.05, y, 5.93, 0.86, WHITE, INDIGO, 2.4)
        add_txt(s, 7.25, y + 0.06, 5.53, 0.74, f"{p.upper()}   ({d})", 22, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 8)

    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "30-Min Craft: Draw, Colour & Label YOUR Robot!", "33 min · Quiet Craft!", PINK)
    add_rect(s, 0.35, 1.18, 5.20, 5.94, INDIGO_LT, INDIGO, 2.8)
    add_txt(s, 0.55, 1.38, 4.80, 3.30, "1. DRAW a big robot!\n\n2. COLOUR every part ANY colour!\n\n3. LABEL all 6 body parts!", 21, NAVY, True, PP_ALIGN.LEFT)
    add_img_fit(s, nb_gif, 1.35, 5.00, 3.20, 1.95)
    add_rect(s, 5.75, 1.18, 7.23, 5.94, WHITE, EMERALD, 2.8)
    add_txt(s, 6.00, 1.45, 6.73, 2.60, "BODY PARTS (6):\nhead  ·  body  ·  arms\nhands  ·  legs  ·  feet", 27, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 6.00, 4.45, 6.73, 2.40, AMBER_LT, AMBER, 2.4)
    add_txt(s, 6.15, 4.55, 6.43, 2.20, "COLOURS:\nred · blue · yellow · green\norange · purple · pink · black", 23, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 9)

    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "Awesome Work, Class III A! Goodbye Song!", "5 min · Wrap-Up", RED)
    add_rect(s, 0.35, 1.24, 12.63, 3.85, EMERALD_LT, EMERALD, 3.0)
    add_txt(s, 0.65, 1.48, 12.03, 3.35, 'HOLD UP YOUR ROBOT! 🤖\n"It\'s got a ________ head and ________ arms!"', 32, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.38, 12.63, 1.76, NAVY, RED, 2.8)
    add_txt(s, 0.65, 5.58, 9.40, 1.36, 'GOODBYE CHANT SONG (Your Custom Audio — TAP PLAY ->)', 20, WHITE)
    s.shapes.add_movie(str(ASSETS / "goodbye_chant.mp3"), Inches(10.65), Inches(5.56), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="audio/mpeg")
    set_notes(s, 10)

    out = BASE_DIR / "Class_III_A_2Hr_Combined_Spelling_Track2_Robot.pptx"
    prs.save(str(out))
    print(f"Created {out.name} ({out.stat().st_size:,} B, {len(prs.slides)} slides)")


if __name__ == "__main__":
    build_pptx()
