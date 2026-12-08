"""Build the 100% offline Class IV C · Fun Skills 2 · Day 1: My School Bag Smart Board deck."""

import base64
from pathlib import Path
from bag_anim_gen import build_school_bag_gif
from bag_scripts import JS
from bag_slides_p1 import build_slides_part1
from bag_slides_p2 import build_slides_part2
from bag_styles import CSS

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
OUT_HTML = BASE_DIR / "Class_IV_C_Fun_Skills_2_My_School_Bag_OFFLINE.html"


def _data_uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def main():
    gif_path = build_school_bag_gif(
        ASSETS_DIR / "brown_hand_pencil.png",
        ASSETS_DIR / "draw_school_bag.gif",
    )
    draw_gif_uri = _data_uri(gif_path, "image/gif")
    hello_uri = _data_uri(ASSETS_DIR / "hello_chant.mp3", "audio/mpeg")
    goodbye_uri = _data_uri(ASSETS_DIR / "goodbye_chant.mp3", "audio/mpeg")
    slides_html = build_slides_part1() + build_slides_part2(draw_gif_uri)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Class IV C · Fun Skills 2 · Day 1: My School Bag (100% Offline Smart Board)</title>
  <style>{CSS}</style>
</head>
<body>
  <audio id="audio-hello" preload="auto" src="{hello_uri}"></audio>
  <audio id="audio-goodbye" preload="auto" src="{goodbye_uri}"></audio>

  <div class="viewport">
    <div id="safe-zone" class="safe-zone">
      <div class="top-bar">
        <div class="top-meta">
          <div style="display:flex;align-items:center;gap:8px;min-width:0;">
            <span class="tag-class f-disp">IV C · FS2</span>
            <span id="header-step-label" class="step-lbl f-disp">Today's English Plan</span>
          </div>
          <span id="header-target-time" class="target-pill f-disp">55 min total</span>
        </div>
        <div class="prog-track"><div id="timer-progress-bar" class="prog-fill" style="width:100%;"></div></div>
      </div>

      <main class="main-stage">{slides_html}</main>

      <footer class="dock">
        <div class="dock-pill">
          <span id="timer-display" class="f-disp" style="font-size:19px;font-weight:800;width:54px;text-align:center;font-variant-numeric:tabular-nums;">55:00</span>
          <button id="timer-toggle-btn" onclick="toggleMainTimer()" class="f-disp" style="background:#10b981;color:#fff;font-weight:800;font-size:13px;padding:6px 10px;border-radius:8px;">▶ Start</button>
          <button onclick="resetMainTimer()" style="background:#e2e8f0;color:#334155;font-weight:800;font-size:13px;padding:6px 8px;border-radius:8px;" title="Reset 55:00">↺</button>
        </div>
        <div style="display:flex;align-items:center;gap:8px;">
          <button id="prev-btn" onclick="changeSlide(-1)" class="f-disp" style="background:#fff;border:2px solid #94a3b8;color:#1e293b;font-weight:800;font-size:15px;padding:7px 14px;border-radius:12px;">◀ PREV</button>
          <div style="display:flex;flex-direction:column;align-items:center;padding:0 4px;">
            <span id="slide-counter-badge" class="f-disp" style="font-size:13px;font-weight:800;color:#4338ca;">Slide 1 / 10</span>
            <div id="slide-dots" style="display:flex;gap:6px;margin-top:3px;"></div>
          </div>
          <button id="next-btn" onclick="changeSlide(1)" class="f-disp" style="background:#4f46e5;color:#fff;font-weight:800;font-size:15px;padding:7px 18px;border-radius:12px;">NEXT ▶</button>
        </div>
        <div class="dock-pill" title="Adjust Smart Board Scale">
          <button onclick="adjustZoom(-0.05)" class="f-disp" style="background:#e2e8f0;color:#1e293b;font-weight:800;font-size:13px;padding:4px 9px;border-radius:8px;">A-</button>
          <button id="zoom-reset-btn" onclick="setZoom(1.0)" class="f-disp" style="background:#eef2ff;color:#3730a3;font-weight:800;font-size:13px;padding:4px 8px;border-radius:8px;">100%</button>
          <button onclick="adjustZoom(0.05)" class="f-disp" style="background:#e2e8f0;color:#1e293b;font-weight:800;font-size:13px;padding:4px 9px;border-radius:8px;">A+</button>
        </div>
      </footer>
    </div>
  </div>
  <script>{JS}</script>
</body>
</html>"""

    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"Generated {OUT_HTML} ({OUT_HTML.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
