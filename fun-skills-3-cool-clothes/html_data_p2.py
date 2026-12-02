"""Picture-first A1 gamified slide data (Part 2: Slides 10-17)."""

DICE_GRID = [
    {"label": "1. Outfit", "color": "#7c3aed", "items": [
        ["r1c1", "blue shirt"], ["r1c2", "white T-shirt"], ["r1c3", "red jacket"],
        ["r1c4", "clown costume"], ["r1c5", "green T-shirt"], ["r1c6", "white jacket"],
    ]},
    {"label": "2. Shoes", "color": "#e11d48", "items": [
        ["r2c1", "brown boots"], ["r2c2", "purple shoes"], ["r2c3", "pink shoes"],
        ["r2c4", "yellow boots"], ["r2c5", "red boots"], ["r2c6", "ice skates"],
    ]},
    {"label": "3. Hat", "color": "#0d9488", "items": [
        ["r3c1", "black cap"], ["r3c2", "blue helmet"], ["r3c3", "red helmet"],
        ["r3c4", "pirate hat"], ["r3c5", "red hat"], ["r3c6", "chef's hat"],
    ]},
    {"label": "4. Prop", "color": "#d97706", "items": [
        ["r4c1", "brown bag"], ["r4c2", "red scarf"], ["r4c3", "yellow bag"],
        ["r4c4", "red bag"], ["r4c5", "bat & ball"], ["r4c6", "skateboard"],
    ]},
]


