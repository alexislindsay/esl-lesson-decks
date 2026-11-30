"""HTML5 Offline Presenter slide data (Part 2: Slides 9-16)."""

from pathlib import Path
from html_data_p1 import img_data_uri

DICE_GRID = [
    {"label": "Throw 1: Outfit", "color": "#7c3aed", "items": [
        "blue and yellow hockey shirt and trousers", "white sports T-shirt and shorts",
        "red pirate jacket", "green and purple clown costume",
        "green T-shirt and black shorts", "white jacket and black-and-white trousers",
    ]},
    {"label": "Throw 2: Shoes", "color": "#e11d48", "items": [
        "brown cowboy boots", "purple dance shoes", "pink clown shoes",
        "yellow boots", "red football boots", "white ice skates",
    ]},
    {"label": "Throw 3: Hat", "color": "#0d9488", "items": [
        "black baseball cap", "blue helmet", "red sports helmet",
        "black pirate hat", "red spotted hat", "white chef's hat",
    ]},
    {"label": "Throw 4: Prop", "color": "#d97706", "items": [
        "brown bag", "red scarf", "yellow backpack",
        "red sports bag", "baseball bat and ball", "skateboard",
    ]},
]


def build_slides_part2(assets_dir: Path):
    p17_uri = img_data_uri(assets_dir / "page17_dice_grid.png")
    act7_uri = img_data_uri(assets_dir / "page17_act7_bubbles.png")
    return [
        {
            "badge": "PAGE 17 WORD BANK • PART 2 OF 2 • 5 MIN",
            "badgeBg": "#0d9488",
            "title": "Word Bank 2: Shoes, Hats & Props!",
            "subtitle": "Read and repeat Throws 2, 3, and 4 before we roll!",
            "kind": "wordbank2",
            "clicks": 0,
            "cols": [
                {"title": "THROW 2: Shoes & Boots", "c": "#e11d48", "bg": "#fff1f2", "items": [
                    "1. brown cowboy boots", "2. purple dance shoes", "3. pink clown shoes",
                    "4. yellow boots", "5. red football boots", "6. white ice skates",
                ]},
                {"title": "THROW 3: Hats & Helmets", "c": "#0d9488", "bg": "#f0fdfa", "items": [
                    "1. black baseball cap", "2. blue helmet", "3. red sports helmet",
                    "4. black pirate hat", "5. red spotted hat", "6. white chef's hat",
                ]},
                {"title": "THROW 4: Bags & Props", "c": "#d97706", "bg": "#fef3c7", "items": [
                    "1. brown bag", "2. red scarf", "3. yellow backpack",
                    "4. red sports bag", "5. baseball bat & ball", "6. skateboard",
                ]},
            ],
            "notes": (
                "SLIDE 9 — PAGE 17 WORD BANK, PART 2 (17:03–17:08 | 5 mins)\n"
                "• Drill Throws 2, 3 & 4: 'Throw 2, number 3?' -> 'PINK CLOWN SHOES!'\n"
                "• Quick speed game (1 min): Call out 'Throw 3, number 6!' -> first kid to shout 'white chef's hat!' wins!"
            ),
        },
        {
            "badge": "PAGE 17 • ACTIVITY 5 DEMO • 5 MIN",
            "badgeBg": "#e11d48",
            "title": "Activity 5: Watch the Teacher Demo!",
            "subtitle": "Click 1–4 to highlight our sample roll (3 – 2 – 1 – 6) on Page 17!",
            "kind": "dice_demo",
            "clicks": 4,
            "img": p17_uri,
            "grid": DICE_GRID,
            "demoRolls": [3, 2, 1, 6],
            "notes": (
                "SLIDE 10 — ACTIVITY 5 TEACHER DEMO ROLL (17:08–17:13 | 5 mins)\n"
                "• Exact Teacher's Book example (3–2–1–6):\n"
                "  Click 1 (T1=3): red pirate jacket | Click 2 (T2=2): purple dance shoes\n"
                "  Click 3 (T3=1): black baseball cap | Click 4 (T4=6): skateboard!\n"
                "• Read the silly party story aloud dramatically, then advance to Slide 11 for LIVE dice!"
            ),
        },
        {
            "badge": "PAGE 17 • ACTIVITY 5 SPOTLIGHT DICE • 12 MIN",
            "badgeBg": "#0d9488",
            "title": "Your Turn! Roll 4 Times & Write Your Story!",
            "subtitle": "Each student (8–10 kids!) comes up to roll their OWN outfit live on screen!",
            "kind": "dice_game",
            "clicks": 0,
            "img": p17_uri,
            "grid": DICE_GRID,
            "notes": (
                "SLIDE 11 — ACTIVITY 5 INDIVIDUAL SPOTLIGHT ROLLS (17:12–17:24 | 12 mins | 8–10 STUDENTS)\n"
                "• SMALL-CLASS SUPERPOWER: Skip small groups — call EACH child up one by one (~1 min per kid!)\n"
                "  to click 'Roll Next' 4 times (or 'Roll All 4 Random') for their OWN unique party outfit!\n"
                "• Whole class shouts 'COLOR + ITEM!' on every rolled square, then click 'Next Student'!\n"
                "• EXTRA SUPPORT (Teacher's Book): Classmates help each other spell items on Page 17!"
            ),
        },
        {
            "badge": "PAGE 17 • ACTIVITY 6A • 10 MIN",
            "badgeBg": "#d97706",
            "title": "Activity 6: Draw & Label Your Party Outfit!",
            "subtitle": "Draw yourself in your crazy party clothes — don't forget the LABELS!",
            "kind": "draw_label",
            "clicks": 0,
            "steps": [
                {"h": "1. DRAW", "t": "Draw yourself wearing ALL FOUR items from your dice story!", "c": "#7c3aed", "bg": "#f5f3ff"},
                {"h": "2. COLOR", "t": "Use your colored pencils to match your story's exact colors!", "c": "#e11d48", "bg": "#fff1f2"},
                {"h": "3. LABEL!", "t": "Draw arrows and write the English clothing names next to every item!", "c": "#2563eb", "bg": "#eff6ff"},
            ],
            "checklist": [
                "jacket | T-shirt | sweater | trousers | shorts | clown costume",
                "cowboy boots | dance shoes | clown shoes | football boots | ice skates",
                "baseball cap | helmet | pirate hat | chef's hat | backpack | scarf | skateboard",
            ],
            "notes": (
                "SLIDE 12 — ACTIVITY 6A: DRAW & LABEL (17:24–17:34 | 10 mins)\n"
                "• MANDATORY SUB-NOTES STEP: Students MUST draw AND label their clothing items!\n"
                "• Keep this slide up for the full 10 mins so kids can copy exact English spellings."
            ),
        },
        {
            "badge": "PAGE 17 • ACTIVITY 6B • EVERYONE PRESENTS! • 6 MIN",
            "badgeBg": "#e11d48",
            "title": "Show & Tell: Funniest Party Outfit!",
            "subtitle": "All 8–10 students present their drawing to the class!",
            "kind": "show_tell",
            "clicks": 0,
            "banner": "SAY:   \"Look! At the party, I'm wearing my ___ and my ___!\"",
            "steps": [
                {"h": "1. EVERYONE!", "t": "Each student (all 8–10!) gets 30 seconds at the front to show & read!", "c": "#2563eb", "bg": "#eff6ff"},
                {"h": "2. FIND A TWIN!", "t": "Listen closely! Shout 'ME TOO!' if someone wore the SAME item!", "c": "#0d9488", "bg": "#f0fdfa"},
                {"h": "3. FUNNIEST VOTE!", "t": "After everyone presents — clap to vote for the FUNNIEST outfit!", "c": "#e11d48", "bg": "#fff1f2"},
            ],
            "notes": (
                "SLIDE 13 — ACTIVITY 6B: SHOW & TELL GALLERY (17:34–17:40 | 6 mins | 8–10 STUDENTS)\n"
                "• SMALL-CLASS SUPERPOWER: Every single student gets 30 seconds at the front — nobody left out!\n"
                "• Seated classmates shout 'ME TOO!' whenever they rolled a matching item, then clap to vote\n"
                "  for the funniest party outfit!"
            ),
        },
        {
            "badge": "MOVERS SPEAKING PART 3 • GAME • 4 MIN",
            "badgeBg": "#7c3aed",
            "title": "Odd One Out! Which Picture Is Different?",
            "subtitle": "Look at the 4 words in each row. Shout the odd one out — and say WHY!",
            "kind": "odd_one_out",
            "clicks": 3,
            "puzzles": [
                {"words": ["Baseball Cap", "Pirate Hat", "Helmet", "Cowboy Boots"], "ans": "COWBOY BOOTS! (On your feet, not your head!)", "c": "#7c3aed", "bg": "#f5f3ff"},
                {"words": ["Trainers", "Ice Skates", "Clown Shoes", "Backpack"], "ans": "BACKPACK! (You carry it — not on your feet!)", "c": "#0d9488", "bg": "#f0fdfa"},
                {"words": ["Warm Coat", "Red Scarf", "Sweater", "Shorts"], "ans": "SHORTS! (For sunny weather — not cold!)", "c": "#e11d48", "bg": "#fff1f2"},
            ],
            "notes": (
                "SLIDE 14 — MOVERS SPEAKING PART 3: ODD ONE OUT! (17:40–17:44 | 4 mins)\n"
                "• TEACHER'S BOOK MOVERS EXAM EXTENSION: Spot the different one out of 4 & give a simple reason!\n"
                "• Click 1 -> COWBOY BOOTS | Click 2 -> BACKPACK | Click 3 -> SHORTS (bridges to Activity 7!)\n"
                "• SMALL-CLASS CUSHION (+3–4 mins if ahead): Have kids draw 4 quick boxes (3 same + 1 different)\n"
                "  in their notebooks and hold them up to stump the class!"
            ),
        },
        {
            "badge": "PAGE 17 • ACTIVITY 7 & PAGE 15 REVIEW • 3 MIN",
            "badgeBg": "#0d9488",
            "title": "Best Clothes for the Weather & Sport!",
            "subtitle": "Use the Page 17 speech bubbles + click for extra ideas!",
            "kind": "speaking",
            "clicks": 3,
            "img": act7_uri,
            "bubbles": [
                {"q": "1. Cold weather idea:", "a": "\"I wear a warm hat, scarf and boots!\"", "c": "#2563eb", "bg": "#eff6ff"},
                {"q": "2. Sunny weather idea:", "a": "\"I wear shorts and a cool T-shirt!\"", "c": "#d97706", "bg": "#fef3c7"},
                {"q": "3. Sport idea:", "a": "\"I wear my red football boots!\"", "c": "#e11d48", "bg": "#fff1f2"},
            ],
            "bonus": "BONUS TIME-FILLER: Flip back to Page 15 for a quick class review!",
            "notes": (
                "SLIDE 15 — ACTIVITY 7 & PAGE 15 REVIEW (17:44–17:47 | 3 mins)\n"
                "• Read the 3 Page 17 speech bubbles + Click 1–3 for extra ideas.\n"
                "• TEACHER'S BOOK VALUES CHAT (OK briefly in Italian): 'Why is wearing different clothes & favourite colours great?'\n"
                "• SUB-NOTES BONUS: Flip to Page 15 if needed — or play Slide 16 'Fashion Detective!'"
            ),
        },
        {
            "badge": "SMALL-CLASS BONUS GAME • 8–10 STUDENTS • 3–5 MIN",
            "badgeBg": "#e11d48",
            "title": "Fashion Detective! Who Am I Describing?",
            "subtitle": "Listen to 3 clues about ONE classmate in this room — guess WHO!",
            "kind": "detective",
            "clicks": 3,
            "clues": [
                {"lbl": "CLUE 1:", "t": "\"This student is wearing a [color] [T-shirt / sweater / jacket]...\"", "c": "#7c3aed", "bg": "#f5f3ff"},
                {"lbl": "CLUE 2:", "t": "\"They are wearing [color] [trousers / jeans / shorts]...\"", "c": "#2563eb", "bg": "#eff6ff"},
                {"lbl": "CLUE 3:", "t": "\"Their [shoes / trainers] are [color]! WHO IS IT?!\"", "c": "#0d9488", "bg": "#f0fdfa"},
            ],
            "footer": "FIRST TO GUESS RIGHT BECOMES THE NEXT FASHION DETECTIVE! (Play 3–5 quick rounds!)",
            "notes": (
                "SLIDE 16 — FASHION DETECTIVE! SMALL-CLASS CUSHION GAME (3–5 mins, flexible)\n"
                "• ZERO PREP & 100% OFFLINE: Ideal time cushion for 8–10 kids if you finish early!\n"
                "• Round 1 (Teacher models): Secretly pick 1 child in the room. Click Clues 1–3 filling in\n"
                "  their real clothes ('This student is wearing a blue sweater... white trainers!').\n"
                "• First child to guess right becomes the NEXT Fashion Detective! Play 3–5 quick rounds!"
            ),
        },
        {
            "badge": "WRAP-UP & DISMISSAL • 17:48–17:50 (2 MIN)",
            "badgeBg": "#0d9488",
            "dark": True,
            "title": "Awesome Job Today!",
            "subtitle": "Pack up quietly and get ready for our High-Five Exit Ticket!",
            "kind": "cards3",
            "clicks": 0,
            "cards": [
                {"num": "1", "h": "CLOSE BOOK", "t": "Put your Fun Skills 3 book inside your backpack.", "c": "#0d9488", "bg": "#f0fdfa"},
                {"num": "2", "h": "PENCILS AWAY", "t": "Pack all your colored pencils and tidy your desk!", "c": "#2563eb", "bg": "#eff6ff"},
                {"num": "3", "h": "HIGH-FIVE EXIT!", "t": "Tell me 1 clothing item + 1 color on your way out!", "c": "#e11d48", "bg": "#fff1f2"},
            ],
            "footer": "EXIT TICKET: \"Red jacket!\" • \"Pink clown shoes!\" • \"Blue helmet!\" • \"Yellow boots!\"",
            "notes": (
                "SLIDE 17 — PACK UP & HIGH-FIVE EXIT TICKET (17:48–17:50 | 2 mins)\n"
                "• PACK UP (17:48): 'Zaini pronti! Close your books, tidy your desks, line up quietly!'\n"
                "• EXIT TICKET: All 8–10 kids name 1 clothing item + 1 color for a high-five.\n"
                "• DISMISSAL (17:50): Escort class downstairs to 1st floor next to caretakers' (bidelli) desk."
            ),
        },
    ]
