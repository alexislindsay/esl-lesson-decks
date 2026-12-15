"""HTML Slides 1-6: Square Agenda + Hello MP4, Date/Combo Weather/Shouting Heads, Classroom Rule, Bobbie Ex 1-4, 18-Word Spelling Detective."""

from fs1_pptx_helpers import SPELLING_GROUPS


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


def build_fs1_slides_p1(hello_mp4_uri: str, ak_ex1_uri: str, ex3_tiles_uri: str, bob_wav_uri: str) -> str:
    h1_tiles = "".join([
        _sq_tile(1, "👋", "1. Weather & Hello", "8m", "#f59e0b"),
        _sq_tile(2, "👀", "2. Class Rule", "2m", "#ec4899"),
        _sq_tile(3, "🎨", "3. Bobbie P.1", "10m", "#0ea5e9"),
        _sq_tile(4, "🍇", "4. Bobbie P.2", "8m", "#10b981"),
        _sq_tile(5, "🔍", "5. 18-Word Bank", "14m", "#db2777"),
        _sq_tile(6, "🔤", "6. ABC Phonics", "8m", "#4f46e5"),
    ])
    h2_tiles = "".join([
        _sq_tile(7, "🎒", "7. School Cards", "8m", "#0284c7"),
        _sq_tile(8, "🧩", "8. 30-Word Game", "12m", "#ec4899"),
        _sq_tile(9, "🎧", "9. Track 2 Listen", "13m", "#10b981"),
        _sq_tile(11, "🎬", "10. Greeting Video", "8m", "#f59e0b"),
        _sq_tile(12, "🎭", "11. 10 Pairs Show!", "14m", "#4f46e5"),
        _sq_tile(13, "👋", "12. Goodbye Song", "5m", "#e11d48"),
    ])

    sky_btns = "".join(
        f'<button class="wbtn{" on" if w == "sunny" else ""}" data-sky="{w}" onclick="pickSky(this)"><span style="font-size:21px;">{e}</span><span class="fd" style="font-size:12px;">{lbl}</span></button>'
        for e, w, lbl in [("☀️", "sunny", "Sunny"), ("⛅", "cloudy", "Cloudy"), ("🌧️", "rainy", "Rainy"), ("💨", "windy", "Windy")]
    )
    temp_btns = "".join(
        f'<button class="tbtn{" on" if t == "cold" else ""}" data-temp="{t}" onclick="pickTemp(this)"><span style="font-size:21px;">{e}</span><span class="fd" style="font-size:12px;">{lbl}</span></button>'
        for e, t, lbl in [("❄️", "cold", "Cold"), ("🌤️", "cool", "Cool"), ("🌡️", "warm", "Warm")]
    )

    # Slide 6: 4-box 18-Word Spelling Detective Bank
    bank_colors = [("#d97706", "#fef3c7"), ("#db2777", "#fdf2f8"), ("#0284c7", "#e0f2fe"), ("#059669", "#ecfdf5")]
    bank_boxes = []
    for (g_title, _c, _lt, words), (hex_c, hex_lt) in zip(SPELLING_GROUPS, bank_colors):
        cols_css = "grid-template-columns:1fr;" if len(words) <= 2 else ""
        chips = []
        for full, pre, hi, post, ico in words:
            safe_full = full.replace("'", "")
            chips.append(
                f'<button class="w-chip fd" style="border-color:{hex_c};" data-word="{safe_full}" data-ico="{ico}" '
                f'data-pre="{pre}" data-hi="{hi}" data-post="{post}" onclick="zoomWord(this)">'
                f'<span>{ico}</span><span>{pre}<span class="tricky">{hi}</span>{post}</span></button>'
            )
        bank_boxes.append(
            f'<div class="bank-box" style="background:{hex_lt};border-color:{hex_c};">'
            f'<div class="fd" style="background:{hex_c};color:#fff;font-weight:900;font-size:14px;padding:3px 12px;border-radius:9px;">{g_title}</div>'
            f'<div class="bank-words" style="{cols_css}">{"".join(chips)}</div></div>'
        )
    bank_html = "".join(bank_boxes)

    return f"""
    <!-- SLIDE 1: 2-HOUR SQUARE AGENDA + SUPER SIMPLE SONGS HELLO MP4 -->
    <section class="slide active" data-step="Today's 2-Hour Plan" data-target="Tue 15 Dec · 110 min">
      <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-shrink:0;">
        <div>
          <h1 class="fd" style="font-size:24px;color:#1e1b4b;">🎒 Class III C — Fun Skills 1 (2-Hour Plan)</h1>
          <p style="font-size:12.5px;font-weight:800;color:#64748b;">Tuesday, 15 December · Meet Bobbie, Spelling Detective &amp; School Flashcards!</p>
        </div>
        <span class="fd" style="background:#fef3c7;border:2px solid #f59e0b;color:#78350f;font-weight:900;font-size:12.5px;padding:4px 12px;border-radius:10px;">👆 Tap any square to jump</span>
      </div>
      <div class="agenda-wrap">
        <div class="hour-box" style="background:#eef2ff;border-color:#a5b4fc;">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:12px;padding:2px 10px;border-radius:999px;">HOUR 1 · 55 MIN</span>
            <span style="font-size:12px;font-weight:900;color:#4338ca;">Bobbie, Spelling &amp; ABC</span>
          </div>
          <div class="sq-grid">{h1_tiles}</div>
        </div>
        <div class="hour-box" style="background:#ecfdf5;border-color:#6ee7b7;">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:12px;padding:2px 10px;border-radius:999px;">HOUR 2 · 55 MIN</span>
            <span style="font-size:12px;font-weight:900;color:#047857;">School Words &amp; Pair Skit</span>
          </div>
          <div class="sq-grid">{h2_tiles}</div>
        </div>
      </div>
      <div id="hello-vid-box" class="vid-box" style="flex-direction:row;align-items:center;height:96px;flex-shrink:0;">
        <div style="display:flex;flex-direction:column;gap:4px;min-width:210px;">
          <span class="fd" style="color:#fde68a;font-size:15px;font-weight:900;">🎬 Super Simple Songs — Hello!</span>
          <div style="display:flex;gap:6px;">
            <button onclick="playHello()" class="fd" style="background:#10b981;color:#fff;font-weight:900;font-size:13px;padding:5px 12px;border-radius:9px;">▶ Play / Pause</button>
            <button id="hello-exp-btn" onclick="toggleExp('hello-vid-box','hello-exp-btn')" class="fd" style="background:#f59e0b;color:#fff;font-weight:900;font-size:13px;padding:5px 12px;border-radius:9px;">⛶ Bigger</button>
          </div>
        </div>
        <video id="hello-video" class="vid-el" style="height:100%;" controls playsinline preload="metadata" src="{hello_mp4_uri}"></video>
      </div>
    </section>

    <!-- SLIDE 2: DATE, COMBO WEATHER (SUNNY & COLD!) & FACING SHOUTING HEADS -->
    <section class="slide" data-step="1. Date, Weather Combos &amp; Greeting" data-target="Hour 1 · 8 min">
      <div style="display:grid;grid-template-columns:1fr 1.45fr 1.05fr;gap:8px;flex-shrink:0;">
        <button onclick="cycleDate()" class="card" style="border-color:#818cf8;padding:6px 8px;">
          <span style="font-size:10.5px;font-weight:900;color:#6366f1;">📅 TAP DATE</span>
          <span id="date-text" class="fd" style="font-size:19px;font-weight:900;color:#1e1b4b;">Tuesday, 15 December</span>
        </button>
        <div style="background:#f0f9ff;border:3px solid #7dd3fc;border-radius:14px;padding:5px;display:flex;gap:5px;">{sky_btns}</div>
        <div style="background:#fff1f2;border:3px solid #fda4af;border-radius:14px;padding:5px;display:flex;gap:5px;">{temp_btns}</div>
      </div>
      <div class="g2">
        <div id="left-half" class="card" style="background:#fef3c7;border-color:#f59e0b;gap:9px;padding:10px 14px;">
          <div style="display:flex;align-items:center;justify-content:center;gap:12px;width:100%;">
            <span class="fd" style="background:#f59e0b;color:#fff;font-weight:900;font-size:18px;padding:4px 14px;border-radius:999px;">⬅️ A</span>
            {_talk_svg('#d97706', False)}
          </div>
          <div class="fd" style="background:#fff;border:2.5px solid #f59e0b;border-radius:14px;padding:10px 14px;font-size:21px;font-weight:900;width:100%;"><span style="color:#d97706;">1.</span> "Hello, hello! How are you today?"</div>
          <div class="fd" style="background:#fde68a;border:2.5px solid #d97706;border-radius:14px;padding:10px 14px;font-size:21px;font-weight:900;width:100%;"><span style="color:#92400e;">3.</span> "Fine also! How's the weather today?"</div>
        </div>
        <div id="right-half" class="card" style="background:#e0f2fe;border-color:#0284c7;gap:9px;padding:10px 14px;">
          <div style="display:flex;align-items:center;justify-content:center;gap:12px;width:100%;">
            {_talk_svg('#0284c7', True)}
            <span class="fd" style="background:#0284c7;color:#fff;font-weight:900;font-size:18px;padding:4px 14px;border-radius:999px;">B ➡️</span>
          </div>
          <div class="fd" style="background:#fff;border:2.5px solid #0284c7;border-radius:14px;padding:10px 14px;font-size:21px;font-weight:900;width:100%;"><span style="color:#0284c7;">2.</span> "Hi, hello! I'm fine, thanks! How about you?"</div>
          <div class="fd" style="background:#bae6fd;border:2.5px solid #0284c7;border-radius:14px;padding:10px 14px;font-size:21px;font-weight:900;width:100%;"><span style="color:#0369a1;">4.</span> "Today is <u class="w-fill" style="color:#0f172a;">sunny and cold</u>!"</div>
        </div>
      </div>
      <div style="text-align:center;flex-shrink:0;"><button onclick="swapSides()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:17px;padding:6px 24px;border-radius:13px;">🔄 Swap A &amp; B!</button></div>
    </section>

    <!-- SLIDE 3: YEAR 3 CLASSROOM RULE — LOOK -> READ -> ASK! -->
    <section class="slide" data-step="2. Class Rule: LOOK -> READ -> ASK!" data-target="Hour 1 · 2 min">
      <div class="banner" style="background:#fdf2f8;border-color:#ec4899;">
        <h2 class="fd" style="font-size:24px;color:#9d174d;">📖 Before We Open Our Worksheet: LOOK → READ → ASK!</h2>
        <span class="fd" style="background:#db2777;color:#fff;font-weight:900;font-size:13px;padding:4px 12px;border-radius:999px;">Class III C Super Habit</span>
      </div>
      <div class="g3">
        <div class="card" style="background:#eef2ff;border-color:#4f46e5;gap:10px;">
          <span class="fd" style="background:#4f46e5;color:#fff;font-size:17px;font-weight:900;padding:4px 16px;border-radius:999px;">1. LOOK</span>
          <div style="font-size:66px;line-height:1;">👀</div>
          <div class="fd" style="font-size:22px;font-weight:900;color:#1e1b4b;">Look at the picture<br/>&amp; Example #1!</div>
        </div>
        <div class="card" style="background:#fef3c7;border-color:#d97706;gap:10px;">
          <span class="fd" style="background:#d97706;color:#fff;font-size:17px;font-weight:900;padding:4px 16px;border-radius:999px;">2. READ</span>
          <div style="font-size:66px;line-height:1;">📖</div>
          <div class="fd" style="font-size:22px;font-weight:900;color:#78350f;">Read the bold<br/>English words!</div>
        </div>
        <div class="card" style="background:#ecfdf5;border-color:#059669;gap:10px;">
          <span class="fd" style="background:#059669;color:#fff;font-size:17px;font-weight:900;padding:4px 16px;border-radius:999px;">3. RAISE HAND</span>
          <div style="font-size:66px;line-height:1;">🪑✋</div>
          <div class="fd" style="font-size:21px;font-weight:900;color:#065f46;">Still stuck? Stay seated:<br/>"Teacher, help please!"</div>
        </div>
      </div>
      <div class="g2" style="flex:none;height:86px;">
        <div class="card" style="flex-direction:row;gap:14px;background:#fef2f2;border-color:#dc2626;color:#b91c1c;"><span style="font-size:40px;">🚫🚶</span><span class="fd" style="font-size:21px;font-weight:900;">NO line at Teacher's desk!</span></div>
        <div class="card" style="flex-direction:row;gap:14px;background:#ecfdf5;border-color:#059669;color:#047857;"><span style="font-size:40px;">✅✋</span><span class="fd" style="font-size:21px;font-weight:900;">Hand up = Teacher comes to YOU!</span></div>
      </div>
    </section>

    <!-- SLIDE 4: MEET BOBBIE REVIEW PAGE 1 (EX. 1 ANSWER KEY + TAP-TO-REVEAL EX. 2) -->
    <section class="slide" data-step="3. Meet Bobbie — Page 1 Answer Key" data-target="Hour 1 · 10 min">
      <div class="banner" style="background:#e0f2fe;border-color:#0284c7;">
        <h2 class="fd" style="font-size:22px;color:#0c4a6e;">🎨 Meet Bobbie! Check Page 1 (Ex. 1 &amp; Ex. 2)</h2>
        <button onclick="revealAll('ex2')" class="fd" style="background:#0284c7;color:#fff;font-weight:900;font-size:13px;padding:5px 13px;border-radius:10px;">👁️ Reveal All Ex. 2</button>
      </div>
      <div style="display:grid;grid-template-columns:1.25fr 1fr;gap:12px;flex:1;min-height:0;">
        <div class="card" style="border-color:#0284c7;padding:8px;gap:6px;">
          <span class="fd" style="background:#0284c7;color:#fff;font-size:13px;font-weight:900;padding:3px 14px;border-radius:999px;">Ex. 1 — Check Your Colour Lines!</span>
          <img src="{ak_ex1_uri}" alt="Meet Bobbie Answer Key Ex 1" style="max-width:100%;max-height:100%;object-fit:contain;min-height:0;"/>
        </div>
        <div class="card" style="background:#eef2ff;border-color:#4f46e5;align-items:stretch;justify-content:space-between;gap:8px;padding:10px;">
          <div style="display:flex;align-items:center;justify-content:space-between;">
            <span class="fd" style="font-size:17px;font-weight:900;color:#312e81;">Ex. 2 — Tap Each Box to Check!</span>
            <img src="{bob_wav_uri}" alt="Bobbie waving" style="height:54px;object-fit:contain;"/>
          </div>
          <div class="card" style="align-items:flex-start;text-align:left;border-color:#94a3b8;padding:8px 12px;">
            <span style="font-size:13px;font-weight:800;color:#475569;">Example: What colour are Bobbie's arms?</span>
            <span class="fd" style="font-size:21px;font-weight:900;color:#475569;">✅ brown</span>
          </div>
          <button class="card rev-btn" data-grp="ex2" data-ans="✅ green and pink" onclick="revItem(this)" style="align-items:flex-start;text-align:left;border-color:#10b981;padding:9px 12px;">
            <span style="font-size:14px;font-weight:800;color:#0f172a;">1. What colours are on Bobbie's body?</span>
            <span class="rev-txt fd" style="font-size:21px;font-weight:900;color:#059669;">👆 Tap to reveal</span>
          </button>
          <button class="card rev-btn" data-grp="ex2" data-ans="✅ 3 / three (thr-ee!)" onclick="revItem(this)" style="align-items:flex-start;text-align:left;border-color:#ec4899;padding:9px 12px;">
            <span style="font-size:14px;font-weight:800;color:#0f172a;">2. How many eyes has Bobbie got?</span>
            <span class="rev-txt fd" style="font-size:21px;font-weight:900;color:#db2777;">👆 Tap to reveal</span>
          </button>
          <button class="card rev-btn" data-grp="ex2" data-ans="✅ waving / saying hi / saying hello" onclick="revItem(this)" style="align-items:flex-start;text-align:left;border-color:#f59e0b;padding:9px 12px;">
            <span style="font-size:14px;font-weight:800;color:#0f172a;">3. What's Bobbie doing?</span>
            <span class="rev-txt fd" style="font-size:21px;font-weight:900;color:#d97706;">👆 Tap to reveal</span>
          </button>
        </div>
      </div>
    </section>

    <!-- SLIDE 5: MEET BOBBIE REVIEW PAGE 2 (EX. 3 FILL BLANKS + EX. 4 FAVOURITES) -->
    <section class="slide" data-step="4. Meet Bobbie — Page 2 (Ex. 3 &amp; 4)" data-target="Hour 1 · 8 min">
      <div class="banner" style="background:#ecfdf5;border-color:#10b981;">
        <h2 class="fd" style="font-size:22px;color:#065f46;">🍇 Meet Bobbie! Check Page 2 (Ex. 3 &amp; Ex. 4)</h2>
        <button onclick="revealAll('ex3')" class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:13px;padding:5px 13px;border-radius:10px;">👁️ Reveal All Ex. 3</button>
      </div>
      <div style="display:grid;grid-template-columns:1.35fr 1fr;gap:12px;flex:1;min-height:0;">
        <div class="card" style="border-color:#10b981;gap:10px;padding:12px;">
          <img src="{ex3_tiles_uri}" alt="Ex 3 Word Tiles" style="max-width:96%;max-height:115px;object-fit:contain;"/>
          <div class="fd" style="background:#ecfdf5;border:3px solid #10b981;border-radius:16px;padding:14px 16px;font-size:22px;font-weight:900;line-height:1.75;text-align:left;width:100%;">
            Bobbie likes the colour <span style="background:#a7f3d0;padding:2px 10px;border-radius:8px;color:#065f46;">green</span>.<br/>
            He likes eating (1) <button class="rev-btn fd" data-grp="ex3" data-ans="peas" onclick="revItem(this)" style="background:#fef3c7;border:2.5px solid #f59e0b;padding:2px 14px;border-radius:9px;font-size:22px;font-weight:900;color:#b45309;"><span class="rev-txt">___?___</span></button> and chicken for lunch.<br/>
            His favourite fruit is (2) <button class="rev-btn fd" data-grp="ex3" data-ans="grapes" onclick="revItem(this)" style="background:#fef3c7;border:2.5px solid #f59e0b;padding:2px 14px;border-radius:9px;font-size:22px;font-weight:900;color:#b45309;"><span class="rev-txt">___?___</span></button>.<br/>
            Bobbie loves looking at the big (3) <button class="rev-btn fd" data-grp="ex3" data-ans="tree" onclick="revItem(this)" style="background:#fef3c7;border:2.5px solid #f59e0b;padding:2px 14px;border-radius:9px;font-size:22px;font-weight:900;color:#b45309;"><span class="rev-txt">___?___</span></button> in the garden.
          </div>
        </div>
        <div class="card" style="background:#fef3c7;border-color:#f59e0b;align-items:stretch;justify-content:space-between;gap:8px;padding:12px;">
          <span class="fd" style="font-size:19px;font-weight:900;color:#92400e;text-align:center;">🎨 Ex. 4 — Your 4 Favourites!</span>
          <div class="fd" style="background:#fff;border:2px solid #f59e0b;border-radius:11px;padding:9px 12px;font-size:17px;font-weight:900;text-align:left;">1. I like the colour ________.</div>
          <div class="fd" style="background:#fff;border:2px solid #f59e0b;border-radius:11px;padding:9px 12px;font-size:17px;font-weight:900;text-align:left;">2. My favourite fruit is ________.</div>
          <div class="fd" style="background:#fff;border:2px solid #f59e0b;border-radius:11px;padding:9px 12px;font-size:17px;font-weight:900;text-align:left;">3. I like eating ________.</div>
          <div class="fd" style="background:#fff;border:2px solid #f59e0b;border-radius:11px;padding:9px 12px;font-size:17px;font-weight:900;text-align:left;">4. I love looking at ________.</div>
          <button onclick="goTo(5)" class="fd" style="background:#db2777;color:#fff;font-weight:900;font-size:16px;padding:10px;border-radius:12px;">🔍 Next: Fix Your Circled Words! ▶</button>
        </div>
      </div>
    </section>

    <!-- SLIDE 6: 18-WORD SPELLING DETECTIVE BANK (TAP ANY WORD TO ZOOM HUGE!) -->
    <section class="slide" data-step="5. Spelling Detective — 18-Word Bank" data-target="Hour 1 · 14 min">
      <div class="banner" style="background:#fdf2f8;border-color:#db2777;padding:5px 12px;">
        <div>
          <h2 class="fd" style="font-size:20px;color:#9d174d;">🔍 Spelling Detective! Find Your Circled Word &amp; Fix It!</h2>
          <p style="font-size:12px;font-weight:800;color:#be185d;">Tap any word to zoom HUGE · Then write 6 words in your notebook!</p>
        </div>
        <div style="display:flex;align-items:center;gap:8px;">
          <button id="hl-btn" onclick="toggleTricky()" class="fd" style="background:#db2777;color:#fff;font-weight:900;font-size:12.5px;padding:5px 10px;border-radius:9px;">✨ Tricky Letters: ON</button>
          <div class="pill-box">
            <span>⏱️</span><span id="fix-disp" class="fd" style="font-weight:900;font-size:16px;width:48px;text-align:center;">10:00</span>
            <button id="fix-btn" onclick="toggleFixTimer()" class="fd" style="background:#f59e0b;color:#fff;font-weight:900;font-size:12px;padding:4px 8px;border-radius:8px;">Start</button>
            <button onclick="resetFixTimer()" style="background:#e2e8f0;font-weight:900;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button>
          </div>
        </div>
      </div>
      <div id="bank-wrap" class="bank-grid">{bank_html}</div>
    </section>
    """