def build_slides_part2():
    return [
        {
            "badge": "PAGE 17 • ANIMATED DEMO • 5 MIN", "badgeBg": "#e11d48",
            "title": "Watch the Dice! (3 – 2 – 1 – 6)", "subtitle": "🎲 Tap DEMO ROLL → Watch the picture pop in!",
            "kind": "dice_demo", "clicks": 0,
            "grid": DICE_GRID, "demoRolls": [3, 2, 1, 6],
            "notes": (
                "SLIDE 10 — ANIMATED POP-UP DEMO DICE (17:08–17:13 | 5 mins)\n"
                "• Tap '🎲 ROLL DEMO (T1..T4)' 4 times! Each time, the big 3D die pops up, tumbles, lands on\n"
                "  3 -> 2 -> 1 -> 6, lights up the textbook square, and drops the picture + 2-word label in!\n"
                "• Zero long explanation needed — A1 kids understand instantly by watching!"
            ),
        },
        {
            "badge": "PAGE 17 • LIVE DICE SHOW • 12 MIN", "badgeBg": "#0d9488",
            "title": "Shout STOP! Roll Your Outfit!", "subtitle": "🎲 Spin → Kid shouts STOP! → Copy the 2 words!",
            "kind": "dice_game", "clicks": 0,
            "grid": DICE_GRID,
            "notes": (
                "SLIDE 11 — SHOUT STOP! LIVE SPOTLIGHT DICE (17:13–17:25 | 8–10 STUDENTS)\n"
                "• Kids don't even have to leave their desks! Tap '🎲 SPIN DIE!' -> die tumbles huge on screen!\n"
                "• The spotlight student shouts 'STOP!' -> tap STOP -> die lands, square glows, picture + 2-word\n"
                "  spelling pops up! Whole class shouts 'PINK SHOES!' -> student writes it on Page 17!\n"
                "• Tap '↺ NEXT STUDENT' for each of your 8–10 kids!"
            ),
        },
        {
            "badge": "PAGE 17 • ACT 6A • 10 MIN", "badgeBg": "#d97706",
            "title": "Watch & Draw!", "subtitle": "👀 Watch the hand → ✏️ Draw → 🎨 Color → 🏷️ Label!",
            "kind": "draw_video", "clicks": 0,
            "wordStrip": [
                ["r1c3", "jacket"], ["r1c4", "costume"], ["r2c3", "shoes"], ["r2c1", "boots"],
                ["r2c6", "skates"], ["r3c1", "cap"], ["r3c4", "hat"], ["r3c2", "helmet"],
                ["r4c3", "bag"], ["r4c2", "scarf"], ["r4c6", "skateboard"],
            ],
            "notes": (
                "SLIDE 12 — WATCH & DRAW! (17:25–17:35 | 10 mins)\n"
                "• ZERO READING! Point silently to the looping animated video of the hand drawing, coloring,\n"
                "  and writing arrows + labels ('cap', 'jacket', 'shoes', 'skateboard').\n"
                "• Leave this looping while kids draw & label! They copy words straight from the Picture Strip below!"
            ),
        },
        {
            "badge": "PAGE 17 • ACT 6B • 6 MIN", "badgeBg": "#e11d48",
            "title": "Fashion Runway!", "subtitle": "🚶 Walk!  •  🗣️ \"My ___!\"  •  👏 Clap Meter!",
            "kind": "runway", "clicks": 0,
            "notes": (
                "SLIDE 13 — FASHION RUNWAY SHOW & TELL (17:35–17:41 | 8–10 STUDENTS)\n"
                "• Every student (all 8–10!) walks between the desks holding up their drawing & says 2–4 words:\n"
                "  'Red jacket! Pink shoes! Skateboard!'\n"
                "• Seated kids shout 'ME TOO!' if they have the same item — tap '👏 CLAP!' to boost the meter!"
            ),
        },
        {
            "badge": "4 CORNERS GAME • 4 MIN", "badgeBg": "#7c3aed",
            "title": "Odd One Out! 1 – 2 – 3 – 4", "subtitle": "✋ Hold up 1, 2, 3, or 4 fingers!",
            "kind": "odd_pics", "clicks": 0,
            "rounds": [
                {"pics": [["r3c1", "cap"], ["r3c4", "hat"], ["r3c2", "helmet"], ["r2c1", "boots"]], "odd": 3, "why": "4! 👟 FEET ≠ 🎩 HEAD!"},
                {"pics": [["r2c2", "shoes"], ["r4c3", "bag"], ["r2c6", "skates"], ["r2c3", "shoes"]], "odd": 1, "why": "2! 🎒 BAG ≠ 👟 FEET!"},
                {"pics": [["r1c3", "jacket"], ["r1c4", "costume"], ["r4c6", "skateboard"], ["r1c1", "shirt"]], "odd": 2, "why": "3! 🛹 PLAY ≠ 👕 WEAR!"},
            ],
            "notes": (
                "SLIDE 14 — PICTURE ODD ONE OUT! (Movers Speaking Part 3 | 4 mins)\n"
                "• PURE PICTURES! Kids hold up 1, 2, 3, or 4 fingers (or point to 4 corners of the room!).\n"
                "• Tap the odd picture to reveal with chime + simple icon cue ('FEET ≠ HEAD!')."
            ),
        },
        {
            "badge": "PAGE 17 • ACT 7 • 3 MIN", "badgeBg": "#0d9488",
            "title": "Weather Mime!", "subtitle": "🎲 Spin Weather → Shout 1 word & MIME!",
            "kind": "weather_mime", "clicks": 0,
            "weathers": [
                {"icon": "❄️", "name": "COLD!", "c": "#2563eb", "bg": "#eff6ff", "hint": "coat • scarf • boots"},
                {"icon": "☀️", "name": "SUNNY!", "c": "#d97706", "bg": "#fef3c7", "hint": "cap • T-shirt • shorts"},
                {"icon": "⚽", "name": "SPORT!", "c": "#e11d48", "bg": "#fff1f2", "hint": "boots • helmet • skates"},
            ],
            "notes": (
                "SLIDE 15 — WEATHER MIME GAME (Page 17, Activity 7 + Page 15 Bonus | 3 mins)\n"
                "• Tap '🎲 SPIN WEATHER!' -> ❄️ COLD! Kids shiver, mime putting on a coat/scarf & shout 'COAT!'\n"
                "• ☀️ SUNNY! -> mime cap/shorts! ⚽ SPORT! -> mime kicking ball / skating!\n"
                "• Optional sub-notes bonus: quick flip to Page 15 if you want!"
            ),
        },
        {
            "badge": "BONUS GAME • 8–10 KIDS • 4 MIN", "badgeBg": "#e11d48",
            "title": "Spy Eyes! Who Is It?", "subtitle": "👀 Look at the 3 picture clues → Guess WHO!",
            "kind": "spy_eyes", "clicks": 0,
            "notes": (
                "SLIDE 16 — VISUAL SPY EYES! (Fashion Detective — ZERO READING! | 3–5 mins)\n"
                "• Secretly pick 1 child in the room. Tap 1 Color + 1 Icon for Clue 1, Clue 2, Clue 3!\n"
                "• Example: [🔵 + 👕] -> [⚫ + 👖] -> [⚪ + 👟]. Kids look around and shout the classmate's name!\n"
                "• Winner comes up and taps the 3 visual clues for the next secret student!"
            ),
        },
        {
            "badge": "BYE BYE! • 17:48–17:50", "badgeBg": "#0d9488", "dark": True,
            "title": "High-Five Flash!", "subtitle": "📕→🎒   •   ✏️→🎒   •   ✋ Name 1 picture!",
            "kind": "exit_flash", "clicks": 0,
            "deck": [
                ["r1c3", "red jacket"], ["r2c3", "pink shoes"], ["r3c4", "pirate hat"],
                ["r3c1", "black cap"], ["r4c6", "skateboard"], ["r2c6", "ice skates"],
                ["r2c1", "brown boots"], ["r4c2", "red scarf"], ["r3c2", "blue helmet"],
                ["r4c3", "yellow bag"],
            ],
            "notes": (
                "SLIDE 17 — HIGH-FIVE FLASH EXIT TICKET (17:48–17:50 | 2 mins)\n"
                "• Pack books & pencils ('Zaini pronti!').\n"
                "• Tap '⚡ FLASH!' for each of your 8–10 kids as they line up -> they shout the picture -> HIGH FIVE!\n"
                "• Escort class to 1st floor next to caretakers' (bidelli) desk at 17:50!"
            ),
        },
    ]
