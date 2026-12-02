"""Assemble the 100% zero-Wi-Fi single-file USB Smartboard HTML5 Presenter."""

import json
from pathlib import Path
from html_assets import load_image_map
from html_data_p1 import build_slides_part1
from html_data_p2 import build_slides_part2
from html_scripts_core import JS_CORE
from html_scripts_games import JS_GAMES
from html_styles import CSS


def build_offline_html(assets_dir: Path, output_html: Path):
    imgs = load_image_map(assets_dir)
    slides = build_slides_part1() + build_slides_part2()
    imgs_json = json.dumps(imgs, ensure_ascii=False)
    slides_json = json.dumps(slides, ensure_ascii=False)
    html = (
        '<!doctype html><html lang="en"><head><meta charset="utf-8"/>'
        '<meta name="viewport" content="width=device-width,initial-scale=1"/>'
        '<title>Fun Skills 3 — Cool Clothes! (Offline A1 Smartboard Game Deck)</title>'
        f'<style>{CSS}</style></head><body>'
        '<div class="stage"><div id="slide" class="slide"></div></div>'
        '<div id="notesOverlay" class="notes-overlay" onclick="if(event.target===this)closeNotes()">'
        '<div class="notes-popup">'
        '<div class="notes-head"><h3 id="notesTitle"></h3><button class="big-btn" style="padding:6px 14px;font-size:16px;" onclick="closeNotes()">✕ Close</button></div>'
        '<div id="notesBody" class="notes-body"></div>'
        '<div class="notes-foot"><div style="display:flex;gap:8px;"><button class="big-btn slate" style="padding:8px 14px;font-size:15px;" onclick="prev()">◀ Prev</button><button class="big-btn purple" style="padding:8px 14px;font-size:15px;" onclick="next()">Next ▶</button></div>'
        '<button class="big-btn teal" style="padding:8px 18px;font-size:15px;" onclick="closeNotes()">Done ✓</button></div>'
        '</div></div>'
        '<div class="bar">'
        '<div style="display:flex;gap:8px;align-items:center;">'
        '<button onclick="prev()">◀</button>'
        '<button class="primary" onclick="next()">NEXT ▶</button>'
        '<span id="counter" style="font-weight:900;color:#cbd5e1;margin-left:4px;"></span>'
        '</div>'
        '<div style="display:flex;gap:8px;align-items:center;">'
        '<button id="starBtn" class="gold" onclick="addStar(1)" oncontextmenu="event.preventDefault();addStar(-1)">⭐ 0</button>'
        '<button id="timerBtn" class="teal" onclick="toggleTimer()">⏱ 60s</button>'
        '<button id="sfxBtn" onclick="toggleSfx()">🔊 SFX</button>'
        '<button onclick="toggleNotes()">📋 Notes</button>'
        '<button onclick="toggleFs()">⛶ Full</button>'
        '</div></div>'
        f'<script>const IMGS = {imgs_json};\nconst SLIDES = {slides_json};\n{JS_CORE}\n{JS_GAMES}</script>'
        '</body></html>'
    )
    output_html.write_text(html, encoding="utf-8")
    return output_html
