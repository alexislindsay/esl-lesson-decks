"""Build 100% zero-Wi-Fi 11-slide Smartboard HTML5 deck for Year 2 'Goldie Loves Gold!' (School split into 2 slides!)."""

import base64
from pathlib import Path
from goldie_scripts import JS
from goldie_styles import CSS

BASE_DIR = Path(__file__).resolve().parent
STORY_DIR = BASE_DIR / "assets" / "story"
FC_DIR = BASE_DIR / "assets" / "flashcards"
SHARED_AUDIO = BASE_DIR.parent / "fun-skills-2-my-school-bag" / "assets"
OUT_HTML = BASE_DIR / "Year2_Goldie_Loves_Gold_OFFLINE.html"


def _uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def _audio_bar(slot: str, label: str, yt_url: str = "") -> str:
    yt_btn = f'<a href="{yt_url}" target="_blank" class="fd" style="background:#dc2626;color:#fff;font-weight:800;font-size:12px;padding:5px 10px;border-radius:9px;text-decoration:none;white-space:nowrap;">▶ YouTube ↗</a>' if yt_url else ""
    return (
        f'<div class="audio-bar">'
        f'<button id="btn-{slot}" class="song-btn" onclick="toggleSong(\'{slot}\')">▶ {label} (Offline)</button>'
        f'<div class="scrub" onclick="seekSong(event,\'{slot}\')"><div id="fill-{slot}" class="scrub-fill"></div></div>'
        f'<span id="time-{slot}" style="font-size:12px;font-weight:800;color:#fde68a;">0:00</span>{yt_btn}</div>'
    )


def _talk_svg(col: str, flip: bool = False) -> str:
    tr = ' transform="translate(130,0) scale(-1,1)"' if flip else ""
    return (
        f'<svg style="width:94px;height:68px;flex-shrink:0;" viewBox="0 0 130 92" aria-hidden="true"><g{tr}>'
        f'<path d="M22 86 C22 68 32 62 40 60 L40 53 C30 50 24 41 24 30 C24 15 36 6 51 6 C65 6 75 16 75 29 '
        f'L80 35 C81 37 79 39 76 39 L74 39 L74 44 L66 46 L74 49 L73 54 C72 58 66 60 58 60 L58 62 C68 65 76 72 76 86 Z" '
        f'fill="{col}" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>'
        f'<line x1="88" y1="32" x2="114" y2="20" stroke="#fef08a" stroke-width="5.5" stroke-linecap="round"/>'
        f'<line x1="90" y1="45" x2="120" y2="45" stroke="#fef08a" stroke-width="5.5" stroke-linecap="round"/>'
        f'<line x1="88" y1="58" x2="114" y2="70" stroke="#fef08a" stroke-width="5.5" stroke-linecap="round"/>'
        f'</g></svg>'
    )


def _story_slide(num: int, title: str, mins: str, img_uri: str, text_html: str) -> str:
    return f"""
    <section class="slide" data-step="Story · Part {num} of 5: {title}">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <div style="display:flex;align-items:center;gap:10px;">
          <span class="fd" style="background:#d97706;color:#fff;font-weight:800;font-size:13px;padding:3px 12px;border-radius:999px;">📖 Story · {num} / 5</span>
          <h1 style="font-size:28px;color:#0f172a;">{title}</h1>
        </div>
        <span style="font-size:13px;font-weight:900;color:#b45309;">{mins}</span>
      </div>
      <div class="g2">
        <div class="card" style="background:#fef3c7;border-color:#f59e0b;padding:8px;"><img class="story-img" src="{img_uri}" alt="{title}"/></div>
        <div style="display:flex;flex-direction:column;justify-content:space-between;gap:12px;min-height:0;">
          <div class="card" style="flex:1;padding:18px 22px;border-color:#fde68a;text-align:left;align-items:flex-start;"><p class="fd" style="font-size:23px;line-height:1.5;color:#1e293b;">{text_html}</p></div>
          <button class="gold-btn" onclick="goldSparkle()">✨ Shout: GOLD! ✨</button>
        </div>
      </div>
    </section>"""


