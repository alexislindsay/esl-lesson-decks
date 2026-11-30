"""Slide definitions for the single-file offline HTML5 presenter (100% synced with PPTX)."""

import base64
from pathlib import Path


def _b64(path: Path, mime: str) -> str:
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{data}"


def build_offline_slide_models(assets_dir: Path, notes_list: list):
    """Return structured JSON-ready slide models with embedded base64 images & MP3."""
    imgs = {
        "p19_story": _b64(assets_dir / "page19_story.png", "image/png"),
        "p19_pirate": _b64(assets_dir / "page19_pirate_scene.png", "image/png"),
        "p20_a": _b64(assets_dir / "page20_act_a.png", "image/png"),
        "p20_c": _b64(assets_dir / "page20_act_c_splatters.png", "image/png"),
        "p21_e": _b64(assets_dir / "page21_act_e.png", "image/png"),
        "p21_class": _b64(assets_dir / "page21_act_e_classroom.png", "image/png"),
    }
    audio_uri = _b64(assets_dir / "audio_8e_school_subjects.mp3", "audio/mpeg")

    slides = [
        {
            "kind": "title",
            "badge": "CAMBRIDGE FUN FOR FLYERS • 90 MIN",
            "title": "Fun for Flyers — Pages 19–21",
            "subtitle": "Open your book to Page 19.",
            "items": [
                "1. Say your name when I point to you.",
                "2. Have your pencil and Page 19 open on your desk.",
            ],
            "clicks": 0,
        },
        {
            "kind": "img_words",
            "badge": "PAGE 19 • ACTIVITY D • 8 MIN",
            "badgeColor": "#d97706",
            "title": "Page 19, Activity D: Read the Story",
            "subtitle": "Read silently in your book and check the 10 words in the box.",
            "img": imgs["p19_story"],
            "words": [
                "city (Example)", "cloudy", "whistled", "actor", "wings",
                "climbed", "animals", "sausages", "excited", "built",
            ],
            "clicks": 0,
        },
        {
            "kind": "gaps",
            "badge": "PAGE 19 • ACTIVITY D • CLICK TO REVEAL",
            "badgeColor": "#2563eb",
            "title": "Page 19, Activity D: Missing Words (1–5)",
            "subtitle": "Read each sentence aloud, then click to reveal the missing word!",
            "example": "Example: I live in the <b>city</b>.",
            "rows": [
                {"q": "1. His dad, William, is a famous ____________ .", "a": "✓ actor"},
                {"q": "2. I saw lots of cows and other ____________ there.", "a": "✓ animals"},
                {"q": "3. We all ____________ up onto the back of his big old green tractor.", "a": "✓ climbed"},
                {"q": "4. Suddenly, Pirate got very ____________ .", "a": "✓ excited"},
                {"q": "5. David's dad ____________ loudly.", "a": "✓ whistled"},
            ],
            "clicks": 5,
        },
        {
            "kind": "q6",
            "badge": "PAGE 19 • QUESTION 6 • 4 MIN",
            "badgeColor": "#d97706",
            "title": "Page 19, Question 6: Choose the Best Name for This Story",
            "subtitle": "Show of hands: Option 1, 2, or 3?",
            "img": imgs["p19_pirate"],
            "options": ["1. Pirate loses his biscuits", "2. Pirate helps on the farm", "3. Pirate drives a tractor"],
            "winner": 1,
            "footer": "Skip Activity E on Page 19  →  Turn to Page 20!",
            "clicks": 1,
        },
        {
            "kind": "vowels",
            "badge": "PAGE 20 • UNIT 8 • ACTIVITY A",
            "badgeColor": "#2563eb",
            "title": "Page 20, Activity A: Write a, e, i, o or u",
            "subtitle": "Fill in the missing vowels in your book, then click to check!",
            "img": imgs["p20_a"],
            "cards": [
                {"blank": "1. art", "ans": "1. <span class='v'>a</span>rt", "fixed": True},
                {"blank": "2. g _ _ gr _ phy", "ans": "2. g<span class='v'>eo</span>gr<span class='v'>a</span>phy"},
                {"blank": "3. h _ st _ ry", "ans": "3. h<span class='v'>i</span>st<span class='v'>o</span>ry"},
                {"blank": "4. sp _ rt", "ans": "4. sp<span class='v'>o</span>rt"},
                {"blank": "5. l _ ng _ _ g _ s", "ans": "5. l<span class='v'>a</span>ng<span class='v'>ua</span>g<span class='v'>e</span>s"},
                {"blank": "6. m _ ths", "ans": "6. m<span class='v'>a</span>ths"},
                {"blank": "7. m _ s _ c", "ans": "7. m<span class='v'>u</span>s<span class='v'>i</span>c"},
                {"blank": "8. sc _ _ nc _", "ans": "8. sc<span class='v'>ie</span>nc<span class='v'>e</span>"},
            ],
            "clicks": 7,
        },
        {
            "kind": "gaps",
            "badge": "PAGE 20 • ACTIVITY B • CLICK TO REVEAL",
            "badgeColor": "#2563eb",
            "title": "Page 20, Activity B: Choose the Correct Words from A",
            "subtitle": "Read the clue, name the school subject, and click to check!",
            "rows": [
                {"q": "1. Famous facts about the past →", "a": "history", "c": "#d97706"},
                {"q": "2. Count and add numbers together →", "a": "maths", "c": "#2563eb"},
                {"q": "3. Learn about rocks or caves →", "a": "geography", "c": "#0f8a5f"},
                {"q": "4. Practise talking / listening and learn new words →", "a": "languages", "c": "#7c3aed"},
                {"q": "5. Play different instruments and tunes →", "a": "music", "c": "#dc2626"},
            ],
            "clicks": 5,
        },
        {
            "kind": "esa",
            "badge": "MINI-ESA 1 OF 3 • VERB FORMS • 6 MIN",
            "badgeColor": "#2563eb",
            "title": "Rule 1: How Verbs Change Shape (and When They Stay Plain!)",
            "subtitle": "Base verb (draw) vs. verb endings (draws / drew / drawing)",
            "engage": '<b>1. ENGAGE:</b> Compare: "She <span class="r">draws</span> every day." vs. "Your teacher shows you <span class="b">how to draw</span>."',
            "study": '<b>2. STUDY:</b> Verbs change endings (draws / painted / drawing), BUT after <span class="b">how to</span> or <span class="b">can</span> the verb stays PLAIN: <span class="b">how to draw</span>!',
            "tryQ": '<b>3A. TRY IT:</b> "My brother shows me how to ( plays / play / playing ) guitar."',
            "tryA": "✓ play",
            "actQ": '<b>3B. TRANSFORM:</b> "She paints flowers." → "She knows how to ____________."',
            "actA": "how to paint flowers",
            "clicks": 3,
        },
        {
            "kind": "esa",
            "badge": "MINI-ESA 2 OF 3 • NOUNS (+ s) • 6 MIN",
            "badgeColor": "#0f8a5f",
            "title": "Rule 2: One Thing vs. Many Things (Singular & Plural Nouns)",
            "subtitle": "Spot when a sentence needs a plural noun with -s!",
            "engage": '<b>1. ENGAGE:</b> a painting (1 picture) → <span class="g">paintings</span> (many!) &nbsp;|&nbsp; an artist (1 person) → <span class="g">artists</span> (many!)',
            "study": '<b>2. STUDY:</b> NO <span class="r">a / an</span> = use PLURAL <span class="g">(+ s)</span>: <span class="g">paints</span> (colors) • <span class="g">paintings</span> (pictures) • <span class="g">artists</span> (people)',
            "tryQ": '<b>3A. TRY IT:</b> "Students look at colourful ( painting / paintings ) in the museum."',
            "tryA": "✓ paintings",
            "actQ": '<b>3B. TRANSFORM:</b> Make it PLURAL: "A famous artist uses a brush." → "Famous ______ use ______."',
            "actA": "artists ... brushes",
            "clicks": 3,
        },
        {
            "kind": "esa",
            "badge": "MINI-ESA 3 OF 3 • -ING FORM • 6 MIN",
            "badgeColor": "#d97706",
            "title": "Rule 3: The Gerund (Action + -ing = an Activity!)",
            "subtitle": "When we name an activity after 'good at' or 'enjoy', add -ing!",
            "engage": '<b>1. ENGAGE:</b> Which sentence is right? &nbsp; <span class="r">A) I am good at draw.</span> &nbsp;&nbsp; <span class="g">B) I am good at drawing.</span>',
            "study": '<b>2. STUDY:</b> Add <span class="a">-ing</span> to turn a verb into an activity (gerund)! Always use <span class="a">verb + -ing</span> after: <span class="b">good at • enjoy • like • love</span>',
            "tryQ": '<b>3A. TRY IT:</b> "If you are good at ( swim / swimming ), you enjoy sport!"',
            "tryA": "✓ swimming",
            "actQ": '<b>3B. YOUR TURN:</b> Tell your partner: "I am good at _____-ing, and I enjoy _____-ing!"',
            "actA": "e.g. drawing / playing!",
            "clicks": 3,
        },
        {
            "kind": "splatters",
            "badge": "PAGE 20 • ACTIVITY C • APPLY ALL 3 RULES",
            "badgeColor": "#dc2626",
            "title": "Page 20, Activity C: Complete the Sentences About Art",
            "subtitle": "Use Rules 1, 2 & 3 in your book, then click to overlay each answer!",
            "img": imgs["p20_c"],
            "cards": [
                {"q": "1. Orange (Rule 1): Your teacher shows you how to ________ with pencils.", "a": "✓ 1. Orange: Your teacher shows you how to <b>draw</b> with pencils.", "ov": [{"t": "draw", "x": 18, "y": 34.5}]},
                {"q": "2. Green (Rule 3): If you are very good at ________ you usually enjoy doing this!", "a": "✓ 2. Green: If you are very good at <b>drawing</b> you usually enjoy doing this!", "ov": [{"t": "drawing", "x": 58.5, "y": 25.5}]},
                {"q": "3. Pink (Rule 2): You sometimes use brushes, clean water and ________ in this class.", "a": "✓ 3. Pink: You sometimes use brushes, clean water and <b>paints</b> in this class.", "ov": [{"t": "paints", "x": 40, "y": 81.2}]},
                {"q": "4. Blue (Rule 2): Students look at ________ by famous ________. Do you?", "a": "✓ 4. Blue: Students look at <b>paintings</b> by famous <b>artists</b>. Do you?", "ov": [{"t": "paintings", "x": 80, "y": 72.5}, {"t": "artists", "x": 80, "y": 84.8}]},
            ],
            "clicks": 4,
        },
        {
            "kind": "models",
            "badge": "PAGE 21 • ACTIVITY D • MODELS",
            "badgeColor": "#7c3aed",
            "title": "Page 21, Activity D: 3 Simple Models (Using Our 3 Rules!)",
            "subtitle": "Notice how each short model uses Rule 1, Rule 2, or Rule 3 from Page 20!",
            "models": [
                {"c": "#2563eb", "bg": "#eff6ff", "html": "<b>Rule 1 (how to + verb) • Music:</b> Your teacher shows you <span class='b'>how to play</span> the piano."},
                {"c": "#0f8a5f", "bg": "#ecfdf5", "html": "<b>Rule 2 (plural nouns + s) • Geography:</b> In geography, you look at <span class='g'>maps</span> and <span class='g'>countries</span>."},
                {"c": "#d97706", "bg": "#fef3c7", "html": "<b>Rule 3 (good at + -ing) • Music:</b> I am <span class='a'>good at singing</span> songs."},
            ],
            "footer": "YOUR TOOLKIT:  1. shows you how to [verb]  |  2. look at / use [nouns + s]  |  3. good at [-ing]",
            "clicks": 3,
        },
        {
            "kind": "writing",
            "badge": "PAGE 21 • ACTIVITY D • WRITING",
            "badgeColor": "#0f8a5f",
            "title": "Page 21, Activity D: Write About Sport and Science",
            "subtitle": "Slot the matching blue, green, or amber words into your 3 frames!",
            "cols": [
                {
                    "title": "1. Sport", "c": "#0f8a5f", "bg": "#ecfdf5",
                    "hints": ["<span class='b'>Rule 1:</span> play football • throw a ball", "<span class='g'>Rule 2:</span> balls • team games", "<span class='a'>Rule 3:</span> running • jumping"],
                    "sample": '"Your teacher shows you how to play football. I am good at running!"',
                },
                {
                    "title": "2. Science", "c": "#2563eb", "bg": "#eff6ff",
                    "hints": ["<span class='b'>Rule 1:</span> do experiments • use a microscope", "<span class='g'>Rule 2:</span> animals • plants • planets", "<span class='a'>Rule 3:</span> studying • testing"],
                    "sample": '"In science, you do experiments and learn about animals and plants."',
                },
            ],
            "clicks": 2,
        },
        {
            "kind": "audio",
            "badge": "PAGE 21 • ACTIVITY E • LISTENING",
            "badgeColor": "#2563eb",
            "title": "Page 21, Activity E: Listen and Write",
            "subtitle": "Look at the Monday notepad on Page 21. Play the audio inline below (Play TWICE!).",
            "img": imgs["p21_e"],
            "audioUri": audio_uri,
            "cues": ["1. A surname (spelled out!)", "2. A bus number", "3. A sport", "4. A clock time", "5. A lunch food"],
            "clicks": 0,
        },
        {
            "kind": "gaps",
            "badge": "PAGE 21 • ACTIVITY E • ANSWERS",
            "badgeColor": "#0f8a5f",
            "title": "Page 21, Activity E: Listening Answers",
            "subtitle": "Check your Monday notepad! Click to reveal each verified answer one by one.",
            "example": "Monday — Example: Meet in the town <b>square</b>",
            "rows": [
                {"q": "1. See art by: Alex", "a": "Magus"},
                {"q": "2. Bus number:", "a": "28"},
                {"q": "3. Sport to read about:", "a": "tennis"},
                {"q": "4. Time parents should come:", "a": "4:30 (half past four)"},
                {"q": "5. For lunch, can have:", "a": "sandwiches"},
            ],
            "clicks": 5,
        },
        {
            "kind": "game",
            "badge": "FINAL 5 MINUTES • TEAM CHALLENGE",
            "title": "Team Challenge: School Subjects Game!",
            "subtitle": "Team 1 vs. Team 2 — Take turns picking a number!",
            "url": "https://www.baamboozle.com/game/168459",
            "clicks": 0,
        },
    ]

    for idx, slide in enumerate(slides):
        slide["notes"] = notes_list[idx] if idx < len(notes_list) else ""
    return slides
