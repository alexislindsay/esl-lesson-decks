"""Build Android-Smartboard-safe 6-slide PowerPoint for Class III A Hour 2 (60 min · Fun Skills 1 Unit 3: Colourful Robot!)."""

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches

from robot_data import (
    AMBER, AMBER_LT, ASSETS, BASE_DIR, CREAM, DARK, EMERALD, EMERALD_LT,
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

    # SLIDE 1: HOUR 2 ENERGIZER — HEAD, SHOULDERS, KNEES AND TOES MP4!
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Hour 2: Move Your Body! (Head, Shoulders, Knees & Toes!)", "8 min · TPR Song!", INDIGO)
    add_rect(s, 0.35, 1.22, 12.63, 4.10, WHITE, INDIGO, 3.0)
    lyrics = (
        "HEAD, SHOULDERS, KNEES AND TOES — knees and toes!\n"
        "HEAD, SHOULDERS, KNEES AND TOES — knees and toes!\n"
        "And EYES and EARS and MOUTH and NOSE!\n"
        "HEAD, SHOULDERS, KNEES AND TOES — knees and toes!"
    )
    add_txt(s, 0.65, 1.38, 12.03, 3.78, lyrics, 29, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.54, 12.63, 1.60, NAVY, AMBER, 2.8)
    add_txt(s, 0.62, 5.72, 9.40, 1.24, "HEAD, SHOULDERS, KNEES & TOES!  (Super Simple Songs — TAP PLAY ICON ->)\nRound 1: SLOW -> Round 2: NORMAL -> Round 3: SUPER FAST!", 18.5, WHITE)
    s.shapes.add_movie(str(ASSETS / "head_shoulders.mp4"), Inches(10.65), Inches(5.64), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="video/mp4")
    set_notes(s, 0)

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
    set_notes(s, 1)

    # SLIDE 3: MEET THE COLOURFUL ROBOT — 6 BODY PARTS!
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Meet the Colourful Robot! (6 Unit 3 Body Parts)", "8 min · Vocab!", EMERALD)
    add_rect(s, 0.35, 1.18, 6.45, 5.95, WHITE, EMERALD, 3.0)
    add_img_fit(s, ASSETS / "robot_parts.jpg", 0.55, 1.32, 6.05, 5.65)
    part_cols = [SKY, AMBER, RED, AMBER, EMERALD, PURPLE]
    for i, (part, desc, _h) in enumerate(ROBOT_PARTS):
        y = 1.18 + i * 1.00
        c = part_cols[i]
        add_rect(s, 7.05, y, 5.93, 0.86, WHITE, c, 2.6)
        add_txt(s, 7.25, y + 0.06, 2.20, 0.74, part.upper(), 24, c, True, PP_ALIGN.LEFT)
        add_txt(s, 9.50, y + 0.06, 3.30, 0.74, f"({desc})", 20, NAVY, True, PP_ALIGN.RIGHT)
    set_notes(s, 2)

    # SLIDE 4: MODEL SENTENCES — "IT'S GOT A ___ ___!"
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Describe Your Robot: \"It's got...\"", "5 min · Model!", PINK)
    add_rect(s, 0.35, 1.24, 12.63, 1.55, SKY_LT, SKY, 2.8)
    add_txt(s, 0.60, 1.34, 12.13, 1.35, '1 THING:   "It\'s got a [COLOUR] head / body!"', 28, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 3.00, 12.63, 1.55, EMERALD_LT, EMERALD, 2.8)
    add_txt(s, 0.60, 3.10, 12.13, 1.35, '2 THINGS:   "It\'s got [COLOUR] arms / hands / legs / feet!"', 27, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 4.78, 12.63, 2.28, AMBER_LT, AMBER, 2.8)
    add_txt(s, 0.60, 4.92, 12.13, 2.00, "CHOOSE YOUR OWN COLOURS!\nred  ·  blue  ·  yellow  ·  green  ·  orange  ·  purple  ·  pink  ·  black", 24, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 3)

    # SLIDE 5: 30-MIN CALM CRAFT — DRAW, COLOUR & LABEL YOUR ROBOT!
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
    set_notes(s, 4)

    # SLIDE 6: SHOW & TELL + GOODBYE SONG MP3
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Awesome Robots, Class III A! Goodbye Song!", "5 min · Wrap-Up", RED)
    add_rect(s, 0.35, 1.24, 12.63, 3.85, EMERALD_LT, EMERALD, 3.0)
    add_txt(s, 0.65, 1.48, 12.03, 3.35, 'HOLD UP YOUR ROBOT!\n\n"This is my robot!\nIt\'s got a ________ head and ________ arms!"', 31, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.38, 12.63, 1.76, NAVY, RED, 2.8)
    add_txt(s, 0.65, 5.58, 9.40, 1.36, 'GOODBYE CHANT SONG (Your Custom Audio — TAP PLAY ICON ->)\n"1, 2, 3, let\'s go! Goodbye, goodbye... Hope to see you next time!"', 19, WHITE)
    s.shapes.add_movie(str(ASSETS / "goodbye_chant.mp3"), Inches(10.65), Inches(5.56), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="audio/mpeg")
    set_notes(s, 5)

    out = BASE_DIR / "Class_III_A_Hour2_Colourful_Robot.pptx"
    prs.save(str(out))
    print(f"Created {out.name} ({out.stat().st_size:,} B, {len(prs.slides)} slides)")


if __name__ == "__main__":
    build_pptx()
