"""PPTX-First generator for Class IV C Friday All-in-One 2-Hour Deck (Smartboard-safe progressive reveals + PDF export)."""

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches
from fri_data import (
    ACT_DIR, ACTION_SCENES, AMBER, AMBER_LT, ASSETS, BAG_ANSWERS, BASE_DIR, CREAM, DARK,
    EMERALD, EMERALD_LT, FC_DIR, INDIGO, INDIGO_LT, NAVY, PARK_FC, PINK, PINK_LT, RED, RED_LT,
    SKY, SKY_LT, SPELL_PART1, SPELL_PART2, WHITE, YES_NO_QS,
    add_bg, add_header, add_img_fit, add_rect, add_txt, set_notes,
)


def build_pptx():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    blank = prs.slide_layouts[6]

    # S1: TODAY'S AGENDA (2 Hours — What We're Learning Today!)
    s0 = prs.slides.add_slide(blank); add_bg(s0, CREAM)
    add_header(s0, "🗺️ Today's Agenda — Class IV C (Friday, 18 December)", "110 min · 6 Steps", INDIGO)
    agenda = [
        ("1. 🎵 Friday Song, Days & Weather", "6 min", AMBER),
        ("2. 🎧 Track 2 Listening: Bags A–D", "10 min", EMERALD),
        ("3. ✏️ Unit 1 Spelling Check-Up", "12 min", INDIGO),
        ("4. 🌳 Park Words & Character Actions", "22 min", SKY),
        ("5. 🤫 Calm Silent YES / NO Game", "10 min", PINK),
        ("6. 🎭 Kite Day Drama & Acting!", "45 min", EMERALD),
    ]
    for i, (t, m, col) in enumerate(agenda):
        r, c = divmod(i, 2)
        x, y = 0.55 + c * 6.25, 1.35 + r * 1.92
        add_rect(s0, x, y, 5.95, 1.65, WHITE, col, 2.8)
        add_txt(s0, x + 0.25, y + 0.20, 5.45, 0.72, t, size=22, color=NAVY)
        add_rect(s0, x + 0.25, y + 1.00, 1.65, 0.44, col)
        add_txt(s0, x + 0.25, y + 1.00, 1.65, 0.44, m, size=14, color=WHITE, align=PP_ALIGN.CENTER)
    set_notes(s0, 0)

    # S2: Friday! Pop Opener + Days of the Week + Weather & How Are You?
    s1 = prs.slides.add_slide(blank); add_bg(s1, CREAM)
    add_header(s1, "Class IV C · Happy Friday! (Days of the Week + Weather)", "110 min · All-in-One", INDIGO)
    add_rect(s1, 0.45, 1.25, 7.6, 5.7, WHITE, INDIGO, 2.5)
    add_txt(s1, 0.7, 1.38, 7.1, 0.5, "📅 Days of the Week  (Friday, 18 December)", size=20, color=NAVY)
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "FRIDAY!", "Saturday", "Sunday"]
    for i, d in enumerate(days):
        r, c = divmod(i, 4)
        x, y = 0.68 + c * 1.80, 1.98 + r * 0.72
        is_fri = (i == 4)
        add_rect(s1, x, y, 1.68, 0.58, AMBER if is_fri else INDIGO_LT, AMBER if is_fri else INDIGO, 2.0)
        add_txt(s1, x + 0.04, y + 0.04, 1.60, 0.50, d, size=14.5, color=WHITE if is_fri else NAVY, align=PP_ALIGN.CENTER)
    add_rect(s1, 0.68, 3.55, 7.1, 0.85, EMERALD_LT, EMERALD, 2.0)
    add_txt(s1, 0.82, 3.60, 6.8, 0.75, "Yesterday was Thursday · Today is FRIDAY!\nTomorrow is Saturday!", size=15.5, color=NAVY, align=PP_ALIGN.CENTER)
    add_rect(s1, 0.68, 4.55, 7.1, 1.05, SKY_LT, SKY, 2.0)
    add_txt(s1, 0.82, 4.60, 6.8, 0.95, "🌤️ Today is sunny / cloudy / rainy and cold / warm.\n👋 Hello! How are you today?  —  I'm fine / great / happy!", size=15.5, color=NAVY, align=PP_ALIGN.CENTER)
    add_txt(s1, 0.68, 5.75, 7.1, 1.05, "2-Hour Plan: 1. Bags A–D  ·  2. Unit 1 Spelling  ·  3. Park & Character Scenes\n4. Silent YES/NO  ·  5. Kite Day Drama & Whiteboard  ·  6. Act It Out!", size=13.5, color=DARK, bold=False, align=PP_ALIGN.CENTER)
    add_rect(s1, 8.3, 1.25, 4.6, 5.7, AMBER_LT, AMBER, 2.5)
    add_img_fit(s1, ASSETS / "kite_day_poster.jpg", 8.5, 1.5, 4.2, 2.6)
    add_txt(s1, 8.5, 4.25, 4.2, 0.6, "🎵 Opener: 'Friday!' Song", size=20, color=NAVY, align=PP_ALIGN.CENTER)
    add_txt(s1, 8.5, 4.95, 4.2, 1.5, "Play the embedded 'Friday' video in the HTML deck!\n🙌 Mission: Hands up every time you hear a DAY of the week!", size=15, color=DARK, bold=False, align=PP_ALIGN.CENTER)
    set_notes(s1, 0)

    # S2 & S3: FIXED Track 2 Listening (Bags A, B, C, D — Prompt + Reveal!)
    for revealed in (False, True):
        s = prs.slides.add_slide(blank); add_bg(s, EMERALD_LT)
        add_header(s, "🎧 Track 2 Listening: Match Bags A, B, C, D!" + (" — ANSWERS" if revealed else ""), "10 min · Notebooks", EMERALD)
        add_rect(s, 0.45, 1.18, 7.6, 5.8, WHITE, EMERALD, 2.2)
        add_img_fit(s, ASSETS / "p6_bags_abcd.png", 0.6, 1.3, 7.3, 5.55)
        add_rect(s, 8.25, 1.18, 4.7, 5.8, WHITE, EMERALD, 2.2)
        add_txt(s, 8.45, 1.32, 4.3, 0.6, "Write in your notebook:\nBag A = ___   Bag B = ___", size=16, color=NAVY, align=PP_ALIGN.CENTER)
        for i, (lbl, ans, _hx, ex) in enumerate(BAG_ANSWERS):
            y = 2.15 + i * 1.12
            show = revealed or ex
            add_rect(s, 8.45, y, 4.3, 0.94, EMERALD_LT if show else CREAM, EMERALD if show else AMBER, 2.0)
            add_txt(s, 8.6, y + 0.08, 4.0, 0.36, lbl, size=15, color=NAVY)
            add_txt(s, 8.6, y + 0.44, 4.0, 0.4, ans if show else "________________", size=17, color=EMERALD if show else DARK)
        if not revealed:
            s.shapes.add_movie(str(ASSETS / "track2_bags.mp3"), Inches(11.8), Inches(6.2), Inches(0.8), Inches(0.8), poster_frame_image=str(ASSETS / "play_audio_icon.png"), mime_type="audio/mpeg")
        set_notes(s, 1)

    # S4 & S5: Unit 1 Spelling Check-Up (Prompt + Answers!)
    for revealed in (False, True):
        s = prs.slides.add_slide(blank); add_bg(s, INDIGO_LT)
        add_header(s, "✏️ Unit 1 Spelling Check-Up (15 Words)" + (" — ANSWERS" if revealed else ""), "12 min · Collect Paper", INDIGO)
        add_rect(s, 0.45, 1.18, 6.0, 5.8, WHITE, INDIGO, 2.2)
        add_txt(s, 0.65, 1.28, 5.6, 0.48, "Part 1: Listen & Write (Teacher Spells 1–7)", size=17, color=INDIGO)
        for i, (num, w) in enumerate(SPELL_PART1):
            y = 1.85 + i * 0.70
            add_rect(s, 0.65, y, 5.6, 0.58, INDIGO_LT if revealed else CREAM, INDIGO, 1.4)
            add_txt(s, 0.85, y + 0.05, 5.2, 0.48, f"{num}   {w if revealed else '________________'}", size=19, color=NAVY)
        add_rect(s, 6.7, 1.18, 6.2, 5.8, WHITE, AMBER, 2.2)
        add_txt(s, 6.9, 1.28, 5.8, 0.48, "Part 2: Copy & Fill the Missing Letters (1–8)", size=17, color=AMBER)
        for i, (num, clue, w) in enumerate(SPELL_PART2):
            y = 1.82 + i * 0.62
            add_rect(s, 6.9, y, 5.8, 0.52, EMERALD_LT if revealed else CREAM, AMBER, 1.4)
            add_txt(s, 7.1, y + 0.04, 5.4, 0.44, f"{num}   {w if revealed else clue}", size=18, color=NAVY)
        set_notes(s, 2)

    # S6: 12 Official Cambridge Starters Park Flashcards
    s6 = prs.slides.add_slide(blank); add_bg(s6, SKY_LT)
    add_header(s6, "🌳 Unit 2 Park Flashcards — Official Cambridge Starters!", "10 min · 12 Words", SKY)
    for idx, (slug, lbl, _hx) in enumerate(PARK_FC):
        r, c = divmod(idx, 4)
        x, y = 0.45 + c * 3.16, 1.18 + r * 1.98
        add_rect(s6, x, y, 2.98, 1.82, WHITE, SKY, 2.0)
        add_img_fit(s6, FC_DIR / f"{slug}.jpg", x + 0.12, y + 0.08, 2.74, 1.25)
        add_txt(s6, x + 0.08, y + 1.35, 2.82, 0.42, lbl, size=17, color=NAVY, align=PP_ALIGN.CENTER)
    set_notes(s6, 3)

    # S7: 6 Character Action Scenes (Full Pixar Scenes!)
    s7 = prs.slides.add_slide(blank); add_bg(s7, INDIGO_LT)
    add_header(s7, "🎬 What Are Our Friends Doing in the Park?", "12 min · -ing Actions", INDIGO)
    for idx, (slug, verb, sent, _hx) in enumerate(ACTION_SCENES):
        r, c = divmod(idx, 3)
        x, y = 0.45 + c * 4.22, 1.18 + r * 2.98
        add_rect(s7, x, y, 4.02, 2.80, WHITE, INDIGO, 2.2)
        add_img_fit(s7, ACT_DIR / f"{slug}.jpg", x + 0.1, y + 0.08, 3.82, 1.92)
        add_txt(s7, x + 0.1, y + 2.02, 3.82, 0.36, verb, size=17, color=INDIGO, align=PP_ALIGN.CENTER)
        add_txt(s7, x + 0.1, y + 2.38, 3.82, 0.36, sent, size=13, color=DARK, bold=False, align=PP_ALIGN.CENTER)
    set_notes(s7, 4)

    # S8..S15: Calm Silent YES / NO Game (4 key progressive pairs -> 8 slides)
    for q_idx, (slug, stmt, is_yes, corr) in enumerate(YES_NO_QS[:4], 1):
        for rev in (False, True):
            s = prs.slides.add_slide(blank); add_bg(s, PINK_LT)
            add_header(s, f"🤫 Silent YES / NO Game · Question {q_idx} of 4", "Hold Up YES or NO!", PINK)
            add_rect(s, 0.55, 1.25, 6.8, 4.6, WHITE, PINK, 2.4)
            add_img_fit(s, ACT_DIR / f"{slug}.jpg", 0.7, 1.4, 6.5, 4.3)
            add_rect(s, 7.6, 1.25, 5.2, 4.6, EMERALD_LT if (rev and is_yes) else (RED_LT if rev else WHITE), EMERALD if (rev and is_yes) else (RED if rev else PINK), 2.6)
            add_txt(s, 7.85, 1.55, 4.7, 2.1, f'"{stmt}"', size=26, color=NAVY, align=PP_ALIGN.CENTER)
            if rev:
                add_txt(s, 7.85, 3.9, 4.7, 1.4, corr, size=24, color=EMERALD if is_yes else RED, align=PP_ALIGN.CENTER)
            else:
                add_txt(s, 7.85, 4.0, 4.7, 1.1, "Silently hold up YES or NO!", size=20, color=PINK, align=PP_ALIGN.CENTER)
            set_notes(s, 5)

    # S16: DRAMA VIDEO — Kite Day at the Park! (Embedded MP4!)
    sd = prs.slides.add_slide(blank); add_bg(sd, AMBER_LT)
    add_header(sd, "🎬 Drama Video: Kite Day at the Park!", "8 min · Watch Twice", AMBER)
    add_rect(sd, 0.65, 1.25, 12.03, 5.75, WHITE, AMBER, 3.0)
    sd.shapes.add_movie(
        str(ASSETS / "kite_day_drama.mp4"),
        Inches(1.85), Inches(1.42), Inches(9.63), Inches(5.42),
        poster_frame_image=str(ASSETS / "kite_day_poster.jpg"),
        mime_type="video/mp4",
    )
    set_notes(sd, 6)

    # S17: LIVE WHITEBOARD (LAVAGNA) — Clean Giant White Space for Teacher Annotation!
    sw = prs.slides.add_slide(blank); add_bg(sw, INDIGO_LT)
    add_header(sw, "🖍️ Copy the Script into Your Notebook!", "15 min · Quiet Writing", INDIGO)
    add_rect(sw, 0.45, 1.18, 12.43, 5.88, WHITE, NAVY, 3.2)
    add_txt(sw, 0.7, 1.28, 11.9, 0.42, "Kite Day at the Park  (Teacher writes script here · Students copy quietly!)", size=15, color=INDIGO, align=PP_ALIGN.CENTER)
    set_notes(sw, 7)

    # S18: Act It Out in Groups of 3!
    sa = prs.slides.add_slide(blank); add_bg(sa, EMERALD_LT)
    add_header(sa, "🎭 Drama Time! Act It Out in Groups of 3!", "20 min · Speaking", EMERALD)
    roles = [
        ("🐊 1. Park Ranger", "Welcomes friends &\nasks to spell names!", EMERALD),
        ("🦝 2. Roxie Raccoon", "Spells R-O-X-I-E\nR-A-C-C-O-O-N!", PINK),
        ("🐦 3. Paulie Pigeon", "Spells P-A-U-L-I-E\nP-I-G-E-O-N!", SKY),
    ]
    for i, (t, d, col) in enumerate(roles):
        x = 0.55 + i * 4.18
        add_rect(sa, x, 1.4, 3.88, 3.4, WHITE, col, 2.8)
        add_txt(sa, x + 0.15, 1.65, 3.58, 0.7, t, size=24, color=col, align=PP_ALIGN.CENTER)
        add_txt(sa, x + 0.2, 2.55, 3.48, 1.8, d, size=19, color=NAVY, bold=False, align=PP_ALIGN.CENTER)
    add_rect(sa, 0.55, 5.15, 12.23, 1.7, WHITE, AMBER, 2.5)
    add_txt(sa, 0.8, 5.3, 11.7, 1.4, "1. Practise in your group of 3 (read from your notebook!)\n2. Keep the funny character names (Roxie & Paulie)!\n3. Come to the front & perform for the class!", size=20, color=NAVY, align=PP_ALIGN.CENTER)
    set_notes(sa, 8)

    # S19: BONUS Craft (If Time!)
    sc = prs.slides.add_slide(blank); add_bg(sc, CREAM)
    add_header(sc, "🎨 BONUS (If Time!): Draw & Label Your Park!", "Optional · Calm Closer", AMBER)
    add_rect(sc, 0.55, 1.35, 12.23, 5.5, WHITE, AMBER, 2.5)
    add_txt(sc, 0.9, 1.65, 11.5, 1.3, "Draw a sunny park scene with Roxie, Paulie, Larry or Rainy!\nLabel 5 park words + write 1 '-ing' sentence at the bottom.", size=23, color=NAVY, align=PP_ALIGN.CENTER)
    add_txt(sc, 0.9, 3.45, 11.5, 1.3, "Word Bank:  kite · tree · flower · bike · football · duck · dog · apple · grass · boat", size=20, color=EMERALD, align=PP_ALIGN.CENTER)
    add_txt(sc, 0.9, 5.1, 11.5, 1.1, 'Example:  "Larry Lizard is riding a bike!"', size=24, color=INDIGO, align=PP_ALIGN.CENTER)
    set_notes(sc, 9)

    # S20: Goodbye Song
    sg = prs.slides.add_slide(blank); add_bg(sg, NAVY)
    add_txt(sg, 0.8, 1.8, 11.7, 1.3, "👋 Fantastic Work, Class IV C!", size=42, color=AMBER_LT, align=PP_ALIGN.CENTER)
    add_txt(sg, 0.8, 3.3, 11.7, 1.0, "Tidy up your desks & notebooks · Happy Weekend!", size=24, color=WHITE, align=PP_ALIGN.CENTER)
    sg.shapes.add_movie(str(ASSETS / "goodbye_chant.mp3"), Inches(6.0), Inches(4.8), Inches(1.3), Inches(1.3), poster_frame_image=str(ASSETS / "play_audio_icon.png"), mime_type="audio/mpeg")
    set_notes(sg, 10)

    out = BASE_DIR / "Class_IV_C_Fri_2Hr_Park_Drama.pptx"
    prs.save(str(out))
    print(f"Saved PPTX ({len(prs.slides)} slides): {out}")


if __name__ == "__main__":
    build_pptx()
