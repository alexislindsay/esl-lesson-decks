"""HTML5 Offline Presenter slide data (Part 1: Slides 1-8)."""

import base64
from pathlib import Path


def img_data_uri(path: Path) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def build_slides_part1(assets_dir: Path):
    p16_uri = img_data_uri(assets_dir / "page16_top_photos.png")
    return [
        {
            "badge": "FUN SKILLS 3 • UNIT 3 • 16:20–16:25 (5 MIN)",
            "badgeBg": "#0d9488",
            "dark": True,
            "title": "Cool Clothes!",
            "subtitle": "Open your Fun Skills 3 book to Page 16.",
            "kind": "cards3",
            "clicks": 0,
            "cards": [
                {"num": "1", "h": "GET READY", "t": "Take out your Fun Skills 3 book, pencil, and colored pencils.", "c": "#0d9488", "bg": "#f0fdfa"},
                {"num": "2", "h": "OPEN TO PAGE 16", "t": "Hold your open book up so I can see the photos!", "c": "#2563eb", "bg": "#eff6ff"},
                {"num": "3", "h": "NAME + 1 COLOR!", "t": "Say your first name + ONE COLOR you're wearing right now!", "c": "#e11d48", "bg": "#fff1f2"},
            ],
            "notes": (
                "SLIDE 1 — SETTLING IN & FAST ROLL CALL (16:20–16:25 | 5 mins | 8–10 STUDENTS)\n"
                "• PICKUP (16:20): Meet students on 1st floor next to the caretakers' (bidelli) desk.\n"
                "  Walk to 2nd floor: Aula 2A (Tuesday, 8–10 kids) / room opposite 2A (Wednesday, 8–10 kids).\n"
                "• SMALL-CLASS ROLL CALL (90 secs!): Point to each child -> 'Say your first name + ONE color\n"
                "  you're wearing (e.g., Marco — blue!) and hold up Page 16!'\n"
                "• CUE: 'Libri aperti a pagina 16 — ready for a quick guessing game?'"
            ),
        },
        {
            "badge": "WARM-UP GAME • TEACHER'S BOOK • 5 MIN",
            "badgeBg": "#d97706",
            "title": "Mystery Clothes Riddles!",
            "subtitle": "I'm thinking of something you're wearing... Click to reveal!",
            "kind": "rows_reveal",
            "clicks": 4,
            "rows": [
                {"q": "1. It starts with 'S'. You wear two on your feet!", "a": "SOCKS! (Count them!)", "c": "#7c3aed", "bg": "#f5f3ff"},
                {"q": "2. It starts with 'H'. You wear it on your head!", "a": "HAT / HELMET!", "c": "#0d9488", "bg": "#f0fdfa"},
                {"q": "3. It starts with 'T'. You wear them on your legs!", "a": "TROUSERS!", "c": "#2563eb", "bg": "#eff6ff"},
                {"q": "4. It starts with 'S'. You wear them for sport!", "a": "SHOES / TRAINERS!", "c": "#e11d48", "bg": "#fff1f2"},
            ],
            "notes": (
                "SLIDE 2 — WARM-UP RIDDLE GAME (16:25–16:30 | 5 mins | 8–10 STUDENTS)\n"
                "• TEACHER'S BOOK TASK 1 WARM-UP:\n"
                "  Read Riddle 1 -> Click 1: SOCKS! Ask: 'How many socks are in this room? Let's count!'\n"
                "  SMALL-CLASS MATH: 8 kids = 16 socks (18 with teacher!) | 10 kids = 20 socks (22 with teacher!)\n"
                "• Click 2 -> HAT / HELMET!  Click 3 -> TROUSERS!  Click 4 -> SHOES / TRAINERS!\n"
                "• With 8–10 kids, make sure every child gets a turn guessing!"
            ),
        },
        {
            "badge": "PAGE 16 • ACTIVITY 1 • 6 MIN",
            "badgeBg": "#7c3aed",
            "title": "Meet the Characters & Activity 1",
            "subtitle": "Look at the photos on Page 16. Answer the questions!",
            "kind": "p16_act1",
            "clicks": 4,
            "img": p16_uri,
            "q1": [
                {"q": "1. Who's got a baseball cap?", "a": "4. baseball player", "c": "#7c3aed"},
                {"q": "2. Who is wearing a helmet?", "a": "3. ice hockey players", "c": "#0d9488"},
                {"q": "3. Who's wearing a hat?", "a": "2. the pirate", "c": "#e11d48"},
            ],
            "bonus": "Roller skating • Skateboarding • American football • Cycling!",
            "notes": (
                "SLIDE 3 — PAGE 16, ACTIVITY 1 (16:31–16:37 | 6 mins)\n"
                "• DRILL CHARACTERS (2 mins): Point to 1–4 -> clown, pirate, ice hockey players, baseball player.\n"
                "• ACTIVITY 1 (2 mins): Ask Q1–3 aloud -> Click 1–3 to reveal each answer.\n"
                "• TEACHER'S BOOK EXTENSION (Click 4): 'Which other sports need a helmet?'\n"
                "  (roller skating, skateboarding, American football, cycling)."
            ),
        },
        {
            "badge": "PAGE 16 • ACTIVITY 2 • 5 MIN",
            "badgeBg": "#0d9488",
            "title": "Activity 2: Match Top & Bottom!",
            "subtitle": "Draw lines from 1–4 to A–D in your book — then STRIKE THE POSE!",
            "kind": "p16_act2",
            "clicks": 4,
            "img": p16_uri,
            "matches": [
                {"t": "1 — B (Clown)", "c": "#e11d48"},
                {"t": "2 — D (Pirate)", "c": "#7c3aed"},
                {"t": "3 — A (Ice Hockey)", "c": "#0d9488"},
                {"t": "4 — C (Baseball)", "c": "#2563eb"},
            ],
            "notes": (
                "SLIDE 4 — PAGE 16, ACTIVITY 2: MATCH & POSE (16:37–16:42 | 5 mins)\n"
                "• MODEL (Teacher's Book Task 2): Point to photo B: 'Is this the baseball player?' -> 'NO! Clown!'\n"
                "• WORK TIME (2 mins): Students draw lines matching 1–4 with A–D.\n"
                "• POSE FEEDBACK: 4 volunteers stand up, copy the exact pose in the photo, and shout the letter!"
            ),
        },
        {
            "badge": "PAGE 16 • ACTIVITY 3 • 6 MIN",
            "badgeBg": "#2563eb",
            "title": "Activity 3: Circle the Correct Words!",
            "subtitle": "Look at the baseball player on Page 16. Circle the right words!",
            "kind": "rows_reveal",
            "clicks": 3,
            "rows": [
                {"q": "1. He is wearing a blue and white <b>cap</b> / hat / helmet.", "a": "cap", "c": "#2563eb", "bg": "#eff6ff"},
                {"q": "2. He has a red jacket / <b>T-shirt</b> / sweater and white jeans / shorts / <b>trousers</b>.", "a": "T-shirt + trousers", "c": "#7c3aed", "bg": "#f5f3ff"},
                {"q": "3. His <b>socks</b> / shoes / boots are red and his ice skates / <b>shoes</b> / trainers are red and white.", "a": "socks + shoes", "c": "#0d9488", "bg": "#f0fdfa"},
            ],
            "footer": "CHORAL CHECK: 1 volunteer reads — the WHOLE CLASS shouts the circled words!",
            "notes": (
                "SLIDE 5 — PAGE 16, ACTIVITY 3: CIRCLE THE WORDS (16:42–16:48 | 6 mins)\n"
                "• MODEL Q1 -> Click 1 ('cap'). Give 2.5 mins for students to circle Q2 & Q3.\n"
                "• CHORAL SHOUT-OUT (Teacher's Book): Pick a reader; whole class shouts each circled word!\n"
                "• Click 2 -> T-shirt + trousers | Click 3 -> socks + shoes."
            ),
        },
        {
            "badge": "PAGE 16 • ACTIVITY 4 • 6 MIN",
            "badgeBg": "#7c3aed",
            "title": "Activity 4: What Are They Wearing?",
            "subtitle": "Talk with a friend! Use the purple frames to help you.",
            "kind": "act4_cards",
            "clicks": 3,
            "banner": "USE THESE FRAMES:   \"He's wearing a ___...\"  |  \"She's wearing ___...\"  |  \"They're wearing ___...\"",
            "cards": [
                {"h": "THE CLOWN", "t": "He's wearing a red and yellow shirt, red trousers, and black shoes.", "c": "#e11d48", "bg": "#fff1f2"},
                {"h": "THE PIRATE", "t": "She's wearing a black hat, a black-and-white T-shirt, red trousers, and NO shoes!", "c": "#7c3aed", "bg": "#f5f3ff"},
                {"h": "ICE HOCKEY PLAYERS", "t": "They're wearing black helmets, orange & green sweaters, black trousers, and black ice skates!", "c": "#0d9488", "bg": "#f0fdfa"},
            ],
            "notes": (
                "SLIDE 6 — PAGE 16, ACTIVITY 4: WHAT ARE THEY WEARING? (16:48–16:54 | 6 mins)\n"
                "• TEACHER'S BOOK SUPPORT (1 min): Shy kids can jot 3–4 clothing words before speaking.\n"
                "• PAIR TALK (2.5 mins): Describe the clown, pirate, and ice hockey players.\n"
                "• FEEDBACK (2.5 mins): Pick 3 volunteers, then Click 1–3 to show the full model sentences."
            ),
        },
        {
            "badge": "BRAIN BREAK! • TPR MOVEMENT GAME • 4 MIN",
            "badgeBg": "#e11d48",
            "dark": True,
            "title": "Stand Up If You're Wearing...!",
            "subtitle": "Listen, look at your clothes, STAND UP and point!",
            "kind": "tpr",
            "clicks": 5,
            "prompts": [
                {"t": "1. SOMETHING RED!", "c": "#e11d48"},
                {"t": "2. BLUE TROUSERS OR JEANS!", "c": "#2563eb"},
                {"t": "3. SOCKS! (Everyone!)", "c": "#7c3aed"},
                {"t": "4. TRAINERS OR SHOES!", "c": "#0d9488"},
                {"t": "5. A T-SHIRT OR SWEATER!", "c": "#d97706"},
            ],
            "notes": (
                "SLIDE 7 — MID-CLASS TPR BRAIN BREAK (16:54–16:58 | 4 mins)\n"
                "• 35 minutes in — time for a 4-min movement reset!\n"
                "• Click 1–5 one by one: 'Stand up if you're wearing... SOMETHING RED!' (Point & sit down!)\n"
                "• Finish with: 'Sit down! Deep breath! Turn to Page 17 — it's DICE GAME time!'"
            ),
        },
        {
            "badge": "PAGE 17 WORD BANK • PART 1 OF 2 • 5 MIN",
            "badgeBg": "#7c3aed",
            "title": "Word Bank 1: Outfits & Colors!",
            "subtitle": "Point to Throw 1 on Page 17. Say COLOR + CLOTHING ITEM!",
            "kind": "wordbank1",
            "clicks": 0,
            "cols": [
                {"title": "THROW 1 — Outfits (Dice 1 to 3)", "c": "#7c3aed", "bg": "#f5f3ff", "items": [
                    "1. blue and yellow hockey shirt & trousers",
                    "2. white sports T-shirt & shorts",
                    "3. red pirate jacket",
                ]},
                {"title": "THROW 1 — Outfits (Dice 4 to 6)", "c": "#2563eb", "bg": "#eff6ff", "items": [
                    "4. green and purple clown costume",
                    "5. green T-shirt & black shorts",
                    "6. white jacket & black-and-white trousers",
                ]},
            ],
            "colors": [
                ["red", "#e11d48", "#fff"], ["blue", "#2563eb", "#fff"], ["yellow", "#facc15", "#0f172a"],
                ["green", "#16a34a", "#fff"], ["pink", "#ec4899", "#fff"], ["purple", "#7c3aed", "#fff"],
                ["orange", "#ea580c", "#fff"], ["brown", "#92400e", "#fff"], ["black", "#0f172a", "#fff"],
                ["white", "#fff", "#0f172a"],
            ],
            "notes": (
                "SLIDE 8 — PAGE 17 WORD BANK, PART 1 (16:58–17:03 | 5 mins)\n"
                "• CRITICAL SUB-NOTES STEP: Drill the Page 17 pictures with COLOR words BEFORE rolling dice!\n"
                "• Point to Throw 1 squares 1–6 and chant 'color + item' together + drill all 10 colors!"
            ),
        },
    ]
