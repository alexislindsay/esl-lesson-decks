"""Slides 1–4: Roll Call & Page 19 (Fun for Flyers Activity D & Question 6)."""

from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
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


def build_p19_slides(prs, blank, assets_dir):
    # ==========================================================================
    # SLIDE 1: FUNCTIONAL ROLL CALL & BOOK CHECK (0:00 – 0:03 | 3 mins)
    # ==========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, NAVY)
    add_badge(s1, "CAMBRIDGE FUN FOR FLYERS • 90 MIN", BLUE, left=Inches(0.75), top=Inches(0.85), width=Inches(4.2))

    tb = s1.shapes.add_textbox(Inches(0.75), Inches(1.48), Inches(11.8), Inches(1.7))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    r0 = p0.add_run()
    r0.text = "Fun for Flyers — Pages 19–21"
    r0.font.name = "Segoe UI"
    r0.font.size = Pt(48)
    r0.font.bold = True
    r0.font.color.rgb = WHITE

    p1 = tf.add_paragraph()
    p1.space_before = Pt(8)
    r1 = p1.add_run()
    r1.text = "Open your book to Page 19."
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(28)
    r1.font.bold = True
    r1.font.color.rgb = RGBColor(253, 224, 71)

    instructions = [
        ("1", "Say your name when I point to you.", BLUE),
        ("2", "Have your pencil and Page 19 open on your desk.", MINT),
    ]
    for idx, (num, text, accent) in enumerate(instructions):
        y = Inches(3.65 + idx * 1.48)
        card = add_card(s1, Inches(0.75), y, Inches(11.8), Inches(1.22), WHITE, accent, 3.0, radius=0.14, anchor=MSO_ANCHOR.MIDDLE)
        tfc = card.text_frame
        tfc.word_wrap = True
        tfc.margin_left = Inches(0.35)
        p = tfc.paragraphs[0]
        rn = p.add_run()
        rn.text = f"{num}.  "
        rn.font.name = "Segoe UI"
        rn.font.size = Pt(28)
        rn.font.bold = True
        rn.font.color.rgb = accent
        rt = p.add_run()
        rt.text = text
        rt.font.name = "Segoe UI"
        rt.font.size = Pt(28)
        rt.font.bold = True
        rt.font.color.rgb = NAVY

    add_notes(s1, """
SLIDE 1: FUNCTIONAL ROLL CALL & BOOK CHECK (0:00 – 0:03 | 3 mins)
• CLASSROOM MANAGEMENT: Keep this strictly under 3 minutes — do NOT ask open-ended questions ("How was your weekend?", etc.).
• PROCEDURE:
  1. Point down each row briskly.
  2. Have each student say ONLY their first name ("Marco", "Giulia") while holding up their open book to Page 19.
  3. Give a warm nod and move immediately to Slide 2.
• TIMING CHECK: You should be on Slide 2 by 14:33.
""")

    # ==========================================================================
    # SLIDE 2: PAGE 19 — STORY READING & WORD BOX CHECK (0:03 – 0:13 | 10 mins)
    # ==========================================================================
    s2 = prs.slides.add_slide(blank)
    set_bg(s2, BG)
    add_badge(s2, "PAGE 19 • ACTIVITY D • 10 MIN", AMBER, width=Inches(3.2))
    add_header(s2, "Page 19, Activity D: Read the Story", "Read silently in your book and check the 10 words in the box.")

    add_fit_picture(s2, assets_dir / "page19_story.png", Inches(0.55), Inches(1.98), Inches(6.55), Inches(5.15), border=BLUE, border_pt=2.0)

    box_card = add_card(s2, Inches(7.35), Inches(1.98), Inches(5.43), Inches(5.15), WHITE, AMBER, 2.2)
    tf2 = box_card.text_frame
    tf2.margin_left = Inches(0.28)
    tf2.margin_top = Inches(0.2)
    ph = tf2.paragraphs[0]
    rh = ph.add_run()
    rh.text = "Word Box (10 Words)"
    rh.font.name = "Segoe UI"
    rh.font.size = Pt(22)
    rh.font.bold = True
    rh.font.color.rgb = NAVY

    words = [
        ("city (Example)", True),
        ("cloudy", False),
        ("whistled", False),
        ("actor", False),
        ("wings", False),
        ("climbed", False),
        ("animals", False),
        ("sausages", False),
        ("excited", False),
        ("built", False),
    ]
    for idx, (word, is_ex) in enumerate(words):
        col = idx % 2
        row = idx // 2
        wx = Inches(7.62 + col * 2.55)
        wy = Inches(2.72 + row * 0.84)
        fill = MINT_BG if is_ex else SKY_BG
        bdr = MINT if is_ex else BLUE
        txt_col = MINT if is_ex else NAVY
        add_answer_pill(s2, word, wx, wy, Inches(2.35), Inches(0.66), fill=fill, text_color=txt_col, font_pt=19 if is_ex else 22, border=bdr)

    add_notes(s2, """
SLIDE 2: PAGE 19 — STORY READING & WORD BOX CHECK (0:03 – 0:13 | 10 mins)
• PROCEDURE:
  1. Give students 3 minutes to read the story silently on Page 19 (or nominate 4–5 students to read 2–3 sentences aloud).
  2. Quickly verify the meanings of all 10 words on the right before they fill in gaps 1–5:
     - city (Example — already used!)
     - cloudy (point to sky / draw cloud gesture)
     - whistled (mime whistling for a dog!)
     - actor (clarify: movie/theatre star, NOT farmer)
     - wings (flap arms like a bird)
     - climbed (mime climbing up onto a tractor)
     - animals (cows, sheep, dogs)
     - sausages (food)
     - excited (happy & full of energy!)
     - built (past tense of build — distractor here)
  3. Give students 3–4 minutes to pencil in gaps 1–5 in their books before advancing to Slide 3.
""")

    # ==========================================================================
    # SLIDE 3: PAGE 19 — CLICK-BY-CLICK ANSWER REVEAL (0:13 – 0:20 | 7 mins)
    # ==========================================================================
    s3 = prs.slides.add_slide(blank)
    set_bg(s3, BG)
    add_badge(s3, "PAGE 19 • ACTIVITY D • CLICK TO REVEAL", BLUE, width=Inches(3.9))
    add_header(s3, "Page 19, Activity D: Missing Words (1–5)", "Read each sentence aloud, then click to check the missing word!")

    # Example strip
    ex = add_card(s3, Inches(0.55), Inches(1.92), Inches(12.23), Inches(0.76), SKY_BG, BLUE, 1.5, radius=0.14, anchor=MSO_ANCHOR.MIDDLE)
    ex.text_frame.margin_left = Inches(0.28)
    pex = ex.text_frame.paragraphs[0]
    for txt, col, bld in [("Example:  ", BLUE, True), ("I live in the ", NAVY, False), ("city", MINT, True), (".", NAVY, False)]:
        r = pex.add_run()
        r.text = txt
        r.font.name = "Segoe UI"
        r.font.size = Pt(22)
        r.font.bold = bld
        r.font.color.rgb = col

    gaps = [
        ("1.", "His dad, William, is a famous  ________________ .", "actor"),
        ("2.", "I saw lots of cows and other  ________________  there.", "animals"),
        ("3.", "We all  ________________  up onto the back of his big old green tractor.", "climbed"),
        ("4.", "Suddenly, Pirate got very  ________________ .", "excited"),
        ("5.", "David's dad  ________________  loudly.", "whistled"),
    ]
    reveal_shapes = []
    for idx, (num, sentence, ans) in enumerate(gaps):
        y = Inches(2.82 + idx * 0.88)
        row_card = add_card(s3, Inches(0.55), y, Inches(9.75), Inches(0.76), WHITE, BORDER, 1.5, radius=0.14, anchor=MSO_ANCHOR.MIDDLE)
        row_card.text_frame.margin_left = Inches(0.25)
        p = row_card.text_frame.paragraphs[0]
        r_num = p.add_run()
        r_num.text = f"{num}  "
        r_num.font.name = "Segoe UI"
        r_num.font.size = Pt(22)
        r_num.font.bold = True
        r_num.font.color.rgb = BLUE
        r_txt = p.add_run()
        r_txt.text = sentence
        r_txt.font.name = "Segoe UI"
        r_txt.font.size = Pt(21)
        r_txt.font.color.rgb = NAVY

        pill = add_answer_pill(s3, f"✓  {ans}", Inches(10.48), y, Inches(2.3), Inches(0.76), fill=MINT, text_color=WHITE, font_pt=22)
        reveal_shapes.append(pill)

    add_click_animations(s3, reveal_shapes)
    add_notes(s3, """
SLIDE 3: PAGE 19 — CLICK-BY-CLICK ANSWER REVEAL (0:13 – 0:20 | 7 mins)
• ZERO BOARD WRITING: Just call on one student per gap to read the completed sentence, then click!
• ANSWER KEY (Clicks 1–5):
  - Example: city
  - Click 1 → (1) actor ("famous actor, but he's a farmer too!")
  - Click 2 → (2) animals ("cows and other animals")
  - Click 3 → (3) climbed ("climbed up onto the back of his big old green tractor")
  - Click 4 → (4) excited ("Pirate got very excited")
  - Click 5 → (5) whistled ("David's dad whistled loudly")
• TIP: If a student struggles on Gap 3 or 5, remind them the story is in the past tense (-ed endings).
""")

    # ==========================================================================
    # SLIDE 4: PAGE 19, QUESTION 6 — CHOOSE THE BEST TITLE (0:20 – 0:25 | 5 mins)
    # ==========================================================================
    s4 = prs.slides.add_slide(blank)
    set_bg(s4, BG)
    add_badge(s4, "PAGE 19 • QUESTION 6 • 5 MIN", AMBER, width=Inches(3.2))
    add_header(s4, "Page 19, Question 6: Choose the Best Name for This Story", "Show of hands: Option 1, 2, or 3?")

    add_fit_picture(s4, assets_dir / "page19_pirate_scene.png", Inches(0.55), Inches(2.05), Inches(5.3), Inches(4.2), border=MINT, border_pt=2.5)

    options = [
        ("1", "Pirate loses his biscuits"),
        ("2", "Pirate helps on the farm"),
        ("3", "Pirate drives a tractor"),
    ]
    winner_shapes = []
    for idx, (num, opt) in enumerate(options):
        y = Inches(2.05 + idx * 1.45)
        card = add_card(s4, Inches(6.15), y, Inches(6.63), Inches(1.18), WHITE, BORDER, 2.0, radius=0.14, anchor=MSO_ANCHOR.MIDDLE)
        card.text_frame.margin_left = Inches(0.32)
        p = card.text_frame.paragraphs[0]
        r_box = p.add_run()
        r_box.text = f"☐   {num}.  "
        r_box.font.name = "Segoe UI"
        r_box.font.size = Pt(25)
        r_box.font.bold = True
        r_box.font.color.rgb = SLATE
        r_opt = p.add_run()
        r_opt.text = opt
        r_opt.font.name = "Segoe UI"
        r_opt.font.size = Pt(25)
        r_opt.font.bold = True
        r_opt.font.color.rgb = NAVY

        if idx == 1:
            win_card = add_card(s4, Inches(6.15), y, Inches(6.63), Inches(1.18), MINT_BG, MINT, 3.2, radius=0.14, anchor=MSO_ANCHOR.MIDDLE)
            win_card.text_frame.margin_left = Inches(0.32)
            pw = win_card.text_frame.paragraphs[0]
            rw1 = pw.add_run()
            rw1.text = "✔   2.  "
            rw1.font.name = "Segoe UI"
            rw1.font.size = Pt(26)
            rw1.font.bold = True
            rw1.font.color.rgb = MINT
            rw2 = pw.add_run()
            rw2.text = "Pirate helps on the farm"
            rw2.font.name = "Segoe UI"
            rw2.font.size = Pt(26)
            rw2.font.bold = True
            rw2.font.color.rgb = MINT
            winner_shapes.append(win_card)

    footer = add_card(s4, Inches(0.55), Inches(6.48), Inches(12.23), Inches(0.62), AMBER_BG, AMBER, 1.5, radius=0.2, anchor=MSO_ANCHOR.MIDDLE)
    p_ft = footer.text_frame.paragraphs[0]
    p_ft.alignment = PP_ALIGN.CENTER
    r_ft = p_ft.add_run()
    r_ft.text = "Skip Activity E on Page 19  →  Turn to Page 20!"
    r_ft.font.name = "Segoe UI"
    r_ft.font.size = Pt(20)
    r_ft.font.bold = True
    r_ft.font.color.rgb = NAVY

    add_click_animations(s4, [winner_shapes])
    add_notes(s4, """
SLIDE 4: PAGE 19, QUESTION 6 — CHOOSE THE BEST TITLE (0:20 – 0:25 | 5 mins)
• PROCEDURE:
  1. Read the 3 titles aloud and ask for a quick show of hands: "Hands up for 1? Hands up for 2? Hands up for 3?"
  2. Click 1 to reveal the green checkmark on Option 2: "Pirate helps on the farm".
  3. Briefly confirm WHY: Pirate finds the missing sheep and rounds them back into the west field! (He didn't lose his biscuits and William drove the tractor, not Pirate.)
  4. TRANSITION: Explicitly tell students to SKIP Activity E at the bottom of Page 19 and turn straight to Page 20.
• TIMING CHECK: Moving to Page 20 at ~14:55.
""")
