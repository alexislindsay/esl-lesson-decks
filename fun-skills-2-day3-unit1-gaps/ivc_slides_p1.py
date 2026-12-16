"""HTML Slides 1-5: 55-Min Agenda + Hello MP4, Weather & Pair Hello, Year 4 Rule, 12 Vocab Flip Cards, 1-Min Team Grammar Game."""

from ivc_data import VOCAB_CARDS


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


def build_ivc_slides_p1(hello_mp4_uri: str, fc_uris: dict) -> str:
    tiles = "".join([
        _sq_tile(1, "👋", "1. Weather & Pair Hello", "5m", "#f59e0b"),
        _sq_tile(2, "📖", "2. Class Rule (3 Before Me)", "1m", "#ec4899"),
        _sq_tile(3, "🖥️", "3. 12 Classroom Cards", "7m", "#0284c7"),
        _sq_tile(4, "⏱️", "4. 1-Min Team Game (5 Rds)", "9m", "#4f46e5"),
        _sq_tile(5, "✏️", "5. ABC, Bags & Spelling", "19m", "#10b981"),
        _sq_tile(8, "❓", "6. Q&A Challenge & Bye", "10m", "#e11d48"),
    ])

    sky_btns = "".join(
        f'<button class="wbtn{" on" if w == "sunny" else ""}" data-sky="{w}" onclick="pickSky(this)"><span style="font-size:20px;">{e}</span><span class="fd" style="font-size:11.5px;">{lbl}</span></button>'
        for e, w, lbl in [("☀️", "sunny", "Sunny"), ("⛅", "cloudy", "Cloudy"), ("🌧️", "rainy", "Rainy"), ("💨", "windy", "Windy")]
    )
    temp_btns = "".join(
        f'<button class="tbtn{" on" if t == "cold" else ""}" data-temp="{t}" onclick="pickTemp(this)"><span style="font-size:20px;">{e}</span><span class="fd" style="font-size:11.5px;">{lbl}</span></button>'
        for e, t, lbl in [("❄️", "cold", "Cold"), ("🌤️", "cool", "Cool"), ("🌡️", "warm", "Warm")]
    )

    fc_parts = []
    for idx, (slug, lbl, is_new) in enumerate(VOCAB_CARDS):
        uri = fc_uris[slug]
        bd = "border-color:#6366f1;" if is_new else ""
        if is_new:
            badge = '<span class="fd" style="font-size:10px;font-weight:900;background:#6366f1;color:#fff;padding:1px 7px;border-radius:999px;">✨ NEW</span>'
        elif idx == 7:
            badge = '<span class="fd" style="font-size:10px;font-weight:900;color:#d97706;">👆 Tap</span>'
        else:
            badge = ""
        fc_parts.append(
            f'<button class="flip-card" data-lbl="{lbl}" data-img="{uri}" onclick="openFC(this)"><div class="flip-inner">'
            f'<div class="flip-face" style="{bd}"><img class="fc-img" src="{uri}" alt="{lbl}"/>{badge}</div>'
            f'<div class="flip-face flip-back"><img class="fc-img-sm" src="{uri}" alt="{lbl}"/><span class="fc-lbl fd">{lbl}</span></div>'
            f'</div></button>'
        )
    fc_html = "".join(fc_parts)

    # Slide 5: 1-Minute Team Grammar Game chips (ALL NEW + review items!)
    starters = ["This is", "These are", "It's", "They're"]
    articles = ["a", "an", "— (none)"]
    objects = [
        "computer.", "computers.", "keyboard.", "keyboards.", "mouse.", "bookcase.",
        "cupboards.", "posters.", "eraser.", "erasers.", "ruler.", "rulers.",
        "crayon.", "crayons.", "desk.", "desks.", "chair.", "chairs.",
    ]

    def _chips(slot_idx, vals, compact=False):
        st = ' style="padding:3px 5px;font-size:13px;"' if compact else ""
        return "".join(
            f'<div class="drag-chip fd"{st} draggable="true" data-slot="{slot_idx}" data-val="{v}" ondragstart="dragChip(event,this)" onclick="placeChip(this)">{v}</div>'
            for v in vals
        )

    return f"""
    <!-- SLIDE 1: 55-MIN SQUARE AGENDA + SUPER SIMPLE SONGS HELLO MP4 -->
    <section class="slide active" data-step="Today's 55-Min Plan" data-target="Wed 16 Dec · Notebooks Only!">
      <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-shrink:0;">
        <div>
          <h1 class="fd" style="font-size:24px;color:#1e1b4b;">🎒 Class IV C — Unit 1: Classroom, Listening &amp; Q&amp;A!</h1>
          <p style="font-size:12.5px;font-weight:800;color:#64748b;">Wednesday, 16 December · 55 Minutes · Just Your Notebook &amp; Pencil!</p>
        </div>
        <span class="fd" style="background:#fef3c7;border:2px solid #f59e0b;color:#78350f;font-weight:900;font-size:12.5px;padding:4px 12px;border-radius:10px;">👆 Tap any square</span>
      </div>
      <div class="sq-grid-3x2">{tiles}</div>
      <div id="hello-vid-box" class="vid-box" style="align-items:center;height:96px;flex-shrink:0;">
        <div style="display:flex;flex-direction:column;gap:4px;min-width:215px;">
          <span class="fd" style="color:#fde68a;font-size:15px;font-weight:900;">🎬 Super Simple Songs — Hello!</span>
          <div style="display:flex;gap:6px;">
            <button onclick="playHello()" class="fd" style="background:#10b981;color:#fff;font-weight:900;font-size:13px;padding:5px 12px;border-radius:9px;">▶ Play / Pause</button>
            <button id="hello-exp-btn" onclick="toggleExp('hello-vid-box','hello-exp-btn')" class="fd" style="background:#f59e0b;color:#fff;font-weight:900;font-size:13px;padding:5px 12px;border-radius:9px;">⛶ Bigger</button>
          </div>
        </div>
        <video id="hello-video" class="vid-el" style="height:100%;" controls playsinline preload="metadata" src="{hello_mp4_uri}"></video>
      </div>
    </section>

    <!-- SLIDE 2: DATE, WEATHER COMBOS & PAIR GREETING EXCHANGE -->
    <section class="slide" data-step="1. Weather &amp; PAIR Greeting Exchange" data-target="6 min · Desk Pairs!">
      <div style="display:grid;grid-template-columns:1fr 1.45fr 1.05fr;gap:8px;flex-shrink:0;">
        <button onclick="cycleDate()" class="card" style="border-color:#818cf8;padding:6px 8px;">
          <span style="font-size:10.5px;font-weight:900;color:#6366f1;">📅 TAP DATE</span>
          <span id="date-text" class="fd" style="font-size:18.5px;font-weight:900;color:#1e1b4b;">Wednesday, 16 December</span>
        </button>
        <div style="background:#f0f9ff;border:3px solid #7dd3fc;border-radius:14px;padding:5px;display:flex;gap:5px;">{sky_btns}</div>
        <div style="background:#fff1f2;border:3px solid #fda4af;border-radius:14px;padding:5px;display:flex;gap:5px;">{temp_btns}</div>
      </div>
      <div class="g2">
        <div class="card" style="background:#fef3c7;border-color:#f59e0b;gap:9px;padding:10px 14px;">
          <div style="display:flex;align-items:center;justify-content:center;gap:12px;width:100%;">
            <span class="fd" style="background:#f59e0b;color:#fff;font-weight:900;font-size:17px;padding:4px 14px;border-radius:999px;">👥 Partner A</span>
            {_talk_svg('#d97706', False)}
          </div>
          <div class="fd" style="background:#fff;border:2.5px solid #f59e0b;border-radius:14px;padding:10px 14px;font-size:21px;font-weight:900;width:100%;"><span style="color:#d97706;">1.</span> "Hi! Hello! How are you?"</div>
          <div class="fd" style="background:#fde68a;border:2.5px solid #d97706;border-radius:14px;padding:10px 14px;font-size:21px;font-weight:900;width:100%;"><span style="color:#92400e;">3.</span> "Fine also! How's the weather today?"</div>
        </div>
        <div class="card" style="background:#e0f2fe;border-color:#0284c7;gap:9px;padding:10px 14px;">
          <div style="display:flex;align-items:center;justify-content:center;gap:12px;width:100%;">
            {_talk_svg('#0284c7', True)}
            <span class="fd" style="background:#0284c7;color:#fff;font-weight:900;font-size:17px;padding:4px 14px;border-radius:999px;">Partner B 👥</span>
          </div>
          <div class="fd" style="background:#fff;border:2.5px solid #0284c7;border-radius:14px;padding:10px 14px;font-size:21px;font-weight:900;width:100%;"><span style="color:#0284c7;">2.</span> "Hi! Hello! I'm fine, thanks! How about you?"</div>
          <div class="fd" style="background:#bae6fd;border:2.5px solid #0284c7;border-radius:14px;padding:10px 14px;font-size:21px;font-weight:900;width:100%;"><span style="color:#0369a1;">4.</span> "The weather today is <u class="w-fill" style="color:#0f172a;">sunny and cold</u>!"</div>
        </div>
      </div>
      <div style="display:flex;align-items:center;justify-content:center;gap:12px;flex-shrink:0;">
        <span class="fd" style="font-size:15px;font-weight:900;color:#4338ca;">👥 Turn to your desk partner &amp; practise!</span>
        <div class="pill-box">
          <span>⏱️</span><span id="phello-disp" class="fd" style="font-weight:900;font-size:16px;width:48px;text-align:center;">02:00</span>
          <button id="phello-btn" onclick="togglePHello()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:12px;padding:4px 9px;border-radius:8px;">Start 2m</button>
          <button onclick="resetPHello()" style="background:#e2e8f0;font-weight:900;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button>
        </div>
      </div>
    </section>

    <!-- SLIDE 3: YEAR 4 CLASSROOM RULE — READ FIRST, THEN ASK! ("3 BEFORE ME") -->
    <section class="slide" data-step="2. Class Rule: READ FIRST, THEN ASK!" data-target="1 min · 3 Before Me">
      <div class="banner" style="background:#fdf2f8;border-color:#ec4899;">
        <h2 class="fd" style="font-size:23px;color:#9d174d;">📖 Class IV C Rule: READ FIRST, THEN ASK! ("3 Before Me")</h2>
        <span class="fd" style="background:#db2777;color:#fff;font-weight:900;font-size:13px;padding:4px 12px;border-radius:999px;">Year 4 Super Habit</span>
      </div>
      <div class="g3">
        <div class="card" style="background:#eef2ff;border-color:#4f46e5;gap:10px;">
          <span class="fd" style="background:#4f46e5;color:#fff;font-size:17px;font-weight:900;padding:4px 16px;border-radius:999px;">1. READ</span>
          <div style="font-size:62px;line-height:1;">📖</div>
          <div class="fd" style="font-size:21px;font-weight:900;color:#1e1b4b;">Read the directions &amp;<br/>check Example #1!</div>
        </div>
        <div class="card" style="background:#fef3c7;border-color:#d97706;gap:10px;">
          <span class="fd" style="background:#d97706;color:#fff;font-size:17px;font-weight:900;padding:4px 16px;border-radius:999px;">2. ASK PARTNER</span>
          <div style="font-size:62px;line-height:1;">🤝</div>
          <div class="fd" style="font-size:20px;font-weight:900;color:#78350f;">Ask your desk partner:<br/>"What do we do?"</div>
        </div>
        <div class="card" style="background:#ecfdf5;border-color:#059669;gap:10px;">
          <span class="fd" style="background:#059669;color:#fff;font-size:17px;font-weight:900;padding:4px 16px;border-radius:999px;">3. RAISE HAND</span>
          <div style="font-size:62px;line-height:1;">🪑✋</div>
          <div class="fd" style="font-size:19px;font-weight:900;color:#065f46;">Stay seated &amp; ask:<br/>"Excuse me, I don't understand."</div>
        </div>
      </div>
      <div class="g2" style="flex:none;height:82px;">
        <div class="card" style="flex-direction:row;gap:14px;background:#fef2f2;border-color:#dc2626;color:#b91c1c;"><span style="font-size:38px;">🚫🚶</span><span class="fd" style="font-size:21px;font-weight:900;">NO line at Teacher's desk!</span></div>
        <div class="card" style="flex-direction:row;gap:14px;background:#ecfdf5;border-color:#059669;color:#047857;"><span style="font-size:38px;">✅✋</span><span class="fd" style="font-size:21px;font-weight:900;">Hand up = Teacher comes to YOU!</span></div>
      </div>
    </section>

    <!-- SLIDE 4: 12 CLASSROOM FLASHCARDS (7 NEW + 5 REVIEW + "NEXT TO"!) -->
    <section class="slide" data-step="3. Classroom Flashcards (7 NEW + 5 Review)" data-target="8 min · Repeat &amp; Flip!">
      <div class="banner" style="background:#e0f2fe;border-color:#0284c7;padding:5px 12px;">
        <div>
          <h2 class="fd" style="font-size:20px;color:#0c4a6e;">🖥️ Classroom Flashcards — 7 NEW Unit 1 Words!</h2>
          <p style="font-size:11.5px;font-weight:800;color:#0369a1;">Say the word aloud → tap card to 3D-flip &amp; check!</p>
        </div>
        <div style="display:flex;gap:6px;">
          <button onclick="flipAll(true)" class="fd" style="background:#10b981;color:#fff;font-weight:900;font-size:12px;padding:5px 11px;border-radius:9px;">👁️ Flip All</button>
          <button onclick="flipAll(false)" class="fd" style="background:#fff;border:2px solid #0284c7;color:#0c4a6e;font-weight:900;font-size:12px;padding:5px 11px;border-radius:9px;">↺ Reset</button>
        </div>
      </div>
      <div class="v-grid">{fc_html}</div>
      <div class="banner" style="background:#ecfdf5;border-color:#10b981;padding:4px 12px;justify-content:center;">
        <span class="fd" style="font-size:15px;font-weight:900;color:#065f46;">✨ Prepositions: <u>IN</u> (inside) · <u>ON</u> (on top) · <span style="background:#fbbf24;color:#0f172a;padding:1px 8px;border-radius:7px;">NEW: NEXT TO</span> (beside! → "Put your pen NEXT TO your book!")</span>
      </div>
    </section>

    <!-- SLIDE 5: 1-MINUTE TEAM GRAMMAR GAME (2 TEAMS · 5 ROUNDS · DRAG OR TAP!) -->
    <section class="slide" data-step="4. 1-Minute Team Grammar Game! (5 Rounds)" data-target="10 min · 1:00 per Round!">
      <div class="banner" style="background:#eef2ff;border-color:#6366f1;padding:5px 10px;flex-wrap:wrap;">
        <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
          <button id="t1-btn" onclick="setTeam(1)" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:14px;padding:5px 10px;border-radius:10px;">🔵 Team 1: <span id="t1-sc">0</span></button>
          <button id="t2-btn" onclick="setTeam(2)" class="fd" style="background:#fef3c7;color:#78350f;border:2px solid #f59e0b;font-weight:900;font-size:14px;padding:5px 10px;border-radius:10px;">🟡 Team 2: <span id="t2-sc">0</span></button>
          <button id="rd-btn" onclick="nextRound()" class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:13px;padding:5px 10px;border-radius:10px;">🏁 Round <span id="rd-num">1</span> / 5</button>
          <div class="pill-box">
            <span>⏱️</span><span id="g1m-disp" class="fd" style="font-weight:900;font-size:17px;width:46px;text-align:center;color:#e11d48;">01:00</span>
            <button id="g1m-btn" onclick="toggleG1m()" class="fd" style="background:#e11d48;color:#fff;font-weight:900;font-size:12px;padding:4px 8px;border-radius:8px;">Start 1m</button>
            <button onclick="resetG1m()" style="background:#e2e8f0;font-weight:900;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button>
          </div>
        </div>
        <div style="display:flex;align-items:center;gap:10px;">
          <div id="ws-pics" style="display:flex;align-items:center;gap:5px;height:48px;"></div>
          <div id="ws-q" class="fd" style="font-size:17.5px;font-weight:900;color:#4f46e5;">❓ "What's this?"</div>
          <span id="ws-fb" class="fd" style="font-weight:900;font-size:13.5px;color:#059669;"></span>
          <button onclick="nextBQ()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:12.5px;padding:5px 10px;border-radius:9px;">Skip ▶</button>
        </div>
      </div>

      <div class="drop-row">
        <div id="slot-0" class="drop-slot" ondragover="allowDrop(event,this)" ondragleave="leaveDrop(this)" ondrop="dropChip(event,0)" onclick="clearSlot(0)">
          <span style="font-size:11px;font-weight:900;color:#6366f1;">1. STARTER</span>
          <span id="slot-txt-0" class="fd" style="font-size:20px;font-weight:900;">Drop / Tap</span>
        </div>
        <div id="slot-1" class="drop-slot" ondragover="allowDrop(event,this)" ondragleave="leaveDrop(this)" ondrop="dropChip(event,1)" onclick="clearSlot(1)">
          <span style="font-size:11px;font-weight:900;color:#ec4899;">2. a / an / ∅</span>
          <span id="slot-txt-1" class="fd" style="font-size:20px;font-weight:900;">Drop / Tap</span>
        </div>
        <div id="slot-2" class="drop-slot" ondragover="allowDrop(event,this)" ondragleave="leaveDrop(this)" ondrop="dropChip(event,2)" onclick="clearSlot(2)">
          <span style="font-size:11px;font-weight:900;color:#059669;">3. OBJECT</span>
          <span id="slot-txt-2" class="fd" style="font-size:20px;font-weight:900;">Drop / Tap</span>
        </div>
      </div>

      <div class="bank-row">
        <div class="bank-col" style="border-color:#818cf8;"><div style="font-size:11px;font-weight:900;color:#4f46e5;text-align:center;">STARTERS</div>{_chips(0, starters)}</div>
        <div class="bank-col" style="border-color:#f472b6;"><div style="font-size:11px;font-weight:900;color:#db2777;text-align:center;">ARTICLES</div>{_chips(1, articles)}</div>
        <div class="bank-col" style="border-color:#34d399;"><div style="font-size:11px;font-weight:900;color:#059669;text-align:center;">OBJECTS (NEW + Review, 1 vs 2+)</div><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4px;">{_chips(2, objects, True)}</div></div>
      </div>
    </section>
    """
