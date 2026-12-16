"""HTML Slides 1-7 for Classes III A & III B Day 2 (55 min, Bobbie Spelling Bank with real raspberry, ABC, Missing Letters, I Like + Goodbye)."""

from iiiab_data import ABC_LIST, SPELLING_GROUPS


def _sq_tile(idx, ico, title, mins, col):
    return (
        f'<button class="sq-tile" style="border-color:{col};" onclick="goTo({idx})">'
        f'<span class="sq-ico">{ico}</span><span class="sq-lbl fd">{title}</span>'
        f'<span class="sq-min fd" style="background:{col};">{mins}</span></button>'
    )


def _talk_svg(col: str, flip: bool = False) -> str:
    tr = ' transform="translate(130,0) scale(-1,1)"' if flip else ""
    return (
        f'<svg class="talk-svg" viewBox="0 0 130 92" aria-hidden="true"><g{tr}>'
        f'<path d="M22 86 C22 68 32 62 40 60 L40 53 C30 50 24 41 24 30 C24 15 36 6 51 6 C65 6 75 16 75 29 '
        f'L80 35 C81 37 79 39 76 39 L74 39 L74 44 L66 46 L74 49 L73 54 C72 58 66 60 58 60 L58 62 C68 65 76 72 76 86 Z" '
        f'fill="{col}" stroke="#1e293b" stroke-width="4" stroke-linejoin="round"/>'
        f'<line x1="88" y1="32" x2="114" y2="20" stroke="#1e293b" stroke-width="5.5" stroke-linecap="round"/>'
        f'<line x1="90" y1="45" x2="120" y2="45" stroke="#1e293b" stroke-width="5.5" stroke-linecap="round"/>'
        f'<line x1="88" y1="58" x2="114" y2="70" stroke="#1e293b" stroke-width="5.5" stroke-linecap="round"/>'
        f'</g></svg>'
    )


