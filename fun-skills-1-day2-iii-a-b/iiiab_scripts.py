"""Offline JavaScript for Classes III A & III B Day 2 (auto-start count-up class timer, ABC speech, 18-word Missing Letters game, Goodbye MP3)."""

import json
from iiiab_data import MISSING_WORDS, TEACHER_NOTES


def build_iiiab_js(rasp_uri: str, t2_uri: str, gb_uri: str) -> str:
    mg_payload = [{"w": w, "g": g, "ico": ico} for w, g, ico in MISSING_WORDS]
    return f"""
const NOTES = {json.dumps(TEACHER_NOTES)};
const MG = {json.dumps(mg_payload)};
const RASP_URI = {json.dumps(rasp_uri)};
const T2_SRC = {json.dumps(t2_uri)};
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
  if (cur !== 6 && !t2Audio.paused) {{ t2Audio.pause(); document.getElementById('btn-t2').textContent = '▶ Play Track 2'; }}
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

/* Slide 6: Solo Challenge — Missing Letters (30s / 45s Timer + Interactive Letter Bank!) */
let mgIdx = 0, mgLen = 30, mgRem = 30, mgIv = null;
const DISTRACT = ['a','e','i','o','u','r','s','t','l','n','p','c','k','y','b'];
const drawMGTime = () => {{ const el = document.getElementById('mg-disp'); el.textContent = '00:' + String(mgRem).padStart(2, '0'); el.style.color = mgRem <= 5 ? '#dc2626' : '#0f172a'; }};
function setMGSec(s) {{
  mgLen = s;
  document.getElementById('mg-m30').style.cssText = s === 30 ? 'background:#0284c7;color:#fff;font-weight:900;font-size:12.5px;padding:4px 9px;border-radius:8px;' : 'background:#fff;border:2px solid #0284c7;color:#0c4a6e;font-weight:900;font-size:12.5px;padding:4px 9px;border-radius:8px;';
  document.getElementById('mg-m45').style.cssText = s === 45 ? 'background:#0284c7;color:#fff;font-weight:900;font-size:12.5px;padding:4px 9px;border-radius:8px;' : 'background:#fff;border:2px solid #0284c7;color:#0c4a6e;font-weight:900;font-size:12.5px;padding:4px 9px;border-radius:8px;';
  resetMGTimer();
}}
function toggleMGTimer() {{
  const b = document.getElementById('mg-tbtn');
  if (mgIv) {{ clearInterval(mgIv); mgIv = null; b.textContent = 'Start'; return; }}
  if (mgRem === 0) mgRem = mgLen;
  b.textContent = 'Pause';
  mgIv = setInterval(() => {{
    if (mgRem > 0) {{ mgRem--; drawMGTime(); }}
    else {{ clearInterval(mgIv); mgIv = null; b.textContent = 'Time!'; document.getElementById('mg-fb').textContent = '⏰ TIME! Pencils down — tap Reveal & check (+1 ⭐)!'; }}
  }}, 1000);
}}
function resetMGTimer() {{ clearInterval(mgIv); mgIv = null; mgRem = mgLen; drawMGTime(); document.getElementById('mg-tbtn').textContent = 'Start'; }}
function renderMG() {{
  resetMGTimer();
  const item = MG[mgIdx];
  document.getElementById('mg-num').textContent = mgIdx + 1;
  const fb = document.getElementById('mg-fb');
  fb.style.color = '#0284c7';
  fb.textContent = '✏️ Write the full word in your notebook! Then check from the letter bank!';
  const icoBox = document.getElementById('mg-ico');
  if (item.ico === 'RASPBERRY') {{
    icoBox.innerHTML = '<img src="' + RASP_URI + '" alt="raspberry" style="height:68px;width:68px;object-fit:contain;"/>';
  }} else {{
    icoBox.textContent = item.ico;
  }}
  const slots = document.getElementById('mg-slots');
  slots.innerHTML = '';
  const needed = [];
  Array.from(item.w).forEach((ch, idx) => {{
    if (ch === ' ') {{ const sp = document.createElement('span'); sp.style.width = '20px'; slots.appendChild(sp); return; }}
    const el = document.createElement('button');
    const isGap = item.g.includes(idx);
    el.className = isGap ? 'ltr-slot gap fd' : 'ltr-slot fd';
    el.textContent = isGap ? '_' : ch;
    el.dataset.ch = ch;
    if (isGap) {{ needed.push(ch); el.onclick = () => {{ el.textContent = ch; el.classList.add('rev'); }}; }}
    slots.appendChild(el);
  }});
  const pool = Array.from(new Set(needed));
  for (const d of DISTRACT) {{ if (pool.length >= Math.max(7, needed.length + 3)) break; if (!pool.includes(d)) pool.push(d); }}
  pool.sort((a, b) => a.localeCompare(b));
  const bank = document.getElementById('mg-bank');
  bank.innerHTML = '';
  pool.forEach(ltr => {{
    const btn = document.createElement('button');
    btn.className = 'fd';
    btn.textContent = ltr;
    btn.style.cssText = 'min-width:52px;height:52px;border-radius:12px;background:#fff;border:3px solid #4f46e5;font-size:26px;font-weight:900;color:#1e1b4b;box-shadow:0 3px 0 #4f46e5;';
    btn.onclick = () => pickMGLetter(ltr, btn);
    bank.appendChild(btn);
  }});
}}
function pickMGLetter(ltr, btn) {{
  const openGaps = Array.from(document.querySelectorAll('#mg-slots .gap:not(.rev)'));
  const match = openGaps.find(el => el.dataset.ch === ltr);
  const fb = document.getElementById('mg-fb');
  if (match) {{
    match.textContent = ltr; match.classList.add('rev');
    if (!openGaps.slice(1).some(el => el.dataset.ch === ltr) && openGaps.filter(el => el.dataset.ch === ltr).length <= 1) {{
      btn.style.background = '#d1fae5'; btn.style.borderColor = '#059669'; btn.style.color = '#065f46';
    }}
    const left = document.querySelectorAll('#mg-slots .gap:not(.rev)').length;
    if (left === 0) {{
      fb.style.color = '#059669'; fb.textContent = '🎉 ' + MG[mgIdx].w.toUpperCase() + '! Got it right? Give yourself +1 ⭐!';
      speakTxt(MG[mgIdx].w);
    }} else {{
      fb.style.color = '#059669'; fb.textContent = '✅ Yes! "' + ltr + '"! Keep going!';
    }}
  }} else {{
    btn.style.background = '#fee2e2'; btn.style.borderColor = '#dc2626';
    fb.style.color = '#dc2626'; fb.textContent = '🤔 Not "' + ltr + '" — try another letter!';
    setTimeout(() => {{ btn.style.background = '#fff'; btn.style.borderColor = '#4f46e5'; }}, 450);
  }}
}}
function revealMG() {{ document.querySelectorAll('#mg-slots .gap').forEach(el => {{ el.textContent = el.dataset.ch; el.classList.add('rev'); }}); document.getElementById('mg-fb').textContent = '✅ ' + MG[mgIdx].w.toUpperCase() + '!'; }}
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

/* Slide 7: Track 2 Gap-Fill <-> Picture Toggle, Hotspots & Audio */
let t2PicMode = false;
function toggleT2Mode() {{
  t2PicMode = !t2PicMode;
  document.getElementById('t2-gap-box').style.display = t2PicMode ? 'none' : 'grid';
  document.getElementById('t2-pic-box').style.display = t2PicMode ? 'flex' : 'none';
  document.getElementById('t2-mode-btn').textContent = t2PicMode ? '📝 Switch to Gap-Fill' : '🖼️ Switch to Picture';
}}
function revSpot(b) {{ b.textContent = b.dataset.name; b.style.background = '#d1fae5'; b.style.borderColor = '#059669'; b.style.color = '#065f46'; }}
function revGap(b) {{ b.textContent = b.dataset.name; b.style.background = '#d1fae5'; b.style.border = '2px solid #059669'; b.style.color = '#065f46'; }}
function revAllSpots() {{ document.querySelectorAll('.t2-spot').forEach(revSpot); document.querySelectorAll('.t2-gap').forEach(revGap); }}
function resetSpots() {{
  document.querySelectorAll('.t2-spot').forEach(b => {{ b.textContent = '❓ Tap'; b.style.background = '#e2e8f0'; b.style.borderColor = '#64748b'; b.style.color = '#475569'; }});
  document.querySelectorAll('.t2-gap').forEach(b => {{ b.textContent = '❓ Tap'; b.style.background = '#fef3c7'; b.style.border = '2px dashed #d97706'; b.style.color = '#b45309'; }});
}}
function wireAudio(src, btnId, fillId, timeId, lbl) {{
  const a = new Audio(src);
  a.addEventListener('timeupdate', () => {{
    const d = a.duration || 1, s = Math.floor(a.currentTime);
    document.getElementById(fillId).style.width = ((a.currentTime / d) * 100) + '%';
    document.getElementById(timeId).textContent = Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0');
  }});
  a.addEventListener('ended', () => {{ document.getElementById(btnId).textContent = lbl; }});
  return a;
}}
const t2Audio = wireAudio(T2_SRC, 'btn-t2', 'fill-t2', 'time-t2', '▶ Play Track 2');
const gbAudio = wireAudio(GB_SRC, 'btn-gb', 'fill-gb', 'time-gb', '▶ Play Goodbye Song');
function toggleT2() {{ if (t2Audio.paused) {{ t2Audio.play(); document.getElementById('btn-t2').textContent = '⏸ Pause'; }} else {{ t2Audio.pause(); document.getElementById('btn-t2').textContent = '▶ Play Track 2'; }} }}
function restartT2() {{ t2Audio.currentTime = 0; t2Audio.play(); document.getElementById('btn-t2').textContent = '⏸ Pause'; }}
function seekT2(e) {{ const r = e.currentTarget.getBoundingClientRect(); t2Audio.currentTime = ((e.clientX - r.left) / r.width) * (t2Audio.duration || 0); }}
function toggleGB() {{ if (gbAudio.paused) {{ gbAudio.play(); document.getElementById('btn-gb').textContent = '⏸ Pause'; }} else {{ gbAudio.pause(); document.getElementById('btn-gb').textContent = '▶ Play Goodbye Song'; }} }}
function restartGB() {{ gbAudio.currentTime = 0; gbAudio.play(); document.getElementById('btn-gb').textContent = '⏸ Pause'; }}
function seekGB(e) {{ const r = e.currentTarget.getBoundingClientRect(); gbAudio.currentTime = ((e.clientX - r.left) / r.width) * (gbAudio.duration || 0); }}

renderMG(); renderSlide();
"""