def main():
    hello_uri = _uri(SHARED_AUDIO / "hello_chant.mp3", "audio/mpeg")
    goodbye_uri = _uri(SHARED_AUDIO / "goodbye_chant.mp3", "audio/mpeg")
    hello_vid_uri = _uri(BASE_DIR / "assets" / "hello_song.mp4", "video/mp4")
    goodbye_vid_uri = _uri(BASE_DIR / "assets" / "goodbye_song.mp4", "video/mp4")
    craft_gif_uri = _uri(BASE_DIR / "assets" / "draw_crayon_craft.gif", "image/gif")
    s_imgs = {k: _uri(STORY_DIR / f"{k}.jpg", "image/jpeg") for k in [
        "goldie_1_morning", "goldie_2a_school_snowman", "goldie_2b_school_snack", "goldie_3_tree", "goldie_4_santa"
    ]}
    fc_items = [
        ("gold", "GOLD", "#d97706"), ("star", "STAR", "#f59e0b"), ("snowman", "SNOWMAN", "#0284c7"),
        ("tree", "TREE", "#16a34a"), ("santa", "SANTA", "#dc2626"), ("bell", "BELL", "#b45309"),
    ]
    fc_html = "".join(
        f'<button class="xmas-card" style="border-color:{col};" data-word="{lbl}" onclick="tapXmas(this)">'
        f'<img src="{_uri(FC_DIR / f"{k}.jpg", "image/jpeg")}" alt="{lbl}"/>'
        f'<span class="xlbl fd" style="font-size:21px;font-weight:800;color:#0f172a;">{lbl}</span></button>'
        for k, lbl, col in fc_items
    )

    agenda_tiles = "".join(
        f'<button onclick="goTo({idx})" class="card" style="flex-direction:row;justify-content:flex-start;gap:10px;padding:10px;border-color:{c};background:#fff;">'
        f'<span style="font-size:26px;">{ico}</span><div style="text-align:left;"><div class="fd" style="font-size:15px;font-weight:800;">{t}</div>'
        f'<div style="font-size:11.5px;font-weight:900;color:{c};">{m}</div></div></button>'
        for idx, ico, t, m, c in [
            (0, "👋", "1. Hello & Monday", "6 min", "#dc2626"), (1, "🧝", "2. Elf Greeting", "5 min", "#2563eb"),
            (2, "✨", "3. Goldie Story (5 Parts)", "13 min", "#d97706"), (7, "👉", "4. Point & Play", "9 min", "#059669"),
            (9, "🖍️", "5. Big Crayon Craft", "17 min", "#7c3aed"), (10, "⭐", "6. Goodbye", "5 min", "#e11d48"),
        ]
    )

    st_slides = "".join([
        _story_slide(1, "Meet Goldie!", "11–13 Min", s_imgs["goldie_1_morning"],
            '"Hi! I\'m <b>Goldie</b>, and I love <span class=\'gold-word\'>GOLD</span>!<br/><br/>In the morning, I eat honey <span class=\'gold-word\'>gold</span> jam on toasted <span class=\'gold-word\'>gold</span> bread, and I put a <span class=\'gold-word\'>gold</span> bow right on my head!"'),
        _story_slide(2, "Goldie at School (Snowman!)", "13–16 Min", s_imgs["goldie_2a_school_snowman"],
            '"At school, we all drew a snowy white <span class=\'v-pill\'>⛄ snowman</span> and I gave mine a <span class=\'gold-word\'>gold</span> hat with <span class=\'gold-word\'>gold</span> buttons too!<br/><br/>I like <span class=\'gold-word\'>gold</span> so much there was nothing else I could do!"'),
        _story_slide(3, "Goldie at School (Snack &amp; Bag!)", "16–19 Min", s_imgs["goldie_2b_school_snack"],
            '"Even at snack, I eat chocolate that looks like <span class=\'gold-word\'>gold</span> bars!<br/><br/>And I have a <span class=\'gold-word\'>gold</span> bag for all my school books — all filled with <span class=\'gold-word\'>gold</span> <span class=\'v-pill\'>⭐ stars</span>!"'),
        _story_slide(4, "The Christmas Tree!", "19–22 Min", s_imgs["goldie_3_tree"],
            '"I\'m so happy, this year Mom and Dad covered our <span class=\'v-pill\'>🎄 Christmas tree</span> in <span class=\'gold-word\'>gold</span> jingle <span class=\'v-pill\'>🔔 bells</span>, and all our <span class=\'v-pill\'>🎁 presents</span> have <span class=\'gold-word\'>gold</span> ribbon and <span class=\'gold-word\'>gold</span> wrapping as well!"'),
        _story_slide(5, "Dear Santa...", "22–24 Min", s_imgs["goldie_4_santa"],
            '"I like <span class=\'gold-word\'>gold</span>, but I really love <span class=\'v-pill\'>🎁 presents</span> too!<br/><br/>I hope this year <span class=\'v-pill\'>🎅 Santa</span> brings me <span class=\'gold-word\'>gold</span> shoes with <span class=\'gold-word\'>gold</span> <span class=\'v-pill\'>🔔 bells</span> like the ones on the <span class=\'v-pill\'>🎄 Christmas tree</span>.<br/><br/>They\'ll match my <span class=\'gold-word\'>gold</span> dress and be so cute and comfy!"'),
    ])

    slides_html = f"""
    <!-- SLIDE 1: AGENDA + HELLO / DAYS -->
    <section class="slide active" data-step="1. Welcome &amp; Monday Plan (6 min)">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <div><h1 style="font-size:28px;color:#0f172a;">🎄 Welcome to English! — Goldie Loves Gold!</h1>
        <p style="font-size:13px;font-weight:800;color:#b45309;">Year 2 · Monday, 14 December · 55 Minutes</p></div>
        <span class="fd" style="background:#fef3c7;border:2px solid #f59e0b;color:#78350f;font-weight:800;padding:4px 12px;border-radius:12px;">🌟 TODAY IS MONDAY!</span>
      </div>
      <div class="g2">
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;">{agenda_tiles}</div>
        <div class="card" style="align-items:stretch;justify-content:space-between;padding:10px;gap:8px;">
          <div style="display:flex;gap:6px;">
            <button id="tab-hello" onclick="switchTab('hello')" class="fd" style="flex:1;padding:7px;border-radius:10px;background:#dc2626;color:#fff;font-weight:800;">🎵 Hello Song</button>
            <button id="tab-days" onclick="switchTab('days')" class="fd" style="flex:1;padding:7px;border-radius:10px;background:#e2e8f0;color:#334155;font-weight:800;">📅 Days of the Week</button>
          </div>
          <div id="pan-hello" style="flex:1;display:flex;flex-direction:column;gap:6px;min-height:0;">
            <video controls playsinline preload="metadata" src="{hello_vid_uri}" style="width:100%;flex:1;min-height:0;border-radius:12px;background:#000;object-fit:contain;"></video>
            <div style="text-align:center;font-size:11.5px;font-weight:800;color:#475569;">Super Simple Songs · "Hello!" (100% Offline MP4!)</div>
          </div>
          <div id="pan-days" style="flex:1;display:none;flex-direction:column;gap:6px;min-height:0;">
            <div class="fd" style="background:#fde047;color:#713f12;font-weight:800;padding:5px;border-radius:10px;text-align:center;">🌟 TODAY IS MONDAY! 🌟</div>
            <iframe style="width:100%;flex:1;border:none;border-radius:12px;background:#0f172a;" src="https://www.youtube.com/embed/70arjDLn0_g" title="Days Of The Week" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 2: HALF-AND-HALF GREETING (FACING SHOUTING HEADS!) -->
    <section class="slide" data-step="2. Half-and-Half Greeting (5 min)">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <h1 style="font-size:28px;">🧝 Half-and-Half Greeting!</h1>
        <span id="g-badge" class="fd" style="background:#fef3c7;border:2px solid #f59e0b;color:#78350f;font-weight:800;padding:5px 14px;border-radius:12px;">🎤 Ready!</span>
      </div>
      <div class="g2">
        <div id="g-left" class="card" style="background:#2563eb;border-color:#93c5fd;color:#fff;gap:10px;">
          <div style="display:flex;align-items:center;justify-content:center;gap:14px;width:100%;">
            <span class="fd" style="background:rgba(255,255,255,.22);padding:4px 14px;border-radius:999px;font-weight:900;font-size:18px;">⬅️ A</span>
            {_talk_svg('#1d4ed8', False)}
          </div>
          <div class="fd" style="font-size:34px;font-weight:800;line-height:1.25;">"Hello, hello!<br/>How are you?"</div>
          <div style="font-size:14px;font-weight:800;">Wave your hands! 👋</div>
        </div>
        <div id="g-right" class="card" style="background:#059669;border-color:#6ee7b7;color:#fff;gap:10px;">
          <div style="display:flex;align-items:center;justify-content:center;gap:14px;width:100%;">
            {_talk_svg('#047857', True)}
            <span class="fd" style="background:rgba(255,255,255,.22);padding:4px 14px;border-radius:999px;font-weight:900;font-size:18px;">B ➡️</span>
          </div>
          <div class="fd" style="font-size:34px;font-weight:800;line-height:1.25;">"I'm fine, thank you!<br/>How about you?"</div>
          <div style="font-size:14px;font-weight:800;">Thumbs up! 👍</div>
        </div>
      </div>
      <div style="display:flex;justify-content:center;gap:12px;">
        <button onclick="setGreetMode('loud')" class="fd" style="background:#f59e0b;color:#fff;font-weight:800;font-size:17px;padding:9px 22px;border-radius:14px;">📢 LOUD!</button>
        <button onclick="swapGreet()" class="fd" style="background:#2563eb;color:#fff;font-weight:800;font-size:17px;padding:9px 22px;border-radius:14px;">🔄 SWAP SIDES!</button>
        <button onclick="setGreetMode('whisper')" class="fd" style="background:#7c3aed;color:#fff;font-weight:800;font-size:17px;padding:9px 22px;border-radius:14px;">🤫 WHISPER!</button>
      </div>
    </section>

    {st_slides}

    <!-- SLIDE 8: POINT TO THE CHRISTMAS WORD (WITH CUSTOM FLASHCARDS!) -->
    <section class="slide" data-step="4. Point to the Christmas Word! (6 min)">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <div><h1 style="font-size:26px;">👉 Point to the Christmas Word!</h1><p style="font-size:13px;font-weight:800;color:#047857;">Feet glued to the floor — stand up &amp; POINT!</p></div>
        <span id="xmas-ban" class="fd" style="background:#fef3c7;border:2px solid #f59e0b;color:#78350f;font-weight:800;padding:5px 14px;border-radius:12px;">Tap any card or roll! 🎲</span>
      </div>
      <div class="g3x2">{fc_html}</div>
      <div style="display:flex;justify-content:center;gap:10px;">
        <button onclick="randXmas()" class="fd" style="background:#f59e0b;color:#fff;font-weight:800;font-size:15px;padding:7px 18px;border-radius:12px;">🎲 Spotlight Random</button>
        <button onclick="hideXmas()" class="fd" style="background:#7c3aed;color:#fff;font-weight:800;font-size:15px;padding:7px 18px;border-radius:12px;">🙈 Hide One (What's Missing?)</button>
        <button onclick="showAllXmas()" class="fd" style="background:#059669;color:#fff;font-weight:800;font-size:15px;padding:7px 18px;border-radius:12px;">👁️ Show All</button>
      </div>
    </section>

    <!-- SLIDE 9: SHOW ME THE COLOUR! -->
    <section class="slide" data-step="4B. Show Me the Colour! (3 min)">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <div><h1 style="font-size:26px;">🎨 Show Me the Colour!</h1><p style="font-size:13px;font-weight:800;color:#1d4ed8;">Hold up a crayon or point from your desk!</p></div>
        <button onclick="randCol()" class="fd" style="background:#2563eb;color:#fff;font-weight:800;font-size:16px;padding:7px 18px;border-radius:12px;">🎲 Random Colour</button>
      </div>
      <div class="g3x2">
        <button onclick="openCol(0)" class="col-btn" style="background:#dc2626;color:#fff;">RED</button>
        <button onclick="openCol(1)" class="col-btn" style="background:#2563eb;color:#fff;">BLUE</button>
        <button onclick="openCol(2)" class="col-btn" style="background:#16a34a;color:#fff;">GREEN</button>
        <button onclick="openCol(3)" class="col-btn" style="background:#facc15;color:#1e293b;">YELLOW</button>
        <button onclick="openCol(4)" class="col-btn" style="background:#fff;color:#0f172a;border-color:#cbd5e1;">WHITE</button>
        <button onclick="openCol(5)" class="col-btn" style="background:linear-gradient(135deg,#b45309,#f59e0b,#fef08a,#d97706);color:#451a03;">✨ GOLD ✨</button>
      </div>
      <div id="col-ov" class="col-overlay" onclick="closeCol()">
        <div class="fd" style="font-size:28px;font-weight:800;opacity:.9;">Show me...</div>
        <div id="col-name" class="fd" style="font-size:78px;font-weight:900;">RED!</div>
        <div style="margin-top:16px;background:rgba(0,0,0,.25);color:#fff;padding:6px 18px;border-radius:999px;font-weight:800;">Tap anywhere to go back</div>
      </div>
    </section>

    <!-- SLIDE 10: BIG CRAYON CRAFT + 15M TIMER -->
    <section class="slide" data-step="5. My Favourite Colour Crayon! (17 min)">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <h1 style="font-size:27px;">🖍️ My Favourite Colour Crayon!</h1>
        <span class="fd" style="background:#fef3c7;border:2px solid #f59e0b;color:#78350f;font-weight:800;padding:5px 14px;border-radius:12px;">✨ Goldie likes GOLD! What colour do YOU like?</span>
      </div>
      <div style="display:grid;grid-template-columns:1.25fr 1fr;gap:14px;flex:1;min-height:0;">
        <div class="card" style="border-color:#7c3aed;background:#faf5ff;padding:8px;">
          <img src="{craft_gif_uri}" alt="Hand modelling crayon colouring and writing" style="width:100%;height:100%;max-height:310px;object-fit:contain;border-radius:14px;"/>
        </div>
        <div style="display:flex;flex-direction:column;gap:10px;justify-content:space-between;">
          <div class="card" style="flex:1;flex-direction:row;border-color:#fb7185;gap:12px;padding:10px 16px;"><span style="font-size:36px;">🖍️</span><h2 style="font-size:21px;text-align:left;">1. Colour your crayon!</h2></div>
          <div class="card" style="flex:1;flex-direction:row;border-color:#60a5fa;gap:12px;padding:10px 16px;"><span style="font-size:36px;">✏️</span><h2 style="font-size:21px;text-align:left;">2. Write: Hi! I'm ___! I like ___!</h2></div>
          <div class="card" style="flex:1;flex-direction:row;border-color:#34d399;gap:12px;padding:10px 16px;"><span style="font-size:36px;">👋</span><h2 style="font-size:21px;text-align:left;">3. Say "Hello, I'm ___!"</h2></div>
        </div>
      </div>
      <div style="background:#0f172a;color:#fff;border-radius:16px;padding:10px 16px;display:flex;align-items:center;justify-content:space-between;gap:12px;">
        <div style="display:flex;align-items:center;gap:10px;"><span style="font-size:24px;">⏱️</span><span id="craft-disp" class="fd" style="font-size:28px;font-weight:800;color:#fde68a;">15:00</span></div>
        <div style="display:flex;gap:8px;">
          <button id="craft-btn" onclick="toggleCraft()" class="fd" style="background:#f59e0b;color:#fff;font-weight:800;font-size:15px;padding:7px 16px;border-radius:10px;">▶ Start 15m</button>
          <button onclick="resetCraft()" class="fd" style="background:#334155;color:#fff;font-weight:800;font-size:15px;padding:7px 12px;border-radius:10px;">↺</button>
        </div>
      </div>
    </section>

    <!-- SLIDE 11: TIDY UP & GOODBYE -->
    <section class="slide" data-step="6. Tidy Up &amp; Goodbye! (5 min)">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <h1 style="font-size:28px;">🎉 Great Job, Year 2!</h1>
        <div style="display:flex;gap:8px;"><span class="fd" style="background:#d1fae5;color:#065f46;padding:4px 12px;border-radius:999px;font-weight:800;">🧹 Tidy Up</span><span class="fd" style="background:#fef3c7;color:#78350f;padding:4px 12px;border-radius:999px;font-weight:800;">⭐ Stickers</span><span class="fd" style="background:#dbeafe;color:#1e40af;padding:4px 12px;border-radius:999px;font-weight:800;">👋 Goodbye!</span></div>
      </div>
      <video controls playsinline preload="metadata" src="{goodbye_vid_uri}" style="width:100%;flex:1;min-height:0;border:4px solid #fbbf24;border-radius:20px;background:#000;object-fit:contain;"></video>
      <div style="text-align:center;font-size:13px;font-weight:800;color:#64748b;">Super Simple Songs · "Bye Bye Goodbye!" (100% Offline MP4!)</div>
    </section>
    """

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/><meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Year 2 English · Goldie Loves Gold! (55 Min · Offline Ready)</title>
  <style>{CSS}</style>