def build_iiiab_slides(hello_uri: str, rasp_uri: str, t2_blank_uri: str, t2_ans_uri: str, nb_gif_uri: str, nb_still_uri: str) -> str:
    tiles = "".join([
        _sq_tile(1, "👋", "1. Weather & Class Hello", "6 min", "#f59e0b"),
        _sq_tile(3, "🔍", "2. Bobbie Spelling Bank", "12 min", "#db2777"),
        _sq_tile(4, "🔤", "3. ABC & Missing Letters", "18 min", "#0284c7"),
        _sq_tile(6, "🎧", "4. Track 2 Listening & Bye!", "15 min", "#10b981"),
    ])

    sky_btns = "".join(
        f'<button class="wbtn{" on" if w == "sunny" else ""}" data-sky="{w}" onclick="pickSky(this)"><span style="font-size:20px;">{e}</span><span class="fd" style="font-size:11.5px;">{lbl}</span></button>'
        for e, w, lbl in [("☀️", "sunny", "Sunny"), ("⛅", "cloudy", "Cloudy"), ("🌧️", "rainy", "Rainy"), ("💨", "windy", "Windy")]
    )
    temp_btns = "".join(
        f'<button class="tbtn{" on" if t == "cold" else ""}" data-temp="{t}" onclick="pickTemp(this)"><span style="font-size:20px;">{e}</span><span class="fd" style="font-size:11.5px;">{lbl}</span></button>'
        for e, t, lbl in [("❄️", "cold", "Cold"), ("🌤️", "cool", "Cool"), ("🌡️", "warm", "Warm")]
    )

    # Slide 4: 4 Spelling Detective Buckets (with real pink-red raspberry PNG!)
    bucket_cols = [("#d97706", "#fef3c7"), ("#db2777", "#fdf2f8"), ("#0284c7", "#e0f2fe"), ("#059669", "#ecfdf5")]
    buckets_html = []
    for (g_title, _c, _lt, words), (hc, hlt) in zip(SPELLING_GROUPS, bucket_cols):
        pills = []
        for word, p1, p2, p3, ico in words:
            ic_html = (
                f'<img src="{rasp_uri}" alt="raspberry" style="width:26px;height:26px;object-fit:contain;vertical-align:middle;"/>'
                if ico == "RASPBERRY" else f'<span style="font-size:22px;line-height:1;">{ico}</span>'
            )
            pills.append(
                f'<button onclick="speakTxt(\'{word}\')" style="display:flex;align-items:center;gap:8px;background:#fff;border:2px solid {hc};border-radius:10px;padding:5px 10px;">'
                f'{ic_html}<span class="fd" style="font-size:19.5px;font-weight:900;color:#1e1b4b;">{p1}<span style="color:{hc};text-decoration:underline;">{p2}</span>{p3}</span></button>'
            )
        buckets_html.append(
            f'<div class="card" style="background:{hlt};border-color:{hc};align-items:stretch;justify-content:flex-start;gap:7px;padding:8px 10px;">'
            f'<div class="fd" style="background:{hc};color:#fff;font-weight:900;font-size:14.5px;padding:3px 10px;border-radius:8px;text-align:center;">{g_title}</div>'
            f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;flex:1;align-content:center;">{"".join(pills)}</div></div>'
        )

    # Slide 5: ABC Grid
    abc_tiles = []
    for ltr, ph, is_v in ABC_LIST:
        cls = "abc-tile vow" if is_v else "abc-tile"
        col = "#db2777" if is_v else "#4338ca"
        abc_tiles.append(
            f'<button class="{cls}" data-ltr="{ltr}" data-ph="{ph}" onclick="tapABC(this)">'
            f'<span class="fd" style="font-size:24px;font-weight:900;color:{col};line-height:1;">{ltr} {ltr.lower()}</span>'
            f'<span style="font-size:11.5px;font-weight:900;color:#64748b;">{ph}</span></button>'
        )
    abc_tiles.append('<div class="abc-tile vow" style="cursor:default;"><span class="fd" style="font-size:13px;font-weight:900;color:#db2777;">🩷 VOWELS</span><span class="fd" style="font-size:15px;font-weight:900;color:#9d174d;">A · E · I · O · U</span></div>')
    abc_tiles.append('<div class="abc-tile" style="background:#fef3c7;border-color:#f59e0b;cursor:default;"><span class="fd" style="font-size:12px;font-weight:900;color:#b45309;">⚠️ WATCH OUT</span><span class="fd" style="font-size:13px;font-weight:900;color:#78350f;">G/J · V/W</span></div>')

    spots_html = "".join(
        f'<button class="t2-spot fd" data-name="{nm}" onclick="revSpot(this)" style="position:absolute;left:{lx};top:{ty};transform:translate(-50%,-50%);background:#e2e8f0;border:2.5px solid #64748b;color:#475569;font-weight:900;font-size:clamp(13px,2.1vh,18px);padding:4px 13px;border-radius:10px;min-width:72px;box-shadow:0 2px 8px rgba(0,0,0,.22);">❓ Tap</button>'
        for nm, lx, ty in [("Hugo", "10.5%", "43.5%"), ("Bill", "36.5%", "42.0%"), ("Lucy", "50.8%", "24.5%"), ("Alice", "8.5%", "73.5%"), ("Sam", "34.5%", "68.0%"), ("Sue", "72.5%", "65.0%")]
    )
    t2_cards = "".join(
        f'<div class="fd" style="background:#fff;border:2.5px solid #0284c7;border-radius:10px;padding:6px 10px;font-size:15px;font-weight:900;text-align:left;"><span style="color:#0284c7;">{nm}</span> — {act}</div>'
        for nm, act in [("1. Hugo", "drawing on the board"), ("2. Alice", "playing on the computer"), ("3. Bill", "putting a book in bookcase"), ("4. Sam", "learning on a tablet"), ("5. Sue", "sitting at her desk"), ("6. Lucy", "in front of the window")]
    )
    t2_gaps = "".join(
        f'<div class="fd" style="display:flex;align-items:center;gap:10px;background:#fff;border:2.5px solid #10b981;border-radius:11px;padding:5px 12px;font-size:18.5px;font-weight:900;color:#1e1b4b;">'
        f'<span style="color:#059669;">{num}</span>'
        f'<button class="t2-gap fd" data-name="{nm}" onclick="revGap(this)" style="min-width:96px;background:#fef3c7;border:2px dashed #d97706;color:#b45309;font-weight:900;font-size:17px;padding:2px 10px;border-radius:8px;">❓ Tap</button>'
        f'<span>{rest}</span></div>'
        for num, nm, rest in [
            ("1.", "Hugo", "is drawing on the <u>board</u>."),
            ("2.", "Alice", "is playing on the <u>computer</u>."),
            ("3.", "Bill", "is putting a book in the <u>bookcase</u>."),
            ("4.", "Sam", "is learning English on a <u>tablet</u>."),
            ("5.", "Sue", "is sitting at her <u>desk</u>."),
            ("6.", "Lucy", "is standing in front of the <u>window</u>."),
        ]
    )

    return f"""
    <!-- SLIDE 1: 55-MIN PLAN + HELLO MP4 -->
    <section class="slide active" data-step="Today's 55-Min Plan!" data-target="Wed 16 Dec · III A &amp; III B">
      <div class="banner" style="padding:5px 14px;">
        <div>
          <h1 class="fd" style="font-size:22px;color:#1e1b4b;">🏫 Classes III A &amp; III B — Bobbie Spelling &amp; ABC!</h1>
          <p style="font-size:12.5px;font-weight:800;color:#92400e;">Press Play on Hello Song or tap Next ▶ — class timer starts automatically!</p>
        </div>
        <span class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:14px;padding:5px 13px;border-radius:10px;">⏱️ 55 Min</span>
      </div>
      <div class="sq-grid">{tiles}</div>
      <div class="vid-bar">
        <div id="hello-box" class="vid-box"><video id="hello-video" controls playsinline preload="auto" src="{hello_uri}"></video></div>
        <div style="flex:1;"><div class="fd" style="font-size:17px;font-weight:900;color:#fde68a;">🎵 Super Simple Songs — Hello!</div><div style="font-size:12.5px;color:#e0e7ff;font-weight:700;">"Hello! Hello! Can you clap your hands?"</div></div>
        <button onclick="playHello()" class="song-btn fd">▶ Play / Pause</button>
        <button id="exp-hello" onclick="toggleExp('hello-box','exp-hello')" class="fd" style="background:#f59e0b;color:#0f172a;font-weight:900;font-size:13px;padding:7px 12px;border-radius:10px;">⛶ Bigger</button>
      </div>
    </section>

    <!-- SLIDE 2: DATE, 2-PART WEATHER & CLASS HELLO -->
    <section class="slide" data-step="1. Date, Weather &amp; Class Hello!" data-target="6 min · Call &amp; Response">
      <div class="banner" style="background:#e0f2fe;border-color:#0284c7;padding:5px 12px;">
        <button onclick="cycleDate()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:16px;padding:6px 14px;border-radius:11px;">📅 <span id="date-text">Wednesday, 16 December</span></button>
        <div style="display:flex;gap:5px;">{sky_btns}</div>
        <div style="display:flex;gap:5px;">{temp_btns}</div>
      </div>
      <div class="g2">
        <div class="card" style="background:#fef3c7;border-color:#f59e0b;justify-content:space-between;padding:10px 14px;">
          <div style="display:flex;align-items:center;gap:10px;width:100%;"><span class="fd" style="background:#d97706;color:#fff;font-weight:900;font-size:16px;padding:5px 14px;border-radius:999px;">LEFT HALF</span>{_talk_svg('#f59e0b', False)}</div>
          <div style="background:#fff;border:2.5px solid #f59e0b;border-radius:13px;padding:10px 14px;width:100%;text-align:left;"><div class="fd" style="font-size:24px;font-weight:900;color:#1e1b4b;">1. "Hi! Hello! How are you?"</div></div>
          <div style="background:#fff;border:2.5px solid #f59e0b;border-radius:13px;padding:10px 14px;width:100%;text-align:left;"><div class="fd" style="font-size:23px;font-weight:900;color:#1e1b4b;">3. "Fine also!<br/>How's the weather today?"</div></div>
        </div>
        <div class="card" style="background:#e0f2fe;border-color:#0284c7;justify-content:space-between;padding:10px 14px;">
          <div style="display:flex;align-items:center;justify-content:flex-end;gap:10px;width:100%;">{_talk_svg('#0284c7', True)}<span class="fd" style="background:#0284c7;color:#fff;font-weight:900;font-size:16px;padding:5px 14px;border-radius:999px;">RIGHT HALF</span></div>
          <div style="background:#fff;border:2.5px solid #0284c7;border-radius:13px;padding:10px 14px;width:100%;text-align:left;"><div class="fd" style="font-size:22px;font-weight:900;color:#1e1b4b;">2. "Hi! Hello! I'm fine, thanks!<br/>How about you?"</div></div>
          <div style="background:#fff;border:2.5px solid #0284c7;border-radius:13px;padding:10px 14px;width:100%;text-align:left;"><div class="fd" style="font-size:22px;font-weight:900;color:#0284c7;">4. "The weather today is<br/><u class="w-fill">sunny and cold</u>!"</div></div>
        </div>
      </div>
    </section>

    <!-- SLIDE 3: YEAR 3 CLASSROOM RULE — LOOK -> READ -> ASK! -->
    <section class="slide" data-step="Class Rule: LOOK -> READ -> ASK!" data-target="2 min · Class Habit">
      <div class="banner" style="background:#fdf2f8;border-color:#ec4899;padding:6px 14px;">
        <h2 class="fd" style="font-size:22px;color:#9d174d;">🛑 Class Rule: LOOK → READ → ASK!</h2>
      </div>
      <div class="g3">
        <div class="card" style="background:#eef2ff;border-color:#4f46e5;gap:8px;"><div style="font-size:44px;">👀</div><span class="fd" style="background:#4f46e5;color:#fff;font-size:19px;font-weight:900;padding:4px 16px;border-radius:10px;">1. LOOK</span><p class="fd" style="font-size:18px;font-weight:800;color:#1e1b4b;">Look at the board &amp; Spelling Bank first!</p></div>
        <div class="card" style="background:#fef3c7;border-color:#d97706;gap:8px;"><div style="font-size:44px;">📖</div><span class="fd" style="background:#d97706;color:#fff;font-size:19px;font-weight:900;padding:4px 16px;border-radius:10px;">2. READ</span><p class="fd" style="font-size:18px;font-weight:800;color:#1e1b4b;">Find your circled word &amp; check every letter!</p></div>
        <div class="card" style="background:#ecfdf5;border-color:#059669;gap:8px;"><div style="font-size:44px;">🙋</div><span class="fd" style="background:#059669;color:#fff;font-size:19px;font-weight:900;padding:4px 16px;border-radius:10px;">3. ASK</span><p class="fd" style="font-size:18px;font-weight:800;color:#1e1b4b;">Still stuck? Stay seated &amp; raise your hand!</p></div>
      </div>
      <div class="g2" style="flex:none;height:84px;">
        <div class="card" style="background:#fef2f2;border-color:#dc2626;flex-direction:row;gap:12px;"><span style="font-size:32px;">🚫</span><span class="fd" style="font-size:19px;font-weight:900;color:#b91c1c;">NO LINE AT TEACHER'S DESK!</span></div>
        <div class="card" style="background:#ecfdf5;border-color:#059669;flex-direction:row;gap:12px;"><span style="font-size:32px;">✅</span><span class="fd" style="font-size:19px;font-weight:900;color:#065f46;">SIT &amp; RAISE YOUR HAND!</span></div>
      </div>
    </section>

    <!-- SLIDE 4: BOBBIE SPELLING DETECTIVE BANK (18 WORDS + REAL RASPBERRY!) -->
    <section class="slide" data-step="2. Bobbie Spelling Detective Bank" data-target="15 min · Fix Your Paper!">
      <div class="banner" style="background:#fdf2f8;border-color:#db2777;padding:5px 14px;">
        <h2 class="fd" style="font-size:20px;color:#9d174d;">🔍 Spelling Detective Bank! Find Your Circled Words &amp; Fix Them!</h2>
        <span class="fd" style="background:#db2777;color:#fff;font-weight:900;font-size:13px;padding:4px 12px;border-radius:9px;">🔊 Tap any word to hear it!</span>
      </div>
      <div class="g2" style="grid-template-rows:1fr 1fr;gap:9px;">{"".join(buckets_html)}</div>
    </section>

    <!-- SLIDE 5: ABC ALPHABET PHONICS BOARD + "HOW DO YOU SPELL THAT?" -->
    <section class="slide" data-step="3A. ABC Phonics &amp; How Do You Spell That?" data-target="8 min · Unit 1 Goal!">
      <div class="banner" style="background:#eef2ff;border-color:#4f46e5;padding:5px 14px;">
        <h2 class="fd" style="font-size:20px;color:#1e1b4b;">🔤 ABC Phonics! Tap Any Letter to Hear It!</h2>
        <div id="abc-spot" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:16px;padding:4px 16px;border-radius:10px;">A a · /eɪ/</div>
      </div>
      <div class="abc-grid">{"".join(abc_tiles)}</div>
      <div class="banner" style="background:#fef3c7;border-color:#f59e0b;justify-content:center;padding:5px 12px;">
        <span class="fd" style="font-size:17.5px;font-weight:900;color:#78350f;">🗣️ <span style="color:#4f46e5;">"What's your name?"</span> → <span style="color:#db2777;">"How do you spell that?"</span> → <span style="color:#059669;">"M - A - R - C - O !"</span></span>
      </div>
    </section>

    <!-- SLIDE 6: SOLO CHALLENGE — MISSING LETTERS (30s / 45s PER WORD + LETTER BANK!) -->
    <section class="slide" data-step="3B. Solo Challenge: Missing Letters!" data-target="12 min · 30s / 45s!">
      <div class="banner" style="background:#e0f2fe;border-color:#0284c7;padding:5px 12px;">
        <h2 class="fd" style="font-size:19.5px;color:#0c4a6e;">⭐ Solo Challenge: Write the Full Word! (<span id="mg-num">1</span> / 18)</h2>
        <div style="display:flex;gap:6px;align-items:center;">
          <button id="mg-m30" onclick="setMGSec(30)" class="fd" style="background:#0284c7;color:#fff;font-weight:900;font-size:12.5px;padding:4px 9px;border-radius:8px;">30s</button>
          <button id="mg-m45" onclick="setMGSec(45)" class="fd" style="background:#fff;border:2px solid #0284c7;color:#0c4a6e;font-weight:900;font-size:12.5px;padding:4px 9px;border-radius:8px;">45s</button>
          <div class="pill-box">
            <span>⏱️</span><span id="mg-disp" class="fd" style="font-weight:900;font-size:16px;width:46px;text-align:center;">00:30</span>
            <button id="mg-tbtn" onclick="toggleMGTimer()" class="fd" style="background:#10b981;color:#fff;font-weight:900;font-size:12px;padding:4px 9px;border-radius:8px;">Start</button>
            <button onclick="resetMGTimer()" style="background:#e2e8f0;font-weight:900;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button>
          </div>
        </div>
      </div>
      <div class="card" style="flex:1;border-color:#0284c7;gap:10px;padding:10px 14px;position:relative;">
        <img src="{nb_gif_uri}" alt="Open notebook and write" style="position:absolute;left:12px;top:10px;width:138px;border-radius:12px;border:3px solid #4f46e5;box-shadow:0 4px 10px rgba(30,27,75,.18);"/>
        <div id="mg-ico" style="min-height:66px;display:flex;align-items:center;justify-content:center;font-size:58px;line-height:1;">3️⃣</div>
        <div id="mg-slots" style="display:flex;flex-wrap:wrap;justify-content:center;gap:8px;"></div>
        <div id="mg-fb" class="fd" style="font-size:17px;font-weight:900;min-height:24px;color:#0284c7;">👆 Tap the missing letter from the bank below!</div>
        <div id="mg-bank" style="display:flex;flex-wrap:wrap;justify-content:center;gap:9px;background:#eef2ff;border:2.5px solid #818cf8;border-radius:14px;padding:10px 14px;width:100%;"></div>
        <div style="display:flex;gap:10px;">
          <button onclick="prevMG()" class="fd" style="background:#e2e8f0;color:#1e293b;font-weight:900;font-size:15px;padding:7px 16px;border-radius:11px;">◀ Prev</button>
          <button onclick="revealMG()" class="fd" style="background:#10b981;color:#fff;font-weight:900;font-size:15px;padding:7px 18px;border-radius:11px;">👁️ Reveal Word</button>
          <button onclick="speakMG()" class="fd" style="background:#f59e0b;color:#0f172a;font-weight:900;font-size:15px;padding:7px 15px;border-radius:11px;">🔊 Say It</button>
          <button onclick="nextMG()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:15px;padding:7px 18px;border-radius:11px;">Next Word ▶</button>
        </div>
      </div>
    </section>

    <!-- SLIDE 7: UNIT 1 P. 7 TRACK 2 LISTENING (GAP-FILL <-> PICTURE TOGGLE + OFFLINE MP3!) -->
    <section class="slide" data-step="4A. Track 2 Listening: Gap-Fill &amp; Picture!" data-target="10 min · Track 2">
      <div class="banner" style="background:#ecfdf5;border-color:#10b981;padding:5px 12px;">
        <h2 class="fd" style="font-size:19px;color:#065f46;">🎧 Track 2: Listen &amp; Write 1–6 in Your Notebook!</h2>
        <div style="display:flex;gap:6px;">
          <button id="t2-mode-btn" onclick="toggleT2Mode()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:12.5px;padding:5px 12px;border-radius:9px;">🖼️ Switch to Picture</button>
          <button onclick="revAllSpots()" class="fd" style="background:#10b981;color:#fff;font-weight:900;font-size:12.5px;padding:5px 11px;border-radius:9px;">👁️ Reveal All</button>
          <button onclick="resetSpots()" class="fd" style="background:#fff;border:2px solid #10b981;color:#065f46;font-weight:900;font-size:12.5px;padding:5px 10px;border-radius:9px;">↺ Reset</button>
        </div>
      </div>
      <div id="t2-gap-box" style="display:grid;grid-template-columns:1fr 220px;gap:10px;flex:1;min-height:0;">
        <div class="card" style="background:#ecfdf5;border-color:#10b981;align-items:stretch;justify-content:space-between;padding:8px 12px;gap:5px;">
          <div class="fd" style="background:#fef3c7;border:2.5px solid #f59e0b;border-radius:10px;padding:4px 10px;font-size:16px;font-weight:900;color:#78350f;text-align:center;">WORD BANK: &nbsp; Hugo &nbsp;·&nbsp; Alice &nbsp;·&nbsp; Bill &nbsp;·&nbsp; Sam &nbsp;·&nbsp; Sue &nbsp;·&nbsp; Lucy</div>
          {t2_gaps}
        </div>
        <div class="card" style="background:#fef3c7;border-color:#f59e0b;gap:8px;padding:10px;">
          <img src="{nb_gif_uri}" alt="Open notebook and write 1-6" style="width:100%;border-radius:12px;border:3px solid #4f46e5;"/>
          <div class="fd" style="font-size:15px;font-weight:900;color:#78350f;">📓 Open Notebook!<br/>Write 1–6 + Name!</div>
        </div>
      </div>
      <div id="t2-pic-box" class="card" style="display:none;flex:1;border-color:#10b981;padding:6px;overflow:hidden;">
        <div style="position:relative;height:100%;aspect-ratio:790/405;max-width:100%;margin:0 auto;">
          <img src="{t2_blank_uri}" alt="Track 2 Classroom Scene" style="width:100%;height:100%;object-fit:contain;border-radius:10px;display:block;"/>
          {spots_html}
        </div>
      </div>
      <div class="audio-bar">
        <span class="fd" style="font-size:14px;font-weight:900;color:#fde68a;">🎧 Track 2 (Unit 1, p. 7)</span>
        <button id="btn-t2" class="song-btn fd" onclick="toggleT2()">▶ Play Track 2</button>
        <button onclick="restartT2()" style="background:#4338ca;color:#fff;font-weight:900;padding:7px 11px;border-radius:9px;">↺</button>
        <div class="scrub" onclick="seekT2(event)"><div id="fill-t2" class="scrub-fill"></div></div>
        <span id="time-t2" class="fd" style="font-weight:900;font-size:13px;min-width:44px;text-align:right;">0:00</span>
      </div>
    </section>

    <!-- SLIDE 8: TRACK 2 ANSWER KEY -->
    <section class="slide" data-step="4B. Track 2 Answer Key!" data-target="2 min · Answers!">
      <div class="banner" style="background:#e0f2fe;border-color:#0284c7;padding:5px 14px;">
        <h2 class="fd" style="font-size:20px;color:#0c4a6e;">✅ Track 2 Answer Key — Who Is Who?</h2>
      </div>
      <div style="display:grid;grid-template-columns:1.35fr 1fr;gap:10px;flex:1;min-height:0;">
        <div class="card" style="border-color:#0284c7;padding:6px;"><img src="{t2_ans_uri}" alt="Track 2 Answer Key" style="max-width:100%;max-height:100%;object-fit:contain;border-radius:10px;"/></div>
        <div class="card" style="background:#e0f2fe;border-color:#0284c7;align-items:stretch;justify-content:space-between;gap:5px;padding:9px;">{t2_cards}</div>
      </div>
    </section>

    <!-- SLIDE 9: BONUS SECRET MESSAGE SPELLING DICTATION (IF TIME!) -->
    <section class="slide" data-step="BONUS: Secret Message Spelling!" data-target="BONUS · If Time!">
      <div class="banner" style="background:#eef2ff;border-color:#4f46e5;padding:5px 14px;">
        <div>
          <h2 class="fd" style="font-size:20px;color:#1e1b4b;">🕵️ BONUS Secret Message! Listen to the Letters &amp; Write!</h2>
          <p style="font-size:12px;font-weight:800;color:#4338ca;">Write each letter in your notebook — tap any box or Reveal at the end!</p>
        </div>
        <div style="display:flex;gap:6px;">
          <button id="sec-btn" onclick="toggleSecret()" class="fd" style="background:#10b981;color:#fff;font-weight:900;font-size:13.5px;padding:6px 14px;border-radius:9px;">👁️ Reveal Secret Message!</button>
          <button onclick="resetSecret()" class="fd" style="background:#fff;border:2px solid #4f46e5;color:#312e81;font-weight:900;font-size:13px;padding:5px 10px;border-radius:9px;">↺ Hide</button>
        </div>
      </div>
      <div class="card" style="flex:1;background:#ecfdf5;border-color:#059669;gap:10px;padding:12px;">
        <span class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:14px;padding:3px 14px;border-radius:999px;">LINE 1 · 🍦</span>
        <div id="sec-row-1" style="display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:6px;"></div>
      </div>
      <div class="card" style="flex:1;background:#fdf2f8;border-color:#db2777;gap:10px;padding:12px;">
        <span class="fd" style="background:#db2777;color:#fff;font-weight:900;font-size:14px;padding:3px 14px;border-radius:999px;">LINE 2 · 🫛</span>
        <div id="sec-row-2" style="display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:6px;"></div>
      </div>
    </section>

    <!-- SLIDE 8: SIMPLE CLOSER (I LIKE / I DON'T LIKE) + GOODBYE SONG MP3 -->
    <section class="slide" data-step="4B. Your Turn &amp; Goodbye Song!" data-target="5 min · Wrap-Up">
      <div class="banner" style="background:#ecfdf5;border-color:#059669;padding:5px 14px;">
        <h2 class="fd" style="font-size:20px;color:#065f46;">✏️ Notebook Closer: Pick 2 Words from Today's Bank!</h2>
      </div>
      <div style="display:grid;grid-template-columns:1fr 205px;gap:10px;flex:1;min-height:0;">
        <div style="display:flex;flex-direction:column;gap:9px;">
          <div class="card" style="flex:1;background:#ecfdf5;border-color:#059669;"><div class="fd" style="font-size:32px;font-weight:900;color:#065f46;">😊 I like ___________________ .</div></div>
          <div class="card" style="flex:1;background:#fef2f2;border-color:#dc2626;"><div class="fd" style="font-size:32px;font-weight:900;color:#b91c1c;">🙅 I don't like _______________ .</div></div>
        </div>
        <div class="card" style="background:#ecfdf5;border-color:#059669;gap:6px;padding:8px;">
          <img src="{nb_still_uri}" alt="Write in your notebook" style="width:100%;border-radius:10px;border:2.5px solid #059669;"/>
          <div class="fd" style="font-size:14.5px;font-weight:900;color:#065f46;">📓 Write 2 lines<br/>in your notebook!</div>
        </div>
      </div>
      <div class="audio-bar">
        <span class="fd" style="font-size:14.5px;font-weight:900;color:#fde68a;">🎧 Your Goodbye Song</span>
        <button id="btn-gb" class="song-btn fd" onclick="toggleGB()">▶ Play Goodbye Song</button>
        <button onclick="restartGB()" style="background:#4338ca;color:#fff;font-weight:900;padding:7px 11px;border-radius:9px;">↺</button>
        <div class="scrub" onclick="seekGB(event)"><div id="fill-gb" class="scrub-fill"></div></div>
        <span id="time-gb" class="fd" style="font-weight:900;font-size:13px;min-width:44px;text-align:right;">0:00</span>
      </div>
    </section>
    """
