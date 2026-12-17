"""Generate 100% offline zero-Wi-Fi HTML5 deck for Class III A Hour 2 (60 min · Colourful Robot Craft & Body Parts)."""

import base64
import json
from pathlib import Path

from robot_data import ASSETS, BASE_DIR, BODY_FC, COLOURS, ROBOT_PARTS, SIMON_CARDS, TEACHER_NOTES


def to_uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def build_html():
    rob_uri = to_uri(ASSETS / "robot_parts.jpg", "image/jpeg")
    hello_uri = to_uri(ASSETS / "hello_song.mp4", "video/mp4")
    doc_uri = to_uri(ASSETS / "doctor_doctor.mp4", "video/mp4")
    hs_uri = to_uri(ASSETS / "head_shoulders.mp4", "video/mp4")
    gif_uri = to_uri(ASSETS / "notebook_write.gif", "image/gif")
    gb_uri = to_uri(ASSETS / "goodbye_chant.mp3", "audio/mpeg")
    body_imgs = {k: to_uri(ASSETS / "body_fc" / f"{k}.jpg", "image/jpeg") for k in ("eye", "ear", "nose", "arm", "foot")}
    bfc_parts = []
    for ico, lbl, c in BODY_FC:
        vis = f'<img src="{body_imgs[ico[4:]]}" alt="{lbl}" style="height:86px;max-width:92%;object-fit:contain;"/>' if ico.startswith("IMG_") else f'<div style="font-size:56px;line-height:1;">{ico}</div>'
        bfc_parts.append(
            f'<button class="card" onclick="openBFC(\'{ico}\',\'{lbl.upper()}\',\'{c}\')" style="border-color:{c};gap:6px;padding:6px;">'
            f'{vis}<span class="fd" style="background:{c};color:#fff;font-weight:900;font-size:14.5px;padding:2px 12px;border-radius:999px;">👆 Tap</span></button>'
        )
    bfc_html = "".join(bfc_parts)

    simon_html = "".join(
        f'<button class="card" onclick="spotSimon(\'{ico}\',\'{w}\',\'{cmd}\',\'{c}\')" style="border-color:{c};gap:5px;cursor:pointer;">'
        f'<div style="font-size:44px;line-height:1;">{ico}</div><div class="fd" style="font-size:21px;font-weight:900;color:#1e1b4b;">{w}</div>'
        f'<div style="font-size:12.5px;font-weight:800;color:#475569;">{cmd}</div></button>'
        for ico, w, cmd, c in SIMON_CARDS
    )
    part_btns = "".join(
        f'<button class="card r-part" data-txt="{p.upper()} ({d})" onclick="revPart(this,\'{p}\')" '
        f'style="flex-direction:row;justify-content:space-between;padding:8px 14px;border-color:{c};cursor:pointer;">'
        f'<span class="fd" style="font-size:20px;font-weight:900;color:{c};">🤖 Part {i+1}</span>'
        f'<span class="rp-lbl fd" style="background:{c};color:#fff;padding:4px 14px;border-radius:9px;font-size:16px;font-weight:900;">👆 Tap to Reveal</span></button>'
        for i, (p, d, c) in enumerate(ROBOT_PARTS)
    )
    col_pills = "".join(
        f'<span class="fd" style="background:{hx};color:#fff;font-weight:900;font-size:18px;padding:5px 15px;border-radius:999px;">{nm}</span>'
        for nm, hx in COLOURS
    )
    wb_btns = "".join(
        f'<button onclick="speak(\'{p}\')" class="fd" style="background:#ecfdf5;border:2.5px solid {c};border-radius:11px;padding:10px 4px;font-size:23px;font-weight:900;color:#1e1b4b;">{p}</button>'
        for p, _d, c in ROBOT_PARTS
    )

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
<title>Class III A · Hour 2 — Move Your Body &amp; Colourful Robot Craft (60 Min)</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent;}}
html,body{{width:100%;height:100%;overflow:hidden;font-family:'Trebuchet MS','Comic Sans MS',system-ui,sans-serif;background:#1e1b4b;color:#0f172a;user-select:none;}}
.fd{{font-family:'Fredoka','Comic Sans MS','Trebuchet MS',sans-serif;}}
button{{cursor:pointer;font-family:inherit;border:none;}}
.shell{{width:100vw;height:100vh;display:flex;flex-direction:column;background:linear-gradient(135deg,#fffbeb 0%,#fef3c7 50%,#e0f2fe 100%);}}
.topbar{{height:50px;background:#fff;border-bottom:3px solid #f59e0b;display:flex;align-items:center;justify-content:space-between;padding:0 12px;gap:8px;flex-shrink:0;}}
.top-l,.top-r{{display:flex;align-items:center;gap:8px;}}
.step-pill{{background:#4f46e5;color:#fff;font-weight:900;font-size:13px;padding:4px 10px;border-radius:999px;}}
.stage-wrap{{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:8px 10px;gap:10px;}}
.nav-arrow{{width:54px;height:128px;border-radius:18px;background:#4f46e5;color:#fff;font-size:28px;font-weight:900;box-shadow:0 6px 14px rgba(30,27,75,.28);flex-shrink:0;}}
.stage{{flex:1;height:100%;max-width:1180px;background:rgba(255,255,255,.94);border:4px solid #fbbf24;border-radius:22px;position:relative;overflow:hidden;}}
.slide{{position:absolute;inset:0;padding:12px 16px;display:none;flex-direction:column;gap:9px;overflow:hidden;}}
.slide.active{{display:flex;}}
.banner{{background:#fef3c7;border:2.5px solid #f59e0b;border-radius:14px;padding:6px 14px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-shrink:0;}}
.card{{background:#fff;border:3px solid #cbd5e1;border-radius:16px;padding:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;min-height:0;}}
.pill-box{{display:flex;align-items:center;gap:6px;background:#fff;border:2.5px solid #cbd5e1;border-radius:11px;padding:3px 9px;}}
.vid-bar{{display:flex;align-items:center;gap:12px;background:#1e1b4b;color:#fff;border-radius:14px;padding:7px 14px;flex-shrink:0;}}
.vid-box{{width:146px;height:82px;border-radius:10px;overflow:hidden;border:2.5px solid #fbbf24;background:#000;flex-shrink:0;}}
.vid-box video{{width:100%;height:100%;object-fit:contain;display:block;}}
.vid-box.expanded{{position:fixed;inset:58px 26px 26px 26px;width:auto;height:auto;z-index:80;border:5px solid #fbbf24;box-shadow:0 0 0 9999px rgba(15,23,42,.82);}}
.audio-bar{{display:flex;align-items:center;gap:10px;background:#1e1b4b;color:#fff;padding:8px 14px;border-radius:14px;flex-shrink:0;}}
.song-btn{{background:#10b981;color:#fff;font-weight:900;font-size:14.5px;padding:7px 14px;border-radius:10px;}}
.scrub{{flex:1;height:11px;background:#475569;border-radius:999px;overflow:hidden;cursor:pointer;}}
.scrub-fill{{height:100%;width:0%;background:#fbbf24;}}
.modal-bg{{position:fixed;inset:0;background:rgba(15,23,42,.65);display:none;align-items:center;justify-content:center;z-index:90;}}
.modal-bg.open{{display:flex;}}
.modal-card{{background:#fff;border:4px solid #4f46e5;border-radius:20px;max-width:680px;width:92%;padding:18px 22px;}}
</style>
</head>
<body>
<div class="shell">
  <header class="topbar">
    <div class="top-l">
      <button onclick="goTo(0)" class="step-pill fd">🤖 Hour 2</button>
      <span id="top-step" class="step-pill fd" style="background:#f59e0b;color:#0f172a;">1 / 8</span>
      <span id="top-title" class="fd" style="font-weight:900;font-size:15px;color:#1e1b4b;">Move Your Body!</span>
    </div>
    <div class="top-r">
      <div class="pill-box" style="background:#eef2ff;border-color:#6366f1;padding:3px 8px;">
        <span id="cls-dot" style="width:9px;height:9px;border-radius:50%;background:#94a3b8;display:inline-block;"></span>
        <button id="cls-clock" onclick="toggleCls()" class="fd" style="background:transparent;font-weight:900;font-size:14px;min-width:46px;">00:00</button>
        <button onclick="resetCls()" style="background:#e2e8f0;font-weight:900;font-size:11px;padding:2px 6px;border-radius:6px;">↺</button>
      </div>
      <span id="top-target" class="fd" style="font-size:13px;font-weight:900;color:#475569;background:#f1f5f9;padding:4px 10px;border-radius:999px;">Class III A · 60 min</span>
      <button onclick="openNotes()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:13px;padding:5px 12px;border-radius:10px;">📋 Notes</button>
    </div>
  </header>
  <div class="stage-wrap">
    <button class="nav-arrow" onclick="stepSlide(-1)">◀</button>
    <main class="stage">
      <!-- SLIDE 1: HELLO SONG + PLAN -->
      <section class="slide active" data-step="1. Welcome &amp; Hello Song!" data-target="5 min · Fun Skills 1">
        <div class="banner"><h1 class="fd" style="font-size:21px;color:#1e1b4b;">🤖 Move Your Body! Songs, Body Flashcards &amp; Colourful Robot!</h1><span class="fd" style="background:#4f46e5;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;">55 Min</span></div>
        <div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:10px;flex:1;min-height:0;">
          <button class="card" onclick="goTo(1)" style="border-color:#f59e0b;gap:4px;"><span style="font-size:32px;">🎵</span><b class="fd" style="font-size:20px;">1. Doctor &amp; Body Songs</b><span class="fd" style="background:#f59e0b;color:#fff;padding:2px 11px;border-radius:999px;font-size:13px;font-weight:900;">10 min</span></button>
          <button class="card" onclick="goTo(2)" style="border-color:#0284c7;gap:4px;"><span style="font-size:32px;">👀</span><b class="fd" style="font-size:20px;">2. 8 Body Parts Cards</b><span class="fd" style="background:#0284c7;color:#fff;padding:2px 11px;border-radius:999px;font-size:13px;font-weight:900;">8 min</span></button>
          <button class="card" onclick="goTo(3)" style="border-color:#10b981;gap:4px;"><span style="font-size:32px;">🕺</span><b class="fd" style="font-size:20px;">3. Simon Says &amp; Robot</b><span class="fd" style="background:#10b981;color:#fff;padding:2px 11px;border-radius:999px;font-size:13px;font-weight:900;">12 min</span></button>
          <button class="card" onclick="goTo(6)" style="border-color:#db2777;gap:4px;"><span style="font-size:32px;">✏️</span><b class="fd" style="font-size:20px;">4. Draw &amp; Label Robot!</b><span class="fd" style="background:#db2777;color:#fff;padding:2px 11px;border-radius:999px;font-size:13px;font-weight:900;">25 min</span></button>
        </div>
        <div class="vid-bar">
          <div id="h-box" class="vid-box"><video id="h-vid" controls playsinline preload="metadata" src="{hello_uri}"></video></div>
          <div style="flex:1;"><div class="fd" style="font-size:17px;font-weight:900;color:#fde68a;">🎵 Super Simple Songs — Hello!</div><div style="font-size:12.5px;color:#e0e7ff;">"Hello! Hello! How are you?"</div></div>
          <button onclick="playV('h-vid')" class="song-btn fd">▶ Play / Pause</button>
          <button id="exp-h" onclick="toggleExp('h-box','exp-h')" class="fd" style="background:#f59e0b;color:#0f172a;font-weight:900;font-size:13px;padding:7px 12px;border-radius:10px;">⛶ Bigger</button>
        </div>
      </section>

      <!-- SLIDE 2: SONG-HEAVY ENERGIZER (DOCTOR DOCTOR + HEAD SHOULDERS!) -->
      <section class="slide" data-step="2. Body Songs: Doctor &amp; Head Shoulders!" data-target="10 min · Stand Up!">
        <div class="banner" style="background:#eef2ff;border-color:#4f46e5;"><h2 class="fd" style="font-size:21px;color:#1e1b4b;">🎵 Song Time! Doctor, Doctor &amp; Head, Shoulders, Knees &amp; Toes!</h2><span class="fd" style="background:#4f46e5;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;">Stand Up!</span></div>
        <div class="vid-bar" style="flex:1;justify-content:space-between;">
          <div id="doc-box" class="vid-box" style="width:210px;height:118px;"><video id="doc-vid" controls playsinline preload="metadata" src="{doc_uri}"></video></div>
          <div style="flex:1;"><div class="fd" style="font-size:19px;font-weight:900;color:#fde68a;">🩺 Song 1: Doctor, Doctor! (Super Simple Songs)</div><div style="font-size:13px;color:#e0e7ff;">Stand up &amp; act it out!</div></div>
          <button onclick="playV('doc-vid')" class="song-btn fd">▶ Play / Pause</button>
          <button id="exp-doc" onclick="toggleExp('doc-box','exp-doc')" class="fd" style="background:#f59e0b;color:#0f172a;font-weight:900;font-size:13px;padding:7px 12px;border-radius:10px;">⛶ Bigger</button>
        </div>
        <div class="vid-bar" style="flex:1;justify-content:space-between;">
          <div id="hs-box" class="vid-box" style="width:210px;height:118px;"><video id="hs-vid" controls playsinline preload="metadata" src="{hs_uri}"></video></div>
          <div style="flex:1;"><div class="fd" style="font-size:19px;font-weight:900;color:#fde68a;">🎵 Song 2: Head, Shoulders, Knees &amp; Toes!</div><div style="font-size:13px;color:#e0e7ff;">🐢 SLOW → 🚶 NORMAL → 🚀 SUPER FAST!</div></div>
          <button onclick="playV('hs-vid')" class="song-btn fd">▶ Play / Pause</button>
          <button id="exp-hs" onclick="toggleExp('hs-box','exp-hs')" class="fd" style="background:#f59e0b;color:#0f172a;font-weight:900;font-size:13px;padding:7px 12px;border-radius:10px;">⛶ Bigger</button>
        </div>
      </section>

      <!-- SLIDE 3: 8 GIANT SPOTLIGHT BODY-PARTS FLASHCARDS -->
      <section class="slide" data-step="3. 8 Body Parts Flashcards!" data-target="8 min · Tap to Zoom!">
        <div class="banner" style="background:#e0f2fe;border-color:#0284c7;"><h2 class="fd" style="font-size:20px;color:#0c4a6e;">👀 Tap Any Body Part Card to Zoom BIG &amp; Elicit!</h2></div>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:1fr 1fr;gap:10px;flex:1;min-height:0;">{bfc_html}</div>
      </section>

      <!-- SLIDE 2: SIMON SAYS -->
      <section class="slide" data-step="2. Simon Says! Body Parts" data-target="7 min · Tap to Zoom!">
        <div class="banner" style="background:#e0f2fe;border-color:#0284c7;"><h2 class="fd" style="font-size:21px;color:#0c4a6e;">🕺 Game: SIMON SAYS! Tap Any Card to Spotlight &amp; Hear!</h2></div>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:1fr 1fr;gap:10px;flex:1;min-height:0;">{simon_html}</div>
        <div class="banner" style="background:#fdf2f8;border-color:#db2777;justify-content:center;"><span class="fd" style="font-size:18px;font-weight:900;color:#9d174d;">✅ Move ONLY when Teacher says "SIMON SAYS..." · ❄️ Freeze if NOT!</span></div>
      </section>

      <!-- SLIDE 3: COLOURFUL ROBOT LABELLER -->
      <section class="slide" data-step="3. Meet the Colourful Robot!" data-target="8 min · 6 Body Parts">
        <div class="banner" style="background:#ecfdf5;border-color:#10b981;"><h2 class="fd" style="font-size:20px;color:#065f46;">🤖 Meet the Colourful Robot! Tap Each Part to Reveal!</h2>
          <div style="display:flex;gap:6px;"><button onclick="revAllParts()" class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:12.5px;padding:5px 11px;border-radius:9px;">👁️ Reveal All</button><button onclick="resetParts()" class="fd" style="background:#fff;border:2px solid #10b981;color:#065f46;font-weight:900;font-size:12.5px;padding:5px 10px;border-radius:9px;">↺ Reset</button></div>
        </div>
        <div style="display:grid;grid-template-columns:1.05fr 1fr;gap:12px;flex:1;min-height:0;">
          <div class="card" style="border-color:#10b981;padding:6px;"><img src="{rob_uri}" alt="Colourful Robot" style="max-width:100%;max-height:100%;object-fit:contain;"/></div>
          <div style="display:flex;flex-direction:column;justify-content:space-between;gap:7px;">{part_btns}</div>
        </div>
      </section>

      <!-- SLIDE 4: DYNAMIC MODEL SENTENCES -->
      <section class="slide" data-step="4. Model: It's got..." data-target="5 min · Pick ANY Colour!">
        <div class="banner" style="background:#fdf2f8;border-color:#db2777;"><h2 class="fd" style="font-size:21px;color:#9d174d;">🎨 Describe Your Robot! Every Robot Uses DIFFERENT Colours!</h2><button onclick="shuffleCols()" class="fd" style="background:#db2777;color:#fff;font-weight:900;font-size:14px;padding:6px 14px;border-radius:10px;">🎲 Change Colours!</button></div>
        <div class="card" style="flex:1;background:#e0f2fe;border-color:#0284c7;"><div id="m-one" class="fd" style="font-size:34px;font-weight:900;color:#1e1b4b;">1 THING: "It's got a <u style="color:#dc2626;">red</u> head!"</div></div>
        <div class="card" style="flex:1;background:#ecfdf5;border-color:#10b981;"><div id="m-two" class="fd" style="font-size:34px;font-weight:900;color:#1e1b4b;">2 THINGS: "It's got <u style="color:#7c3aed;">purple</u> arms!"</div></div>
        <div class="banner" style="justify-content:center;flex-wrap:wrap;gap:7px;">{col_pills}</div>
      </section>

      <!-- SLIDE 5: 30-MIN CALM CRAFT -->
      <section class="slide" data-step="5. 30-Min Craft: Draw &amp; Label YOUR Robot!" data-target="30 min · Quiet Craft!">
        <div class="banner" style="background:#eef2ff;border-color:#4f46e5;">
          <h2 class="fd" style="font-size:20px;color:#1e1b4b;">✏️ Draw, Colour &amp; Label YOUR Robot! (Copy Spelling from Bank!)</h2>
          <div class="pill-box"><span>⏱️</span><span id="cr-disp" class="fd" style="font-weight:900;font-size:17px;width:54px;text-align:center;">25:00</span><button id="cr-btn" onclick="toggleCr()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:12.5px;padding:4px 10px;border-radius:8px;">Start 25m</button><button onclick="resetCr()" style="background:#e2e8f0;font-weight:900;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button></div>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1.35fr;gap:12px;flex:1;min-height:0;">
          <div class="card" style="background:#eef2ff;border-color:#4f46e5;justify-content:space-between;padding:12px;gap:8px;">
            <div class="fd" style="font-size:20px;font-weight:900;color:#1e1b4b;text-align:left;line-height:1.55;">1️⃣ <b>DRAW</b> a big robot!<br/>2️⃣ <b>COLOUR</b> every part!<br/>3️⃣ <b>LABEL</b> all 6 body parts!</div>
            <img src="{gif_uri}" alt="Open notebook and write" style="width:190px;border-radius:12px;border:3px solid #4f46e5;"/>
          </div>
          <div class="card" style="border-color:#10b981;justify-content:space-between;padding:12px;gap:10px;">
            <div class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:16px;padding:5px 16px;border-radius:9px;width:100%;">WORD BANK — 6 BODY PARTS</div>
            <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;width:100%;">
              {wb_btns}
            </div>
            <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:7px;background:#fef3c7;border:2.5px solid #f59e0b;border-radius:12px;padding:9px;width:100%;">{col_pills}</div>
          </div>
        </div>
      </section>

      <!-- SLIDE 6: SHOW & TELL + GOODBYE -->
      <section class="slide" data-step="6. Show Your Robot &amp; Goodbye!" data-target="5 min · Wrap-Up">
        <div class="card" style="flex:1;background:#ecfdf5;border-color:#10b981;gap:12px;">
          <div style="font-size:52px;">🤖🎉</div>
          <div class="fd" style="font-size:32px;font-weight:900;color:#065f46;">"This is my robot!<br/>It's got a ________ head and ________ arms!"</div>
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

<div id="bfc-modal" class="modal-bg" onclick="if(event.target===this)this.classList.remove('open')">
  <div class="modal-card" onclick="tapBFC()" style="text-align:center;min-height:66vh;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;cursor:pointer;position:relative;">
    <button onclick="event.stopPropagation();document.getElementById('bfc-modal').classList.remove('open')" class="fd" style="position:absolute;top:14px;right:14px;background:#e11d48;color:#fff;font-weight:900;padding:6px 14px;border-radius:10px;">✕ Back</button>
    <div id="bfc-vis" style="font-size:120px;line-height:1;"></div>
    <div id="bfc-lbl" class="fd" style="font-size:50px;font-weight:900;min-height:60px;"></div>
    <div id="bfc-hint" class="fd" style="font-size:16px;font-weight:900;color:#4f46e5;background:#eef2ff;padding:5px 16px;border-radius:999px;">👆 Tap card to reveal word!</div>
  </div>
</div>
<div id="sim-modal" class="modal-bg" onclick="this.classList.remove('open')">
  <div class="modal-card" style="text-align:center;display:flex;flex-direction:column;align-items:center;gap:12px;">
    <div id="sim-ico" style="font-size:96px;line-height:1;"></div>
    <div id="sim-w" class="fd" style="font-size:52px;font-weight:900;color:#1e1b4b;"></div>
    <div id="sim-cmd" class="fd" style="font-size:26px;font-weight:900;color:#059669;"></div>
  </div>
</div>
<div id="notes-modal" class="modal-bg" onclick="if(event.target===this)closeNotes()">
  <div class="modal-card"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;"><h3 class="fd" style="font-size:20px;color:#312e81;">📋 Teacher Notes</h3><button onclick="closeNotes()" class="fd" style="background:#e11d48;color:#fff;font-weight:900;padding:5px 12px;border-radius:9px;">✕ Close</button></div><p id="notes-body" style="font-size:17px;line-height:1.55;"></p></div>
</div>
<script>
const NOTES = {json.dumps(TEACHER_NOTES)};
const COLS = {json.dumps(COLOURS)};
const BIMGS = {json.dumps(body_imgs)};
const GB_SRC = {json.dumps(gb_uri)};
const slides = Array.from(document.querySelectorAll('.slide'));
let cur = 0, clsSec = 0, clsIv = null, clsOn = false, crRem = 1500, crIv = null, ci = 0, bfcW = '', bfcR = false;
const drawCls = () => {{ const e = document.getElementById('cls-clock'); e.textContent = String(Math.floor(clsSec/60)).padStart(2,'0')+':'+String(clsSec%60).padStart(2,'0'); e.style.color = clsSec>=3000?'#dc2626':'#059669'; }};
function startCls(){{ if(clsOn)return; clsOn=true; document.getElementById('cls-dot').style.background='#10b981'; clsIv=setInterval(()=>{{clsSec++;drawCls();}},1000); drawCls(); }}
function toggleCls(){{ if(!clsOn){{startCls();return;}} if(clsIv){{clearInterval(clsIv);clsIv=null;document.getElementById('cls-dot').style.background='#f59e0b';}}else{{document.getElementById('cls-dot').style.background='#10b981';clsIv=setInterval(()=>{{clsSec++;drawCls();}},1000);}} }}
function resetCls(){{ clearInterval(clsIv);clsIv=null;clsSec=0;clsOn=false;document.getElementById('cls-dot').style.background='#94a3b8';document.getElementById('cls-clock').textContent='00:00'; }}
function render(){{ slides.forEach((s,i)=>s.classList.toggle('active',i===cur)); const s=slides[cur]; document.getElementById('top-step').textContent=(cur+1)+' / '+slides.length; document.getElementById('top-title').textContent=s.dataset.step||''; document.getElementById('top-target').textContent=s.dataset.target||''; document.getElementById('notes-body').textContent=NOTES[cur]||''; ['h-vid','doc-vid','hs-vid'].forEach(id=>{{const v=document.getElementById(id);if(v&&!v.paused)v.pause();}}); }}
function playV(id){{ const v=document.getElementById(id); if(v.paused){{startCls();v.play();}}else v.pause(); }}
function toggleExp(b,btn){{ const on=document.getElementById(b).classList.toggle('expanded'); document.getElementById(btn).textContent=on?'✕ Smaller':'⛶ Bigger'; }}
document.getElementById('h-vid')?.addEventListener('play',startCls);
function openBFC(ico,w,c){{ bfcW=w; bfcR=false; const v=document.getElementById('bfc-vis'); if(ico.startsWith('IMG_'))v.innerHTML='<img src="'+BIMGS[ico.slice(4)]+'" style="height:48vh;max-width:88%;object-fit:contain;border-radius:14px;"/>'; else v.textContent=ico; document.getElementById('bfc-lbl').textContent=''; document.getElementById('bfc-lbl').style.color=c; document.getElementById('bfc-hint').textContent='👆 Tap card to reveal word!'; document.getElementById('bfc-modal').classList.add('open'); }}
function tapBFC(){{ if(!bfcR){{ bfcR=true; document.getElementById('bfc-lbl').textContent=bfcW; document.getElementById('bfc-hint').textContent='✅ Tap again to go back!'; speak(bfcW.toLowerCase().split('/')[0]); }}else document.getElementById('bfc-modal').classList.remove('open'); }}
function goTo(i){{ const n=Math.max(0,Math.min(slides.length-1,i)); if(n!==cur)startCls(); cur=n; render(); }}
function stepSlide(d){{ goTo(cur+d); }}
document.addEventListener('keydown',e=>{{ if(e.key==='ArrowRight')stepSlide(1); if(e.key==='ArrowLeft')stepSlide(-1); if(e.key==='Escape'){{closeNotes();document.getElementById('sim-modal').classList.remove('open');}} }});
function openNotes(){{ document.getElementById('notes-modal').classList.add('open'); }}
function closeNotes(){{ document.getElementById('notes-modal').classList.remove('open'); }}
function speak(t){{ try{{ if('speechSynthesis'in window){{ window.speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(t); u.lang='en-GB'; u.rate=0.88; window.speechSynthesis.speak(u); }} }}catch(e){{}} }}
function spotSimon(ico,w,cmd,c){{ document.getElementById('sim-ico').textContent=ico; document.getElementById('sim-w').textContent=w; document.getElementById('sim-w').style.color=c; document.getElementById('sim-cmd').textContent='Simon says, '+cmd; document.getElementById('sim-modal').classList.add('open'); speak('Simon says, '+cmd); }}
function revPart(b,w){{ b.querySelector('.rp-lbl').textContent=b.dataset.txt; b.style.background='#d1fae5'; speak(w); }}
function revAllParts(){{ document.querySelectorAll('.r-part').forEach(b=>{{ b.querySelector('.rp-lbl').textContent=b.dataset.txt; b.style.background='#d1fae5'; }}); }}
function resetParts(){{ document.querySelectorAll('.r-part').forEach(b=>{{ b.querySelector('.rp-lbl').textContent='👆 Tap to Reveal'; b.style.background='#fff'; }}); }}
function shuffleCols(){{ ci=(ci+1)%COLS.length; const c1=COLS[ci], c2=COLS[(ci+3)%COLS.length]; document.getElementById('m-one').innerHTML='1 THING: "It\\'s got a <u style="color:'+c1[1]+';">'+c1[0]+'</u> head!"'; document.getElementById('m-two').innerHTML='2 THINGS: "It\\'s got <u style="color:'+c2[1]+';">'+c2[0]+'</u> arms!"'; }}
const drawCr=()=>{{ document.getElementById('cr-disp').textContent=String(Math.floor(crRem/60)).padStart(2,'0')+':'+String(crRem%60).padStart(2,'0'); }};
function toggleCr(){{ const b=document.getElementById('cr-btn'); if(crIv){{clearInterval(crIv);crIv=null;b.textContent='Start 25m';return;}} b.textContent='Pause'; crIv=setInterval(()=>{{ if(crRem>0){{crRem--;drawCr();}}else{{clearInterval(crIv);crIv=null;b.textContent='Time!';}} }},1000); }}
function resetCr(){{ clearInterval(crIv);crIv=null;crRem=1500;drawCr();document.getElementById('cr-btn').textContent='Start 25m'; }}
const gbAudio=new Audio(GB_SRC);
gbAudio.addEventListener('timeupdate',()=>{{ const d=gbAudio.duration||1, s=Math.floor(gbAudio.currentTime); document.getElementById('fill-gb').style.width=((gbAudio.currentTime/d)*100)+'%'; document.getElementById('time-gb').textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0'); }});
gbAudio.addEventListener('ended',()=>{{ document.getElementById('btn-gb').textContent='▶ Play Goodbye Song'; }});
function toggleGB(){{ if(gbAudio.paused){{gbAudio.play();document.getElementById('btn-gb').textContent='⏸ Pause';}}else{{gbAudio.pause();document.getElementById('btn-gb').textContent='▶ Play Goodbye Song';}} }}
function restartGB(){{ gbAudio.currentTime=0;gbAudio.play();document.getElementById('btn-gb').textContent='⏸ Pause'; }}
function seekGB(e){{ const r=e.currentTarget.getBoundingClientRect(); gbAudio.currentTime=((e.clientX-r.left)/r.width)*(gbAudio.duration||0); }}
render();
</script>
</body></html>
"""
    out = BASE_DIR / "Class_III_A_Hour2_Colourful_Robot_OFFLINE.html"
    out.write_text(html, encoding="utf-8")
    print(f"Created {out.name} ({out.stat().st_size/(1024*1024):.2f} MB)")


if __name__ == "__main__":
    build_html()
