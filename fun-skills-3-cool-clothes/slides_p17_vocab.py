"""Slides 8-9: Page 17 Picture-First Flashcard Grids (Real Cropped Textbook Tiles)."""

from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt
from theme import (
    AMBER, AMBER_BG, BLUE, CORAL, CORAL_BG, NAVY, PLUM, PURPLE, PURPLE_BG,
    TEAL, TEAL_BG, WHITE,
    add_badge, add_card, add_fit_picture, add_header, add_notes, add_pill, set_bg,
)


def _tile_row(slide, tiles_dir, y, h, items, col, bg):
    for i, (tk, word) in enumerate(items):
        x = Inches(0.55 + i * 2.06)
        add_card(slide, x, y, Inches(1.94), h, fill=bg, border=col, border_pt=2.2)
        add_fit_picture(slide, tiles_dir / f"{tk}.png", x + Inches(0.14), y + Inches(0.10), Inches(1.66), h - Inches(0.68), border=None)
        add_pill(slide, word, x + Inches(0.10), y + h - Inches(0.52), Inches(1.74), Inches(0.42), fill=col, font_pt=13)


def build_p17_vocab_slides(prs, assets_dir):
    blank = prs.slide_layouts[6]
    tiles = assets_dir / "tiles"

    # SLIDE 8: Row 1 Outfits (6 Real Cropped Pictures!) + Big Color Bar
    s8 = prs.slides.add_slide(blank)
    set_bg(s8)
    add_badge(s8, "PAGE 17  •  PICTURE FLASHCARDS 1  •  5 MIN", PURPLE, width=Inches(4.6))
    add_header(s8, "Picture Flash! Outfits & Colors", "Point & Shout: COLOR + CLOTHES!")

    row1 = [
        ("r1c1", "blue shirt"), ("r1c2", "white T-shirt"), ("r1c3", "red jacket"),
        ("r1c4", "clown costume"), ("r1c5", "green T-shirt"), ("r1c6", "white jacket"),
    ]
    _tile_row(s8, tiles, Inches(2.05), Inches(3.40), row1, PURPLE, PURPLE_BG)

    add_card(s8, Inches(0.55), Inches(5.78), Inches(12.23), Inches(1.26), fill=WHITE, border=PLUM, border_pt=2.4)
    swatches = [
        ("red", CORAL, WHITE), ("blue", BLUE, WHITE), ("yellow", RGBColor(250, 204, 21), NAVY),
        ("green", RGBColor(22, 163, 74), WHITE), ("pink", RGBColor(236, 72, 153), WHITE),
        ("purple", PURPLE, WHITE), ("orange", RGBColor(234, 88, 12), WHITE),
        ("brown", RGBColor(146, 64, 14), WHITE), ("black", NAVY, WHITE), ("white", WHITE, NAVY),
    ]
    for i, (name, bg, fg) in enumerate(swatches):
        bdr = NAVY if name == "white" else None
        add_pill(s8, name, Inches(0.72 + i * 1.19), Inches(6.14), Inches(1.10), Inches(0.58), fill=bg, text_color=fg, font_pt=14.5, border=bdr)

    add_notes(s8, (
        "SLIDE 8 — PICTURE FLASH 1 (16:58-17:03 | 5 mins | A1 PICTURE-FIRST)\n"
        "• Zero wall of text! Point to each cropped textbook picture -> kids shout 'red jacket!' etc.\n"
        "• In the Offline HTML5 Smartboard App, use the '⚡ ZAP ONE!' memory game button!"
    ))

    # SLIDE 9: Rows 2, 3, 4 (18 Real Cropped Pictures + 2-Word Labels!)
    s9 = prs.slides.add_slide(blank)
    set_bg(s9)
    add_badge(s9, "PAGE 17  •  PICTURE FLASHCARDS 2  •  5 MIN", TEAL, width=Inches(4.6))
    add_header(s9, "Picture Flash! Shoes, Hats & Props", "Point & Shout: 2 words!")

    _tile_row(s9, tiles, Inches(1.92), Inches(1.62), [
        ("r2c1", "brown boots"), ("r2c2", "purple shoes"), ("r2c3", "pink shoes"),
        ("r2c4", "yellow boots"), ("r2c5", "red boots"), ("r2c6", "ice skates"),
    ], CORAL, CORAL_BG)
    _tile_row(s9, tiles, Inches(3.68), Inches(1.62), [
        ("r3c1", "black cap"), ("r3c2", "blue helmet"), ("r3c3", "red helmet"),
        ("r3c4", "pirate hat"), ("r3c5", "red hat"), ("r3c6", "chef's hat"),
    ], TEAL, TEAL_BG)
    _tile_row(s9, tiles, Inches(5.44), Inches(1.62), [
        ("r4c1", "brown bag"), ("r4c2", "red scarf"), ("r4c3", "yellow bag"),
        ("r4c4", "red bag"), ("r4c5", "bat & ball"), ("r4c6", "skateboard"),
    ], AMBER, AMBER_BG)
    add_notes(s9, (
        "SLIDE 9 — PICTURE FLASH 2 (17:03-17:08 | 5 mins | A1 PICTURE-FIRST)\n"
        "• Every single item from Page 17 shown as its actual picture + 2 words!\n"
        "• Point randomly & play speed shout-outs (or use tabbed '⚡ ZAP ONE!' in HTML5 Smartboard App!)."
    ))
