"""Build 11-slide Smartboard PPTX for Year 3 Christmas Special (3B · 2x55m Split & 3C · 110m Double)."""

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches
from y3_data import (
    AMBER, AMBER_LT, BASE_DIR, CREAM, EMERALD, EMERALD_LT, FROSTY_ORDER, INDIGO, INDIGO_LT,
    NAVY, PF_ORDER, PINK, PINK_LT, PL_ORDER, RED, RED_LT, SKY, SKY_LT, STILLS_DIR, WHITE,
    add_bg, add_header, add_img_fit, add_rect, add_txt, set_notes,
)


def _add_order_slide(prs, blank, title, badge, bg, accent, order_list, note_idx):
    s = prs.slides.add_slide(blank); add_bg(s, bg)
    add_header(s, title, badge, accent)
    for i, (step, fn, hint) in enumerate(order_list):
        x = 0.45 + i * 3.16
        add_rect(s, x, 1.35, 2.98, 5.45, WHITE, accent, 2.6)
        add_rect(s, x + 0.12, 1.50, 2.74, 0.56, accent)
        add_txt(s, x + 0.12, 1.50, 2.74, 0.56, f"{step}. {hint}", size=19, color=WHITE, align=PP_ALIGN.CENTER)
        add_img_fit(s, STILLS_DIR / fn, x + 0.12, 2.25, 2.74, 4.35)
    set_notes(s, note_idx)


def _add_film_slide(prs, blank, title, badge, bg, accent, still_fn, msg, note_idx):
    s = prs.slides.add_slide(blank); add_bg(s, bg)
    add_header(s, title, badge, accent)
    add_rect(s, 0.65, 1.30, 12.03, 5.65, NAVY, accent, 3.0)
    if still_fn:
        add_img_fit(s, STILLS_DIR / still_fn, 1.5, 1.5, 10.3, 4.3)
        add_txt(s, 0.9, 5.95, 11.5, 0.8, msg, size=20, color=AMBER_LT, align=PP_ALIGN.CENTER)
    else:
        add_txt(s, 1.1, 2.6, 11.1, 2.2, msg, size=26, color=AMBER_LT, align=PP_ALIGN.CENTER)
    set_notes(s, note_idx)


