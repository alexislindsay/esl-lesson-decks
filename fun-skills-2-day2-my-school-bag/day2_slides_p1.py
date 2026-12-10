"""Slides 1-5: Square Agenda, Greeting Swap, Quick Vocab Flash, Grammar (a/an/-s) First, Day 1 Drawing Check."""


def audio_ribbon(slot: str, label: str, cue: str) -> str:
    return (
        f'<div class="audio-bar">'
        f'<span style="font-size:13px;font-weight:800;color:#fde68a;">🎧 {cue}</span>'
        f'<div style="display:flex;align-items:center;gap:7px;flex:1;min-width:220px;">'
        f'<button id="btn-{slot}" class="song-btn" onclick="toggleSong(\'{slot}\')">▶ Play {label}</button>'
        f'<button onclick="restartSong(\'{slot}\')" style="background:#4338ca;color:#fff;font-weight:800;padding:6px 9px;border-radius:9px;">↺</button>'
        f'<div class="scrub" onclick="seekSong(event,\'{slot}\')"><div id="fill-{slot}" class="scrub-fill"></div></div>'
        f'<span id="time-{slot}" class="song-time">0:00</span>'
        f'</div></div>'
    )


def _sq_tile(idx, ico, title, mins, col):
    return (
        f'<button class="sq-tile" style="border-color:{col};" onclick="goTo({idx})">'
        f'<span class="sq-ico">{ico}</span><span class="sq-lbl">{title}</span>'
        f'<span class="sq-min" style="background:{col};">{mins}</span></button>'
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


def build_day2_slides_p1() -> str:
    h1_tiles = "".join([
        _sq_tile(1, "👋", "1. Hello", "8m", "#f59e0b"),
        _sq_tile(2, "🎒", "2. Vocab Flash", "3m", "#eab308"),
        _sq_tile(3, "✨", "3. a / an / -s", "8m", "#8b5cf6"),
        _sq_tile(4, "🎨", "4. Check Drawing", "8m", "#10b981"),
        _sq_tile(5, "📖", "5. Story", "14m", "#0ea5e9"),
        _sq_tile(6, "🎯", "6. Match & Tidy", "14m", "#ec4899"),
    ])
    h2_tiles = "".join([
        _sq_tile(8, "👥", "7. Skit Prep", "10m", "#f59e0b"),
        _sq_tile(8, "🎭", "8. Show Time!", "25m", "#f97316"),
        _sq_tile(9, "📝", "9. Worksheet", "15m", "#0ea5e9"),
        _sq_tile(10, "👋", "10. Goodbye", "5m", "#e11d48"),
    ])

    weather_btns = "".join(
        f'<button class="wbtn" onclick="setWeather(this)"><span style="font-size:24px;">{e}</span><span class="fd" style="font-size:12px;font-weight:800;">{w}</span></button>'
        for e, w in [("☀️", "Sunny"), ("⛅", "Cloudy"), ("🌧️", "Rainy"), ("💨", "Windy"), ("❄️", "Cold")]
    )

    vocab_items = [
        ("📖", "book"), ("🖊️", "pen"), ("✏️", "pencil"),
        ("🧼", "rubber / eraser"), ("📏", "ruler"), ("🖍️", "crayon"),
        ("📓", "notebook"), ("👝", "pencil case"), ("🎒", "bag"),
    ]
    vocab_cards = "".join(
        f'<button class="flip-card" onclick="flipVocab(this)"><div class="flip-inner">'
        f'<div class="flip-face flip-front"><span style="font-size:clamp(42px,6.2vh,56px);line-height:1;">{e}</span><span style="font-size:11px;font-weight:900;color:#d97706;">👆 Tap</span></div>'
        f'<div class="flip-face flip-back"><span style="font-size:clamp(30px,4.5vh,40px);">{e}</span><span>{w}</span></div>'
        f'</div></button>'
        for e, w in vocab_items
    )

    return f"""
    <!-- SLIDE 1: SQUARE-GRID 2-HOUR AGENDA -->
    <section class="slide active" data-step="Today's 2-Hour Plan" data-target="110 Min · Double Lesson">
      <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;">
        <div>
          <h1 style="font-size:25px;color:#1e1b4b;">🎒 My School Bag — 2-Hour Plan</h1>
          <p style="font-size:12.5px;font-weight:800;color:#64748b;">Class IV C · Fun Skills 2 · Friday Double Lesson (110 Min)</p>
        </div>
        <span class="fd" style="background:#fef3c7;border:2px solid #f59e0b;color:#78350f;font-weight:800;font-size:13px;padding:4px 12px;border-radius:10px;">👆 Tap any square to jump</span>
      </div>
      <div class="agenda-wrap">
        <div class="hour-box" style="background:#eef2ff;border-color:#a5b4fc;">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span class="fd" style="background:#4f46e5;color:#fff;font-weight:800;font-size:12px;padding:2px 10px;border-radius:999px;">HOUR 1 · 55 MIN</span>
            <span style="font-size:12px;font-weight:900;color:#4338ca;">Review, Grammar &amp; Play</span>
          </div>
          <div class="sq-grid-3x2">{h1_tiles}</div>
        </div>
        <div class="hour-box" style="background:#ecfdf5;border-color:#6ee7b7;">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span class="fd" style="background:#059669;color:#fff;font-weight:800;font-size:12px;padding:2px 10px;border-radius:999px;">HOUR 2 · 55 MIN</span>
            <span style="font-size:12px;font-weight:900;color:#047857;">Act &amp; Practise</span>
          </div>
          <div class="sq-grid-2x2">{h2_tiles}</div>
        </div>
      </div>
      {audio_ribbon('hello', 'Hello Song', '"1, 2, 3, come on! Hello, hello, how are you?"')}
    </section>

    <!-- SLIDE 2: WARM-UP DATE, WEATHER & ROOM SWAP -->
    <section class="slide" data-step="1. Warm-Up: Date, Weather &amp; Greeting" data-target="Hour 1 · 8 min">
      <div style="display:grid;grid-template-columns:1fr 1.6fr;gap:10px;">
        <button onclick="cycleDate()" class="card" style="border-color:#818cf8;padding:8px;">
          <span style="font-size:11px;font-weight:900;color:#6366f1;text-transform:uppercase;">📅 Tap Date</span>
          <span id="date-text" class="fd" style="font-size:21px;font-weight:800;color:#1e1b4b;">Friday, 11 December</span>
        </button>
        <div style="background:#f0f9ff;border:3px solid #bae6fd;border-radius:16px;padding:6px;display:flex;gap:6px;">{weather_btns}</div>
      </div>
      <div class="g2">
        <div id="left-half" class="card" style="background:#fef3c7;border-color:#f59e0b;gap:8px;padding:10px 14px;">
          <div style="display:flex;align-items:center;justify-content:center;gap:12px;width:100%;">
            <span class="fd" style="background:#f59e0b;color:#fff;font-weight:900;font-size:18px;padding:4px 12px;border-radius:999px;">⬅️ A</span>
            {_talk_svg('#d97706', False)}
          </div>
          <div class="fd" style="background:#fff;border:2px solid #f59e0b;border-radius:14px;padding:9px 14px;font-size:20px;font-weight:800;width:100%;"><span style="color:#d97706;">1.</span> "Hello, hello! How are you today?"</div>
          <div class="fd" style="background:#fde68a;border:2px solid #d97706;border-radius:14px;padding:9px 14px;font-size:20px;font-weight:800;width:100%;"><span style="color:#92400e;">3.</span> "Fine also! How's the weather today?"</div>
        </div>
        <div id="right-half" class="card" style="background:#e0f2fe;border-color:#0284c7;gap:8px;padding:10px 14px;">
          <div style="display:flex;align-items:center;justify-content:center;gap:12px;width:100%;">
            {_talk_svg('#0284c7', True)}
            <span class="fd" style="background:#0284c7;color:#fff;font-weight:900;font-size:18px;padding:4px 12px;border-radius:999px;">B ➡️</span>
          </div>
          <div class="fd" style="background:#fff;border:2px solid #0284c7;border-radius:14px;padding:9px 14px;font-size:20px;font-weight:800;width:100%;"><span style="color:#0284c7;">2.</span> "Hi, hello! I'm fine, thanks! How about you?"</div>
          <div class="fd" style="background:#bae6fd;border:2px solid #0284c7;border-radius:14px;padding:9px 14px;font-size:20px;font-weight:800;width:100%;"><span style="color:#0369a1;">4.</span> "The weather today is <u class="w-fill" style="color:#0f172a;">[weather]</u>!"</div>
        </div>
      </div>
      <div style="text-align:center;"><button onclick="swapSides()" class="fd" style="background:#4f46e5;color:#fff;font-weight:800;font-size:17px;padding:7px 22px;border-radius:14px;">🔄 Swap!</button></div>
    </section>

    <!-- SLIDE 3: QUICK VOCABULARY FLIP-CARD FLASH (PICTURE -> TAP -> WORD!) -->
    <section class="slide" data-step="2. Quick Vocab Flash: My School Bag!" data-target="Hour 1 · 3 min">
      <div class="banner" style="background:#fef3c7;border-color:#f59e0b;">
        <div style="display:flex;align-items:center;gap:10px;">
          <span style="font-size:32px;">🎒</span>
          <div>
            <h2 style="font-size:22px;color:#78350f;">Quick Flash: What's in the Bag?</h2>
            <p style="font-size:12.5px;font-weight:800;color:#92400e;">Say the word first → tap the card to flip &amp; check!</p>
          </div>
        </div>
        <div style="display:flex;gap:6px;">
          <button onclick="flipAllVocab(true)" class="fd" style="background:#10b981;color:#fff;font-weight:800;font-size:12.5px;padding:5px 11px;border-radius:9px;">👁️ Flip All</button>
          <button onclick="flipAllVocab(false)" class="fd" style="background:#fff;border:2px solid #f59e0b;color:#78350f;font-weight:800;font-size:12.5px;padding:5px 11px;border-radius:9px;">↺ Reset</button>
        </div>
      </div>
      <div class="v-grid">{vocab_cards}</div>
    </section>

    <!-- SLIDE 4: GRAMMAR FIRST! (a vs. an & 1 vs. 2+ BEFORE CHECKING DRAWINGS!) -->
    <section class="slide" data-step="3. Grammar First: a vs. an &amp; 1 vs. 2+" data-target="Hour 1 · 8 min">
      <div class="g3" style="flex:none;">
        <button id="gt1" class="tab-btn on" onclick="setGTab(1)">1️⃣ a vs. an (1 thing!)</button>
        <button id="gt2" class="tab-btn" onclick="setGTab(2)">2️⃣ 1 Thing vs. 2+ (-s!)</button>
        <button id="gt3" class="tab-btn" onclick="setGTab(3)">3️⃣ Try It: Tap Check!</button>
      </div>
      <div id="gp1" class="g2">
        <div class="card" style="background:#fdf2f8;border-color:#ec4899;">
          <span class="fd" style="background:#db2777;color:#fff;padding:4px 14px;border-radius:999px;font-weight:800;">VOWELS: A · E · I · O · U</span>
          <div class="fd" style="font-size:38px;font-weight:900;color:#db2777;">Use AN!</div>
          <div class="fd" style="background:#fff;border:2px solid #ec4899;border-radius:14px;padding:12px 20px;font-size:24px;font-weight:800;width:100%;">🧼 <u style="color:#db2777;">an</u> <b>e</b>raser<br/>🍎 <u style="color:#db2777;">an</u> <b>a</b>pple</div>
        </div>
        <div class="card" style="background:#ecfdf5;border-color:#10b981;">
          <span class="fd" style="background:#059669;color:#fff;padding:4px 14px;border-radius:999px;font-weight:800;">ALL OTHER LETTERS (B, C, P, R...)</span>
          <div class="fd" style="font-size:38px;font-weight:900;color:#059669;">Use A!</div>
          <div class="fd" style="background:#fff;border:2px solid #10b981;border-radius:14px;padding:12px 20px;font-size:24px;font-weight:800;width:100%;">✏️ <u style="color:#059669;">a</u> <b>p</b>encil · 📏 <u style="color:#059669;">a</u> <b>r</b>uler<br/>📖 <u style="color:#059669;">a</u> <b>b</b>ook · 📓 <u style="color:#059669;">a</u> <b>n</b>otebook</div>
        </div>
      </div>
      <div id="gp2" class="g2" style="display:none;">
        <div class="card" style="background:#ecfdf5;border-color:#10b981;"><span class="fd" style="background:#059669;color:#fff;padding:4px 14px;border-radius:999px;font-weight:800;">☝️ 1 THING (Singular)</span><div style="font-size:60px;">📏</div><div class="fd" style="background:#fff;border:2px solid #10b981;border-radius:14px;padding:10px 18px;font-size:23px;font-weight:800;">This is <u>a</u> ruler.<br/>It's <u>a</u> ruler.</div></div>
        <div class="card" style="background:#f0f9ff;border-color:#0284c7;"><span class="fd" style="background:#0284c7;color:#fff;padding:4px 14px;border-radius:999px;font-weight:800;">🖐️ 2+ THINGS (Plural -s!)</span><div style="font-size:56px;">🖍️🖍️🖍️</div><div class="fd" style="background:#fff;border:2px solid #0284c7;border-radius:14px;padding:10px 18px;font-size:23px;font-weight:800;">These are crayon<u>s</u>.<br/>They're crayon<u>s</u>.</div></div>
      </div>
      <div id="gp3" class="g3" style="display:none;">
        <button class="card" style="border-color:#ec4899;" data-ans="It's an eraser!" data-col="#ec4899" onclick="revQC(this)"><div style="font-size:56px;">🧼</div><div class="fd" style="font-size:17px;color:#64748b;">1 eraser → ?</div><span class="qc fd" style="background:#ec4899;color:#fff;padding:7px 14px;border-radius:12px;font-weight:800;">👆 Tap</span></button>
        <button class="card" style="border-color:#0284c7;" data-ans="They're books!" data-col="#0284c7" onclick="revQC(this)"><div style="font-size:56px;">📚📚</div><div class="fd" style="font-size:17px;color:#64748b;">2 books → ?</div><span class="qc fd" style="background:#0284c7;color:#fff;padding:7px 14px;border-radius:12px;font-weight:800;">👆 Tap</span></button>
        <button class="card" style="border-color:#10b981;" data-ans="It's a pencil!" data-col="#10b981" onclick="revQC(this)"><div style="font-size:56px;">✏️</div><div class="fd" style="font-size:17px;color:#64748b;">1 pencil → ?</div><span class="qc fd" style="background:#10b981;color:#fff;padding:7px 14px;border-radius:12px;font-weight:800;">👆 Tap</span></button>
      </div>
    </section>

    <!-- SLIDE 5: NOW CHECK & LABEL YOUR DAY 1 SCHOOL BAG DRAWING! -->
    <section class="slide" data-step="4. Check &amp; Label YOUR Day 1 Drawing!" data-target="Hour 1 · 8 min">
      <div class="banner" style="background:#eef2ff;border-color:#818cf8;">
        <h2 style="font-size:23px;color:#1e1b4b;">🎨 Now Check &amp; Label YOUR Day 1 Drawing!</h2>
        <div class="pill-box">
          <span>⏱️</span><span id="draw5-disp" class="fd" style="font-weight:800;font-size:17px;width:48px;text-align:center;">05:00</span>
          <button id="draw5-btn" onclick="toggleDraw5()" class="fd" style="background:#f59e0b;color:#fff;font-weight:800;font-size:12px;padding:4px 9px;border-radius:8px;">Start 5m</button>
          <button onclick="resetDraw5()" style="background:#e2e8f0;font-weight:800;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button>
        </div>
      </div>
      <div class="g3" style="flex:none;">
        <div style="background:#fef3c7;border:2.5px solid #f59e0b;border-radius:12px;padding:6px 10px;text-align:center;font-weight:800;font-size:14.5px;color:#78350f;">1️⃣ Open YOUR Day 1 bag drawing</div>
        <div style="background:#e0e7ff;border:2.5px solid #6366f1;border-radius:12px;padding:6px 10px;text-align:center;font-weight:800;font-size:14.5px;color:#312e81;">2️⃣ Label YOUR items: a / an / -s</div>
        <div style="background:#d1fae5;border:2.5px solid #10b981;border-radius:12px;padding:6px 10px;text-align:center;font-weight:800;font-size:14.5px;color:#065f46;">3️⃣ Check your sentence below!</div>
      </div>
      <div class="card" style="flex:1;border-color:#c7d2fe;gap:12px;padding:14px;">
        <div class="fd" style="background:#fffbeb;border:3px solid #f59e0b;border-radius:18px;padding:14px 20px;font-size:26px;font-weight:800;line-height:1.45;">
          "I've got <span id="hl-a" style="display:inline-block;background:#a7f3d0;border:2px solid #10b981;padding:0 10px;border-radius:10px;">a</span> _____,
          <span id="hl-an" style="display:inline-block;background:#fbcfe8;border:2px solid #ec4899;padding:0 10px;border-radius:10px;">an</span> _____,
          and _____<span id="hl-s" style="display:inline-block;background:#bae6fd;border:2px solid #0284c7;padding:0 10px;border-radius:10px;">-s</span> in my school bag."
        </div>
        <div class="g3" style="width:100%;flex:none;">
          <button onclick="pulseHL('hl-a')" class="card" style="background:#d1fae5;border-color:#10b981;padding:9px;"><b class="fd" style="font-size:21px;color:#064e3b;">a</b><span style="font-size:13px;font-weight:800;">a ruler · a pencil · a book</span></button>
          <button onclick="pulseHL('hl-an')" class="card" style="background:#fce7f3;border-color:#ec4899;padding:9px;"><b class="fd" style="font-size:21px;color:#831843;">an</b><span style="font-size:13px;font-weight:800;">an eraser · an apple</span></button>
          <button onclick="pulseHL('hl-s')" class="card" style="background:#e0f2fe;border-color:#0284c7;padding:9px;"><b class="fd" style="font-size:21px;color:#0c4a6e;">-s (2+)</b><span style="font-size:13px;font-weight:800;">two books · three pencils</span></button>
        </div>
      </div>
    </section>
    """
