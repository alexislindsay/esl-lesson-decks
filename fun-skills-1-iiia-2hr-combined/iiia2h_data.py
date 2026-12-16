"""Shared data & PPTX helpers for unified 2-Hour Class III A deck (Leftover Spelling/Track2/Secret Message + Hour 2 Robot!)."""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets"
REPO = BASE_DIR.parent
sys.path.insert(0, str(REPO / "fun-skills-1-day2-iii-a-b"))
sys.path.insert(0, str(REPO / "fun-skills-1-iiia-hour2-robot"))

from iiiab_data import (  # noqa: E402
    AMBER, AMBER_LT, CREAM, DARK, EMERALD, EMERALD_LT, INDIGO, INDIGO_LT,
    MISSING_WORDS, NAVY, PINK, PINK_LT, RED, RED_LT, SKY, SKY_LT, WHITE,
    add_bg, add_header, add_img_fit, add_rect, add_txt,
)
from robot_data import COLOURS, PURPLE, ROBOT_PARTS, SIMON_CARDS  # noqa: E402

TEACHER_NOTES = [
    "SLIDE 1 (2-Hour Plan + Hello! MP4, 5 min): Unified 08:00-10:00 Class III A deck! Play Super Simple Songs 'Hello!' MP4 — auto-start count-up clock starts automatically!",
    "SLIDE 2 (Date, Weather & Class Hello, 6 min): Thursday, 17 December! Pick today's 2-part weather combo & run Left vs Right Call-and-Response Hello!",
    "SLIDE 3 (Solo Challenge: Missing Letters — 30s/45s, 15 min): Leftover from yesterday! Kids write the full word in notebooks before 30s/45s runs out, then check from the Letter Bank (+1 star each!).",
    "SLIDE 4 (Track 2 Listening — 6-Line Gap-Fill <-> Picture, 15 min): Quiet notebook focus! Number 1-6 and write the child's name from the Word Bank while Track 2 plays twice, then switch to Picture view to check!",
    "SLIDE 5 (Track 2 Answer Key, 3 min): Check all 6 children: 1. Hugo, 2. Alice, 3. Bill, 4. Sam, 5. Sue, 6. Lucy.",
    "SLIDE 6 (Secret Message + 'I like / I don't like', 10 min): Spell aloud slowly: LINE 1: I | L-I-K-E | I-C-E | C-R-E-A-M!  LINE 2: I | D-O-N-apostrophe-T | L-I-K-E | P-E-A-S! Reveal together, then kids write 2 own 'I like / I don't like' lines!",
    "SLIDE 7 (Hour 2 Energizer: Head, Shoulders, Knees & Toes MP4, 8 min): Stand up & stretch between hours! Play Super Simple Songs Head, Shoulders, Knees & Toes video!",
    "SLIDE 8 (Simon Says! Body Parts Game, 7 min): Tap any card to spotlight & speak! Only move when Teacher says 'Simon says...'",
    "SLIDE 9 (Meet the Colourful Robot — 6 Body Parts, 8 min): Elicit & tap to reveal all 6 Fun Skills 1 Unit 3 body parts: head, body, arms, hands, legs, feet!",
    "SLIDE 10 (30-Min Calm Craft: Draw, Colour & Label YOUR Robot!, 33 min): Start the 25-min timer! Kids draw their own robot, colour every part ANY colour they choose, and label all 6 body parts from the Word Bank!",
    "SLIDE 11 (Show Your Robot & Goodbye Song, 5 min): Volunteers hold up their robot ('It's got a ___ head!') -> play your custom Goodbye Chant Song!",
]


def set_notes(slide, idx: int):
    slide.notes_slide.notes_text_frame.text = TEACHER_NOTES[idx]
