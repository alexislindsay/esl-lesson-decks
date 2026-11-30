"""Slides 10-11: Page 17 Activity 5 Teacher Demo Roll (3-2-1-6) & Live Class Dice Game."""

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt
from ooxml_anim import add_click_animations
from theme import (
    AMBER, AMBER_BG, BLUE, CORAL, CORAL_BG, NAVY, PLUM, PURPLE, PURPLE_BG,
    SKY_BG, TEAL, TEAL_BG, WHITE, YELLOW,
    add_badge, add_card, add_fit_picture, add_header, add_notes, add_pill, set_bg,
)

# Verified pixel-exact 4x6 grid fractions on assets/page17_dice_grid.png
GRID_X0, GRID_X1 = 0.130, 0.898
GRID_Y0, GRID_Y1 = 0.295, 0.960


def _add_grid_highlights(slide, box, rolls):
    """Draw transparent colored highlight frames on (row, col) squares of Page 17 grid."""
    gx, gy, gw, gh = box
    cw = gw * (GRID_X1 - GRID_X0) / 6.0
    ch = gh * (GRID_Y1 - GRID_Y0) / 4.0
    frames = []
    for row_i, die_val, col in rolls:
        rx = int(gx + gw * GRID_X0 + (die_val - 1) * cw)
        ry = int(gy + gh * GRID_Y0 + row_i * ch)
        hi = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, rx, ry, int(cw), int(ch))
        hi.adjustments[0] = 0.14
        hi.shadow.inherit = False
        hi.fill.background()
        hi.line.color.rgb = col
        hi.line.width = Pt(4.5)
        frames.append(hi)
    return frames


def _add_story_card(slide, left, top, w, h, heading, parts):
    card = add_card(slide, left, top, w, h, fill=WHITE, border=BLUE, border_pt=2.6)
    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.24)
    tf.margin_top = Inches(0.20)
    p0 = tf.paragraphs[0]
    r0 = p0.add_run()
    r0.text = heading
    r0.font.name, r0.font.size, r0.font.bold, r0.font.color.rgb = "Segoe UI", Pt(20), True, BLUE
    p1 = tf.add_paragraph()
    p1.space_before = Pt(12)
    for txt, col, bold in parts:
        r = p1.add_run()
        r.text = txt
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(19.5), bold, col
    return card


