"""Slides 8-9: Page 17 Pre-Teaching Word Bank (Split cleanly into 2 readable screens)."""

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt
from theme import (
    AMBER, AMBER_BG, BLUE, CORAL, CORAL_BG, NAVY, PLUM, PURPLE, PURPLE_BG,
    SKY_BG, TEAL, TEAL_BG, WHITE,
    add_badge, add_card, add_header, add_notes, add_pill, set_bg,
)


def _add_numbered_list(slide, x, y, w, h, title, items, col, bg, font_pt=19):
    card = add_card(slide, x, y, w, h, fill=bg, border=col, border_pt=2.5)
    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.22)
    tf.margin_top = Inches(0.16)
    p0 = tf.paragraphs[0]
    r0 = p0.add_run()
    r0.text = title
    r0.font.name, r0.font.size, r0.font.bold, r0.font.color.rgb = "Segoe UI", Pt(20), True, col
    for item in items:
        p = tf.add_paragraph()
        p.space_before = Pt(9)
        r = p.add_run()
        r.text = item
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(font_pt), True, NAVY


def build_p17_vocab_slides(prs):
    blank = prs.slide_layouts[6]

    # SLIDE 8: Word Bank Part 1 — Throw 1 Outfits & Colors (16:58-17:03 | 5 min)
    s8 = prs.slides.add_slide(blank)
    set_bg(s8)
    add_badge(s8, "PAGE 17 WORD BANK  •  PART 1 OF 2  •  5 MIN", PURPLE, width=Inches(4.7))
    add_header(s8, "Word Bank 1: Outfits & Colors!", "Point to Throw 1 on Page 17. Say COLOR + CLOTHING ITEM!")

    _add_numbered_list(
        s8, Inches(0.55), Inches(1.95), Inches(6.00), Inches(3.70),
        "THROW 1 — Outfits (Dice 1 to 3):",
        [
            "1.  blue and yellow hockey shirt & trousers",
            "2.  white sports T-shirt & shorts",
            "3.  red pirate jacket",
        ],
        PURPLE, PURPLE_BG, font_pt=20,
    )
    _add_numbered_list(
        s8, Inches(6.78), Inches(1.95), Inches(6.00), Inches(3.70),
        "THROW 1 — Outfits (Dice 4 to 6):",
        [
            "4.  green and purple clown costume",
            "5.  green T-shirt & black shorts",
            "6.  white jacket & black-and-white trousers",
        ],
        BLUE, SKY_BG, font_pt=20,
    )

    # Colors Box across bottom
    cbox = add_card(s8, Inches(0.55), Inches(5.88), Inches(12.23), Inches(1.22), fill=WHITE, border=PLUM, border_pt=2.4)
    tb = s8.shapes.add_textbox(Inches(0.75), Inches(5.96), Inches(11.8), Inches(0.36))
    r = tb.text_frame.paragraphs[0].add_run()
    r.text = "COLORS BOX — Always add a COLOR word before the clothing item!"
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(15), True, PLUM

    swatches = [
        ("red", CORAL, WHITE), ("blue", BLUE, WHITE), ("yellow", (250, 204, 21), NAVY),
        ("green", (22, 163, 74), WHITE), ("pink", (236, 72, 153), WHITE),
        ("purple", PURPLE, WHITE), ("orange", (234, 88, 12), WHITE),
        ("brown", (146, 64, 14), WHITE), ("black", NAVY, WHITE), ("white", WHITE, NAVY),
    ]
    from pptx.dml.color import RGBColor
    for i, (name, bg, fg) in enumerate(swatches):
        bg_rgb = bg if isinstance(bg, RGBColor) else RGBColor(*bg)
        bdr = NAVY if name == "white" else None
        add_pill(s8, name, Inches(0.72 + i * 1.19), Inches(6.40), Inches(1.10), Inches(0.52), fill=bg_rgb, text_color=fg, font_pt=14, border=bdr)

    add_notes(s8, (
        "SLIDE 8 — PAGE 17 WORD BANK, PART 1 (16:58-17:03 | 5 mins)\n"
        "• CRITICAL SUB-NOTES STEP: Before rolling dice in Activity 5, drill the Page 17 pictures\n"
        "  with color words! Splitting the word bank into 2 clean slides prevents overload.\n"
        "• DRILL THROW 1 (3 mins): Point to Row 1 squares 1-6 in the book.\n"
        "  Say: 'Number 3 — what is it?' -> Class repeats: 'A RED PIRATE JACKET!'\n"
        "  Point to Colors Box: quick choral chant of all 10 colors!"
    ))

    # SLIDE 9: Word Bank Part 2 — Throws 2, 3 & 4 (17:03-17:08 | 5 min)
    s9 = prs.slides.add_slide(blank)
    set_bg(s9)
    add_badge(s9, "PAGE 17 WORD BANK  •  PART 2 OF 2  •  5 MIN", TEAL, width=Inches(4.7))
    add_header(s9, "Word Bank 2: Shoes, Hats & Props!", "Read and repeat Throws 2, 3, and 4 before we roll!")

    _add_numbered_list(
        s9, Inches(0.55), Inches(1.95), Inches(3.92), Inches(5.10),
        "THROW 2: Shoes & Boots",
        [
            "1. brown cowboy boots",
            "2. purple dance shoes",
            "3. pink clown shoes",
            "4. yellow boots",
            "5. red football boots",
            "6. white ice skates",
        ],
        CORAL, CORAL_BG, font_pt=18,
    )
    _add_numbered_list(
        s9, Inches(4.71), Inches(1.95), Inches(3.92), Inches(5.10),
        "THROW 3: Hats & Helmets",
        [
            "1. black baseball cap",
            "2. blue helmet",
            "3. red sports helmet",
            "4. black pirate hat",
            "5. red spotted hat",
            "6. white chef's hat",
        ],
        TEAL, TEAL_BG, font_pt=18,
    )
    _add_numbered_list(
        s9, Inches(8.87), Inches(1.95), Inches(3.92), Inches(5.10),
        "THROW 4: Bags & Props",
        [
            "1. brown bag",
            "2. red scarf",
            "3. yellow backpack",
            "4. red sports bag",
            "5. baseball bat & ball",
            "6. skateboard",
        ],
        AMBER, AMBER_BG, font_pt=18,
    )
    add_notes(s9, (
        "SLIDE 9 — PAGE 17 WORD BANK, PART 2 (17:03-17:08 | 5 mins)\n"
        "• DRILL THROWS 2, 3 & 4 (4 mins): Point down each column on Page 17 and have the whole\n"
        "  class chant 'color + item' together:\n"
        "  - 'Throw 2, number 3?' -> 'PINK CLOWN SHOES!'  'Number 6?' -> 'WHITE ICE SKATES!'\n"
        "  - 'Throw 3, number 4?' -> 'BLACK PIRATE HAT!'  'Number 6?' -> 'WHITE CHEF'S HAT!'\n"
        "  - 'Throw 4, number 3?' -> 'YELLOW BACKPACK!'   'Number 6?' -> 'SKATEBOARD!'\n"
        "• QUICK GAME (1 min): Call out 'Throw 2, number 5!' -> first student to shout 'red football boots!' wins a point!"
    ))
