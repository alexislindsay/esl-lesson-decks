"""HTML Slides 7-12: ABC Phonics, 12 Cambridge 3D-Flip School Cards, Missing Letters Game, Greeting Clip Skit, 10 Pairs Showtime, Goodbye MP3."""

from fs1_pptx_helpers import ABC_DATA, SCHOOL_CARDS


def build_fs1_slides_p2(fc_uris: dict, skit_mp4_uri: str) -> str:
    # Slide 7: 26 ABC Phonics tiles + 2 legend tiles = clean 7x4 grid!
    abc_tiles = []
    for ltr, ph, word, ico, is_v in ABC_DATA:
        cls = "abc-tile vow" if is_v else "abc-tile"
        col = "#db2777" if is_v else "#4338ca"
        abc_tiles.append(
            f'<button class="{cls}" data-ltr="{ltr}" data-ph="{ph}" data-word="{word}" data-ico="{ico}" onclick="tapABC(this)">'
            f'<span class="fd" style="font-size:21px;font-weight:900;color:{col};line-height:1;">{ltr}{ltr.lower()}</span>'
            f'<span style="font-size:11px;font-weight:900;color:#64748b;">{ph}</span>'
            f'<span style="font-size:12px;font-weight:800;color:#0f172a;">{ico} {word}</span></button>'
        )
    # 2 filler legend tiles to complete the 7x4 = 28 grid cleanly!
    abc_tiles.append('<div class="abc-tile vow" style="cursor:default;"><span class="fd" style="font-size:13px;font-weight:900;color:#db2777;">🩷 VOWELS</span><span class="fd" style="font-size:16px;font-weight:900;color:#9d174d;">A · E · I · O · U</span></div>')
    abc_tiles.append('<div class="abc-tile" style="background:#fef3c7;border-color:#f59e0b;cursor:default;"><span class="fd" style="font-size:12.5px;font-weight:900;color:#b45309;">⚠️ TRICKY!</span><span class="fd" style="font-size:13px;font-weight:900;color:#78350f;">A·E·I | G·J | H·W</span></div>')
    abc_html = "".join(abc_tiles)

    # Slide 8: 12 Official Cambridge Starters Classroom 3D-Flip Flashcards (Tap cue ONLY on card 1!)
    fc_html_parts = []
    for idx, (slug, lbl) in enumerate(SCHOOL_CARDS):
        uri = fc_uris[slug]
        cue = '<span class="fd" style="font-size:11px;font-weight:900;color:#d97706;">👆 Tap to flip</span>' if idx == 0 else ""
        fc_html_parts.append(
            f'<button class="flip-card" onclick="flipCard(this)"><div class="flip-inner">'
            f'<div class="flip-face"><img class="fc-img" src="{uri}" alt="{lbl}"/>{cue}</div>'
            f'<div class="flip-face flip-back"><img class="fc-img-sm" src="{uri}" alt="{lbl}"/><span class="fc-lbl fd">{lbl}</span></div>'
            f'</div></button>'
        )
    fc_html = "".join(fc_html_parts)

    # Slide 11: 10 Pairs Showtime tracker
    pairs_html = "".join(
        f'<button class="pair-btn fd" onclick="starPair(this,{i})"><span>🎭 Pair {i}</span><span class="p-star" style="font-size:14px;color:#64748b;">Tap after show!</span></button>'
        for i in range(1, 11)
    )

    return f"""
    <!-- SLIDE 7: INTERACTIVE ABC PHONICS BOARD (END OF HOUR 1!) -->
    <section class="slide" data-step="6. ABC Phonics &amp; Sound Check" data-target="Hour 1 · 8 min">
      <div class="banner" style="background:#eef2ff;border-color:#6366f1;padding:5px 14px;">
        <h2 class="fd" style="font-size:21px;color:#1e1b4b;">🔤 ABC Phonics! Tap Any Letter to Hear &amp; Zoom!</h2>
        <div id="abc-spot" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:16px;padding:4px 16px;border-radius:10px;">🍎 A a · /æ/ · apple</div>
      </div>
      <div class="abc-grid">{abc_html}</div>
    </section>

    <!-- SLIDE 8: HOUR 2 — 12 OFFICIAL CAMBRIDGE STARTERS CLASSROOM 3D-FLIP CARDS -->
    <section class="slide" data-step="7. Hour 2: Classroom Flashcards (12)" data-target="Hour 2 · 10 min">
      <div class="banner" style="background:#e0f2fe;border-color:#0284c7;padding:5px 14px;">
        <div style="display:flex;align-items:center;gap:10px;">
          <span style="font-size:26px;">🏫</span>
          <div>
            <h2 class="fd" style="font-size:21px;color:#0c4a6e;">Classroom Words — Say It, Then Tap to Flip!</h2>
            <p style="font-size:12px;font-weight:800;color:#0369a1;">Official Cambridge Pre A1 Starters Flashcards (12 items)</p>
          </div>
        </div>
        <div style="display:flex;gap:6px;">
          <button onclick="flipAll(true)" class="fd" style="background:#10b981;color:#fff;font-weight:900;font-size:12.5px;padding:5px 12px;border-radius:9px;">👁️ Flip All</button>
          <button onclick="flipAll(false)" class="fd" style="background:#fff;border:2px solid #0284c7;color:#0c4a6e;font-weight:900;font-size:12.5px;padding:5px 12px;border-radius:9px;">↺ Reset</button>
        </div>
      </div>
      <div class="v-grid">{fc_html}</div>
    </section>

    <!-- SLIDE 9: MISSING LETTERS SPELLING TEAM GAME -->
    <section class="slide" data-step="8. Missing Letters Team Game!" data-target="Hour 2 · 12 min">
      <div class="banner" style="background:#fdf2f8;border-color:#db2777;padding:6px 14px;">
        <div style="display:flex;align-items:center;gap:8px;">
          <button id="t1-btn" onclick="setTeam(1)" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:15px;padding:5px 13px;border-radius:10px;">🔵 Team 1: <span id="t1-sc">0</span></button>
          <button id="t2-btn" onclick="setTeam(2)" class="fd" style="background:#fef3c7;color:#78350f;border:2px solid #f59e0b;font-weight:900;font-size:15px;padding:5px 13px;border-radius:10px;">🟡 Team 2: <span id="t2-sc">0</span></button>
        </div>
        <span id="ml-prog" class="fd" style="font-weight:900;font-size:16px;color:#9d174d;">Word 1 / 14</span>
        <div style="display:flex;gap:6px;">
          <button onclick="revealMiss()" class="fd" style="background:#f59e0b;color:#fff;font-weight:900;font-size:13px;padding:6px 12px;border-radius:9px;">👁️ Reveal</button>
          <button onclick="nextMiss()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:13px;padding:6px 12px;border-radius:9px;">Next ▶</button>
        </div>
      </div>
      <div class="card" style="flex:1;border-color:#a5b4fc;gap:14px;padding:14px;">
        <div id="ml-art" style="height:155px;display:flex;align-items:center;justify-content:center;"></div>
        <div id="ml-slots" class="miss-slots"></div>
        <div id="ml-msg" class="fd" style="font-size:18px;font-weight:900;color:#059669;min-height:24px;">Tap the missing letter(s) below!</div>
        <div id="ml-keys" style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center;"></div>
      </div>
    </section>

    <!-- SLIDE 10: PAIR GREETING SKIT + AUTO-STOPPING 0:00-0:07 VIDEO CLIP! -->
    <section class="slide" data-step="9. Pair Greeting Skit (Video + Practise)" data-target="Hour 2 · 10 min">
      <div class="banner" style="background:#fef3c7;border-color:#f59e0b;padding:5px 14px;">
        <h2 class="fd" style="font-size:21px;color:#78350f;">🎬 Pair Greeting Skit! Watch Roxy &amp; Paulie, Then Practise!</h2>
        <div class="pill-box">
          <span>⏱️ Practise:</span><span id="pair-disp" class="fd" style="font-weight:900;font-size:16px;width:48px;text-align:center;">05:00</span>
          <button id="pair-btn" onclick="togglePairTimer()" class="fd" style="background:#f59e0b;color:#fff;font-weight:900;font-size:12px;padding:4px 9px;border-radius:8px;">Start</button>
          <button onclick="resetPairTimer()" style="background:#e2e8f0;font-weight:900;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button>
        </div>
      </div>
      <div style="display:grid;grid-template-columns:1.05fr 1fr;gap:12px;flex:1;min-height:0;">
        <div class="card" style="border-color:#f59e0b;align-items:stretch;justify-content:space-between;gap:8px;padding:12px 14px;">
          <span class="fd" style="background:#f59e0b;color:#fff;font-size:14px;font-weight:900;padding:4px 12px;border-radius:9px;text-align:center;">👥 Work in Pairs of 2 — Act It Out!</span>
          <div class="fd" style="background:#fef3c7;border:2.5px solid #f59e0b;border-radius:13px;padding:10px 14px;font-size:22px;font-weight:900;text-align:left;"><span style="color:#d97706;">🦝 A:</span> "Hi! / Hello!"</div>
          <div class="fd" style="background:#e0f2fe;border:2.5px solid #0284c7;border-radius:13px;padding:10px 14px;font-size:22px;font-weight:900;text-align:left;"><span style="color:#0284c7;">🐦 B:</span> "Hi! How are you?"</div>
          <div class="fd" style="background:#fef3c7;border:2.5px solid #f59e0b;border-radius:13px;padding:10px 14px;font-size:22px;font-weight:900;text-align:left;"><span style="color:#d97706;">🦝 A:</span> "I'm fine, thanks! How about you?"</div>
          <div class="fd" style="background:#e0f2fe;border:2.5px solid #0284c7;border-radius:13px;padding:10px 14px;font-size:22px;font-weight:900;text-align:left;"><span style="color:#0284c7;">🐦 B:</span> "I'm fine also!"</div>
          <div class="fd" style="background:#ecfdf5;border:2px solid #10b981;border-radius:11px;padding:6px 10px;font-size:13.5px;font-weight:900;color:#065f46;">✨ Bonus: "How's the weather today?" → "It's sunny and cold!"</div>
        </div>
        <div id="skit-vid-box" class="vid-box">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:6px;flex-wrap:wrap;">
            <button onclick="playGreetingClip()" class="fd" style="background:#10b981;color:#fff;font-weight:900;font-size:14px;padding:6px 13px;border-radius:10px;">▶ Play Greetings Only (0:00–0:07)</button>
            <button id="skit-exp-btn" onclick="toggleExp('skit-vid-box','skit-exp-btn')" class="fd" style="background:#f59e0b;color:#fff;font-weight:900;font-size:13px;padding:6px 11px;border-radius:10px;">⛶ Bigger</button>
          </div>
          <video id="skit-video" class="vid-el" controls playsinline preload="metadata" src="{skit_mp4_uri}"></video>
          <div style="text-align:center;font-size:11.5px;font-weight:800;color:#fde68a;">Auto-stops cleanly right after "I'm fine also!" (0:07) · Offline MP4 embedded</div>
        </div>
      </div>
    </section>

    <!-- SLIDE 11: SHOWTIME STAGE — 10 PAIRS PERFORM! -->
    <section class="slide" data-step="10. Showtime! 10 Pairs Perform!" data-target="Hour 2 · 18 min">
      <div class="card" style="flex:none;border-color:#4f46e5;padding:10px 16px;gap:6px;">
        <span class="fd" style="background:#4f46e5;color:#fff;font-size:13px;font-weight:900;padding:2px 14px;border-radius:999px;">🎭 GREETING SCRIPT — WAVE &amp; SPEAK LOUDLY!</span>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;width:100%;">
          <div class="fd" style="background:#fef3c7;border:2.5px solid #f59e0b;border-radius:12px;padding:8px 14px;font-size:20px;font-weight:900;text-align:left;color:#78350f;">🦝 A: "Hi! / Hello!"<br/>🦝 A: "I'm fine, thanks! How about you?"</div>
          <div class="fd" style="background:#e0f2fe;border:2.5px solid #0284c7;border-radius:12px;padding:8px 14px;font-size:20px;font-weight:900;text-align:left;color:#0c4a6e;">🐦 B: "Hi! How are you?"<br/>🐦 B: "I'm fine also!"</div>
        </div>
      </div>
      <div style="background:#eef2ff;border:3px solid #a5b4fc;border-radius:16px;padding:10px;flex:1;min-height:0;display:flex;flex-direction:column;gap:8px;">
        <div class="fd" style="text-align:center;font-size:14px;font-weight:900;color:#4338ca;">👏 TAP EACH PAIR AFTER THEY PERFORM AT THE FRONT!</div>
        <div style="display:grid;grid-template-columns:repeat(5,1fr);grid-template-rows:repeat(2,1fr);gap:9px;flex:1;min-height:0;">{pairs_html}</div>
      </div>
    </section>

    <!-- SLIDE 12: GOODBYE SONG & WRAP-UP (EMBEDDED CUSTOM GOODBYE MP3!) -->
    <section class="slide" data-step="11. Goodbye Chant &amp; Wrap-Up" data-target="Hour 2 · 5 min">
      <h2 class="fd" style="text-align:center;font-size:28px;color:#1e1b4b;">🎉 Amazing Work, Class III C!</h2>
      <div class="g3" style="flex:none;">
        <div class="card" style="background:#10b981;border-color:#047857;color:#fff;padding:10px;"><div style="font-size:34px;">🧹</div><b class="fd" style="font-size:20px;">Tidy Up!</b></div>
        <div class="card" style="background:#fbbf24;border-color:#d97706;color:#0f172a;padding:10px;"><div style="font-size:34px;">⭐</div><b class="fd" style="font-size:20px;">Super Spelling!</b></div>
        <div class="card" style="background:#0ea5e9;border-color:#0369a1;color:#fff;padding:10px;"><div style="font-size:34px;">📖</div><b class="fd" style="font-size:20px;">Bring Fun Skills 1!</b></div>
      </div>
      <div class="card" style="flex:1;border-color:#818cf8;gap:8px;">
        <span class="fd" style="background:#fbbf24;color:#0f172a;font-weight:900;font-size:18px;padding:4px 18px;border-radius:999px;">🥁 "1, 2, 3, let's go!"</span>
        <div class="fd" style="font-size:32px;font-weight:900;color:#1e1b4b;">"Goodbye, goodbye...<br/>Hope to see you next time!" 👋</div>
      </div>
      <div class="audio-bar">
        <span class="fd" style="font-size:14px;font-weight:900;color:#fde68a;">🎧 Your Goodbye Song</span>
        <button id="btn-gb" class="song-btn fd" onclick="toggleGB()">▶ Play Goodbye Song</button>
        <button onclick="restartGB()" style="background:#4338ca;color:#fff;font-weight:900;padding:7px 11px;border-radius:9px;">↺</button>
        <div class="scrub" onclick="seekGB(event)"><div id="fill-gb" class="scrub-fill"></div></div>
        <span id="time-gb" class="fd" style="font-weight:900;font-size:13px;min-width:44px;text-align:right;">0:00</span>
      </div>
    </section>
    """
