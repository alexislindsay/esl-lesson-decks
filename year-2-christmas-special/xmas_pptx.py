"""Build 7-slide Smartboard-safe PPTX & Backup PDF for Year 2 Christmas Special (2A & 2C)."""

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches
from xmas_data import (
    AMBER, AMBER_LT, ASSETS, BASE_DIR, CREAM, DARK, EMERALD, EMERALD_LT,
    INDIGO, INDIGO_LT, NAVY, PINK, PINK_LT, POINT_TO_CARDS, RED, RED_LT, SKY, SKY_LT,
    STILLS_DIR, STORY_ORDER, WHITE, add_bg, add_header, add_img_fit, add_rect, add_txt, set_notes,
)


def build_pptx():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    blank = prs.slide_layouts[6]

    # S1: Lesson Plan
    s1 = prs.slides.add_slide(blank); add_bg(s1, CREAM)
    add_header(s1, "🎄⛄ Year 2 English: Christmas Special! (2A & 2C)", "55 min · Party!", PINK)
    cards = [
        ("1. 👋 Hello & Weather", "5 min", AMBER),
        ("2. 🎵 We Wish You a Merry Christmas", "5 min", SKY),
        ("3. 💃 Miss Linky Freeze Dance!", "10 min", PINK),
        ("4. ⛄ Frosty the Snowman + Recap!", "30 min", EMERALD),
    ]
    for i, (t, m, c) in enumerate(cards):
        r, ci = divmod(i, 2)
        x, y = 0.55 + ci * 6.25, 1.40 + r * 2.75
        add_rect(s1, x, y, 5.95, 2.45, WHITE, c, 3.0)
        add_txt(s1, x + 0.2, y + 0.35, 5.55, 1.0, t, size=25, color=NAVY, align=PP_ALIGN.CENTER)
        add_rect(s1, x + 2.0, y + 1.55, 1.95, 0.55, c)
        add_txt(s1, x + 2.0, y + 1.55, 1.95, 0.55, m, size=16, color=WHITE, align=PP_ALIGN.CENTER)
    set_notes(s1, 0)

    # S2: Hello Song & How Are You?
    s2 = prs.slides.add_slide(blank); add_bg(s2, CREAM)
    add_header(s2, "👋 Hello! Song & How Are You Today?", "4 min · Warm-Up", AMBER)
    add_rect(s2, 0.45, 1.30, 6.2, 5.60, NAVY, AMBER, 3.0)
    add_txt(s2, 0.7, 2.2, 5.7, 1.4, "🎵 Super Simple Songs\nHello! Song", size=28, color=AMBER_LT, align=PP_ALIGN.CENTER)
    s2.shapes.add_movie(str(ASSETS / "hello_song.mp4"), Inches(2.85), Inches(4.0), Inches(1.4), Inches(1.4), poster_frame_image=str(ASSETS / "play_audio_icon.png"), mime_type="video/mp4")
    add_rect(s2, 6.90, 1.30, 5.95, 5.60, EMERALD_LT, EMERALD, 3.0)
    add_txt(s2, 7.1, 1.55, 5.55, 0.75, "How are you today?", size=26, color=EMERALD, align=PP_ALIGN.CENTER)
    add_txt(s2, 7.1, 2.45, 5.55, 4.1, "😊  I'm happy!\n🤩  I'm great!\n😴  I'm sleepy!\n😢  I'm sad!", size=29, color=NAVY, align=PP_ALIGN.CENTER)
    set_notes(s2, 1)

    # S3: Today's Date & What's the Weather? (2 Blanks!)
    s2w = prs.slides.add_slide(blank); add_bg(s2w, SKY_LT)
    add_header(s2w, "📅 Monday, 21 December · What's the Weather?", "3 min · Weather!", SKY)
    add_rect(s2w, 0.55, 1.35, 12.23, 1.55, WHITE, SKY, 3.0)
    add_txt(s2w, 0.8, 1.50, 11.73, 1.25, "Today is  [ ____________ ]  and  [ ____________ ] !", size=32, color=NAVY, align=PP_ALIGN.CENTER)
    add_rect(s2w, 0.55, 3.20, 12.23, 1.65, AMBER_LT, AMBER, 2.6)
    add_txt(s2w, 0.8, 3.35, 11.73, 1.35, "1. SKY:    ☀️ sunny   ·   ☁️ cloudy   ·   🌧️ rainy   ·   ❄️ snowy", size=25, color=NAVY, align=PP_ALIGN.CENTER)
    add_rect(s2w, 0.55, 5.15, 12.23, 1.65, INDIGO_LT, INDIGO, 2.6)
    add_txt(s2w, 0.8, 5.30, 11.73, 1.35, "2. FEEL:    🥶 cold   ·   🌤️ warm   ·   🔥 hot   ·   🌬️ windy", size=25, color=NAVY, align=PP_ALIGN.CENTER)
    set_notes(s2w, 2)

    # S3: We Wish You a Merry Christmas
    s3 = prs.slides.add_slide(blank); add_bg(s3, SKY_LT)
    add_header(s3, "🎵 Super Simple Songs: We Wish You a Merry Christmas!", "5 min · Sing!", SKY)
    add_rect(s3, 0.75, 1.35, 11.83, 5.55, NAVY, AMBER, 3.0)
    add_img_fit(s3, STILLS_DIR / "01_snowy_town.jpg", 2.2, 1.6, 8.9, 3.9)
    add_txt(s3, 1.0, 5.75, 11.3, 0.85, "▶ Play we_wish_you.mp4 from your USB folder (or in the HTML deck!)", size=21, color=AMBER_LT, align=PP_ALIGN.CENTER)
    set_notes(s3, 3)

    # S4: Miss Linky Christmas Freeze Dance
    s4 = prs.slides.add_slide(blank); add_bg(s4, PINK_LT)
    add_header(s4, "💃 Miss Linky: Christmas Freeze Dance!", "10 min · Dance!", PINK)
    moves = [("🎅 Santa Boogie", RED), ("🦌 Reindeer Gallop", AMBER), ("🧝 Elf Dance", EMERALD), ("⛄ Snowman Shuffle", SKY)]
    for i, (m, c) in enumerate(moves):
        x = 0.45 + i * 3.16
        add_rect(s4, x, 1.25, 2.98, 1.10, WHITE, c, 2.6)
        add_txt(s4, x + 0.08, 1.32, 2.82, 0.96, m, size=18, color=NAVY, align=PP_ALIGN.CENTER)
    add_rect(s4, 0.45, 2.60, 12.43, 4.35, NAVY, PINK, 3.0)
    add_txt(s4, 1.0, 4.0, 11.3, 1.6, "💃 Play miss_linky_christmas.mp4 from your USB folder\n(or tap '📂 Load Video' inside the HTML deck!)", size=24, color=WHITE, align=PP_ALIGN.CENTER)
    set_notes(s4, 4)

    # S5: Frosty the Snowman (1969)
    s5 = prs.slides.add_slide(blank); add_bg(s5, EMERALD_LT)
    add_header(s5, "⛄ Movie Time: Frosty the Snowman (1969)!", "25 min · Watch!", EMERALD)
    actions = [("🎩 HAT → Touch your head!", INDIGO), ("❄️ SNOW → Wiggle fingers!", SKY), ("⛄ FROSTY → Hug yourself!", AMBER)]
    for i, (a, c) in enumerate(actions):
        x = 0.45 + i * 4.22
        add_rect(s5, x, 1.22, 4.02, 0.95, WHITE, c, 2.6)
        add_txt(s5, x + 0.1, 1.28, 3.82, 0.83, a, size=18, color=NAVY, align=PP_ALIGN.CENTER)
    add_rect(s5, 0.45, 2.38, 12.43, 4.60, NAVY, EMERALD, 3.0)
    add_img_fit(s5, STILLS_DIR / "02_children_dancing.jpg", 2.4, 2.55, 8.5, 3.55)
    add_txt(s5, 0.9, 6.18, 11.5, 0.65, "▶ Play frosty_the_snowman.mp4 (ready in your USB folder & HTML deck!)", size=18, color=AMBER_LT, align=PP_ALIGN.CENTER)
    set_notes(s5, 5)

    # S6: Point to...! Vocab Check (Scarf, Snowman, Santa)
    s6 = prs.slides.add_slide(blank); add_bg(s6, INDIGO_LT)
    add_header(s6, "👆 Point to the...! (Scarf · Snowman · Santa)", "4 min · Vocab Check!", INDIGO)
    cols_pt = [AMBER, SKY, PINK]
    for i, (fn, prompt, _hx) in enumerate(POINT_TO_CARDS):
        x = 0.45 + i * 4.22
        add_rect(s6, x, 1.30, 4.02, 5.55, WHITE, cols_pt[i], 2.8)
        add_img_fit(s6, STILLS_DIR / fn, x + 0.14, 1.48, 3.74, 3.85)
        add_rect(s6, x + 0.14, 5.50, 3.74, 1.15, cols_pt[i])
        add_txt(s6, x + 0.18, 5.54, 3.66, 1.07, prompt, size=18, color=WHITE, align=PP_ALIGN.CENTER)
    set_notes(s6, 6)

    # S7: Put Frosty's Story in Order! (1 -> 4)
    s7o = prs.slides.add_slide(blank); add_bg(s7o, SKY_LT)
    add_header(s7o, "⛄ Put Frosty's Story in Order! (1 → 2 → 3 → 4)", "6 min · Story Order!", SKY)
    for i, (step, fn, hint) in enumerate(STORY_ORDER):
        x = 0.45 + i * 3.16
        add_rect(s7o, x, 1.35, 2.98, 5.45, WHITE, SKY, 2.6)
        add_rect(s7o, x + 0.12, 1.50, 2.74, 0.58, SKY)
        add_txt(s7o, x + 0.12, 1.50, 2.74, 0.58, f"{step}. {hint}", size=19, color=WHITE, align=PP_ALIGN.CENTER)
        add_img_fit(s7o, STILLS_DIR / fn, x + 0.12, 2.25, 2.74, 4.35)
    set_notes(s7o, 7)

    # S8: Did You Like Frosty? + Goodbye Song!
    s7 = prs.slides.add_slide(blank); add_bg(s7, NAVY)
    add_txt(s7, 0.7, 0.7, 11.9, 1.0, "⭐ Did you like Frosty? · Merry Christmas! 🎄", size=34, color=AMBER_LT, align=PP_ALIGN.CENTER)
    add_rect(s7, 1.2, 2.0, 5.1, 2.6, EMERALD_LT, EMERALD, 3.0)
    add_txt(s7, 1.3, 2.2, 4.9, 2.2, "👍\nYES! Happy!", size=32, color=EMERALD, align=PP_ALIGN.CENTER)
    add_rect(s7, 7.0, 2.0, 5.1, 2.6, RED_LT, RED, 3.0)
    add_txt(s7, 7.1, 2.2, 4.9, 2.2, "👎\nNO! Sad!", size=32, color=RED, align=PP_ALIGN.CENTER)
    s7.shapes.add_movie(str(ASSETS / "goodbye_chant.mp3"), Inches(6.0), Inches(5.1), Inches(1.3), Inches(1.3), poster_frame_image=str(ASSETS / "play_audio_icon.png"), mime_type="audio/mpeg")
    add_txt(s7, 0.8, 6.5, 11.7, 0.6, "🎵 Tap to play Goodbye Song!", size=18, color=WHITE, align=PP_ALIGN.CENTER)
    set_notes(s7, 8)

    out = BASE_DIR / "Year2_Christmas_Special_2A_2C.pptx"
    prs.save(str(out))
    print(f"Saved PPTX ({len(prs.slides)} slides): {out}")


if __name__ == "__main__":
    build_pptx()
