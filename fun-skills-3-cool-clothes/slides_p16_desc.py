"""Slides 5-7: Picture-First Activity 3 (Body Vote), Activity 4 (Mime), & Color Pop Brain Break."""

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt
from ooxml_anim import add_click_animations
from theme import (
    AMBER, AMBER_BG, BLUE, CORAL, CORAL_BG, NAVY, PLUM, PURPLE, PURPLE_BG,
    SKY_BG, TEAL, TEAL_BG, WHITE, YELLOW,
    add_badge, add_card, add_fit_picture, add_header, add_notes, add_pill, set_bg,
)


def build_p16_desc_slides(prs, assets_dir):
    blank = prs.slide_layouts[6]
    tiles = assets_dir / "tiles"

    # SLIDE 5: Page 16 Activity 3 — Stand Up / Sit Down Visual Vote (6 min)
    s5 = prs.slides.add_slide(blank)
    set_bg(s5)
    add_badge(s5, "PAGE 16  •  ACT 3  •  BODY VOTE GAME  •  6 MIN", BLUE, width=Inches(4.7))
    add_header(s5, "Stand Up / Sit Down!", "Look at the baseball player -> Vote -> Circle!")
    add_fit_picture(s5, tiles / "p16_baseball.png", Inches(0.55), Inches(2.05), Inches(2.75), Inches(4.85), border=BLUE, border_pt=3.0)

    battles = [
        ([("STAND: cap", "r3c1", True), ("HANDS UP: hat", "r3c4", False), ("SIT: helmet", "r3c2", False)], BLUE),
        ([("STAND: T-shirt + trousers", "r1c5", True), ("SIT: jacket + shorts", "r1c3", False)], PURPLE),
        ([("STAND: socks + shoes", "r2c5", True), ("SIT: boots + skates", "r2c6", False)], TEAL),
    ]
    clicks5 = []
    for row_i, (opts, col) in enumerate(battles):
        y = Inches(1.98 + row_i * 1.72)
        add_card(s5, Inches(3.55), y, Inches(9.23), Inches(1.50), fill=SKY_BG, border=col, border_pt=2.2)
        w_each = 8.75 / len(opts)
        win_pill = None
        for j, (lbl, tk, ok) in enumerate(opts):
            x = Inches(3.78 + j * w_each)
            add_fit_picture(s5, tiles / f"{tk}.png", x, y + Inches(0.14), Inches(1.05), Inches(1.22), border=col if ok else None, border_pt=1.5)
            p = add_pill(s5, lbl, x + Inches(1.12), y + Inches(0.36), Inches(w_each - 1.32), Inches(0.76), fill=WHITE, text_color=NAVY, font_pt=15.5, border=col)
            if ok:
                win_pill = add_pill(s5, f"YES!  {lbl.split(': ')[1]}", x + Inches(1.12), y + Inches(0.36), Inches(w_each - 1.32), Inches(0.76), fill=TEAL, text_color=WHITE, font_pt=16, border=YELLOW)
        clicks5.append(win_pill)
    add_click_animations(s5, clicks5)
    add_notes(s5, (
        "SLIDE 5 — BODY VOTE GAME (Page 16, Activity 3 | 6 mins | A1 LOW-TEXT)\n"
        "• Kids vote with their BODIES before circling in pencil!\n"
        "• Click 1 -> cap!  Click 2 -> T-shirt + trousers!  Click 3 -> socks + shoes!"
    ))

    # SLIDE 6: Page 16 Activity 4 — Mirror Mime! (Picture Cards + 2-Word Tags)
    s6 = prs.slides.add_slide(blank)
    set_bg(s6)
    add_badge(s6, "PAGE 16  •  ACT 4  •  MIRROR MIME!  •  6 MIN", PURPLE, width=Inches(4.5))
    add_header(s6, "Mirror Mime!", "Mime 1 item -> Class shouts COLOR + WORD!")

    chars = [
        ("CLOWN", "p16_clown.png", ["red shirt", "red trousers", "black shoes"], CORAL, CORAL_BG),
        ("PIRATE", "p16_pirate.png", ["black hat", "striped T-shirt", "red trousers"], PURPLE, PURPLE_BG),
        ("HOCKEY", "p16_hockey.png", ["black helmet", "orange sweater", "ice skates"], TEAL, TEAL_BG),
    ]
    clicks6 = []
    for i, (who, pic, tags, col, bg) in enumerate(chars):
        x = Inches(0.55 + i * 4.18)
        add_card(s6, x, Inches(1.96), Inches(3.92), Inches(5.12), fill=bg, border=col, border_pt=2.6)
        add_fit_picture(s6, tiles / pic, x + Inches(0.35), Inches(2.12), Inches(3.22), Inches(2.15), border=col, border_pt=2.2)
        add_pill(s6, who, x + Inches(0.45), Inches(4.36), Inches(3.02), Inches(0.52), fill=col, font_pt=18)
        grp = []
        for ti, tag in enumerate(tags):
            grp.append(add_pill(s6, tag, x + Inches(0.42), Inches(5.00 + ti * 0.64), Inches(3.08), Inches(0.52), fill=WHITE, text_color=NAVY, font_pt=17, border=col))
        clicks6.append(grp)
    add_click_animations(s6, clicks6)
    add_notes(s6, (
        "SLIDE 6 — MIRROR MIME GAME (Page 16, Activity 4 | 6 mins | A1 LOW-TEXT)\n"
        "• Zero full sentences — 2-word picture badges only!\n"
        "• Teacher mimes putting on a hat -> class shouts 'BLACK HAT! PIRATE!' Click 1-3 to reveal tags."
    ))

    # SLIDE 7: Color Pop! TPR Brain Break (1-Word Giant Color Prompts)
    s7 = prs.slides.add_slide(blank)
    set_bg(s7, PLUM)
    add_badge(s7, "BRAIN BREAK!  •  COLOR POP!  •  4 MIN", CORAL, width=Inches(4.2))
    add_header(s7, "Color Pop! Jump Up!", "Wearing it? JUMP UP and point!", dark=True)
    prompts = [("RED!", CORAL), ("BLUE!", BLUE), ("SOCKS!", PURPLE), ("SHOES!", TEAL), ("T-SHIRT!", AMBER)]
    clicks7 = [add_pill(s7, txt, Inches(2.2), Inches(2.00 + i * 1.00), Inches(8.93), Inches(0.82), fill=col, font_pt=32, border=YELLOW) for i, (txt, col) in enumerate(prompts)]
    add_click_animations(s7, clicks7)
    add_notes(s7, (
        "SLIDE 7 — COLOR POP! TPR GAME (4 mins)\n"
        "• Click 1-5: 'RED!' -> kids wearing red jump up! (In HTML5 Smartboard app, tap SPIN for random pop-ups!)"
    ))
