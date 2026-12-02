"""Slides 10-11: Page 17 Picture-First Dice Demo (3-2-1-6) & Live Spotlight Dice."""

from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt
from ooxml_anim import add_click_animations
from theme import (
    AMBER, AMBER_BG, BLUE, CORAL, CORAL_BG, NAVY, PLUM, PURPLE, PURPLE_BG,
    TEAL, TEAL_BG, WHITE, YELLOW,
    add_badge, add_card, add_fit_picture, add_header, add_notes, add_pill, set_bg,
)

GRID_X0, GRID_X1 = 0.130, 0.898
GRID_Y0, GRID_Y1 = 0.295, 0.960


def _add_grid_highlights(slide, box, rolls):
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


def _build_visual_slots(slide, tiles_dir, slot_items):
    """2x2 visual outfit picture slots (zero paragraphs — picture + 2-word label!)."""
    groups = []
    for i, (num, tk, word, col, bg) in enumerate(slot_items):
        ci, ri = i % 2, i // 2
        x = Inches(8.35 + ci * 2.26)
        y = Inches(2.96 + ri * 2.08)
        card = add_card(slide, x, y, Inches(2.14), Inches(1.96), fill=bg, border=col, border_pt=2.6)
        pic, _ = add_fit_picture(slide, tiles_dir / f"{tk}.png", x + Inches(0.24), y + Inches(0.14), Inches(1.66), Inches(1.12), border=None)
        lbl = add_pill(slide, f"#{num}  {word}", x + Inches(0.10), y + Inches(1.36), Inches(1.94), Inches(0.46), fill=col, font_pt=14)
        groups.append([card, pic, lbl])
    return groups


def build_p17_dice_slides(prs, assets_dir):
    blank = prs.slide_layouts[6]
    p17_img = assets_dir / "page17_dice_grid.png"
    tiles = assets_dir / "tiles"

    # SLIDE 10: Activity 5A — Visual Picture Dice Demo (3 - 2 - 1 - 6)
    s10 = prs.slides.add_slide(blank)
    set_bg(s10)
    add_badge(s10, "PAGE 17  •  VISUAL DEMO ROLL  •  5 MIN", CORAL, width=Inches(4.3))
    add_header(s10, "Watch the Dice! (3 - 2 - 1 - 6)", "Click 1-4 -> Watch the picture pop in!")

    _, box10 = add_fit_picture(s10, p17_img, Inches(0.55), Inches(1.90), Inches(7.55), Inches(5.18), border=PURPLE, border_pt=2.5)
    demo_rolls = [(0, 3, PURPLE), (1, 2, CORAL), (2, 1, TEAL), (3, 6, AMBER)]
    hi10 = _add_grid_highlights(s10, box10, demo_rolls)

    add_card(s10, Inches(8.35), Inches(1.90), Inches(4.43), Inches(0.92), fill=PLUM, border=YELLOW, border_pt=2.4)
    dice_pills = [add_pill(s10, f"T{i+1}: {v}", Inches(8.52 + i * 1.04), Inches(2.04), Inches(0.96), Inches(0.64), fill=col, font_pt=17, border=WHITE) for i, (_, v, col) in enumerate(demo_rolls)]
    slot_grps = _build_visual_slots(s10, tiles, [
        (3, "r1c3", "red jacket", PURPLE, PURPLE_BG),
        (2, "r2c2", "purple shoes", CORAL, CORAL_BG),
        (1, "r3c1", "black cap", TEAL, TEAL_BG),
        (6, "r4c6", "skateboard", AMBER, AMBER_BG),
    ])
    add_click_animations(s10, [[hi10[i], dice_pills[i]] + slot_grps[i] for i in range(4)])
    add_notes(s10, (
        "SLIDE 10 — VISUAL DICE DEMO (17:08-17:13 | 5 mins | A1 LOW-TEXT)\n"
        "• Zero reading! Click 1-4 -> each picture + 2-word label pops right in!\n"
        "• In the Offline HTML5 Smartboard App, an animated 3D pop-up die tumbles across the screen!"
    ))

    # SLIDE 11: Activity 5B — Shout STOP! Live Spotlight Dice (8-10 Kids)
    s11 = prs.slides.add_slide(blank)
    set_bg(s11)
    add_badge(s11, "PAGE 17  •  SHOUT STOP! DICE  •  12 MIN", TEAL, width=Inches(4.3))
    add_header(s11, "Shout STOP! Roll Your Outfit!", "Roll 4 times -> Shout 2 words -> Write on Page 17!")

    _, box11 = add_fit_picture(s11, p17_img, Inches(0.55), Inches(1.90), Inches(7.55), Inches(5.18), border=TEAL, border_pt=2.5)
    bonus_rolls = [(0, 4, PURPLE), (1, 3, CORAL), (2, 4, TEAL), (3, 5, AMBER)]
    hi11 = _add_grid_highlights(s11, box11, bonus_rolls)

    add_pill(s11, "OPEN HTML5 FOR LIVE 3D SPIN DICE!", Inches(8.35), Inches(1.90), Inches(4.43), Inches(0.92), fill=PLUM, text_color=YELLOW, font_pt=16, border=YELLOW)
    slot_grps2 = _build_visual_slots(s11, tiles, [
        (4, "r1c4", "clown costume", PURPLE, PURPLE_BG),
        (3, "r2c3", "pink shoes", CORAL, CORAL_BG),
        (4, "r3c4", "pirate hat", TEAL, TEAL_BG),
        (5, "r4c5", "bat & ball", AMBER, AMBER_BG),
    ])
    add_click_animations(s11, [[hi11[i]] + slot_grps2[i] for i in range(4)])
    add_notes(s11, (
        "SLIDE 11 — SHOUT STOP! SPOTLIGHT DICE (17:13-17:25 | 8-10 STUDENTS)\n"
        "• Open the USB Offline HTML5 file in Chrome on the Smartboard for the live 3D tumbling die!\n"
        "• Kids shout 'STOP!' from their seats -> picture + 2-word spelling pops in!"
    ))
