"""Slides 6-11: Story Script (1 Speaker/Line), 30s Team Combo Builder, Tidy TPR, Skit Stage, Worksheet Check, Goodbye."""

from day2_slides_p1 import audio_ribbon


def _blank(bank_key: str, sub_lbl: str) -> str:
    return (
        f'<span class="blank-wrap">'
        f'<button class="blank-btn" onclick="cycleBlank(this,\'{bank_key}\')">________</button>'
        f'<span class="blank-sub">{sub_lbl}</span></span>'
    )


def build_day2_slides_p2(skit_vid_uri: str) -> str:
    # Slide 7: 30-Second Team Combo Builder banks (Drag OR Tap — ALL items in BOTH Singular & Plural!)
    starters = ["This is", "These are", "It's", "They're"]
    articles = ["a", "an", "— (none)"]
    objects = [
        "ruler.", "rulers.", "eraser.", "erasers.",
        "crayon.", "crayons.", "pencil.", "pencils.",
        "book.", "books.", "apple.", "apples.",
        "desk.", "desks.", "chair.", "chairs.",
    ]

    def _chips(slot_idx, vals, compact=False):
        st = ' style="padding:3px 6px;font-size:13.5px;"' if compact else ""
        return "".join(
            f'<div class="drag-chip"{st} draggable="true" data-slot="{slot_idx}" data-val="{v}" ondragstart="dragChip(event,this)" onclick="placeChip(this)">{v}</div>'
            for v in vals
        )

    groups_html = "".join(
        f'<button class="fd" onclick="starGroup(this,{i})" style="background:#fff;border:2px solid #cbd5e1;border-radius:11px;padding:8px 4px;font-weight:800;font-size:14px;">Group {i}</button>'
        for i in range(1, 7)
    )

    # Slide 10: B&W Reading Check-Up (8-Item Match + 8-Item Inverted Write — #1 Pre-Completed Example!)
    ws_p1 = [
        ("a", "1. ruler. (Ex.)", True), ("these", "2. crayons.", False), ("an", "3. eraser.", False), ("these", "4. books.", False),
        ("a", "5. pencil.", False), ("these", "6. apples.", False), ("a", "7. desk.", False), ("these", "8. chairs.", False),
    ]
    ws_p1_html = "".join(
        f'<button class="m-left {"ok" if ex else ""}" data-pair="{p}" onclick="pickLeft(this)"><span>{t}{" ✅" if ex else ""}</span></button>'
        for p, t, ex in ws_p1
    )
    ws_p2 = [
        ("1. (2 rulers)  They're rulers.", "They're rulers. (Ex.)", True),
        ("2. (1 crayon)  ____ crayon.", "It's a crayon.", False),
        ("3. (2 erasers)  ____ erasers.", "They're erasers.", False),
        ("4. (1 book)  ____ book.", "It's a book.", False),
        ("5. (3 pencils)  ____ pencils.", "They're pencils.", False),
        ("6. (1 apple)  ____ apple.", "It's an apple.", False),
        ("7. (2 desks)  ____ desks.", "They're desks.", False),
        ("8. (1 chair)  ____ chair.", "It's a chair.", False),
    ]
    ws_p2_html = "".join(
        f'<button class="card" style="flex-direction:row;justify-content:space-between;padding:7px 12px;border-color:{"#10b981" if ex else "#0284c7"};background:{"#ecfdf5" if ex else "#fff"};" data-ans="{ans}" data-on="{"1" if ex else "0"}" onclick="revWs2(this)">'
        f'<span class="fd" style="font-size:15.5px;font-weight:800;color:#1e293b;">{q}</span>'
        f'<span class="w2a fd" style="background:{"#10b981" if ex else "#0284c7"};color:#fff;padding:4px 10px;border-radius:9px;font-size:13.5px;font-weight:800;">{"✅ " + ans if ex else "👆 Tap"}</span></button>'
        for q, ans, ex in ws_p2
    )

    return f"""
    <!-- SLIDE 6: DUAL LISTENING & READING "THAT'S MY BAG!" (SCRIPT + EMBEDDED OFFLINE VIDEO INLAY!) -->
    <section class="slide" data-step="5. Listen &amp; Read: 'That's My Bag!'" data-target="Hour 1 · 14 min">
      <div class="banner" style="background:#e0f2fe;border-color:#38bdf8;padding:6px 14px;">
        <h2 style="font-size:19.5px;color:#0c4a6e;">🎬📖 "That's My Bag!" — Watch, Listen &amp; Fill Blanks!</h2>
        <span class="fd" style="background:#0284c7;color:#fff;font-weight:800;font-size:11.5px;padding:4px 10px;border-radius:10px;">🦝 Roxy · 🐦 Paulie · 🦎 Larry · 🐰 Reenie</span>
      </div>
      <div class="skit-split">
        <div class="card" style="align-items:stretch;text-align:left;justify-content:space-between;padding:7px 14px;border-color:#a5b4fc;gap:1px;min-height:0;overflow:hidden;">
          <div class="script-line"><span class="spk" style="color:#d97706;">Roxy:</span><span>Hi!</span></div>
          <div class="script-line"><span class="spk" style="color:#059669;">Paulie:</span><span>Hi! How are you?</span></div>
          <div class="script-line"><span class="spk" style="color:#d97706;">Roxy:</span><span>I'm fine, thanks! How about you?</span></div>
          <div class="script-line"><span class="spk" style="color:#059669;">Paulie:</span><span>I'm fine also!</span></div>
          <div class="script-line"><span class="spk" style="color:#0284c7;">Larry:</span><span>Look! I've got a {_blank('col1','colour')} bag!</span></div>
          <div class="script-line"><span class="spk" style="color:#d97706;">Roxy:</span><span><b>What's this inside the bag?</b></span></div>
          <div class="script-line"><span class="spk" style="color:#0284c7;">Larry:</span><span>This is a {_blank('a','1 item')}. This is an {_blank('an','vowel')}. <b>What are these?</b></span></div>
          <div class="script-line"><span class="spk" style="color:#e11d48;">Reenie:</span><span>These are {_blank('pl','2+ items')}! Hey, that's my {_blank('col2','colour')} bag! <b>Put the</b> {_blank('put','item')} <b>IN the bag, please!</b></span></div>
          <div class="script-line"><span class="spk" style="color:#0284c7;">Larry:</span><span>Yes! Here you are!</span></div>
          <div class="script-line"><span class="spk" style="color:#e11d48;">Reenie:</span><span>Thank you!</span></div>
          <div class="script-line"><span class="spk" style="color:#4f46e5;">ALL:</span><span>Goodbye! 👋</span></div>
        </div>
        <div id="skit-vid-box" class="vid-box">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:6px;">
            <span class="fd" style="color:#fde68a;font-size:14px;font-weight:800;">🎬 Watch &amp; Listen!</span>
            <button id="vid-exp-btn" onclick="toggleSkitVid()" class="fd" style="background:#f59e0b;color:#fff;font-weight:800;font-size:12.5px;padding:4px 11px;border-radius:9px;">⛶ Bigger</button>
          </div>
          <video id="skit-video" class="vid-el" controls playsinline preload="metadata" src="{skit_vid_uri}"></video>
          <div style="text-align:center;font-size:10.5px;font-weight:800;color:#c7d2fe;">Offline MP4 embedded · <a href="https://youtu.be/iLNFzLZ1lNg" target="_blank" style="color:#fde68a;">youtu.be/iLNFzLZ1lNg</a></div>
        </div>
      </div>
    </section>

    <!-- SLIDE 7: 30-SECOND TEAM COMBO BUILDER (DRAG OR TAP GAME!) -->
    <section class="slide" data-step="6A. 30-Second Team Combo Game!" data-target="Hour 1 · 7 min">
      <div class="builder-top" style="padding:7px 12px;">
        <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
          <button id="t1-btn" onclick="setTeam(1)" class="fd" style="background:#4f46e5;color:#fff;font-weight:800;font-size:14.5px;padding:5px 11px;border-radius:10px;">🔵 Team 1: <span id="t1-sc">0</span></button>
          <button id="t2-btn" onclick="setTeam(2)" class="fd" style="background:#fef3c7;color:#78350f;border:2px solid #f59e0b;font-weight:800;font-size:14.5px;padding:5px 11px;border-radius:10px;">🟡 Team 2: <span id="t2-sc">0</span></button>
          <div class="pill-box">
            <span>⏱️</span><span id="rush-disp" class="fd" style="font-weight:900;font-size:18px;width:46px;text-align:center;color:#e11d48;">00:30</span>
            <button id="rush-btn" onclick="toggleRush30()" class="fd" style="background:#e11d48;color:#fff;font-weight:800;font-size:12px;padding:4px 9px;border-radius:8px;">Start 30s</button>
            <button onclick="resetRush30()" style="background:#e2e8f0;font-weight:800;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button>
          </div>
        </div>
        <div style="display:flex;align-items:center;gap:12px;">
          <span id="ws-icon" style="font-size:44px;line-height:1;display:inline-flex;align-items:center;">📏</span>
          <div id="ws-q" class="fd" style="font-size:18px;font-weight:800;color:#4f46e5;">❓ "What's this?"</div>
          <span id="ws-feedback" class="fd" style="font-weight:800;font-size:14px;color:#059669;"></span>
          <button onclick="nextBuilderQ()" class="fd" style="background:#4f46e5;color:#fff;font-weight:800;font-size:13px;padding:6px 11px;border-radius:9px;">Skip ▶</button>
        </div>
      </div>

      <div class="drop-row">
        <div id="slot-0" class="drop-slot" ondragover="allowDrop(event,this)" ondragleave="leaveDrop(this)" ondrop="dropChip(event,0)" onclick="clearSlot(0)">
          <span style="font-size:11px;font-weight:900;color:#6366f1;">1. STARTER</span>
          <span id="slot-txt-0" class="fd" style="font-size:21px;font-weight:800;">Drop / Tap</span>
        </div>
        <div id="slot-1" class="drop-slot" ondragover="allowDrop(event,this)" ondragleave="leaveDrop(this)" ondrop="dropChip(event,1)" onclick="clearSlot(1)">
          <span style="font-size:11px;font-weight:900;color:#ec4899;">2. a / an / ∅</span>
          <span id="slot-txt-1" class="fd" style="font-size:21px;font-weight:800;">Drop / Tap</span>
        </div>
        <div id="slot-2" class="drop-slot" ondragover="allowDrop(event,this)" ondragleave="leaveDrop(this)" ondrop="dropChip(event,2)" onclick="clearSlot(2)">
          <span style="font-size:11px;font-weight:900;color:#059669;">3. OBJECT</span>
          <span id="slot-txt-2" class="fd" style="font-size:21px;font-weight:800;">Drop / Tap</span>
        </div>
      </div>

      <div class="bank-row">
        <div class="bank-col" style="border-color:#818cf8;"><div style="font-size:11px;font-weight:900;color:#4f46e5;text-align:center;">STARTERS</div>{_chips(0, starters)}</div>
        <div class="bank-col" style="border-color:#f472b6;"><div style="font-size:11px;font-weight:900;color:#db2777;text-align:center;">ARTICLES</div>{_chips(1, articles)}</div>
        <div class="bank-col" style="border-color:#34d399;"><div style="font-size:11px;font-weight:900;color:#059669;text-align:center;">OBJECTS (1 vs. 2+)</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:4px;">{_chips(2, objects, True)}</div></div>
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

    <!-- SLIDE 9: HOUR 2 GROUP SKIT PREP & PERFORMANCES -->
    <section class="slide" data-step="7-8. Hour 2: Skit Prep &amp; Performances" data-target="Hour 2 · 35 min">
      <div class="banner" style="background:#fef3c7;border-color:#f59e0b;">
        <h2 style="font-size:22px;color:#78350f;">🎭 Act Out "That's My Bag!" (Printed Half-Sheet)</h2>
        <div class="pill-box">
          <span>⏱️ Prep:</span><span id="prep-disp" class="fd" style="font-weight:800;font-size:17px;width:50px;text-align:center;">10:00</span>
          <button id="prep-btn" onclick="togglePrep()" class="fd" style="background:#f59e0b;color:#fff;font-weight:800;font-size:12px;padding:4px 9px;border-radius:8px;">Start</button>
          <button onclick="resetPrep()" style="background:#e2e8f0;font-weight:800;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button>
        </div>
      </div>
      <div class="g4">
        <div class="card" style="border-color:#818cf8;"><span class="fd" style="background:#4f46e5;color:#fff;font-size:12px;padding:2px 10px;border-radius:999px;">Step 1</span><div style="font-size:44px;">👥</div><b class="fd" style="font-size:15.5px;">Groups of 4<br/>(Roxy, Paulie, Larry, Reenie)</b></div>
        <div class="card" style="border-color:#34d399;"><span class="fd" style="background:#059669;color:#fff;font-size:12px;padding:2px 10px;border-radius:999px;">Step 2</span><div style="font-size:44px;">🎒</div><b class="fd" style="font-size:17px;">Put 3–4 items<br/>in 1 bag</b></div>
        <div class="card" style="border-color:#f472b6;"><span class="fd" style="background:#db2777;color:#fff;font-size:12px;padding:2px 10px;border-radius:999px;">Step 3</span><div style="font-size:44px;">✍️</div><b class="fd" style="font-size:17px;">Fill blanks on<br/>your script</b></div>
        <div class="card" style="border-color:#fb923c;"><span class="fd" style="background:#ea580c;color:#fff;font-size:12px;padding:2px 10px;border-radius:999px;">Step 4</span><div style="font-size:44px;">🌟</div><b class="fd" style="font-size:17px;">Perform at<br/>the front!</b></div>
      </div>
      <div style="background:#eef2ff;border:2px solid #c7d2fe;border-radius:14px;padding:7px;">
        <div style="text-align:center;font-size:11px;font-weight:900;color:#4338ca;margin-bottom:5px;">👏 TAP EACH GROUP AFTER THEY PERFORM!</div>
        <div style="display:grid;grid-template-columns:repeat(6,1fr);gap:6px;">{groups_html}</div>
      </div>
    </section>

    <!-- SLIDE 10: READING WORKSHEET CHECK-UP (MATCHES B&W HALF-SHEET PART 1 & PART 2!) -->
    <section class="slide" data-step="9. Worksheet Check-Up: Read &amp; Match!" data-target="Hour 2 · 15 min">
      <div class="banner" style="background:#fff;border-color:#cbd5e1;padding:6px 12px;">
        <div style="display:flex;gap:8px;">
          <button id="wt1" class="tab-btn on" style="padding:6px 14px;font-size:14px;" onclick="setWsTab(1)">2️⃣ Part 2: Read &amp; Match</button>
          <button id="wt2" class="tab-btn" style="padding:6px 14px;font-size:14px;" onclick="setWsTab(2)">3️⃣ Part 3: Read &amp; Write</button>
        </div>
        <span id="m-status" class="fd" style="font-weight:800;font-size:14.5px;color:#334155;">👆 Tap a starter on the left → then tap a matching word on the right!</span>
        <button onclick="resetMatch()" class="fd" style="background:#e2e8f0;font-weight:800;font-size:12.5px;padding:5px 10px;border-radius:9px;">↺ Reset</button>
      </div>
      <div id="wp1" style="display:grid;grid-template-columns:1fr 1.35fr;gap:12px;flex:1;min-height:0;">
        <div style="display:flex;flex-direction:column;gap:8px;">
          <button id="st-a" onclick="pickStarter('a',this)" class="card m-start" style="flex:1;background:#d1fae5;border-color:#10b981;"><span style="font-size:11px;font-weight:900;color:#047857;">☝️ 1 CONSONANT</span><span class="fd" style="font-size:22px;font-weight:800;color:#064e3b;">This is a</span></button>
          <button id="st-an" onclick="pickStarter('an',this)" class="card m-start" style="flex:1;background:#fce7f3;border-color:#ec4899;"><span style="font-size:11px;font-weight:900;color:#be185d;">☝️ 1 VOWEL (a,e,i,o,u)</span><span class="fd" style="font-size:22px;font-weight:800;color:#831843;">This is an</span></button>
          <button id="st-these" onclick="pickStarter('these',this)" class="card m-start" style="flex:1;background:#e0f2fe;border-color:#0284c7;"><span style="font-size:11px;font-weight:900;color:#0369a1;">🖐️ 2+ PLURAL</span><span class="fd" style="font-size:22px;font-weight:800;color:#0c4a6e;">These are</span></button>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;">{ws_p1_html}</div>
      </div>
      <div id="wp2" style="display:none;grid-template-columns:1fr 1fr;gap:8px;flex:1;min-height:0;">{ws_p2_html}</div>
    </section>

    <!-- SLIDE 11: GOODBYE & WRAP-UP (EMBEDDED GOODBYE SONG!) -->
    <section class="slide" data-step="10. Goodbye Chant &amp; Wrap-Up" data-target="Hour 2 · 5 min">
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
