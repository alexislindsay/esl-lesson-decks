"""All 8 slides for Class IV C · Fun Skills 2 · Day 1: My School Bag."""

BAG_ITEMS = [
    ("📖", "book"),
    ("🖊️", "pen"),
    ("✏️", "pencil"),
    ("🧼", "rubber / eraser"),
    ("📏", "ruler"),
    ("🖍️", "crayon"),
    ("📓", "notebook"),
    ("👝", "pencil case"),
    ("🎒", "bag"),
]

CLASSROOM_SVG = """
<svg viewBox="0 0 280 86" style="height:68px;width:auto;border-radius:12px;background:#fffbeb;border:2px solid #fcd34d;flex-shrink:0;" aria-label="Cartoon animals in classroom">
  <rect width="280" height="86" fill="#fef3c7"/>
  <rect x="65" y="8" width="150" height="44" rx="5" fill="#1e5631" stroke="#b45309" stroke-width="4"/>
  <text x="140" y="36" text-anchor="middle" fill="#fff" font-family="Trebuchet MS,sans-serif" font-size="18" font-weight="700">HELLO!</text>
  <rect y="68" width="280" height="18" fill="#fde68a"/>
  <g transform="translate(36,46)">
    <circle cx="-11" cy="-13" r="6" fill="#92400e"/><circle cx="11" cy="-13" r="6" fill="#92400e"/>
    <circle r="15" fill="#b45309"/><ellipse cy="4" rx="7" ry="5" fill="#fde68a"/>
    <circle cx="-5" cy="-3" r="2.2" fill="#1e293b"/><circle cx="5" cy="-3" r="2.2" fill="#1e293b"/>
    <rect x="-11" y="14" width="22" height="16" rx="6" fill="#3b82f6"/>
  </g>
  <g transform="translate(244,46)">
    <polygon points="-14,-6 -11,-20 -2,-11" fill="#ea580c"/><polygon points="14,-6 11,-20 2,-11" fill="#ea580c"/>
    <circle r="15" fill="#f97316"/><path d="M-14 3 Q0 17 14 3 Q0 9 -14 3 Z" fill="#fff7ed"/>
    <circle cx="-5" cy="-3" r="2.2" fill="#1e293b"/><circle cx="5" cy="-3" r="2.2" fill="#1e293b"/>
    <rect x="-11" y="14" width="22" height="16" rx="6" fill="#10b981"/>
  </g>
</svg>
"""


def _audio_bar(slot: str, label: str, cue: str) -> str:
    return f"""
    <div class="audio-bar">
      <div style="display:flex;align-items:center;gap:8px;min-width:0;">
        <span class="beat-icon" style="font-size:22px;">🎧</span>
        <span style="font-size:13px;font-weight:800;color:#fde68a;">{cue}</span>
      </div>
      <div class="audio-controls">
        <button id="play-{slot}" class="audio-btn" onclick="toggleSong('{slot}')">▶ Play {label}</button>
        <button class="audio-restart" onclick="restartSong('{slot}')" title="Restart">↺</button>
        <div class="scrub-wrap">
          <div class="scrub-bar" onclick="seekSong(event,'{slot}')"><div id="fill-{slot}" class="scrub-fill"></div></div>
          <span id="time-{slot}" class="audio-time">0:00</span>
        </div>
        <button onclick="toggleHouseBeat()" class="beat-btn house-beat-btn" title="Optional 122 BPM Beat">🥁 Beat</button>
      </div>
    </div>"""


