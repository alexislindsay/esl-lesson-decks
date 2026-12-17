"""Build Android-Smartboard-safe progressive PowerPoint for Class IV C Hour 2 (Fun Skills 2, Unit 2: Fun in the park!)."""

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches

from park_data import (
    AMBER, AMBER_LT, ASSETS, BASE_DIR, CREAM, DARK, EMERALD, EMERALD_LT,
    FC_DIR, INDIGO, INDIGO_LT, NAVY, PARK_FC, PARK_VERBS, PINK, PINK_LT,
    RED, RED_LT, SKY, SKY_LT, WHITE, YES_NO_QS, add_bg, add_header,
    add_img_fit, add_rect, add_txt, set_notes,
)


def build_pptx():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    play_ico = str(ASSETS / "play_audio_icon.png")

    # SLIDE 1: HOUR 2 LAUNCH — UNIT 2: FUN IN THE PARK!
    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "Class IV C · Hour 2: Unit 2 — Fun in the Park!", "Fri 18 Dec · 55 min", EMERALD)
    for i, (t, m, c) in enumerate([
        ("1. 12 Park Flashcards", "10 min", SKY), ("2. 6 Park Action Verbs (-ing)", "7 min", INDIGO),
        ("3. Silent YES / NO Game!", "12 min", AMBER), ("4. Draw & Label Your Park!", "25 min", EMERALD),
    ]):
        ci, ri = i % 2, i // 2; x, y = 0.45 + ci * 6.32, 1.32 + ri * 2.55
        add_rect(s, x, y, 6.08, 2.30, WHITE, c, 3.0)
        add_txt(s, x + 0.20, y + 0.30, 5.68, 1.05, t, 25, NAVY, True, PP_ALIGN.CENTER)
        add_rect(s, x + 2.18, y + 1.50, 1.72, 0.52, c)
        add_txt(s, x + 2.18, y + 1.50, 1.72, 0.52, m, 15, WHITE, True, PP_ALIGN.CENTER)
    set_notes(s, 0)

    # SLIDE 2: 12 OFFICIAL CAMBRIDGE STARTERS PARK FLASHCARDS
    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "Unit 2 Park Flashcards! (12 Cambridge Starters Words)", "10 min · Repeat!", SKY)
    for i, (slug, lbl, _h) in enumerate(PARK_FC):
        ci, ri = i % 4, i // 4; x, y = 0.35 + ci * 3.20, 1.18 + ri * 1.98
        add_rect(s, x, y, 3.02, 1.82, WHITE, SKY, 2.4)
        add_img_fit(s, FC_DIR / f"{slug}.jpg", x + 0.14, y + 0.08, 2.74, 1.18)
        add_rect(s, x + 0.12, y + 1.32, 2.78, 0.40, SKY)
        add_txt(s, x + 0.12, y + 1.32, 2.78, 0.40, lbl.upper(), 16, WHITE, True, PP_ALIGN.CENTER)
    set_notes(s, 1)

    # SLIDE 3: 6 PARK ACTION VERBS (-ING!)
    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "Park Action Verbs (-ing)! Mime & Say!", "7 min · Actions!", INDIGO)
    for i, (ico, verb, ex, _h) in enumerate(PARK_VERBS):
        ci, ri = i % 3, i // 3; x, y = 0.45 + ci * 4.22, 1.24 + ri * 2.85
        add_rect(s, x, y, 3.96, 2.62, WHITE, INDIGO, 2.8)
        add_txt(s, x + 0.12, y + 0.12, 3.72, 0.90, ico, 46, INDIGO, True, PP_ALIGN.CENTER)
        add_txt(s, x + 0.12, y + 1.08, 3.72, 0.65, verb, 22, NAVY, True, PP_ALIGN.CENTER)
        add_txt(s, x + 0.12, y + 1.80, 3.72, 0.68, f'"{ex}"', 15, EMERALD, True, PP_ALIGN.CENTER)
    set_notes(s, 2)

    # SLIDES 4A-4H: SILENT YES / NO CARD GAME (8 PROGRESSIVE REVEALS!)
    for idx, (ico, stmt, is_yes, corr) in enumerate(YES_NO_QS, 1):
        for rev in (False, True):
            s = prs.slides.add_slide(blank); add_bg(s, CREAM)
            ac = (EMERALD if is_yes else RED) if rev else AMBER
            add_header(s, "Silent Game: Hold Up YES or NO!", f"Q {idx}/8 · {'ANSWER!' if rev else 'Hold Up!'}", ac)
            bg_c = (EMERALD_LT if is_yes else RED_LT) if rev else WHITE
            add_rect(s, 0.55, 1.32, 12.23, 4.70, bg_c, ac, 3.6)
            add_txt(s, 0.75, 1.55, 11.83, 1.40, ico, 78, NAVY, True, PP_ALIGN.CENTER)
            add_txt(s, 0.75, 3.10, 11.83, 1.30, f'"{stmt}"', 36, NAVY, True, PP_ALIGN.CENTER)
            if rev:
                add_txt(s, 0.75, 4.55, 11.83, 1.20, f"{'✅' if is_yes else '❌'}  {corr}", 30, ac, True, PP_ALIGN.CENTER)
            add_rect(s, 0.55, 6.24, 12.23, 0.86, AMBER_LT, AMBER, 2.4)
            add_txt(s, 0.75, 6.28, 11.83, 0.78, "SHHH! Hold up your YES or NO paper silently!" if not rev else "Tap Next for the next sentence ->", 20, NAVY, True, PP_ALIGN.CENTER)
            set_notes(s, 3)

    # SLIDE 20: 22-MIN CALM CRAFT — DRAW & LABEL YOUR PARK SCENE!
    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "22-Min Craft: Draw & Label YOUR Park Scene!", "22 min · Quiet Craft!", EMERALD)
    add_rect(s, 0.35, 1.18, 5.20, 5.94, EMERALD_LT, EMERALD, 2.8)
    add_txt(s, 0.55, 1.34, 4.80, 3.35, "1. DRAW a fun park scene!\n\n2. LABEL at least 5 park things!\n\n3. WRITE 1 sentence:\n   \"A dog is running!\"", 20, NAVY, True, PP_ALIGN.LEFT)
    add_img_fit(s, ASSETS / "notebook_write.gif", 1.35, 4.98, 3.20, 1.95)
    add_rect(s, 5.75, 1.18, 7.23, 5.94, WHITE, SKY, 2.8)
    add_txt(s, 6.00, 1.38, 6.73, 2.85, "PARK WORD BANK (12):\ndog · duck · fish · monkey · crocodile\ntree · flower · bike · boat · kite · football · camera", 23, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 6.00, 4.55, 6.73, 2.30, INDIGO_LT, INDIGO, 2.4)
    add_txt(s, 6.15, 4.68, 6.43, 2.04, "ACTION VERBS (-ing):\nriding a bike · throwing a ball · kicking a football\nrunning · flying a kite", 21, INDIGO, True, PP_ALIGN.CENTER)
    set_notes(s, 4)

    # FINAL SLIDE: SHOW YOUR PARK + GOODBYE SONG MP3
    s = prs.slides.add_slide(blank); add_bg(s, CREAM)
    add_header(s, "Amazing Park Scenes, Class IV C! Goodbye Song!", "3 min · Wrap-Up", RED)
    add_rect(s, 0.35, 1.24, 12.63, 3.85, EMERALD_LT, EMERALD, 3.0)
    add_txt(s, 0.65, 1.48, 12.03, 3.35, 'HOLD UP YOUR PARK SCENE! 🌳🪁🐕\n\n"In my park, there is a ________!\nA ________ is ________ing!"', 31, NAVY, True, PP_ALIGN.CENTER)
    add_rect(s, 0.35, 5.38, 12.63, 1.76, NAVY, RED, 2.8)
    add_txt(s, 0.65, 5.58, 9.40, 1.36, 'GOODBYE CHANT SONG (Your Custom Audio — TAP PLAY ->)', 20, WHITE)
    s.shapes.add_movie(str(ASSETS / "goodbye_chant.mp3"), Inches(10.65), Inches(5.56), Inches(1.40), Inches(1.40), poster_frame_image=play_ico, mime_type="audio/mpeg")
    set_notes(s, 5)

    out = BASE_DIR / "Class_IV_C_Unit2_Fun_In_The_Park.pptx"
    prs.save(str(out))
    print(f"Created {out.name} ({out.stat().st_size:,} B, {len(prs.slides)} slides)")


if __name__ == "__main__":
    build_pptx()
