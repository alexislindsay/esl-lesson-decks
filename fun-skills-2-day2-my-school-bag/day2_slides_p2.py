"""Slides 6-10: Team Match Game, Tidy TPR, Skit Stage, DRAG-AND-DROP Sentence Builder, Goodbye."""

from day2_slides_p1 import audio_ribbon


def build_day2_slides_p2() -> str:
    match_left = [
        ("a", "✏️", "1 pencil"), ("these", "🖍️🖍️🖍️", "3 crayons"), ("an", "🧼", "1 eraser"),
        ("these", "📚📚", "2 books"), ("an", "🍎", "1 apple"), ("these", "📏📏📏📏", "4 rulers"),
    ]
    left_html = "".join(
        f'<button class="m-left" data-pair="{p}" onclick="pickLeft(this)"><span>{e}</span><span>{t}</span></button>'
        for p, e, t in match_left
    )
    groups_html = "".join(
        f'<button class="fd" onclick="starGroup(this,{i})" style="background:#fff;border:2px solid #cbd5e1;border-radius:11px;padding:8px 4px;font-weight:800;font-size:14px;">Group {i}</button>'
        for i in range(1, 7)
    )

    starters = ["This is", "These are", "It's", "They're"]
    articles = ["a", "an", "— (none)"]
    objects = ["ruler.", "eraser.", "crayons.", "pencil.", "books.", "apple."]

    def _chips(slot_idx, vals):
        return "".join(
            f'<div class="drag-chip" draggable="true" data-slot="{slot_idx}" data-val="{v}" ondragstart="dragChip(event,this)" onclick="placeChip(this)">{v}</div>'
            for v in vals
        )

    return f"""
    <!-- SLIDE 6: SHARED READING "THAT'S MY BAG!" (MATCHES PRINTED SKIT!) -->
    <section class="slide" data-step="5. Shared Reading: 'That's My Bag!'" data-target="Hour 1 · 14 min">
      <div class="banner" style="background:#e0f2fe;border-color:#38bdf8;">
        <h2 style="font-size:22px;color:#0c4a6e;">📖 "That's My Bag!" — Tap Any Blank to Fill!</h2>
        <span class="fd" style="background:#0284c7;color:#fff;font-weight:800;font-size:12.5px;padding:4px 11px;border-radius:10px;">Matches Printed Half-Sheet!</span>
      </div>
      <div class="card" style="flex:1;align-items:stretch;text-align:left;justify-content:space-around;padding:12px 18px;font-size:16px;font-weight:800;border-color:#a5b4fc;">
        <div><b style="color:#d97706;">A:</b> Hi! &nbsp;&nbsp; <b style="color:#059669;">B:</b> Hi! How are you? &nbsp;&nbsp; <b style="color:#d97706;">A:</b> I'm fine, thanks! How about you? &nbsp;&nbsp; <b style="color:#059669;">B:</b> I'm fine also!</div>
        <div><b style="color:#0284c7;">C:</b> Look! I've got a <button onclick="cycleBlank(this,'col1')" class="fd" style="background:#fde68a;border:2px solid #f59e0b;padding:2px 10px;border-radius:8px;font-weight:800;">[colour ▾]</button> bag! Inside the bag:</div>
        <div class="g3" style="flex:none;">
          <div style="background:#ecfdf5;border:2px solid #6ee7b7;border-radius:12px;padding:6px 10px;">1. This is a <button onclick="cycleBlank(this,'a')" class="fd" style="background:#a7f3d0;border:2px solid #10b981;padding:2px 8px;border-radius:7px;font-weight:800;">[1 item ▾]</button></div>
          <div style="background:#fdf2f8;border:2px solid #f9a8d4;border-radius:12px;padding:6px 10px;">2. This is an <button onclick="cycleBlank(this,'an')" class="fd" style="background:#fbcfe8;border:2px solid #ec4899;padding:2px 8px;border-radius:7px;font-weight:800;">[vowel ▾]</button></div>
          <div style="background:#f0f9ff;border:2px solid #7dd3fc;border-radius:12px;padding:6px 10px;">3. These are <button onclick="cycleBlank(this,'pl')" class="fd" style="background:#bae6fd;border:2px solid #0284c7;padding:2px 8px;border-radius:7px;font-weight:800;">[2+ items ▾]</button></div>
        </div>
        <div><b style="color:#e11d48;">D:</b> Hey, that's my <button onclick="cycleBlank(this,'col2')" class="fd" style="background:#fde68a;border:2px solid #f59e0b;padding:2px 10px;border-radius:8px;font-weight:800;">[colour ▾]</button> bag! <b>Put the</b> <button onclick="cycleBlank(this,'put')" class="fd" style="background:#e9d5ff;border:2px solid #a855f7;padding:2px 10px;border-radius:8px;font-weight:800;">[item ▾]</button> <b>IN the bag, please!</b></div>
        <div><b style="color:#0284c7;">C:</b> Yes! Here you are! &nbsp;&nbsp; <b style="color:#e11d48;">D:</b> Thank you! &nbsp;&nbsp; <b style="color:#4f46e5;">ALL:</b> Goodbye! 👋</div>
      </div>
    </section>

    <!-- SLIDE 7: TEAM MATCHING GAME -->
    <section class="slide" data-step="6A. Interactive Team Matching Game" data-target="Hour 1 · 7 min">
      <div class="banner" style="background:#fff;border-color:#cbd5e1;">
        <div style="display:flex;gap:8px;">
          <button id="t1-btn" onclick="setTeam(1)" class="fd" style="background:#4f46e5;color:#fff;font-weight:800;font-size:15px;padding:5px 12px;border-radius:10px;">🔵 Team 1: <span id="t1-sc">0</span></button>
          <button id="t2-btn" onclick="setTeam(2)" class="fd" style="background:#fef3c7;color:#78350f;border:2px solid #f59e0b;font-weight:800;font-size:15px;padding:5px 12px;border-radius:10px;">🟡 Team 2: <span id="t2-sc">0</span></button>
        </div>
        <span id="m-status" class="fd" style="font-weight:800;font-size:15px;color:#334155;">👆 Tap a picture left → matching grammar right!</span>
        <button onclick="resetMatch()" class="fd" style="background:#e2e8f0;font-weight:800;font-size:13px;padding:5px 10px;border-radius:9px;">↺ Reset</button>
      </div>
      <div style="display:grid;grid-template-columns:1.35fr 1fr;gap:12px;flex:1;min-height:0;">
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;">{left_html}</div>
        <div style="display:flex;flex-direction:column;gap:8px;">
          <button onclick="pickRight('a')" class="card" style="flex:1;background:#d1fae5;border-color:#10b981;"><span style="font-size:11px;font-weight:900;color:#047857;">☝️ 1 CONSONANT</span><span class="fd" style="font-size:20px;font-weight:800;color:#064e3b;">This is a / It's a</span></button>
          <button onclick="pickRight('an')" class="card" style="flex:1;background:#fce7f3;border-color:#ec4899;"><span style="font-size:11px;font-weight:900;color:#be185d;">☝️ 1 VOWEL (a,e,i,o,u)</span><span class="fd" style="font-size:20px;font-weight:800;color:#831843;">This is an / It's an</span></button>
          <button onclick="pickRight('these')" class="card" style="flex:1;background:#e0f2fe;border-color:#0284c7;"><span style="font-size:11px;font-weight:900;color:#0369a1;">🖐️ 2+ PLURAL</span><span class="fd" style="font-size:20px;font-weight:800;color:#0c4a6e;">These are / They're</span></button>
        </div>
      </div>
    </section>

    <!-- SLIDE 8: IMPERATIVE TPR GAME ("LET'S TIDY UP!") -->
    <section class="slide" data-step="6B. Imperative TPR Game: Let's Tidy Up!" data-target="Hour 1 · 7 min">
      <div class="g2" style="flex:none;">
        <div class="banner" style="background:#ecfdf5;border-color:#10b981;justify-content:flex-start;">
          <svg viewBox="0 0 90 74" style="width:74px;height:62px;flex-shrink:0;"><rect x="18" y="28" width="54" height="42" rx="12" fill="#10b981" stroke="#065f46" stroke-width="3"/><g class="anim-in"><rect x="39" y="8" width="12" height="32" rx="3" fill="#facc15" stroke="#854d0e" stroke-width="2"/></g></svg>
          <div><span class="fd" style="background:#059669;color:#fff;font-size:12px;font-weight:800;padding:2px 10px;border-radius:999px;">IN (Inside)</span><div class="fd" style="font-size:18px;font-weight:800;margin-top:3px;">Put it <u style="color:#059669;">IN</u> the bag!</div></div>
        </div>
        <div class="banner" style="background:#f0f9ff;border-color:#0284c7;justify-content:flex-start;">
          <svg viewBox="0 0 90 74" style="width:74px;height:62px;flex-shrink:0;"><rect x="10" y="46" width="70" height="9" rx="3" fill="#b45309"/><rect x="18" y="55" width="7" height="17" fill="#78350f"/><rect x="65" y="55" width="7" height="17" fill="#78350f"/><g class="anim-on"><rect x="26" y="31" width="38" height="13" rx="3" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2"/></g></svg>
          <div><span class="fd" style="background:#0284c7;color:#fff;font-size:12px;font-weight:800;padding:2px 10px;border-radius:999px;">ON (On Top)</span><div class="fd" style="font-size:18px;font-weight:800;margin-top:3px;">Put it <u style="color:#0284c7;">ON</u> the desk!</div></div>
        </div>
      </div>
      <div class="card" style="flex:1;border-color:#ec4899;gap:10px;">
        <span style="font-size:12px;font-weight:900;color:#db2777;">🧹 ACTION COMMAND (<span id="tpr-cnt">1 / 6</span>)</span>
        <div id="tpr-ico" style="font-size:52px;">✏️ ➡️ 🎒</div>
        <div id="tpr-txt" class="fd" style="font-size:29px;font-weight:800;">"Put the pencil <u style="color:#059669;">IN</u> the bag, please!"</div>
        <button onclick="nextTPR()" class="fd" style="background:#db2777;color:#fff;font-weight:800;font-size:18px;padding:9px 26px;border-radius:14px;">🎲 Spin Next Command!</button>
      </div>
    </section>

    <!-- SLIDE 8: HOUR 2 GROUP SKIT PREP & PERFORMANCES -->
    <section class="slide" data-step="7. Hour 2: Skit Prep &amp; Performances" data-target="Hour 2 · 35 min">
      <div class="banner" style="background:#fef3c7;border-color:#f59e0b;">
        <h2 style="font-size:22px;color:#78350f;">🎭 Act Out "That's My Bag!" (Printed Half-Sheet)</h2>
        <div class="pill-box">
          <span>⏱️ Prep:</span><span id="prep-disp" class="fd" style="font-weight:800;font-size:17px;width:50px;text-align:center;">10:00</span>
          <button id="prep-btn" onclick="togglePrep()" class="fd" style="background:#f59e0b;color:#fff;font-weight:800;font-size:12px;padding:4px 9px;border-radius:8px;">Start</button>
          <button onclick="resetPrep()" style="background:#e2e8f0;font-weight:800;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button>
        </div>
      </div>
      <div class="g4">
        <div class="card" style="border-color:#818cf8;"><span class="fd" style="background:#4f46e5;color:#fff;font-size:12px;padding:2px 10px;border-radius:999px;">Step 1</span><div style="font-size:44px;">👥</div><b class="fd" style="font-size:17px;">Groups of 4<br/>(A, B, C, D)</b></div>
        <div class="card" style="border-color:#34d399;"><span class="fd" style="background:#059669;color:#fff;font-size:12px;padding:2px 10px;border-radius:999px;">Step 2</span><div style="font-size:44px;">🎒</div><b class="fd" style="font-size:17px;">Put 3–4 items<br/>in 1 bag</b></div>
        <div class="card" style="border-color:#f472b6;"><span class="fd" style="background:#db2777;color:#fff;font-size:12px;padding:2px 10px;border-radius:999px;">Step 3</span><div style="font-size:44px;">✍️</div><b class="fd" style="font-size:17px;">Fill blanks on<br/>your script</b></div>
        <div class="card" style="border-color:#fb923c;"><span class="fd" style="background:#ea580c;color:#fff;font-size:12px;padding:2px 10px;border-radius:999px;">Step 4</span><div style="font-size:44px;">🌟</div><b class="fd" style="font-size:17px;">Perform at<br/>the front!</b></div>
      </div>
      <div style="background:#eef2ff;border:2px solid #c7d2fe;border-radius:14px;padding:7px;">
        <div style="text-align:center;font-size:11px;font-weight:900;color:#4338ca;margin-bottom:5px;">👏 TAP EACH GROUP AFTER THEY PERFORM!</div>
        <div style="display:grid;grid-template-columns:repeat(6,1fr);gap:6px;">{groups_html}</div>
      </div>
    </section>

    <!-- SLIDE 9: INTERACTIVE DRAG-AND-DROP + TAP SENTENCE BUILDER (WORKSHEET CHECK!) -->
    <section class="slide" data-step="8. Worksheet Review: Drag &amp; Build Sentences!" data-target="Hour 2 · 15 min">
      <div class="builder-top">
        <div style="display:flex;align-items:center;gap:12px;">
          <span id="ws-icon" style="font-size:42px;">📏</span>
          <div>
            <div style="font-size:11.5px;font-weight:900;color:#4f46e5;">WORKSHEET ITEM <span id="ws-num">1 / 6</span> — DRAG OR TAP PIECES TO BUILD!</div>
            <div id="ws-prompt" class="fd" style="font-size:21px;font-weight:800;color:#1e1b4b;">1 ruler</div>
          </div>
        </div>
        <div style="display:flex;gap:7px;align-items:center;">
          <span id="ws-feedback" class="fd" style="font-weight:800;font-size:15px;color:#059669;"></span>
          <button onclick="clearBuilder()" class="fd" style="background:#e2e8f0;font-weight:800;font-size:13px;padding:6px 10px;border-radius:9px;">↺ Clear</button>
          <button onclick="nextBuilderQ()" class="fd" style="background:#4f46e5;color:#fff;font-weight:800;font-size:14px;padding:7px 14px;border-radius:10px;">Next Item ▶</button>
        </div>
      </div>

      <!-- 3 Drop Slots -->
      <div class="drop-row">
        <div id="slot-0" class="drop-slot" ondragover="allowDrop(event,this)" ondragleave="leaveDrop(this)" ondrop="dropChip(event,0)" onclick="clearSlot(0)">
          <span style="font-size:11px;font-weight:900;color:#6366f1;">1. STARTER</span>
          <span id="slot-txt-0" class="fd" style="font-size:22px;font-weight:800;">Drop / Tap</span>
        </div>
        <div id="slot-1" class="drop-slot" ondragover="allowDrop(event,this)" ondragleave="leaveDrop(this)" ondrop="dropChip(event,1)" onclick="clearSlot(1)">
          <span style="font-size:11px;font-weight:900;color:#ec4899;">2. a / an / ∅</span>
          <span id="slot-txt-1" class="fd" style="font-size:22px;font-weight:800;">Drop / Tap</span>
        </div>
        <div id="slot-2" class="drop-slot" ondragover="allowDrop(event,this)" ondragleave="leaveDrop(this)" ondrop="dropChip(event,2)" onclick="clearSlot(2)">
          <span style="font-size:11px;font-weight:900;color:#059669;">3. OBJECT</span>
          <span id="slot-txt-2" class="fd" style="font-size:22px;font-weight:800;">Drop / Tap</span>
        </div>
      </div>

      <!-- 3 Component Banks (Draggable AND Tappable!) -->
      <div class="bank-row">
        <div class="bank-col" style="border-color:#818cf8;"><div style="font-size:11px;font-weight:900;color:#4f46e5;text-align:center;">STARTERS</div>{_chips(0, starters)}</div>
        <div class="bank-col" style="border-color:#f472b6;"><div style="font-size:11px;font-weight:900;color:#db2777;text-align:center;">ARTICLES</div>{_chips(1, articles)}</div>
        <div class="bank-col" style="border-color:#34d399;"><div style="font-size:11px;font-weight:900;color:#059669;text-align:center;">OBJECTS</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;">{_chips(2, objects)}</div></div>
      </div>
    </section>

    <!-- SLIDE 10: GOODBYE & WRAP-UP (EMBEDDED GOODBYE SONG!) -->
    <section class="slide" data-step="9. Goodbye Chant &amp; Wrap-Up" data-target="Hour 2 · 5 min">
      <h2 style="text-align:center;font-size:28px;color:#1e1b4b;">🎉 Amazing Work, Class IV C!</h2>
      <div class="g3" style="flex:none;">
        <div class="card" style="background:#10b981;border-color:#047857;color:#fff;padding:10px;"><div style="font-size:34px;">🧹</div><b class="fd" style="font-size:20px;">Tidy Up!</b></div>
        <div class="card" style="background:#fbbf24;border-color:#d97706;color:#0f172a;padding:10px;"><div style="font-size:34px;">⭐</div><b class="fd" style="font-size:20px;">Great Job!</b></div>
        <div class="card" style="background:#0ea5e9;border-color:#0369a1;color:#fff;padding:10px;"><div style="font-size:34px;">📖</div><b class="fd" style="font-size:20px;">Bring Your Book!</b></div>
      </div>
      <div class="card" style="flex:1;border-color:#818cf8;">
        <span class="fd" style="background:#fbbf24;color:#0f172a;font-weight:800;font-size:18px;padding:4px 18px;border-radius:999px;">🥁 "1, 2, 3, let's go!"</span>
        <div class="fd" style="font-size:32px;font-weight:800;color:#1e1b4b;">"Goodbye, goodbye...<br/>Hope to see you next time!" 👋</div>
      </div>
      {audio_ribbon('goodbye', 'Goodbye Song', 'Goodbye Chant Song')}
    </section>
    """