def build_slides_html(draw_gif_uri: str) -> str:
    plan_tiles = [
        (1, "👋", "1. Hello &amp; Date", "5m", "#fef3c7", "#f59e0b", "#78350f"),
        (2, "🧝", "2. Pass the Elf", "8m", "#d1fae5", "#10b981", "#064e3b"),
        (3, "🎨", "3. Colour Touch", "7m", "#fce7f3", "#ec4899", "#831843"),
        (4, "🎒", "4. Bag Brainstorm", "6m", "#e0f2fe", "#0ea5e9", "#0c4a6e"),
        (5, "✏️", "5. 1. DRAW! &amp; Write", "16m", "#f3e8ff", "#a855f7", "#581c87"),
        (6, "🧍👋", "6. Stand Up &amp; Bye", "13m", "#ffedd5", "#f97316", "#7c2d12"),
    ]
    plan_html = "".join(
        f'<button onclick="goToSlide({i})" class="plan-card" style="background:{bg};border-color:{bd};color:{fg};">'
        f'<div style="font-size:34px;line-height:1;">{ico}</div>'
        f'<div class="f-disp" style="font-weight:800;font-size:15px;margin-top:4px;">{title}</div>'
        f'<span class="plan-badge" style="background:{bd};color:#fff;">{mins}</span></button>'
        for i, ico, title, mins, bg, bd, fg in plan_tiles
    )

    flip_cards_html = "".join(
        f'<button class="flip-card" onclick="flipBagCard(this)" aria-label="Flip card {word}">'
        f'<div class="flip-inner">'
        f'<div class="flip-face flip-front"><span class="tap-dot">?</span><span class="front-ico">{ico}</span></div>'
        f'<div class="flip-face flip-back"><span class="back-chk">✅</span><span class="back-ico">{ico}</span><span class="back-word">{word}</span></div>'
        f'</div></button>'
        for ico, word in BAG_ITEMS
    )

    weather_btns = "".join(
        f'<button onclick="selectWeather(this)" class="weather-btn"><span style="font-size:34px;">{e}</span>'
        f'<span class="f-disp" style="font-weight:800;font-size:14px;color:#1e293b;">{w}</span></button>'
        for e, w in [("☀️", "Sunny"), ("⛅", "Cloudy"), ("🌧️", "Rainy"), ("💨", "Windy"), ("❄️", "Cold")]
    )

    col_btns = "".join(
        f'<button onclick="selectColour(\'{n.upper()}\',\'{bg}\',\'{fg}\')" class="col-btn" style="background:{bg};color:{fg};">{n}</button>'
        for n, bg, fg in [
            ("Blue", "#3b82f6", "#fff"), ("Green", "#22c55e", "#fff"), ("Orange", "#f97316", "#fff"),
            ("Pink", "#ec4899", "#fff"), ("Purple", "#a855f7", "#fff"), ("Red", "#ef4444", "#fff"), ("Yellow", "#facc15", "#1e293b"),
        ]
    )

    return f"""
    <!-- SLIDE 1: TODAY'S ENGLISH PLAN -->
    <section class="slide active" data-step="Today's English Plan" data-target="Wed 9 Dec · 55 min">
      <div style="text-align:center;">
        <h1 style="font-size:28px;color:#312e81;">🎒 Today's English Plan</h1>
        <p style="font-size:13px;font-weight:700;color:#64748b;">Class IV C · Fun Skills 2 · Wednesday, 9 December · 55 Minutes</p>
      </div>
      <div class="grid-3">{plan_html}</div>
      {_audio_bar('hello', 'Hello Song', '"1, 2, 3, come on! Hello, hello, how are you?"')}
    </section>

    <!-- SLIDE 2: WELCOME & ROUTINE -->
    <section class="slide" data-step="Step 1: Welcome &amp; Routine" data-target="5 min · 55→50 min left">
      <div class="banner" style="background:#fef3c7;border-color:#f59e0b;">
        <div>
          <h2 style="font-size:28px;color:#78350f;">Welcome, Class IV C! 👋</h2>
          <p style="font-size:15px;font-weight:800;color:#92400e;">Hello! How are you today?</p>
        </div>
        {CLASSROOM_SVG}
      </div>
      <div style="background:#fff;border:3px solid #a5b4fc;border-radius:18px;padding:12px 18px;text-align:center;">
        <div style="font-size:12px;font-weight:900;text-transform:uppercase;color:#6366f1;letter-spacing:.8px;">📅 Today's Date</div>
        <div class="f-disp" style="font-size:32px;font-weight:800;color:#1e1b4b;">Wednesday, 9 December</div>
      </div>
      <div style="flex:1;background:#f0f9ff;border:3px solid #bae6fd;border-radius:18px;padding:12px;display:flex;flex-direction:column;justify-content:center;gap:8px;">
        <div class="f-disp" style="text-align:center;font-weight:800;font-size:19px;color:#0c4a6e;">🌤️ Tap Today's Weather:</div>
        <div class="grid-5">{weather_btns}</div>
      </div>
    </section>

    <!-- SLIDE 3: PASS THE ELF! -->
    <section class="slide" data-step="Step 2: Pass the Elf!" data-target="8 min · 50→42 min left">
      <div class="banner" style="background:#d1fae5;border-color:#10b981;">
        <div style="display:flex;align-items:center;gap:10px;"><span style="font-size:34px;">🧝</span><h2 style="font-size:26px;color:#064e3b;">Pass the Elf! Names &amp; Spelling</h2></div>
        <span class="f-disp" style="background:#059669;color:#fff;font-weight:800;font-size:14px;padding:4px 12px;border-radius:10px;">8 min</span>
      </div>
      <div class="grid-3">
        <div style="background:#fff;border:4px solid #6ee7b7;border-radius:22px;padding:14px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:8px;">
          <span class="f-disp" style="background:#10b981;color:#fff;font-weight:800;font-size:13px;padding:2px 12px;border-radius:999px;">Step 1</span>
          <div style="font-size:56px;">🧍</div>
          <h3 style="font-size:22px;">Stand at your desk</h3>
        </div>
        <div style="background:#fff;border:4px solid #fcd34d;border-radius:22px;padding:14px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:8px;">
          <span class="f-disp" style="background:#f59e0b;color:#fff;font-weight:800;font-size:13px;padding:2px 12px;border-radius:999px;">Step 2 · Round 1</span>
          <div style="font-size:56px;">🧝</div>
          <div class="f-disp" style="background:#fef3c7;border:2px solid #f59e0b;border-radius:12px;padding:6px 12px;font-weight:800;font-size:21px;color:#78350f;">"Hello, I'm ___!"</div>
        </div>
        <div style="background:#fff;border:4px solid #a5b4fc;border-radius:22px;padding:14px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:8px;">
          <span class="f-disp" style="background:#6366f1;color:#fff;font-weight:800;font-size:13px;padding:2px 12px;border-radius:999px;">Step 3 · Round 2</span>
          <div style="font-size:54px;">🔤</div>
          <div class="f-disp" style="background:#e0e7ff;border:2px solid #818cf8;border-radius:12px;padding:6px 10px;font-weight:800;font-size:17px;color:#1e1b4b;">"How do you spell your name?"</div>
          <div class="f-disp" style="font-weight:800;font-size:17px;color:#4f46e5;letter-spacing:3px;">A - L - E - X</div>
        </div>
      </div>
    </section>

    <!-- SLIDE 4: COLOUR TOUCH + ELF CATEGORIES -->
    <section class="slide" data-step="Step 3: Colour Touch &amp; Categories" data-target="7 min · 42→35 min left">
      <div id="colour-spotlight" class="spotlight">
        <div id="colour-spotlight-prompt" class="f-disp" style="font-size:42px;font-weight:800;">👆 Tap a Colour!</div>
        <div id="colour-spotlight-sub" style="font-size:18px;font-weight:800;color:#64748b;margin-top:4px;">Touch Something [Colour]!</div>
      </div>
      <div class="col-row">{col_btns}</div>
      <div style="background:#f1f5f9;border:2px solid #cbd5e1;border-radius:16px;padding:8px;">
        <div style="text-align:center;font-size:11px;font-weight:900;text-transform:uppercase;color:#64748b;margin-bottom:6px;">🧝 Elf Toss Category Switcher (Tap to Switch)</div>
        <div class="grid-3" style="flex:none;">
          <button onclick="selectCategory('🎨 COLOURS','#fef3c7','#92400e')" class="f-disp" style="background:#fef3c7;border:2px solid #f59e0b;border-radius:12px;padding:8px;font-weight:800;font-size:16px;color:#78350f;">🎨 Colours</button>
          <button onclick="selectCategory('🎒 SCHOOL OBJECTS','#e0f2fe','#075985')" class="f-disp" style="background:#e0f2fe;border:2px solid #38bdf8;border-radius:12px;padding:8px;font-weight:800;font-size:16px;color:#0c4a6e;">🎒 School Objects</button>
          <button onclick="selectCategory('🚌 TRANSPORT','#d1fae5','#065f46')" class="f-disp" style="background:#d1fae5;border:2px solid #34d399;border-radius:12px;padding:8px;font-weight:800;font-size:16px;color:#064e3b;">🚌 Transport</button>
        </div>
      </div>
    </section>

    <!-- SLIDE 5: 30-SECOND BAG BRAINSTORM (3D FLIP-OVER PICTURE CARDS!) -->
    <section class="slide" data-step="Step 4: 30-Second Bag Brainstorm" data-target="6 min · 35→29 min left">
      <div class="banner" style="background:#e0f2fe;border-color:#38bdf8;">
        <div style="display:flex;align-items:center;gap:10px;">
          <span style="font-size:34px;">🎒</span>
          <div>
            <h2 style="font-size:24px;color:#0c4a6e;">30-Second Bag Brainstorm</h2>
            <p style="font-size:13px;font-weight:800;color:#0369a1;">Students say it → Tap card to flip &amp; reveal the word!</p>
          </div>
        </div>
        <div style="display:flex;align-items:center;gap:6px;background:#fff;padding:6px 10px;border-radius:12px;border:2px solid #7dd3fc;">
          <span style="font-size:18px;">⏱️</span>
          <span id="brainstorm-display" class="f-disp" style="font-size:22px;font-weight:800;color:#0c4a6e;width:52px;text-align:center;font-variant-numeric:tabular-nums;">0:30</span>
          <button id="brainstorm-btn" onclick="toggleBrainstormTimer()" class="f-disp" style="background:#0284c7;color:#fff;font-weight:800;font-size:13px;padding:5px 10px;border-radius:8px;">Start</button>
          <button onclick="resetBrainstormTimer()" style="background:#e2e8f0;color:#334155;font-weight:800;font-size:13px;padding:5px 8px;border-radius:8px;" title="Reset 30s">↺</button>
          <button onclick="resetAllBagCards()" class="f-disp" style="background:#f1f5f9;color:#0f172a;border:1.5px solid #cbd5e1;font-weight:800;font-size:12px;padding:5px 8px;border-radius:8px;" title="Flip all cards back to pictures">🔄 Cards</button>
        </div>
      </div>
      <div class="flip-grid">{flip_cards_html}</div>
    </section>

    <!-- SLIDE 6: 1. DRAW! MY SCHOOL BAG (EMBEDDED BROWN-HAND ANIMATED GIF!) -->
    <section class="slide" data-step="Step 5: 1. DRAW! My School Bag" data-target="16 min · 29→13 min left">
      <div class="notebook">
        <div style="display:flex;align-items:center;justify-content:space-between;">
          <div style="display:flex;align-items:center;gap:12px;">
            <span class="f-disp" style="background:#7c3aed;color:#fff;font-weight:800;font-size:22px;padding:5px 18px;border-radius:999px;">1. DRAW! ✏️</span>
            <h2 style="font-size:26px;color:#3b0764;">My School Bag</h2>
          </div>
          <span class="f-disp" style="background:#f3e8ff;color:#6b21a8;font-weight:800;font-size:13px;padding:4px 12px;border-radius:10px;border:1.5px solid #d8b4fe;">16 min</span>
        </div>
        <div class="draw-layout">
          <div class="gif-frame">
            <img src="{draw_gif_uri}" alt="Animated hand drawing a school bag, notebook, eraser, and three pencils"/>
          </div>
          <div class="frame-box">
            <div style="font-size:12px;font-weight:900;text-transform:uppercase;color:#b45309;letter-spacing:.6px;">✍️ Write Under Your Drawing:</div>
            <div class="f-disp" style="font-size:26px;font-weight:800;line-height:1.35;color:#1e293b;">
              "I've got <span style="background:#a7f3d0;color:#064e3b;padding:1px 8px;border-radius:8px;">a</span> ____,
              <span style="background:#fbcfe8;color:#831843;padding:1px 8px;border-radius:8px;">an</span> ____
              and ____ in my school bag."
            </div>
          </div>
        </div>
        <div style="display:flex;justify-content:center;gap:12px;">
          <span class="f-disp" style="background:#7c3aed;color:#fff;font-weight:800;font-size:14px;padding:6px 14px;border-radius:12px;">1. 🎨 Draw &amp; label your bag</span>
          <span class="f-disp" style="background:#4f46e5;color:#fff;font-weight:800;font-size:14px;padding:6px 14px;border-radius:12px;">2. ✍️ Write your sentence</span>
        </div>
      </div>
    </section>

    <!-- SLIDE 7: STAND UP IF IT'S TRUE! -->
    <section class="slide" data-step="Step 6: Stand Up If It's True!" data-target="8 min · 13→5 min left">
      <div class="grid-2">
        <div style="background:#10b981;color:#fff;border:3px solid #047857;border-radius:16px;padding:8px 12px;display:flex;align-items:center;justify-content:center;gap:8px;">
          <span style="font-size:24px;">✅</span><span class="f-disp" style="font-weight:800;font-size:17px;">In your drawing? → 🧍 STAND UP!</span>
        </div>
        <div style="background:#f43f5e;color:#fff;border:3px solid #be123c;border-radius:16px;padding:8px 12px;display:flex;align-items:center;justify-content:center;gap:8px;">
          <span style="font-size:24px;">❌</span><span class="f-disp" style="font-weight:800;font-size:17px;">Not in your drawing? → 🪑 SIT DOWN!</span>
        </div>
      </div>
      <div id="true-flashcard" class="true-card">
        <div style="font-size:12px;font-weight:900;text-transform:uppercase;color:#94a3b8;">Card <span id="fc-counter">1 / 7</span></div>
        <div id="fc-emoji" style="font-size:66px;transition:transform .15s;">📏</div>
        <div id="fc-sentence" class="f-disp" style="font-size:32px;font-weight:800;color:#1e293b;max-width:680px;">
          "I've got a <span style="color:#ea580c;text-decoration:underline;text-decoration-thickness:4px;">ruler</span> in my school bag!"
        </div>
        <button onclick="nextFlashcard()" class="f-disp" style="margin-top:6px;background:#f97316;color:#fff;font-weight:800;font-size:19px;padding:10px 28px;border-radius:16px;box-shadow:0 4px 10px rgba(249,115,22,.3);">Next Statement ▶</button>
      </div>
    </section>

    <!-- SLIDE 8: GOODBYE & PACK UP! -->
    <section class="slide" data-step="Step 7: Goodbye &amp; Pack Up!" data-target="5 min · 5→0 min left">
      <h2 style="text-align:center;font-size:32px;color:#312e81;">👋 Goodbye &amp; Pack Up!</h2>
      <div style="flex:1;background:#fff;border:4px solid #818cf8;border-radius:24px;padding:14px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:8px;">
        <div class="f-disp" style="background:#fbbf24;color:#0f172a;font-weight:800;font-size:20px;padding:5px 20px;border-radius:999px;">🥁 "1, 2, 3, let's go!"</div>
        <div class="f-disp" style="font-size:34px;font-weight:800;color:#1e1b4b;line-height:1.25;">"Goodbye, goodbye,<br/>hope to see you next time!" 👋</div>
      </div>
      {_audio_bar('goodbye', 'Goodbye Song', 'Goodbye Chant Song')}
      <div class="grid-2">
        <div class="f-disp" style="background:#10b981;color:#fff;border-radius:16px;padding:10px;text-align:center;font-weight:800;font-size:21px;">🧹 Tidy Up!</div>
        <div class="f-disp" style="background:#0ea5e9;color:#fff;border-radius:16px;padding:10px;text-align:center;font-weight:800;font-size:21px;">📖 Bring Your Book on Friday!</div>
      </div>
    </section>
    """
