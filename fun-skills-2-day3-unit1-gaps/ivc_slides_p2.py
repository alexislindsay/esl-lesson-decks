"""HTML Slides 6-11: ABC Check, Track 2 Bags, Unit 1 Spelling Check-Up (15 Words), Q->A Matcher, Pair Q&A, Goodbye MP3."""

from ivc_data import ABC_LIST, QA_PAIRS, SPELL_PART1, SPELL_PART2


def build_ivc_slides_p2(bags_uri: str, nb_gif_uri: str) -> str:
    # Slide 6: 26 ABC tiles + 2 legend tiles = 7x4 grid
    abc_tiles = []
    for ltr, ph, is_v in ABC_LIST:
        cls = "abc-tile vow" if is_v else "abc-tile"
        col = "#db2777" if is_v else "#4338ca"
        abc_tiles.append(
            f'<button class="{cls}" data-ltr="{ltr}" data-ph="{ph}" onclick="tapABC(this)">'
            f'<span class="fd" style="font-size:24px;font-weight:900;color:{col};line-height:1;">{ltr} {ltr.lower()}</span>'
            f'<span style="font-size:11.5px;font-weight:900;color:#64748b;">{ph}</span></button>'
        )
    abc_tiles.append('<div class="abc-tile vow" style="cursor:default;"><span class="fd" style="font-size:13px;font-weight:900;color:#db2777;">🩷 VOWELS</span><span class="fd" style="font-size:15px;font-weight:900;color:#9d174d;">A · E · I · O · U</span></div>')
    abc_tiles.append('<div class="abc-tile" style="background:#fef3c7;border-color:#f59e0b;cursor:default;"><span class="fd" style="font-size:12px;font-weight:900;color:#b45309;">⚠️ SPELL CHECK</span><span class="fd" style="font-size:13px;font-weight:900;color:#78350f;">E·V·A | S·U·E</span></div>')
    abc_html = "".join(abc_tiles)

    # Slide 7: 4 Bag Answer Reveal Cards (Bag 3 = Eva pre-revealed as Example!)
    bag_cards = [
        ("Bag 1 (Pink & Blue)", "Tom  (T - O - M)", "#db2777", False),
        ("Bag 2 (Green)", "Sue  (S - U - E)", "#059669", False),
        ("Bag 3 (Orange · Ex.)", "Eva  (E - V - A) ✅", "#d97706", True),
        ("Bag 4 (Yellow)", "Ben  (B - E - N)", "#ca8a04", False),
    ]
    bag_ans_html = "".join(
        f'<button class="card bag-rev" data-ans="{ans}" onclick="revBag(this)" '
        f'style="flex-direction:row;justify-content:space-between;padding:8px 12px;border-color:{col};background:{"#d1fae5" if ex else "#fff"};">'
        f'<span class="fd" style="font-size:15.5px;font-weight:900;color:{col};">{lbl}</span>'
        f'<span class="b-txt fd" style="background:{"#059669" if ex else col};color:#fff;padding:3px 10px;border-radius:8px;font-size:14px;font-weight:900;">{ans if ex else "👆 Tap"}</span></button>'
        for lbl, ans, col, ex in bag_cards
    )

    # Slide 8: Unit 1 Spelling & Missing-Letters Check-Up (7 Dictation + 8 Missing Letters = All 15 Words!)
    sp1_rows = "".join(
        f'<div style="display:flex;justify-content:space-between;align-items:center;background:#fff;border:2px solid #818cf8;border-radius:9px;padding:4px 12px;">'
        f'<span class="fd" style="font-size:17px;font-weight:900;color:#4f46e5;">{num}</span>'
        f'<span class="sp-ans fd" data-ans="{w}" data-blank="________________" style="font-size:18px;font-weight:900;color:#64748b;letter-spacing:1px;">________________</span></div>'
        for num, w in SPELL_PART1
    )
    sp2_rows = "".join(
        f'<div style="display:flex;justify-content:space-between;align-items:center;background:#fff;border:2px solid #f59e0b;border-radius:9px;padding:3.5px 12px;">'
        f'<span class="fd" style="font-size:16px;font-weight:900;color:#d97706;">{num}</span>'
        f'<span class="sp-ans fd" data-ans="{w}" data-blank="{clue}" style="font-size:18.5px;font-weight:900;color:#1e1b4b;letter-spacing:1.5px;">{clue}</span></div>'
        for num, clue, w in SPELL_PART2
    )

    # Slide 9: Interactive Question -> Answer Matcher (shuffled right column!)
    q_btns = "".join(
        f'<button class="qa-btn fd" data-q="{qid}" onclick="pickQ(this)"><span>{q}</span><span style="font-size:13px;color:#64748b;">❓</span></button>'
        for qid, q, _a, _h, _c, _lt in QA_PAIRS
    )
    # Deliberately shuffled order on right so students actively match!
    shuffled_a = [QA_PAIRS[2], QA_PAIRS[0], QA_PAIRS[3], QA_PAIRS[1]]
    a_btns = "".join(
        f'<button class="qa-btn fd" data-a="{qid}" onclick="pickA(this)"><div><div>{a}</div><div style="font-size:12px;font-weight:800;color:#64748b;">{h}</div></div><span>💬</span></button>'
        for qid, _q, a, h, _c, _lt in shuffled_a
    )

    return f"""
    <!-- SLIDE 6: QUICK ABC ALPHABET REVIEW -->
    <section class="slide" data-step="5A. Quick ABC Alphabet Check" data-target="4 min · Ready for Spelling!">
      <div class="banner" style="background:#fdf2f8;border-color:#ec4899;padding:5px 14px;">
        <h2 class="fd" style="font-size:21px;color:#9d174d;">🔤 Quick ABC Check! Tap Any Letter to Hear It!</h2>
        <div id="abc-spot" class="fd" style="background:#db2777;color:#fff;font-weight:900;font-size:16px;padding:4px 16px;border-radius:10px;">A a · /eɪ/</div>
      </div>
      <div class="abc-grid">{abc_html}</div>
    </section>

    <!-- SLIDE 7: UNIT 1 LISTENING (TRACK 2 — 4 SCHOOL BAGS, NOTEBOOKS ONLY!) -->
    <section class="slide" data-step="5B. Listening (Track 2): Match the 4 Bags!" data-target="9 min · Notebooks Only!">
      <div class="banner" style="background:#ecfdf5;border-color:#10b981;padding:5px 12px;">
        <div>
          <h2 class="fd" style="font-size:20px;color:#065f46;">🎧 Listen &amp; Write in Your Notebook: Bag Number + Name!</h2>
          <p style="font-size:12px;font-weight:800;color:#047857;">Example: <b>Bag 3 = Eva</b> · Listen for the colour &amp; spelling!</p>
        </div>
        <div style="display:flex;gap:6px;">
          <button onclick="revAllBags()" class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:12.5px;padding:5px 11px;border-radius:9px;">👁️ Reveal All</button>
          <button onclick="resetBags()" class="fd" style="background:#fff;border:2px solid #10b981;color:#065f46;font-weight:900;font-size:12.5px;padding:5px 10px;border-radius:9px;">↺ Reset</button>
        </div>
      </div>
      <div style="display:grid;grid-template-columns:1.35fr 1fr;gap:10px;flex:1;min-height:0;">
        <div class="card" style="border-color:#10b981;padding:6px;position:relative;">
          <img src="{nb_gif_uri}" alt="Open notebook and write" style="position:absolute;right:8px;bottom:8px;width:128px;border-radius:10px;border:2.5px solid #4f46e5;box-shadow:0 3px 8px rgba(30,27,75,.2);"/>
          <img src="{bags_uri}" alt="4 numbered school bags" style="max-width:100%;max-height:100%;object-fit:contain;border-radius:10px;"/>
        </div>
        <div class="card" style="background:#ecfdf5;border-color:#10b981;align-items:stretch;justify-content:space-between;gap:6px;padding:9px;">
          <div class="fd" style="background:#fef3c7;border:2px solid #f59e0b;border-radius:10px;padding:5px 9px;font-size:13.5px;font-weight:900;color:#78350f;">🗣️ Need a replay? Say: <u>"Can you say that again, please?"</u></div>
          {bag_ans_html}
        </div>
      </div>
      <div class="audio-bar">
        <span class="fd" style="font-size:14px;font-weight:900;color:#fde68a;">🎧 Track 2 (Unit 1, p. 6)</span>
        <button id="btn-t2" class="song-btn fd" onclick="toggleT2()">▶ Play Track 2</button>
        <button onclick="restartT2()" style="background:#4338ca;color:#fff;font-weight:900;padding:7px 11px;border-radius:9px;">↺</button>
        <div class="scrub" onclick="seekT2(event)"><div id="fill-t2" class="scrub-fill"></div></div>
        <span id="time-t2" class="fd" style="font-weight:900;font-size:13px;min-width:44px;text-align:right;">0:00</span>
      </div>
    </section>

    <!-- SLIDE 8: UNIT 1 SPELLING & MISSING-LETTERS CHECK-UP (ALL 15 WORDS — COLLECT PAPER!) -->
    <section class="slide" data-step="5C. Unit 1 Spelling Check-Up (15 Words!)" data-target="8 min · Collect Paper!">
      <div class="banner" style="background:#fef3c7;border-color:#f59e0b;padding:5px 12px;">
        <div style="display:flex;align-items:center;gap:10px;">
          <img src="{nb_gif_uri}" alt="Open notebook and write" style="height:50px;border-radius:8px;border:2px solid #4f46e5;"/>
          <div>
            <h2 class="fd" style="font-size:19px;color:#78350f;">✏️ Unit 1 Spelling Check-Up! Write Your NAME on Paper!</h2>
            <p style="font-size:12px;font-weight:800;color:#b45309;">Part 1: Listen &amp; write 7 words · Part 2: Missing letters (8 words) → Hand in!</p>
          </div>
        </div>
        <div style="display:flex;gap:6px;align-items:center;">
          <button id="sp-rev-btn" onclick="toggleSpellAns()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:12px;padding:5px 10px;border-radius:8px;">👁️ Answers (After Collecting!)</button>
          <div class="pill-box">
            <span>⏱️</span><span id="sp-disp" class="fd" style="font-weight:900;font-size:15px;width:44px;text-align:center;">04:00</span>
            <button id="sp-btn" onclick="toggleSp()" class="fd" style="background:#d97706;color:#fff;font-weight:900;font-size:12px;padding:4px 8px;border-radius:8px;">Start 4m</button>
            <button onclick="resetSp()" style="background:#e2e8f0;font-weight:900;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button>
          </div>
        </div>
      </div>
      <div class="g2" style="gap:10px;">
        <div class="card" style="background:#eef2ff;border-color:#6366f1;align-items:stretch;justify-content:space-between;padding:8px 12px;gap:5px;">
          <div class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:14.5px;padding:4px 10px;border-radius:8px;text-align:center;">🎧 PART 1: Listen to Teacher &amp; Write (7 Words)</div>
          {sp1_rows}
        </div>
        <div class="card" style="background:#fffbeb;border-color:#f59e0b;align-items:stretch;justify-content:space-between;padding:8px 12px;gap:4px;">
          <div class="fd" style="background:#d97706;color:#fff;font-weight:900;font-size:14.5px;padding:4px 10px;border-radius:8px;text-align:center;">🔤 PART 2: Copy &amp; Fill Missing Letters (8 Words)</div>
          {sp2_rows}
        </div>
      </div>
    </section>

    <!-- SLIDE 9: QUESTION -> ANSWER CONNECTION MATCHER! -->
    <section class="slide" data-step="6A. Quick Question -> Answer Match!" data-target="4 min · Match Q to A!">
      <div class="banner" style="background:#eef2ff;border-color:#6366f1;padding:5px 14px;">
        <div>
          <h2 class="fd" style="font-size:20px;color:#1e1b4b;">❓➡️💬 Match the QUESTION to the Right ANSWER!</h2>
          <p id="qa-status" style="font-size:12.5px;font-weight:800;color:#4338ca;">👆 Tap a Question on the left → then tap its matching Answer on the right!</p>
        </div>
        <button onclick="resetQA()" class="fd" style="background:#fff;border:2px solid #6366f1;color:#312e81;font-weight:900;font-size:12.5px;padding:5px 11px;border-radius:9px;">↺ Reset</button>
      </div>
      <div class="g2">
        <div style="display:flex;flex-direction:column;gap:9px;justify-content:space-between;">{q_btns}</div>
        <div style="display:flex;flex-direction:column;gap:9px;justify-content:space-between;">{a_btns}</div>
      </div>
      <div class="banner" style="background:#fef3c7;border-color:#f59e0b;justify-content:center;padding:6px 14px;">
        <span class="fd" style="font-size:18px;font-weight:900;color:#78350f;">👂 Didn't hear the question? Say: <u style="color:#db2777;">"Can you say that again, please?"</u></span>
      </div>
    </section>

    <!-- SLIDE 9: PAIR Q&A DESK CHALLENGE (ALL 4 QUESTIONS ON BOARD + A/B SWAP!) -->
    <section class="slide" data-step="6B. Pair Q&amp;A Desk Challenge!" data-target="5 min · All 4 Questions!">
      <div class="banner" style="background:#e0f2fe;border-color:#0284c7;padding:5px 12px;">
        <h2 class="fd" style="font-size:19.5px;color:#0c4a6e;">👥 Pair Q&amp;A! Ask 1 → 2 → 3 → 4 with Your Desk Partner!</h2>
        <div style="display:flex;gap:6px;align-items:center;">
          <button id="swap-ab-btn" onclick="swapAB()" class="fd" style="background:#db2777;color:#fff;font-weight:900;font-size:12.5px;padding:5px 11px;border-radius:9px;">🔄 Swap A ↔ B</button>
          <div class="pill-box">
            <span>⏱️</span><span id="pqa-disp" class="fd" style="font-weight:900;font-size:15px;width:44px;text-align:center;">03:00</span>
            <button id="pqa-btn" onclick="togglePQA()" class="fd" style="background:#0284c7;color:#fff;font-weight:900;font-size:12px;padding:4px 8px;border-radius:8px;">Start 3m</button>
            <button onclick="resetPQA()" style="background:#e2e8f0;font-weight:900;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button>
          </div>
        </div>
      </div>
      <div id="ab-role-bar" class="banner" style="background:#eef2ff;border-color:#6366f1;justify-content:center;gap:18px;padding:5px 12px;">
        <span class="fd" style="background:#d97706;color:#fff;font-weight:900;font-size:14.5px;padding:3px 14px;border-radius:999px;">🅰️ ASKER = PARTNER A (asks 1–4)</span>
        <span class="fd" style="font-size:18px;font-weight:900;color:#4f46e5;">➡️</span>
        <span class="fd" style="background:#0284c7;color:#fff;font-weight:900;font-size:14.5px;padding:3px 14px;border-radius:999px;">🅱️ ANSWERER = PARTNER B</span>
      </div>
      <div class="g2" style="grid-template-rows:repeat(2,1fr);gap:10px;">
        <div class="card" style="border-color:#059669;background:#ecfdf5;align-items:stretch;gap:7px;padding:10px 14px;">
          <div style="display:flex;justify-content:space-between;align-items:center;"><span class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:13.5px;padding:2px 10px;border-radius:8px;">1️⃣ Point to 1 thing</span><span class="ab-ask fd" style="background:#d97706;color:#fff;font-weight:900;font-size:12.5px;padding:2px 9px;border-radius:8px;">🅰️ asks</span></div>
          <div class="fd" style="font-size:23px;font-weight:900;color:#1e1b4b;text-align:left;">❓ "What's this?"</div>
          <div class="fd" style="background:#fff;border:2.5px solid #059669;border-radius:11px;padding:6px 11px;font-size:20px;font-weight:900;color:#065f46;text-align:left;"><span class="ab-ans" style="color:#0284c7;">🅱️</span> "It's a / an ________!"</div>
        </div>
        <div class="card" style="border-color:#0284c7;background:#e0f2fe;align-items:stretch;gap:7px;padding:10px 14px;">
          <div style="display:flex;justify-content:space-between;align-items:center;"><span class="fd" style="background:#0284c7;color:#fff;font-weight:900;font-size:13.5px;padding:2px 10px;border-radius:8px;">2️⃣ Point to 2+ things</span><span class="ab-ask fd" style="background:#d97706;color:#fff;font-weight:900;font-size:12.5px;padding:2px 9px;border-radius:8px;">🅰️ asks</span></div>
          <div class="fd" style="font-size:23px;font-weight:900;color:#1e1b4b;text-align:left;">❓ "What are these?"</div>
          <div class="fd" style="background:#fff;border:2.5px solid #0284c7;border-radius:11px;padding:6px 11px;font-size:20px;font-weight:900;color:#0c4a6e;text-align:left;"><span class="ab-ans" style="color:#0284c7;">🅱️</span> "They're ________s!"</div>
        </div>
        <div class="card" style="border-color:#db2777;background:#fdf2f8;align-items:stretch;gap:7px;padding:10px 14px;">
          <div style="display:flex;justify-content:space-between;align-items:center;"><span class="fd" style="background:#db2777;color:#fff;font-weight:900;font-size:13.5px;padding:2px 10px;border-radius:8px;">3️⃣ Count on desk</span><span class="ab-ask fd" style="background:#d97706;color:#fff;font-weight:900;font-size:12.5px;padding:2px 9px;border-radius:8px;">🅰️ asks</span></div>
          <div class="fd" style="font-size:23px;font-weight:900;color:#1e1b4b;text-align:left;">❓ "How many ____s?"</div>
          <div class="fd" style="background:#fff;border:2.5px solid #db2777;border-radius:11px;padding:6px 11px;font-size:20px;font-weight:900;color:#9d174d;text-align:left;"><span class="ab-ans" style="color:#0284c7;">🅱️</span> "There are [number] ____s!"</div>
        </div>
        <div class="card" style="border-color:#d97706;background:#fef3c7;align-items:stretch;gap:7px;padding:10px 14px;">
          <div style="display:flex;justify-content:space-between;align-items:center;"><span class="fd" style="background:#d97706;color:#fff;font-weight:900;font-size:13.5px;padding:2px 10px;border-radius:8px;">4️⃣ Look in bag</span><span class="ab-ask fd" style="background:#d97706;color:#fff;font-weight:900;font-size:12.5px;padding:2px 9px;border-radius:8px;">🅰️ asks</span></div>
          <div class="fd" style="font-size:23px;font-weight:900;color:#1e1b4b;text-align:left;">❓ "What's in your bag?"</div>
          <div class="fd" style="background:#fff;border:2.5px solid #d97706;border-radius:11px;padding:6px 11px;font-size:20px;font-weight:900;color:#78350f;text-align:left;"><span class="ab-ans" style="color:#0284c7;">🅱️</span> "I've got a / an ________!"</div>
        </div>
      </div>
      <div class="banner" style="background:#fef3c7;border-color:#f59e0b;justify-content:center;padding:5px 12px;">
        <span class="fd" style="font-size:16px;font-weight:900;color:#78350f;">👂 Didn't hear? Say: <u style="color:#db2777;">"Can you say that again, please?"</u></span>
      </div>
    </section>

    <!-- SLIDE 10: GOODBYE SONG & WRAP-UP (EMBEDDED CUSTOM GOODBYE MP3!) -->
    <section class="slide" data-step="7. Goodbye Chant &amp; Wrap-Up" data-target="3 min · Wrap-Up">
      <h2 class="fd" style="text-align:center;font-size:28px;color:#1e1b4b;">🎉 Amazing Work, Class IV C!</h2>
      <div class="g3" style="flex:none;">
        <div class="card" style="background:#10b981;border-color:#047857;color:#fff;padding:10px;"><div style="font-size:34px;">🧹</div><b class="fd" style="font-size:20px;">Tidy Up!</b></div>
        <div class="card" style="background:#fbbf24;border-color:#d97706;color:#0f172a;padding:10px;"><div style="font-size:34px;">⭐</div><b class="fd" style="font-size:20px;">Super Q&amp;A!</b></div>
        <div class="card" style="background:#0ea5e9;border-color:#0369a1;color:#fff;padding:10px;"><div style="font-size:34px;">📖</div><b class="fd" style="font-size:20px;">Bring Book Friday!</b></div>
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
