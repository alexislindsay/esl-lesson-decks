"""Assemble 100% offline zero-Wi-Fi HTML5 Smartboard deck for Classes III A & III B Day 2 (55 min)."""

import base64
from pathlib import Path

from iiiab_data import ASSETS, BASE_DIR
from iiiab_scripts import build_iiiab_js
from iiiab_slides import build_iiiab_slides
from iiiab_styles import IIIAB_CSS


def to_data_uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def build_html():
    hello_uri = to_data_uri(ASSETS / "hello_song.mp4", "video/mp4")
    t2_uri = to_data_uri(ASSETS / "track2_classroom.mp3", "audio/mpeg")
    gb_uri = to_data_uri(ASSETS / "goodbye_chant.mp3", "audio/mpeg")
    rasp_uri = to_data_uri(ASSETS / "raspberry.png", "image/png")
    t2_blank_uri = to_data_uri(ASSETS / "track2_blank.jpg", "image/jpeg")
    t2_ans_uri = to_data_uri(ASSETS / "track2_answers.jpg", "image/jpeg")
    nb_gif_uri = to_data_uri(ASSETS / "notebook_write.gif", "image/gif")
    nb_still_uri = to_data_uri(ASSETS / "notebook_still.png", "image/png")

    slides_html = build_iiiab_slides(hello_uri, rasp_uri, t2_blank_uri, t2_ans_uri, nb_gif_uri, nb_still_uri)
    js_code = build_iiiab_js(rasp_uri, t2_uri, gb_uri)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1.0"/>
<title>Classes III A &amp; III B · Day 2 — Bobbie Spelling Bank, ABC &amp; Missing Letters (55 Min)</title>
<style>{IIIAB_CSS}</style>
</head>
<body>
<div class="shell">
  <header class="topbar">
    <div class="top-l">
      <button onclick="goTo(0)" class="step-pill fd">🏠 Plan</button>
      <span id="top-step" class="step-pill fd" style="background:#f59e0b;color:#0f172a;">1 / 10</span>
      <span id="top-title" class="top-title fd">Today's 55-Min Plan!</span>
    </div>
    <div class="top-r">
      <div class="pill-box" style="background:#eef2ff;border-color:#6366f1;padding:3px 8px;" title="Auto-starts on Play Hello or Next Slide · Tap time to pause/resume">
        <span id="cls-dot" style="width:9px;height:9px;border-radius:50%;background:#94a3b8;display:inline-block;"></span>
        <button id="cls-clock" onclick="toggleClassClock()" class="fd" style="background:transparent;font-weight:900;font-size:14px;color:#1e1b4b;min-width:46px;">00:00</button>
        <button onclick="resetClassClock()" title="Reset class timer" style="background:#e2e8f0;font-weight:900;font-size:11px;padding:2px 6px;border-radius:6px;color:#334155;">↺</button>
      </div>
      <span id="top-target" class="fd" style="font-size:13px;font-weight:900;color:#475569;background:#f1f5f9;padding:4px 10px;border-radius:999px;">Wed 16 Dec · 55 min</span>
      <button onclick="openNotes()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:13px;padding:5px 12px;border-radius:10px;">📋 Teacher Notes</button>
    </div>
  </header>
  <div class="stage-wrap">
    <button class="nav-arrow" onclick="stepSlide(-1)" aria-label="Previous slide">◀</button>
    <main class="stage">{slides_html}</main>
    <button class="nav-arrow" onclick="stepSlide(1)" aria-label="Next slide">▶</button>
  </div>
</div>

<div id="notes-modal" class="modal-bg" onclick="if(event.target===this)closeNotes()">
  <div class="modal-card">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
      <h3 class="fd" style="font-size:20px;color:#312e81;">📋 Teacher Notes &amp; Pacing</h3>
      <button onclick="closeNotes()" class="fd" style="background:#e11d48;color:#fff;font-weight:900;padding:5px 12px;border-radius:9px;">✕ Close</button>
    </div>
    <p id="notes-body" style="font-size:17px;line-height:1.55;color:#1e293b;font-weight:600;"></p>
  </div>
</div>

<script>{js_code}</script>
</body>
</html>
"""
    out = BASE_DIR / "Classes_III_A_B_Day2_Bobbie_Spelling_OFFLINE.html"
    out.write_text(html, encoding="utf-8")
    print(f"Created {out.name} ({out.stat().st_size / (1024*1024):.2f} MB)")


if __name__ == "__main__":
    build_html()
