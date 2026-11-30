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
            "badge": "PAGE 17 • ACTIVITY 5 LIVE DIGITAL DICE • 12 MIN",
            "badgeBg": "#0d9488",
            "title": "Your Turn! Roll 4 Times & Write Your Story!",
            "subtitle": "Click the digital dice to roll 1–6 live on the real Page 17 grid!",
            "kind": "dice_game",
            "clicks": 0,
            "img": p17_uri,
            "grid": DICE_GRID,
            "notes": (
                "SLIDE 11 — ACTIVITY 5 LIVE DIGITAL DICE (17:13–17:25 | 12 mins)\n"
                "• Click 'Roll Next' 4 times (or 'Roll All 4 Random') to roll live for each group!\n"
                "• Click 'Next Group' to reset for a new random roll!\n"
                "• EXTRA SUPPORT (Teacher's Book): Group classmates help each other name & spell items.\n"
                "• Circulate and verify everyone writes 'color + clothing item' on the Page 17 lines!"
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
                "SLIDE 12 — ACTIVITY 6A: DRAW & LABEL (17:25–17:35 | 10 mins)\n"
                "• MANDATORY SUB-NOTES STEP: Students MUST draw AND label their clothing items!\n"
                "• Keep this slide up for the full 10 mins so kids can copy exact English spellings."
            ),
        },
        {
            "badge": "PAGE 17 • ACTIVITY 6B • SHOW & TELL • 5 MIN",
            "badgeBg": "#e11d48",
            "title": "Show & Tell: Funniest Party Outfit!",
            "subtitle": "Hold up your drawing and share with your classmates!",
            "kind": "show_tell",
            "clicks": 0,
            "banner": "SAY:   \"Look! At the party, I'm wearing my ___ and my ___!\"",
            "steps": [
                {"h": "1. PAIR SHARE", "t": "Show your picture to your partner and read your 4 labeled items!", "c": "#2563eb", "bg": "#eff6ff"},
                {"h": "2. FIND A TWIN!", "t": "Stand up & find someone who rolled the SAME hat, shoes, or prop!", "c": "#0d9488", "bg": "#f0fdfa"},
                {"h": "3. FUNNIEST VOTE!", "t": "Hold up your drawings — let's clap for the FUNNIEST party outfit!", "c": "#e11d48", "bg": "#fff1f2"},
            ],
            "notes": (
                "SLIDE 13 — ACTIVITY 6B: SHOW & TELL GALLERY (17:35–17:40 | 5 mins)\n"
                "• TEACHER'S BOOK TASK 6 FEEDBACK:\n"
                "  1. Pair share (2 mins) | 2. Find a Twin ('Hands up if you wore pink clown shoes!')\n"
                "  3. Class applause vote for the funniest party outfit!"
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
                "• Click 1 -> COWBOY BOOTS | Click 2 -> BACKPACK | Click 3 -> SHORTS (bridges to Activity 7!)"
            ),
        },
        {
            "badge": "PAGE 17 • ACTIVITY 7 & PAGE 15 REVIEW • 4 MIN",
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
                "SLIDE 15 — ACTIVITY 7 & PAGE 15 REVIEW (17:44–17:48 | 4 mins)\n"
                "• Read the 3 Page 17 speech bubbles + Click 1–3 for extra ideas.\n"
                "• TEACHER'S BOOK VALUES CHAT (OK briefly in Italian): 'Why is wearing different clothes & favourite colours great?'\n"
                "• SUB-NOTES BONUS: If extra time remains, flip to Page 15 for a quick review!"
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
                "SLIDE 16 — PACK UP & HIGH-FIVE EXIT TICKET (17:48–17:50 | 2 mins)\n"
                "• PACK UP (17:48): 'Zaini pronti! Close your books, tidy your desks, line up quietly!'\n"
                "• EXIT TICKET: Each child names 1 clothing item + 1 color for a high-five.\n"
                "• DISMISSAL (17:50): Escort class downstairs to 1st floor next to caretakers' (bidelli) desk."
            ),
        },
    ]