def build_p17_dice_slides(prs, assets_dir):
    blank = prs.slide_layouts[6]
    p17_img = assets_dir / "page17_dice_grid.png"

    # SLIDE 10: Activity 5A — Teacher Demo Roll (3-2-1-6) (17:08-17:13 | 5 min)
    s10 = prs.slides.add_slide(blank)
    set_bg(s10)
    add_badge(s10, "PAGE 17  •  ACTIVITY 5 DEMO  •  5 MIN", CORAL, width=Inches(4.2))
    add_header(s10, "Activity 5: Watch the Teacher Demo!", "Click 1-4 to highlight our sample roll (3 - 2 - 1 - 6) on Page 17!")

    _, box10 = add_fit_picture(s10, p17_img, Inches(0.55), Inches(1.90), Inches(7.55), Inches(5.18), border=PURPLE, border_pt=2.5)
    demo_rolls = [(0, 3, PURPLE), (1, 2, CORAL), (2, 1, TEAL), (3, 6, AMBER)]
    hi10 = _add_grid_highlights(s10, box10, demo_rolls)

    # Top-right dice pills
    dcard = add_card(s10, Inches(8.35), Inches(1.90), Inches(4.43), Inches(1.42), fill=PLUM, border=YELLOW, border_pt=2.4)
    tb = s10.shapes.add_textbox(Inches(8.55), Inches(1.98), Inches(4.0), Inches(0.35))
    r = tb.text_frame.paragraphs[0].add_run()
    r.text = "Teacher's Book Demo (Click 1 -> 4):"
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(15), True, YELLOW
    clicks10 = []
    for i, ((_, val, col), hi) in enumerate(zip(demo_rolls, hi10)):
        pill = add_pill(s10, f"T{i+1}: {val}", Inches(8.52 + i * 1.04), Inches(2.42), Inches(0.96), Inches(0.74), fill=col, font_pt=17, border=WHITE)
        clicks10.append([hi, pill])

    _add_story_card(
        s10, Inches(8.35), Inches(3.52), Inches(4.43), Inches(3.56),
        "Party Story Model (Page 17):",
        [
            ("For the party last Saturday, I put on my ", NAVY, False),
            ("red pirate jacket", PURPLE, True),
            (" and my ", NAVY, False),
            ("purple dance shoes", CORAL, True),
            (". Then, I put my ", NAVY, False),
            ("black baseball cap", TEAL, True),
            (" on my head. I had my ", NAVY, False),
            ("skateboard", AMBER, True),
            (" with me. At the party, my friends were very surprised!", NAVY, False),
        ],
    )
    add_click_animations(s10, clicks10)
    add_notes(s10, (
        "SLIDE 10 — ACTIVITY 5 TEACHER DEMO ROLL (17:08-17:13 | 5 mins)\n"
        "• STEP-BY-STEP DEMO (Teacher's Book exact example 3-2-1-6):\n"
        "  - Click 1 (T1=3): 'Throw 1 is 3! Look at row 1, box 3 -> red pirate jacket!'\n"
        "  - Click 2 (T2=2): 'Throw 2 is 2! Row 2, box 2 -> purple dance shoes!'\n"
        "  - Click 3 (T3=1): 'Throw 3 is 1! Row 3, box 1 -> black baseball cap!'\n"
        "  - Click 4 (T4=6): 'Throw 4 is 6! Row 4, box 6 -> skateboard!'\n"
        "• Read the completed Party Story aloud dramatically! Make them laugh at the silly outfit!\n"
        "• CHECK UNDERSTANDING: 'Capito? Quattro lanci — uno per ogni riga!' Now click to Slide 11!"
    ))

    # SLIDE 11: Activity 5B — Your Turn! Roll & Write! (17:13-17:25 | 12 min)
    s11 = prs.slides.add_slide(blank)
    set_bg(s11)
    add_badge(s11, "PAGE 17  •  ACTIVITY 5 LIVE ROLL & WRITE  •  12 MIN", TEAL, width=Inches(5.2))
    add_header(s11, "Your Turn! Roll 4 Times & Write Your Story!", "Say COLOR + ITEM for every roll, then write it on Page 17!")

    _, box11 = add_fit_picture(s11, p17_img, Inches(0.55), Inches(1.90), Inches(7.55), Inches(5.18), border=TEAL, border_pt=2.5)
    bonus_rolls = [(0, 4, PURPLE), (1, 3, CORAL), (2, 4, TEAL), (3, 5, AMBER)]
    hi11 = _add_grid_highlights(s11, box11, bonus_rolls)

    # Rules box
    rcard = add_card(s11, Inches(8.35), Inches(1.90), Inches(4.43), Inches(1.75), fill=AMBER_BG, border=AMBER, border_pt=2.4)
    tf = rcard.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.20)
    tf.margin_top = Inches(0.14)
    r0 = tf.paragraphs[0].add_run()
    r0.text = "HOW TO PLAY (Groups of 3-4):"
    r0.font.name, r0.font.size, r0.font.bold, r0.font.color.rgb = "Segoe UI", Pt(17), True, AMBER
    for line in [
        "1. Roll 1-6 for Throw 1, 2, 3, and 4.",
        "2. Say the COLOR + ITEM aloud!",
        "3. Write your 4 items on Page 17.",
    ]:
        p = tf.add_paragraph()
        p.space_before = Pt(4)
        r = p.add_run()
        r.text = line
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(15.5), True, NAVY

    # Bonus Roll #2 story reveal (Click 1-4)
    story2 = _add_story_card(
        s11, Inches(8.35), Inches(3.82), Inches(4.43), Inches(3.26),
        "Bonus Roll #2 (4 - 3 - 4 - 5):",
        [
            ("For the party last Saturday, I put on my ", NAVY, False),
            ("clown costume", PURPLE, True),
            (" and ", NAVY, False),
            ("pink clown shoes", CORAL, True),
            (". Then, I put my ", NAVY, False),
            ("black pirate hat", TEAL, True),
            (" on my head. I had my ", NAVY, False),
            ("baseball bat & ball", AMBER, True),
            (" with me!", NAVY, False),
        ],
    )
    add_click_animations(s11, [[hi11[0]], [hi11[1]], [hi11[2]], [hi11[3], story2]])
    add_notes(s11, (
        "SLIDE 11 — ACTIVITY 5 LIVE ROLL & WRITE (17:13-17:25 | 12 mins)\n"
        "• HTML5 PRESENTER TIP: On this slide in the HTML5 Presenter, use the LIVE clickable 1-6\n"
        "  digital dice button to roll fresh random outfits for each group or the whole class!\n"
        "• PPTX / LIBREOFFICE TIP: If using PPTX without physical dice, click 1-4 to roll a hilarious\n"
        "  2nd outfit (4-3-4-5: clown costume, pink clown shoes, black pirate hat, baseball bat & ball),\n"
        "  OR let students pick/call out random numbers 1-6 for their partner!\n"
        "• EXTRA SUPPORT (Teacher's Book): Classmates in each group help each other spell & name items.\n"
        "• CIRCULATE & MONITOR: Check spelling of color + clothing words on the Page 17 lines!"
    ))
