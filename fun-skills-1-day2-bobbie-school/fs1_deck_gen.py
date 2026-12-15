"""Assemble 100% offline zero-Wi-Fi HTML5 Smartboard deck for Class III C Day 2 (110 min)."""

import base64
from pathlib import Path

from fs1_pptx_helpers import ASSETS, BASE_DIR, BOB_DIR, FC_DIR, SCHOOL_CARDS
from fs1_scripts import build_fs1_js
from fs1_slides_p1 import build_fs1_slides_p1
from fs1_slides_p2 import build_fs1_slides_p2
from fs1_styles import FS1_CSS


def to_data_uri(path: Path, mime: str) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def build_html():
    hello_uri = to_data_uri(ASSETS / "hello_song.mp4", "video/mp4")
    skit_uri = to_data_uri(ASSETS / "thats_my_bag.mp4", "video/mp4")
    gb_uri = to_data_uri(ASSETS / "goodbye_chant.mp3", "audio/mpeg")
    t2_uri = to_data_uri(ASSETS / "track2_classroom.mp3", "audio/mpeg")
    t2_blank_uri = to_data_uri(ASSETS / "track2_blank.jpg", "image/jpeg")
    t2_ans_uri = to_data_uri(ASSETS / "track2_answers.jpg", "image/jpeg")

    ak_ex1_uri = to_data_uri(BOB_DIR / "bobbie_ak_ex1.png", "image/png")
    ex3_tiles_uri = to_data_uri(BOB_DIR / "bobbie_p2_ex3_tiles.png", "image/png")
    bob_wav_uri = to_data_uri(BOB_DIR / "bobbie_waving.png", "image/png")

    fc_uris = {slug: to_data_uri(FC_DIR / f"{slug}.jpg", "image/jpeg") for slug, _ in SCHOOL_CARDS}

    p1_html = build_fs1_slides_p1(hello_uri, ak_ex1_uri, ex3_tiles_uri, bob_wav_uri)
    p2_html = build_fs1_slides_p2(fc_uris, skit_uri, t2_blank_uri, t2_ans_uri)
    js_code = build_fs1_js(fc_uris, gb_uri, t2_uri)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1.0"/>
<title>Class III C · Day 2 — Bobbie, Spelling Detective &amp; School (110 Min)</title>
<style>{FS1_CSS}</style>
</head>
<body>
<div class="shell">
  <header class="topbar">
    <div class="top-l">
      <button onclick="goTo(0)" class="step-pill fd">🏠 Plan</button>
      <span id="top-step" class="step-pill fd" style="background:#f59e0b;color:#0f172a;">1 / 14</span>
      <span id="top-title" class="top-title fd">Today's 2-Hour Plan</span>
    </div>
    <div class="top-r">
      <span id="top-target" class="fd" style="font-size:13px;font-weight:900;color:#475569;background:#f1f5f9;padding:4px 10px;border-radius:999px;">Tue 15 Dec · 110 min</span>
      <button onclick="openNotes()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:13px;padding:5px 12px;border-radius:10px;">📋 Teacher Notes</button>
    </div>
  </header>

  <div class="stage-wrap">
    <button class="nav-arrow" onclick="stepSlide(-1)" aria-label="Previous slide">◀</button>
    <main class="stage">
      {p1_html}
      {p2_html}
    </main>
    <button class="nav-arrow" onclick="stepSlide(1)" aria-label="Next slide">▶</button>
  </div>
</div>

<!-- Pop-Up Teacher Notes Modal (Same-Page Overlay!) -->
<div id="notes-modal" class="modal-bg" onclick="if(event.target===this)closeNotes()">
  <div class="modal-card">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
      <h3 class="fd" style="font-size:20px;color:#312e81;">📋 Teacher Notes &amp; Pacing</h3>
      <button onclick="closeNotes()" class="fd" style="background:#e11d48;color:#fff;font-weight:900;padding:5px 12px;border-radius:9px;">✕ Close</button>
    </div>
    <p id="notes-body" style="font-size:17px;line-height:1.55;color:#1e293b;font-weight:600;"></p>
  </div>
</div>

<!-- Pop-Up Giant Word Zoom Modal (Slide 6 Spelling Detective!) -->
<div id="zoom-modal" class="modal-bg" onclick="closeZoom()">
  <div class="modal-card" style="text-align:center;border-color:#db2777;">
    <div id="z-ico" style="font-size:86px;line-height:1.1;">🍓</div>
    <div id="z-word" class="fd" style="font-size:clamp(46px,9vw,84px);font-weight:900;color:#0f172a;margin:10px 0;">strawberry</div>
    <p class="fd" style="font-size:15px;font-weight:800;color:#64748b;">Tap anywhere to close</p>
  </div>
</div>

<script>{js_code}</script>
</body>
</html>
"""
    out = BASE_DIR / "Class_III_C_Day2_Bobbie_Spelling_School_OFFLINE.html"
    out.write_text(html, encoding="utf-8")
    print(f"Created {out.name} ({out.stat().st_size / (1024*1024):.2f} MB)")


if __name__ == "__main__":
    build_html()
