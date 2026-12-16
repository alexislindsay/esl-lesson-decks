"""Slides 1-11 HTML for unified 2-Hour Class III A deck (Spelling, Track 2, Secret Message, I Like, Head Shoulders, Robot!)."""

from iiia2h_data import COLOURS, ROBOT_PARTS, SIMON_CARDS


def build_slides(u: dict) -> str:
    sky = "".join(
        f'<button class="wbtn{" on" if w=="sunny" else ""}" data-sky="{w}" onclick="pickSky(this)"><span style="font-size:19px;">{e}</span><span class="fd" style="font-size:11px;">{l}</span></button>'
        for e, w, l in [("☀️", "sunny", "Sunny"), ("⛅", "cloudy", "Cloudy"), ("🌧️", "rainy", "Rainy"), ("💨", "windy", "Windy")]
    )
    tmp = "".join(
        f'<button class="tbtn{" on" if t=="cold" else ""}" data-temp="{t}" onclick="pickTemp(this)"><span style="font-size:19px;">{e}</span><span class="fd" style="font-size:11px;">{l}</span></button>'
        for e, t, l in [("❄️", "cold", "Cold"), ("🌤️", "cool", "Cool"), ("🌡️", "warm", "Warm")]
    )
    t2_gaps = "".join(
        f'<div class="fd" style="display:flex;align-items:center;gap:10px;background:#fff;border:2.5px solid #10b981;border-radius:11px;padding:5px 12px;font-size:18px;font-weight:900;color:#1e1b4b;">'
        f'<span style="color:#059669;">{num}</span><button class="t2-gap fd" data-name="{nm}" onclick="revGap(this)" style="min-width:92px;background:#fef3c7;border:2px dashed #d97706;color:#b45309;font-weight:900;font-size:16.5px;padding:2px 9px;border-radius:8px;">❓ Tap</button><span>{r}</span></div>'
        for num, nm, r in [
            ("1.", "Hugo", "is drawing on the <u>board</u>."), ("2.", "Alice", "is playing on the <u>computer</u>."),
            ("3.", "Bill", "is putting a book in the <u>bookcase</u>."), ("4.", "Sam", "is learning English on a <u>tablet</u>."),
            ("5.", "Sue", "is sitting at her <u>desk</u>."), ("6.", "Lucy", "is standing in front of the <u>window</u>."),
        ]
    )
    spots = "".join(
        f'<button class="t2-spot fd" data-name="{nm}" onclick="revSpot(this)" style="position:absolute;left:{lx};top:{ty};transform:translate(-50%,-50%);background:#e2e8f0;border:2.5px solid #64748b;color:#475569;font-weight:900;font-size:15px;padding:4px 12px;border-radius:10px;">❓ Tap</button>'
        for nm, lx, ty in [("Hugo", "10.5%", "43.5%"), ("Bill", "36.5%", "42.0%"), ("Lucy", "50.8%", "24.5%"), ("Alice", "8.5%", "73.5%"), ("Sam", "34.5%", "68.0%"), ("Sue", "72.5%", "65.0%")]
    )
    t2_cards = "".join(
        f'<div class="fd" style="background:#fff;border:2.5px solid #0284c7;border-radius:10px;padding:6px 10px;font-size:15px;font-weight:900;text-align:left;"><span style="color:#0284c7;">{n}</span> — {a}</div>'
        for n, a in [("1. Hugo", "drawing on the board"), ("2. Alice", "playing on the computer"), ("3. Bill", "putting a book in bookcase"), ("4. Sam", "learning on a tablet"), ("5. Sue", "sitting at her desk"), ("6. Lucy", "in front of the window")]
    )
    simon = "".join(
        f'<button class="card" onclick="spotSimon(\'{ico}\',\'{w}\',\'{cmd}\',\'{c}\')" style="border-color:{c};gap:4px;"><div style="font-size:42px;line-height:1;">{ico}</div><b class="fd" style="font-size:20px;">{w}</b><span style="font-size:12px;color:#475569;font-weight:800;">{cmd}</span></button>'
        for ico, w, cmd, c in SIMON_CARDS
    )
    r_parts = "".join(
        f'<button class="card r-part" data-txt="{p.upper()} ({d})" onclick="revPart(this,\'{p}\')" style="flex-direction:row;justify-content:space-between;padding:8px 14px;border-color:{c};"><span class="fd" style="font-size:19px;font-weight:900;color:{c};">🤖 Part {i+1}</span><span class="rp-lbl fd" style="background:{c};color:#fff;padding:4px 13px;border-radius:9px;font-size:15.5px;font-weight:900;">👆 Tap</span></button>'
        for i, (p, d, c) in enumerate(ROBOT_PARTS)
    )
    wb_btns = "".join(
        f'<button onclick="speak(\'{p}\')" class="fd" style="background:#ecfdf5;border:2.5px solid {c};border-radius:11px;padding:9px 4px;font-size:22px;font-weight:900;color:#1e1b4b;">{p}</button>'
        for p, _d, c in ROBOT_PARTS
    )
    col_pills = "".join(
        f'<span class="fd" style="background:{hx};color:#fff;font-weight:900;font-size:17px;padding:4px 13px;border-radius:999px;">{nm}</span>'
        for nm, hx in COLOURS
    )

    return f"""
    <!-- SLIDE 1: 2-HOUR PLAN + HELLO MP4 -->
    <section class="slide active" data-step="Class III A · 2-Hour Plan!" data-target="Thu 17 Dec · 08:00–10:00">
      <div class="banner"><h1 class="fd" style="font-size:21px;color:#1e1b4b;">🏫 Class III A — 2-Hour Plan! (Spelling, Track 2 &amp; Robot!)</h1><span class="fd" style="background:#4f46e5;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;">2 Hours</span></div>
      <div class="g2" style="grid-template-rows:1fr 1fr;">
        <button class="card" onclick="goTo(2)" style="border-color:#f59e0b;gap:4px;"><span style="font-size:32px;">⭐</span><b class="fd" style="font-size:20px;">1. Solo Spelling Challenge</b><span class="fd" style="background:#f59e0b;color:#fff;padding:2px 11px;border-radius:999px;font-size:13px;font-weight:900;">15 min</span></button>
        <button class="card" onclick="goTo(3)" style="border-color:#10b981;gap:4px;"><span style="font-size:32px;">🎧</span><b class="fd" style="font-size:20px;">2. Track 2 &amp; Secret Message</b><span class="fd" style="background:#10b981;color:#fff;padding:2px 11px;border-radius:999px;font-size:13px;font-weight:900;">28 min</span></button>
        <button class="card" onclick="goTo(6)" style="border-color:#0284c7;gap:4px;"><span style="font-size:32px;">🎵</span><b class="fd" style="font-size:20px;">3. Body Song &amp; Simon Says</b><span class="fd" style="background:#0284c7;color:#fff;padding:2px 11px;border-radius:999px;font-size:13px;font-weight:900;">15 min</span></button>
        <button class="card" onclick="goTo(8)" style="border-color:#db2777;gap:4px;"><span style="font-size:32px;">🤖</span><b class="fd" style="font-size:20px;">4. Colourful Robot Craft!</b><span class="fd" style="background:#db2777;color:#fff;padding:2px 11px;border-radius:999px;font-size:13px;font-weight:900;">45 min</span></button>
      </div>
      <div class="vid-bar">
        <div id="h-box" class="vid-box"><video id="h-vid" controls playsinline preload="auto" src="{u['hello']}"></video></div>
        <div style="flex:1;"><div class="fd" style="font-size:17px;font-weight:900;color:#fde68a;">🎵 Super Simple Songs — Hello!</div><div style="font-size:12.5px;color:#e0e7ff;">"Hello! Hello! Can you clap your hands?"</div></div>
        <button onclick="playV('h-vid')" class="song-btn fd">▶ Play / Pause</button>
        <button id="exp-h" onclick="toggleExp('h-box','exp-h')" class="fd" style="background:#f59e0b;color:#0f172a;font-weight:900;font-size:13px;padding:7px 12px;border-radius:10px;">⛶ Bigger</button>
      </div>
    </section>

    <!-- SLIDE 2: DATE, WEATHER & CLASS HELLO -->
    <section class="slide" data-step="1. Date, Weather &amp; Class Hello!" data-target="6 min · Call &amp; Response">
      <div class="banner" style="background:#e0f2fe;border-color:#0284c7;padding:5px 12px;">
        <span class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:16px;padding:6px 14px;border-radius:11px;">📅 Thursday, 17 December</span>
        <div style="display:flex;gap:5px;">{sky}</div><div style="display:flex;gap:5px;">{tmp}</div>
      </div>
      <div class="g2">
        <div class="card" style="background:#fef3c7;border-color:#f59e0b;gap:14px;"><span class="fd" style="background:#d97706;color:#fff;font-weight:900;font-size:17px;padding:4px 16px;border-radius:999px;">LEFT HALF</span><div class="fd" style="font-size:24px;font-weight:900;color:#1e1b4b;">1. "Hi! Hello! How are you?"<br/><br/>3. "Fine also! How's the weather today?"</div></div>
        <div class="card" style="background:#e0f2fe;border-color:#0284c7;gap:14px;"><span class="fd" style="background:#0284c7;color:#fff;font-weight:900;font-size:17px;padding:4px 16px;border-radius:999px;">RIGHT HALF</span><div class="fd" style="font-size:23px;font-weight:900;color:#1e1b4b;">2. "Hi! Hello! I'm fine, thanks! How about you?"<br/><br/>4. "The weather today is <u class="w-fill" style="color:#0284c7;">sunny and cold</u>!"</div></div>
      </div>
    </section>

    <!-- SLIDE 3: SOLO CHALLENGE — MISSING LETTERS (30s/45s + LETTER BANK + GIF!) -->
    <section class="slide" data-step="2. Solo Challenge: Missing Letters!" data-target="15 min · 30s / 45s!">
      <div class="banner" style="background:#e0f2fe;border-color:#0284c7;padding:5px 12px;">
        <h2 class="fd" style="font-size:19.5px;color:#0c4a6e;">⭐ Solo Challenge: Write the Full Word! (<span id="mg-num">1</span> / 18)</h2>
        <div style="display:flex;gap:6px;align-items:center;">
          <button id="mg-m30" onclick="setMGSec(30)" class="fd" style="background:#0284c7;color:#fff;font-weight:900;font-size:12.5px;padding:4px 9px;border-radius:8px;">30s</button>
          <button id="mg-m45" onclick="setMGSec(45)" class="fd" style="background:#fff;border:2px solid #0284c7;color:#0c4a6e;font-weight:900;font-size:12.5px;padding:4px 9px;border-radius:8px;">45s</button>
          <div class="pill-box"><span>⏱️</span><span id="mg-disp" class="fd" style="font-weight:900;font-size:16px;width:46px;text-align:center;">00:30</span><button id="mg-tbtn" onclick="toggleMGTimer()" class="fd" style="background:#10b981;color:#fff;font-weight:900;font-size:12px;padding:4px 9px;border-radius:8px;">Start</button><button onclick="resetMGTimer()" style="background:#e2e8f0;font-weight:900;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button></div>
        </div>
      </div>
      <div class="card" style="flex:1;border-color:#0284c7;gap:10px;padding:10px 14px;position:relative;">
        <img src="{u['gif']}" alt="Open notebook" style="position:absolute;left:12px;top:10px;width:136px;border-radius:12px;border:3px solid #4f46e5;"/>
        <div id="mg-ico" style="min-height:64px;display:flex;align-items:center;justify-content:center;font-size:58px;line-height:1;">3️⃣</div>
        <div id="mg-slots" style="display:flex;flex-wrap:wrap;justify-content:center;gap:8px;"></div>
        <div id="mg-fb" class="fd" style="font-size:16.5px;font-weight:900;min-height:22px;color:#0284c7;">✏️ Write the full word in your notebook! Then check below!</div>
        <div id="mg-bank" style="display:flex;flex-wrap:wrap;justify-content:center;gap:9px;background:#eef2ff;border:2.5px solid #818cf8;border-radius:14px;padding:9px 12px;width:100%;"></div>
        <div style="display:flex;gap:10px;">
          <button onclick="prevMG()" class="fd" style="background:#e2e8f0;font-weight:900;font-size:15px;padding:7px 16px;border-radius:11px;">◀ Prev</button>
          <button onclick="revealMG()" class="fd" style="background:#10b981;color:#fff;font-weight:900;font-size:15px;padding:7px 18px;border-radius:11px;">👁️ Reveal</button>
          <button onclick="speakMG()" class="fd" style="background:#f59e0b;color:#0f172a;font-weight:900;font-size:15px;padding:7px 15px;border-radius:11px;">🔊 Say It</button>
          <button onclick="nextMG()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:15px;padding:7px 18px;border-radius:11px;">Next Word ▶</button>
        </div>
      </div>
    </section>

    <!-- SLIDE 4: TRACK 2 GAP-FILL <-> PICTURE + MP3 -->
    <section class="slide" data-step="3A. Track 2 Listening: Gap-Fill!" data-target="15 min · Track 2">
      <div class="banner" style="background:#ecfdf5;border-color:#10b981;padding:5px 12px;">
        <h2 class="fd" style="font-size:19px;color:#065f46;">🎧 Track 2: Listen &amp; Write 1–6 in Your Notebook!</h2>
        <div style="display:flex;gap:6px;">
          <button id="t2-mode-btn" onclick="toggleT2Mode()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:12.5px;padding:5px 12px;border-radius:9px;">🖼️ Switch to Picture</button>
          <button onclick="revAllSpots()" class="fd" style="background:#10b981;color:#fff;font-weight:900;font-size:12.5px;padding:5px 11px;border-radius:9px;">👁️ Reveal All</button>
          <button onclick="resetSpots()" class="fd" style="background:#fff;border:2px solid #10b981;color:#065f46;font-weight:900;font-size:12.5px;padding:5px 10px;border-radius:9px;">↺ Reset</button>
        </div>
      </div>
      <div id="t2-gap-box" style="display:grid;grid-template-columns:1fr 215px;gap:10px;flex:1;min-height:0;">
        <div class="card" style="background:#ecfdf5;border-color:#10b981;align-items:stretch;justify-content:space-between;padding:8px 12px;gap:5px;">
          <div class="fd" style="background:#fef3c7;border:2.5px solid #f59e0b;border-radius:10px;padding:4px 10px;font-size:16px;font-weight:900;color:#78350f;text-align:center;">WORD BANK: &nbsp; Hugo · Alice · Bill · Sam · Sue · Lucy</div>
          {t2_gaps}
        </div>
        <div class="card" style="background:#fef3c7;border-color:#f59e0b;gap:8px;padding:10px;"><img src="{u['gif']}" style="width:100%;border-radius:12px;border:3px solid #4f46e5;"/><div class="fd" style="font-size:15px;font-weight:900;color:#78350f;">📓 Open Notebook!<br/>Write 1–6 + Name!</div></div>
      </div>
      <div id="t2-pic-box" class="card" style="display:none;flex:1;border-color:#10b981;padding:6px;overflow:hidden;">
        <div style="position:relative;height:100%;aspect-ratio:790/405;max-width:100%;margin:0 auto;"><img src="{u['t2b']}" style="width:100%;height:100%;object-fit:contain;border-radius:10px;display:block;"/>{spots}</div>
      </div>
      <div class="audio-bar">
        <span class="fd" style="font-size:14px;font-weight:900;color:#fde68a;">🎧 Track 2 (Unit 1, p. 7)</span>
        <button id="btn-t2" class="song-btn fd" onclick="toggleT2()">▶ Play Track 2</button>
        <button onclick="restartT2()" style="background:#4338ca;color:#fff;font-weight:900;padding:7px 11px;border-radius:9px;">↺</button>
        <div class="scrub" onclick="seekT2(event)"><div id="fill-t2" class="scrub-fill"></div></div>
        <span id="time-t2" class="fd" style="font-weight:900;font-size:13px;min-width:44px;text-align:right;">0:00</span>
      </div>
    </section>

    <!-- SLIDE 5: TRACK 2 ANSWER KEY -->
    <section class="slide" data-step="3B. Track 2 Answer Key!" data-target="3 min · Check!">
      <div class="banner" style="background:#e0f2fe;border-color:#0284c7;"><h2 class="fd" style="font-size:20px;color:#0c4a6e;">✅ Track 2 Answer Key — Who Is Who?</h2></div>
      <div style="display:grid;grid-template-columns:1.35fr 1fr;gap:10px;flex:1;min-height:0;">
        <div class="card" style="border-color:#0284c7;padding:6px;"><img src="{u['t2a']}" style="max-width:100%;max-height:100%;object-fit:contain;border-radius:10px;"/></div>
        <div class="card" style="background:#e0f2fe;border-color:#0284c7;align-items:stretch;justify-content:space-between;gap:5px;padding:9px;">{t2_cards}</div>
      </div>
    </section>

    <!-- SLIDE 6: SECRET MESSAGE + I LIKE / I DON'T LIKE -->
    <section class="slide" data-step="4. Secret Message &amp; I Like / I Don't Like!" data-target="10 min · Spelling!">
      <div class="banner" style="background:#eef2ff;border-color:#4f46e5;">
        <h2 class="fd" style="font-size:19.5px;color:#1e1b4b;">🕵️ Secret Message! Listen &amp; Write Each Letter!</h2>
        <div style="display:flex;gap:6px;"><button id="sec-btn" onclick="toggleSecret()" class="fd" style="background:#10b981;color:#fff;font-weight:900;font-size:13px;padding:6px 14px;border-radius:9px;">👁️ Reveal Secret Message!</button><button onclick="resetSecret()" class="fd" style="background:#fff;border:2px solid #4f46e5;color:#312e81;font-weight:900;font-size:13px;padding:5px 10px;border-radius:9px;">↺ Hide</button></div>
      </div>
      <div class="card" style="flex:1;background:#ecfdf5;border-color:#059669;gap:6px;"><span class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:13px;padding:2px 12px;border-radius:999px;">LINE 1 · 🍦</span><div id="sec-row-1" style="display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:5px;"></div></div>
      <div class="card" style="flex:1;background:#fdf2f8;border-color:#db2777;gap:6px;"><span class="fd" style="background:#db2777;color:#fff;font-weight:900;font-size:13px;padding:2px 12px;border-radius:999px;">LINE 2 · 🫛</span><div id="sec-row-2" style="display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:5px;"></div></div>
      <div class="banner" style="justify-content:center;"><span class="fd" style="font-size:19px;font-weight:900;color:#78350f;">✏️ YOUR TURN: &nbsp; 😊 I like _________. &nbsp;|&nbsp; 🙅 I don't like _________.</span></div>
    </section>

    <!-- SLIDE 7: HOUR 2 — DOCTOR DOCTOR + HEAD SHOULDERS KNEES AND TOES MP4s -->
    <section class="slide" data-step="5. Hour 2: Body Songs!" data-target="10 min · Stand Up!">
      <div class="banner" style="background:#eef2ff;border-color:#4f46e5;"><h2 class="fd" style="font-size:21px;color:#1e1b4b;">🎵 Hour 2 Energizer: Doctor Doctor &amp; Head, Shoulders, Knees &amp; Toes!</h2><span class="fd" style="background:#4f46e5;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;">Stand Up!</span></div>
      <div class="vid-bar" style="flex:1;justify-content:space-between;">
        <div id="doc-box" class="vid-box" style="width:210px;height:118px;"><video id="doc-vid" controls playsinline preload="metadata" src="{u['doc']}"></video></div>
        <div style="flex:1;"><div class="fd" style="font-size:19px;font-weight:900;color:#fde68a;">🩺 Song 1: Doctor, Doctor! (Super Simple Songs)</div><div style="font-size:13px;color:#e0e7ff;">Stand up &amp; sing along!</div></div>
        <button onclick="playV('doc-vid')" class="song-btn fd">▶ Play / Pause</button>
        <button id="exp-doc" onclick="toggleExp('doc-box','exp-doc')" class="fd" style="background:#f59e0b;color:#0f172a;font-weight:900;font-size:13px;padding:7px 12px;border-radius:10px;">⛶ Bigger</button>
      </div>
      <div class="vid-bar" style="flex:1;justify-content:space-between;">
        <div id="hs-box" class="vid-box" style="width:210px;height:118px;"><video id="hs-vid" controls playsinline preload="metadata" src="{u['hs']}"></video></div>
        <div style="flex:1;"><div class="fd" style="font-size:19px;font-weight:900;color:#fde68a;">🎵 Song 2: Head, Shoulders, Knees &amp; Toes!</div><div style="font-size:13px;color:#e0e7ff;">🐢 SLOW → 🚶 NORMAL → 🚀 SUPER FAST!</div></div>
        <button onclick="playV('hs-vid')" class="song-btn fd">▶ Play / Pause</button>
        <button id="exp-hs" onclick="toggleExp('hs-box','exp-hs')" class="fd" style="background:#f59e0b;color:#0f172a;font-weight:900;font-size:13px;padding:7px 12px;border-radius:10px;">⛶ Bigger</button>
      </div>
    </section>

    <!-- SLIDE 8: SIMON SAYS -->
    <section class="slide" data-step="6. Simon Says! Body Parts" data-target="7 min · Tap to Zoom!">
      <div class="banner" style="background:#e0f2fe;border-color:#0284c7;"><h2 class="fd" style="font-size:21px;color:#0c4a6e;">🕺 Game: SIMON SAYS! Tap Any Card to Spotlight!</h2></div>
      <div style="display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:1fr 1fr;gap:10px;flex:1;min-height:0;">{simon}</div>
    </section>

    <!-- SLIDE 9: MEET THE COLOURFUL ROBOT -->
    <section class="slide" data-step="7. Meet the Colourful Robot!" data-target="8 min · 6 Body Parts">
      <div class="banner" style="background:#ecfdf5;border-color:#10b981;"><h2 class="fd" style="font-size:20px;color:#065f46;">🤖 Meet the Colourful Robot! Tap Each Part to Reveal!</h2><div style="display:flex;gap:6px;"><button onclick="revAllParts()" class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:12.5px;padding:5px 11px;border-radius:9px;">👁️ Reveal All</button><button onclick="resetParts()" class="fd" style="background:#fff;border:2px solid #10b981;color:#065f46;font-weight:900;font-size:12.5px;padding:5px 10px;border-radius:9px;">↺ Reset</button></div></div>
      <div style="display:grid;grid-template-columns:1.05fr 1fr;gap:12px;flex:1;min-height:0;">
        <div class="card" style="border-color:#10b981;padding:6px;"><img src="{u['rob']}" style="max-width:100%;max-height:100%;object-fit:contain;"/></div>
        <div style="display:flex;flex-direction:column;justify-content:space-between;gap:7px;">{r_parts}</div>
      </div>
    </section>

    <!-- SLIDE 10: 30-MIN CALM ROBOT CRAFT -->
    <section class="slide" data-step="8. 30-Min Craft: Draw &amp; Label YOUR Robot!" data-target="33 min · Quiet Craft!">
      <div class="banner" style="background:#eef2ff;border-color:#4f46e5;">
        <h2 class="fd" style="font-size:19.5px;color:#1e1b4b;">✏️ Draw, Colour &amp; Label YOUR Robot! (Pick ANY Colours!)</h2>
        <div class="pill-box"><span>⏱️</span><span id="cr-disp" class="fd" style="font-weight:900;font-size:17px;width:54px;text-align:center;">25:00</span><button id="cr-btn" onclick="toggleCr()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:12.5px;padding:4px 10px;border-radius:8px;">Start 25m</button><button onclick="resetCr()" style="background:#e2e8f0;font-weight:900;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button></div>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1.35fr;gap:12px;flex:1;min-height:0;">
        <div class="card" style="background:#eef2ff;border-color:#4f46e5;justify-content:space-between;padding:12px;"><div class="fd" style="font-size:20px;font-weight:900;color:#1e1b4b;text-align:left;line-height:1.55;">1️⃣ <b>DRAW</b> a big robot!<br/>2️⃣ <b>COLOUR</b> every part!<br/>3️⃣ <b>LABEL</b> all 6 body parts!</div><img src="{u['gif']}" style="width:185px;border-radius:12px;border:3px solid #4f46e5;"/></div>
        <div class="card" style="border-color:#10b981;justify-content:space-between;padding:12px;gap:8px;">
          <div class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:16px;padding:4px 14px;border-radius:9px;width:100%;">WORD BANK — 6 BODY PARTS</div>
          <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;width:100%;">{wb_btns}</div>
          <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px;background:#fef3c7;border:2.5px solid #f59e0b;border-radius:12px;padding:8px;width:100%;">{col_pills}</div>
        </div>
      </div>
    </section>

    <!-- SLIDE 11: SHOW & GOODBYE -->
    <section class="slide" data-step="9. Show Your Robot &amp; Goodbye!" data-target="5 min · Wrap-Up">
      <div class="card" style="flex:1;background:#ecfdf5;border-color:#10b981;gap:12px;"><div style="font-size:52px;">🤖🎉</div><div class="fd" style="font-size:32px;font-weight:900;color:#065f46;">"This is my robot!<br/>It's got a ________ head and ________ arms!"</div></div>
      <div class="audio-bar">
        <span class="fd" style="font-size:14.5px;font-weight:900;color:#fde68a;">🎧 Your Goodbye Song</span>
        <button id="btn-gb" class="song-btn fd" onclick="toggleGB()">▶ Play Goodbye Song</button>
        <button onclick="restartGB()" style="background:#4338ca;color:#fff;font-weight:900;padding:7px 11px;border-radius:9px;">↺</button>
        <div class="scrub" onclick="seekGB(event)"><div id="fill-gb" class="scrub-fill"></div></div>
        <span id="time-gb" class="fd" style="font-weight:900;font-size:13px;min-width:44px;text-align:right;">0:00</span>
      </div>
    </section>
    """
