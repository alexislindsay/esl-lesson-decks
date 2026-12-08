"""Slides 6-10: NEW School Bag Vocab Intro, 30s Flip-Card Game, Draw GIF, Stand Up & Goodbye."""

from bag_slides_p1 import audio_bar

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


def build_slides_part2(draw_gif_uri: str) -> str:
    vocab_cards_html = "".join(
        f'<button class="vocab-card" onclick="highlightVocab(this)">'
        f'<span class="vocab-ico">{ico}</span>'
        f'<span class="f-disp vocab-word">{word}</span></button>'
        for ico, word in BAG_ITEMS
    )

    flip_cards_html = "".join(
        f'<button class="flip-card" onclick="flipBagCard(this)" aria-label="Flip card {word}">'
        f'<div class="flip-inner">'
        f'<div class="flip-face flip-front"><span class="tap-dot">?</span><span class="front-ico">{ico}</span></div>'
        f'<div class="flip-face flip-back"><span class="back-chk">✅</span><span class="back-ico">{ico}</span><span class="back-word">{word}</span></div>'
        f'</div></button>'
        for ico, word in BAG_ITEMS
    )

    return f"""
    <!-- SLIDE 6: MEET MY SCHOOL BAG! (NEW! TARGET LANGUAGE INTRO BEFORE GAME) -->
    <section class="slide" data-step="Step 4A: Meet My School Bag!" data-target="4 min · 35→31 min left">
      <div class="banner" style="background:#fef3c7;border-color:#f59e0b;">
        <div style="display:flex;align-items:center;gap:10px;">
          <span style="font-size:34px;">🎒</span>
          <div>
            <h2 style="font-size:24px;color:#78350f;">Meet My School Bag!</h2>
            <p style="font-size:13px;font-weight:800;color:#92400e;">Listen, repeat &amp; hold it up! (Tap any card to spotlight)</p>
          </div>
        </div>
        <span class="f-disp" style="background:#f59e0b;color:#fff;font-weight:800;font-size:13px;padding:6px 12px;border-radius:10px;">
          🗣️ Repeat!
        </span>
      </div>
      <div class="grid-3">{vocab_cards_html}</div>
    </section>

    <!-- SLIDE 7: 30-SECOND BAG BRAINSTORM (3D FLIP-OVER PICTURE CARDS!) -->
    <section class="slide" data-step="Step 4B: 30-Second Bag Brainstorm" data-target="5 min · 31→26 min left">
      <div class="banner" style="background:#e0f2fe;border-color:#38bdf8;">
        <div style="display:flex;align-items:center;gap:10px;">
          <span style="font-size:34px;">⏱️</span>
          <div>
            <h2 style="font-size:24px;color:#0c4a6e;">30-Second Bag Brainstorm!</h2>
            <p style="font-size:13px;font-weight:800;color:#0369a1;">Shout it out! Tap the picture to flip &amp; check the word!</p>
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

    <!-- SLIDE 8: 1. DRAW! MY SCHOOL BAG (EMBEDDED BROWN-HAND ANIMATED GIF!) -->
    <section class="slide" data-step="Step 5: 1. DRAW! My School Bag" data-target="15 min · 26→11 min left">
      <div class="notebook">
        <div style="display:flex;align-items:center;justify-content:space-between;">
          <div style="display:flex;align-items:center;gap:12px;">
            <span class="f-disp" style="background:#7c3aed;color:#fff;font-weight:800;font-size:22px;padding:5px 18px;border-radius:999px;">1. DRAW! ✏️</span>
            <h2 style="font-size:26px;color:#3b0764;">My School Bag</h2>
          </div>
          <span class="f-disp" style="background:#f3e8ff;color:#6b21a8;font-weight:800;font-size:13px;padding:4px 12px;border-radius:10px;border:1.5px solid #d8b4fe;">15 min</span>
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

    <!-- SLIDE 9: STAND UP IF IT'S TRUE! -->
    <section class="slide" data-step="Step 6: Stand Up If It's True!" data-target="7 min · 11→4 min left">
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

    <!-- SLIDE 10: GOODBYE & PACK UP! -->
    <section class="slide" data-step="Step 7: Goodbye &amp; Pack Up!" data-target="4 min · 4→0 min left">
      <h2 style="text-align:center;font-size:32px;color:#312e81;">👋 Goodbye &amp; Pack Up!</h2>
      <div style="flex:1;background:#fff;border:4px solid #818cf8;border-radius:24px;padding:14px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:8px;">
        <div class="f-disp" style="background:#fbbf24;color:#0f172a;font-weight:800;font-size:20px;padding:5px 20px;border-radius:999px;">🥁 "1, 2, 3, let's go!"</div>
        <div class="f-disp" style="font-size:34px;font-weight:800;color:#1e1b4b;line-height:1.25;">"Goodbye, goodbye,<br/>hope to see you next time!" 👋</div>
      </div>
      {audio_bar('goodbye', 'Goodbye Song', 'Goodbye Chant Song')}
      <div class="grid-2">
        <div class="f-disp" style="background:#10b981;color:#fff;border-radius:16px;padding:10px;text-align:center;font-weight:800;font-size:21px;">🧹 Tidy Up!</div>
        <div class="f-disp" style="background:#0ea5e9;color:#fff;border-radius:16px;padding:10px;text-align:center;font-weight:800;font-size:21px;">📖 Bring Your Book on Friday!</div>
      </div>
    </section>
    """