def build_pptx():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    blank = prs.slide_layouts[6]

    # S1: Split Agenda (Day 1 / Part 1 & Day 2 / Part 2)
    s1 = prs.slides.add_slide(blank); add_bg(s1, CREAM)
    add_header(s1, "🎄 Year 3 Christmas Special! (3B Split · 3C Double)", "2 × 55 min", INDIGO)
    add_rect(s1, 0.55, 1.25, 5.95, 5.75, WHITE, SKY, 2.8)
    add_rect(s1, 0.55, 1.25, 5.95, 0.65, SKY)
    add_txt(s1, 0.7, 1.25, 5.65, 0.65, "PART 1 / DAY 1 (55 min)", size=20, color=WHITE, align=PP_ALIGN.CENTER)
    add_txt(s1, 0.85, 2.1, 5.35, 4.6, "• 👋 Hello & Weather (3 min)\n• 🎵 Optional: We Wish You a Merry Christmas\n• ⛄ Frosty the Snowman + Order (29 min)\n• 🎬 Prep & Landing + Order (26 min)", size=21, color=NAVY)
    add_rect(s1, 6.83, 1.25, 5.95, 5.75, WHITE, PINK, 2.8)
    add_rect(s1, 6.83, 1.25, 5.95, 0.65, PINK)
    add_txt(s1, 6.98, 1.25, 5.65, 0.65, "PART 2 / DAY 2 (55 min)", size=20, color=WHITE, align=PP_ALIGN.CENTER)
    add_txt(s1, 7.13, 2.1, 5.35, 4.6, "• 🌲 A Charlie Brown Christmas (25 min)\n• ☁️ Christmas Word Cloud (6 min)\n   \"What do you think of when you think of Christmas?\"\n• 🎅 Phineas & Ferb + Order (26 min)", size=21, color=NAVY)
    set_notes(s1, 0)

    # S2: Hello & Weather (No Hello Song)
    s2 = prs.slides.add_slide(blank); add_bg(s2, SKY_LT)
    add_header(s2, "👋 Hello! How Are You? · What's the Weather?", "3 min · Year 3", SKY)
    add_rect(s2, 0.55, 1.32, 12.23, 1.4, WHITE, EMERALD, 2.6)
    add_txt(s2, 0.8, 1.45, 11.73, 1.14, "How are you today?   😊 Happy   ·   🤩 Excited   ·   😴 Tired   ·   🎄 Ready!", size=25, color=NAVY, align=PP_ALIGN.CENTER)
    add_rect(s2, 0.55, 3.00, 12.23, 1.45, WHITE, SKY, 2.8)
    add_txt(s2, 0.8, 3.12, 11.73, 1.20, "Today is  [ ____________ ]  and  [ ____________ ] !", size=31, color=NAVY, align=PP_ALIGN.CENTER)
    add_rect(s2, 0.55, 4.75, 12.23, 1.95, AMBER_LT, AMBER, 2.5)
    add_txt(s2, 0.8, 4.90, 11.73, 1.65, "SKY: ☀️ sunny · ☁️ cloudy · 🌧️ rainy · ❄️ snowy\nFEEL: 🥶 cold · 🌤️ warm · 🔥 hot · 🌬️ windy", size=23, color=NAVY, align=PP_ALIGN.CENTER)
    set_notes(s2, 1)

    # S3: Optional Song — We Wish You a Merry Christmas
    _add_film_slide(prs, blank, "🎵 Optional Song: We Wish You a Merry Christmas!", "2 min · Optional", RED_LT, RED, None, "🎵 We Wish You a Merry Christmas!\n▶ Play we_wish_you.mp4 (or skip if short on time!)", 2)

    # S4–S5: Frosty + Order
    _add_film_slide(prs, blank, "⛄ Part 1 · Film 1: Frosty the Snowman", "25 min · Watch!", SKY_LT, SKY, "02_children_dancing.jpg", "▶ Play frosty_the_snowman.mp4 (ready in HTML deck & USB folder!)", 3)
    _add_order_slide(prs, blank, "🧩 Put Frosty in Order! (1 → 2 → 3 → 4)", "4 min · Drag & Drop", SKY_LT, SKY, FROSTY_ORDER, 4)

    # S6–S7: Prep & Landing + Order
    _add_film_slide(prs, blank, "🎬 Part 1 · Film 2: Prep & Landing", "22 min · Watch!", EMERALD_LT, EMERALD, "pl_02_magee.jpg", "▶ Play prep_and_landing.mp4 (ready in HTML deck & USB folder!)", 5)
    _add_order_slide(prs, blank, "🧩 Put Prep & Landing in Order! (End of Day 1 for 3B)", "4 min · Drag & Drop", EMERALD_LT, EMERALD, PL_ORDER, 6)

    # S8–S9: Charlie Brown + Word Cloud
    _add_film_slide(prs, blank, "🌲 Part 2 · Film 3: A Charlie Brown Christmas", "25 min · Day 2", AMBER_LT, AMBER, None, "🌲 A Charlie Brown Christmas\n▶ Play charlie_brown_christmas.mp4\n(Part 2 / Day 2 Start for 3B!)", 7)
    s9 = prs.slides.add_slide(blank); add_bg(s9, INDIGO_LT)
    add_header(s9, "☁️ Christmas Word Cloud!", "6 min · Brainstorm", INDIGO)
    add_rect(s9, 0.55, 1.35, 12.23, 5.5, WHITE, INDIGO, 2.8)
    add_txt(s9, 0.9, 1.65, 11.5, 1.1, "What do you think of when you think of CHRISTMAS?", size=27, color=INDIGO, align=PP_ALIGN.CENTER)
    add_txt(s9, 0.9, 3.0, 11.5, 3.1, "snow  ·  presents  ·  Santa  ·  Christmas tree  ·  family\nfriendship  ·  giving  ·  snowman  ·  lights  ·  cookies\n(Type live words into the interactive HTML Word Cloud!)", size=24, color=NAVY, align=PP_ALIGN.CENTER)
    set_notes(s9, 8)

    # S10–S11: Phineas & Ferb + Order
    _add_film_slide(prs, blank, "🎅 Part 2 · Film 4: Phineas & Ferb Christmas Vacation!", "22 min · Watch!", PINK_LT, PINK, "pf_02_elves_tree.jpg", "▶ Play phineas_and_ferb_christmas.mp4 (ready in HTML deck & USB folder!)", 9)
    _add_order_slide(prs, blank, "🧩 Put Phineas & Ferb in Order! · Merry Christmas!", "4 min · Drag & Drop", PINK_LT, PINK, PF_ORDER, 10)

    out = BASE_DIR / "Year3_Christmas_Special_3B_3C.pptx"
    prs.save(str(out))
    print(f"Saved PPTX ({len(prs.slides)} slides): {out}")


if __name__ == "__main__":
    build_pptx()
