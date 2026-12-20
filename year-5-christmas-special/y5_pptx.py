"""Build 10-slide Smartboard PPTX & Backup PDF for Year 5 Christmas Special (5B, 5C & PET · 100–110 min)."""

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches
from y5_data import (
    AMBER, AMBER_LT, BASE_DIR, CB_QUESTIONS, CREAM, DARK, EMERALD, EMERALD_LT, INDIGO, INDIGO_LT,
    NAVY, PF_ORDER, PINK, PINK_LT, PL_ORDER, RED, SKY, SKY_LT, STILLS_DIR, WHITE,
    add_bg, add_header, add_img_fit, add_rect, add_txt, set_notes,
)


def build_pptx():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    blank = prs.slide_layouts[6]

    # S1: Agenda
    s1 = prs.slides.add_slide(blank); add_bg(s1, CREAM)
    add_header(s1, "🎄 Year 5 Christmas Film Festival! (5B · 5C · PET)", "100–110 min", INDIGO)
    items = [
        ("1. 👋 Greetings, Weather & Word Cloud", "10 min", AMBER),
        ("2. 🎬 Prep & Landing + Story Order!", "28 min", EMERALD),
        ("3. 🌲 A Charlie Brown Christmas", "25 min", SKY),
        ("4. 💬 Charlie Brown Tree Discussion", "8 min", INDIGO),
        ("5. 🎅 Phineas & Ferb + Story Order!", "28 min", PINK),
        ("6. 📊 Film Poll: Which Was Your Favourite?", "8 min", RED),
    ]
    for i, (t, m, c) in enumerate(items):
        r, ci = divmod(i, 2)
        x, y = 0.55 + ci * 6.25, 1.35 + r * 1.92
        add_rect(s1, x, y, 5.95, 1.65, WHITE, c, 2.8)
        add_txt(s1, x + 0.22, y + 0.18, 5.5, 0.72, t, size=21, color=NAVY)
        add_rect(s1, x + 0.22, y + 0.98, 1.8, 0.44, c)
        add_txt(s1, x + 0.22, y + 0.98, 1.8, 0.44, m, size=14, color=WHITE, align=PP_ALIGN.CENTER)
    set_notes(s1, 0)

    # S2: Quick Greetings, Date & 2-Blank Weather
    s2 = prs.slides.add_slide(blank); add_bg(s2, SKY_LT)
    add_header(s2, "👋 Quick Check-In · Date & Weather", "3 min · Year 5", SKY)
    add_rect(s2, 0.55, 1.35, 12.23, 1.4, WHITE, SKY, 2.8)
    add_txt(s2, 0.8, 1.48, 11.73, 1.14, "Today is  [ ____________ ]  and  [ ____________ ] !", size=31, color=NAVY, align=PP_ALIGN.CENTER)
    add_rect(s2, 0.55, 3.05, 12.23, 1.7, AMBER_LT, AMBER, 2.5)
    add_txt(s2, 0.8, 3.18, 11.73, 1.44, "SKY: ☀️ sunny · ☁️ cloudy · 🌧️ rainy · ❄️ snowy\nFEEL: 🥶 cold · 🌤️ warm · 🔥 hot · 🌬️ windy", size=22, color=NAVY, align=PP_ALIGN.CENTER)
    add_rect(s2, 0.55, 5.05, 12.23, 1.75, EMERALD_LT, EMERALD, 2.5)
    add_txt(s2, 0.8, 5.2, 11.73, 1.45, "Hello! How are you feeling before the Christmas holidays?\nExcited · Happy · Tired · Ready for winter break!", size=22, color=NAVY, align=PP_ALIGN.CENTER)
    set_notes(s2, 1)

    # S3: Christmas Word Cloud
    s3 = prs.slides.add_slide(blank); add_bg(s3, INDIGO_LT)
    add_header(s3, "☁️ Christmas Word Cloud — What Do You Think Of?", "7 min · Brainstorm", INDIGO)
    add_rect(s3, 0.55, 1.35, 12.23, 5.5, WHITE, INDIGO, 2.8)
    add_txt(s3, 0.9, 1.6, 11.5, 1.0, "When you think about CHRISTMAS, what words come to mind?", size=25, color=INDIGO, align=PP_ALIGN.CENTER)
    add_txt(s3, 0.9, 2.9, 11.5, 3.2, "friendship  ·  snow  ·  giving  ·  presents  ·  family\nkindness  ·  Christmas tree  ·  lights  ·  hot chocolate  ·  Santa\n(Type live words into the interactive HTML Word Cloud!)", size=24, color=NAVY, align=PP_ALIGN.CENTER)
    set_notes(s3, 2)

    # S4: Film 1 — Prep & Landing
    s4 = prs.slides.add_slide(blank); add_bg(s4, EMERALD_LT)
    add_header(s4, "🎬 Film 1: Prep & Landing — The Snowball Protocol", "22 min · Watch!", EMERALD)
    add_rect(s4, 0.65, 1.30, 12.03, 5.65, NAVY, EMERALD, 3.0)
    add_img_fit(s4, STILLS_DIR / "pl_02_magee.jpg", 1.5, 1.5, 10.3, 4.3)
    add_txt(s4, 0.9, 5.95, 11.5, 0.8, "▶ Play prep_and_landing.mp4 (ready in HTML deck & USB folder!)", size=20, color=AMBER_LT, align=PP_ALIGN.CENTER)
    set_notes(s4, 3)

    # S5: Prep & Landing Story Order
    s5 = prs.slides.add_slide(blank); add_bg(s5, SKY_LT)
    add_header(s5, "🧩 Put Prep & Landing in Order! (1 → 2 → 3 → 4)", "6 min · Drag & Drop", SKY)
    for i, (step, fn, hint) in enumerate(PL_ORDER):
        x = 0.45 + i * 3.16
        add_rect(s5, x, 1.35, 2.98, 5.45, WHITE, SKY, 2.6)
        add_rect(s5, x + 0.12, 1.50, 2.74, 0.56, SKY)
        add_txt(s5, x + 0.12, 1.50, 2.74, 0.56, f"{step}. {hint}", size=19, color=WHITE, align=PP_ALIGN.CENTER)
        add_img_fit(s5, STILLS_DIR / fn, x + 0.12, 2.25, 2.74, 4.35)
    set_notes(s5, 4)

    # S6: Film 2 — A Charlie Brown Christmas
    s6 = prs.slides.add_slide(blank); add_bg(s6, AMBER_LT)
    add_header(s6, "🎬 Film 2: A Charlie Brown Christmas", "25 min · Watch!", AMBER)
    add_rect(s6, 0.65, 1.30, 12.03, 5.65, NAVY, AMBER, 3.0)
    add_txt(s6, 1.2, 2.8, 10.9, 1.8, "🌲 A Charlie Brown Christmas\n▶ Play charlie_brown_christmas.mp4\n(ready in HTML deck & USB folder!)", size=28, color=AMBER_LT, align=PP_ALIGN.CENTER)
    set_notes(s6, 5)

    # S7: Charlie Brown Tree Discussion
    s7 = prs.slides.add_slide(blank); add_bg(s7, EMERALD_LT)
    add_header(s7, "💬 Discussion: Charlie Brown's Christmas Tree!", "8 min · Speaking", EMERALD)
    cols = [EMERALD, INDIGO, PINK]
    for i, (q, starter, _hx, _lt) in enumerate(CB_QUESTIONS):
        y = 1.30 + i * 1.92
        add_rect(s7, 0.55, y, 12.23, 1.68, WHITE, cols[i], 2.8)
        add_txt(s7, 0.85, y + 0.12, 11.6, 0.78, q, size=22, color=NAVY)
        add_txt(s7, 0.85, y + 0.94, 11.6, 0.58, f"Starter:  {starter}", size=17, color=cols[i], bold=False)
    set_notes(s7, 6)

    # S8: Film 3 — Phineas & Ferb Christmas Vacation
    s8 = prs.slides.add_slide(blank); add_bg(s8, PINK_LT)
    add_header(s8, "🎬 Film 3: Phineas & Ferb Christmas Vacation!", "22 min · Watch!", PINK)
    add_rect(s8, 0.65, 1.30, 12.03, 5.65, NAVY, PINK, 3.0)
    add_img_fit(s8, STILLS_DIR / "pf_02_elves_tree.jpg", 1.5, 1.5, 10.3, 4.3)
    add_txt(s8, 0.9, 5.95, 11.5, 0.8, "▶ Play phineas_and_ferb_christmas.mp4 (ready in HTML deck & USB folder!)", size=20, color=AMBER_LT, align=PP_ALIGN.CENTER)
    set_notes(s8, 7)

    # S9: Phineas & Ferb Story Order
    s9 = prs.slides.add_slide(blank); add_bg(s9, PINK_LT)
    add_header(s9, "🧩 Put Phineas & Ferb in Order! (1 → 2 → 3 → 4)", "6 min · Drag & Drop", PINK)
    for i, (step, fn, hint) in enumerate(PF_ORDER):
        x = 0.45 + i * 3.16
        add_rect(s9, x, 1.35, 2.98, 5.45, WHITE, PINK, 2.6)
        add_rect(s9, x + 0.12, 1.50, 2.74, 0.56, PINK)
        add_txt(s9, x + 0.12, 1.50, 2.74, 0.56, f"{step}. {hint}", size=19, color=WHITE, align=PP_ALIGN.CENTER)
        add_img_fit(s9, STILLS_DIR / fn, x + 0.12, 2.25, 2.74, 4.35)
    set_notes(s9, 8)

    # S10: Film Poll & Favourite Film Discussion
    s10 = prs.slides.add_slide(blank); add_bg(s10, NAVY)
    add_txt(s10, 0.7, 0.55, 11.9, 0.9, "📊 Class Film Poll — Which Was Your Favourite & Why?", size=30, color=AMBER_LT, align=PP_ALIGN.CENTER)
    films = [("🎄 Prep & Landing", EMERALD), ("🌲 Charlie Brown", SKY), ("🎅 Phineas & Ferb", PINK)]
    for i, (nm, c) in enumerate(films):
        x = 0.55 + i * 4.18
        add_rect(s10, x, 1.75, 3.88, 2.95, WHITE, c, 3.0)
        add_txt(s10, x + 0.15, 2.1, 3.58, 1.1, nm, size=24, color=c, align=PP_ALIGN.CENTER)
        add_txt(s10, x + 0.15, 3.3, 3.58, 0.9, "Vote in HTML Poll!", size=17, color=DARK, bold=False, align=PP_ALIGN.CENTER)
    add_rect(s10, 0.55, 5.05, 12.23, 1.85, INDIGO_LT, AMBER, 2.8)
    add_txt(s10, 0.85, 5.2, 11.6, 1.55, '🗣️ "My favourite film was ________________ because it was funny / sweet / exciting!"\n🎄 Merry Christmas & Happy Holidays, Year 5!', size=21, color=NAVY, align=PP_ALIGN.CENTER)
    set_notes(s10, 9)

    out = BASE_DIR / "Year5_Christmas_Special_5B_5C_PET.pptx"
    prs.save(str(out))
    print(f"Saved PPTX ({len(prs.slides)} slides): {out}")


if __name__ == "__main__":
    build_pptx()
