"""Build 100% zero-Wi-Fi HTML5 Smartboard deck for Class IV C Day 2: My School Bag (110 Min)."""

import base64
from pathlib import Path
from day2_scripts import JS
from day2_slides_p1 import build_day2_slides_p1
from day2_slides_p2 import build_day2_slides_p2
from day2_styles import CSS

BASE_DIR = Path(__file__).resolve().parent
SHARED_ASSETS = BASE_DIR.parent / "fun-skills-2-my-school-bag" / "assets"
OUT_HTML = BASE_DIR / "Class_IV_C_Day2_My_School_Bag_OFFLINE.html"


def _uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def main():
    hello_uri = _uri(SHARED_ASSETS / "hello_chant.mp3", "audio/mpeg")
    goodbye_uri = _uri(SHARED_ASSETS / "goodbye_chant.mp3", "audio/mpeg")
    draw_gif_uri = _uri(SHARED_ASSETS / "draw_school_bag.gif", "image/gif")
    skit_vid_uri = _uri(BASE_DIR / "assets" / "thats_my_bag.mp4", "video/mp4")
    slides_html = build_day2_slides_p1(draw_gif_uri) + build_day2_slides_p2(skit_vid_uri)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Class IV C · Day 2: My School Bag (110 Min · 100% Offline)</title>
  <style>{CSS}</style>
</head>
<body>
  <audio id="audio-hello" preload="auto" src="{hello_uri}"></audio>
  <audio id="audio-goodbye" preload="auto" src="{goodbye_uri}"></audio>

  <button id="side-prev" class="side-nav left" onclick="changeSlide(-1)" aria-label="Previous">◀</button>
  <button id="side-next" class="side-nav right" onclick="changeSlide(1)" aria-label="Next">▶</button>

  <div class="app">
    <div class="deck">
      <header class="top-bar">
        <div class="top-row">
          <div class="pill-box">
            <button id="t-mode" onclick="cycleMode()" class="fd" style="background:#e0e7ff;color:#312e81;font-weight:800;font-size:12px;padding:4px 8px;border-radius:7px;">H1 · 55m</button>
            <span id="t-disp" class="fd" style="font-size:16px;font-weight:800;width:50px;text-align:center;">55:00</span>
            <button id="t-btn" onclick="toggleTimer()" class="fd" style="background:#10b981;color:#fff;font-weight:800;font-size:12px;padding:4px 9px;border-radius:7px;">▶ Start</button>
            <button onclick="resetTimer()" style="background:#e2e8f0;font-weight:800;font-size:12px;padding:4px 7px;border-radius:7px;">↺</button>
          </div>
          <div style="display:flex;align-items:center;gap:7px;">
            <button id="prev-btn" onclick="changeSlide(-1)" class="fd" style="background:#fff;border:2px solid #94a3b8;font-weight:800;font-size:13.5px;padding:5px 11px;border-radius:10px;">◀ PREV</button>
            <div style="display:flex;flex-direction:column;align-items:center;">
              <span id="counter" class="fd" style="font-size:12px;font-weight:800;color:#4338ca;">1 / 11</span>
              <div id="slide-dots" style="display:flex;gap:5px;margin-top:2px;"></div>
            </div>
            <button id="next-btn" onclick="changeSlide(1)" class="fd" style="background:#4f46e5;color:#fff;font-weight:800;font-size:13.5px;padding:5px 14px;border-radius:10px;">NEXT ▶</button>
          </div>
          <div style="display:flex;align-items:center;gap:6px;">
            <span id="hdr-step" class="fd" style="font-size:13px;font-weight:800;color:#1e293b;">Today's 2-Hour Plan</span>
            <span id="hdr-time" class="fd" style="font-size:12px;font-weight:800;color:#4f46e5;background:#eef2ff;padding:2px 8px;border-radius:7px;border:1.5px solid #c7d2fe;">110 Min</span>
          </div>
        </div>
        <div class="prog-track"><div id="prog-fill" class="prog-fill" style="width:100%;"></div></div>
      </header>
      <main class="stage">{slides_html}</main>
    </div>
  </div>
  <script>{JS}</script>
</body>
</html>"""

    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"Generated {OUT_HTML.name} ({OUT_HTML.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
