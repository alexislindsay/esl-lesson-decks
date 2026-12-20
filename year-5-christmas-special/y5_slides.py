"""Slides 1-10 HTML builder for Year 5 Christmas Special (5B, 5C & PET · 100–110 min)."""

from y5_data import CB_QUESTIONS, PF_ORDER, PL_ORDER, WORD_CLOUD_STARTERS


def build_order_slide(slide_num: int, game_id: str, title: str, order_list: list, stills: dict, accent: str) -> str:
    slots = "".join(
        f'<div class="ord-slot fd" data-game="{game_id}" data-step="{step}" '
        f'ondragover="event.preventDefault();this.classList.add(\'over\')" '
        f'ondragleave="this.classList.remove(\'over\')" '
        f'ondrop="dropOrd(event,this)" onclick="tapOrdSlot(this)">'
        f'<span class="ord-num" style="background:{accent};">{step}</span><span class="ord-hint">{hint}</span></div>'
        for step, _fn, hint in order_list
    )
    shuffled = [order_list[2], order_list[0], order_list[3], order_list[1]]
    tray = "".join(
        f'<div class="ord-card" draggable="true" data-game="{game_id}" data-step="{step}" '
        f'ondragstart="dragOrd(event,this)" onclick="pickOrdCard(this)">'
        f'<img src="{stills[fn]}" alt="Scene" style="width:100%;height:100%;object-fit:cover;border-radius:10px;pointer-events:none;"/></div>'
        for step, fn, _h in shuffled
    )
    return f"""
      <section class="slide" data-step="{slide_num}. {title}" data-target="6 min · Drag &amp; Drop!">
        <div class="banner" style="background:#e0f2fe;border-color:{accent};">
          <h2 class="fd" style="font-size:19.5px;color:#1e1b4b;">🧩 {title} (Drag or Tap 1 → 2 → 3 → 4!)</h2>
          <div style="display:flex;gap:6px;align-items:center;">
            <span id="sc-{game_id}" class="fd" style="background:{accent};color:#fff;font-weight:900;font-size:13px;padding:4px 11px;border-radius:9px;">0 / 4</span>
            <button onclick="startSnow('{game_id}')" class="fd" style="background:#7c3aed;color:#fff;font-weight:900;font-size:12.5px;padding:5px 10px;border-radius:9px;">❄️ Snow!</button>
            <button onclick="resetOrd('{game_id}')" class="fd" style="background:#fff;border:2px solid {accent};color:#1e1b4b;font-weight:900;font-size:12.5px;padding:4px 10px;border-radius:9px;">↺ Reset</button>
          </div>
        </div>
        <div id="st-{game_id}" style="position:relative;flex:1;min-height:0;display:flex;flex-direction:column;gap:10px;">
          <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;flex:1.15;min-height:0;">{slots}</div>
          <div class="banner" style="background:#fffbeb;border-color:#f59e0b;padding:8px 12px;flex:0.95;min-height:0;">
            <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;width:100%;height:100%;">{tray}</div>
          </div>
          <canvas id="cv-{game_id}" style="display:none;position:absolute;inset:0;width:100%;height:100%;pointer-events:none;border-radius:16px;z-index:20;"></canvas>
          <div id="win-{game_id}" class="fd" style="display:none;position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);background:rgba(30,27,75,.92);color:#fde68a;border:4px solid #38bdf8;border-radius:20px;padding:14px 30px;font-size:28px;font-weight:900;text-align:center;z-index:25;pointer-events:none;">❄️ WELL DONE! ALL 4 IN ORDER! 🎄</div>
        </div>
      </section>"""


