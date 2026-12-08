"""Slides 1-5: Plan, Welcome, NEW Classroom Commands (TPR), Pass the Elf, & Colour Touch."""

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

COMMANDS = [
    ("🧍", "Stand up!", "#d1fae5", "#10b981", "#064e3b"),
    ("🪑", "Sit down!", "#e0f2fe", "#0ea5e9", "#0c4a6e"),
    ("👂", "Listen!", "#fef3c7", "#f59e0b", "#78350f"),
    ("👀", "Look!", "#fce7f3", "#ec4899", "#831843"),
    ("🤫", "Quiet!", "#f3e8ff", "#a855f7", "#581c87"),
    ("✋", "Hands up!", "#ffedd5", "#f97316", "#7c2d12"),
    ("📖", "Open your book!", "#e0e7ff", "#6366f1", "#1e1b4b"),
    ("✏️", "Draw &amp; Write!", "#fee2e2", "#ef4444", "#7f1d1d"),
]


def audio_bar(slot: str, label: str, cue: str) -> str:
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


def build_slides_part1() -> str:
    plan_tiles = [
        (1, "👋", "1. Hello &amp; Rules", "7m", "#fef3c7", "#f59e0b", "#78350f"),
        (3, "🧝", "2. Pass the Elf", "7m", "#d1fae5", "#10b981", "#064e3b"),
        (4, "🍎", "3. Colours &amp; Fruits", "6m", "#fce7f3", "#ec4899", "#831843"),
        (5, "🎒", "4. School Bag &amp; Game", "9m", "#e0f2fe", "#0ea5e9", "#0c4a6e"),
        (7, "✏️", "5. 1. DRAW! &amp; Write", "15m", "#f3e8ff", "#a855f7", "#581c87"),
        (8, "🧍👋", "6. Stand Up &amp; Bye", "11m", "#ffedd5", "#f97316", "#7c2d12"),
    ]
    plan_html = "".join(
        f'<button onclick="goToSlide({i})" class="plan-card" style="background:{bg};border-color:{bd};color:{fg};">'
        f'<div style="font-size:34px;line-height:1;">{ico}</div>'
        f'<div class="f-disp" style="font-weight:800;font-size:15px;margin-top:4px;">{title}</div>'
        f'<span class="plan-badge" style="background:{bd};color:#fff;">{mins}</span></button>'
        for i, ico, title, mins, bg, bd, fg in plan_tiles
    )

    weather_btns = "".join(
        f'<button onclick="selectWeather(this)" class="weather-btn"><span style="font-size:34px;">{e}</span>'
        f'<span class="f-disp" style="font-weight:800;font-size:14px;color:#1e293b;">{w}</span></button>'
        for e, w in [("☀️", "Sunny"), ("⛅", "Cloudy"), ("🌧️", "Rainy"), ("💨", "Windy"), ("❄️", "Cold")]
    )

    cmd_cards = "".join(
        f'<button onclick="highlightCmd(this)" class="cmd-card" style="background:{bg};border-color:{bd};color:{fg};">'
        f'<span class="cmd-ico">{ico}</span><span class="f-disp cmd-lbl">{lbl}</span></button>'
        for ico, lbl, bg, bd, fg in COMMANDS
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
      {audio_bar('hello', 'Hello Song', '"1, 2, 3, come on! Hello, hello, how are you?"')}
    </section>

    <!-- SLIDE 2: WELCOME & ROUTINE -->
    <section class="slide" data-step="Step 1: Welcome &amp; Routine" data-target="4 min · 55→51 min left">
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

    <!-- SLIDE 3: CLASSROOM COMMANDS (NEW! DAY 1 TPR INTRO) -->
    <section class="slide" data-step="Step 1B: Classroom Commands!" data-target="3 min · 51→48 min left">
      <div class="banner" style="background:#e0e7ff;border-color:#6366f1;">
        <div style="display:flex;align-items:center;gap:10px;">
          <span style="font-size:32px;">🚦</span>
          <div>
            <h2 style="font-size:24px;color:#1e1b4b;">Classroom Commands!</h2>
            <p style="font-size:13px;font-weight:800;color:#4338ca;">Listen, look &amp; DO the action together!</p>
          </div>
        </div>
        <button onclick="randomCommand()" class="f-disp" style="background:#4f46e5;color:#fff;font-weight:800;font-size:14px;padding:8px 14px;border-radius:12px;box-shadow:0 3px 8px rgba(79,70,229,.3);">
          🎲 Quick Action!
        </button>
      </div>
      <div class="grid-4">{cmd_cards}</div>
    </section>

    <!-- SLIDE 4: PASS THE ELF! -->
    <section class="slide" data-step="Step 2: Pass the Elf!" data-target="7 min · 48→41 min left">
      <div class="banner" style="background:#d1fae5;border-color:#10b981;">
        <div style="display:flex;align-items:center;gap:10px;"><span style="font-size:34px;">🧝</span><h2 style="font-size:26px;color:#064e3b;">Pass the Elf! Names &amp; Spelling</h2></div>
        <span class="f-disp" style="background:#059669;color:#fff;font-weight:800;font-size:14px;padding:4px 12px;border-radius:10px;">7 min</span>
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

    <!-- SLIDE 5: COLOUR TOUCH + FELT FRUIT PASS! (18-20 STUDENTS) -->
    <section class="slide" data-step="Step 3: Colour Touch &amp; Felt Fruits!" data-target="6 min · 41→35 min left">
      <div id="colour-spotlight" class="spotlight">
        <div id="colour-spotlight-prompt" class="f-disp" style="font-size:40px;font-weight:800;">👆 Tap a Colour or Fruit!</div>
        <div id="colour-spotlight-sub" style="font-size:17px;font-weight:800;color:#64748b;margin-top:4px;">Round 1: Touch the Colour! · Round 2: Pass 3–4 Felt Fruits!</div>
      </div>
      <div class="col-row">{col_btns}</div>
      <div style="background:#fef3c7;border:2.5px solid #f59e0b;border-radius:16px;padding:8px 10px;">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px;flex-wrap:wrap;">
          <span style="font-size:12px;font-weight:900;text-transform:uppercase;color:#92400e;">🍓 Pass 3–4 Felt Fruits (Music Stops → Hold Up &amp; Say Colour + Fruit!)</span>
          <button onclick="toggleHouseBeat()" class="beat-btn house-beat-btn" style="background:#f59e0b;color:#fff;">🥁 Play / Stop Beat</button>
        </div>
        <div class="grid-3" style="flex:none;">
          <button onclick="selectCategory('🍎 COLOUR + FRUIT!','#fee2e2','#991b1b','Hold it up! &quot;A RED apple! / A YELLOW banana!&quot;')" class="f-disp" style="background:#fff;border:2px solid #ef4444;border-radius:12px;padding:7px;font-weight:800;font-size:15px;color:#991b1b;">🍎 Felt Fruit Pass!</button>
          <button onclick="selectCategory('🎨 TOUCH A COLOUR!','#fef3c7','#92400e','Tap any colour above → Touch it at your desk!')" class="f-disp" style="background:#fff;border:2px solid #f59e0b;border-radius:12px;padding:7px;font-weight:800;font-size:15px;color:#78350f;">🎨 Colour Touch</button>
          <button onclick="selectCategory('🐾 BONUS: ANIMALS!','#d1fae5','#065f46','Catch the Elf &amp; name an animal!')" class="f-disp" style="background:#fff;border:2px solid #10b981;border-radius:12px;padding:7px;font-weight:800;font-size:15px;color:#064e3b;">🐾 Bonus: Animals</button>
        </div>
      </div>
    </section>
    """
