"""Generate 100% offline zero-Wi-Fi HTML5 deck for Year 2 (II A, II C, II B — Sammy the Rainbow Snowman, 70 min!)."""

import base64
import json
from pathlib import Path

from snow_data import ASSETS, BASE_DIR, SNOW_CARDS, STORY_PAGES, TEACHER_NOTES, TOUCH_COLOURS


def to_uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def build_html():
    hello_uri = to_uri(ASSETS / "hello_song.mp4", "video/mp4")
    doc_uri = to_uri(ASSETS / "doctor_doctor.mp4", "video/mp4")
    hs_uri = to_uri(ASSETS / "head_shoulders.mp4", "video/mp4")
    gb_uri = to_uri(ASSETS / "goodbye_chant.mp3", "audio/mpeg")
    img_uris = {
        "IMG_WHITE": to_uri(ASSETS / "sammy_white.jpg", "image/jpeg"),
        "IMG_RAINBOW": to_uri(ASSETS / "sammy_rainbow.jpg", "image/jpeg"),
        "IMG_HAT": to_uri(ASSETS / "fc_hat.jpg", "image/jpeg"),
        "IMG_NOSE": to_uri(ASSETS / "fc_nose.jpg", "image/jpeg"),
        "IMG_MITTENS": to_uri(ASSETS / "fc_mittens.jpg", "image/jpeg"),
        "IMG_BUTTONS": to_uri(ASSETS / "fc_buttons.jpg", "image/jpeg"),
    }
    r_uri = img_uris["IMG_RAINBOW"]
    gif_uri = to_uri(ASSETS / "notebook_write.gif", "image/gif")

    fc_parts = []
    for ico, w, c in SNOW_CARDS:
        vis = f'<img src="{img_uris[ico]}" alt="{w}" style="height:64px;max-width:92%;object-fit:contain;"/>' if ico in img_uris else f'<div style="font-size:44px;line-height:1;">{ico}</div>'
        fc_parts.append(
            f'<button class="card" onclick="openFC(\'{ico}\',\'{w.upper()}\',\'{c}\')" style="border-color:{c};gap:4px;cursor:pointer;padding:6px;">'
            f'{vis}<span class="fd" style="background:{c};color:#fff;font-weight:900;font-size:14px;padding:2px 11px;border-radius:999px;">👆 Tap</span></button>'
        )
    fc_html = "".join(fc_parts)

    story_js = [
        {"t": pt, "sh": sh, "c": hx, "ico": ico, "line": ln}
        for pt, sh, hx, ico, ln in STORY_PAGES
    ]

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
<title>Year 2 English · Sammy the Rainbow Snowman! (II A, II C, II B)</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent;}}
html,body{{width:100%;height:100%;overflow:hidden;font-family:'Trebuchet MS','Comic Sans MS',system-ui,sans-serif;background:#1e1b4b;color:#0f172a;user-select:none;}}
.fd{{font-family:'Fredoka','Comic Sans MS','Trebuchet MS',sans-serif;}}
button{{cursor:pointer;font-family:inherit;border:none;}}
.shell{{width:100vw;height:100vh;display:flex;flex-direction:column;background:linear-gradient(135deg,#fffbeb 0%,#e0f2fe 55%,#fdf2f8 100%);}}
.topbar{{height:50px;background:#fff;border-bottom:3px solid #f59e0b;display:flex;align-items:center;justify-content:space-between;padding:0 12px;gap:8px;flex-shrink:0;}}
.top-l,.top-r{{display:flex;align-items:center;gap:8px;}}
.step-pill{{background:#4f46e5;color:#fff;font-weight:900;font-size:13px;padding:4px 10px;border-radius:999px;}}
.stage-wrap{{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:8px 10px;gap:10px;}}
.nav-arrow{{width:54px;height:128px;border-radius:18px;background:#4f46e5;color:#fff;font-size:28px;font-weight:900;box-shadow:0 6px 14px rgba(30,27,75,.28);flex-shrink:0;}}
.stage{{flex:1;height:100%;max-width:1180px;background:rgba(255,255,255,.95);border:4px solid #fbbf24;border-radius:22px;position:relative;overflow:hidden;}}
.slide{{position:absolute;inset:0;padding:12px 16px;display:none;flex-direction:column;gap:9px;overflow:hidden;}}
.slide.active{{display:flex;}}
.banner{{background:#fef3c7;border:2.5px solid #f59e0b;border-radius:14px;padding:6px 14px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-shrink:0;}}
.card{{background:#fff;border:3px solid #cbd5e1;border-radius:16px;padding:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;min-height:0;}}
.vid-bar{{display:flex;align-items:center;gap:12px;background:#1e1b4b;color:#fff;border-radius:14px;padding:7px 14px;flex-shrink:0;}}
.vid-box{{width:146px;height:82px;border-radius:10px;overflow:hidden;border:2.5px solid #fbbf24;background:#000;flex-shrink:0;}}
.vid-box video{{width:100%;height:100%;object-fit:contain;display:block;}}
.vid-box.expanded{{position:fixed;inset:58px 26px 26px 26px;width:auto;height:auto;z-index:80;border:5px solid #fbbf24;box-shadow:0 0 0 9999px rgba(15,23,42,.82);}}
.pill-box{{display:flex;align-items:center;gap:6px;background:#fff;border:2.5px solid #cbd5e1;border-radius:11px;padding:3px 9px;}}
.audio-bar{{display:flex;align-items:center;gap:10px;background:#1e1b4b;color:#fff;padding:8px 14px;border-radius:14px;flex-shrink:0;}}
.song-btn{{background:#10b981;color:#fff;font-weight:900;font-size:14.5px;padding:7px 14px;border-radius:10px;}}
.scrub{{flex:1;height:11px;background:#475569;border-radius:999px;overflow:hidden;cursor:pointer;}}
.scrub-fill{{height:100%;width:0%;background:#fbbf24;}}
.modal-bg{{position:fixed;inset:0;background:rgba(15,23,42,.68);display:none;align-items:center;justify-content:center;z-index:90;}}
.modal-bg.open{{display:flex;}}
.modal-card{{background:#fff;border:4px solid #4f46e5;border-radius:22px;max-width:720px;width:90%;padding:20px 24px;}}
</style>
</head>
<body>
<div class="shell">
  <header class="topbar">
    <div class="top-l">
      <button onclick="goTo(0)" class="step-pill fd">⛄ Plan</button>
      <span id="top-step" class="step-pill fd" style="background:#f59e0b;color:#0f172a;">1 / 8</span>
      <span id="top-title" class="fd" style="font-weight:900;font-size:15px;color:#1e1b4b;">Sammy the Rainbow Snowman!</span>
    </div>
    <div class="top-r">
      <div class="pill-box" style="background:#eef2ff;border-color:#6366f1;padding:3px 8px;">
        <span id="cls-dot" style="width:9px;height:9px;border-radius:50%;background:#94a3b8;display:inline-block;"></span>
        <button id="cls-clock" onclick="toggleCls()" class="fd" style="background:transparent;font-weight:900;font-size:14px;min-width:46px;">00:00</button>
        <button onclick="resetCls()" style="background:#e2e8f0;font-weight:900;font-size:11px;padding:2px 6px;border-radius:6px;">↺</button>
      </div>
      <span id="top-target" class="fd" style="font-size:13px;font-weight:900;color:#475569;background:#f1f5f9;padding:4px 10px;border-radius:999px;">Year 2 · II A / II C / II B</span>
      <button onclick="openNotes()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:13px;padding:5px 12px;border-radius:10px;">📋 Notes</button>
    </div>
  </header>
  <div class="stage-wrap">
    <button class="nav-arrow" onclick="stepSlide(-1)">◀</button>
    <main class="stage">
      <!-- SLIDE 1: PLAN + HELLO MP4 -->
      <section class="slide active" data-step="1. Welcome &amp; Hello Song!" data-target="5 min · II A · II C · II B">
        <div class="banner"><h1 class="fd" style="font-size:22px;color:#1e1b4b;">⛄🌈 Year 2 English: Sammy the Rainbow Snowman!</h1><span class="fd" style="background:#db2777;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;">60–70 Min</span></div>
        <div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:10px;flex:1;min-height:0;">
          <button class="card" onclick="goTo(1)" style="border-color:#f59e0b;gap:5px;"><span style="font-size:34px;">🎵</span><b class="fd" style="font-size:20px;">1. Rule &amp; Body Song</b><span class="fd" style="background:#f59e0b;color:#fff;padding:2px 12px;border-radius:999px;font-size:13px;font-weight:900;">7 min</span></button>
          <button class="card" onclick="goTo(2)" style="border-color:#0284c7;gap:5px;"><span style="font-size:34px;">🎨</span><b class="fd" style="font-size:20px;">2. 12 Picture Cards</b><span class="fd" style="background:#0284c7;color:#fff;padding:2px 12px;border-radius:999px;font-size:13px;font-weight:900;">10 min</span></button>
          <button class="card" onclick="goTo(3)" style="border-color:#db2777;gap:5px;"><span style="font-size:34px;">📖</span><b class="fd" style="font-size:20px;">3. Rainbow Snowman Story</b><span class="fd" style="background:#db2777;color:#fff;padding:2px 12px;border-radius:999px;font-size:13px;font-weight:900;">12 min</span></button>
          <button class="card" onclick="goTo(4)" style="border-color:#059669;gap:5px;"><span style="font-size:34px;">✏️</span><b class="fd" style="font-size:20px;">4. Touch a Colour &amp; Draw!</b><span class="fd" style="background:#059669;color:#fff;padding:2px 12px;border-radius:999px;font-size:13px;font-weight:900;">33 min</span></button>
        </div>
        <div class="vid-bar">
          <div id="h-box" class="vid-box"><video id="h-vid" controls playsinline preload="auto" src="{hello_uri}"></video></div>
          <div style="flex:1;"><div class="fd" style="font-size:17px;font-weight:900;color:#fde68a;">🎵 Super Simple Songs — Hello!</div><div style="font-size:12.5px;color:#e0e7ff;">"Hello! Hello! Can you clap your hands?"</div></div>
          <button onclick="playH()" class="song-btn fd">▶ Play / Pause</button>
          <button id="exp-h" onclick="toggleExp('h-box','exp-h')" class="fd" style="background:#f59e0b;color:#0f172a;font-weight:900;font-size:13px;padding:7px 12px;border-radius:10px;">⛶ Bigger</button>
        </div>
      </section>

      <!-- SLIDE 2: RULE + DOCTOR DOCTOR + HEAD SHOULDERS KNEES AND TOES MP4s -->
      <section class="slide" data-step="2. Rule &amp; Body Songs!" data-target="10 min · Stand Up!">
        <div class="banner" style="background:#fdf2f8;border-color:#db2777;justify-content:center;"><span class="fd" style="font-size:20px;font-weight:900;color:#9d174d;">🛑 STOP! &nbsp;·&nbsp; 👀 LOOK! &nbsp;·&nbsp; 🤔 THINK! &nbsp;·&nbsp; 🙋 RAISE YOUR HAND!</span></div>
        <div class="vid-bar" style="flex:1;justify-content:space-between;">
          <div id="doc-box" class="vid-box" style="width:210px;height:118px;"><video id="doc-vid" controls playsinline preload="metadata" src="{doc_uri}"></video></div>
          <div style="flex:1;"><div class="fd" style="font-size:19px;font-weight:900;color:#fde68a;">🩺 Song 1: Doctor, Doctor! (Super Simple Songs)</div><div style="font-size:13px;color:#e0e7ff;">"Doctor, doctor, can you help me?"</div></div>
          <button onclick="playVid('doc-vid')" class="song-btn fd">▶ Play / Pause</button>
          <button id="exp-doc" onclick="toggleExp('doc-box','exp-doc')" class="fd" style="background:#f59e0b;color:#0f172a;font-weight:900;font-size:13px;padding:7px 12px;border-radius:10px;">⛶ Bigger</button>
        </div>
        <div class="vid-bar" style="flex:1;justify-content:space-between;">
          <div id="hs-box" class="vid-box" style="width:210px;height:118px;"><video id="hs-vid" controls playsinline preload="metadata" src="{hs_uri}"></video></div>
          <div style="flex:1;"><div class="fd" style="font-size:19px;font-weight:900;color:#fde68a;">🎵 Song 2: Head, Shoulders, Knees &amp; Toes!</div><div style="font-size:13px;color:#e0e7ff;">Stand up &amp; follow along!</div></div>
          <button onclick="playVid('hs-vid')" class="song-btn fd">▶ Play / Pause</button>
          <button id="exp-hs" onclick="toggleExp('hs-box','exp-hs')" class="fd" style="background:#f59e0b;color:#0f172a;font-weight:900;font-size:13px;padding:7px 12px;border-radius:10px;">⛶ Bigger</button>
        </div>
      </section>

      <!-- SLIDE 3: 12 GIANT SPOTLIGHT FLASHCARDS -->
      <section class="slide" data-step="3. 12 Picture Cards!" data-target="10 min · Tap to Zoom!">
        <div class="banner" style="background:#e0f2fe;border-color:#0284c7;"><h2 class="fd" style="font-size:20px;color:#0c4a6e;">🎨 Tap Any Card to Zoom BIG! (6 Colours + 6 Snowman Words)</h2></div>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);gap:9px;flex:1;min-height:0;">{fc_html}</div>
      </section>

      <!-- SLIDE 4: INTERACTIVE 7-PAGE SHOUT-OUT STORY -->
      <section class="slide" data-step="4. Story: Sammy the Rainbow Snowman!" data-target="12 min · Shout the Colour!">
        <div class="banner" style="background:#fdf2f8;border-color:#db2777;">
          <h2 id="st-title" class="fd" style="font-size:20px;color:#9d174d;">📖 Page 1 · Meet Sammy!</h2>
          <div style="display:flex;gap:7px;">
            <button onclick="stepStory(-1)" class="fd" style="background:#e2e8f0;font-weight:900;font-size:14px;padding:5px 12px;border-radius:9px;">◀ Back</button>
            <button onclick="stepStory(1)" class="fd" style="background:#db2777;color:#fff;font-weight:900;font-size:14px;padding:5px 14px;border-radius:9px;">Next Page ▶</button>
          </div>
        </div>
        <div style="display:grid;grid-template-columns:1.05fr 1fr;gap:12px;flex:1;min-height:0;">
          <div id="st-vis" class="card" style="border-color:#4f46e5;padding:6px;overflow:hidden;"></div>
          <div id="st-shout-box" class="card" style="background:#64748b;color:#fff;border-color:#1e1b4b;gap:10px;">
            <div class="fd" style="font-size:20px;font-weight:900;opacity:.92;">EVERYONE SHOUT:</div>
            <div id="st-shout" class="fd" style="font-size:56px;font-weight:900;line-height:1.1;">WHITE!</div>
          </div>
        </div>
        <div class="banner" style="background:#fff;border-color:#4f46e5;justify-content:center;"><span id="st-line" class="fd" style="font-size:22px;font-weight:900;color:#1e1b4b;"></span></div>
      </section>

      <!-- SLIDE 5: TOUCH A COLOUR! ACTIVE GAME -->
      <section class="slide" data-step="5. Game: Touch a Colour!" data-target="8 min · Active!">
        <div class="banner"><h2 class="fd" style="font-size:21px;color:#78350f;">🏃 Game: TOUCH A COLOUR &amp; FREEZE!</h2><button onclick="nextTouch()" class="fd" style="background:#db2777;color:#fff;font-weight:900;font-size:16px;padding:6px 18px;border-radius:10px;">🎲 Next Colour!</button></div>
        <div id="tc-box" onclick="nextTouch()" class="card" style="flex:1;background:#2563eb;color:#fff;border-color:#1e1b4b;cursor:pointer;gap:12px;">
          <div id="tc-big" class="fd" style="font-size:74px;font-weight:900;">BLUE!</div>
          <div id="tc-sub" class="fd" style="font-size:32px;font-weight:900;background:rgba(255,255,255,.2);padding:8px 24px;border-radius:999px;">🔵 Touch something BLUE!</div>
        </div>
      </section>

      <!-- SLIDE 6: 25-MIN CALM DRAWING CRAFT -->
      <section class="slide" data-step="6. Craft: Draw YOUR Rainbow Snowman!" data-target="25 min · Quiet Craft!">
        <div class="banner" style="background:#ecfdf5;border-color:#059669;">
          <h2 class="fd" style="font-size:20px;color:#065f46;">✏️ Draw &amp; Colour YOUR Rainbow Snowman! (Pick ANY Colours!)</h2>
          <div class="pill-box"><span>⏱️</span><span id="cr-disp" class="fd" style="font-weight:900;font-size:17px;width:54px;text-align:center;">20:00</span><button id="cr-btn" onclick="toggleCr()" class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:12.5px;padding:4px 10px;border-radius:8px;">Start 20m</button><button onclick="resetCr()" style="background:#e2e8f0;font-weight:900;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button></div>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1.15fr;gap:12px;flex:1;min-height:0;">
          <div class="card" style="border-color:#059669;padding:6px;"><img src="{r_uri}" alt="Rainbow Snowman" style="max-width:100%;max-height:100%;object-fit:contain;border-radius:12px;"/></div>
          <div class="card" style="background:#ecfdf5;border-color:#059669;justify-content:space-between;padding:12px;gap:8px;">
            <div class="fd" style="font-size:21px;font-weight:900;color:#1e1b4b;text-align:left;line-height:1.55;">1️⃣ Draw a <b>SNOWMAN</b>! ⛄<br/>2️⃣ Draw a <b>HAT</b> &amp; <b>SCARF</b>! 🧶🧣<br/>3️⃣ Draw a <b>CARROT NOSE</b>! 🥕<br/>4️⃣ Draw <b>MITTENS</b> &amp; <b>BUTTONS</b>! 🧤🔘</div>
            <img src="{gif_uri}" alt="Draw on paper" style="width:185px;border-radius:12px;border:3px solid #4f46e5;"/>
          </div>
        </div>
      </section>

      <!-- SLIDE 7: CALM CRAFT PART 2 — DRAW YOURSELF IN WINTER CLOTHES! -->
      <section class="slide" data-step="7. Craft Part 2: Draw YOURSELF!" data-target="15 min · Self-Portrait!">
        <div class="banner" style="background:#fdf2f8;border-color:#db2777;">
          <h2 class="fd" style="font-size:20px;color:#9d174d;">😊 Now Draw YOURSELF in Winter Clothes! (Pick ANY Colours!)</h2>
          <span class="fd" style="background:#db2777;color:#fff;font-weight:900;font-size:13.5px;padding:4px 12px;border-radius:9px;">Flip Paper Over!</span>
        </div>
        <div style="display:grid;grid-template-columns:1.1fr 1fr;gap:12px;flex:1;min-height:0;">
          <div class="card" style="background:#fdf2f8;border-color:#db2777;justify-content:space-between;padding:14px;gap:8px;">
            <div class="fd" style="font-size:22px;font-weight:900;color:#1e1b4b;text-align:left;line-height:1.6;">1️⃣ Draw <b>YOUR face, hair &amp; nose</b>! 😊<br/>2️⃣ Draw a <b>HAT &amp; SCARF</b>! 🧶🧣<br/>3️⃣ Draw <b>MITTENS &amp; BUTTONS</b>! 🧤🔘<br/>4️⃣ Colour with <b>YOUR favourite colours</b>! 🌈</div>
            <img src="{gif_uri}" alt="Draw on paper" style="width:185px;border-radius:12px;border:3px solid #4f46e5;"/>
          </div>
          <div class="card" style="border-color:#4f46e5;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:8px;padding:10px;">
            <div class="card" style="border-color:#dc2626;padding:6px;"><img src="{img_uris['IMG_HAT']}" style="max-height:105px;object-fit:contain;"/><b class="fd" style="color:#dc2626;">HAT</b></div>
            <div class="card" style="border-color:#16a34a;padding:6px;"><img src="{img_uris['IMG_MITTENS']}" style="max-height:105px;object-fit:contain;"/><b class="fd" style="color:#16a34a;">MITTENS</b></div>
            <div class="card" style="border-color:#7c3aed;padding:6px;"><img src="{img_uris['IMG_BUTTONS']}" style="max-height:105px;object-fit:contain;"/><b class="fd" style="color:#7c3aed;">BUTTONS</b></div>
            <div class="card" style="border-color:#ea580c;padding:6px;"><img src="{img_uris['IMG_NOSE']}" style="max-height:105px;object-fit:contain;"/><b class="fd" style="color:#ea580c;">NOSE</b></div>
          </div>
        </div>
      </section>

      <!-- SLIDE 8: SHOW & GOODBYE SONG -->
      <section class="slide" data-step="8. Show Your Drawings &amp; Goodbye!" data-target="3 min · Wrap-Up">
        <div class="card" style="flex:1;background:#fdf2f8;border-color:#db2777;gap:12px;">
          <div style="font-size:56px;">⛄🌈🎉</div>
          <div class="fd" style="font-size:34px;font-weight:900;color:#9d174d;">Hold Up Your Rainbow Snowman!<br/>"I like colours!"</div>
        </div>
        <div class="audio-bar">
          <span class="fd" style="font-size:14.5px;font-weight:900;color:#fde68a;">🎧 Your Goodbye Song</span>
          <button id="btn-gb" class="song-btn fd" onclick="toggleGB()">▶ Play Goodbye Song</button>
          <button onclick="restartGB()" style="background:#4338ca;color:#fff;font-weight:900;padding:7px 11px;border-radius:9px;">↺</button>
          <div class="scrub" onclick="seekGB(event)"><div id="fill-gb" class="scrub-fill"></div></div>
          <span id="time-gb" class="fd" style="font-weight:900;font-size:13px;min-width:44px;text-align:right;">0:00</span>
        </div>
      </section>
    </main>
    <button class="nav-arrow" onclick="stepSlide(1)">▶</button>
  </div>
</div>

<div id="fc-modal" class="modal-bg" onclick="if(event.target===this)closeFC()">
  <div class="modal-card" onclick="tapFC()" style="text-align:center;min-height:66vh;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;cursor:pointer;position:relative;">
    <button onclick="event.stopPropagation();closeFC()" class="fd" style="position:absolute;top:14px;right:14px;background:#e11d48;color:#fff;font-weight:900;padding:6px 14px;border-radius:10px;">✕ Back</button>
    <div id="fc-ico" style="font-size:130px;line-height:1;"></div>
    <div id="fc-lbl" class="fd" style="font-size:58px;font-weight:900;min-height:68px;"></div>
    <div id="fc-hint" class="fd" style="font-size:16px;font-weight:900;color:#4f46e5;background:#eef2ff;padding:5px 16px;border-radius:999px;">👆 Tap card to reveal word!</div>
  </div>
</div>
<div id="notes-modal" class="modal-bg" onclick="if(event.target===this)closeNotes()">
  <div class="modal-card"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;"><h3 class="fd" style="font-size:20px;color:#312e81;">📋 Teacher Notes</h3><button onclick="closeNotes()" class="fd" style="background:#e11d48;color:#fff;font-weight:900;padding:5px 12px;border-radius:9px;">✕ Close</button></div><p id="notes-body" style="font-size:17px;line-height:1.55;"></p></div>
</div>
<script>
const NOTES={json.dumps(TEACHER_NOTES)}, STORY={json.dumps(story_js)}, TOUCH={json.dumps(TOUCH_COLOURS)};
const IMGS={json.dumps(img_uris)}, GB_SRC={json.dumps(gb_uri)};
const slides=Array.from(document.querySelectorAll('.slide'));
let cur=0, stIdx=0, tcIdx=1, clsSec=0, clsIv=null, clsOn=false, crRem=1200, crIv=null, fcWord='', fcRev=false;
const drawCls=()=>{{ const e=document.getElementById('cls-clock'); e.textContent=String(Math.floor(clsSec/60)).padStart(2,'0')+':'+String(clsSec%60).padStart(2,'0'); e.style.color=clsSec>=3000?'#dc2626':'#059669'; }};
function startCls(){{ if(clsOn)return; clsOn=true; document.getElementById('cls-dot').style.background='#10b981'; clsIv=setInterval(()=>{{clsSec++;drawCls();}},1000); drawCls(); }}
function toggleCls(){{ if(!clsOn){{startCls();return;}} if(clsIv){{clearInterval(clsIv);clsIv=null;document.getElementById('cls-dot').style.background='#f59e0b';}}else{{document.getElementById('cls-dot').style.background='#10b981';clsIv=setInterval(()=>{{clsSec++;drawCls();}},1000);}} }}
function resetCls(){{ clearInterval(clsIv);clsIv=null;clsSec=0;clsOn=false;document.getElementById('cls-dot').style.background='#94a3b8';document.getElementById('cls-clock').textContent='00:00'; }}
function render(){{ slides.forEach((s,i)=>s.classList.toggle('active',i===cur)); const s=slides[cur]; document.getElementById('top-step').textContent=(cur+1)+' / '+slides.length; document.getElementById('top-title').textContent=s.dataset.step||''; document.getElementById('top-target').textContent=s.dataset.target||''; document.getElementById('notes-body').textContent=NOTES[cur]||''; ['h-vid','doc-vid','hs-vid'].forEach(id=>{{const v=document.getElementById(id);if(v&&!v.paused)v.pause();}}); }}
function goTo(i){{ const n=Math.max(0,Math.min(slides.length-1,i)); if(n!==cur)startCls(); cur=n; render(); }}
function stepSlide(d){{ goTo(cur+d); }}
document.addEventListener('keydown',e=>{{ if(e.key==='ArrowRight')stepSlide(1); if(e.key==='ArrowLeft')stepSlide(-1); if(e.key==='Escape'){{closeNotes();closeFC();}} }});
function openNotes(){{ document.getElementById('notes-modal').classList.add('open'); }}
function closeNotes(){{ document.getElementById('notes-modal').classList.remove('open'); }}
function playH(){{ playVid('h-vid'); }}
function playVid(id){{ const v=document.getElementById(id); if(v.paused){{startCls();v.play();}}else v.pause(); }}
function toggleExp(bId,btnId){{ const on=document.getElementById(bId).classList.toggle('expanded'); document.getElementById(btnId).textContent=on?'✕ Smaller':'⛶ Bigger'; }}
document.getElementById('h-vid')?.addEventListener('play',startCls);
function speak(t){{ try{{ if('speechSynthesis'in window){{ window.speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(t); u.lang='en-GB'; u.rate=0.86; window.speechSynthesis.speak(u); }} }}catch(e){{}} }}
function openFC(ico,w,c){{ fcWord=w; fcRev=false; const box=document.getElementById('fc-ico'); if(IMGS[ico])box.innerHTML='<img src="'+IMGS[ico]+'" style="height:46vh;max-width:86%;object-fit:contain;border-radius:14px;"/>'; else box.textContent=ico; document.getElementById('fc-lbl').textContent=''; document.getElementById('fc-lbl').style.color=c; document.getElementById('fc-hint').textContent='👆 Tap card to reveal word!'; document.getElementById('fc-modal').classList.add('open'); }}
function tapFC(){{ if(!fcRev){{ fcRev=true; document.getElementById('fc-lbl').textContent=fcWord; document.getElementById('fc-hint').textContent='✅ Tap again to go back!'; speak(fcWord.toLowerCase()); }}else closeFC(); }}
function closeFC(){{ document.getElementById('fc-modal').classList.remove('open'); }}
function renderStory(){{ const p=STORY[stIdx]; document.getElementById('st-title').textContent='📖 '+p.t+' ('+(stIdx+1)+' / '+STORY.length+')'; document.getElementById('st-shout').textContent=p.sh; document.getElementById('st-shout-box').style.background=p.c; document.getElementById('st-line').textContent=p.line; const v=document.getElementById('st-vis'); if(IMGS[p.ico])v.innerHTML='<img src="'+IMGS[p.ico]+'" style="max-width:100%;max-height:100%;object-fit:contain;border-radius:12px;"/>'; else v.innerHTML='<div style="font-size:130px;line-height:1;">'+p.ico+'</div>'; }}
function stepStory(d){{ stIdx=(stIdx+d+STORY.length)%STORY.length; renderStory(); }}
function nextTouch(){{ tcIdx=(tcIdx+1)%TOUCH.length; const t=TOUCH[tcIdx]; document.getElementById('tc-box').style.background=t[1]; document.getElementById('tc-big').textContent=t[0]; document.getElementById('tc-sub').textContent=t[2]; speak('Touch something '+t[0].replace('!','')); }}
const drawCr=()=>{{ document.getElementById('cr-disp').textContent=String(Math.floor(crRem/60)).padStart(2,'0')+':'+String(crRem%60).padStart(2,'0'); }};
function toggleCr(){{ const b=document.getElementById('cr-btn'); if(crIv){{clearInterval(crIv);crIv=null;b.textContent='Start 20m';return;}} b.textContent='Pause'; crIv=setInterval(()=>{{ if(crRem>0){{crRem--;drawCr();}}else{{clearInterval(crIv);crIv=null;b.textContent='Time!';}} }},1000); }}
function resetCr(){{ clearInterval(crIv);crIv=null;crRem=1200;drawCr();document.getElementById('cr-btn').textContent='Start 20m'; }}
const gbAudio=new Audio(GB_SRC);
gbAudio.addEventListener('timeupdate',()=>{{ const d=gbAudio.duration||1, s=Math.floor(gbAudio.currentTime); document.getElementById('fill-gb').style.width=((gbAudio.currentTime/d)*100)+'%'; document.getElementById('time-gb').textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0'); }});
gbAudio.addEventListener('ended',()=>{{ document.getElementById('btn-gb').textContent='▶ Play Goodbye Song'; }});
function toggleGB(){{ if(gbAudio.paused){{gbAudio.play();document.getElementById('btn-gb').textContent='⏸ Pause';}}else{{gbAudio.pause();document.getElementById('btn-gb').textContent='▶ Play Goodbye Song';}} }}
function restartGB(){{ gbAudio.currentTime=0;gbAudio.play();document.getElementById('btn-gb').textContent='⏸ Pause'; }}
function seekGB(e){{ const r=e.currentTarget.getBoundingClientRect(); gbAudio.currentTime=((e.clientX-r.left)/r.width)*(gbAudio.duration||0); }}
renderStory(); render();
</script>
</body></html>
"""
    out = BASE_DIR / "Year2_Sammy_Rainbow_Snowman_OFFLINE.html"
    out.write_text(html, encoding="utf-8")
    print(f"Created {out.name} ({out.stat().st_size/(1024*1024):.2f} MB)")


if __name__ == "__main__":
    build_html()
