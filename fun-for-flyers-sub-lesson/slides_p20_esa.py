"""Slides 7–9: Three Dedicated Mini-ESA Grammar Slides (Verb Morphology, Singular/Plural, Gerund -ing)."""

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
    PURPLE,
    PURPLE_BG,
    SKY_BG,
    SLATE,
    WHITE,
    add_answer_pill,
    add_badge,
    add_card,
    add_header,
    add_notes,
    set_bg,
)


def _add_esa_band(slide, y, h, stage_label, accent, bg_fill, body_runs, answer_text=None):
    """Build one clean Engage / Study / Activate band inside a Mini-ESA slide."""
    card = add_card(slide, Inches(0.55), y, Inches(12.23), h, bg_fill, accent, 2.2, radius=0.1, anchor=MSO_ANCHOR.MIDDLE)
    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.28)
    tf.margin_right = Inches(3.92) if answer_text else Inches(0.28)
    p = tf.paragraphs[0]
    rs = p.add_run()
    rs.text = f"{stage_label}   "
    rs.font.name = "Segoe UI"
    rs.font.size = Pt(18)
    rs.font.bold = True
    rs.font.color.rgb = accent

    for txt, col, bld in body_runs:
        r = p.add_run()
        r.text = txt
        r.font.name = "Segoe UI"
        r.font.size = Pt(22)
        r.font.bold = bld
        r.font.color.rgb = col

    pill = None
    if answer_text:
        pill = add_answer_pill(
            slide,
            answer_text,
            Inches(9.15),
            y + Inches(0.14),
            Inches(3.45),
            h - Inches(0.28),
            fill=accent,
            text_color=WHITE,
            font_pt=19 if len(answer_text) > 16 else 22,
        )
    return card, pill


