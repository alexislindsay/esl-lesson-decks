"""Build a single-file 100% offline USB-ready HTML5 presenter with full inline audio controls."""

import json
from pathlib import Path

from html_slides_data import build_offline_slide_models

HTML_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>Fun for Flyers Pages 19–21 — Offline Classroom Presenter</title>
<style>
  * { box-sizing: border-box; }
  body { margin:0; font-family:"Segoe UI",system-ui,sans-serif; background:#0f2346; color:#0f2346; height:100vh; display:flex; flex-direction:column; overflow:hidden; }
  .stage-wrap { flex:1; display:flex; align-items:center; justify-content:center; padding:14px; overflow:hidden; }
  .slide { width:min(1280px, 100%); aspect-ratio:16/9; max-height:100%; background:#f8fafc; border-radius:20px; padding:28px 38px; box-shadow:0 20px 50px rgba(0,0,0,.35); display:flex; flex-direction:column; overflow:hidden; position:relative; }
  .slide.dark { background:#0f2346; color:#fff; }
  .badge { display:inline-block; align-self:flex-start; padding:6px 16px; border-radius:999px; color:#fff; font-weight:800; font-size:13px; letter-spacing:.04em; background:#2563eb; }
  h1 { margin:10px 0 4px; font-size:clamp(22px, 2.5vw, 34px); line-height:1.15; }
  .sub { margin:0 0 16px; color:#475569; font-size:clamp(14px, 1.4vw, 19px); }
  .slide.dark .sub { color:#bfdbfe; }
  .body { flex:1; display:flex; flex-direction:column; justify-content:center; gap:12px; min-height:0; }
  .two-col { display:grid; grid-template-columns:1fr 1fr; gap:20px; align-items:center; height:100%; }
  .card { background:#fff; border:2px solid #cbd5e1; border-radius:16px; padding:14px 18px; font-size:clamp(15px, 1.55vw, 22px); line-height:1.35; }
  .row { display:flex; align-items:center; justify-content:space-between; gap:14px; background:#fff; border:2px solid #cbd5e1; border-radius:14px; padding:11px 18px; font-size:clamp(15px, 1.5vw, 21px); }
  .pill { background:#0f8a5f; color:#fff; font-weight:800; padding:8px 18px; border-radius:12px; min-width:165px; text-align:center; transition:opacity .25s, transform .25s; }
  .hidden { opacity:0; transform:translateY(6px); pointer-events:none; }
  .img-box { position:relative; border:2px solid #2563eb; border-radius:14px; overflow:hidden; background:#fff; display:flex; align-items:center; justify-content:center; max-height:100%; }
  .img-box img { width:100%; height:auto; max-height:430px; object-fit:contain; display:block; }
  .ov-tag { position:absolute; transform:translate(-50%,-50%); background:#fff; color:#0f2346; border:2.5px solid #2563eb; border-radius:8px; padding:2px 10px; font-weight:800; font-size:14px; box-shadow:0 3px 10px rgba(0,0,0,.22); transition:opacity .25s; }
  .word-grid { display:grid; grid-template-columns:1fr 1fr; gap:10px; }
  .word-chip { background:#eff6ff; border:2px solid #2563eb; border-radius:12px; padding:10px; text-align:center; font-weight:800; font-size:19px; }
  .word-chip.ex { background:#ecfdf5; border-color:#0f8a5f; color:#0f8a5f; }
  .v { color:#dc2626; font-weight:900; } .b { color:#2563eb; font-weight:800; } .g { color:#0f8a5f; font-weight:800; } .r { color:#dc2626; font-weight:800; } .a { color:#d97706; font-weight:800; }
  .esa-band { display:flex; align-items:center; justify-content:space-between; gap:14px; border-radius:14px; padding:13px 18px; border:2.5px solid #2563eb; background:#fff; font-size:clamp(15px, 1.45vw, 20px); }
  .audio-panel { background:#eff6ff; border:2.5px solid #2563eb; border-radius:18px; padding:16px; display:flex; flex-direction:column; gap:10px; }
  .audio-controls { display:flex; flex-wrap:wrap; gap:8px; }
  .abtn { border:0; border-radius:10px; padding:10px 14px; font-weight:800; font-size:15px; cursor:pointer; background:#2563eb; color:#fff; }
  .abtn.stop { background:#dc2626; } .abtn.sec { background:#0f2346; } .abtn.active { background:#0f8a5f; }
  audio { width:100%; height:44px; }
  .bar { background:#081630; color:#fff; padding:8px 16px; display:flex; align-items:center; justify-content:space-between; gap:10px; flex-wrap:wrap; }
  .bar button { border:0; border-radius:10px; padding:8px 14px; font-weight:700; font-size:14px; cursor:pointer; background:#1e3a8a; color:#fff; }
  .bar button.primary { background:#2563eb; } .bar button.amber { background:#d97706; }
  .notes-drawer { position:fixed; right:16px; bottom:62px; width:min(520px, calc(100vw - 32px)); max-height:55vh; overflow:auto; background:#fffbeb; border:3px solid #d97706; border-radius:16px; padding:16px 18px; box-shadow:0 16px 40px rgba(0,0,0,.45); white-space:pre-wrap; font-size:14px; line-height:1.45; display:none; z-index:50; }
  .notes-drawer.open { display:block; }
  .game-btn { display:inline-block; background:#d97706; color:#fff; text-decoration:none; font-weight:900; font-size:24px; padding:18px 34px; border-radius:16px; border:3px solid #fff; text-align:center; }
</style>
</head>
<body>
  <div class="stage-wrap"><div id="slide" class="slide"></div></div>
  <div id="notes" class="notes-drawer"></div>
  <div class="bar">
    <div style="display:flex;gap:8px;align-items:center;">
      <button onclick="prevSlide()">◀ Prev Slide</button>
      <button class="primary" onclick="advance()">Next / Reveal (Space) ▶</button>
      <span id="counter" style="font-weight:800;margin-left:6px;"></span>
    </div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;">
      <button class="amber" onclick="toggleNotes()">Notes Overlay (N)</button>
      <button style="background:#0f8a5f;" onclick="popOutNotes()">Pop Out Notes Window (P)</button>
      <button onclick="toggleFS()">Fullscreen (F)</button>
    </div>
  </div>
<script>
const SLIDES = __SLIDES_JSON__;
let idx = 0, step = 0, notesWin = null;

function render() {
  const s = SLIDES[idx];
  const el = document.getElementById('slide');
  el.className = 'slide' + (s.kind === 'title' || s.kind === 'game' ? ' dark' : '');
  let html = `<span class="badge" style="background:${s.badgeColor || '#2563eb'}">${s.badge}</span><h1>${s.title}</h1><p class="sub">${s.subtitle || ''}</p><div class="body">`;

  if (s.kind === 'title') {
    html += s.items.map((t, i) => `<div class="card" style="border-color:${i?'#0f8a5f':'#2563eb'};font-size:26px;font-weight:800;">${t}</div>`).join('');
  } else if (s.kind === 'img_words') {
    html += `<div class="two-col"><div class="img-box"><img src="${s.img}" alt="Page 19"/></div><div class="card"><div style="font-weight:800;margin-bottom:10px;">Word Box (10 Words)</div><div class="word-grid">${s.words.map((w,i)=>`<div class="word-chip ${i===0?'ex':''}">${w}</div>`).join('')}</div></div></div>`;
  } else if (s.kind === 'gaps') {
    if (s.example) html += `<div class="card" style="background:#eff6ff;border-color:#2563eb;padding:10px 18px;">${s.example}</div>`;
    html += s.rows.map((r, i) => `<div class="row"><span>${r.q}</span><span class="pill ${i < step ? '' : 'hidden'}" style="background:${r.c || '#0f8a5f'}">${r.a}</span></div>`).join('');
  } else if (s.kind === 'q6') {
    html += `<div class="two-col"><div class="img-box"><img src="${s.img}" alt="Pirate"/></div><div style="display:flex;flex-direction:column;gap:14px;">${s.options.map((o,i)=>{
      const win = i === s.winner && step >= 1;
      return `<div class="card" style="font-weight:800;border-color:${win?'#0f8a5f':'#cbd5e1'};background:${win?'#ecfdf5':'#fff'};color:${win?'#0f8a5f':'#0f2346'}">${win?'✔ ':'☐ '}${o}</div>`;
    }).join('')}</div></div><div class="card" style="background:#fef3c7;border-color:#d97706;text-align:center;font-weight:800;padding:10px;">${s.footer}</div>`;
  } else if (s.kind === 'vowels') {
    html += `<div class="two-col"><div class="img-box"><img src="${s.img}" alt="Page 20 A"/></div><div class="word-grid">${s.cards.map((c,i)=>{
      const rev = c.fixed || (i <= step);
      return `<div class="card" style="font-weight:800;border-color:${c.fixed?'#2563eb':(rev?'#0f8a5f':'#cbd5e1')};background:${c.fixed?'#eff6ff':(rev?'#ecfdf5':'#fff')}">${rev ? c.ans : c.blank}</div>`;
    }).join('')}</div></div>`;
  } else if (s.kind === 'esa') {
    html += `<div class="esa-band" style="border-color:#d97706;background:#fef3c7;"><span>${s.engage}</span></div>`;
    html += `<div class="esa-band ${step>=1?'':'hidden'}" style="border-color:#2563eb;background:#eff6ff;"><span>${s.study}</span></div>`;
    html += `<div class="esa-band" style="border-color:#0f8a5f;"><span>${s.tryQ}</span><span class="pill ${step>=2?'':'hidden'}">${s.tryA}</span></div>`;
    html += `<div class="esa-band" style="border-color:#7c3aed;background:#f5f3ff;"><span>${s.actQ}</span><span class="pill ${step>=3?'':'hidden'}" style="background:#7c3aed">${s.actA}</span></div>`;
  } else if (s.kind === 'splatters') {
    const ovs = s.cards.flatMap((c,i) => i < step ? c.ov.map(o => `<div class="ov-tag" style="left:${o.x}%;top:${o.y}%">${o.t}</div>`) : []).join('');
    html += `<div class="two-col"><div class="img-box"><img src="${s.img}" alt="Paint splatters"/>${ovs}</div><div style="display:flex;flex-direction:column;gap:10px;">${s.cards.map((c,i)=>`<div class="card" style="font-size:18px;border-color:${i<step?'#0f8a5f':'#cbd5e1'};background:${i<step?'#ecfdf5':'#fff'}">${i<step ? c.a : c.q}</div>`).join('')}</div></div>`;
  } else if (s.kind === 'models') {
    html += s.models.map((m,i)=>`<div class="card ${i<step?'':'hidden'}" style="border-color:${m.c};background:${m.bg};font-size:23px;">${m.html}</div>`).join('');
    html += `<div class="card" style="background:#0f2346;color:#fff;border-color:#2563eb;text-align:center;font-weight:800;font-size:19px;">${s.footer}</div>`;
  } else if (s.kind === 'writing') {
    html += `<div class="two-col">${s.cols.map((c,i)=>`<div style="display:flex;flex-direction:column;gap:12px;"><div class="card" style="border-color:${c.c}"><div style="font-size:25px;font-weight:900;color:${c.c};margin-bottom:8px;">${c.title}</div>${c.hints.map(h=>`<div style="font-size:17px;margin-top:5px;">${h}</div>`).join('')}</div><div class="card ${i<step?'':'hidden'}" style="border-color:${c.c};background:${c.bg};font-weight:800;">Sample: ${c.sample}</div></div>`).join('')}</div>`;
  } else if (s.kind === 'audio') {
    html += `<div class="two-col" style="grid-template-columns:1.25fr 1fr;"><div class="img-box"><img src="${s.img}" alt="Activity E"/></div><div style="display:flex;flex-direction:column;gap:12px;"><div class="audio-panel"><div style="font-weight:900;color:#0f2346;font-size:19px;">🔊 Audio Track 8E (Embedded Offline)</div><audio id="track8e" controls preload="auto" src="${s.audioUri}"></audio><div class="audio-controls"><button class="abtn" onclick="aPlay()">▶ Play / Pause</button><button class="abtn sec" onclick="aJump(-5)">⏪ -5s</button><button class="abtn stop" onclick="aStop()">⏹ Stop</button><button id="spdBtn" class="abtn sec" onclick="aSpeed()">🐢 0.85× Slow</button></div></div><div class="card" style="background:#fef3c7;border-color:#d97706;font-size:18px;"><b>What to Listen For:</b><br>${s.cues.join('<br>')}</div></div></div>`;
  } else if (s.kind === 'game') {
    html += `<div class="two-col" style="height:auto;"><div class="card" style="background:#2563eb;color:#fff;border-color:#93c5fd;text-align:center;padding:34px;"><div style="font-size:42px;font-weight:900;">TEAM 1</div><div>Left Side of Room</div></div><div class="card" style="background:#0f8a5f;color:#fff;border-color:#6ee7b7;text-align:center;padding:34px;"><div style="font-size:42px;font-weight:900;">TEAM 2</div><div>Right Side of Room</div></div></div><div style="text-align:center;margin-top:14px;"><a class="game-btn" href="${s.url}" target="_blank" rel="noopener">▶ LAUNCH BAAMBOOZLE GAME</a></div>`;
  }
  html += '</div>';
  el.innerHTML = html;
  document.getElementById('counter').textContent = `Slide ${idx + 1} / ${SLIDES.length}` + (s.clicks ? ` • Reveal ${step}/${s.clicks}` : '');
  document.getElementById('notes').textContent = s.notes || 'No notes for this slide.';
  syncNotesWindow();
}

function syncNotesWindow() {
  if (!notesWin || notesWin.closed) return;
  const s = SLIDES[idx];
  const next = SLIDES[idx + 1];
  const d = notesWin.document;
  const set = (id, val) => { const n = d.getElementById(id); if (n) n.textContent = val; };
  set('n-pos', `Slide ${idx + 1} / ${SLIDES.length}` + (s.clicks ? ` • Reveal ${step}/${s.clicks}` : ''));
  set('n-title', s.title);
  set('n-body', s.notes || 'No notes for this slide.');
  set('n-next', next ? `Up next (Slide ${idx + 2}): ${next.title}` : 'Final slide — stop promptly at 16:00!');
  const ab = d.getElementById('n-audio');
  if (ab) ab.style.display = s.kind === 'audio' ? 'flex' : 'none';
}

function popOutNotes() {
  document.getElementById('notes').classList.remove('open');
  if (notesWin && !notesWin.closed) { notesWin.focus(); syncNotesWindow(); return; }
  notesWin = window.open('', 'flyers_teacher_notes', 'width=560,height=760,menubar=no,toolbar=no,location=no,status=no');
  if (!notesWin) { alert('Please allow pop-ups for this file so the Teacher Notes window can open.'); return; }
  notesWin.document.open();
  notesWin.document.write(`<!doctype html><html><head><meta charset="utf-8"><title>Teacher Notes — Fun for Flyers</title><style>
    *{box-sizing:border-box}body{margin:0;font-family:"Segoe UI",system-ui,sans-serif;background:#0f2346;color:#fff;display:flex;flex-direction:column;height:100vh}
    .top{padding:14px 18px;background:#081630;border-bottom:2px solid #2563eb}.pos{color:#fde047;font-weight:800;font-size:13px;letter-spacing:.05em;text-transform:uppercase}
    h2{margin:4px 0 0;font-size:20px}.main{flex:1;overflow:auto;padding:18px;background:#fffbeb;color:#0f2346;white-space:pre-wrap;font-size:16px;line-height:1.55}
    .next{padding:10px 18px;background:#1e3a8a;font-size:13px;font-weight:700;color:#dbeafe}
    .ctrl{padding:12px 16px;background:#081630;display:flex;gap:8px;flex-wrap:wrap}
    button{flex:1;min-width:110px;border:0;border-radius:10px;padding:12px;font-weight:800;font-size:15px;cursor:pointer;background:#2563eb;color:#fff}
    button.sec{background:#334155}button.warn{background:#dc2626}button.mint{background:#0f8a5f}
    #n-audio{display:none;padding:10px 16px;background:#172554;gap:8px;flex-wrap:wrap}
  </style></head><body>
    <div class="top"><div id="n-pos" class="pos"></div><h2 id="n-title"></h2></div>
    <div id="n-body" class="main"></div>
    <div id="n-audio">
      <button class="mint" onclick="opener.aPlay()">▶ Play / Pause Audio</button>
      <button class="sec" onclick="opener.aJump(-5)">⏪ -5s</button>
      <button class="warn" onclick="opener.aStop()">⏹ Stop</button>
      <button class="sec" onclick="opener.aSpeed()">🐢 0.85× / 1×</button>
    </div>
    <div id="n-next" class="next"></div>
    <div class="ctrl">
      <button class="sec" onclick="opener.prevSlide()">◀ Prev</button>
      <button onclick="opener.advance()">Next / Reveal ▶</button>
    </div>
  </body></html>`);
  notesWin.document.close();
  notesWin.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight' || e.key === ' ') { e.preventDefault(); advance(); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); prevSlide(); }
  });
  syncNotesWindow();
}

function advance() { const s = SLIDES[idx]; if (step < (s.clicks || 0)) { step++; render(); } else if (idx < SLIDES.length - 1) { idx++; step = 0; render(); } }
function prevSlide() { if (step > 0) { step--; render(); } else if (idx > 0) { idx--; step = 0; render(); } }
function toggleNotes() { document.getElementById('notes').classList.toggle('open'); }
function toggleFS() { if (!document.fullscreenElement) document.documentElement.requestFullscreen?.(); else document.exitFullscreen?.(); }
function aPlay() { const a = document.getElementById('track8e'); if (a) { if (a.paused) a.play(); else a.pause(); } }
function aStop() { const a = document.getElementById('track8e'); if (a) { a.pause(); a.currentTime = 0; } }
function aJump(d) { const a = document.getElementById('track8e'); if (a) { a.currentTime = Math.max(0, a.currentTime + d); } }
function aSpeed() { const a = document.getElementById('track8e'); const b = document.getElementById('spdBtn'); if (a) { a.playbackRate = a.playbackRate < 1 ? 1.0 : 0.85; b.classList.toggle('active', a.playbackRate < 1); b.textContent = a.playbackRate < 1 ? '⚡ 1.0× Normal' : '🐢 0.85× Slow'; } }

document.addEventListener('keydown', (e) => {
  if (e.target && e.target.tagName === 'AUDIO') return;
  if (e.key === 'ArrowRight' || e.key === ' ') { e.preventDefault(); advance(); }
  else if (e.key === 'ArrowLeft') { e.preventDefault(); prevSlide(); }
  else if (e.key.toLowerCase() === 'n') toggleNotes();
  else if (e.key.toLowerCase() === 'p') popOutNotes();
  else if (e.key.toLowerCase() === 'f') toggleFS();
});
window.addEventListener('beforeunload', () => { if (notesWin && !notesWin.closed) notesWin.close(); });
render();
</script>
</body>
</html>
"""


def build_offline_html_presenter(assets_dir: Path, notes_list: list, output_html: Path):
    """Write a completely self-contained offline HTML5 presenter with embedded MP3 & images."""
    slides = build_offline_slide_models(assets_dir, notes_list)
    payload = json.dumps(slides, ensure_ascii=False).replace("</script>", "<\\/script>")
    html = HTML_TEMPLATE.replace("__SLIDES_JSON__", payload)
    output_html.write_text(html, encoding="utf-8")
    print(f"Generated {output_html} ({output_html.stat().st_size:,} bytes)")
