"""Slides 1–3: Title slide and Stage 1 Engage picture mystery slides."""

from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

from theme import (
    AMBER,
    BLUE,
    MINT,
    NAVY,
    SLATE,
    WHITE,
    add_badge,
    add_card,
    add_header,
    add_illustration,
    add_notes,
    set_bg,
)


def build_title_and_engage(prs, blank_layout, slide2_image, slide3_image):
    # ==========================================================================
    # SLIDE 1: TITLE SLIDE
    # ==========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_bg(s1, NAVY)
    add_badge(s1, "CAMBRIDGE A2 FLYERS • ESA LESSON", BLUE, left=Inches(0.85), top=Inches(1.25), width=Inches(3.8))

    tb1 = s1.shapes.add_textbox(Inches(0.85), Inches(2.0), Inches(11.6), Inches(3.8))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    r = p.add_run()
    r.text = "Lost Letters & Garden Rabbits"
    r.font.name = "Segoe UI"
    r.font.size = Pt(50)
    r.font.bold = True
    r.font.color.rgb = WHITE

    p2 = tf1.add_paragraph()
    p2.space_before = Pt(14)
    r2 = p2.add_run()
    r2.text = "Present Perfect Simple (Result Now) vs. Past Simple (Finished Past)"
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(24)
    r2.font.color.rgb = RGBColor(147, 197, 253)

    p3 = tf1.add_paragraph()
    p3.space_before = Pt(40)
    r3 = p3.add_run()
    r3.text = "Engage  →  Study  →  Activate   |   Young Learners (Ages 9–12)"
    r3.font.name = "Segoe UI"
    r3.font.size = Pt(18)
    r3.font.color.rgb = RGBColor(148, 163, 184)

    add_notes(s1, """
LESSON OVERVIEW & TEACHER CHEAT SHEET (ESA FRAMEWORK)
• Level: Cambridge Young Learners — A2 Flyers (Ages 9–12) | Duration: 45 Minutes
• Target Language: Present Perfect Simple (have/has + past participle for visible present results) vs. Past Simple (completed events at a finished past time).
• ESA Staging:
  - ENGAGE (Slides 2–3, ~10 mins): Visual schema activation & personal connection. Zero grammar rules yet.
  - STUDY (Slides 4–10, ~15 mins): Elicit model sentences, run CCQs, model Game 1 (Time Trap!), and advance click-by-click through the 4 interactive items.
  - ACTIVATE (Slides 11–15, ~20 mins): Model Game 2 (Classroom Detective), run pair detective work, and finish with a Cambridge A2 Flyers Speaking Part 3 mini-story challenge.
""")

    # ==========================================================================
    # SLIDE 2: ENGAGE 1 — THE LOST LETTER
    # ==========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_bg(s2)
    add_badge(s2, "STAGE 1: ENGAGE", AMBER, width=Inches(2.3))
    add_header(s2, "Picture Mystery #1: Look at the Desk!", "Talk with your partner about what you see.")

    add_illustration(s2, slide2_image, Inches(0.65), Inches(2.2), Inches(5.7), Inches(4.5), border=BLUE, border_pt=2.0)

    c2 = add_card(s2, Inches(6.65), Inches(2.2), Inches(6.0), Inches(4.5), WHITE, BLUE, 2)
    tf2 = c2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_right = Inches(0.35)
    tf2.margin_top = Inches(0.35)
    qs2 = [
        "1. Why is the desk so messy?",
        "2. What has the child found on the desk?",
        "3. Have you ever lost something important at home or school?",
        "4. How did you feel when you finally found it?"
    ]
    for i, q in enumerate(qs2):
        pq = tf2.paragraphs[0] if i == 0 else tf2.add_paragraph()
        pq.space_before = Pt(18 if i > 0 else 0)
        rq = pq.add_run()
        rq.text = q
        rq.font.name = "Segoe UI"
        rq.font.size = Pt(21)
        rq.font.bold = (i < 2)
        rq.font.color.rgb = NAVY if i < 2 else SLATE

    add_notes(s2, """
STAGE 1: ENGAGE — PART 1 (5 Minutes)
• Goal: Activate vocabulary (messy, search, magnifying glass, envelope, letter) and spark curiosity without mentioning grammar rules.
• Teacher Prompts:
  - Point to the messy papers: "What were they doing before this moment?" (Looking for something!)
  - Point to the envelope: "Is it still lost, or is it right here now?" (Right here now!)
  - Elicit 2–3 quick personal stories from students about losing homework, keys, or a toy.
""")

    # ==========================================================================
    # SLIDE 3: ENGAGE 2 — THE GARDEN VISITOR
    # ==========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_bg(s3)
    add_badge(s3, "STAGE 1: ENGAGE", AMBER, width=Inches(2.3))
    add_header(s3, "Picture Mystery #2: Who Is in the Garden?", "Look closely at the picture and answer together.")

    add_illustration(s3, slide3_image, Inches(0.65), Inches(2.2), Inches(5.7), Inches(4.5), border=MINT, border_pt=2.0)

    c3 = add_card(s3, Inches(6.65), Inches(2.2), Inches(6.0), Inches(4.5), WHITE, MINT, 2)
    tf3 = c3.text_frame
    tf3.word_wrap = True
    tf3.margin_left = tf3.margin_right = Inches(0.35)
    tf3.margin_top = Inches(0.35)
    qs3 = [
        "1. Where is the white rabbit?",
        "2. Did this happen right now, or one day last week?",
        "3. What animals did you see in a park or garden last week?",
        "4. Were you surprised?"
    ]
    for i, q in enumerate(qs3):
        pq = tf3.paragraphs[0] if i == 0 else tf3.add_paragraph()
        pq.space_before = Pt(18 if i > 0 else 0)
        rq = pq.add_run()
        rq.text = q
        rq.font.name = "Segoe UI"
        rq.font.size = Pt(21)
        rq.font.bold = (i < 2)
        rq.font.color.rgb = NAVY if i < 2 else SLATE

    add_notes(s3, """
STAGE 1: ENGAGE — PART 2 (5 Minutes)
• Goal: Contrast the immediate present scene on Slide 2 with a finished past moment ("one day last week").
• Teacher Prompts:
  - "Look at the rabbit. Imagine I tell you this story today about something from last Tuesday."
  - Highlight the finished time anchor: "Is last week finished? Yes! Today is a new week."
  - Ask 2–3 students what animals they saw last week/weekend.
""")
