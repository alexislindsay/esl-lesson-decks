"""Slides 12-17: Animated Brown-Hand Drawing GIF, Runway, Picture Odd One Out, Weather, Spy & Exit."""

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt
from ooxml_anim import add_click_animations
from theme import (
    AMBER, AMBER_BG, BLUE, CORAL, CORAL_BG, NAVY, PLUM, PURPLE, PURPLE_BG,
    SKY_BG, TEAL, TEAL_BG, WHITE, YELLOW,
    add_badge, add_card, add_fit_picture, add_header, add_notes, add_pill, set_bg,
)


def build_p17_wrap_slides(prs, assets_dir):
    blank = prs.slide_layouts[6]
    tiles = assets_dir / "tiles"

    # SLIDE 12: Activity 6A — WATCH & DRAW! (Embedded Looping Brown Woman's Hand GIF!)
    s12 = prs.slides.add_slide(blank)
    set_bg(s12)
    add_badge(s12, "PAGE 17  •  WATCH & DRAW!  •  10 MIN", AMBER, width=Inches(4.1))
    add_header(s12, "Watch & Draw!", "1. Draw   ->   2. Color   ->   3. Label!")

    # Embed real looping animated GIF of brown woman's hand drawing & labeling!
    add_fit_picture(s12, assets_dir / "drawing_demo.gif", Inches(2.20), Inches(1.86), Inches(8.93), Inches(4.02), border=PURPLE, border_pt=3.0)

    # Bottom visual picture->word spelling strip (zero long text!)
    strip = [
        ("r1c3", "jacket"), ("r2c3", "shoes"), ("r2c1", "boots"), ("r3c1", "cap"),
        ("r3c4", "hat"), ("r3c2", "helmet"), ("r4c3", "bag"), ("r4c6", "skateboard"),
    ]
    for i, (tk, word) in enumerate(strip):
        x = Inches(0.55 + i * 1.54)
        add_card(s12, x, Inches(6.02), Inches(1.44), Inches(1.12), fill=WHITE, border=TEAL, border_pt=2.0)
        add_fit_picture(s12, tiles / f"{tk}.png", x + Inches(0.26), Inches(6.08), Inches(0.92), Inches(0.62), border=None)
        add_pill(s12, word, x + Inches(0.06), Inches(6.74), Inches(1.32), Inches(0.32), fill=TEAL, font_pt=11.5)
    add_notes(s12, (
        "SLIDE 12 — WATCH & DRAW! (17:25-17:35 | 10 mins | ZERO TEXT INSTRUCTIONS!)\n"
        "• Play Slide Show mode (or the Offline HTML5 Smartboard app!) so the brown woman's hand\n"
        "  drawing animation loops continuously: Draw -> Color -> Arrows + Labels!\n"
        "• Kids match pictures on the bottom strip to copy spellings onto their own drawings."
    ))

    # SLIDE 13: Activity 6B — Fashion Runway! (Minimal A1 Visual Cues)
    s13 = prs.slides.add_slide(blank)
    set_bg(s13)
    add_badge(s13, "PAGE 17  •  FASHION RUNWAY!  •  6 MIN", CORAL, width=Inches(4.3))
    add_header(s13, "Fashion Runway!", "All 8-10 kids walk & show!")

    add_pill(s13, "SAY:   \"My red jacket!   My pink shoes!\"", Inches(0.55), Inches(1.96), Inches(12.23), Inches(0.95), fill=PLUM, text_color=WHITE, font_pt=26, border=YELLOW)
    cards13 = [
        ("1. WALK!", "Show your picture!", BLUE, SKY_BG),
        ("2. ME TOO!", "Same item? Hands up!", TEAL, TEAL_BG),
        ("3. CLAP!", "Funniest outfit wins!", CORAL, CORAL_BG),
    ]
    for i, (h, t, col, bg) in enumerate(cards13):
        x = Inches(0.55 + i * 4.18)
        c = add_card(s13, x, Inches(3.25), Inches(3.92), Inches(3.75), fill=bg, border=col, border_pt=2.8, anchor=MSO_ANCHOR.MIDDLE)
        tf = c.text_frame
        tf.word_wrap = True
        p0 = tf.paragraphs[0]
        p0.alignment = PP_ALIGN.CENTER
        r0 = p0.add_run()
        r0.text = h
        r0.font.name, r0.font.size, r0.font.bold, r0.font.color.rgb = "Segoe UI", Pt(30), True, col
        p1 = tf.add_paragraph()
        p1.alignment = PP_ALIGN.CENTER
        p1.space_before = Pt(14)
        r1 = p1.add_run()
        r1.text = t
        r1.font.name, r1.font.size, r1.font.bold, r1.font.color.rgb = "Segoe UI", Pt(22), True, NAVY
    add_notes(s13, "SLIDE 13 — FASHION RUNWAY! (6 mins | 8-10 kids)\n• Every child walks between desks holding up their drawing & names 2-4 items! Use Clap Meter in HTML5!")

    # SLIDE 14: 4 Corners Picture Odd One Out! (PURE PICTURES!)
    s14 = prs.slides.add_slide(blank)
    set_bg(s14)
    add_badge(s14, "4 CORNERS GAME  •  ODD ONE OUT!  •  4 MIN", PURPLE, width=Inches(4.6))
    add_header(s14, "Odd One Out! 1 - 2 - 3 - 4", "Hold up 1, 2, 3, or 4 fingers!")

    rows14 = [
        (["r3c1", "r3c4", "r3c2", "r2c1"], "4! BOOTS (FEET!)", PURPLE, PURPLE_BG),
        (["r2c2", "r4c3", "r2c6", "r2c3"], "2! BAG (NOT FEET!)", TEAL, TEAL_BG),
        (["r1c3", "r1c4", "r4c6", "r1c1"], "3! SKATEBOARD!", CORAL, CORAL_BG),
    ]
    clicks14 = []
    for ri, (pks, ans, col, bg) in enumerate(rows14):
        y = Inches(1.94 + ri * 1.74)
        for j, pk in enumerate(pks):
            x = Inches(0.55 + j * 2.02)
            add_card(s14, x, y, Inches(1.88), Inches(1.54), fill=bg, border=col, border_pt=2.2)
            add_fit_picture(s14, tiles / f"{pk}.png", x + Inches(0.24), y + Inches(0.10), Inches(1.40), Inches(1.06), border=None)
            add_pill(s14, str(j + 1), x + Inches(0.62), y + Inches(1.16), Inches(0.64), Inches(0.32), fill=col, font_pt=13)
        clicks14.append(add_pill(s14, ans, Inches(8.68), y + Inches(0.28), Inches(4.10), Inches(0.98), fill=col, font_pt=20, border=YELLOW))
    add_click_animations(s14, clicks14)
    add_notes(s14, "SLIDE 14 — PURE-PICTURE ODD ONE OUT (Movers Part 3 | 4 mins)\n• Kids hold up 1-4 fingers! Click 1-3 to reveal!")

    # SLIDE 15: Page 17 Activity 7 — Weather Mime!
    s15 = prs.slides.add_slide(blank)
    set_bg(s15)
    add_badge(s15, "PAGE 17  •  WEATHER MIME!  •  3 MIN", TEAL, width=Inches(4.2))
    add_header(s15, "Weather Mime!", "Look -> Shout 1 word -> MIME it!")
    add_fit_picture(s15, assets_dir / "page17_act7_bubbles.png", Inches(1.35), Inches(1.88), Inches(10.63), Inches(2.50), border=TEAL, border_pt=2.4)
    wcards = [("1. COLD!", "coat • scarf • boots", BLUE, SKY_BG), ("2. SUNNY!", "cap • T-shirt • shorts", AMBER, AMBER_BG), ("3. SPORT!", "boots • helmet • skates", CORAL, CORAL_BG)]
    clicks15 = []
    for i, (h, t, col, bg) in enumerate(wcards):
        x = Inches(0.55 + i * 4.18)
        c = add_card(s15, x, Inches(4.62), Inches(3.92), Inches(1.42), fill=bg, border=col, border_pt=2.4, anchor=MSO_ANCHOR.MIDDLE)
        p0 = c.text_frame.paragraphs[0]
        p0.alignment = PP_ALIGN.CENTER
        r0 = p0.add_run()
        r0.text = h
        r0.font.name, r0.font.size, r0.font.bold, r0.font.color.rgb = "Segoe UI", Pt(24), True, col
        p1 = c.text_frame.add_paragraph()
        p1.alignment = PP_ALIGN.CENTER
        r1 = p1.add_run()
        r1.text = t
        r1.font.name, r1.font.size, r1.font.bold, r1.font.color.rgb = "Segoe UI", Pt(18), True, NAVY
        clicks15.append(c)
    add_pill(s15, "BONUS: Page 15 Quick Flip!", Inches(0.55), Inches(6.22), Inches(12.23), Inches(0.80), fill=PLUM, font_pt=20, border=YELLOW)
    add_click_animations(s15, clicks15)
    add_notes(s15, "SLIDE 15 — WEATHER MIME (3 mins)\n• Tap Weather Spinner in HTML5 or Click 1-3 here; kids shiver/mime coat, cap, or football!")

    # SLIDE 16: Spy Eyes! (Visual Fashion Detective)
    s16 = prs.slides.add_slide(blank)
    set_bg(s16)
    add_badge(s16, "BONUS GAME  •  SPY EYES!  •  8-10 KIDS", CORAL, width=Inches(4.3))
    add_header(s16, "Spy Eyes! Who Is It?", "Listen to 3 color + clothes clues -> Guess WHO!")
    clues16 = [("CLUE 1:   COLOR + TOP!", PURPLE), ("CLUE 2:   COLOR + TROUSERS!", BLUE), ("CLUE 3:   COLOR + SHOES!  WHO?!", TEAL)]
    clicks16 = [add_pill(s16, txt, Inches(1.1), Inches(2.10 + i * 1.32), Inches(11.13), Inches(1.06), fill=col, font_pt=28, border=YELLOW) for i, (txt, col) in enumerate(clues16)]
    add_pill(s16, "WINNER = NEXT SPY!", Inches(2.5), Inches(6.14), Inches(8.33), Inches(0.86), fill=PLUM, font_pt=24, border=YELLOW)
    add_click_animations(s16, clicks16)
    add_notes(s16, "SLIDE 16 — VISUAL SPY EYES! (3-5 mins)\n• In the Offline HTML5 Smartboard App, tap Color + Clothing Icons to build clues with ZERO reading!")

    # SLIDE 17: High-Five Flash! Exit Ticket
    s17 = prs.slides.add_slide(blank)
    set_bg(s17, PLUM)
    add_badge(s17, "BYE BYE!  •  17:48 - 17:50", TEAL, width=Inches(3.4))
    add_header(s17, "High-Five Flash!", "Pack up -> Name 1 picture -> HIGH FIVE!", dark=True)
    for i, (h, tk, col, bg) in enumerate([("1. BOOK AWAY", "r4c3", TEAL, TEAL_BG), ("2. PENCILS AWAY", "r4c1", BLUE, SKY_BG), ("3. HIGH FIVE!", "r2c3", CORAL, CORAL_BG)]):
        x = Inches(0.55 + i * 4.18)
        add_card(s17, x, Inches(2.15), Inches(3.92), Inches(4.75), fill=bg, border=col, border_pt=3.0)
        add_fit_picture(s17, tiles / f"{tk}.png", x + Inches(0.76), Inches(2.65), Inches(2.40), Inches(2.35), border=None)
        add_pill(s17, h, x + Inches(0.32), Inches(5.45), Inches(3.28), Inches(0.92), fill=col, font_pt=24)
    add_notes(s17, "SLIDE 17 — HIGH-FIVE FLASH EXIT (17:48-17:50)\n• Use '⚡ FLASH CARD!' in HTML5 for each child on the way out -> Escort to 1st floor bidelli desk!")
