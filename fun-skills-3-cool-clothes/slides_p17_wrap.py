"""Slides 12-16: Activity 6A Draw & Label, 6B Show & Tell, Odd One Out, Act 7 & Exit."""

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt
from ooxml_anim import add_click_animations
from theme import (
    AMBER, AMBER_BG, BLUE, CORAL, CORAL_BG, NAVY, PLUM, PURPLE, PURPLE_BG,
    SKY_BG, TEAL, TEAL_BG, WHITE, YELLOW,
    add_badge, add_card, add_fit_picture, add_header, add_notes, add_pill, set_bg,
)


def _add_step_cards(slide, items, top=Inches(1.98), height=Inches(2.85)):
    for i, (head, desc, col, bg) in enumerate(items):
        x = Inches(0.55 + i * 4.18)
        card = add_card(slide, x, top, Inches(3.92), height, fill=bg, border=col, border_pt=2.6)
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.22)
        tf.margin_top = Inches(0.22)
        p0 = tf.paragraphs[0]
        r0 = p0.add_run()
        r0.text = head
        r0.font.name, r0.font.size, r0.font.bold, r0.font.color.rgb = "Segoe UI", Pt(25), True, col
        p1 = tf.add_paragraph()
        p1.space_before = Pt(12)
        r1 = p1.add_run()
        r1.text = desc
        r1.font.name, r1.font.size, r1.font.bold, r1.font.color.rgb = "Segoe UI", Pt(18.5), True, NAVY


