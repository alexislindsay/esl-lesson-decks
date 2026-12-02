"""Slides 1-4: Picture-First A1 Welcome, Mystery Picture Riddles, Finger Vote & Freeze Pose."""

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt
from ooxml_anim import add_click_animations
from theme import (
    AMBER, AMBER_BG, BLUE, CORAL, CORAL_BG, NAVY, PLUM, PURPLE, PURPLE_BG,
    SKY_BG, TEAL, TEAL_BG, WHITE, YELLOW,
    add_badge, add_card, add_fit_picture, add_header, add_notes, add_pill, set_bg,
)


def build_intro_slides(prs, assets_dir):
    blank = prs.slide_layouts[6]
    p16_img = assets_dir / "page16_top_photos.png"
    tiles = assets_dir / "tiles"

    # SLIDE 1: Welcome & Color Touch Roll Call (5 min | A1 LOW-TEXT!)
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, PLUM)
    add_badge(s1, "FUN SKILLS 3  •  PAGE 16  •  5 MIN", TEAL, width=Inches(4.0))
    add_header(s1, "Cool Clothes!", "Open to Page 16   •   Touch 1 Color!", dark=True)
    for i, (num, title, tk, col, bg) in enumerate([
        ("1", "PAGE 16", "p16_clown.png", TEAL, TEAL_BG),
        ("2", "PENCIL + COLORS", "r1c3.png", BLUE, SKY_BG),
        ("3", "NAME + COLOR!", "r2c3.png", CORAL, CORAL_BG),
    ]):
        x = Inches(0.55 + i * 4.18)
        add_card(s1, x, Inches(2.20), Inches(3.92), Inches(4.65), fill=bg, border=col, border_pt=3.0)
        add_pill(s1, num, x + Inches(1.46), Inches(2.42), Inches(1.0), Inches(0.74), fill=col, font_pt=28)
        add_fit_picture(s1, tiles / tk, x + Inches(0.86), Inches(3.32), Inches(2.20), Inches(2.10), border=None)
        add_pill(s1, title, x + Inches(0.28), Inches(5.65), Inches(3.36), Inches(0.84), fill=col, font_pt=23)
    add_notes(s1, (
        "SLIDE 1 — COLOR TOUCH ROLL CALL (16:20-16:25 | 8-10 A1 STUDENTS)\n"
        "• Zero long text! Point to Page 16, pencils, and tap COLOR TOUCH in the HTML5 Smartboard App!\n"
        "• Each child says their NAME + touches a color on their clothes!"
    ))

    # SLIDE 2: Mystery Picture Riddles! (Pure Letters + Pictures!)
    s2 = prs.slides.add_slide(blank)
    set_bg(s2)
    add_badge(s2, "WARM-UP GAME  •  MYSTERY PICTURE!  •  5 MIN", AMBER, width=Inches(4.7))
    add_header(s2, "Mystery Picture!", "Look at the letter -> Shout the word!")
    riddles = [
        ("S...", "SOCKS!", "socks_icon.png", PURPLE, PURPLE_BG),
        ("H...", "HAT!", "r3c4.png", TEAL, TEAL_BG),
        ("B...", "BOOTS!", "r2c1.png", BLUE, SKY_BG),
        ("J...", "JACKET!", "r1c3.png", CORAL, CORAL_BG),
    ]
    clicks2 = []
    for i, (ltr, word, tk, col, bg) in enumerate(riddles):
        x = Inches(0.55 + i * 3.12)
        add_card(s2, x, Inches(2.15), Inches(2.88), Inches(4.20), fill=bg, border=col, border_pt=2.8)
        add_pill(s2, ltr, x + Inches(0.74), Inches(2.38), Inches(1.40), Inches(0.78), fill=col, font_pt=30)
        pic, _ = add_fit_picture(s2, tiles / tk, x + Inches(0.44), Inches(3.32), Inches(2.00), Inches(1.85), border=None)
        wp = add_pill(s2, word, x + Inches(0.24), Inches(5.32), Inches(2.40), Inches(0.76), fill=col, font_pt=24, border=YELLOW)
        clicks2.append([pic, wp])
    add_pill(s2, "COUNT ALL THE SOCKS IN THE ROOM! (8 kids = 16  |  10 kids = 20!)", Inches(0.55), Inches(6.50), Inches(12.23), Inches(0.68), fill=PLUM, font_pt=19, border=YELLOW)
    add_click_animations(s2, clicks2)
    add_notes(s2, "SLIDE 2 — MYSTERY PICTURE + ROOM SOCK COUNT (5 mins)\n• Click 1-4 -> SOCKS! HAT! BOOTS! JACKET! Use [+2] Sock Counter in HTML5!")

    # SLIDE 3: Page 16 Activity 1 — Finger Vote! (Picture-Only Questions!)
    s3 = prs.slides.add_slide(blank)
    set_bg(s3)
    add_badge(s3, "PAGE 16  •  ACT 1  •  FINGER VOTE!  •  6 MIN", PURPLE, width=Inches(4.5))
    add_header(s3, "Finger Vote! 1 - 2 - 3 - 4", "Hold up 1, 2, 3, or 4 fingers!")
    add_fit_picture(s3, p16_img, Inches(0.55), Inches(1.94), Inches(5.75), Inches(5.12), border=PURPLE, border_pt=2.6)

    q_items = [
        ("r3c1.png", "cap?", "p16_baseball.png", "4! baseball", PURPLE, PURPLE_BG),
        ("r3c2.png", "helmet?", "p16_hockey.png", "3! hockey", TEAL, TEAL_BG),
        ("r3c4.png", "hat?", "p16_pirate.png", "2! pirate", CORAL, CORAL_BG),
    ]
    clicks3 = []
    for i, (qtk, qlbl, atk, albl, col, bg) in enumerate(q_items):
        y = Inches(1.96 + i * 1.74)
        add_card(s3, Inches(6.55), y, Inches(6.23), Inches(1.56), fill=bg, border=col, border_pt=2.4)
        add_fit_picture(s3, tiles / qtk, Inches(6.75), y + Inches(0.16), Inches(1.20), Inches(1.22), border=None)
        add_pill(s3, qlbl, Inches(8.05), y + Inches(0.42), Inches(1.42), Inches(0.70), fill=WHITE, text_color=col, font_pt=20, border=col)
        apic, _ = add_fit_picture(s3, tiles / atk, Inches(9.62), y + Inches(0.14), Inches(1.18), Inches(1.26), border=col, border_pt=2.0)
        apill = add_pill(s3, albl, Inches(10.88), y + Inches(0.42), Inches(1.74), Inches(0.70), fill=col, font_pt=17)
        clicks3.append([apic, apill])
    add_click_animations(s3, clicks3)
    add_notes(s3, "SLIDE 3 — FINGER VOTE! (Page 16 Act 1 | 6 mins)\n• Point to cap/helmet/hat pictures -> kids hold up 1, 2, 3, or 4 fingers! Click 1-3 to reveal!")

    # SLIDE 4: Page 16 Activity 2 — Match & Freeze Pose!
    s4 = prs.slides.add_slide(blank)
    set_bg(s4)
    add_badge(s4, "PAGE 16  •  ACT 2  •  STATUE FREEZE!  •  5 MIN", TEAL, width=Inches(4.7))
    add_header(s4, "Match & Freeze Pose!", "Draw lines 1-4 <-> A-D   •   FREEZE like the photo!")
    add_fit_picture(s4, p16_img, Inches(0.55), Inches(1.94), Inches(5.75), Inches(5.12), border=TEAL, border_pt=2.6)

    matches = [
        ("1 <-> B", "p16_clown.png", CORAL, CORAL_BG),
        ("2 <-> D", "p16_pirate.png", PURPLE, PURPLE_BG),
        ("3 <-> A", "p16_hockey.png", TEAL, TEAL_BG),
        ("4 <-> C", "p16_baseball.png", BLUE, SKY_BG),
    ]
    clicks4 = []
    for i, (txt, pic, col, bg) in enumerate(matches):
        ci, ri = i % 2, i // 2
        x = Inches(6.55 + ci * 3.18)
        y = Inches(1.96 + ri * 2.15)
        card = add_card(s4, x, y, Inches(3.04), Inches(1.98), fill=bg, border=col, border_pt=2.6)
        im, _ = add_fit_picture(s4, tiles / pic, x + Inches(0.74), y + Inches(0.12), Inches(1.56), Inches(1.18), border=None)
        pl = add_pill(s4, txt, x + Inches(0.32), y + Inches(1.36), Inches(2.40), Inches(0.50), fill=col, font_pt=20)
        clicks4.append([card, im, pl])
    add_pill(s4, "FREEZE POSE!  Stand up & copy the photo!", Inches(6.55), Inches(6.28), Inches(6.23), Inches(0.76), fill=PLUM, font_pt=21, border=YELLOW)
    add_click_animations(s4, clicks4)
    add_notes(s4, "SLIDE 4 — STATUE FREEZE MATCH (Page 16 Act 2 | 5 mins)\n• Kids draw lines 1-4 to A-D, then stand up and FREEZE in each photo's pose! Click 1-4 to reveal!")
