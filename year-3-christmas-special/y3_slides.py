"""Slides 1-11 HTML builder for Year 3 Christmas Special (3B · 2x55m Split & 3C · 110m Double)."""

from y3_data import FROSTY_ORDER, PF_ORDER, PL_ORDER, WORD_CLOUD_STARTERS


def build_order_slide(slide_num: int, game_id: str, title: str, badge: str, order_list: list, stills: dict, accent: str, footer_msg: str = "") -> str:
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
    foot = f'<div class="banner" style="background:#eef2ff;border-color:#4f46e5;justify-content:center;padding:6px 12px;"><span class="fd" style="font-size:16px;font-weight:900;color:#1e1b4b;">{footer_msg}</span></div>' if footer_msg else ""
    return f"""
      <section class="slide" data-step="{slide_num}. {title}" data-target="{badge}">
        <div class="banner" style="background:#e0f2fe;border-color:{accent};">
          <h2 class="fd" style="font-size:19px;color:#1e1b4b;">🧩 {title} (1 → 2 → 3 → 4!)</h2>
          <div style="display:flex;gap:6px;align-items:center;">
            <span id="sc-{game_id}" class="fd" style="background:{accent};color:#fff;font-weight:900;font-size:13px;padding:4px 11px;border-radius:9px;">0 / 4</span>
            <button onclick="startSnow('{game_id}')" class="fd" style="background:#7c3aed;color:#fff;font-weight:900;font-size:12.5px;padding:5px 10px;border-radius:9px;">❄️ Snow!</button>
            <button onclick="resetOrd('{game_id}')" class="fd" style="background:#fff;border:2px solid {accent};color:#1e1b4b;font-weight:900;font-size:12.5px;padding:4px 10px;border-radius:9px;">↺ Reset</button>
          </div>
        </div>
        <div id="st-{game_id}" style="position:relative;flex:1;min-height:0;display:flex;flex-direction:column;gap:9px;">
          <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;flex:1.15;min-height:0;">{slots}</div>
          <div class="banner" style="background:#fffbeb;border-color:#f59e0b;padding:8px 12px;flex:0.95;min-height:0;">
            <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;width:100%;height:100%;">{tray}</div>
          </div>
          <canvas id="cv-{game_id}" style="display:none;position:absolute;inset:0;width:100%;height:100%;pointer-events:none;border-radius:16px;z-index:20;"></canvas>
          <div id="win-{game_id}" class="fd" style="display:none;position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);background:rgba(30,27,75,.92);color:#fde68a;border:4px solid #38bdf8;border-radius:20px;padding:14px 30px;font-size:28px;font-weight:900;text-align:center;z-index:25;pointer-events:none;">❄️ WELL DONE! ALL 4 IN ORDER! 🎄</div>
        </div>
        {foot}
      </section>"""


