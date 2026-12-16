"""Interactive offline JavaScript for Class IV C Day 3 HTML5 deck (1-min 5-round team game, Track 2 bags, Q->A matcher!)."""

import json
from ivc_data import BUILDER_QS, TEACHER_NOTES


def build_ivc_js(fc_uris: dict, t2_mp3_uri: str, gb_mp3_uri: str) -> str:
    b_payload = [
        {"img": fc_uris[slug], "cnt": cnt, "q": q, "st": st, "art": art, "obj": obj}
        for slug, cnt, q, st, art, obj in BUILDER_QS
    ]
    return f"""
const NOTES = {json.dumps(TEACHER_NOTES)};
const BQS = {json.dumps(b_payload)};
const T2_SRC = {json.dumps(t2_mp3_uri)};
const GB_SRC = {json.dumps(gb_mp3_uri)};
const slides = Array.from(document.querySelectorAll('.slide'));
let cur = 0;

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
function goTo(i) {{ const next = Math.max(0, Math.min(slides.length - 1, i)); if (next !== cur) startClassClock(); cur = next; renderSlide(); }}
function stepSlide(d) {{ goTo(cur + d); }}
document.addEventListener('keydown', e => {{
  if (e.key === 'ArrowRight' || e.key === 'PageDown') stepSlide(1);
  if (e.key === 'ArrowLeft' || e.key === 'PageUp') stepSlide(-1);
  if (e.key === 'Escape') {{ closeNotes(); closeFC(); }}
}});
function openNotes() {{ document.getElementById('notes-modal').classList.add('open'); }}
function closeNotes() {{ document.getElementById('notes-modal').classList.remove('open'); }}
function playHello() {{ const v = document.getElementById('hello-video'); if (v.paused) {{ startClassClock(); v.play(); }} else v.pause(); }}
let clsSec = 0, clsIv = null, clsStarted = false;
const drawCls = () => {{ const el = document.getElementById('cls-clock'); el.textContent = String(Math.floor(clsSec / 60)).padStart(2, '0') + ':' + String(clsSec % 60).padStart(2, '0'); el.style.color = clsSec >= 3000 ? '#dc2626' : '#059669'; }};
function startClassClock() {{ if (clsStarted) return; clsStarted = true; document.getElementById('cls-dot').style.background = '#10b981'; clsIv = setInterval(() => {{ clsSec++; drawCls(); }}, 1000); drawCls(); }}
function toggleClassClock() {{ if (!clsStarted) {{ startClassClock(); return; }} if (clsIv) {{ clearInterval(clsIv); clsIv = null; document.getElementById('cls-dot').style.background = '#f59e0b'; }} else {{ document.getElementById('cls-dot').style.background = '#10b981'; clsIv = setInterval(() => {{ clsSec++; drawCls(); }}, 1000); }} }}
function resetClassClock() {{ clearInterval(clsIv); clsIv = null; clsSec = 0; clsStarted = false; document.getElementById('cls-dot').style.background = '#94a3b8'; const el = document.getElementById('cls-clock'); el.textContent = '00:00'; el.style.color = '#1e1b4b'; }}
document.getElementById('hello-video')?.addEventListener('play', startClassClock);
function toggleExp(boxId, btnId) {{
  const on = document.getElementById(boxId).classList.toggle('expanded');
  document.getElementById(btnId).textContent = on ? '✕ Smaller' : '⛶ Bigger';
}}

/* Slide 2: Date & 2-Part Weather Combos */
const DATES = ['Wednesday, 16 December', 'Friday, 18 December', 'Monday, 21 December'];
let dateIdx = 0, curSky = 'sunny', curTemp = 'cold';
function cycleDate() {{ dateIdx = (dateIdx + 1) % DATES.length; document.getElementById('date-text').textContent = DATES[dateIdx]; }}
function updateWeather() {{ const c = curSky + ' and ' + curTemp; document.querySelectorAll('.w-fill').forEach(e => e.textContent = c); }}
function pickSky(b) {{ document.querySelectorAll('.wbtn').forEach(x => x.classList.remove('on')); b.classList.add('on'); curSky = b.dataset.sky; updateWeather(); }}
function pickTemp(b) {{ document.querySelectorAll('.tbtn').forEach(x => x.classList.remove('on')); b.classList.add('on'); curTemp = b.dataset.temp; updateWeather(); }}

/* Reusable Countdown Timers */
function makeTimer(dispId, btnId, secs, idleLabel) {{
  let rem = secs, iv = null;
  const fmt = s => String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0');
  const draw = () => {{ document.getElementById(dispId).textContent = fmt(rem); }};
  return {{
    toggle() {{
      const b = document.getElementById(btnId);
      if (iv) {{ clearInterval(iv); iv = null; b.textContent = idleLabel; return; }}
      b.textContent = 'Pause';
      iv = setInterval(() => {{ if (rem > 0) {{ rem--; draw(); }} else {{ clearInterval(iv); iv = null; b.textContent = 'Time!'; }} }}, 1000);
    }},
    reset() {{ clearInterval(iv); iv = null; rem = secs; draw(); document.getElementById(btnId).textContent = idleLabel; }}
  }};
}}
const tPH = makeTimer('phello-disp', 'phello-btn', 120, 'Start 2m');
const t1m = makeTimer('g1m-disp', 'g1m-btn', 60, 'Start 1m');
const tSp = makeTimer('sp-disp', 'sp-btn', 240, 'Start 4m');
const tPQA = makeTimer('pqa-disp', 'pqa-btn', 180, 'Start 3m');
function togglePHello() {{ tPH.toggle(); }}
function resetPHello() {{ tPH.reset(); }}
function toggleG1m() {{ t1m.toggle(); }}
function resetG1m() {{ t1m.reset(); }}
function toggleSp() {{ tSp.toggle(); }}
function resetSp() {{ tSp.reset(); }}
function togglePQA() {{ tPQA.toggle(); }}
function resetPQA() {{ tPQA.reset(); }}

/* Slide 4: 12 Flashcards — Giant Full-Screen Spotlight -> Tap to Reveal Word -> Tap to Close! */
let activeFC = null, fcRevealed = false;
function openFC(b) {{
  activeFC = b; fcRevealed = false;
  document.getElementById('fc-big-img').src = b.dataset.img;
  document.getElementById('fc-big-lbl').textContent = '';
  document.getElementById('fc-big-hint').textContent = '👆 Tap card to reveal word!';
  document.getElementById('fc-modal').classList.add('open');
}}
function tapFCModal() {{
  if (!activeFC) return;
  if (!fcRevealed) {{
    fcRevealed = true;
    const lbl = activeFC.dataset.lbl;
    document.getElementById('fc-big-lbl').textContent = lbl;
    document.getElementById('fc-big-hint').textContent = '✅ Tap again to go back!';
    activeFC.classList.add('flipped');
    speakTxt(lbl);
  }} else {{
    closeFC();
  }}
}}
function closeFC() {{ document.getElementById('fc-modal').classList.remove('open'); activeFC = null; }}
function flipAll(st) {{ document.querySelectorAll('.flip-card').forEach(c => c.classList.toggle('flipped', st)); }}

/* Slide 5: 1-Minute 5-Round Team Grammar Builder (Drag OR Tap, Purely Visual Counts!) */
let bIdx = 0, curTeam = 1, curRound = 1, tSc = [0, 0], slots = ['', '', ''];
function setTeam(n) {{
  curTeam = n;
  document.getElementById('t1-btn').style.outline = n === 1 ? '4px solid #fbbf24' : 'none';
  document.getElementById('t2-btn').style.outline = n === 2 ? '4px solid #4f46e5' : 'none';
}}
function nextRound() {{
  curRound = (curRound % 5) + 1;
  document.getElementById('rd-num').textContent = curRound;
  t1m.reset();
}}
function renderBQ() {{
  const q = BQS[bIdx];
  slots = ['', '', ''];
  [0, 1, 2].forEach(i => {{
    document.getElementById('slot-txt-' + i).textContent = 'Drop / Tap';
    document.getElementById('slot-' + i).className = 'drop-slot';
  }});
  const pics = document.getElementById('ws-pics');
  pics.innerHTML = '';
  for (let k = 0; k < q.cnt; k++) {{
    const im = document.createElement('img');
    im.src = q.img;
    im.style.cssText = 'height:46px;max-width:56px;object-fit:contain;border-radius:6px;border:2px solid #cbd5e1;background:#fff;padding:2px;';
    pics.appendChild(im);
  }}
  document.getElementById('ws-q').textContent = '❓ "' + q.q + '"';
  document.getElementById('ws-fb').textContent = '';
}}
function allowDrop(e, el) {{ e.preventDefault(); el.style.background = '#e0e7ff'; }}
function leaveDrop(el) {{ el.style.background = ''; }}
function dragChip(e, el) {{ e.dataTransfer.setData('text/plain', el.dataset.slot + '|' + el.dataset.val); }}
function dropChip(e, targetSlot) {{
  e.preventDefault();
  const parts = e.dataTransfer.getData('text/plain').split('|');
  if (parts.length === 2 && Number(parts[0]) === targetSlot) setSlotVal(targetSlot, parts[1]);
}}
function placeChip(el) {{ setSlotVal(Number(el.dataset.slot), el.dataset.val); }}
function clearSlot(i) {{ slots[i] = ''; document.getElementById('slot-txt-' + i).textContent = 'Drop / Tap'; document.getElementById('slot-' + i).className = 'drop-slot'; }}
function setSlotVal(i, v) {{
  slots[i] = v;
  document.getElementById('slot-txt-' + i).textContent = v;
  document.getElementById('slot-' + i).className = 'drop-slot filled';
  checkBuilder();
}}
function checkBuilder() {{
  if (!slots[0] || !slots[1] || !slots[2]) return;
  const q = BQS[bIdx];
  const ok = q.st.includes(slots[0]) && slots[1] === q.art && slots[2] === q.obj;
  const fb = document.getElementById('ws-fb');
  if (ok) {{
    [0, 1, 2].forEach(i => document.getElementById('slot-' + i).className = 'drop-slot good');
    tSc[curTeam - 1]++;
    document.getElementById('t1-sc').textContent = tSc[0];
    document.getElementById('t2-sc').textContent = tSc[1];
    fb.style.color = '#059669';
    fb.textContent = '🎉 +1 Team ' + curTeam + '!';
    setTimeout(() => {{ nextBQ(); }}, 850);
  }} else {{
    fb.style.color = '#dc2626';
    fb.textContent = '🤔 Check 1 vs 2+ and a/an!';
  }}
}}
function nextBQ() {{ bIdx = (bIdx + 1) % BQS.length; renderBQ(); }}

/* Slide 6: ABC Speech */
function speakTxt(txt) {{ try {{ if ('speechSynthesis' in window) {{ window.speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(txt); u.lang = 'en-GB'; u.rate = 0.85; window.speechSynthesis.speak(u); }} }} catch (e) {{}} }}
function tapABC(b) {{
  document.querySelectorAll('.abc-tile.lit').forEach(x => x.classList.remove('lit'));
  b.classList.add('lit');
  document.getElementById('abc-spot').textContent = b.dataset.ltr + ' ' + b.dataset.ltr.toLowerCase() + '  ·  ' + b.dataset.ph;
  speakTxt(b.dataset.ltr);
}}

/* Slide 7: Track 2 Bags Reveal */
function revBag(b) {{ b.querySelector('.b-txt').textContent = b.dataset.ans; b.style.background = '#d1fae5'; b.querySelector('.b-txt').style.background = '#059669'; }}
function revAllBags() {{ document.querySelectorAll('.bag-rev').forEach(revBag); }}
function resetBags() {{
  document.querySelectorAll('.bag-rev').forEach((b, i) => {{
    if (i === 2) return;
    b.style.background = '#fff';
    b.querySelector('.b-txt').textContent = '👆 Tap';
  }});
}}

/* Slide 8: Unit 1 Spelling Check-Up Answer Toggle (After Collecting!) */
let spShown = false;
function toggleSpellAns() {{
  spShown = !spShown;
  document.querySelectorAll('.sp-ans').forEach(el => {{
    el.textContent = spShown ? el.dataset.ans : el.dataset.blank;
    el.style.color = spShown ? '#059669' : '#1e1b4b';
  }});
  document.getElementById('sp-rev-btn').textContent = spShown ? '🙈 Hide Answers' : '👁️ Answers (After Collecting!)';
}}

/* Slide 9: Question -> Answer Connection Matcher */
let selQ = null;
function pickQ(b) {{
  if (b.classList.contains('ok')) return;
  document.querySelectorAll('[data-q]').forEach(x => x.classList.remove('sel'));
  b.classList.add('sel'); selQ = b;
  document.getElementById('qa-status').textContent = 'Now tap the matching ANSWER on the right!';
}}
function pickA(b) {{
  if (!selQ || b.classList.contains('ok')) return;
  if (selQ.dataset.q === b.dataset.a) {{
    selQ.classList.remove('sel'); selQ.classList.add('ok'); b.classList.add('ok'); selQ = null;
    document.getElementById('qa-status').textContent = '🎉 Spot on! That Question matches that Answer!';
  }} else {{
    document.getElementById('qa-status').textContent = '🤔 Not quite — listen to the question word!';
  }}
}}
function resetQA() {{
  selQ = null;
  document.querySelectorAll('[data-q],[data-a]').forEach(x => x.classList.remove('sel', 'ok'));
  document.getElementById('qa-status').textContent = '👆 Tap a Question on the left → then tap its matching Answer on the right!';
}}

/* Slide 9: Swap Partner A <-> B Role Badges */
let abSwapped = false;
function swapAB() {{
  abSwapped = !abSwapped;
  const bar = document.getElementById('ab-role-bar');
  if (!abSwapped) {{
    bar.innerHTML = '<span class="fd" style="background:#d97706;color:#fff;font-weight:900;font-size:14.5px;padding:3px 14px;border-radius:999px;">🅰️ ASKER = PARTNER A (asks 1–4)</span><span class="fd" style="font-size:18px;font-weight:900;color:#4f46e5;">➡️</span><span class="fd" style="background:#0284c7;color:#fff;font-weight:900;font-size:14.5px;padding:3px 14px;border-radius:999px;">🅱️ ANSWERER = PARTNER B</span>';
  }} else {{
    bar.innerHTML = '<span class="fd" style="background:#0284c7;color:#fff;font-weight:900;font-size:14.5px;padding:3px 14px;border-radius:999px;">🅱️ ASKER = PARTNER B (asks 1–4)</span><span class="fd" style="font-size:18px;font-weight:900;color:#4f46e5;">➡️</span><span class="fd" style="background:#d97706;color:#fff;font-weight:900;font-size:14.5px;padding:3px 14px;border-radius:999px;">🅰️ ANSWERER = PARTNER A</span>';
  }}
  document.querySelectorAll('.ab-ask').forEach(el => {{
    el.textContent = abSwapped ? '🅱️ asks' : '🅰️ asks';
    el.style.background = abSwapped ? '#0284c7' : '#d97706';
  }});
  document.querySelectorAll('.ab-ans').forEach(el => {{
    el.textContent = abSwapped ? '🅰️' : '🅱️';
    el.style.color = abSwapped ? '#d97706' : '#0284c7';
  }});
}}

/* Audio Players (Track 2 + Goodbye) */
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

setTeam(1); renderBQ(); renderSlide();
"""
