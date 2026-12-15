"""Offline JavaScript for Classes III A & III B Day 2 (auto-start count-up class timer, ABC speech, 18-word Missing Letters game, Goodbye MP3)."""

import json
from iiiab_data import MISSING_WORDS, TEACHER_NOTES


def build_iiiab_js(rasp_uri: str, gb_uri: str) -> str:
    mg_payload = [{"w": w, "g": g, "ico": ico} for w, g, ico in MISSING_WORDS]
    return f"""
const NOTES = {json.dumps(TEACHER_NOTES)};
const MG = {json.dumps(mg_payload)};
const RASP_URI = {json.dumps(rasp_uri)};
const GB_SRC = {json.dumps(gb_uri)};
const slides = Array.from(document.querySelectorAll('.slide'));
let cur = 0;

/* Auto-Start Count-Up Class Clock (starts on Play Hello OR slide navigation!) */
let clsSec = 0, clsIv = null, clsStarted = false;
const drawCls = () => {{
  const el = document.getElementById('cls-clock');
  el.textContent = String(Math.floor(clsSec / 60)).padStart(2, '0') + ':' + String(clsSec % 60).padStart(2, '0');
  el.style.color = clsSec >= 3000 ? '#dc2626' : '#059669';
}};
function startClassClock() {{
  if (clsStarted) return;
  clsStarted = true;
  document.getElementById('cls-dot').style.background = '#10b981';
  clsIv = setInterval(() => {{ clsSec++; drawCls(); }}, 1000);
  drawCls();
}}
function toggleClassClock() {{
  if (!clsStarted) {{ startClassClock(); return; }}
  if (clsIv) {{ clearInterval(clsIv); clsIv = null; document.getElementById('cls-dot').style.background = '#f59e0b'; }}
  else {{ document.getElementById('cls-dot').style.background = '#10b981'; clsIv = setInterval(() => {{ clsSec++; drawCls(); }}, 1000); }}
}}
function resetClassClock() {{
  clearInterval(clsIv); clsIv = null; clsSec = 0; clsStarted = false;
  document.getElementById('cls-dot').style.background = '#94a3b8';
  const el = document.getElementById('cls-clock'); el.textContent = '00:00'; el.style.color = '#1e1b4b';
}}

function renderSlide() {{
  slides.forEach((s, i) => s.classList.toggle('active', i === cur));
  const s = slides[cur];
  document.getElementById('top-step').textContent = (cur + 1) + ' / ' + slides.length;
  document.getElementById('top-title').textContent = s.dataset.step || '';
  document.getElementById('top-target').textContent = s.dataset.target || '';
  document.getElementById('notes-body').textContent = NOTES[cur] || '';
  if (cur !== 0) {{ const hv = document.getElementById('hello-video'); if (hv && !hv.paused) hv.pause(); }}
}}
function goTo(i) {{ const n = Math.max(0, Math.min(slides.length - 1, i)); if (n !== cur) startClassClock(); cur = n; renderSlide(); }}
function stepSlide(d) {{ goTo(cur + d); }}
document.addEventListener('keydown', e => {{
  if (e.key === 'ArrowRight' || e.key === 'PageDown') stepSlide(1);
  if (e.key === 'ArrowLeft' || e.key === 'PageUp') stepSlide(-1);
  if (e.key === 'Escape') closeNotes();
}});
function openNotes() {{ document.getElementById('notes-modal').classList.add('open'); }}
function closeNotes() {{ document.getElementById('notes-modal').classList.remove('open'); }}
function playHello() {{ const v = document.getElementById('hello-video'); if (v.paused) {{ startClassClock(); v.play(); }} else v.pause(); }}
function toggleExp(boxId, btnId) {{
  const on = document.getElementById(boxId).classList.toggle('expanded');
  document.getElementById(btnId).textContent = on ? '✕ Smaller' : '⛶ Bigger';
}}
document.getElementById('hello-video')?.addEventListener('play', startClassClock);

/* Slide 2: Date & 2-Part Weather */
const DATES = ['Wednesday, 16 December', 'Monday, 21 December', 'Tuesday, 22 December'];
let dateIdx = 0, curSky = 'sunny', curTemp = 'cold';
function cycleDate() {{ dateIdx = (dateIdx + 1) % DATES.length; document.getElementById('date-text').textContent = DATES[dateIdx]; }}
function updateWeather() {{ const c = curSky + ' and ' + curTemp; document.querySelectorAll('.w-fill').forEach(e => e.textContent = c); }}
function pickSky(b) {{ document.querySelectorAll('.wbtn').forEach(x => x.classList.remove('on')); b.classList.add('on'); curSky = b.dataset.sky; updateWeather(); }}
function pickTemp(b) {{ document.querySelectorAll('.tbtn').forEach(x => x.classList.remove('on')); b.classList.add('on'); curTemp = b.dataset.temp; updateWeather(); }}

/* Speech Helper + Slide 5 ABC */
function speakTxt(txt) {{ try {{ if ('speechSynthesis' in window) {{ window.speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(txt); u.lang = 'en-GB'; u.rate = 0.85; window.speechSynthesis.speak(u); }} }} catch (e) {{}} }}
function tapABC(b) {{
  document.querySelectorAll('.abc-tile.lit').forEach(x => x.classList.remove('lit'));
  b.classList.add('lit');
  document.getElementById('abc-spot').textContent = b.dataset.ltr + ' ' + b.dataset.ltr.toLowerCase() + '  ·  ' + b.dataset.ph;
  speakTxt(b.dataset.ltr);
}}

/* Slide 6: Plain 18-Word Missing Letters Team Game */
let mgIdx = 0, sc = [0, 0];
function addPt(t) {{ sc[t - 1]++; document.getElementById('t' + t + '-sc').textContent = sc[t - 1]; }}
function renderMG() {{
  const item = MG[mgIdx];
  document.getElementById('mg-num').textContent = mgIdx + 1;
  const icoBox = document.getElementById('mg-ico');
  if (item.ico === 'RASPBERRY') {{
    icoBox.innerHTML = '<img src="' + RASP_URI + '" alt="raspberry" style="height:74px;width:74px;object-fit:contain;"/>';
  }} else {{
    icoBox.textContent = item.ico;
  }}
  const slots = document.getElementById('mg-slots');
  slots.innerHTML = '';
  Array.from(item.w).forEach((ch, idx) => {{
    if (ch === ' ') {{
      const sp = document.createElement('span'); sp.style.width = '20px'; slots.appendChild(sp); return;
    }}
    const el = document.createElement('button');
    const isGap = item.g.includes(idx);
    el.className = isGap ? 'ltr-slot gap fd' : 'ltr-slot fd';
    el.textContent = isGap ? '_' : ch;
    el.dataset.ch = ch;
    if (isGap) el.onclick = () => {{ el.textContent = ch; el.classList.add('rev'); }};
    slots.appendChild(el);
  }});
}}
function revealMG() {{ document.querySelectorAll('#mg-slots .gap').forEach(el => {{ el.textContent = el.dataset.ch; el.classList.add('rev'); }}); }}
function speakMG() {{ speakTxt(MG[mgIdx].w); }}
function nextMG() {{ mgIdx = (mgIdx + 1) % MG.length; renderMG(); }}
function prevMG() {{ mgIdx = (mgIdx - 1 + MG.length) % MG.length; renderMG(); }}

/* Slide 7: Secret Message Spelling Dictation ("I LIKE ICE CREAM! / I DON'T LIKE PEAS!") */
let secShown = false;
function buildSecretRow(rowId, str) {{
  const box = document.getElementById(rowId);
  box.innerHTML = '';
  Array.from(str).forEach(ch => {{
    if (ch === ' ') {{ const sp = document.createElement('span'); sp.style.width = '22px'; box.appendChild(sp); return; }}
    if (ch === "'" || ch === '!') {{
      const p = document.createElement('span'); p.className = 'fd';
      p.style.cssText = 'font-size:32px;font-weight:900;color:#4f46e5;padding:0 2px;'; p.textContent = ch;
      box.appendChild(p); return;
    }}
    const b = document.createElement('button');
    b.className = 'ltr-slot gap sec-tile fd';
    b.style.cssText = 'min-width:42px;height:54px;font-size:30px;';
    b.dataset.ch = ch; b.textContent = '_';
    b.onclick = () => {{ b.textContent = ch; b.classList.add('rev'); }};
    box.appendChild(b);
  }});
}}
function toggleSecret() {{
  secShown = !secShown;
  document.querySelectorAll('.sec-tile').forEach(b => {{
    b.textContent = secShown ? b.dataset.ch : '_';
    b.classList.toggle('rev', secShown);
  }});
  document.getElementById('sec-btn').textContent = secShown ? '🙈 Hide Secret Message' : '👁️ Reveal Secret Message!';
  if (secShown) speakTxt("I like ice cream! I don't like peas!");
}}
function resetSecret() {{ secShown = false; document.querySelectorAll('.sec-tile').forEach(b => {{ b.textContent = '_'; b.classList.remove('rev'); }}); document.getElementById('sec-btn').textContent = '👁️ Reveal Secret Message!'; }}
buildSecretRow('sec-row-1', 'I LIKE ICE CREAM!');
buildSecretRow('sec-row-2', "I DON'T LIKE PEAS!");

/* Slide 8: Goodbye MP3 Player */
const gbAudio = new Audio(GB_SRC);
gbAudio.addEventListener('timeupdate', () => {{
  const d = gbAudio.duration || 1, s = Math.floor(gbAudio.currentTime);
  document.getElementById('fill-gb').style.width = ((gbAudio.currentTime / d) * 100) + '%';
  document.getElementById('time-gb').textContent = Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0');
}});
gbAudio.addEventListener('ended', () => {{ document.getElementById('btn-gb').textContent = '▶ Play Goodbye Song'; }});
function toggleGB() {{ if (gbAudio.paused) {{ gbAudio.play(); document.getElementById('btn-gb').textContent = '⏸ Pause'; }} else {{ gbAudio.pause(); document.getElementById('btn-gb').textContent = '▶ Play Goodbye Song'; }} }}
function restartGB() {{ gbAudio.currentTime = 0; gbAudio.play(); document.getElementById('btn-gb').textContent = '⏸ Pause'; }}
function seekGB(e) {{ const r = e.currentTarget.getBoundingClientRect(); gbAudio.currentTime = ((e.clientX - r.left) / r.width) * (gbAudio.duration || 0); }}

renderMG(); renderSlide();
"""
