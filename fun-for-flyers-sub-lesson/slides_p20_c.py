"""Slide 10: Page 20 Activity C — Paint Splatters Click-by-Click Overlay."""

from pptx.enum.text import MSO_ANCHOR
from pptx.util import Inches, Pt

from ooxml_media import add_click_animations
from theme import (
    AMBER,
    AMBER_BG,
    BG,
    BLUE,
    BORDER,
    CORAL,
    MINT,
    MINT_BG,
    NAVY,
    PURPLE_BG,
    SKY_BG,
    SLATE,
    WHITE,
    add_answer_pill,
    add_badge,
    add_card,
    add_fit_picture,
    add_header,
    add_notes,
    set_bg,
)


def build_p20_c_slide(prs, blank, assets_dir):
    # ==========================================================================
    # SLIDE 10: PAGE 20 — ACTIVITY C PAINT SPLATTERS OVERLAY (0:52 – 0:58 | 6 mins)
    # ==========================================================================
    s10 = prs.slides.add_slide(blank)
    set_bg(s10, BG)
    add_badge(s10, "PAGE 20 • ACTIVITY C • APPLY ALL 3 RULES", CORAL, width=Inches(4.2))
    add_header(s10, "Page 20, Activity C: Complete the Sentences About Art", "Use Rules 1, 2 & 3 in your book, then click to overlay each answer!")

    _, (ix, iy, iw, ih) = add_fit_picture(
        s10,
        assets_dir / "page20_act_c_splatters.png",
        Inches(0.55),
        Inches(2.15),
        Inches(5.55),
        Inches(4.75),
        border=BORDER,
        border_pt=2.0,
    )

    def place_overlay(text, fx, fy, fw, fh, border_col):
        ox = int(round(ix + iw * (fx - fw / 2)))
        oy = int(round(iy + ih * (fy - fh / 2)))
        ow = int(round(iw * fw))
        oh = int(round(ih * fh))
        return add_answer_pill(s10, text, ox, oy, ow, oh, fill=WHITE, text_color=NAVY, font_pt=12, border=border_col)

    ov_draw = place_overlay("draw", 0.18, 0.345, 0.18, 0.088, BLUE)
    ov_drawing = place_overlay("drawing", 0.585, 0.255, 0.20, 0.088, AMBER)
    ov_paints = place_overlay("paints", 0.40, 0.812, 0.18, 0.088, MINT)
    ov_paintings = place_overlay("paintings", 0.80, 0.725, 0.22, 0.082, MINT)
    ov_artists = place_overlay("artists", 0.80, 0.848, 0.19, 0.082, MINT)

    splatter_cards = [
        ("1. Orange (Rule 1)", BLUE, SKY_BG, [
            ("Your teacher shows you how to ", False), ("draw", True), (" with pencils in this lesson.", False),
        ], [ov_draw]),
        ("2. Green (Rule 3)", AMBER, AMBER_BG, [
            ("If you are very good at ", False), ("drawing", True), (" you usually enjoy doing this!", False),
        ], [ov_drawing]),
        ("3. Pink (Rule 2)", MINT, MINT_BG, [
            ("You sometimes use brushes, clean water and ", False), ("paints", True), (" in this class.", False),
        ], [ov_paints]),
        ("4. Blue (Rule 2)", MINT, PURPLE_BG, [
            ("In this subject, some students look at ", False), ("paintings", True),
            (" by famous ", False), ("artists", True), (". Do you?", False),
        ], [ov_paintings, ov_artists]),
    ]
    clicks = []
    for idx, (tag, col, bg_col, parts, ov_list) in enumerate(splatter_cards):
        y = Inches(2.02 + idx * 1.28)
        base = add_card(s10, Inches(6.35), y, Inches(6.43), Inches(1.12), WHITE, BORDER, 1.5, radius=0.14, anchor=MSO_ANCHOR.MIDDLE)
        base.text_frame.word_wrap = True
        base.text_frame.margin_left = base.text_frame.margin_right = Inches(0.22)
        pb = base.text_frame.paragraphs[0]
        r_tag = pb.add_run()
        r_tag.text = f"{tag}:  "
        r_tag.font.name = "Segoe UI"
        r_tag.font.size = Pt(18)
        r_tag.font.bold = True
        r_tag.font.color.rgb = col
        for txt, is_ans in parts:
            rb = pb.add_run()
            rb.text = "________" if is_ans else txt
            rb.font.name = "Segoe UI"
            rb.font.size = Pt(18)
            rb.font.bold = is_ans
            rb.font.color.rgb = SLATE if is_ans else NAVY

        rev = add_card(s10, Inches(6.35), y, Inches(6.43), Inches(1.12), bg_col, col, 2.5, radius=0.14, anchor=MSO_ANCHOR.MIDDLE)
        rev.text_frame.word_wrap = True
        rev.text_frame.margin_left = rev.text_frame.margin_right = Inches(0.22)
        pr = rev.text_frame.paragraphs[0]
        rr_tag = pr.add_run()
        rr_tag.text = f"✓ {tag}:  "
        rr_tag.font.name = "Segoe UI"
        rr_tag.font.size = Pt(18)
        rr_tag.font.bold = True
        rr_tag.font.color.rgb = col
        for txt, is_ans in parts:
            rr = pr.add_run()
            rr.text = txt
            rr.font.name = "Segoe UI"
            rr.font.size = Pt(19 if is_ans else 18)
            rr.font.bold = is_ans
            rr.font.color.rgb = col if is_ans else NAVY

        clicks.append([rev, *ov_list])

    add_click_animations(s10, clicks)
    add_notes(s10, """
SLIDE 10: PAGE 20 — ACTIVITY C PAINT SPLATTERS (0:52 – 0:58 | 6 mins)
• PROCEDURE:
  1. Give students 3 minutes to fill in the 4 paint splatters in their books using Rules 1, 2, and 3!
  2. Click 1–4 to check each splatter (the answer pill overlays onto the textbook splatter AND completes the sentence card simultaneously!):
     - Click 1 (Rule 1 — how to + base verb): DRAW
     - Click 2 (Rule 3 — good at + -ing): DRAWING
     - Click 3 (Rule 2 — plural noun, colors): PAINTS
     - Click 4 (Rule 2 — plural nouns, pictures + people): PAINTINGS / ARTISTS
• TIMING CHECK: Turn to Page 21 at ~15:28.
""")
