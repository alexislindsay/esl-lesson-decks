"""Slides 4–10: Stage 2 Study (Target Language, Game 1 Model, Click-to-Reveal Sequence)."""

from pptx.enum.text import MSO_ANCHOR
from pptx.util import Inches, Pt

from theme import (
    AMBER,
    BLUE,
    BORDER,
    CORAL,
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


def build_study_slides(prs, blank_layout):
    # ==========================================================================
    # SLIDE 4: STUDY — TARGET LANGUAGE & TIMELINE
    # ==========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_bg(s4)
    add_badge(s4, "STAGE 2: STUDY", BLUE, width=Inches(2.3))
    add_header(s4, "Two Ways to Talk About the Past", "Compare the time clues in each sentence!")

    c4_l = add_card(s4, Inches(0.65), Inches(2.15), Inches(5.85), Inches(4.7), SKY, BLUE, 2.5)
    tfl = c4_l.text_frame
    tfl.word_wrap = True
    tfl.margin_left = tfl.margin_right = Inches(0.3)
    tfl.margin_top = Inches(0.28)
    p = tfl.paragraphs[0]
    r = p.add_run()
    r.text = "PRESENT PERFECT SIMPLE  (Result NOW)"
    r.font.name = "Segoe UI"
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = BLUE

    p1 = tfl.add_paragraph()
    p1.space_before = Pt(14)
    for txt, col, bld in [
        ("“I ", NAVY, False), ("have found", CORAL, True),
        (" the letter you were looking for. ", NAVY, False), ("Here it is!", MINT, True), ("”", NAVY, False)
    ]:
        rn = p1.add_run()
        rn.text = txt
        rn.font.name = "Segoe UI"
        rn.font.size = Pt(22)
        rn.font.bold = bld
        rn.font.color.rgb = col

    p2 = tfl.add_paragraph()
    p2.space_before = Pt(18)
    r2 = p2.add_run()
    r2.text = "Form:  have / has + past participle (found)"
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(18)
    r2.font.bold = True
    r2.font.color.rgb = NAVY

    p3 = tfl.add_paragraph()
    p3.space_before = Pt(12)
    r3 = p3.add_run()
    r3.text = "• Happened in the past, but connects to RIGHT NOW.\n• No finished time word (no 'yesterday' or 'last week').\n• Clues: Here it is! / Look! / Already / Just"
    r3.font.name = "Segoe UI"
    r3.font.size = Pt(17)
    r3.font.color.rgb = SLATE

    c4_r = add_card(s4, Inches(6.8), Inches(2.15), Inches(5.85), Inches(4.7), MINT_BG, MINT, 2.5)
    tfr = c4_r.text_frame
    tfr.word_wrap = True
    tfr.margin_left = tfr.margin_right = Inches(0.3)
    tfr.margin_top = Inches(0.28)
    pr = tfr.paragraphs[0]
    rr = pr.add_run()
    rr.text = "PAST SIMPLE  (Finished Past Time)"
    rr.font.name = "Segoe UI"
    rr.font.size = Pt(16)
    rr.font.bold = True
    rr.font.color.rgb = MINT

    pr1 = tfr.add_paragraph()
    pr1.space_before = Pt(14)
    for txt, col, bld in [
        ("“The rabbit just ", NAVY, False), ("appeared", CORAL, True),
        (" in my garden ", NAVY, False), ("one day last week.", AMBER, True), ("”", NAVY, False)
    ]:
        rn = pr1.add_run()
        rn.text = txt
        rn.font.name = "Segoe UI"
        rn.font.size = Pt(22)
        rn.font.bold = bld
        rn.font.color.rgb = col

    pr2 = tfr.add_paragraph()
    pr2.space_before = Pt(18)
    rr2 = pr2.add_run()
    rr2.text = "Form:  verb + -ed  (or irregular past: saw, went)"
    rr2.font.name = "Segoe UI"
    rr2.font.size = Pt(18)
    rr2.font.bold = True
    rr2.font.color.rgb = NAVY

    pr3 = tfr.add_paragraph()
    pr3.space_before = Pt(12)
    rr3 = pr3.add_run()
    rr3.text = "• Started AND finished in the past.\n• Tells us WHEN it happened.\n• Clues: last week / yesterday / in 2024 / two days ago"
    rr3.font.name = "Segoe UI"
    rr3.font.size = Pt(17)
    rr3.font.color.rgb = SLATE

    add_notes(s4, """
STAGE 2: STUDY — TARGET LANGUAGE & CCQs (6 Minutes)
• Elicit both model sentences onto the Smart Board, then ask Concept Checking Questions (CCQs):
  1. Sentence A ("I have found the letter you were looking for. Here it is."):
     - CCQ 1: "Is the letter in my hand right now?" (Yes.)
     - CCQ 2: "Do we know the exact minute I found it?" (No.)
     - CCQ 3: "Which three words show the result right now?" ("Here it is.")
  2. Sentence B ("The rabbit just appeared in my garden one day last week."):
     - CCQ 1: "When did the rabbit arrive?" (Last week.)
     - CCQ 2: "Is last week finished?" (Yes.)
     - CCQ 3: "Can we use 'has appeared' with 'last week'?" (No — finished time = Past Simple.)
""")

    # ==========================================================================
    # SLIDE 5: GAME 1 — TEACHER MODEL SLIDE
    # ==========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_bg(s5)
    add_badge(s5, "STUDY • GAME 1 MODEL", BLUE, width=Inches(2.8))
    add_header(s5, "How to Play: Time Trap! (Teacher Example)", "Watch how we find the time clue before choosing the verb.")

    c5 = add_card(s5, Inches(0.65), Inches(2.2), Inches(12.0), Inches(4.6), WHITE, BLUE, 2)
    tf5 = c5.text_frame
    tf5.word_wrap = True
    tf5.margin_left = tf5.margin_right = Inches(0.4)
    tf5.margin_top = Inches(0.3)

    steps5 = [
        ("STEP 1 — Read the sentence:", "  “Look! Leo  ( broke / has broken )  his pencil!”", NAVY),
        ("STEP 2 — Circle the time clue:", "  “Look!”  →  It is broken right now! (No finished past time word.)", BLUE),
        ("STEP 3 — Pick the winning verb:", "  “Look! Leo  has broken  his pencil!”  (Present Perfect Simple)", MINT),
        ("YOUR TURN NEXT:", "  Two teams come to the board. Tap the clue, say the verb, and score 1 point!", AMBER)
    ]
    for i, (lbl, body, col) in enumerate(steps5):
        p = tf5.paragraphs[0] if i == 0 else tf5.add_paragraph()
        p.space_before = Pt(18 if i > 0 else 0)
        r1 = p.add_run()
        r1.text = lbl
        r1.font.name = "Segoe UI"
        r1.font.size = Pt(20)
        r1.font.bold = True
        r1.font.color.rgb = col
        r2 = p.add_run()
        r2.text = body
        r2.font.name = "Segoe UI"
        r2.font.size = Pt(20)
        r2.font.bold = (i == 2)
        r2.font.color.rgb = NAVY

    add_notes(s5, """
GAME 1: TIME TRAP! — TEACHER MODEL (2 Minutes)
• Demonstrate aloud on the Smart Board before students play:
  1. Read the example sentence with both choices.
  2. Physically circle "Look!" with the Smart Board pen and ask: "Does 'Look!' mean yesterday or right now?" (Right now!)
  3. Cross out "broke" and circle "has broken".
• Divide the class into Team A and Team B. On the next slides, press Next/Spacebar after each team answers to reveal one answer at a time.
""")

    # ==========================================================================
    # SLIDES 6–10: GAME 1 CLICK-TO-REVEAL SEQUENCE (0 to 4 answers revealed)
    # ==========================================================================
    g1_items = [
        ("1.", "I _________________________ my keys! I can't open the door now.", "have lost", "Clue: 'now' → Present Perfect"),
        ("2.", "A big brown dog _________________________ in our yard yesterday.", "appeared", "Clue: 'yesterday' → Past Simple"),
        ("3.", "Look at the table! Someone _________________________ the cake!", "has eaten", "Clue: 'Look!' → Present Perfect"),
        ("4.", "We _________________________ our grandparents two days ago.", "visited", "Clue: 'two days ago' → Past Simple")
    ]

    for step in range(5):
        sg = prs.slides.add_slide(blank_layout)
        set_bg(sg)
        add_badge(sg, f"STUDY • GAME 1 ({step}/4)", BLUE, width=Inches(2.8))
        sub = "Find the clue and choose the verb! (Advance slide to reveal each answer)" if step < 4 else "All 4 answers revealed! Check your team's score."
        add_header(sg, "Game 1: Time Trap! — Board Challenge", sub)

        for idx, (num, blank_sent, ans, clue) in enumerate(g1_items):
            y = Inches(2.15 + idx * 1.22)
            revealed = idx < step
            card = add_card(
                sg,
                Inches(0.65),
                y,
                Inches(12.0),
                Inches(1.05),
                MINT_BG if revealed else WHITE,
                MINT if revealed else BORDER,
                2,
                radius=0.14,
                vertical_anchor=MSO_ANCHOR.MIDDLE,
            )
            tf = card.text_frame
            tf.word_wrap = True
            tf.margin_left = Inches(0.28)
            tf.margin_right = Inches(0.28)
            tf.margin_top = Inches(0.08)
            tf.margin_bottom = Inches(0.08)
            p = tf.paragraphs[0]
            rn = p.add_run()
            rn.text = f"{num}  "
            rn.font.name = "Segoe UI"
            rn.font.size = Pt(20)
            rn.font.bold = True
            rn.font.color.rgb = BLUE

            if not revealed:
                rs = p.add_run()
                rs.text = blank_sent
                rs.font.name = "Segoe UI"
                rs.font.size = Pt(20)
                rs.font.color.rgb = NAVY
            else:
                left_part, right_part = blank_sent.split("_________________________")
                ra = p.add_run()
                ra.text = left_part
                ra.font.name = "Segoe UI"
                ra.font.size = Pt(20)
                ra.font.color.rgb = NAVY

                rans = p.add_run()
                rans.text = ans
                rans.font.name = "Segoe UI"
                rans.font.size = Pt(21)
                rans.font.bold = True
                rans.font.color.rgb = MINT

                rb = p.add_run()
                rb.text = right_part
                rb.font.name = "Segoe UI"
                rb.font.size = Pt(20)
                rb.font.color.rgb = NAVY

                rc = p.add_run()
                rc.text = f"   [{clue}]"
                rc.font.name = "Segoe UI"
                rc.font.size = Pt(17)
                rc.font.bold = True
                rc.font.color.rgb = BLUE

        add_notes(sg, f"""
GAME 1: TIME TRAP! — STEP {step} OF 4 (7 Minutes total)
• Board State: {step} of 4 answers revealed.
• Answer Key:
  1. have lost ('I can't open the door now' = present result)
  2. appeared ('yesterday' = finished past time)
  3. has eaten ('Look at the table!' = visible evidence right now)
  4. visited ('two days ago' = finished past time)
• Press Next/Spacebar after students answer item #{min(step + 1, 4)} to reveal it on screen.
""")
