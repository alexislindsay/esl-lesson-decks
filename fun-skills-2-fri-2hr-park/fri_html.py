"""Assemble 100% offline HTML5 deck for Class IV C Friday 2-Hour All-in-One Lesson (Zero CDN + Live Whiteboard + Spotlight)."""

import base64
import json
from pathlib import Path
from fri_data import ACT_DIR, ACTION_SCENES, ASSETS, BASE_DIR, FC_DIR, PARK_FC, YES_NO_QS
from fri_html_slides import build_all_slides


def b64(path: Path, mime: str) -> str:
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def build_html():
    uris = {
        "friday": b64(ASSETS / "friday_song.mp4", "video/mp4"),
        "t2": b64(ASSETS / "track2_bags.mp3", "audio/mpeg"),
        "gb": b64(ASSETS / "goodbye_chant.mp3", "audio/mpeg"),
        "bags": b64(ASSETS / "p6_bags_abcd.png", "image/png"),
        "nb_gif": b64(ASSETS / "notebook_write.gif", "image/gif"),
        "poster": b64(ASSETS / "kite_day_poster.jpg", "image/jpeg"),
        "drama": b64(ASSETS / "kite_day_drama.mp4", "video/mp4"),
        "fc": {s: b64(FC_DIR / f"{s}.jpg", "image/jpeg") for s, _, _ in PARK_FC},
        "act": {s: b64(ACT_DIR / f"{s}.jpg", "image/jpeg") for s, _, _, _ in ACTION_SCENES},
    }
    slides_html = build_all_slides(uris)
    fc_js = json.dumps([{"img": uris["fc"][s], "lbl": l, "sub": ""} for s, l, _ in PARK_FC])
    act_js = json.dumps([{"img": uris["act"][s], "lbl": v, "sub": sent} for s, v, sent, _ in ACTION_SCENES])
    yn_js = json.dumps([{"img": uris["act"][s], "stmt": st, "yes": y, "corr": c} for s, st, y, c in YES_NO_QS])

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>Class IV C · Friday 2-Hour Adventure (Park + Kite Day Drama)</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Segoe UI',system-ui,Arial,sans-serif;background:#fffbeb;color:#0f172a;height:100vh;display:flex;flex-direction:column;overflow:hidden;user-select:none}}
.fd{{font-family:'Trebuchet MS','Segoe UI',Arial,sans-serif}}
.topbar{{background:#1e1b4b;color:#fff;padding:7px 14px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-shrink:0}}
.stage{{flex:1;padding:10px 14px;min-height:0;display:flex}}
.slide{{display:none;flex-direction:column;gap:9px;width:100%;height:100%}}
.slide.active{{display:flex}}
.banner{{border:2.5px solid #4f46e5;border-radius:14px;padding:7px 14px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-shrink:0}}
.card{{background:#fff;border:2.5px solid #cbd5e1;border-radius:16px;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 3px 10px rgba(15,23,42,.06);min-height:0}}
button{{cursor:pointer;border:none;transition:transform .1s}} button:active{{transform:scale(.97)}}
.wx-chip{{background:#fff;border:2px solid #0284c7;border-radius:8px;padding:4px 9px;font-weight:900;font-size:13px;color:#0c4a6e}}
.wx-chip.wx-on{{background:#0284c7;color:#fff}}
.sp-row{{display:flex;justify-content:space-between;align-items:center;background:#fff;border:2px solid;border-radius:9px;padding:3.5px 12px;font-weight:900;font-size:17px}}
.audio-bar{{background:#1e1b4b;color:#fff;border-radius:12px;padding:7px 12px;display:flex;align-items:center;gap:10px;flex-shrink:0}}
.song-btn{{background:#f59e0b;color:#1e1b4b;font-weight:900;font-size:14px;padding:6px 14px;border-radius:9px}}
.scrub{{flex:1;height:10px;background:#312e81;border-radius:99px;overflow:hidden;cursor:pointer}}
.scrub-fill{{height:100%;width:0;background:#fbbf24}}
.pen-btn{{width:26px;height:26px;border-radius:50%;border:3px solid #fff;box-shadow:0 0 0 2px #94a3b8}}
.pen-btn.active{{box-shadow:0 0 0 3px #f59e0b;transform:scale(1.12)}}
.nav-btn{{background:#4338ca;color:#fff;font-weight:900;padding:5px 14px;border-radius:9px;font-size:14px}}
#spot-modal{{display:none;position:fixed;inset:0;background:rgba(15,23,42,.86);z-index:99;align-items:center;justify-content:center;padding:24px}}
#spot-modal.open{{display:flex}}
</style>
</head>
<body>
<header class="topbar">
  <div style="display:flex;align-items:center;gap:10px;">
    <span class="fd" style="background:#f59e0b;color:#1e1b4b;font-weight:900;padding:3px 10px;border-radius:8px;font-size:13px;">CLASS IV C · 2 HR</span>
    <span id="step-lbl" class="fd" style="font-weight:900;font-size:15px;">1. Happy Friday! Days, Weather &amp; Song</span>
    <span id="tgt-lbl" style="font-size:12px;color:#c7d2fe;font-weight:700;">6 min · Pop Warm-Up</span>
  </div>
  <div style="display:flex;align-items:center;gap:8px;">
    <span id="clk" class="fd" style="background:#312e81;color:#fde68a;font-weight:900;padding:4px 10px;border-radius:8px;font-size:14px;">⏱ 00:00</span>
    <span id="pg" class="fd" style="font-weight:900;font-size:13px;color:#e0e7ff;">1 / 11</span>
    <button class="nav-btn fd" onclick="go(-1)">◀ Prev</button>
    <button class="nav-btn fd" onclick="go(1)">Next ▶</button>
  </div>
</header>
<main class="stage">{slides_html}</main>

<!-- GIANT SPOTLIGHT ZOOM MODAL (Park Flashcards + Character Action Scenes!) -->
<div id="spot-modal" onclick="spotTap()">
  <div class="card" style="width:min(940px,94vw);height:min(640px,90vh);padding:20px;gap:14px;border-color:#f59e0b;border-width:4px;" onclick="event.stopPropagation();spotTap();">
    <img id="spot-img" src="" alt="" style="max-width:96%;height:56vh;object-fit:contain;border-radius:14px;"/>
    <div id="spot-word" class="fd" style="font-size:44px;font-weight:900;color:#1e1b4b;display:none;"></div>
    <div id="spot-sub" class="fd" style="font-size:22px;font-weight:800;color:#4f46e5;display:none;"></div>
    <div id="spot-hint" class="fd" style="font-size:15px;font-weight:800;color:#64748b;">👆 Tap anywhere to reveal word &amp; hear British English!</div>
    <button onclick="event.stopPropagation();closeSpot()" class="fd" style="background:#1e1b4b;color:#fff;font-weight:900;padding:7px 20px;border-radius:10px;font-size:15px;">✕ Close</button>
  </div>
</div>

<audio id="aud-t2" src="{uris['t2']}"></audio>
<audio id="aud-gb" src="{uris['gb']}"></audio>
<script>
const FC = {fc_js};
const ACT = {act_js};
const YN = {yn_js};
const slides = [...document.querySelectorAll('.slide')];
let cur = 0, clkSec = 0, clkOn = false, spotList = FC, spotKind = 'fc', spotIdx = 0, spotRev = false, ynIdx = 0;

function startClock() {{
  if (clkOn) return; clkOn = true;
  setInterval(() => {{ clkSec++; const m = String(Math.floor(clkSec/60)).padStart(2,'0'), s = String(clkSec%60).padStart(2,'0'); document.getElementById('clk').textContent = '⏱ ' + m + ':' + s; }}, 1000);
}}
function showSlide(n) {{
  cur = Math.max(0, Math.min(slides.length - 1, n));
  slides.forEach((s, i) => s.classList.toggle('active', i === cur));
  const el = slides[cur];
  document.getElementById('step-lbl').textContent = el.dataset.step;
  document.getElementById('tgt-lbl').textContent = el.dataset.target;
  document.getElementById('pg').textContent = (cur + 1) + ' / ' + slides.length;
  if (cur === 7) resizeWB();
}}
function go(d) {{ startClock(); showSlide(cur + d); }}
document.addEventListener('keydown', e => {{ if (e.key === 'ArrowRight') go(1); if (e.key === 'ArrowLeft') go(-1); if (e.key === 'Escape') closeSpot(); }});

function speakGB(txt) {{
  if (!('speechSynthesis' in window)) return;
  speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(txt); u.lang = 'en-GB'; u.rate = 0.9;
  speechSynthesis.speak(u);
}}

// Bags A-D reveal
function revBag(btn) {{ const sp = btn.querySelector('.b-txt'); sp.textContent = btn.dataset.ans; sp.style.background = '#059669'; btn.style.background = '#d1fae5'; }}
function revAllBags() {{ document.querySelectorAll('.bag-rev').forEach(revBag); }}
function resetBags() {{
  document.querySelectorAll('.bag-rev').forEach((b, i) => {{
    if (i === 2) return;
    b.style.background = '#fff'; const sp = b.querySelector('.b-txt'); sp.textContent = '👆 Tap'; sp.style.background = b.style.borderColor;
  }});
}}

// Unit 1 Spelling toggle
let spShown = false;
function toggleSpell() {{
  spShown = !spShown;
  document.querySelectorAll('.sp-ans').forEach(el => {{ el.textContent = spShown ? el.dataset.ans : el.dataset.blank; el.style.color = spShown ? '#059669' : '#1e1b4b'; }});
  document.getElementById('btn-sp').textContent = spShown ? '🙈 Hide Answers' : '👁️ Teacher: Show Answers';
}}

// Giant Spotlight Modal
function openSpot(kind, idx) {{
  spotKind = kind; spotList = kind === 'fc' ? FC : ACT; spotIdx = idx; spotRev = false;
  const item = spotList[idx];
  document.getElementById('spot-img').src = item.img;
  document.getElementById('spot-word').style.display = 'none';
  document.getElementById('spot-sub').style.display = 'none';
  document.getElementById('spot-hint').style.display = 'block';
  document.getElementById('spot-modal').classList.add('open');
}}
function spotTap() {{
  const item = spotList[spotIdx];
  if (!spotRev) {{
    spotRev = true;
    const w = document.getElementById('spot-word'), sub = document.getElementById('spot-sub');
    w.textContent = item.lbl; w.style.display = 'block';
    if (item.sub) {{ sub.textContent = item.sub; sub.style.display = 'block'; }}
    document.getElementById('spot-hint').style.display = 'none';
    const card = document.getElementById(spotKind + '-' + spotIdx);
    if (card) {{ const ch = card.querySelector('.spot-chip'); if (ch) ch.textContent = item.lbl; }}
    speakGB(item.sub || item.lbl);
  }} else {{ speakGB(item.sub || item.lbl); }}
}}
function closeSpot() {{ document.getElementById('spot-modal').classList.remove('open'); }}

// Silent YES / NO Game
function renderYN() {{
  const q = YN[ynIdx];
  document.getElementById('yn-prog').textContent = (ynIdx + 1) + ' / ' + YN.length;
  document.getElementById('yn-img').src = q.img;
  document.getElementById('yn-stmt').textContent = '"' + q.stmt + '"';
  const a = document.getElementById('yn-ans'); a.style.display = 'none';
}}
function revYN() {{
  const q = YN[ynIdx], a = document.getElementById('yn-ans');
  a.textContent = q.corr; a.style.display = 'block';
  a.style.background = q.yes ? '#d1fae5' : '#fee2e2'; a.style.color = q.yes ? '#065f46' : '#991b1b';
  speakGB(q.corr);
}}
function nextYN() {{ ynIdx = (ynIdx + 1) % YN.length; renderYN(); }}
function prevYN() {{ ynIdx = (ynIdx - 1 + YN.length) % YN.length; renderYN(); }}
renderYN();

// Drama Video Loader
function loadDramaVideo(ev) {{
  const f = ev.target.files[0]; if (!f) return;
  const v = document.getElementById('drama-vid');
  v.src = URL.createObjectURL(f); v.style.display = 'block';
  document.getElementById('drama-placeholder').style.display = 'none'; v.play();
}}
function tryLocalDrama() {{
  const v = document.getElementById('drama-vid');
  v.src = 'kite_day_drama.mp4'; v.style.display = 'block';
  document.getElementById('drama-placeholder').style.display = 'none';
  v.onerror = () => {{ v.style.display = 'none'; document.getElementById('drama-placeholder').style.display = 'flex'; alert('kite_day_drama.mp4 not found in this folder yet — use Load Finished Video (.mp4)!'); }};
}}

// Built-in Live Whiteboard (Lavagna) Canvas Pen!
const wb = document.getElementById('wb-canvas'), ctx = wb.getContext('2d');
let drawing = false, penCol = '#0f172a', penW = 4;
function resizeWB() {{
  const r = wb.parentElement.getBoundingClientRect(); if (!r.width || !r.height) return;
  if (wb.width === Math.round(r.width) && wb.height === Math.round(r.height)) return;
  const snap = wb.width ? wb.toDataURL() : null;
  wb.width = Math.round(r.width); wb.height = Math.round(r.height);
  ctx.fillStyle = '#ffffff'; ctx.fillRect(0, 0, wb.width, wb.height);
  if (snap) {{ const im = new Image(); im.onload = () => ctx.drawImage(im, 0, 0); im.src = snap; }}
}}
function wbPos(e) {{ const r = wb.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }}
wb.addEventListener('pointerdown', e => {{ drawing = true; wb.setPointerCapture(e.pointerId); ctx.beginPath(); const [x,y] = wbPos(e); ctx.moveTo(x,y); }});
wb.addEventListener('pointermove', e => {{ if (!drawing) return; const [x,y] = wbPos(e); ctx.strokeStyle = penCol; ctx.lineWidth = penW; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.lineTo(x,y); ctx.stroke(); }});
wb.addEventListener('pointerup', () => {{ drawing = false; }});
function setPen(c, w, btn) {{ penCol = c; penW = w; document.querySelectorAll('.pen-btn').forEach(b => b.classList.remove('active')); if (btn && btn.classList.contains('pen-btn')) btn.classList.add('active'); }}
function clearWB() {{ ctx.fillStyle = '#ffffff'; ctx.fillRect(0, 0, wb.width, wb.height); }}
function toggleScriptPeek() {{
  const p = document.getElementById('script-peek'), on = p.style.display === 'none';
  p.style.display = on ? 'block' : 'none';
  document.getElementById('btn-peek').textContent = on ? '🖍️ Back to Blank Board' : '👁️ Script Peek';
}}

// Audio Players (Track 2 + Goodbye)
function toggleAud(id) {{
  startClock(); const a = document.getElementById('aud-' + id), b = document.getElementById('btn-' + id);
  if (a.paused) {{ a.play(); b.textContent = '⏸ Pause'; }} else {{ a.pause(); b.textContent = '▶ Play'; }}
}}
function restartAud(id) {{ const a = document.getElementById('aud-' + id); a.currentTime = 0; a.play(); document.getElementById('btn-' + id).textContent = '⏸ Pause'; }}
function seekAud(ev, id) {{ const a = document.getElementById('aud-' + id), r = ev.currentTarget.getBoundingClientRect(); if (a.duration) a.currentTime = ((ev.clientX - r.left) / r.width) * a.duration; }}
['t2','gb'].forEach(id => {{
  const a = document.getElementById('aud-' + id);
  a.addEventListener('timeupdate', () => {{
    document.getElementById('fill-' + id).style.width = (a.duration ? (a.currentTime / a.duration) * 100 : 0) + '%';
    const m = Math.floor(a.currentTime / 60), s = String(Math.floor(a.currentTime % 60)).padStart(2, '0');
    document.getElementById('time-' + id).textContent = m + ':' + s;
  }});
}});

// Optional 15-min Craft Timer
let cSec = 900, cInt = null;
function fmtC() {{ document.getElementById('c-time').textContent = String(Math.floor(cSec/60)).padStart(2,'0') + ':' + String(cSec%60).padStart(2,'0'); }}
function toggleCraft() {{
  if (cInt) {{ clearInterval(cInt); cInt = null; document.getElementById('btn-ct').textContent = '▶ Start'; }}
  else {{ cInt = setInterval(() => {{ if (cSec > 0) {{ cSec--; fmtC(); }} else {{ clearInterval(cInt); cInt = null; }} }}, 1000); document.getElementById('btn-ct').textContent = '⏸ Pause'; }}
}}
function resetCraft() {{ if (cInt) {{ clearInterval(cInt); cInt = null; }} cSec = 900; fmtC(); document.getElementById('btn-ct').textContent = '▶ Start'; }}
</script>
</body></html>"""
    out = BASE_DIR / "Class_IV_C_Fri_2Hr_Park_Drama_OFFLINE.html"
    out.write_text(html, encoding="utf-8")
    print(f"Saved Offline HTML ({out.stat().st_size / 1048576:.2f} MB): {out}")


if __name__ == "__main__":
    build_html()