def build_y3_slides(stills: dict) -> str:
    moods = "".join(
        f'<button class="mood-btn fd" onclick="pickMood(this,\'{m}\')" style="border-color:{c};background:{bg};">{e} {m}</button>'
        for e, m, c, bg in (
            ("😊", "I'm happy!", "#059669", "#ecfdf5"),
            ("🤩", "I'm excited!", "#d97706", "#fffbeb"),
            ("😴", "I'm tired!", "#6366f1", "#eef2ff"),
            ("🎄", "I'm ready!", "#db2777", "#fdf2f8"),
        )
    )
    sky_btns = "".join(f'<button class="wx-btn fd" onclick="pickWx(1,\'{w}\')" style="border-color:#f59e0b;background:#fffbeb;">{e} {w}</button>' for e, w in (("☀️","sunny"),("☁️","cloudy"),("🌧️","rainy"),("❄️","snowy")))
    feel_btns = "".join(f'<button class="wx-btn fd" onclick="pickWx(2,\'{w}\')" style="border-color:#4f46e5;background:#eef2ff;">{e} {w}</button>' for e, w in (("🥶","cold"),("🌤️","warm"),("🔥","hot"),("🌬️","windy")))
    wc_starters = "".join(f'<button class="wc-chip fd" onclick="addCloudWord(\'{w}\')">{w}</button>' for w in WORD_CLOUD_STARTERS)

    s5_fr = build_order_slide(5, "fr", "Put Frosty in Order!", "Part 1 · 4 min", FROSTY_ORDER, stills, "#0284c7")
    s7_pl = build_order_slide(7, "pl", "Put Prep & Landing in Order!", "Part 1 · 4 min", PL_ORDER, stills, "#059669", "⭐ End of Day 1 for 3B! (3C → Click ▶ to continue to Part 2!)")
    s11_pf = build_order_slide(11, "pf", "Put Phineas & Ferb in Order!", "Part 2 · 4 min", PF_ORDER, stills, "#db2777", "🎄 Merry Christmas & Happy Holidays, Year 3! ❄️")

    return f"""
      <!-- S1: SPLIT AGENDA (PART 1 & PART 2) -->
      <section class="slide active" data-step="1. Today's Agenda (3B Split · 3C Double)" data-target="Year 3 · 3B &amp; 3C">
        <div class="banner" style="background:#eef2ff;border-color:#4f46e5;">
          <h1 class="fd" style="font-size:21px;color:#1e1b4b;">🎄 Year 3 Christmas Special! (3B · 2×55m &amp; 3C · 110m)</h1>
          <span class="fd" style="background:#4f46e5;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;">2 × 55 Min</span>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;flex:1;min-height:0;">
          <div class="card" style="border-color:#0284c7;background:#f0f9ff;justify-content:flex-start;gap:8px;padding:12px;">
            <div class="fd" style="width:100%;background:#0284c7;color:#fff;font-size:17px;font-weight:900;padding:6px;border-radius:10px;">PART 1 / DAY 1 (55 min)</div>
            <button class="ag-btn fd" onclick="goTo(1)" style="border-color:#f59e0b;">👋 Hello &amp; Weather <span class="pill" style="background:#f59e0b;">3m</span></button>
            <button class="ag-btn fd" onclick="goTo(2)" style="border-color:#dc2626;">🎵 We Wish You a Merry Christmas <span class="pill" style="background:#dc2626;">Opt</span></button>
            <button class="ag-btn fd" onclick="goTo(3)" style="border-color:#0284c7;">⛄ Frosty the Snowman + Order! <span class="pill" style="background:#0284c7;">29m</span></button>
            <button class="ag-btn fd" onclick="goTo(5)" style="border-color:#059669;">🎬 Prep &amp; Landing + Order! <span class="pill" style="background:#059669;">26m</span></button>
          </div>
          <div class="card" style="border-color:#db2777;background:#fdf2f8;justify-content:flex-start;gap:8px;padding:12px;">
            <div class="fd" style="width:100%;background:#db2777;color:#fff;font-size:17px;font-weight:900;padding:6px;border-radius:10px;">PART 2 / DAY 2 (55 min)</div>
            <button class="ag-btn fd" onclick="goTo(1)" style="border-color:#f59e0b;">👋 Quick Day 2 Check-In &amp; Weather <span class="pill" style="background:#f59e0b;">2m</span></button>
            <button class="ag-btn fd" onclick="goTo(7)" style="border-color:#d97706;">🌲 A Charlie Brown Christmas <span class="pill" style="background:#d97706;">25m</span></button>
            <button class="ag-btn fd" onclick="goTo(8)" style="border-color:#4f46e5;">☁️ Christmas Word Cloud! <span class="pill" style="background:#4f46e5;">6m</span></button>
            <button class="ag-btn fd" onclick="goTo(9)" style="border-color:#db2777;">🎅 Phineas &amp; Ferb + Order! <span class="pill" style="background:#db2777;">26m</span></button>
          </div>
        </div>
      </section>

      <!-- S2: HELLO & WEATHER (NO HELLO SONG!) -->
      <section class="slide" data-step="2. Hello &amp; Weather!" data-target="3 min · Year 3">
        <div class="banner" style="background:#e0f2fe;border-color:#0284c7;">
          <h2 class="fd" style="font-size:20px;color:#0c4a6e;">👋 Hello! How Are You? · What's the Weather Today?</h2>
          <div style="display:flex;gap:6px;">
            <button onclick="resetWx()" class="fd" style="background:#fff;border:2px solid #0284c7;color:#0c4a6e;font-weight:900;font-size:12.5px;padding:4px 10px;border-radius:8px;">↺ Reset</button>
            <button onclick="goTo(3)" class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:12.5px;padding:4px 11px;border-radius:8px;">Skip Song → Frosty ▶</button>
          </div>
        </div>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;flex:0.75;min-height:0;">{moods}</div>
        <div class="card" style="border-color:#0284c7;padding:10px;">
          <div class="fd" style="font-size:29px;font-weight:900;color:#1e1b4b;">
            Today is <span id="wx1" style="display:inline-block;min-width:135px;border-bottom:4px solid #f59e0b;color:#d97706;padding:0 6px;">________</span> and <span id="wx2" style="display:inline-block;min-width:135px;border-bottom:4px solid #4f46e5;color:#4f46e5;padding:0 6px;">________</span> !
          </div>
        </div>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:9px;flex:0.85;min-height:0;">{sky_btns}</div>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:9px;flex:0.85;min-height:0;">{feel_btns}</div>
      </section>

      <!-- S3: OPTIONAL SONG — WE WISH YOU A MERRY CHRISTMAS -->
      <section class="slide" data-step="3. Optional Song: We Wish You a Merry Christmas" data-target="2 min · Optional">
        <div class="banner" style="background:#fef2f2;border-color:#dc2626;">
          <h2 class="fd" style="font-size:20px;color:#991b1b;">🎵 We Wish You a Merry Christmas! (Optional Quick Song)</h2>
          <button onclick="goTo(3)" class="fd" style="background:#dc2626;color:#fff;font-weight:900;font-size:13px;padding:5px 12px;border-radius:9px;">Skip to Frosty ▶</button>
        </div>
        <div class="vid-area"><video id="v-ww" controls playsinline preload="metadata" src="we_wish_you.mp4" onplay="startCls()"></video></div>
      </section>

      <!-- S4: PART 1 · FILM 1 — FROSTY THE SNOWMAN -->
      <section class="slide" data-step="4. Part 1 · Film 1: Frosty the Snowman" data-target="Part 1 · 25 min">
        <div class="banner" style="background:#e0f2fe;border-color:#0284c7;"><h2 class="fd" style="font-size:20px;color:#0c4a6e;">⛄ Part 1 · Film 1: Frosty the Snowman</h2><span class="pill" style="background:#0284c7;">25 min</span></div>
        <div class="vid-area"><video id="v-fr" controls playsinline preload="metadata" src="frosty_the_snowman.mp4" onplay="startCls()"></video></div>
      </section>

      {s5_fr}

      <!-- S6: PART 1 · FILM 2 — PREP & LANDING -->
      <section class="slide" data-step="6. Part 1 · Film 2: Prep &amp; Landing" data-target="Part 1 · 22 min">
        <div class="banner" style="background:#ecfdf5;border-color:#059669;"><h2 class="fd" style="font-size:20px;color:#065f46;">🎬 Part 1 · Film 2: Prep &amp; Landing — The Snowball Protocol</h2><span class="pill" style="background:#059669;">22 min</span></div>
        <div class="vid-area"><video id="v-pl" controls playsinline preload="metadata" src="prep_and_landing.mp4" onplay="startCls()"></video></div>
      </section>

      {s7_pl}

      <!-- S8: PART 2 · FILM 3 — A CHARLIE BROWN CHRISTMAS -->
      <section class="slide" data-step="8. Part 2 · Film 3: A Charlie Brown Christmas" data-target="Part 2 / Day 2 · 25 min">
        <div class="banner" style="background:#fef3c7;border-color:#d97706;">
          <h2 class="fd" style="font-size:20px;color:#78350f;">🌲 Part 2 · Film 3: A Charlie Brown Christmas</h2>
          <span class="pill" style="background:#d97706;">Day 2 Start · 25 min</span>
        </div>
        <div class="vid-area"><video id="v-cb" controls playsinline preload="metadata" src="charlie_brown_christmas.mp4" onplay="startCls()"></video></div>
      </section>

      <!-- S9: CHRISTMAS WORD CLOUD -->
      <section class="slide" data-step="9. Christmas Word Cloud!" data-target="Part 2 · 6 min">
        <div class="banner" style="background:#eef2ff;border-color:#4f46e5;">
          <h2 class="fd" style="font-size:19.5px;color:#1e1b4b;">☁️ What Do You Think Of When You Think Of Christmas?</h2>
          <div style="display:flex;gap:6px;">
            <input id="wc-in" type="text" placeholder="Type a student's word..." onkeydown="if(event.key==='Enter')submitCloud()" style="padding:5px 12px;border:2px solid #4f46e5;border-radius:9px;font-size:15px;font-weight:700;width:205px;"/>
            <button onclick="submitCloud()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:13.5px;padding:5px 13px;border-radius:9px;">+ Add</button>
            <button onclick="clearCloud()" class="fd" style="background:#fee2e2;color:#991b1b;font-weight:900;font-size:12.5px;padding:5px 10px;border-radius:9px;">Clear</button>
          </div>
        </div>
        <div id="wc-box" class="card" style="flex:1;border-color:#4f46e5;background:linear-gradient(135deg,#fff,#eef2ff);flex-direction:row;flex-wrap:wrap;align-content:center;gap:12px;padding:18px;overflow:auto;">
          <span id="wc-empty" class="fd" style="font-size:22px;color:#94a3b8;font-weight:900;">✨ Type words above (or tap a word below) to build our Year 3 Christmas Word Cloud!</span>
        </div>
        <div class="banner" style="background:#fffbeb;border-color:#f59e0b;justify-content:center;flex-wrap:wrap;gap:6px;padding:7px 10px;">
          <span class="fd" style="font-size:13px;font-weight:900;color:#b45309;">💡 Ideas:</span>{wc_starters}
        </div>
      </section>

      <!-- S10: PART 2 · FILM 4 — PHINEAS & FERB CHRISTMAS VACATION -->
      <section class="slide" data-step="10. Part 2 · Film 4: Phineas &amp; Ferb Christmas" data-target="Part 2 · 22 min">
        <div class="banner" style="background:#fdf2f8;border-color:#db2777;"><h2 class="fd" style="font-size:20px;color:#9d174d;">🎅 Part 2 · Film 4: Phineas &amp; Ferb Christmas Vacation!</h2><span class="pill" style="background:#db2777;">22 min</span></div>
        <div class="vid-area"><video id="v-pf" controls playsinline preload="metadata" src="phineas_and_ferb_christmas.mp4" onplay="startCls()"></video></div>
      </section>

      {s11_pf}
    """
