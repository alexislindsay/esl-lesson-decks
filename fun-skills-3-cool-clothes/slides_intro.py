"""Slides 1-4: Welcome, Warm-Up Riddles, Page 16 Activity 1 & Activity 2 (Match & Pose)."""

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt
from ooxml_anim import add_click_animations
from theme import (
    AMBER, AMBER_BG, BLUE, CORAL, CORAL_BG, NAVY, PLUM, PURPLE, PURPLE_BG,
    SKY_BG, SLATE, TEAL, TEAL_BG, WHITE, YELLOW,
    add_badge, add_card, add_fit_picture, add_header, add_notes, add_pill, set_bg,
)


def _add_card_text(card, heading, body, h_color, h_pt=20, b_pt=17, b_color=NAVY):
    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.18)
    tf.margin_top = Inches(0.14)
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = heading
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(h_pt), True, h_color
    p2 = tf.add_paragraph()
    p2.space_before = Pt(6)
    r2 = p2.add_run()
    r2.text = body
    r2.font.name, r2.font.size, r2.font.bold, r2.font.color.rgb = "Segoe UI", Pt(b_pt), True, b_color


def build_intro_slides(prs, assets_dir):
    blank = prs.slide_layouts[6]
    p16_img = assets_dir / "page16_top_photos.png"

    # SLIDE 1: Welcome & Fast Roll Call (16:20-16:25 | 5 min)
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, PLUM)
    add_badge(s1, "FUN SKILLS 3  •  UNIT 3  •  16:20 - 16:25 (5 MIN)", TEAL, width=Inches(4.9))
    add_header(s1, "Cool Clothes!", "Open your Fun Skills 3 book to Page 16.", dark=True)
    steps = [
        ("1", "GET READY", "Take out your Fun Skills 3 book, pencil, and colored pencils.", TEAL, TEAL_BG),
        ("2", "OPEN TO PAGE 16", "Hold your open book up so I can see the photos!", BLUE, SKY_BG),
        ("3", "NAME + 1 COLOR!", "Say your first name + ONE COLOR you're wearing right now!", CORAL, CORAL_BG),
    ]
    for i, (num, head, desc, col, bg) in enumerate(steps):
        x = Inches(0.55 + i * 4.18)
        card = add_card(s1, x, Inches(2.25), Inches(3.92), Inches(4.55), fill=bg, border=col, border_pt=3.0)
        add_pill(s1, num, x + Inches(1.46), Inches(2.55), Inches(1.0), Inches(0.82), fill=col, font_pt=32)
        tb = s1.shapes.add_textbox(x + Inches(0.22), Inches(3.60), Inches(3.48), Inches(2.9))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = head
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(23), True, col
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(12)
        r2 = p2.add_run()
        r2.text = desc
        r2.font.name, r2.font.size, r2.font.color.rgb = "Segoe UI", Pt(19), NAVY
    add_notes(s1, (
        "SLIDE 1 — SETTLING IN & FAST ROLL CALL (16:20-16:25 | 5 mins | 8-10 STUDENTS)\n"
        "• PICKUP (16:20): Meet students on the 1st floor next to the caretakers' (bidelli) desk.\n"
        "  Walk them up to 2nd floor: Aula 2A (Tuesday, 8-10 kids) / room opposite 2A (Wednesday, 8-10 kids).\n"
        "• SMALL-CLASS ROLL CALL (90 secs!): With only 8-10 kids, point to each child and have them\n"
        "  say their FIRST NAME + ONE COLOR they're wearing (e.g., 'Marco — blue!') while holding up Page 16.\n"
        "• CUE: 'Libri aperti a pagina 16 — pencils ready! Ready for a quick guessing game?'"
    ))

    # SLIDE 2: Warm-Up Riddle Game (16:25-16:30 | 5 min) — Teacher's Book Task 1
    s2 = prs.slides.add_slide(blank)
    set_bg(s2)
    add_badge(s2, "WARM-UP GAME  •  TEACHER'S BOOK  •  5 MIN", AMBER, width=Inches(4.6))
    add_header(s2, "Mystery Clothes Riddles!", "I'm thinking of something you're wearing... Click to reveal!")
    riddles = [
        ("1. It starts with 'S'. You wear two on your feet!", "SOCKS! (Count them!)", PURPLE, PURPLE_BG),
        ("2. It starts with 'H'. You wear it on your head!", "HAT / HELMET!", TEAL, TEAL_BG),
        ("3. It starts with 'T'. You wear them on your legs!", "TROUSERS!", BLUE, SKY_BG),
        ("4. It starts with 'S'. You wear them for sport!", "SHOES / TRAINERS!", CORAL, CORAL_BG),
    ]
    clicks2 = []
    for i, (clue, ans, col, bg) in enumerate(riddles):
        y = Inches(1.98 + i * 1.25)
        row = add_card(s2, Inches(0.55), y, Inches(12.23), Inches(1.06), fill=bg, border=col, border_pt=2.2, anchor=MSO_ANCHOR.MIDDLE)
        tf = row.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        r = tf.paragraphs[0].add_run()
        r.text = clue
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(22), True, NAVY
        pill = add_pill(s2, ans, Inches(8.65), y + Inches(0.18), Inches(3.92), Inches(0.70), fill=col, font_pt=19)
        clicks2.append(pill)
    add_click_animations(s2, clicks2)
    add_notes(s2, (
        "SLIDE 2 — WARM-UP RIDDLE GAME (16:25-16:30 | 5 mins | 8-10 STUDENTS)\n"
        "• TEACHER'S BOOK TASK 1 WARM-UP:\n"
        "  Read Riddle 1 aloud: 'I'm thinking of something you're wearing. It starts with the letter S!'\n"
        "  Click 1 -> SOCKS! Ask: 'How many socks are in this room? Let's count together in English!'\n"
        "  SMALL-CLASS MATH: 8 kids = 16 socks (18 with teacher!) | 10 kids = 20 socks (22 with teacher!)\n"
        "• Click 2 -> HAT / HELMET!  Click 3 -> TROUSERS!  Click 4 -> SHOES / TRAINERS!\n"
        "• With 8-10 kids, make sure every child guesses at least once before opening Page 16!"
    ))

    # SLIDE 3: Page 16 — Meet the Characters & Activity 1 (16:31-16:37 | 6 min)
    s3 = prs.slides.add_slide(blank)
    set_bg(s3)
    add_badge(s3, "PAGE 16  •  ACTIVITY 1  •  6 MIN", PURPLE, width=Inches(3.6))
    add_header(s3, "Meet the Characters & Activity 1", "Look at the photos on Page 16. Answer the questions!")
    add_fit_picture(s3, p16_img, Inches(0.55), Inches(1.92), Inches(5.75), Inches(5.15), border=PURPLE, border_pt=2.5)

    q_box = add_card(s3, Inches(6.55), Inches(1.92), Inches(6.23), Inches(3.55), fill=SKY_BG, border=BLUE, border_pt=2.2)
    _add_card_text(q_box, "Activity 1 — Who Is It?", "", BLUE, h_pt=21)
    q_items = [
        ("1. Who's got a baseball cap?", "4. baseball player", PURPLE),
        ("2. Who is wearing a helmet?", "3. ice hockey players", TEAL),
        ("3. Who's wearing a hat?", "2. the pirate", CORAL),
    ]
    clicks3 = []
    for i, (q, ans, col) in enumerate(q_items):
        y = Inches(2.58 + i * 0.92)
        tb = s3.shapes.add_textbox(Inches(6.75), y + Inches(0.08), Inches(3.25), Inches(0.65))
        tb.text_frame.word_wrap = True
        r = tb.text_frame.paragraphs[0].add_run()
        r.text = q
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(17), True, NAVY
        clicks3.append(add_pill(s3, ans, Inches(10.02), y + Inches(0.05), Inches(2.58), Inches(0.64), fill=col, font_pt=15))

    bonus = add_card(s3, Inches(6.55), Inches(5.68), Inches(6.23), Inches(1.38), fill=AMBER_BG, border=AMBER, border_pt=2.4)
    _add_card_text(
        bonus,
        "BONUS: Which other sports need a helmet?",
        "Roller skating  •  Skateboarding  •  American football  •  Cycling!",
        AMBER, h_pt=17.5, b_pt=16,
    )
    clicks3.append(bonus)
    add_click_animations(s3, clicks3)
    add_notes(s3, (
        "SLIDE 3 — PAGE 16, ACTIVITY 1 (16:31-16:37 | 6 mins)\n"
        "• DRILL CHARACTERS (2 mins): Point to 1-4 on Page 16 & ask 'Who can you see?'\n"
        "  Choral repeat: 1. clown | 2. pirate | 3. ice hockey players | 4. baseball player.\n"
        "• ACTIVITY 1 (2 mins): Ask Q1 aloud -> Click 1 (4. baseball player).\n"
        "  Let pairs whisper Q2 & Q3 for 30 sec -> Click 2 (3. ice hockey players), Click 3 (2. the pirate).\n"
        "• TEACHER'S BOOK EXTENSION (Click 4): 'In which other sports do players wear helmets?'\n"
        "  Accept Italian answers and echo in English: roller skating, skateboarding, American football!"
    ))

    # SLIDE 4: Page 16 — Activity 2: Match & Strike the Pose! (16:37-16:42 | 5 min)
    s4 = prs.slides.add_slide(blank)
    set_bg(s4)
    add_badge(s4, "PAGE 16  •  ACTIVITY 2  •  5 MIN", TEAL, width=Inches(3.6))
    add_header(s4, "Activity 2: Match Top & Bottom!", "Draw lines from 1-4 to A-D in your book — then STRIKE THE POSE!")
    add_fit_picture(s4, p16_img, Inches(0.55), Inches(1.92), Inches(5.75), Inches(5.15), border=TEAL, border_pt=2.5)

    m_box = add_card(s4, Inches(6.55), Inches(1.92), Inches(6.23), Inches(3.45), fill=TEAL_BG, border=TEAL, border_pt=2.2)
    _add_card_text(m_box, "Match 1-4 with A-D (Click to check!):", "", TEAL, h_pt=21)
    matches = [
        ("1  —  B   (Clown)", CORAL),
        ("2  —  D   (Pirate)", PURPLE),
        ("3  —  A   (Ice Hockey)", TEAL),
        ("4  —  C   (Baseball)", BLUE),
    ]
    clicks4 = []
    for i, (txt, col) in enumerate(matches):
        col_i, row_i = i % 2, i // 2
        pill = add_pill(
            s4, txt,
            Inches(6.78 + col_i * 2.95), Inches(2.68 + row_i * 1.18),
            Inches(2.80), Inches(0.92), fill=col, font_pt=19,
        )
        clicks4.append(pill)

    pose = add_card(s4, Inches(6.55), Inches(5.58), Inches(6.23), Inches(1.48), fill=PURPLE_BG, border=PURPLE, border_pt=2.5)
    _add_card_text(
        pose,
        "FUN CHECK — STRIKE THE POSE!",
        "Volunteers stand up, copy the exact pose in the photo, and shout the letter!",
        PURPLE, h_pt=19, b_pt=17,
    )
    add_click_animations(s4, clicks4)
    add_notes(s4, (
        "SLIDE 4 — PAGE 16, ACTIVITY 2: MATCH & POSE (16:37-16:42 | 5 mins)\n"
        "• MODEL (Teacher's Book Task 2): Point to photo B (bottom of clown) and ask playfully:\n"
        "  'Is this the baseball player?' -> Kids shout 'NO! It's the clown!'\n"
        "• WORK TIME (2 mins): Students draw lines matching 1-4 with A-D in their books.\n"
        "• POSE FEEDBACK (Teacher's Book): Pick 4 volunteers! Each stands up, strikes the exact\n"
        "  pose of the photo (e.g., pirate stance, baseball throw, hockey stick), and says the letter!\n"
        "• Click 1-4 to confirm: 1-B (Clown), 2-D (Pirate), 3-A (Ice Hockey), 4-C (Baseball)."
    ))