def build_p20_esa_slides(prs, blank):
    # ==========================================================================
    # SLIDE 7: MINI-ESA #1 — HOW VERBS CHANGE SHAPE (VERB MORPHOLOGY)
    # ==========================================================================
    s7 = prs.slides.add_slide(blank)
    set_bg(s7, BG)
    add_badge(s7, "MINI-ESA 1 OF 3 • VERB FORMS • 6 MIN", BLUE, width=Inches(4.0))
    add_header(s7, "Rule 1: How Verbs Change Shape", "Base verb (draw) vs. verb endings (draws / drew / drawing)")

    _add_esa_band(
        s7, Inches(1.98), Inches(1.18), "1. ENGAGE:", AMBER, AMBER_BG,
        [
            ("Compare:  ", SLATE, False),
            ('"She ', NAVY, False), ("draws", CORAL, True), (' every day."   vs.   ', NAVY, False),
            ('"Your teacher shows you ', NAVY, False), ("how to draw", BLUE, True), ('."', NAVY, False),
        ],
    )
    study7, _ = _add_esa_band(
        s7, Inches(3.30), Inches(1.22), "2. STUDY:", BLUE, SKY_BG,
        [
            ("Verbs change endings (", NAVY, False), ("draws / painted / drawing", SLATE, True),
            ("), BUT after ", NAVY, False), ("how to", BLUE, True), (" or ", NAVY, False), ("can", BLUE, True),
            (" the verb stays PLAIN: ", NAVY, False), ("how to draw", BLUE, True), ("!", NAVY, False),
        ],
    )
    _, pill7_a = _add_esa_band(
        s7, Inches(4.66), Inches(1.12), "3A. TRY IT:", MINT, WHITE,
        [
            ('"My brother shows me how to  ( ', NAVY, False),
            ("plays / play / playing", BLUE, True), (' )  guitar."', NAVY, False),
        ],
        answer_text="✓  play",
    )
    _, pill7_b = _add_esa_band(
        s7, Inches(5.92), Inches(1.16), "3B. TRANSFORM:", PURPLE, PURPLE_BG,
        [
            ('Change to "how to":  "She paints flowers."  →  "She knows ', NAVY, False),
            ("how to ____________", PURPLE, True), ('."', NAVY, False),
        ],
        answer_text="how to paint flowers",
    )

    add_click_animations(s7, [study7, pill7_a, pill7_b])
    add_notes(s7, """
SLIDE 7: MINI-ESA #1 — VERB MORPHOLOGY / HOW VERBS CHANGE SHAPE (0:34 – 0:40 | 6 mins)
• WHAT "VERB MORPHOLOGY" MEANS (plain English for you!):
  - It just means how a base verb changes its ending for person/time/job: draw → draws → drew → drawing.
  - For Page 20 Activity C ("shows you how to DRAW"), students must recognize when the verb drops all endings and stays in its plain base form!
• MINI-ESA FLOW (Clicks 1–3):
  - ENGAGE (1 min): Point to the amber box. Ask: "Why does the first sentence say 'draws' with an -s, but the second says 'how to draw' with NO -s?"
  - STUDY (Click 1, 2 mins): Reveal the blue rule — after "how to" or "can", the verb NEVER takes -s, -ed, or -ing.
  - ACTIVATE 3A (Click 2, 1.5 mins): Elicit "play" from the class, then click to check!
  - ACTIVATE 3B (Click 3, 1.5 mins): Have pairs transform "She paints flowers" → "She knows how to paint flowers" aloud, then click to reveal!
""")

    # ==========================================================================
    # SLIDE 8: MINI-ESA #2 — SINGULAR VS. PLURAL NOUNS (+ s)
    # ==========================================================================
    s8 = prs.slides.add_slide(blank)
    set_bg(s8, BG)
    add_badge(s8, "MINI-ESA 2 OF 3 • NOUNS (+ s) • 6 MIN", MINT, width=Inches(4.0))
    add_header(s8, "Rule 2: Singular vs. Plural Nouns (+ s)", "Spot when a sentence needs one thing vs. many things!")

    _add_esa_band(
        s8, Inches(1.98), Inches(1.18), "1. ENGAGE:", AMBER, AMBER_BG,
        [
            ("Compare:   ", SLATE, False),
            ("a painting", NAVY, True), (" (1 picture)  →  ", SLATE, False),
            ("paintings", MINT, True), (" (many!)    |    ", SLATE, False),
            ("an artist", NAVY, True), (" (1 person)  →  ", SLATE, False),
            ("artists", MINT, True), (" (many!)", SLATE, False),
        ],
    )
    study8, _ = _add_esa_band(
        s8, Inches(3.30), Inches(1.22), "2. STUDY:", MINT, MINT_BG,
        [
            ("NO ", CORAL, True), ("a / an", CORAL, True), (" before a countable noun = use PLURAL ", NAVY, False),
            ("(+ s)", MINT, True), (":  ", NAVY, False),
            ("paints", MINT, True), (" (colors) • ", SLATE, False),
            ("paintings", MINT, True), (" (pictures) • ", SLATE, False),
            ("artists", MINT, True), (" (people)", SLATE, False),
        ],
    )
    _, pill8_a = _add_esa_band(
        s8, Inches(4.66), Inches(1.12), "3A. TRY IT:", BLUE, WHITE,
        [
            ('"Students look at colourful  ( ', NAVY, False),
            ("painting / paintings", MINT, True), (' )  in the museum."', NAVY, False),
        ],
        answer_text="✓  paintings",
    )
    _, pill8_b = _add_esa_band(
        s8, Inches(5.92), Inches(1.16), "3B. TRANSFORM:", PURPLE, PURPLE_BG,
        [
            ('Make it PLURAL:  "A famous artist uses a brush."  →  "Famous ', NAVY, False),
            ("________", PURPLE, True), (" use ", NAVY, False), ("________", PURPLE, True), ('."', NAVY, False),
        ],
        answer_text="artists ... brushes",
    )

    add_click_animations(s8, [study8, pill8_a, pill8_b])
    add_notes(s8, """
SLIDE 8: MINI-ESA #2 — SINGULAR VS. PLURAL NOUNS (0:40 – 0:46 | 6 mins)
• GOAL: Prepare students for Activity C's three plural nouns: paints (colors), paintings (artworks), and artists (people).
• MINI-ESA FLOW (Clicks 1–3):
  - ENGAGE (1 min): Point to "a painting" vs "paintings" and "an artist" vs "artists". Ask: "How do we know there is more than one?" (No 'a/an' + the '-s'!)
  - STUDY (Click 1, 2 mins): Clarify the difference between PAINTS (the color pots/tubes you use) and PAINTINGS (the finished pictures on the wall), plus ARTISTS (people).
  - ACTIVATE 3A (Click 2, 1.5 mins): Elicit "paintings" (there is no "a" before colourful!), then click!
  - ACTIVATE 3B (Click 3, 1.5 mins): Have students turn "A famous artist uses a brush" into plural → "Famous artists use brushes." (Bonus note: brush → brushes!).
""")

    # ==========================================================================
    # SLIDE 9: MINI-ESA #3 — THE GERUND (-ING AS AN ACTIVITY)
    # ==========================================================================
    s9 = prs.slides.add_slide(blank)
    set_bg(s9, BG)
    add_badge(s9, "MINI-ESA 3 OF 3 • -ING FORM • 6 MIN", AMBER, width=Inches(4.0))
    add_header(s9, "Rule 3: The Gerund (Action + -ing = an Activity!)", "When we name an activity after 'good at' or 'enjoy', add -ing!")

    _add_esa_band(
        s9, Inches(1.98), Inches(1.18), "1. ENGAGE:", AMBER, AMBER_BG,
        [
            ("Which sentence is right?   ", SLATE, False),
            ("A) I am good at draw.     ", CORAL, True),
            ("B) I am good at drawing.", MINT, True),
        ],
    )
    study9, _ = _add_esa_band(
        s9, Inches(3.30), Inches(1.22), "2. STUDY:", BLUE, SKY_BG,
        [
            ("Add ", NAVY, False), ("-ing", AMBER, True),
            (" to turn a verb into an activity (a gerund)!  Always use ", NAVY, False),
            ("verb + -ing", AMBER, True), (" after:  ", NAVY, False),
            ("good at  •  enjoy  •  like  •  love", BLUE, True),
        ],
    )
    _, pill9_a = _add_esa_band(
        s9, Inches(4.66), Inches(1.12), "3A. TRY IT:", MINT, WHITE,
        [
            ('"If you are good at  ( ', NAVY, False),
            ("swim / swimming", AMBER, True), (' ) , you enjoy sport!"', NAVY, False),
        ],
        answer_text="✓  swimming",
    )
    _, pill9_b = _add_esa_band(
        s9, Inches(5.92), Inches(1.16), "3B. YOUR TURN:", PURPLE, PURPLE_BG,
        [
            ('Tell your partner:  "I am good at ', NAVY, False),
            ("__________-ing", PURPLE, True), (", and I enjoy ", NAVY, False),
            ("__________-ing", PURPLE, True), ('!"', NAVY, False),
        ],
        answer_text="e.g. drawing / playing!",
    )

    add_click_animations(s9, [study9, pill9_a, pill9_b])
    add_notes(s9, """
SLIDE 9: MINI-ESA #3 — THE GERUND (-ING AS AN ACTIVITY) (0:46 – 0:52 | 6 mins)
• WHY IT MATTERS FOR ITALIAN LEARNERS: Italian uses the infinitive ("bravo a disegnare"), so Italian students very often write "good at draw" — this slide fixes that habit directly!
• MINI-ESA FLOW (Clicks 1–3):
  - ENGAGE (1 min): Hands up for A or B! Confirm B ("good at drawing").
  - STUDY (Click 1, 2 mins): Reveal the rule — adding -ing turns an action into an activity/hobby (called a gerund). Always use -ing after "good at", "enjoy", "like", "love".
  - ACTIVATE 3A (Click 2, 1.5 mins): Elicit "swimming", then click!
  - ACTIVATE 3B (Click 3, 1.5 mins): Give pairs 60 seconds to tell their partner one true sentence ("I am good at playing football, and I enjoy drawing!"), hear 2 volunteers, then move straight to Slide 10 (Activity C)!
""")
