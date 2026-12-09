"""Build 100% zero-Wi-Fi Smartboard HTML5 deck for Classes III A & III B · Fun Skills 1 · Meet Bobbie!"""

import base64
import json
from pathlib import Path
from agenda_scripts import JS
from agenda_styles import CSS
from bobbie_anim_gen import build_favourites_gif

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
OUT_HTML = BASE_DIR / "Classes_III_A_B_Fun_Skills_1_Meet_Bobbie_OFFLINE.html"

SLIDE_TITLES = [
    "Today's English Plan (55 Min)",
    "Step 1: Hello, Everyone! (5 min)",
    "Step 2: Pass the Elf! (8 min)",
    "Step 3: Actions, Colours & Felt Fruits! (7 min)",
    "Step 4: Meet Bobbie! Worksheet Page 1 (15 min)",
    "Step 5: Fruits & Favourites! Worksheet Page 2 (15 min)",
    "Early Finishers: Show a Partner!",
    "Step 6: Goodbye, Everyone! (5 min)",
]


def _uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def _song_ribbon(key: str, label: str) -> str:
    return (
        f'<div id="bar-{key}" class="song-bar">'
        f'<button id="btn-{key}" class="song-btn" onclick="toggleSong(\'{key}\')">▶ Play {label}</button>'
        f'<button class="song-rst" onclick="restartSong(\'{key}\')" title="Restart">↺</button>'
        f'<div class="scrub-bar" onclick="seekSong(event,\'{key}\')"><div id="fill-{key}" class="scrub-fill"></div></div>'
        f'<span id="time-{key}" class="song-time">0:00</span>'
        f'</div>'
    )


def main():
    hand_path = BASE_DIR.parent / "fun-skills-2-my-school-bag" / "assets" / "brown_hand_pencil.png"
    gif_path = build_favourites_gif(hand_path, ASSETS_DIR / "draw_4_favourites.gif")
    draw_gif_uri = _uri(gif_path, "image/gif")
    slides = [
        {"title": title, "img": _uri(ASSETS_DIR / "slides" / f"slide_{i:02d}.jpg", "image/jpeg")}
        for i, title in enumerate(SLIDE_TITLES, 1)
    ]
    hello_uri = _uri(ASSETS_DIR / "hello_chant.mp3", "audio/mpeg")
    goodbye_uri = _uri(ASSETS_DIR / "goodbye_chant.mp3", "audio/mpeg")
    slides_json = json.dumps(slides, ensure_ascii=False)
    gif_json = json.dumps(draw_gif_uri)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Classes III A &amp; III B · Fun Skills 1 · First English Lesson Agenda (100% Offline)</title>
  <style>{CSS}</style>
</head>
<body>
  <audio id="audio-hello" preload="auto" src="{hello_uri}"></audio>
  <audio id="audio-goodbye" preload="auto" src="{goodbye_uri}"></audio>

  <div class="viewport">
    <button id="side-prev" class="side-nav left" onclick="changeSlide(-1)" aria-label="Previous Slide">◀</button>
    <button id="side-next" class="side-nav right" onclick="changeSlide(1)" aria-label="Next Slide">▶</button>

    <div id="safe-zone" class="safe-zone">
      <div class="top-bar">
        <div class="top-row">
          <div class="dock-pill">
            <span id="timer-disp" style="font-size:17px;font-weight:800;width:50px;text-align:center;font-variant-numeric:tabular-nums;">55:00</span>
            <button id="timer-btn" onclick="toggleTimer()" style="background:#10b981;color:#fff;font-weight:800;font-size:12.5px;padding:5px 9px;border-radius:8px;">▶ Start</button>
            <button onclick="resetTimer()" style="background:#e2e8f0;color:#334155;font-weight:800;font-size:12.5px;padding:5px 7px;border-radius:8px;" title="Reset 55:00">↺</button>
          </div>
          <div style="display:flex;align-items:center;gap:8px;">
            <button id="prev-btn" onclick="changeSlide(-1)" style="background:#fff;border:2px solid #94a3b8;color:#1e293b;font-weight:800;font-size:14px;padding:6px 12px;border-radius:11px;">◀ PREV</button>
            <div style="display:flex;flex-direction:column;align-items:center;padding:0 3px;">
              <span id="counter" style="font-size:12.5px;font-weight:800;color:#4338ca;">Slide 1 / 8</span>
              <div id="slide-dots" style="display:flex;gap:5px;margin-top:2px;"></div>
            </div>
            <button id="next-btn" onclick="changeSlide(1)" style="background:#4f46e5;color:#fff;font-weight:800;font-size:14px;padding:6px 15px;border-radius:11px;">NEXT ▶</button>
            <button id="agenda-btn" onclick="toggleAgenda()" style="background:#f59e0b;color:#fff;font-weight:800;font-size:13px;padding:6px 11px;border-radius:11px;" title="Jump to Agenda Slide">📋 Agenda</button>
          </div>
          <div class="dock-pill" title="Scale">
            <button onclick="adjustZoom(-0.05)" style="background:#e2e8f0;color:#1e293b;font-weight:800;font-size:12.5px;padding:4px 8px;border-radius:8px;">A-</button>
            <button id="zoom-btn" onclick="setZoom(1.0)" style="background:#eef2ff;color:#3730a3;font-weight:800;font-size:12.5px;padding:4px 7px;border-radius:8px;">100%</button>
            <button onclick="adjustZoom(0.05)" style="background:#e2e8f0;color:#1e293b;font-weight:800;font-size:12.5px;padding:4px 8px;border-radius:8px;">A+</button>
          </div>
        </div>
        <div class="prog-track"><div id="prog-fill" class="prog-fill" style="width:100%;"></div></div>
      </div>

      {_song_ribbon('hello', 'Hello Song')}
      {_song_ribbon('goodbye', 'Goodbye Song')}

      <div class="stage-wrap">
        <div class="slide-frame">
          <img id="slide-img" class="slide-img" alt="Slide"/>
          <div id="hotspots"></div>
        </div>
      </div>
    </div>
  </div>

  <div id="gif-lightbox" class="gif-lightbox" onclick="if(event.target===this)closeGifLightbox()">
    <div class="gif-lightbox-box">
      <img src="{draw_gif_uri}" alt="Draw 4 Favourites Demo"/>
      <button class="gif-close" onclick="closeGifLightbox()">✕ Close</button>
    </div>
  </div>

  <script>const SLIDES = {slides_json};\nconst DRAW_GIF = {gif_json};\n{JS}</script>
</body>
</html>"""

    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"Generated {OUT_HTML} ({OUT_HTML.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
