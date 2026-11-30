"""Slides 11–13: Page 21 Listening (Embedded MP3 Audio + Answers) & Baamboozle Team Game."""

from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

from ooxml_media import add_click_animations, add_embedded_audio_player
from theme import (
    AMBER,
    AMBER_BG,
    BG,
    BLUE,
    BORDER,
    MINT,
    NAVY,
    SKY_BG,
    SLATE,
    WHITE,
    add_answer_pill,
    add_badge,
    add_card,
    add_fit_picture,
    add_header,
    add_hyperlink_button,
    add_notes,
    set_bg,
)

BAAMBOOZLE_URL = "https://www.baamboozle.com/game/168459"


def build_listening_and_game_slides(prs, blank, assets_dir):
    # ==========================================================================
    # SLIDE 11: PAGE 21 — LISTENING TASK (ACTIVITY E) + EMBEDDED MP3 (1:10 – 1:20)
    # ==========================================================================
    s11 = prs.slides.add_slide(blank)
    set_bg(s11, BG)
    add_badge(s11, "PAGE 21 • ACTIVITY E • LISTENING", BLUE, width=Inches(3.6))
    add_header(s11, "Page 21, Activity E: Listen and Write", "Look at the Monday notepad on Page 21. Listen carefully (we will play it TWICE!).")

    add_fit_picture(s11, assets_dir / "page21_act_e.png", Inches(0.55), Inches(2.05), Inches(7.45), Inches(4.85), border=BLUE, border_pt=2.0)

    # Native embedded MP3 audio player (inline Play / Pause / Scrub controls, zero pop-up windows!)
    add_embedded_audio_player(s11, assets_dir / "audio_8e_school_subjects.mp3", Inches(8.25), Inches(2.08), Inches(4.53), Inches(1.32))

    cue_card = add_card(s11, Inches(8.25), Inches(3.62), Inches(4.53), Inches(3.28), AMBER_BG, AMBER, 2.2, radius=0.08)
    tf11 = cue_card.text_frame
    tf11.word_wrap = True
    tf11.margin_left = tf11.margin_right = Inches(0.24)
    tf11.margin_top = Inches(0.2)
    p0 = tf11.paragraphs[0]
    r0 = p0.add_run()
    r0.text = "What to Listen For:"
    r0.font.name = "Segoe UI"
    r0.font.size = Pt(21)
    r0.font.bold = True
    r0.font.color.rgb = NAVY

    for line in [
        "1.  A surname (spelled out!)",
        "2.  A bus number",
        "3.  A sport",
        "4.  A clock time",
        "5.  A lunch food",
    ]:
        pl = tf11.add_paragraph()
        pl.space_before = Pt(8)
        rl = pl.add_run()
        rl.text = line
        rl.font.name = "Segoe UI"
        rl.font.size = Pt(19)
        rl.font.bold = True
        rl.font.color.rgb = SLATE

    add_notes(s11, """
SLIDE 13: PAGE 21 — LISTENING TASK, ACTIVITY E (1:13 – 1:21 | 8 mins)
• INLINE AUDIO CONTROLS (NO POP-UP WINDOWS):
  - In Microsoft PowerPoint (from USB thumb drive): Click the blue "PLAY AUDIO TRACK 8E" button to play/pause inline, and hover for the Play / Pause / Scrub / Volume bar.
  - TIP: If the classroom computer uses LibreOffice Impress or Chrome without PowerPoint, open Fun_for_Flyers_Pages_19_21_OFFLINE_PRESENTER.html right off your USB thumb drive — it has the MP3 embedded directly inside Slide 13 with full Play / Pause / Stop / Rewind-5s / Slow-Speed controls!
• PROCEDURE:
  1. Tell students to look at the "Monday" notepad on Page 21.
  2. Read prompts 1–5 aloud together FIRST using the "What to Listen For" box (1: surname, 2: bus number, 3: sport, 4: clock time, 5: food).
  3. Play the track TWICE! Pause between items if students need a second to write. Do NOT reveal answers yet — advance to Slide 14 after the second play.
• PRIVATE TEACHER ANSWER KEY:
  - Example: square | 1. Magus (M-A-G-U-S) | 2. 28 (distractor: 57) | 3. tennis | 4. 4:30 / half past four (distractor: 3:00) | 5. sandwiches (distractor: pancakes)
""")

    # ==========================================================================
    # SLIDE 12: PAGE 21 — LISTENING ANSWERS CHECK (1:20 – 1:24 | 4 mins)
    # ==========================================================================
    s12 = prs.slides.add_slide(blank)
    set_bg(s12, BG)
    add_badge(s12, "PAGE 21 • ACTIVITY E • ANSWERS", MINT, width=Inches(3.5))
    add_header(s12, "Page 21, Activity E: Listening Answers", "Check your Monday notepad! Click to reveal each answer one by one.")

    add_fit_picture(s12, assets_dir / "page21_act_e_classroom.png", Inches(0.55), Inches(2.05), Inches(4.05), Inches(1.28), border=BORDER, border_pt=1.5)

    tip_box = add_card(s12, Inches(0.55), Inches(3.52), Inches(4.05), Inches(3.48), SKY_BG, BLUE, 2.0, radius=0.08)
    tft = tip_box.text_frame
    tft.word_wrap = True
    tft.margin_left = tft.margin_right = Inches(0.24)
    tft.margin_top = Inches(0.24)
    pt = tft.paragraphs[0]
    rt = pt.add_run()
    rt.text = "Monday Study Trip"
    rt.font.name = "Segoe UI"
    rt.font.size = Pt(22)
    rt.font.bold = True
    rt.font.color.rgb = BLUE
    pt2 = tft.add_paragraph()
    pt2.space_before = Pt(12)
    rt2 = pt2.add_run()
    rt2.text = "• Museum (art)\n• Bus to the library\n• History of a sport\n• Park & school pickup\n• Packed lunch"
    rt2.font.name = "Segoe UI"
    rt2.font.size = Pt(20)
    rt2.font.color.rgb = NAVY

    notepad = add_card(s12, Inches(4.85), Inches(2.0), Inches(7.93), Inches(5.05), WHITE, NAVY, 2.5, radius=0.06)
    notepad.text_frame.margin_left = Inches(0.3)
    notepad.text_frame.margin_top = Inches(0.18)
    pn = notepad.text_frame.paragraphs[0]
    rn = pn.add_run()
    rn.text = "Monday"
    rn.font.name = "Segoe UI"
    rn.font.size = Pt(24)
    rn.font.bold = True
    rn.font.color.rgb = NAVY

    ex_tb = s12.shapes.add_textbox(Inches(5.12), Inches(2.62), Inches(7.35), Inches(0.55))
    pex12 = ex_tb.text_frame.paragraphs[0]
    pex12.alignment = PP_ALIGN.LEFT
    for txt, col, bld in [("Example   Meet in:  the town ", SLATE, False), ("square", BLUE, True)]:
        r = pex12.add_run()
        r.text = txt
        r.font.name = "Segoe UI"
        r.font.size = Pt(21)
        r.font.bold = bld
        r.font.color.rgb = col

    rows12 = [
        ("1.", "See art by:  Alex", "Magus"),
        ("2.", "Bus number:", "28"),
        ("3.", "Sport to read about:", "tennis"),
        ("4.", "Time parents should come:", "4:30 (half past four)"),
        ("5.", "For lunch, can have:", "sandwiches"),
    ]
    clicks_s12 = []
    for idx, (num, prompt, ans) in enumerate(rows12):
        y = Inches(3.26 + idx * 0.72)
        tb_l = s12.shapes.add_textbox(Inches(5.12), y + Inches(0.06), Inches(4.25), Inches(0.58))
        pl = tb_l.text_frame.paragraphs[0]
        pl.alignment = PP_ALIGN.LEFT
        r_n = pl.add_run()
        r_n.text = f"{num}  "
        r_n.font.name = "Segoe UI"
        r_n.font.size = Pt(21)
        r_n.font.bold = True
        r_n.font.color.rgb = MINT
        r_p = pl.add_run()
        r_p.text = prompt
        r_p.font.name = "Segoe UI"
        r_p.font.size = Pt(21)
        r_p.font.color.rgb = NAVY

        pill = add_answer_pill(s12, ans, Inches(9.45), y, Inches(3.08), Inches(0.6), fill=MINT, text_color=WHITE, font_pt=19 if len(ans) > 12 else 22)
        clicks_s12.append(pill)

    add_click_animations(s12, clicks_s12)
    add_notes(s12, """
SLIDE 14: PAGE 21 — LISTENING ANSWERS CHECK, ACTIVITY E (1:21 – 1:25 | 4 mins)
• VERIFIED TRANSCRIPT ANSWER KEY (Clicks 1–5):
  - Example: Meet in the town SQUARE
  - Click 1 → (1) Magus  (Spelled M-A-G-U-S on the recording!)
  - Click 2 → (2) 28     (Watch out for distractor "57" — 57 doesn't go to the library!)
  - Click 3 → (3) tennis (Charlie says "You mean tennis?" — "That's right!")
  - Click 4 → (4) 4:30 / half past four  (Watch out for distractor "3 o'clock" — that's the park!)
  - Click 5 → (5) sandwiches  (Watch out for distractor "pancakes" — teacher says "No, bring some sandwiches, Paul.")
• Celebrate any student who caught all 3 Cambridge distractors!
""")

    # ==========================================================================
    # SLIDE 13: TEAM GAME — BAAMBOOZLE SCHOOL SUBJECTS (1:24 – 1:30 | 6 mins)
    # ==========================================================================
    s13 = prs.slides.add_slide(blank)
    set_bg(s13, NAVY)
    add_badge(s13, "FINAL 6 MINUTES • TEAM CHALLENGE", AMBER, left=Inches(0.55), top=Inches(0.35), width=Inches(3.8))
    add_header(s13, "Team Challenge: School Subjects Game!", "Team 1 vs. Team 2 — Take turns picking a number!", dark=True)

    for idx, (team_name, fill_col, bdr_col) in enumerate([
        ("TEAM 1", BLUE, RGBColor(147, 197, 253)),
        ("TEAM 2", MINT, RGBColor(110, 231, 183)),
    ]):
        x = Inches(0.85 + idx * 6.05)
        tcard = add_card(s13, x, Inches(2.2), Inches(5.55), Inches(2.65), fill_col, bdr_col, 3.0, radius=0.1, anchor=MSO_ANCHOR.MIDDLE)
        p = tcard.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = team_name
        r.font.name = "Segoe UI"
        r.font.size = Pt(46)
        r.font.bold = True
        r.font.color.rgb = WHITE

        p2 = tcard.text_frame.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(10)
        r2 = p2.add_run()
        r2.text = "Left Side of Room" if idx == 0 else "Right Side of Room"
        r2.font.name = "Segoe UI"
        r2.font.size = Pt(22)
        r2.font.color.rgb = RGBColor(226, 232, 240)

    add_hyperlink_button(
        s13,
        "▶  LAUNCH BAAMBOOZLE GAME",
        "https://www.baamboozle.com/game/168459",
        BAAMBOOZLE_URL,
        Inches(2.15),
        Inches(5.35),
        Inches(9.0),
        Inches(1.35),
        fill=AMBER,
    )

    add_notes(s13, """
SLIDE 15: TEAM GAME — BAAMBOOZLE SCHOOL SUBJECTS (1:25 – 1:30 | 5 mins)
• PROCEDURE:
  1. Divide the room cleanly down the middle into Team 1 (left) and Team 2 (right).
  2. Click the big amber button to open: https://www.baamboozle.com/game/168459
  3. Teams alternate picking tile numbers and answering school-subjects questions!
• CRITICAL SCHEDULE CUE:
  - STOP PROMPTLY AT 16:00!
  - You need the full 20 minutes (16:00–16:20) to walk from Joseph (Via Orvieto 45) to Diaz (Via Acireale 2) for your 16:20 London class!
""")