</head>
<body>
  <audio id="audio-hello" preload="auto" src="{hello_uri}"></audio>
  <audio id="audio-goodbye" preload="auto" src="{goodbye_uri}"></audio>
  <button id="side-prev" class="side-nav left" onclick="changeSlide(-1)">◀</button>
  <button id="side-next" class="side-nav right" onclick="changeSlide(1)">▶</button>
  <div class="app"><div class="deck">
    <header class="top-bar"><div class="top-row">
      <div class="pill-box">
        <span style="font-size:11px;font-weight:900;color:#b45309;">55m</span>
        <span id="t-disp" class="fd" style="font-size:16px;font-weight:800;width:48px;text-align:center;">55:00</span>
        <button id="t-btn" onclick="toggleTimer()" class="fd" style="background:#d97706;color:#fff;font-weight:800;font-size:12px;padding:4px 9px;border-radius:7px;">▶ Start</button>
        <button onclick="resetTimer()" style="background:#e2e8f0;font-weight:800;font-size:12px;padding:4px 7px;border-radius:7px;">↺</button>
      </div>
      <div style="display:flex;align-items:center;gap:7px;">
        <button id="prev-btn" onclick="changeSlide(-1)" class="fd" style="background:#fff;border:2px solid #94a3b8;font-weight:800;font-size:13px;padding:5px 11px;border-radius:10px;">◀ PREV</button>
        <div style="display:flex;flex-direction:column;align-items:center;">
          <span id="counter" class="fd" style="font-size:12px;font-weight:800;color:#b45309;">1 / 11</span>
          <div id="slide-dots" style="display:flex;gap:5px;margin-top:2px;"></div>
        </div>
        <button id="next-btn" onclick="changeSlide(1)" class="fd" style="background:#d97706;color:#fff;font-weight:800;font-size:13px;padding:5px 14px;border-radius:10px;">NEXT ▶</button>
      </div>
      <span id="hdr-step" class="fd" style="font-size:13px;font-weight:800;color:#1e293b;">1. Welcome &amp; Monday Plan</span>
    </div><div class="prog-track"><div id="prog-fill" class="prog-fill" style="width:100%;"></div></div></header>
    <main class="stage">{slides_html}</main>
  </div></div>
  <script>{JS}</script>
</body>
</html>"""

    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"Generated {OUT_HTML.name} ({OUT_HTML.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
