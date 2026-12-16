"""Build Android-Smartboard-safe 13-slide progressive PowerPoint for Year 2 (II A, II C, II B — Sammy the Rainbow Snowman!)."""

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches

from snow_data import (
    AMBER, AMBER_LT, ASSETS, BASE_DIR, CREAM, DARK, EMERALD, EMERALD_LT,
    INDIGO, INDIGO_LT, NAVY, ORANGE, PINK, PINK_LT, PURPLE, PURPLE_LT, RED,
    RED_LT, SKY, SKY_LT, SNOW_CARDS, STORY_PAGES, WHITE, YELLOW, add_bg,
    add_header, add_img_fit, add_rect, add_txt, set_notes,
)


def build_pptx():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    play_ico = str(ASSETS / "play_audio_icon.png")

    # SLIDE 1: PLAN + SUPER SIMPLE SONGS HELLO MP4
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Year 2 English — Sammy the Rainbow Snowman!", "II A · II C · II B", INDIGO)
    tiles = [
        ("1. Hello & Body Song", "12 min", AMBER), ("2. 12 Picture Cards", "10 min", SKY),
        ("3. Rainbow Snowman Story", "12 min", PINK), ("4. Touch a Colour & Draw!", "30 min", EMERALD),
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

    # SLIDE 2: YEAR 2 RULE + DOCTOR DOCTOR + HEAD, SHOULDERS, KNEES & TOES MP4s
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Rule: STOP! LOOK! THINK! + Body Songs!", "10 min · Stand Up!", PINK)
    add_rect(s, 0.35, 1.20, 12.63, 1.05, PINK_LT, PINK, 2.8)
    add_txt(s, 0.55, 1.24, 12.23, 0.96, "🛑  1. STOP!     👀  2. LOOK!     🤔  3. THINK!     🙋  RAISE YOUR HAND!", 23, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 2.52, 12.63, 2.10, NAVY, AMBER, 2.8)
    add_txt(s, 0.62, 2.75, 9.40, 1.60, "SONG 1: DOCTOR, DOCTOR!  (Super Simple Songs — TAP PLAY ->)\nStand up & act it out!", 20, WHITE)
    s.shapes.add_movie(str(ASSETS / "doctor_doctor.mp4"), Inches(10.65), Inches(2.86), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="video/mp4")
    add_rect(s, 0.35, 4.92, 12.63, 2.10, NAVY, INDIGO, 2.8)
    add_txt(s, 0.62, 5.15, 9.40, 1.60, "SONG 2: HEAD, SHOULDERS, KNEES & TOES!  (TAP PLAY ->)\nStand up & follow along!", 20, WHITE)
    s.shapes.add_movie(str(ASSETS / "head_shoulders.mp4"), Inches(10.65), Inches(5.26), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="video/mp4")
    set_notes(s, 1)

    # SLIDE 3: 12 PICTURE FLASHCARDS (6 COLOURS + 6 SNOWMAN WORDS)
    img_map = {
        "IMG_HAT": ASSETS / "fc_hat.jpg", "IMG_NOSE": ASSETS / "fc_nose.jpg",
        "IMG_MITTENS": ASSETS / "fc_mittens.jpg", "IMG_BUTTONS": ASSETS / "fc_buttons.jpg",
        "IMG_WHITE": ASSETS / "sammy_white.jpg", "IMG_RAINBOW": ASSETS / "sammy_rainbow.jpg",
    }
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Picture Words: 6 Colours + 6 Snowman Words!", "10 min · Repeat!", SKY)
    c_map = [RED, SKY, YELLOW, EMERALD, ORANGE, PURPLE, SKY, RED, SKY, ORANGE, EMERALD, PURPLE]
    for i, (ico, lbl, _h) in enumerate(SNOW_CARDS):
        ci, ri = i % 4, i // 4
        x, y = 0.35 + ci * 3.22, 1.18 + ri * 1.98
        c = c_map[i]
        add_rect(s, x, y, 3.00, 1.82, WHITE, c, 2.6)
        if ico in img_map:
            add_img_fit(s, img_map[ico], x + 0.15, y + 0.08, 2.70, 1.08)
        else:
            add_txt(s, x + 0.10, y + 0.08, 2.80, 1.05, ico, 48, c, True, PP_ALIGN.CENTER)
        add_rect(s, x + 0.14, y + 1.24, 2.72, 0.46, c)
        add_txt(s, x + 0.14, y + 1.24, 2.72, 0.46, lbl.upper(), 18, WHITE, True, PP_ALIGN.CENTER)
    set_notes(s, 2)

    # SLIDES 4-10: 7-PAGE INTERACTIVE SHOUT-OUT STORY ("SAMMY THE RAINBOW SNOWMAN!")
    st_cols = [INDIGO, RED, SKY, ORANGE, EMERALD, PURPLE, PINK]
    for idx, (pt, shout, _hx, ico, line) in enumerate(STORY_PAGES):
        s = prs.slides.add_slide(blank)
        add_bg(s, CREAM)
        c = st_cols[idx]
        add_header(s, f"Story: {pt}", f"Page {idx+1} / 7", c)
        add_rect(s, 0.35, 1.20, 6.30, 4.45, WHITE, c, 3.2)
        if ico in img_map:
            add_img_fit(s, img_map[ico], 0.50, 1.32, 6.00, 4.20)
        else:
            add_txt(s, 0.55, 1.65, 5.90, 3.55, ico, 130, c, True, PP_ALIGN.CENTER)
        add_rect(s, 6.88, 1.20, 6.10, 4.45, c)
        add_txt(s, 7.05, 1.45, 5.76, 1.10, "EVERYONE SHOUT:", 22, WHITE, True, PP_ALIGN.CENTER)
        add_txt(s, 7.05, 2.65, 5.76, 2.50, shout, 54, WHITE, True, PP_ALIGN.CENTER)
        add_rect(s, 0.35, 5.88, 12.63, 1.24, WHITE, c, 2.8)
        add_txt(s, 0.58, 5.94, 12.17, 1.12, line, 23, NAVY, True, PP_ALIGN.CENTER)
        set_notes(s, 3)

    # SLIDE 11: ACTIVE GAME — TOUCH A COLOUR!
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Game: TOUCH A COLOUR! (And Freeze!)", "8 min · Active!", AMBER)
    g_cols = [("RED!", RED), ("BLUE!", SKY), ("YELLOW!", YELLOW), ("GREEN!", EMERALD), ("ORANGE!", ORANGE), ("PURPLE!", PURPLE)]
    for i, (lbl, c) in enumerate(g_cols):
        ci, ri = i % 3, i // 3
        x, y = 0.45 + ci * 4.22, 1.28 + ri * 2.55
        add_rect(s, x, y, 3.96, 2.30, c)
        add_txt(s, x + 0.15, y + 0.30, 3.66, 1.70, f"TOUCH\n{lbl}", 34, WHITE, True, PP_ALIGN.CENTER)
    add_rect(s, 0.45, 6.42, 12.43, 0.76, AMBER_LT, AMBER, 2.4)
    add_txt(s, 0.65, 6.46, 12.03, 0.68, "Teacher calls a colour -> Touch something of that colour & FREEZE!", 20, NAVY, True, PP_ALIGN.CENTER)
    set_notes(s, 4)

    # SLIDE 12: 25-MIN CALM DRAWING CRAFT — DRAW YOUR RAINBOW SNOWMAN!
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Craft: Draw & Colour YOUR Rainbow Snowman!", "25 min · Quiet Craft!", EMERALD)
    add_rect(s, 0.35, 1.18, 5.55, 5.95, WHITE, EMERALD, 2.8)
    add_img_fit(s, ASSETS / "sammy_rainbow.jpg", 0.55, 1.32, 5.15, 5.65)
    add_rect(s, 6.12, 1.18, 6.86, 5.95, EMERALD_LT, EMERALD, 2.8)
    add_txt(s, 6.32, 1.30, 6.46, 0.55, "PICK ANY COLOURS YOU LIKE!", 22, EMERALD, True, PP_ALIGN.CENTER)
    add_txt(s, 6.36, 1.98, 6.38, 2.85, "1. Draw a SNOWMAN! ⛄\n2. Draw a HAT & SCARF! 🧶🧣\n3. Draw a CARROT NOSE! 🥕\n4. Draw MITTENS & BUTTONS! 🧤🔘", 22, NAVY, True, PP_ALIGN.LEFT)
    add_img_fit(s, ASSETS / "notebook_write.gif", 7.90, 4.98, 3.20, 1.95)
    set_notes(s, 5)

    # SLIDE 13: CALM CRAFT PART 2 — DRAW YOURSELF IN WINTER CLOTHES!
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Bonus Craft: Draw YOURSELF in Winter Clothes!", "15 min · Self-Portrait!", PINK)
    add_rect(s, 0.35, 1.18, 6.45, 5.95, PINK_LT, PINK, 2.8)
    add_txt(s, 0.55, 1.32, 6.05, 0.60, "DRAW YOURSELF!", 26, PINK, True, PP_ALIGN.CENTER)
    add_txt(s, 0.65, 2.08, 5.85, 3.60, "1. Draw YOUR face, hair & nose! 😊\n2. Draw a colourful HAT & SCARF! 🧶🧣\n3. Draw MITTENS & BUTTONS! 🧤🔘\n4. Colour with YOUR favourite colours! 🌈", 22, NAVY, True, PP_ALIGN.LEFT)
    add_rect(s, 7.02, 1.18, 5.96, 5.95, WHITE, INDIGO, 2.8)
    add_img_fit(s, ASSETS / "fc_hat.jpg", 7.25, 1.38, 2.55, 2.15)
    add_img_fit(s, ASSETS / "fc_mittens.jpg", 10.10, 1.38, 2.55, 2.15)
    add_img_fit(s, ASSETS / "fc_buttons.jpg", 7.25, 3.80, 2.55, 1.85)
    add_img_fit(s, ASSETS / "notebook_write.gif", 10.05, 3.72, 2.65, 2.05)
    add_txt(s, 7.20, 6.05, 5.60, 0.85, "Flip your paper over & draw YOU!", 21, INDIGO, True, PP_ALIGN.CENTER)
    set_notes(s, 6)

    # SLIDE 14: SHOW YOUR DRAWINGS + GOODBYE SONG MP3
    s = prs.slides.add_slide(blank)
    add_bg(s, CREAM)
    add_header(s, "Amazing Drawings! Goodbye Song!", "3 min · Wrap-Up", RED)
    add_rect(s, 0.35, 1.24, 12.63, 3.85, PINK_LT, PINK, 3.0)
    add_txt(s, 0.65, 1.48, 12.03, 3.35, 'HOLD UP YOUR DRAWINGS! ⛄🌈😊\n\n"I like colours!"\n"My hat is ________!"', 32, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.38, 12.63, 1.76, NAVY, RED, 2.8)
    add_txt(s, 0.65, 5.58, 9.40, 1.36, 'GOODBYE CHANT SONG (Your Custom Audio — TAP PLAY ICON ->)\n"1, 2, 3, let\'s go! Goodbye, goodbye... Hope to see you next time!"', 19, WHITE)
    s.shapes.add_movie(str(ASSETS / "goodbye_chant.mp3"), Inches(10.65), Inches(5.56), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="audio/mpeg")
    set_notes(s, 7)

    out = BASE_DIR / "Year2_Sammy_Rainbow_Snowman.pptx"
    prs.save(str(out))
    print(f"Created {out.name} ({out.stat().st_size:,} B, {len(prs.slides)} slides)")


if __name__ == "__main__":
    build_pptx()
