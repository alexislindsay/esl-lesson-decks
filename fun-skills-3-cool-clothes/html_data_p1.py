"""Picture-first A1 gamified slide data (Part 1: Slides 1-9)."""

COLORS_LIST = [
    ["red", "#e11d48", "#fff"], ["blue", "#2563eb", "#fff"], ["yellow", "#facc15", "#0f172a"],
    ["green", "#16a34a", "#fff"], ["pink", "#ec4899", "#fff"], ["purple", "#7c3aed", "#fff"],
    ["orange", "#ea580c", "#fff"], ["brown", "#92400e", "#fff"], ["black", "#0f172a", "#fff"],
    ["white", "#fff", "#0f172a"],
]


def build_slides_part1():
    return [
        {
            "badge": "PAGE 16 • 5 MIN", "badgeBg": "#0d9488", "dark": True,
            "title": "Cool Clothes!", "subtitle": "📖 Page 16   •   🎨 Touch a color!",
            "kind": "welcome_color", "clicks": 0,
            "colors": COLORS_LIST[:8],
            "notes": (
                "SLIDE 1 — COLOR TOUCH ROLL CALL (16:20–16:25 | 8–10 A1 STUDENTS)\n"
                "• Point to the 3 big icons: Book Page 16, Pencil, Colors.\n"
                "• GAME: Tap 'COLOR TOUCH!' — point to each child: they say their NAME + touch that color!\n"
                "• Zero reading needed! Instant smiles & color warm-up in 2 minutes."
            ),
        },
        {
            "badge": "WARM-UP GAME • 5 MIN", "badgeBg": "#d97706",
            "title": "Mystery Picture!", "subtitle": "👀 Look at the letter → Shout the word!",
            "kind": "riddle_pics", "clicks": 4,
            "items": [
                {"letter": "S...", "img": "socks", "word": "SOCKS!", "c": "#7c3aed", "bg": "#f5f3ff"},
                {"letter": "H...", "img": "r3c4", "word": "HAT!", "c": "#0d9488", "bg": "#f0fdfa"},
                {"letter": "B...", "img": "r2c1", "word": "BOOTS!", "c": "#2563eb", "bg": "#eff6ff"},
                {"letter": "J...", "img": "r1c3", "word": "JACKET!", "c": "#e11d48", "bg": "#fff1f2"},
            ],
            "notes": (
                "SLIDE 2 — MYSTERY PICTURE + SOCK COUNTER (16:25–16:30)\n"
                "• Tap Mystery Box 1 ('S...'): kids guess -> SOCKS! Now tap [+2 🧦] as you point to each child's feet!\n"
                "  (8 kids = 16 socks / 10 kids = 20 socks — count aloud in English together!)\n"
                "• Tap Boxes 2, 3, 4 -> HAT! BOOTS! JACKET! Choral shout each word 2x!"
            ),
        },
        {
            "badge": "PAGE 16 • ACT 1 • 6 MIN", "badgeBg": "#7c3aed",
            "title": "Finger Vote! 1 – 2 – 3 – 4", "subtitle": "✋ Hold up 1, 2, 3, or 4 fingers!",
            "kind": "p16_finger", "clicks": 3,
            "targets": [
                {"img": "r3c1", "lbl": "cap?", "ansImg": "baseball", "ans": "4! baseball player", "c": "#7c3aed"},
                {"img": "r3c2", "lbl": "helmet?", "ansImg": "hockey", "ans": "3! ice hockey", "c": "#0d9488"},
                {"img": "r3c4", "lbl": "hat?", "ansImg": "pirate", "ans": "2! pirate", "c": "#e11d48"},
            ],
            "notes": (
                "SLIDE 3 — FINGER VOTE GAME (Page 16, Activity 1 | 6 mins)\n"
                "• First point to Page 16 photos 1–4 and drill 4 words: clown, pirate, hockey, baseball!\n"
                "• GAME (no reading!): Point to the cap picture -> kids hold up 1, 2, 3, or 4 fingers!\n"
                "• Tap to reveal winner + ding! Repeat for helmet (3!) and hat (2!).\n"
                "• BONUS: Mime roller skating / cycling -> 'Helmet? YES!'"
            ),
        },
        {
            "badge": "PAGE 16 • ACT 2 • 5 MIN", "badgeBg": "#0d9488",
            "title": "Match & Freeze Pose!", "subtitle": "✏️ Draw lines 1–4 ↔ A–D   •   🗿 FREEZE!",
            "kind": "p16_pose", "clicks": 4,
            "matches": [
                {"t": "1 ↔ B", "who": "clown", "img": "clown", "c": "#e11d48"},
                {"t": "2 ↔ D", "who": "pirate", "img": "pirate", "c": "#7c3aed"},
                {"t": "3 ↔ A", "who": "hockey", "img": "hockey", "c": "#0d9488"},
                {"t": "4 ↔ C", "who": "baseball", "img": "baseball", "c": "#2563eb"},
            ],
            "notes": (
                "SLIDE 4 — STATUE FREEZE MATCH (Page 16, Activity 2 | 5 mins)\n"
                "• Kids draw lines 1–4 to A–D in their books (2 mins).\n"
                "• GAME: Tap '🎲 POSE!' — a character pops up big -> ALL 8–10 kids stand up and FREEZE\n"
                "  in that exact pose while shouting the matching letter ('1-B!', '2-D!', '3-A!', '4-C!')!"
            ),
        },
        {
            "badge": "PAGE 16 • ACT 3 • 6 MIN", "badgeBg": "#2563eb",
            "title": "Stand Up / Hands Up / Sit!", "subtitle": "⚾ Look at the baseball player → Circle!",
            "kind": "act3_battle", "clicks": 3,
            "battles": [
                {"opts": [["🧍", "r3c1", "cap", True], ["🙌", "r3c4", "hat", False], ["🪑", "r3c2", "helmet", False]]},
                {"opts": [["🧍", "r1c5", "T-shirt + trousers", True], ["🪑", "r1c3", "jacket + shorts", False]]},
                {"opts": [["🧍", "r2c5", "socks + shoes", True], ["🪑", "r2c6", "boots + skates", False]]},
            ],
            "notes": (
                "SLIDE 5 — STAND UP / SIT DOWN BATTLE (Page 16, Activity 3 | 6 mins)\n"
                "• No long reading! Kids vote with their BODIES before circling in pencil:\n"
                "  1. STAND = cap | HANDS UP = hat | SIT = helmet -> Tap to circle CAP!\n"
                "  2. STAND = T-shirt + trousers | SIT = jacket + shorts -> Tap to circle!\n"
                "  3. STAND = socks + shoes | SIT = boots + skates -> Tap to circle!"
            ),
        },
        {
            "badge": "PAGE 16 • ACT 4 • 6 MIN", "badgeBg": "#7c3aed",
            "title": "Mirror Mime!", "subtitle": "🎭 Mime 1 item → Class shouts COLOR + WORD!",
            "kind": "act4_mime", "clicks": 3,
            "chars": [
                {"name": "CLOWN", "img": "clown", "c": "#e11d48", "bg": "#fff1f2", "tags": [["#e11d48", "red shirt"], ["#e11d48", "red trousers"], ["#0f172a", "black shoes"]]},
                {"name": "PIRATE", "img": "pirate", "c": "#7c3aed", "bg": "#f5f3ff", "tags": [["#0f172a", "black hat"], ["#334155", "striped T-shirt"], ["#e11d48", "red trousers"]]},
                {"name": "HOCKEY", "img": "hockey", "c": "#0d9488", "bg": "#f0fdfa", "tags": [["#0f172a", "black helmet"], ["#ea580c", "orange sweater"], ["#0f172a", "ice skates"]]},
            ],
            "notes": (
                "SLIDE 6 — MIRROR MIME GAME (Page 16, Activity 4 | 6 mins)\n"
                "• Visual dots + 2-word badges replace full sentences!\n"
                "• GAME: Teacher mimes putting on a hat -> kids shout 'BLACK HAT! PIRATE!'\n"
                "  Let 3–4 kids mime putting on an item from Page 16 while the class shouts the 2-word answer!"
            ),
        },
        {
            "badge": "BRAIN BREAK! • 4 MIN", "badgeBg": "#e11d48", "dark": True,
            "title": "Color Pop! Jump Up!", "subtitle": "🎲 Tap SPIN → Wearing it? JUMP UP!",
            "kind": "tpr_spin", "clicks": 0,
            "cards": [
                {"emoji": "🔴", "lbl": "RED!", "c": "#e11d48"},
                {"emoji": "🔵", "lbl": "BLUE!", "c": "#2563eb"},
                {"emoji": "🧦", "lbl": "SOCKS!", "c": "#7c3aed"},
                {"emoji": "👟", "lbl": "SHOES!", "c": "#0d9488"},
                {"emoji": "👕", "lbl": "T-SHIRT!", "c": "#d97706"},
                {"emoji": "👖", "lbl": "TROUSERS!", "c": "#16a34a"},
                {"emoji": "⚫", "lbl": "BLACK!", "c": "#0f172a"},
                {"emoji": "⚪", "lbl": "WHITE!", "c": "#475569"},
            ],
            "notes": (
                "SLIDE 7 — COLOR POP! TPR SPINNER (16:54–16:58 | 4 mins)\n"
                "• Zero reading — giant emojis + 1 word!\n"
                "• Tap SPIN! If kids are wearing that color or item, they JUMP UP and point!\n"
                "• Do 5–6 fast spins to reset energy before turning to Page 17!"
            ),
        },
        {
            "badge": "PAGE 17 • ZAP GAME 1 • 5 MIN", "badgeBg": "#7c3aed",
            "title": "Picture Zap! Outfits & Colors", "subtitle": "👀 Look! → ⚡ Tap ZAP → Shout what's missing!",
            "kind": "zap_vocab", "clicks": 0, "showColors": True, "colors": COLORS_LIST,
            "tabs": [
                {"name": "Row 1: Outfits", "c": "#7c3aed", "tiles": [
                    {"n": 1, "img": "r1c1", "w": "blue shirt"},
                    {"n": 2, "img": "r1c2", "w": "white T-shirt"},
                    {"n": 3, "img": "r1c3", "w": "red jacket"},
                    {"n": 4, "img": "r1c4", "w": "clown costume"},
                    {"n": 5, "img": "r1c5", "w": "green T-shirt"},
                    {"n": 6, "img": "r1c6", "w": "white jacket"},
                ]},
            ],
            "notes": (
                "SLIDE 8 — MEMORY ZAP! ROW 1 + COLORS (16:58–17:03 | 5 mins)\n"
                "• Real cropped Page 17 pictures zoomed HUGE with 2-word labels!\n"
                "• Drill 1–6 aloud ('red jacket!', 'clown costume!'), then tap '⚡ ZAP ONE!'\n"
                "• 1 picture vanishes behind '?' — first kid to shout the missing 2-word item gets a Class Star!"
            ),
        },
        {
            "badge": "PAGE 17 • ZAP GAME 2 • 5 MIN", "badgeBg": "#0d9488",
            "title": "Picture Zap! Shoes, Hats & Props", "subtitle": "Tap a tab → Drill → ⚡ ZAP ONE!",
            "kind": "zap_vocab", "clicks": 0, "showColors": False,
            "tabs": [
                {"name": "👟 Shoes", "c": "#e11d48", "tiles": [
                    {"n": 1, "img": "r2c1", "w": "brown boots"},
                    {"n": 2, "img": "r2c2", "w": "purple shoes"},
                    {"n": 3, "img": "r2c3", "w": "pink shoes"},
                    {"n": 4, "img": "r2c4", "w": "yellow boots"},
                    {"n": 5, "img": "r2c5", "w": "red boots"},
                    {"n": 6, "img": "r2c6", "w": "ice skates"},
                ]},
                {"name": "🎩 Hats", "c": "#0d9488", "tiles": [
                    {"n": 1, "img": "r3c1", "w": "black cap"},
                    {"n": 2, "img": "r3c2", "w": "blue helmet"},
                    {"n": 3, "img": "r3c3", "w": "red helmet"},
                    {"n": 4, "img": "r3c4", "w": "pirate hat"},
                    {"n": 5, "img": "r3c5", "w": "red hat"},
                    {"n": 6, "img": "r3c6", "w": "chef's hat"},
                ]},
                {"name": "🎒 Props", "c": "#d97706", "tiles": [
                    {"n": 1, "img": "r4c1", "w": "brown bag"},
                    {"n": 2, "img": "r4c2", "w": "red scarf"},
                    {"n": 3, "img": "r4c3", "w": "yellow bag"},
                    {"n": 4, "img": "r4c4", "w": "red bag"},
                    {"n": 5, "img": "r4c5", "w": "bat & ball"},
                    {"n": 6, "img": "r4c6", "w": "skateboard"},
                ]},
            ],
            "notes": (
                "SLIDE 9 — MEMORY ZAP! SHOES, HATS & PROPS (17:03–17:08 | 5 mins)\n"
                "• Switch across the 3 tabs (Shoes -> Hats -> Props). Kids see the exact textbook pictures!\n"
                "• Play 2 fast rounds of '⚡ ZAP ONE!' per tab — huge laughter and instant vocab mastery!"
            ),
        },
    ]
