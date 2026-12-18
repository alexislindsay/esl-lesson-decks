"""HTML5 Slides 1-11 for Class IV C Friday All-in-One 2-Hour Deck."""

from fri_data import ACTION_SCENES, BAG_ANSWERS, DRAMA_SCRIPT, PARK_FC, SPELL_PART1, SPELL_PART2


def build_all_slides(uris: dict) -> str:
    bag_cards = "".join(
        f'<button class="card bag-rev" data-ans="{ans}" onclick="revBag(this)" '
        f'style="flex-direction:row;justify-content:space-between;padding:8px 12px;border-color:{col};background:{"#d1fae5" if ex else "#fff"};">'
        f'<span class="fd" style="font-size:15.5px;font-weight:900;color:{col};">{lbl}</span>'
        f'<span class="b-txt fd" style="background:{"#059669" if ex else col};color:#fff;padding:3px 10px;border-radius:8px;font-size:14px;font-weight:900;">{ans if ex else "👆 Tap"}</span></button>'
        for lbl, ans, col, ex in BAG_ANSWERS
    )
    sp1 = "".join(
        f'<div class="sp-row" style="border-color:#818cf8;"><span class="fd" style="color:#4f46e5;">{n}</span>'
        f'<span class="sp-ans fd" data-ans="{w}" data-blank="________________" style="color:#64748b;">________________</span></div>'
        for n, w in SPELL_PART1
    )
    sp2 = "".join(
        f'<div class="sp-row" style="border-color:#f59e0b;"><span class="fd" style="color:#d97706;">{n}</span>'
        f'<span class="sp-ans fd" data-ans="{w}" data-blank="{c}" style="color:#1e1b4b;letter-spacing:1.4px;">{c}</span></div>'
        for n, c, w in SPELL_PART2
    )
    fc_html = "".join(
        f'<button class="card fc-card" id="fc-{i}" onclick="openSpot(\'fc\',{i})" style="border-color:{col};padding:6px;gap:4px;">'
        f'<img src="{uris["fc"][slug]}" alt="Park item {i+1}" style="height:98px;max-width:100%;object-fit:contain;"/>'
        f'<span class="spot-chip fd" style="background:{col};color:#fff;font-size:13.5px;font-weight:900;padding:2px 12px;border-radius:999px;">👆 Tap</span></button>'
        for i, (slug, lbl, col) in enumerate(PARK_FC)
    )
    act_html = "".join(
        f'<button class="card act-card" id="act-{i}" onclick="openSpot(\'act\',{i})" style="border-color:{col};padding:6px;gap:5px;">'
        f'<img src="{uris["act"][slug]}" alt="Park action {i+1}" style="height:158px;width:100%;object-fit:cover;border-radius:10px;"/>'
        f'<span class="spot-chip fd" style="background:{col};color:#fff;font-size:14px;font-weight:900;padding:3px 14px;border-radius:999px;">👆 Tap to Reveal</span></button>'
        for i, (slug, verb, sent, col) in enumerate(ACTION_SCENES)
    )
    script_rows = "".join(
        f'<div style="font-size:19px;font-weight:800;line-height:1.45;"><b style="color:{col};">{who}</b> {line}</div>'
        for who, line, col in DRAMA_SCRIPT
    )
    wb_chips = "".join(
        f'<span class="fd" style="background:#ecfdf5;border:2px solid #10b981;border-radius:9px;padding:3px 10px;font-size:14.5px;font-weight:900;color:#065f46;">{w}</span>'
        for w in ("kite", "tree", "flower", "bike", "football", "duck", "dog", "apple", "grass", "boat")
    )

    days_btns = "".join(
        f'<button onclick="speakGB(\'{d}\')" class="fd" style="background:{"#f59e0b" if d=="Friday" else "#eef2ff"};'
        f'color:{"#fff" if d=="Friday" else "#1e1b4b"};border:2px solid {"#b45309" if d=="Friday" else "#818cf8"};'
        f'border-radius:9px;padding:6px 4px;font-weight:900;font-size:13.5px;">{d[:3] if d!="Friday" else "★ FRI"}</button>'
        for d in ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
    )
    wx_btns = "".join(
        f'<button onclick="this.classList.toggle(\'wx-on\')" class="wx-chip fd">{w}</button>'
        for w in ("☀️ sunny", "☁️ cloudy", "🌧️ rainy", "🥶 cold", "🌤️ warm")
    )

    return f"""
    <!-- S1: TODAY'S AGENDA (WHAT WE'RE LEARNING TODAY!) -->
    <section class="slide active" data-step="1. Today's Agenda (2 Hours)" data-target="2 min · What We'll Learn!">
      <div class="banner" style="background:#eef2ff;border-color:#4f46e5;">
        <h2 class="fd" style="font-size:21px;color:#1e1b4b;">🗺️ Today's Agenda — What We're Learning Today! (Class IV C)</h2>
        <span class="fd" style="background:#4f46e5;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;font-size:13px;">Friday · 110 min</span>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:12px;flex:1;min-height:0;">
        <button class="card" onclick="showSlide(1);startClock()" style="border-color:#f59e0b;gap:6px;padding:12px;"><span class="fd" style="font-size:21px;font-weight:900;color:#1e1b4b;">1. 🎵 Friday Song, Days &amp; Weather</span><span class="fd" style="background:#f59e0b;color:#fff;padding:3px 14px;border-radius:999px;font-size:13px;font-weight:900;">6 min · Warm-Up</span></button>
        <button class="card" onclick="showSlide(2);startClock()" style="border-color:#10b981;gap:6px;padding:12px;"><span class="fd" style="font-size:21px;font-weight:900;color:#1e1b4b;">2. 🎧 Track 2 Listening: Bags A–D</span><span class="fd" style="background:#10b981;color:#fff;padding:3px 14px;border-radius:999px;font-size:13px;font-weight:900;">10 min · Unit 1</span></button>
        <button class="card" onclick="showSlide(3);startClock()" style="border-color:#4f46e5;gap:6px;padding:12px;"><span class="fd" style="font-size:21px;font-weight:900;color:#1e1b4b;">3. ✏️ Unit 1 Spelling Check-Up</span><span class="fd" style="background:#4f46e5;color:#fff;padding:3px 14px;border-radius:999px;font-size:13px;font-weight:900;">12 min · Collect Paper</span></button>
        <button class="card" onclick="showSlide(4);startClock()" style="border-color:#0284c7;gap:6px;padding:12px;"><span class="fd" style="font-size:21px;font-weight:900;color:#1e1b4b;">4. 🌳 Park Words &amp; Character Actions</span><span class="fd" style="background:#0284c7;color:#fff;padding:3px 14px;border-radius:999px;font-size:13px;font-weight:900;">22 min · Unit 2</span></button>
        <button class="card" onclick="showSlide(6);startClock()" style="border-color:#db2777;gap:6px;padding:12px;"><span class="fd" style="font-size:21px;font-weight:900;color:#1e1b4b;">5. 🤫 Calm Silent YES / NO Game</span><span class="fd" style="background:#db2777;color:#fff;padding:3px 14px;border-radius:999px;font-size:13px;font-weight:900;">10 min · Hold Up Cards</span></button>
        <button class="card" onclick="showSlide(7);startClock()" style="border-color:#059669;gap:6px;padding:12px;"><span class="fd" style="font-size:21px;font-weight:900;color:#1e1b4b;">6. 🎭 Kite Day Drama, Copy &amp; Act!</span><span class="fd" style="background:#059669;color:#fff;padding:3px 14px;border-radius:999px;font-size:13px;font-weight:900;">45 min · Speaking</span></button>
      </div>
    </section>

    <!-- S2: FRIDAY! POP OPENER + DAYS OF THE WEEK + WEATHER & HOW ARE YOU? -->
    <section class="slide" data-step="2. Happy Friday! Days, Weather &amp; Song" data-target="6 min · Pop Warm-Up">
      <div class="banner" style="background:#eef2ff;border-color:#4f46e5;">
        <h2 class="fd" style="font-size:20px;color:#1e1b4b;">🎉 Happy Friday, Class IV C! — Friday, 18 December</h2>
        <span class="fd" style="background:#f59e0b;color:#1e1b4b;padding:4px 12px;border-radius:9px;font-weight:900;font-size:13px;">110 min · All-in-One</span>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1.25fr;gap:12px;flex:1;min-height:0;">
        <div class="card" style="border-color:#4f46e5;align-items:stretch;justify-content:space-between;padding:11px;gap:7px;">
          <div class="fd" style="font-size:15px;font-weight:900;color:#4f46e5;">📅 Days of the Week (Tap to Hear!):</div>
          <div style="display:grid;grid-template-columns:repeat(7,1fr);gap:4px;">{days_btns}</div>
          <div class="fd" style="background:#ecfdf5;border:2px solid #10b981;border-radius:10px;padding:7px 10px;font-size:14.5px;font-weight:900;color:#065f46;text-align:center;">
            Yesterday was <b>Thursday</b> · Today is <b>FRIDAY!</b><br/>Tomorrow is <b>Saturday</b>!
          </div>
          <div style="background:#e0f2fe;border:2px solid #0284c7;border-radius:10px;padding:7px 10px;display:flex;flex-direction:column;gap:5px;">
            <div class="fd" style="font-size:14px;font-weight:900;color:#0c4a6e;">🌤️ What's the weather today? (Tap!)</div>
            <div style="display:flex;flex-wrap:wrap;gap:5px;">{wx_btns}</div>
          </div>
          <div class="fd" style="background:#fdf2f8;border:2px solid #db2777;border-radius:10px;padding:7px 10px;font-size:14.5px;font-weight:900;color:#9d174d;text-align:center;">
            👋 Hello! How are you today?<br/><span style="color:#1e1b4b;">😊 I'm fine! · 🤩 I'm great! · 😴 I'm tired!</span>
          </div>
        </div>
        <div class="card" style="border-color:#f59e0b;background:#0f172a;padding:8px;gap:6px;">
          <div class="fd" style="background:#fef3c7;color:#78350f;font-weight:900;font-size:13.5px;padding:4px 12px;border-radius:8px;width:100%;text-align:center;">
            🎵 Warm-Up Song: "Friday!" — 🙌 Hands up every time you hear a DAY of the week!
          </div>
          <video id="hello-vid" controls playsinline style="width:100%;flex:1;min-height:0;border-radius:10px;object-fit:contain;" onplay="startClock()">
            <source src="{uris['friday']}" type="video/mp4"/>
          </video>
        </div>
      </div>
    </section>

    <!-- S2: FIXED TRACK 2 LISTENING (BAGS A, B, C, D!) -->
    <section class="slide" data-step="2. Track 2 Listening: Bags A, B, C, D" data-target="10 min · Notebooks">
      <div class="banner" style="background:#ecfdf5;border-color:#10b981;padding:5px 12px;">
        <div>
          <h2 class="fd" style="font-size:19.5px;color:#065f46;">🎧 Listen &amp; Write in Your Notebook: Bag Letter (A–D) + Name!</h2>
          <p style="font-size:12px;font-weight:800;color:#047857;">Example: <b>Bag C = Eva</b> · Listen for the colour &amp; spelling!</p>
        </div>
        <img src="{uris['nb_gif']}" alt="Write in notebook" style="height:50px;border-radius:8px;border:2px solid #4f46e5;"/>
        <div style="display:flex;gap:6px;">
          <button onclick="revAllBags()" class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:12.5px;padding:5px 11px;border-radius:9px;">👁️ Reveal All</button>
          <button onclick="resetBags()" class="fd" style="background:#fff;border:2px solid #10b981;color:#065f46;font-weight:900;font-size:12.5px;padding:5px 10px;border-radius:9px;">↺ Reset</button>
        </div>
      </div>
      <div style="display:grid;grid-template-columns:1.35fr 1fr;gap:10px;flex:1;min-height:0;">
        <div class="card" style="border-color:#10b981;padding:6px;">
          <img src="{uris['bags']}" alt="School Bags A B C D" style="max-width:100%;max-height:100%;object-fit:contain;border-radius:10px;"/>
        </div>
        <div class="card" style="background:#ecfdf5;border-color:#10b981;align-items:stretch;justify-content:space-between;gap:6px;padding:9px;">
          <div class="fd" style="background:#fef3c7;border:2px solid #f59e0b;border-radius:10px;padding:5px 9px;font-size:13.5px;font-weight:900;color:#78350f;">🗣️ Need a replay? Say: <u>"Can you say that again, please?"</u></div>
          {bag_cards}
        </div>
      </div>
      <div class="audio-bar">
        <span class="fd" style="font-size:14px;font-weight:900;color:#fde68a;">🎧 Track 2 (Unit 1, p. 6)</span>
        <button id="btn-t2" class="song-btn fd" onclick="toggleAud('t2')">▶ Play Track 2</button>
        <button onclick="restartAud('t2')" style="background:#4338ca;color:#fff;font-weight:900;padding:6px 10px;border-radius:9px;">↺</button>
        <div class="scrub" onclick="seekAud(event,'t2')"><div id="fill-t2" class="scrub-fill"></div></div>
        <span id="time-t2" class="fd" style="font-weight:900;font-size:13px;min-width:44px;text-align:right;">0:00</span>
      </div>
    </section>

    <!-- S3: UNIT 1 SPELLING CHECK-UP (15 WORDS) -->
    <section class="slide" data-step="3. Unit 1 Spelling Check-Up (15 Words)" data-target="12 min · Collect Paper!">
      <div class="banner" style="background:#eef2ff;border-color:#4f46e5;padding:5px 12px;">
        <div>
          <h2 class="fd" style="font-size:19.5px;color:#1e1b4b;">✏️ Unit 1 Spelling Check-Up — Write Your Name on Paper!</h2>
          <p style="font-size:12px;font-weight:800;color:#4338ca;">Part 1: Listen &amp; write 7 words · Part 2: Fill in the missing letters (8 words) · Hand in!</p>
        </div>
        <img src="{uris['nb_gif']}" alt="Write in notebook" style="height:50px;border-radius:8px;border:2px solid #4f46e5;"/>
        <button id="btn-sp" onclick="toggleSpell()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:12.5px;padding:6px 12px;border-radius:9px;">👁️ Teacher: Show Answers</button>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1.1fr;gap:10px;flex:1;min-height:0;">
        <div class="card" style="border-color:#4f46e5;background:#eef2ff;align-items:stretch;justify-content:space-between;padding:9px;gap:5px;">
          <div class="fd" style="font-size:15.5px;font-weight:900;color:#3730a3;">🗣️ Part 1: Listen &amp; Write (1–7)</div>
          {sp1}
        </div>
        <div class="card" style="border-color:#f59e0b;background:#fffbeb;align-items:stretch;justify-content:space-between;padding:9px;gap:4px;">
          <div class="fd" style="font-size:15.5px;font-weight:900;color:#b45309;">🔤 Part 2: Copy &amp; Complete (1–8)</div>
          {sp2}
        </div>
      </div>
    </section>

    <!-- S4: 12 OFFICIAL CAMBRIDGE STARTERS PARK FLASHCARDS -->
    <section class="slide" data-step="4. Unit 2 Park Flashcards (12 Words)" data-target="10 min · Giant Spotlight">
      <div class="banner" style="background:#e0f2fe;border-color:#0284c7;padding:5px 14px;">
        <h2 class="fd" style="font-size:20px;color:#0c4a6e;">🌳 Unit 2: Fun in the Park! — Tap Any Card to Zoom HUGE!</h2>
        <span class="fd" style="background:#0284c7;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;font-size:12.5px;">Official Cambridge Starters</span>
      </div>
      <div style="display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);gap:8px;flex:1;min-height:0;">{fc_html}</div>
    </section>

    <!-- S5: 6 FULL-SCENE PIXAR CHARACTER ACTION CARDS -->
    <section class="slide" data-step="5. Character Park Action Scenes (-ing)" data-target="12 min · Tap to Zoom!">
      <div class="banner" style="background:#eef2ff;border-color:#4f46e5;padding:5px 14px;">
        <h2 class="fd" style="font-size:20px;color:#1e1b4b;">🎬 What Are Roxie, Paulie, Larry &amp; Rainy Doing? (Tap to Zoom!)</h2>
        <span class="fd" style="background:#7c3aed;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;font-size:12.5px;">-ing Action Scenes</span>
      </div>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(2,1fr);gap:10px;flex:1;min-height:0;">{act_html}</div>
    </section>

    <!-- S6: CALM SILENT YES / NO GAME -->
    <section class="slide" data-step="6. Calm Silent YES / NO Game" data-target="10 min · Hold Up Cards!">
      <div class="banner" style="background:#fdf2f8;border-color:#db2777;padding:5px 14px;">
        <h2 class="fd" style="font-size:20px;color:#9d174d;">🤫 Silent YES / NO Game — Hold Up Your Paper!</h2>
        <div style="display:flex;gap:6px;align-items:center;">
          <span id="yn-prog" class="fd" style="background:#db2777;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;font-size:13px;">1 / 8</span>
          <button onclick="prevYN()" class="fd" style="background:#fff;border:2px solid #db2777;color:#9d174d;font-weight:900;padding:4px 10px;border-radius:8px;">◀</button>
          <button onclick="nextYN()" class="fd" style="background:#db2777;color:#fff;font-weight:900;padding:4px 12px;border-radius:8px;">Next ▶</button>
        </div>
      </div>
      <div style="display:grid;grid-template-columns:1.2fr 1fr;gap:12px;flex:1;min-height:0;">
        <div class="card" style="border-color:#db2777;padding:8px;">
          <img id="yn-img" src="" alt="Park Scene" style="width:100%;height:100%;object-fit:cover;border-radius:12px;"/>
        </div>
        <div class="card" style="border-color:#db2777;background:#fff;padding:18px;gap:14px;justify-content:center;">
          <div id="yn-stmt" class="fd" style="font-size:28px;font-weight:900;color:#1e1b4b;text-align:center;line-height:1.25;"></div>
          <button onclick="revYN()" class="fd" style="background:#db2777;color:#fff;font-weight:900;font-size:19px;padding:10px 26px;border-radius:14px;">👁️ Reveal Answer!</button>
          <div id="yn-ans" class="fd" style="display:none;font-size:24px;font-weight:900;padding:12px 18px;border-radius:14px;text-align:center;"></div>
        </div>
      </div>
    </section>

    <!-- S7: DRAMA VIDEO — KITE DAY AT THE PARK! (EMBEDDED MP4) -->
    <section class="slide" data-step="7. Drama Video: Kite Day at the Park!" data-target="8 min · Watch Twice">
      <div class="banner" style="background:#fef3c7;border-color:#d97706;padding:5px 14px;">
        <h2 class="fd" style="font-size:20px;color:#78350f;">🎬 Drama Video: Kite Day at the Park!</h2>
        <span class="fd" style="background:#d97706;color:#fff;font-weight:900;font-size:13px;padding:5px 13px;border-radius:9px;">🍿 Watch Twice &amp; Listen for Spelling!</span>
      </div>
      <div class="card" style="flex:1;border-color:#d97706;background:#0f172a;padding:10px;min-height:0;">
        <video id="drama-vid" controls playsinline poster="{uris['poster']}" style="width:100%;height:100%;border-radius:10px;object-fit:contain;">
          <source src="{uris['drama']}" type="video/mp4"/>
        </video>
      </div>
    </section>

    <!-- S8: LIVE WHITEBOARD (LAVAGNA) WITH BUILT-IN MARKER PEN! -->
    <section class="slide" data-step="8. Live Whiteboard: Copy the Script!" data-target="15 min · Quiet Writing">
      <div class="banner" style="background:#eef2ff;border-color:#4f46e5;padding:5px 12px;">
        <div style="display:flex;align-items:center;gap:10px;">
          <h2 class="fd" style="font-size:19.5px;color:#1e1b4b;">🖍️ Copy the Script into Your Notebook!</h2>
          <img src="{uris['nb_gif']}" alt="Copy into notebook" style="height:44px;border-radius:8px;border:2px solid #4f46e5;"/>
        </div>
        <div style="display:flex;gap:6px;align-items:center;flex-wrap:wrap;">
          <button class="pen-btn active" onclick="setPen('#0f172a',4,this)" title="Black" style="background:#0f172a;"></button>
          <button class="pen-btn" onclick="setPen('#0284c7',4,this)" title="Blue" style="background:#0284c7;"></button>
          <button class="pen-btn" onclick="setPen('#db2777',4,this)" title="Pink" style="background:#db2777;"></button>
          <button class="pen-btn" onclick="setPen('#059669',4,this)" title="Green" style="background:#059669;"></button>
          <button onclick="setPen('#ffffff',26,this)" class="fd" style="background:#fff;border:2px solid #64748b;color:#334155;font-weight:900;font-size:12px;padding:4px 9px;border-radius:8px;">🧹 Eraser</button>
          <button onclick="clearWB()" class="fd" style="background:#fee2e2;border:2px solid #ef4444;color:#991b1b;font-weight:900;font-size:12px;padding:4px 9px;border-radius:8px;">🗑️ Clear</button>
          <button id="btn-peek" onclick="toggleScriptPeek()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:12px;padding:4px 10px;border-radius:8px;">👁️ Script Peek</button>
        </div>
      </div>
      <div id="wb-wrap" style="position:relative;flex:1;min-height:0;background:#fff;border:4px solid #1e1b4b;border-radius:16px;overflow:hidden;box-shadow:inset 0 2px 10px rgba(0,0,0,.06);">
        <canvas id="wb-canvas" style="width:100%;height:100%;display:block;touch-action:none;cursor:crosshair;"></canvas>
        <div id="script-peek" style="display:none;position:absolute;inset:14px;background:rgba(255,255,255,.96);border:2px dashed #4f46e5;border-radius:12px;padding:16px 22px;overflow:auto;">
          <div class="fd" style="font-size:21px;font-weight:900;color:#4f46e5;margin-bottom:8px;">Kite Day at the Park</div>
          {script_rows}
        </div>
      </div>
    </section>

    <!-- S9: DRAMA TIME — ACT IT OUT IN GROUPS OF 3! -->
    <section class="slide" data-step="9. Drama Time! Act It Out in 3s!" data-target="20 min · Speaking">
      <div class="banner" style="background:#ecfdf5;border-color:#059669;padding:5px 14px;">
        <h2 class="fd" style="font-size:21px;color:#065f46;">🎭 Drama Time! Act Out "Kite Day at the Park" in Groups of 3!</h2>
        <span class="fd" style="background:#059669;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;font-size:13px;">Read From Your Notebook!</span>
      </div>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;flex:1;min-height:0;">
        <div class="card" style="border-color:#059669;background:#ecfdf5;gap:8px;padding:14px;">
          <div style="font-size:50px;">🐊</div>
          <div class="fd" style="font-size:22px;font-weight:900;color:#059669;">1. Park Ranger</div>
          <div style="font-size:16px;font-weight:800;color:#1e1b4b;text-align:center;">"What are your names?"<br/>"Can you spell your names, please?"</div>
        </div>
        <div class="card" style="border-color:#db2777;background:#fdf2f8;gap:8px;padding:14px;">
          <div style="font-size:50px;">🦝</div>
          <div class="fd" style="font-size:22px;font-weight:900;color:#db2777;">2. Roxie Raccoon</div>
          <div style="font-size:16px;font-weight:800;color:#1e1b4b;text-align:center;">"Roxie Raccoon!"<br/><b>R-O-X-I-E  R-A-C-C-O-O-N</b></div>
        </div>
        <div class="card" style="border-color:#0284c7;background:#e0f2fe;gap:8px;padding:14px;">
          <div style="font-size:50px;">🐦</div>
          <div class="fd" style="font-size:22px;font-weight:900;color:#0284c7;">3. Paulie Pigeon</div>
          <div style="font-size:16px;font-weight:800;color:#1e1b4b;text-align:center;">"And I'm Paulie Pigeon!"<br/><b>P-A-U-L-I-E  P-I-G-E-O-N</b></div>
        </div>
      </div>
      <div class="banner" style="background:#fef3c7;border-color:#f59e0b;justify-content:center;padding:8px 16px;">
        <span class="fd" style="font-size:17px;font-weight:900;color:#78350f;">1️⃣ Practise in 3s at your desks · 2️⃣ Keep the funny animal names! · 3️⃣ Perform at the front! 🌟</span>
      </div>
    </section>

    <!-- S10: BONUS CRAFT (IF TIME!) -->
    <section class="slide" data-step="10. BONUS (If Time): Draw Your Park!" data-target="Optional · Calm Closer">
      <div class="banner" style="background:#fffbeb;border-color:#f59e0b;padding:5px 14px;">
        <div>
          <h2 class="fd" style="font-size:20px;color:#78350f;">🎨 BONUS (If Time!): Draw &amp; Label Your Park Scene!</h2>
          <p style="font-size:12px;font-weight:800;color:#b45309;">Draw Roxie, Paulie, Larry or Rainy · Label 5 words · Write 1 '-ing' sentence!</p>
        </div>
        <img src="{uris['nb_gif']}" alt="Draw in notebook" style="height:48px;border-radius:8px;border:2px solid #f59e0b;"/>
        <div style="display:flex;gap:6px;align-items:center;">
          <span id="c-time" class="fd" style="background:#1e1b4b;color:#fde68a;font-weight:900;font-size:18px;padding:4px 12px;border-radius:9px;">15:00</span>
          <button onclick="toggleCraft()" id="btn-ct" class="fd" style="background:#059669;color:#fff;font-weight:900;padding:6px 12px;border-radius:9px;">▶ Start</button>
          <button onclick="resetCraft()" class="fd" style="background:#fff;border:2px solid #f59e0b;color:#78350f;font-weight:900;padding:5px 9px;border-radius:9px;">↺</button>
        </div>
      </div>
      <div class="card" style="flex:1;border-color:#f59e0b;padding:16px;gap:14px;justify-content:center;">
        <div class="fd" style="font-size:18px;font-weight:900;color:#065f46;">📝 Park Word Bank:</div>
        <div style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center;">{wb_chips}</div>
        <div class="fd" style="background:#eef2ff;border:2px solid #4f46e5;border-radius:14px;padding:12px 22px;font-size:22px;font-weight:900;color:#1e1b4b;">
          Example: "Larry Lizard is riding a bike!" / "Roxie is flying a kite!"
        </div>
      </div>
    </section>

    <!-- S11: GOODBYE SONG -->
    <section class="slide" data-step="11. Goodbye Song!" data-target="3 min · Happy Weekend!">
      <div class="card" style="flex:1;background:linear-gradient(135deg,#1e1b4b,#312e81);border-color:#f59e0b;color:#fff;gap:16px;padding:24px;">
        <div style="font-size:66px;">👋🌟</div>
        <h2 class="fd" style="font-size:38px;color:#fde68a;">Fantastic Work, Class IV C!</h2>
        <p style="font-size:20px;font-weight:800;color:#e0e7ff;">Tidy up your desks &amp; notebooks — Have a lovely weekend!</p>
        <div class="audio-bar" style="width:min(680px,92%);">
          <span class="fd" style="font-size:15px;font-weight:900;color:#fde68a;">🎵 Goodbye Chant</span>
          <button id="btn-gb" class="song-btn fd" onclick="toggleAud('gb')">▶ Play Goodbye</button>
          <button onclick="restartAud('gb')" style="background:#4338ca;color:#fff;font-weight:900;padding:6px 10px;border-radius:9px;">↺</button>
          <div class="scrub" onclick="seekAud(event,'gb')"><div id="fill-gb" class="scrub-fill"></div></div>
          <span id="time-gb" class="fd" style="font-weight:900;font-size:13px;min-width:44px;text-align:right;">0:00</span>
        </div>
      </div>
    </section>
    """