def build_p17_wrap_slides(prs, assets_dir):
    blank = prs.slide_layouts[6]
    act7_img = assets_dir / "page17_act7_bubbles.png"

    # SLIDE 12: Activity 6A — Draw & Label Your Party Outfit! (17:25-17:35 | 10 min)
    s12 = prs.slides.add_slide(blank)
    set_bg(s12)
    add_badge(s12, "PAGE 17  •  ACTIVITY 6A  •  10 MIN", AMBER, width=Inches(3.9))
    add_header(s12, "Activity 6: Draw & Label Your Party Outfit!", "Draw yourself in your crazy party clothes — don't forget the LABELS!")

    _add_step_cards(s12, [
        ("1. DRAW", "Draw yourself wearing ALL FOUR items from your dice story!", PURPLE, PURPLE_BG),
        ("2. COLOR", "Use your colored pencils to match your story's exact colors!", CORAL, CORAL_BG),
        ("3. LABEL!", "Draw arrows and write the English clothing names next to every item!", BLUE, SKY_BG),
    ], top=Inches(1.96), height=Inches(2.58))

    chk = add_card(s12, Inches(0.55), Inches(4.78), Inches(12.23), Inches(2.28), fill=WHITE, border=TEAL, border_pt=2.5)
    tf = chk.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.26)
    tf.margin_top = Inches(0.16)
    r0 = tf.paragraphs[0].add_run()
    r0.text = "LABEL SPELLING BANK (Copy these English words onto your drawing!):"
    r0.font.name, r0.font.size, r0.font.bold, r0.font.color.rgb = "Segoe UI", Pt(18), True, TEAL
    for line in [
        "•  jacket   |   T-shirt   |   sweater   |   trousers   |   shorts   |   clown costume",
        "•  cowboy boots   |   dance shoes   |   clown shoes   |   football boots   |   ice skates",
        "•  baseball cap   |   helmet   |   pirate hat   |   chef's hat   |   backpack   |   scarf   |   skateboard",
    ]:
        p = tf.add_paragraph()
        p.space_before = Pt(8)
        r = p.add_run()
        r.text = line
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(16.5), True, NAVY
    add_notes(s12, (
        "SLIDE 12 — ACTIVITY 6A: DRAW & LABEL (17:25-17:35 | 10 mins)\n"
        "• MANDATORY SUB-NOTES INSTRUCTION: Students MUST draw AND label the clothing items!\n"
        "  Keep this slide projected the whole 10 minutes so every child can copy spellings cleanly.\n"
        "• CIRCULATE & PRAISE: Walk around pointing to drawings: 'Awesome! Label your pink clown shoes!'\n"
        "• 2-MINUTE WARNING (17:33): 'Two more minutes — check all 4 labels before Show & Tell!'"
    ))

    # SLIDE 13: Activity 6B — Show & Tell Gallery! (17:34-17:40 | 6 min)
    s13 = prs.slides.add_slide(blank)
    set_bg(s13)
    add_badge(s13, "PAGE 17  •  ACTIVITY 6B  •  EVERYONE PRESENTS!  •  6 MIN", CORAL, width=Inches(5.4))
    add_header(s13, "Show & Tell: Funniest Party Outfit!", "All 8-10 students present their drawing to the class!")

    frame = add_card(s13, Inches(0.55), Inches(1.94), Inches(12.23), Inches(1.05), fill=PLUM, border=YELLOW, border_pt=2.5, anchor=MSO_ANCHOR.MIDDLE)
    p = frame.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = "SAY:   \"Look! At the party, I'm wearing my ___ and my ___!\""
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(22), True, WHITE

    _add_step_cards(s13, [
        ("1. EVERYONE!", "Each student (all 8-10!) gets 30 seconds at the front to show & read!", BLUE, SKY_BG),
        ("2. FIND A TWIN!", "Listen closely! Shout 'ME TOO!' if someone wore the SAME item!", TEAL, TEAL_BG),
        ("3. FUNNIEST VOTE!", "After everyone presents — clap to vote for the FUNNIEST outfit!", CORAL, CORAL_BG),
    ], top=Inches(3.25), height=Inches(3.75))
    add_notes(s13, (
        "SLIDE 13 — ACTIVITY 6B: SHOW & TELL GALLERY (17:34-17:40 | 6 mins | 8-10 STUDENTS)\n"
        "• SMALL-CLASS SUPERPOWER: Every single student gets 30 seconds at the front — nobody gets skipped!\n"
        "  (8 kids x 30s = 4 mins; 10 kids x 30s = 5 mins!)\n"
        "• ACTIVE LISTENING (Teacher's Book Task 6): Seated kids raise hands & shout 'ME TOO!' whenever\n"
        "  the presenter has a matching item (e.g., pink clown shoes, skateboard).\n"
        "• CLASS VOTE (1 min): Applause vote for the funniest party outfit!"
    ))

    # SLIDE 14: Movers Speaking Part 3 Mini-Game — Odd One Out! (17:40-17:44 | 4 min)
    s14 = prs.slides.add_slide(blank)
    set_bg(s14)
    add_badge(s14, "MOVERS SPEAKING PART 3  •  GAME  •  4 MIN", PURPLE, width=Inches(4.5))
    add_header(s14, "Odd One Out! Which Picture Is Different?", "Look at the 4 words in each row. Shout the odd one out — and say WHY!")

    puzzles = [
        (["Baseball Cap", "Pirate Hat", "Helmet", "Cowboy Boots"], "COWBOY BOOTS! (On your feet, not your head!)", PURPLE, PURPLE_BG),
        (["Trainers", "Ice Skates", "Clown Shoes", "Backpack"], "BACKPACK! (You carry it — not on your feet!)", TEAL, TEAL_BG),
        (["Warm Coat", "Red Scarf", "Sweater", "Shorts"], "SHORTS! (For sunny weather — not cold!)", CORAL, CORAL_BG),
    ]
    clicks14 = []
    for row_i, (words, ans, col, bg) in enumerate(puzzles):
        y = Inches(1.98 + row_i * 1.72)
        for j, w in enumerate(words):
            add_pill(s14, w, Inches(0.55 + j * 1.98), y, Inches(1.86), Inches(1.22), fill=bg, text_color=NAVY, font_pt=17, border=col)
        ans_card = add_card(s14, Inches(8.52), y, Inches(4.26), Inches(1.22), fill=col, border=YELLOW, border_pt=2.2, anchor=MSO_ANCHOR.MIDDLE)
        tf = ans_card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.14)
        r = tf.paragraphs[0].add_run()
        r.text = ans
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(16.5), True, WHITE
        clicks14.append(ans_card)
    add_click_animations(s14, clicks14)
    add_notes(s14, (
        "SLIDE 14 — MOVERS SPEAKING PART 3: ODD ONE OUT! (17:40-17:44 | 4 mins)\n"
        "• TEACHER'S BOOK MOVERS EXAM TIP: Introduces Movers Speaking Part 3 (spot the different one\n"
        "  out of 4 and give a simple reason!).\n"
        "• Click 1 -> COWBOY BOOTS | Click 2 -> BACKPACK | Click 3 -> SHORTS (bridges to Activity 7!)\n"
        "• SMALL-CLASS CUSHION (+3-4 mins if ahead of schedule): Give each child 2 minutes to draw\n"
        "  4 quick boxes in their notebook (3 matching clothes + 1 odd one out) and stump the class!"
    ))

    # SLIDE 15: Page 17 Activity 7 + Page 15 Quick Review (17:44-17:47 | 3 min)
    s15 = prs.slides.add_slide(blank)
    set_bg(s15)
    add_badge(s15, "PAGE 17  •  ACTIVITY 7 & PAGE 15 REVIEW  •  3 MIN", TEAL, width=Inches(4.9))
    add_header(s15, "Best Clothes for the Weather & Sport!", "Use the Page 17 speech bubbles + click for extra ideas!")
    add_fit_picture(s15, act7_img, Inches(1.35), Inches(1.86), Inches(10.63), Inches(2.55), border=TEAL, border_pt=2.4)

    extras = [
        ("1. Cold weather idea:", "\"I wear a warm hat, scarf and boots!\"", BLUE, SKY_BG),
        ("2. Sunny weather idea:", "\"I wear shorts and a cool T-shirt!\"", AMBER, AMBER_BG),
        ("3. Sport idea:", "\"I wear my red football boots!\"", CORAL, CORAL_BG),
    ]
    clicks15 = []
    for i, (head, quote, col, bg) in enumerate(extras):
        x = Inches(0.55 + i * 4.18)
        card = add_card(s15, x, Inches(4.58), Inches(3.92), Inches(1.36), fill=bg, border=col, border_pt=2.2)
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.18)
        tf.margin_top = Inches(0.10)
        r0 = tf.paragraphs[0].add_run()
        r0.text = head
        r0.font.name, r0.font.size, r0.font.bold, r0.font.color.rgb = "Segoe UI", Pt(16), True, col
        p1 = tf.add_paragraph()
        p1.space_before = Pt(4)
        r1 = p1.add_run()
        r1.text = quote
        r1.font.name, r1.font.size, r1.font.bold, r1.font.color.rgb = "Segoe UI", Pt(17), True, NAVY
        clicks15.append(card)

    banner = add_card(s15, Inches(0.55), Inches(6.14), Inches(12.23), Inches(0.88), fill=PLUM, border=YELLOW, border_pt=2.4, anchor=MSO_ANCHOR.MIDDLE)
    p = banner.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = "BONUS TIME-FILLER:  Flip back to Page 15 for a quick class review!"
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(19.5), True, WHITE
    add_click_animations(s15, clicks15)
    add_notes(s15, (
        "SLIDE 15 — ACTIVITY 7 & PAGE 15 REVIEW (17:44-17:47 | 3 mins)\n"
        "• Read the 3 Page 17 speech bubbles aloud; click 1-3 for extra speaking ideas.\n"
        "• TEACHER'S BOOK VALUES CHAT (OK briefly in Italian): 'Why is wearing different clothes &\n"
        "  favourite colours great? It makes life fun and interesting!'\n"
        "• SUB-NOTES BONUS: Flip to Page 15 if needed — or jump to Slide 16 'Fashion Detective!'"
    ))

    # SLIDE 16: Small-Class Bonus Closer — Fashion Detective! (17:47-17:48+ | Cushion 3-5 min)
    s16 = prs.slides.add_slide(blank)
    set_bg(s16)
    add_badge(s16, "SMALL-CLASS BONUS GAME  •  8-10 STUDENTS  •  3-5 MIN", CORAL, width=Inches(5.3))
    add_header(s16, "Fashion Detective! Who Am I Describing?", "Listen to 3 clues about ONE classmate in this room — guess WHO!")

    clues = [
        ("CLUE 1:", "\"This student is wearing a [color] [T-shirt / sweater / jacket]...\"", PURPLE, PURPLE_BG),
        ("CLUE 2:", "\"They are wearing [color] [trousers / jeans / shorts]...\"", BLUE, SKY_BG),
        ("CLUE 3:", "\"Their [shoes / trainers] are [color]!  WHO IS IT?!\"", TEAL, TEAL_BG),
    ]
    clicks16 = []
    for i, (lbl, txt, col, bg) in enumerate(clues):
        y = Inches(1.98 + i * 1.32)
        card = add_card(s16, Inches(0.55), y, Inches(12.23), Inches(1.12), fill=bg, border=col, border_pt=2.4, anchor=MSO_ANCHOR.MIDDLE)
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.24)
        r0 = tf.paragraphs[0].add_run()
        r0.text = f"{lbl}   "
        r0.font.name, r0.font.size, r0.font.bold, r0.font.color.rgb = "Segoe UI", Pt(21), True, col
        r1 = tf.paragraphs[0].add_run()
        r1.text = txt
        r1.font.name, r1.font.size, r1.font.bold, r1.font.color.rgb = "Segoe UI", Pt(21), True, NAVY
        clicks16.append(card)

    win = add_card(s16, Inches(0.55), Inches(6.05), Inches(12.23), Inches(0.96), fill=PLUM, border=YELLOW, border_pt=2.6, anchor=MSO_ANCHOR.MIDDLE)
    p = win.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = "FIRST TO GUESS RIGHT BECOMES THE NEXT FASHION DETECTIVE! (Play 3-5 quick rounds!)"
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(19), True, WHITE
    add_click_animations(s16, clicks16)
    add_notes(s16, (
        "SLIDE 16 — FASHION DETECTIVE! SMALL-CLASS CUSHION GAME (3-5 mins, flexible)\n"
        "• WHY THIS IS GOLD FOR 8-10 STUDENTS: Zero prep, 100% offline, stretches smoothly from 2 mins\n"
        "  up to 8 mins if your small group finishes Page 17 early!\n"
        "• HOW TO PLAY:\n"
        "  - Round 1 (Teacher models): Secretly pick 1 child in the room. Click Clues 1, 2, 3 one by one\n"
        "    filling in their real clothes ('This student is wearing a blue sweater... white trainers!').\n"
        "  - First student to shout the right classmate's name becomes the NEXT Fashion Detective!\n"
        "  - Let 3-5 kids take turns describing a secret classmate using the on-screen sentence frames."
    ))

    # SLIDE 17: Pack Up & High-Five Exit Ticket (17:48-17:50 | 2 min)
    s17 = prs.slides.add_slide(blank)
    set_bg(s17, PLUM)
    add_badge(s17, "WRAP-UP & DISMISSAL  •  17:48 - 17:50 (2 MIN)", TEAL, width=Inches(4.7))
    add_header(s17, "Awesome Job Today!", "Pack up quietly and get ready for our High-Five Exit Ticket!", dark=True)

    _add_step_cards(s17, [
        ("1. CLOSE BOOK", "Put your Fun Skills 3 book inside your backpack.", TEAL, TEAL_BG),
        ("2. PENCILS AWAY", "Pack all your colored pencils and tidy your desk!", BLUE, SKY_BG),
        ("3. HIGH-FIVE EXIT!", "Tell me 1 clothing item + 1 color on your way out!", CORAL, CORAL_BG),
    ], top=Inches(2.15), height=Inches(3.20))

    foot = add_card(s17, Inches(0.55), Inches(5.65), Inches(12.23), Inches(1.20), fill=WHITE, border=YELLOW, border_pt=3.0, anchor=MSO_ANCHOR.MIDDLE)
    p = foot.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = "EXIT TICKET EXAMPLE:   \"Red jacket!\"   •   \"Pink clown shoes!\"   •   \"Blue helmet!\"   •   \"Yellow boots!\""
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Segoe UI", Pt(20), True, PLUM
    add_notes(s17, (
        "SLIDE 17 — PACK UP & HIGH-FIVE EXIT TICKET (17:48-17:50 | 2 mins)\n"
        "• PACK UP (17:48): 'Zaini pronti! Close your books, tidy your desks, line up quietly!'\n"
        "• EXIT TICKET: Stand at the door; all 8-10 kids name 1 clothing item + color for a high-five.\n"
        "• DISMISSAL (17:50): Escort the class back downstairs to the 1st-floor meeting point next to\n"
        "  the caretakers' (bidelli) desk for parent pickup. Great job!"
    ))
