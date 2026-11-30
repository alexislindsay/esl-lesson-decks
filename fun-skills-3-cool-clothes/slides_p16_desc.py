"""Slides 5-7: Page 16 Activity 3, Activity 4, and Mid-Class TPR Brain Break."""

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt
from ooxml_anim import add_click_animations
from theme import (
    AMBER, AMBER_BG, BLUE, CORAL, CORAL_BG, NAVY, PLUM, PURPLE, PURPLE_BG,
    SKY_BG, SLATE, TEAL, TEAL_BG, WHITE, YELLOW,
    add_badge, add_card, add_header, add_notes, add_pill, set_bg,
)


def build_p16_desc_slides(prs):
    blank = prs.slide_layouts[6]

    # SLIDE 5: Page 16 — Activity 3: Circle the Words (16:42-16:48 | 6 min)
    s5 = prs.slides.add_slide(blank)
    set_bg(s5)
    add_badge(s5, "PAGE 16  •  ACTIVITY 3  •  6 MIN", BLUE, width=Inches(3.6))
    add_header(s5, "Activity 3: Circle the Correct Words!", "Look at the baseball player on Page 16. Circle the right words!")

    rows = [
        ("1. He is wearing a blue and white  cap / hat / helmet.", "cap", BLUE, SKY_BG),
        ("2. He has a red  jacket / T-shirt / sweater  and white  jeans / shorts / trousers.", "T-shirt  +  trousers", PURPLE, PURPLE_BG),
        ("3. His  socks / shoes / boots  are red and his  ice skates / shoes / trainers  are red and white.", "socks  +  shoes", TEAL, TEAL_BG),
    ]
    clicks5 = []
    for i, (sent, ans, col, bg) in enumerate(rows):
        y = Inches(1.98 + i * 1.38)
        card = add_card(s5, Inches(0.55), y, Inches(12.23), Inches(1.18), fill=bg, border=col, border_pt=2.2, anchor=MSO_ANCHOR.MIDDLE)
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.22)
        tf.margin_right = Inches(3.2)
        r = tf.paragraphs[0].add_run()
        r.text = sent
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(19.5), True, NAVY
        clicks5.append(add_pill(s5, ans, Inches(9.55), y + Inches(0.22), Inches(3.05), Inches(0.74), fill=col, font_pt=19))

    cue = add_card(s5, Inches(0.55), Inches(6.18), Inches(12.23), Inches(0.88), fill=AMBER_BG, border=AMBER, border_pt=2.4, anchor=MSO_ANCHOR.MIDDLE)
    tf = cue.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.22)
    r = tf.paragraphs[0].add_run()
    r.text = "CHORAL CHECK:  1 volunteer reads the sentence — the WHOLE CLASS shouts the circled words!"
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(18.5), True, AMBER
    add_click_animations(s5, clicks5)
    add_notes(s5, (
        "SLIDE 5 — PAGE 16, ACTIVITY 3: CIRCLE THE WORDS (16:42-16:48 | 6 mins)\n"
        "• MODEL Q1 (Teacher's Book Task 3): Point to the baseball player: 'Is he wearing a cap, a hat or a helmet?'\n"
        "  Click 1 -> 'cap'! Show them how to circle it in pencil.\n"
        "• SOLO WORK (2.5 mins): Give students quiet time to circle sentences 2 & 3 in their books.\n"
        "• CHORAL SHOUT-OUT FEEDBACK (Teacher's Book): Pick a reader for sentence 2; when they reach a bold\n"
        "  choice, the whole class shouts the circled word together! Click 2 -> T-shirt + trousers.\n"
        "  Repeat for sentence 3 -> Click 3 -> socks + shoes."
    ))

    # SLIDE 6: Page 16 — Activity 4: What Are They Wearing? (16:48-16:54 | 6 min)
    s6 = prs.slides.add_slide(blank)
    set_bg(s6)
    add_badge(s6, "PAGE 16  •  ACTIVITY 4  •  6 MIN", PURPLE, width=Inches(3.6))
    add_header(s6, "Activity 4: What Are They Wearing?", "Talk with a friend! Use the purple frames to help you.")

    frame = add_card(s6, Inches(0.55), Inches(1.90), Inches(12.23), Inches(0.95), fill=PLUM, border=YELLOW, border_pt=2.4, anchor=MSO_ANCHOR.MIDDLE)
    tf = frame.text_frame
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = "FRAMES:    \"He's wearing a ___...\"    |    \"She's wearing ___...\"    |    \"They're wearing ___...\""
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(18), True, WHITE

    chars = [
        ("THE CLOWN", "He's wearing a red and yellow shirt, red trousers, and black shoes.", CORAL, CORAL_BG),
        ("THE PIRATE", "She's wearing a black hat, a black-and-white T-shirt, red trousers, and NO shoes!", PURPLE, PURPLE_BG),
        ("ICE HOCKEY PLAYERS", "They're wearing black helmets, orange & green sweaters, black trousers, and black ice skates!", TEAL, TEAL_BG),
    ]
    clicks6 = []
    for i, (who, desc, col, bg) in enumerate(chars):
        x = Inches(0.55 + i * 4.18)
        card = add_card(s6, x, Inches(3.10), Inches(3.92), Inches(3.95), fill=bg, border=col, border_pt=2.5)
        add_pill(s6, who, x + Inches(0.22), Inches(3.32), Inches(3.48), Inches(0.62), fill=col, font_pt=16)
        tb = s6.shapes.add_textbox(x + Inches(0.24), Inches(4.18), Inches(3.44), Inches(2.65))
        tb.text_frame.word_wrap = True
        r = tb.text_frame.paragraphs[0].add_run()
        r.text = desc
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(20), True, NAVY
        clicks6.append(tb)
    add_click_animations(s6, clicks6)
    add_notes(s6, (
        "SLIDE 6 — PAGE 16, ACTIVITY 4: WHAT ARE THEY WEARING? (16:48-16:54 | 6 mins)\n"
        "• TEACHER'S BOOK SUPPORT (1 min): Let shy learners jot 3-4 clothing words in pencil before speaking.\n"
        "• PAIR TALK (2.5 mins): 'Tell your friend what the clown, pirate, and ice hockey players are wearing!'\n"
        "• CLASS FEEDBACK (2.5 mins): Ask 3 volunteers (1 per character) to describe aloud, then click each card\n"
        "  to reveal the model sentences:\n"
        "  - Click 1 (Clown): red & yellow shirt, red trousers, black shoes.\n"
        "  - Click 2 (Pirate): black hat, black-and-white T-shirt, red trousers, no shoes!\n"
        "  - Click 3 (Ice Hockey): black helmets, orange/green sweaters, black trousers, black ice skates."
    ))

    # SLIDE 7: Mid-Class TPR Brain Break (16:54-16:58 | 4 min)
    s7 = prs.slides.add_slide(blank)
    set_bg(s7, PLUM)
    add_badge(s7, "BRAIN BREAK!  •  TPR MOVEMENT GAME  •  4 MIN", CORAL, width=Inches(4.7))
    add_header(s7, "Stand Up If You're Wearing...!", "Listen, look at your clothes, STAND UP and point!", dark=True)

    prompts = [
        ("1.  SOMETHING RED!", CORAL),
        ("2.  BLUE TROUSERS OR JEANS!", BLUE),
        ("3.  SOCKS!  (Everyone!)", PURPLE),
        ("4.  TRAINERS OR SHOES!", TEAL),
        ("5.  A T-SHIRT OR SWEATER!", AMBER),
    ]
    clicks7 = []
    for i, (txt, col) in enumerate(prompts):
        y = Inches(2.00 + i * 1.00)
        pill = add_pill(s7, txt, Inches(1.45), y, Inches(10.43), Inches(0.82), fill=col, font_pt=26, border=YELLOW)
        clicks7.append(pill)
    add_click_animations(s7, clicks7)
    add_notes(s7, (
        "SLIDE 7 — MID-CLASS TPR BRAIN BREAK (16:54-16:58 | 4 mins)\n"
        "• WHY THIS WORKS AT 16:54: 8-9 year olds have been sitting for 35 mins after a full school day.\n"
        "  A 3-4 minute movement reset keeps energy positive and focus sharp for Page 17!\n"
        "• HOW TO PLAY: Click 1-5 one by one. Read each prompt dramatically:\n"
        "  'Stand up if you're wearing... SOMETHING RED!' (Kids stand, point to their red item, sit back down!)\n"
        "  'Stand up if you're wearing... SOCKS!' (Whole room jumps up & laughs!)\n"
        "• WRAP: 'Sit down! Deep breath! Turn to Page 17 — it's DICE GAME time!'"
    ))
