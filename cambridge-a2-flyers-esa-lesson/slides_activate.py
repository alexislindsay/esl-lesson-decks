"""Slides 11–15: Activate (Game 2 & Flyers Speaking Task) and Wrap-Up."""

from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

from theme import (
    AMBER,
    BLUE,
    MINT,
    MINT_BG,
    NAVY,
    SKY,
    SLATE,
    WHITE,
    add_badge,
    add_card,
    add_header,
    add_notes,
    set_bg,
)


def build_activate_and_wrapup(prs, blank_layout):
    # ==========================================================================
    # SLIDE 11: GAME 2 — CLASSROOM DETECTIVE TEACHER MODEL
    # ==========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_bg(s11)
    add_badge(s11, "ACTIVATE • GAME 2 MODEL", MINT, width=Inches(3.2))
    add_header(s11, "How to Play: Classroom Detective (Model)", "Work with your partner to solve the mystery clues!")

    c11 = add_card(s11, Inches(0.65), Inches(2.2), Inches(12.0), Inches(4.6), WHITE, MINT, 2)
    tf11 = c11.text_frame
    tf11.word_wrap = True
    tf11.margin_left = tf11.margin_right = Inches(0.4)
    tf11.margin_top = Inches(0.3)

    model_lines = [
        ("CLUE CARD EXAMPLE:", "  [Wet footprints on the classroom floor — NO time word]", AMBER),
        ("STUDENT A (Asks):", "  “Look at the floor! What has happened?”", BLUE),
        ("STUDENT B (Answers):", "  “Someone has walked inside in the rain!”  (Present Perfect — result now)", MINT),
        ("BONUS CHALLENGE:", "  Add a Past Simple sentence with 'yesterday' or 'last night':\n  “It rained very hard last night!”", NAVY)
    ]
    for i, (who, line, col) in enumerate(model_lines):
        p = tf11.paragraphs[0] if i == 0 else tf11.add_paragraph()
        p.space_before = Pt(18 if i > 0 else 0)
        rw = p.add_run()
        rw.text = who
        rw.font.name = "Segoe UI"
        rw.font.size = Pt(20)
        rw.font.bold = True
        rw.font.color.rgb = col
        rl = p.add_run()
        rl.text = line
        rl.font.name = "Segoe UI"
        rl.font.size = Pt(20)
        rl.font.color.rgb = NAVY

    add_notes(s11, """
STAGE 3: ACTIVATE — GAME 2 TEACHER MODEL (2 Minutes)
• Model this dialogue with a volunteer before putting the class into pairs:
  - Teacher points to the example clue: "Look at the floor! What has happened?"
  - Volunteer replies: "Someone has walked inside in the rain!"
  - Teacher prompts bonus sentence: "When did it rain?" -> "It rained last night!"
• Explain that on Slide 12, pairs have 4 minutes to solve all 4 Detective Clues together before you click to Slide 13 to check.
""")

    # ==========================================================================
    # SLIDES 12 & 13: GAME 2 DETECTIVE CLUES (Unrevealed -> Revealed)
    # ==========================================================================
    clues = [
        ("Clue #1", "An open envelope on the table (Right now)", "Someone has opened the letter!"),
        ("Clue #2", "A half-eaten carrot in the garden (Yesterday)", "A rabbit ate the carrot yesterday!"),
        ("Clue #3", "A clean, shiny desk (Right now)", "Maya has tidied her desk!"),
        ("Clue #4", "A photo of a rainbow (Last Sunday)", "We saw a huge rainbow last Sunday!")
    ]

    for rev in (False, True):
        sd = prs.slides.add_slide(blank_layout)
        set_bg(sd)
        add_badge(sd, "ACTIVATE • GAME 2", MINT, width=Inches(2.8))
        sub_d = "Discuss all 4 clues with your partner! (Advance slide to reveal sample answers)" if not rev else "Detective Solutions — Compare with your partner's sentences!"
        add_header(sd, "Game 2: Classroom Detective — 4 Mystery Clues", sub_d)

        grid = [(Inches(0.65), Inches(2.15)), (Inches(6.8), Inches(2.15)), (Inches(0.65), Inches(4.6)), (Inches(6.8), Inches(4.6))]
        for idx, (ctitle, prompt, sol) in enumerate(clues):
            lx, ty = grid[idx]
            card = add_card(sd, lx, ty, Inches(5.85), Inches(2.2), MINT_BG if rev else WHITE, MINT if rev else BLUE, 2)
            tf = card.text_frame
            tf.word_wrap = True
            tf.margin_left = tf.margin_right = Inches(0.3)
            tf.margin_top = Inches(0.22)
            p0 = tf.paragraphs[0]
            r0 = p0.add_run()
            r0.text = ctitle
            r0.font.name = "Segoe UI"
            r0.font.size = Pt(17)
            r0.font.bold = True
            r0.font.color.rgb = BLUE

            p1 = tf.add_paragraph()
            p1.space_before = Pt(8)
            r1 = p1.add_run()
            r1.text = prompt
            r1.font.name = "Segoe UI"
            r1.font.size = Pt(19)
            r1.font.bold = True
            r1.font.color.rgb = NAVY

            p2 = tf.add_paragraph()
            p2.space_before = Pt(14)
            r2 = p2.add_run()
            if not rev:
                r2.text = "Partner task: Make 1 sentence together!"
                r2.font.italic = True
                r2.font.color.rgb = SLATE
            else:
                r2.text = f"✓ {sol}"
                r2.font.bold = True
                r2.font.color.rgb = MINT
            r2.font.name = "Segoe UI"
            r2.font.size = Pt(19)

        add_notes(sd, f"""
GAME 2: CLASSROOM DETECTIVE ({'PROMPTS' if not rev else 'SOLUTIONS'}) (8 Minutes)
• Pair Work Monitoring: Walk around while pairs discuss all 4 clues. Listen for 'has/have + past participle' on Clues 1 & 3, and Past Simple on Clues 2 & 4.
• Advance from Slide 12 to Slide 13 only after pairs have shared their answers aloud.
""")

    # ==========================================================================
    # SLIDE 14: ACTIVATE — CAMBRIDGE A2 FLYERS SPEAKING TASK
    # ==========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    set_bg(s14)
    add_badge(s14, "ACTIVATE • FLYERS TASK", AMBER, width=Inches(3.2))
    add_header(s14, "Cambridge Flyers Challenge: Tell Your Mini-Story!", "Work in pairs. Create a 2-sentence story using BOTH tenses.")

    c14_l = add_card(s14, Inches(0.65), Inches(2.2), Inches(5.85), Inches(4.5), WHITE, AMBER, 2)
    tf14l = c14_l.text_frame
    tf14l.word_wrap = True
    tf14l.margin_left = tf14l.margin_right = Inches(0.3)
    tf14l.margin_top = Inches(0.28)
    p = tf14l.paragraphs[0]
    r = p.add_run()
    r.text = "Choose ONE Story Starter:"
    r.font.name = "Segoe UI"
    r.font.size = Pt(21)
    r.font.bold = True
    r.font.color.rgb = AMBER

    for st in [
        "• A surprise animal in your garden or street",
        "• A lost letter, treasure map, or birthday gift",
        "• A messy kitchen after baking a cake"
    ]:
        ps = tf14l.add_paragraph()
        ps.space_before = Pt(18)
        rs = ps.add_run()
        rs.text = st
        rs.font.name = "Segoe UI"
        rs.font.size = Pt(19)
        rs.font.color.rgb = NAVY

    c14_r = add_card(s14, Inches(6.8), Inches(2.2), Inches(5.85), Inches(4.5), SKY, BLUE, 2)
    tf14r = c14_r.text_frame
    tf14r.word_wrap = True
    tf14r.margin_left = tf14r.margin_right = Inches(0.3)
    tf14r.margin_top = Inches(0.28)
    pr = tf14r.paragraphs[0]
    rr = pr.add_run()
    rr.text = "Your 2-Sentence Checklist:"
    rr.font.name = "Segoe UI"
    rr.font.size = Pt(21)
    rr.font.bold = True
    rr.font.color.rgb = BLUE

    for lbl, ex in [
        ("Sentence 1 (Past Simple — WHEN):", "“Last Saturday, a tiny kitten jumped over our garden wall.”"),
        ("Sentence 2 (Present Perfect — NOW):", "“Look! We have made a cozy bed for it in the kitchen!”")
    ]:
        pl = tf14r.add_paragraph()
        pl.space_before = Pt(16)
        rl = pl.add_run()
        rl.text = lbl
        rl.font.name = "Segoe UI"
        rl.font.size = Pt(18)
        rl.font.bold = True
        rl.font.color.rgb = MINT

        pe = tf14r.add_paragraph()
        pe.space_before = Pt(4)
        re = pe.add_run()
        re.text = ex
        re.font.name = "Segoe UI"
        re.font.size = Pt(19)
        re.font.italic = True
        re.font.color.rgb = NAVY

    add_notes(s14, """
STAGE 3: ACTIVATE — CAMBRIDGE A2 FLYERS SPEAKING CHALLENGE (8 Minutes)
• Aligns directly with Cambridge A2 Flyers Speaking Part 3 (telling a connected short story from prompts).
• Have 3–4 pairs perform their 2-sentence mini-stories for the class.
• Praise accurate contrast between finished past time markers (last week, yesterday) and present-result statements (Look! / Here it is!).
""")

    # ==========================================================================
    # SLIDE 15: WRAP-UP & EXIT TICKET
    # ==========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    set_bg(s15, NAVY)
    add_badge(s15, "WRAP-UP • EXIT TICKET", MINT, left=Inches(0.65), top=Inches(0.45), width=Inches(3.0))

    tb15 = s15.shapes.add_textbox(Inches(0.65), Inches(1.05), Inches(12.0), Inches(1.0))
    tb15.text_frame.word_wrap = True
    p15 = tb15.text_frame.paragraphs[0]
    p15.alignment = PP_ALIGN.LEFT
    r15 = p15.add_run()
    r15.text = "Great Job Today! Quick Exit Check"
    r15.font.name = "Segoe UI"
    r15.font.size = Pt(34)
    r15.font.bold = True
    r15.font.color.rgb = WHITE

    c15 = add_card(s15, Inches(0.65), Inches(2.25), Inches(12.0), Inches(4.4), WHITE, BLUE, 2)
    tf15 = c15.text_frame
    tf15.word_wrap = True
    tf15.margin_left = tf15.margin_right = Inches(0.4)
    tf15.margin_top = Inches(0.35)

    for i, (h, b, col) in enumerate([
        ("1. Result RIGHT NOW  →  Present Perfect Simple:", "“I have found the letter you were looking for. Here it is.”", BLUE),
        ("2. Finished Past Time  →  Past Simple:", "“The rabbit just appeared in my garden one day last week.”", MINT),
        ("Before you leave:", "Tell your partner ONE thing you have done today and ONE thing you did yesterday!", AMBER)
    ]):
        p = tf15.paragraphs[0] if i == 0 else tf15.add_paragraph()
        p.space_before = Pt(22 if i > 0 else 0)
        rh = p.add_run()
        rh.text = f"{h}   "
        rh.font.name = "Segoe UI"
        rh.font.size = Pt(21)
        rh.font.bold = True
        rh.font.color.rgb = col
        rb = p.add_run()
        rb.text = b
        rb.font.name = "Segoe UI"
        rb.font.size = Pt(20)
        rb.font.color.rgb = NAVY

    add_notes(s15, """
WRAP-UP & EXIT TICKET (2 Minutes)
• Quick whole-class recap of the two target sentences from the lesson.
• Exit Ticket: Each student says one Present Perfect sentence ("I have learned...") and one Past Simple sentence ("Yesterday I played...") to their partner or at the door.
""")
