"""Slides 11–12: Page 21 Activity D (Tightly Linked 3-Rule Models + Sport & Science Writing)."""

from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

from ooxml_media import add_click_animations
from theme import (
    AMBER,
    AMBER_BG,
    BG,
    BLUE,
    MINT,
    MINT_BG,
    NAVY,
    PURPLE,
    SKY_BG,
    SLATE,
    WHITE,
    add_badge,
    add_card,
    add_header,
    add_notes,
    set_bg,
)


def build_p21_writing_slides(prs, blank):
    # ==========================================================================
    # SLIDE 11: PAGE 21, ACTIVITY D — 3 SIMPLE MODELS LINKED TO RULES 1–3 (0:58 – 1:04)
    # ==========================================================================
    s11 = prs.slides.add_slide(blank)
    set_bg(s11, BG)
    add_badge(s11, "PAGE 21 • ACTIVITY D • MODELS", PURPLE, width=Inches(3.4))
    add_header(s11, "Page 21, Activity D: 3 Simple Models (Using Our 3 Rules!)", "Notice how each short model uses Rule 1, Rule 2, or Rule 3 from Page 20!")

    models = [
        ("Rule 1 (how to + verb)  •  Music:", BLUE, SKY_BG, [
            ("Your teacher shows you ", NAVY, False), ("how to play", BLUE, True),
            (" the piano.", NAVY, False),
        ]),
        ("Rule 2 (plural nouns + s)  •  Geography:", MINT, MINT_BG, [
            ("In geography, you look at ", NAVY, False), ("maps", MINT, True),
            (" and ", NAVY, False), ("countries", MINT, True), (".", NAVY, False),
        ]),
        ("Rule 3 (good at + -ing)  •  Music:", AMBER, AMBER_BG, [
            ("I am ", NAVY, False), ("good at singing", AMBER, True),
            (" songs.", NAVY, False),
        ]),
    ]
    clicks_s11 = []
    for idx, (label, col, bg_col, runs) in enumerate(models):
        y = Inches(1.98 + idx * 1.32)
        card = add_card(s11, Inches(0.55), y, Inches(12.23), Inches(1.16), bg_col, col, 2.2, radius=0.12, anchor=MSO_ANCHOR.MIDDLE)
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.32)
        p0 = tf.paragraphs[0]
        r_lbl = p0.add_run()
        r_lbl.text = f"{label}   "
        r_lbl.font.name = "Segoe UI"
        r_lbl.font.size = Pt(22)
        r_lbl.font.bold = True
        r_lbl.font.color.rgb = col
        for txt, rcol, bld in runs:
            r = p0.add_run()
            r.text = txt
            r.font.name = "Segoe UI"
            r.font.size = Pt(24)
            r.font.bold = bld
            r.font.color.rgb = rcol
        clicks_s11.append(card)

    starters = add_card(s11, Inches(0.55), Inches(6.02), Inches(12.23), Inches(1.05), NAVY, BLUE, 2.5, radius=0.14, anchor=MSO_ANCHOR.MIDDLE)
    starters.text_frame.word_wrap = True
    ps = starters.text_frame.paragraphs[0]
    ps.alignment = PP_ALIGN.CENTER
    rs1 = ps.add_run()
    rs1.text = "YOUR TOOLKIT:   "
    rs1.font.name = "Segoe UI"
    rs1.font.size = Pt(20)
    rs1.font.bold = True
    rs1.font.color.rgb = RGBColor(253, 224, 71)
    rs2 = ps.add_run()
    rs2.text = "1. shows you how to [verb]    |    2. look at / use [nouns + s]    |    3. good at [-ing]"
    rs2.font.name = "Segoe UI"
    rs2.font.size = Pt(20)
    rs2.font.bold = True
    rs2.font.color.rgb = WHITE

    add_click_animations(s11, clicks_s11)
    add_notes(s11, """
SLIDE 11: PAGE 21, ACTIVITY D — 3 SIMPLE MODELS LINKED TO RULES 1–3 (0:58 – 1:04 | 6 mins)
• DIRECT CONNECTION TO PAGE 20: Point out that these 3 short sentences reuse the EXACT 3 color-coded rules students just mastered!
• PROCEDURE (Clicks 1–3):
  - Click 1 (Blue — Rule 1): "Your teacher shows you HOW TO PLAY the piano." (Plain verb after 'how to'!)
  - Click 2 (Green — Rule 2): "In geography, you look at MAPS and COUNTRIES." (Plural nouns!)
  - Click 3 (Amber — Rule 3): "I am GOOD AT SINGING songs." (-ing after 'good at'!)
• Tell students: "On the next slide, pick ANY 1 or 2 of these frames to write about Sport and Science!"
""")

    # ==========================================================================
    # SLIDE 12: PAGE 21, ACTIVITY D — SPORT & SCIENCE WITH MATCHING WORD BANKS (1:04 – 1:13)
    # ==========================================================================
    s12 = prs.slides.add_slide(blank)
    set_bg(s12, BG)
    add_badge(s12, "PAGE 21 • ACTIVITY D • WRITING", MINT, width=Inches(3.4))
    add_header(s12, "Page 21, Activity D: Write About Sport and Science", "Slot the matching blue, green, or amber words into your 3 frames!")

    prompts = [
        (
            "1. Sport",
            [
                ("Rule 1 (how to + verb):  ", BLUE, "play football • throw a ball"),
                ("Rule 2 (plural nouns):  ", MINT, "balls • team games"),
                ("Rule 3 (good at + -ing):  ", AMBER, "running • jumping"),
            ],
            '"Your teacher shows you how to play football. I am good at running!"',
            MINT,
            MINT_BG,
        ),
        (
            "2. Science",
            [
                ("Rule 1 (how to + verb):  ", BLUE, "do experiments • use a microscope"),
                ("Rule 2 (plural nouns):  ", MINT, "animals • plants • planets"),
                ("Rule 3 (good at + -ing):  ", AMBER, "studying • testing"),
            ],
            '"In science, you do experiments and learn about animals and plants."',
            BLUE,
            SKY_BG,
        ),
    ]
    clicks_s12 = []
    for idx, (title, hint_rows, sample, col, bg_col) in enumerate(prompts):
        x = Inches(0.55 + idx * 6.26)
        pcard = add_card(s12, x, Inches(1.98), Inches(5.96), Inches(2.68), WHITE, col, 2.5, radius=0.08)
        tfp = pcard.text_frame
        tfp.word_wrap = True
        tfp.margin_left = tfp.margin_right = Inches(0.26)
        tfp.margin_top = Inches(0.18)
        pt0 = tfp.paragraphs[0]
        rt0 = pt0.add_run()
        rt0.text = title
        rt0.font.name = "Segoe UI"
        rt0.font.size = Pt(26)
        rt0.font.bold = True
        rt0.font.color.rgb = col

        for lbl, lcol, words in hint_rows:
            ph = tfp.add_paragraph()
            ph.space_before = Pt(8)
            rl = ph.add_run()
            rl.text = lbl
            rl.font.name = "Segoe UI"
            rl.font.size = Pt(16)
            rl.font.bold = True
            rl.font.color.rgb = lcol
            rw = ph.add_run()
            rw.text = words
            rw.font.name = "Segoe UI"
            rw.font.size = Pt(17)
            rw.font.color.rgb = NAVY

        scard = add_card(s12, x, Inches(4.84), Inches(5.96), Inches(2.2), bg_col, col, 2.5, radius=0.08)
        tfs = scard.text_frame
        tfs.word_wrap = True
        tfs.margin_left = tfs.margin_right = Inches(0.26)
        tfs.margin_top = Inches(0.18)
        ps0 = tfs.paragraphs[0]
        rs0 = ps0.add_run()
        rs0.text = f"Sample Answer ({title.split('. ')[1]}):"
        rs0.font.name = "Segoe UI"
        rs0.font.size = Pt(17)
        rs0.font.bold = True
        rs0.font.color.rgb = col

        ps1 = tfs.add_paragraph()
        ps1.space_before = Pt(8)
        rs1 = ps1.add_run()
        rs1.text = sample
        rs1.font.name = "Segoe UI"
        rs1.font.size = Pt(21)
        rs1.font.bold = True
        rs1.font.color.rgb = NAVY
        clicks_s12.append(scard)

    add_click_animations(s12, clicks_s12)
    add_notes(s12, """
SLIDE 12: PAGE 21, ACTIVITY D — YOUR TURN: SPORT & SCIENCE (1:04 – 1:13 | 9 mins)
• PROCEDURE:
  1. Give students 5–6 minutes to write 1–2 short sentences for Sport and Science using the color-coded word banks (Blue = Rule 1, Green = Rule 2, Amber = Rule 3).
  2. Walk around quietly checking that they use plain verbs after 'how to', -s on plural nouns, and -ing after 'good at'.
  3. Click 1 (Sport sample) and Click 2 (Science sample), then invite 2–3 students to read theirs aloud!
• TIMING CHECK: Start Listening Activity E (Slide 13) by 15:43.
""")