def build_y5_slides(stills: dict) -> str:
    sky_btns = "".join(f'<button class="wx-btn fd" onclick="pickWx(1,\'{w}\')" style="border-color:#f59e0b;background:#fffbeb;">{e} {w}</button>' for e, w in (("☀️","sunny"),("☁️","cloudy"),("🌧️","rainy"),("❄️","snowy")))
    feel_btns = "".join(f'<button class="wx-btn fd" onclick="pickWx(2,\'{w}\')" style="border-color:#4f46e5;background:#eef2ff;">{e} {w}</button>' for e, w in (("🥶","cold"),("🌤️","warm"),("🔥","hot"),("🌬️","windy")))
    wc_starters = "".join(f'<button class="wc-chip fd" onclick="addCloudWord(\'{w}\')">{w}</button>' for w in WORD_CLOUD_STARTERS)
    cb_cards = "".join(
        f'<button class="card" onclick="spotQ({i})" style="border-color:{c};background:{lt};align-items:flex-start;text-align:left;padding:14px 20px;gap:6px;">'
        f'<div class="fd" style="font-size:23px;font-weight:900;color:#1e1b4b;">{q}</div>'
        f'<div class="fd" style="font-size:16.5px;font-weight:800;color:{c};">💬 Starter: <i>{st}</i></div></button>'
        for i, (q, st, c, lt) in enumerate(CB_QUESTIONS)
    )
    s5_pl = build_order_slide(5, "pl", "Put Prep & Landing in Order!", PL_ORDER, stills, "#059669")
    s9_pf = build_order_slide(9, "pf", "Put Phineas & Ferb in Order!", PF_ORDER, stills, "#db2777")

    return f"""
      <!-- S1: AGENDA -->
      <section class="slide active" data-step="1. Today's Agenda (100–110 Min)" data-target="Year 5 · 5B · 5C · PET">
        <div class="banner" style="background:#eef2ff;border-color:#4f46e5;">
          <h1 class="fd" style="font-size:22px;color:#1e1b4b;">🎄 Year 5 Christmas Film Festival! (5B · 5C · PET)</h1>
          <span class="fd" style="background:#4f46e5;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;">100–110 Min</span>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:11px;flex:1;min-height:0;">
          <button class="card" onclick="goTo(1)" style="border-color:#f59e0b;gap:5px;"><b class="fd" style="font-size:20px;">1. 👋 Quick Check-In &amp; Weather</b><span class="pill" style="background:#f59e0b;">3 min</span></button>
          <button class="card" onclick="goTo(2)" style="border-color:#4f46e5;gap:5px;"><b class="fd" style="font-size:20px;">2. ☁️ Christmas Word Cloud</b><span class="pill" style="background:#4f46e5;">7 min</span></button>
          <button class="card" onclick="goTo(3)" style="border-color:#059669;gap:5px;"><b class="fd" style="font-size:20px;">3. 🎬 Prep &amp; Landing + Order!</b><span class="pill" style="background:#059669;">28 min</span></button>
          <button class="card" onclick="goTo(5)" style="border-color:#0284c7;gap:5px;"><b class="fd" style="font-size:20px;">4. 🌲 Charlie Brown + Discussion</b><span class="pill" style="background:#0284c7;">33 min</span></button>
          <button class="card" onclick="goTo(7)" style="border-color:#db2777;gap:5px;"><b class="fd" style="font-size:20px;">5. 🎅 Phineas &amp; Ferb + Order!</b><span class="pill" style="background:#db2777;">28 min</span></button>
          <button class="card" onclick="goTo(9)" style="border-color:#dc2626;gap:5px;"><b class="fd" style="font-size:20px;">6. 📊 Film Poll &amp; Favourites</b><span class="pill" style="background:#dc2626;">8 min</span></button>
        </div>
      </section>

      <!-- S2: QUICK GREETINGS, DATE & 2-BLANK WEATHER (NO HELLO SONG!) -->
      <section class="slide" data-step="2. Quick Check-In &amp; Weather" data-target="3 min · Year 5">
        <div class="banner" style="background:#e0f2fe;border-color:#0284c7;">
          <h2 class="fd" style="font-size:21px;color:#0c4a6e;">📅 Quick Check-In · What's the Weather Today?</h2>
          <button onclick="resetWx()" class="fd" style="background:#fff;border:2px solid #0284c7;color:#0c4a6e;font-weight:900;font-size:12.5px;padding:4px 10px;border-radius:8px;">↺ Reset</button>
        </div>
        <div class="card" style="border-color:#0284c7;padding:14px;">
          <div class="fd" style="font-size:32px;font-weight:900;color:#1e1b4b;">
            Today is <span id="wx1" style="display:inline-block;min-width:145px;border-bottom:4px solid #f59e0b;color:#d97706;padding:0 8px;">________</span> and <span id="wx2" style="display:inline-block;min-width:145px;border-bottom:4px solid #4f46e5;color:#4f46e5;padding:0 8px;">________</span> !
          </div>
        </div>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;flex:1;min-height:0;">{sky_btns}</div>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;flex:1;min-height:0;">{feel_btns}</div>
        <div class="banner" style="background:#ecfdf5;border-color:#059669;justify-content:center;padding:8px 14px;">
          <span class="fd" style="font-size:18px;font-weight:900;color:#065f46;">👋 Quick Greeting: "Hello! How are you feeling before the Christmas break?" (Excited · Happy · Tired · Ready!)</span>
        </div>
      </section>

      <!-- S3: LIVE CHRISTMAS WORD CLOUD BUILDER! -->
      <section class="slide" data-step="3. Christmas Word Cloud!" data-target="7 min · Brainstorm">
        <div class="banner" style="background:#eef2ff;border-color:#4f46e5;">
          <h2 class="fd" style="font-size:20px;color:#1e1b4b;">☁️ What Do You Think Of When You Think About Christmas?</h2>
          <div style="display:flex;gap:6px;">
            <input id="wc-in" type="text" placeholder="Type a student's word..." onkeydown="if(event.key==='Enter')submitCloud()" style="padding:5px 12px;border:2px solid #4f46e5;border-radius:9px;font-size:15px;font-weight:700;width:210px;"/>
            <button onclick="submitCloud()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:13.5px;padding:5px 13px;border-radius:9px;">+ Add</button>
            <button onclick="clearCloud()" class="fd" style="background:#fee2e2;color:#991b1b;font-weight:900;font-size:12.5px;padding:5px 10px;border-radius:9px;">Clear</button>
          </div>
        </div>
        <div id="wc-box" class="card" style="flex:1;border-color:#4f46e5;background:linear-gradient(135deg,#fff,#eef2ff);flex-direction:row;flex-wrap:wrap;align-content:center;gap:12px;padding:18px;overflow:auto;">
          <span id="wc-empty" class="fd" style="font-size:22px;color:#94a3b8;font-weight:900;">✨ Type words above (or tap a prompt below) to build our class Christmas Word Cloud!</span>
        </div>
        <div class="banner" style="background:#fffbeb;border-color:#f59e0b;justify-content:center;flex-wrap:wrap;gap:6px;padding:7px 10px;">
          <span class="fd" style="font-size:13px;font-weight:900;color:#b45309;">💡 Ideas:</span>{wc_starters}
        </div>
      </section>

      <!-- S4: FILM 1 — PREP & LANDING -->
      <section class="slide" data-step="4. Film 1: Prep &amp; Landing" data-target="22 min · Watch!">
        <div class="banner" style="background:#ecfdf5;border-color:#059669;"><h2 class="fd" style="font-size:20px;color:#065f46;">🎬 Film 1: Prep &amp; Landing — The Snowball Protocol</h2><span class="pill" style="background:#059669;">22 min</span></div>
        <div class="vid-area"><video id="v-pl" controls playsinline preload="metadata" src="prep_and_landing.mp4" onplay="startCls()"></video></div>
      </section>

      {s5_pl}

      <!-- S6: FILM 2 — A CHARLIE BROWN CHRISTMAS -->
      <section class="slide" data-step="6. Film 2: A Charlie Brown Christmas" data-target="25 min · Watch!">
        <div class="banner" style="background:#fef3c7;border-color:#d97706;"><h2 class="fd" style="font-size:20px;color:#78350f;">🌲 Film 2: A Charlie Brown Christmas</h2><span class="pill" style="background:#d97706;">25 min</span></div>
        <div class="vid-area"><video id="v-cb" controls playsinline preload="metadata" src="charlie_brown_christmas.mp4" onplay="startCls()"></video></div>
      </section>

      <!-- S7: CHARLIE BROWN TREE DISCUSSION -->
      <section class="slide" data-step="7. Discussion: Charlie Brown's Tree!" data-target="8 min · Speaking">
        <div class="banner" style="background:#ecfdf5;border-color:#059669;"><h2 class="fd" style="font-size:20px;color:#065f46;">💬 Discussion: Charlie Brown's Christmas Tree (Tap Any Question to Zoom!)</h2><span class="pill" style="background:#059669;">Speaking</span></div>
        <div style="display:grid;grid-template-rows:repeat(3,1fr);gap:11px;flex:1;min-height:0;">{cb_cards}</div>
      </section>

      <!-- S8: FILM 3 — PHINEAS & FERB CHRISTMAS VACATION -->
      <section class="slide" data-step="8. Film 3: Phineas &amp; Ferb Christmas" data-target="22 min · Watch!">
        <div class="banner" style="background:#fdf2f8;border-color:#db2777;"><h2 class="fd" style="font-size:20px;color:#9d174d;">🎅 Film 3: Phineas &amp; Ferb Christmas Vacation!</h2><span class="pill" style="background:#db2777;">22 min</span></div>
        <div class="vid-area"><video id="v-pf" controls playsinline preload="metadata" src="phineas_and_ferb_christmas.mp4" onplay="startCls()"></video></div>
      </section>

      {s9_pf}

      <!-- S10: CLASS FILM POLL & FAVOURITE FILM DISCUSSION -->
      <section class="slide" data-step="10. Film Poll: Which Was Your Favourite?" data-target="8 min · Speaking!">
        <div class="banner" style="background:#fef2f2;border-color:#dc2626;">
          <h2 class="fd" style="font-size:20px;color:#991b1b;">📊 Class Film Poll — Which Was Your Favourite &amp; Why?</h2>
          <button onclick="resetPoll()" class="fd" style="background:#fff;border:2px solid #dc2626;color:#991b1b;font-weight:900;font-size:12.5px;padding:4px 10px;border-radius:8px;">↺ Reset Poll</button>
        </div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;flex:1;min-height:0;">
          <button class="card" onclick="voteFilm('pl')" style="border-color:#059669;background:#ecfdf5;gap:10px;padding:16px;"><div style="font-size:46px;">🎄</div><div class="fd" style="font-size:22px;font-weight:900;color:#065f46;">Prep &amp; Landing</div><div id="p-pl" class="fd" style="background:#059669;color:#fff;font-size:26px;font-weight:900;padding:4px 22px;border-radius:999px;">0</div><div class="bar-bg"><div id="b-pl" class="bar-fill" style="background:#059669;"></div></div></button>
          <button class="card" onclick="voteFilm('cb')" style="border-color:#0284c7;background:#e0f2fe;gap:10px;padding:16px;"><div style="font-size:46px;">🌲</div><div class="fd" style="font-size:22px;font-weight:900;color:#0c4a6e;">Charlie Brown</div><div id="p-cb" class="fd" style="background:#0284c7;color:#fff;font-size:26px;font-weight:900;padding:4px 22px;border-radius:999px;">0</div><div class="bar-bg"><div id="b-cb" class="bar-fill" style="background:#0284c7;"></div></div></button>
          <button class="card" onclick="voteFilm('pf')" style="border-color:#db2777;background:#fdf2f8;gap:10px;padding:16px;"><div style="font-size:46px;">🎅</div><div class="fd" style="font-size:22px;font-weight:900;color:#9d174d;">Phineas &amp; Ferb</div><div id="p-pf" class="fd" style="background:#db2777;color:#fff;font-size:26px;font-weight:900;padding:4px 22px;border-radius:999px;">0</div><div class="bar-bg"><div id="b-pf" class="bar-fill" style="background:#db2777;"></div></div></button>
        </div>
        <div class="banner" style="background:#eef2ff;border-color:#4f46e5;justify-content:center;padding:10px 16px;">
          <span class="fd" style="font-size:19px;font-weight:900;color:#1e1b4b;">🗣️ "My favourite film was <u>________</u> because it was funny / sweet / exciting!" · 🎄 Merry Christmas!</span>
        </div>
      </section>
    """
