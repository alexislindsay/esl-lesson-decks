"""Interactive offline JavaScript for Class III C Day 2 HTML5 deck (All 30-word game + Track 2 audio & hotspots!)."""

import json
from fs1_pptx_helpers import MISSING_ITEMS, TEACHER_NOTES


def build_fs1_js(fc_uris: dict, gb_mp3_uri: str, t2_mp3_uri: str) -> str:
    emoji_map = {
        "three": "3️⃣", "blue": "🔵", "pink": "🩷", "green": "🟢", "black": "⚫", "yellow": "🟡",
        "apple": "🍎", "cherry": "🍒", "strawberry": "🍓", "raspberry": "🫐", "blueberry": "🫐",
        "coconut": "🥥", "sushi": "🍣", "ice cream": "🍦", "hi": "👋", "hello": "🗣️",
        "waving": "🙋", "saying": "💬",
    }
    ml_payload = []
    for full, masked, miss, img_name, cat in MISSING_ITEMS:
        slug = img_name.replace(".jpg", "") if img_name else ""
        ml_payload.append({
            "word": full, "masked": masked, "miss": miss, "cat": cat,
            "img": fc_uris.get(slug, ""), "ico": emoji_map.get(full, "✨"),
        })

    return f"""
const NOTES = {json.dumps(TEACHER_NOTES)};
const ALL_ML = {json.dumps(ml_payload)};
const GB_SRC = {json.dumps(gb_mp3_uri)};
const T2_SRC = {json.dumps(t2_mp3_uri)};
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
  if (cur !== 9 && !t2Audio.paused) {{ t2Audio.pause(); document.getElementById('btn-t2').textContent = '▶ Play Track 2'; }}
  if (cur !== 11) {{ const sv = document.getElementById('skit-video'); if (sv && !sv.paused) sv.pause(); }}
}}
function goTo(i) {{ cur = Math.max(0, Math.min(slides.length - 1, i)); renderSlide(); }}
function stepSlide(d) {{ goTo(cur + d); }}
document.addEventListener('keydown', e => {{
  if (e.key === 'ArrowRight' || e.key === 'PageDown') stepSlide(1);
  if (e.key === 'ArrowLeft' || e.key === 'PageUp') stepSlide(-1);
  if (e.key === 'Escape') {{ closeNotes(); closeZoom(); }}
}});

function openNotes() {{ document.getElementById('notes-modal').classList.add('open'); }}
function closeNotes() {{ document.getElementById('notes-modal').classList.remove('open'); }}
function playHello() {{ const v = document.getElementById('hello-video'); if (v.paused) v.play(); else v.pause(); }}
function toggleExp(boxId, btnId) {{
  const on = document.getElementById(boxId).classList.toggle('expanded');
  document.getElementById(btnId).textContent = on ? '✕ Smaller' : '⛶ Bigger';
}}
let clipMode = false;
const skitVid = document.getElementById('skit-video');
if (skitVid) {{ skitVid.addEventListener('timeupdate', () => {{ if (clipMode && skitVid.currentTime >= 6.85) {{ skitVid.pause(); clipMode = false; }} }}); }}
function playGreetingClip() {{ if (!skitVid) return; clipMode = true; skitVid.currentTime = 0; skitVid.play(); }}

/* Date & 2-Part Weather Combo Builder */
const DATES = ['Tuesday, 15 December', 'Wednesday, 16 December', 'Friday, 18 December'];
let dateIdx = 0, curSky = 'sunny', curTemp = 'cold';
function cycleDate() {{ dateIdx = (dateIdx + 1) % DATES.length; document.getElementById('date-text').textContent = DATES[dateIdx]; }}
function updateWeatherText() {{ const c = curSky + ' and ' + curTemp; document.querySelectorAll('.w-fill').forEach(el => el.textContent = c); }}
function pickSky(btn) {{ document.querySelectorAll('.wbtn').forEach(b => b.classList.remove('on')); btn.classList.add('on'); curSky = btn.dataset.sky; updateWeatherText(); }}
function pickTemp(btn) {{ document.querySelectorAll('.tbtn').forEach(b => b.classList.remove('on')); btn.classList.add('on'); curTemp = btn.dataset.temp; updateWeatherText(); }}
function swapSides() {{ const l = document.getElementById('left-half'), r = document.getElementById('right-half'), t = l.innerHTML; l.innerHTML = r.innerHTML; r.innerHTML = t; }}

/* Bobbie Reveals & Spelling Detective */
function revItem(btn) {{ const t = btn.querySelector('.rev-txt'); if (t) t.textContent = btn.dataset.ans; btn.style.background = '#d1fae5'; btn.style.borderColor = '#059669'; }}
function revealAll(grp) {{ document.querySelectorAll('.rev-btn[data-grp="' + grp + '"]').forEach(revItem); }}
let trickyOn = true;
function toggleTricky() {{
  trickyOn = !trickyOn;
  document.getElementById('bank-wrap').classList.toggle('no-hl', !trickyOn);
  document.getElementById('hl-btn').textContent = trickyOn ? '✨ Tricky Letters: ON' : '✨ Tricky Letters: OFF';
}}
function zoomWord(btn) {{
  document.getElementById('z-ico').textContent = btn.dataset.ico;
  document.getElementById('z-word').innerHTML = btn.dataset.pre + '<span class="tricky">' + btn.dataset.hi + '</span>' + btn.dataset.post;
  document.getElementById('zoom-modal').classList.add('open');
  speakWord(btn.dataset.word);
}}
function closeZoom() {{ document.getElementById('zoom-modal').classList.remove('open'); }}

function makeTimer(dispId, btnId, secs) {{
  let rem = secs, iv = null;
  const fmt = s => String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0');
  const draw = () => {{ document.getElementById(dispId).textContent = fmt(rem); }};
  return {{
    toggle() {{
      const b = document.getElementById(btnId);
      if (iv) {{ clearInterval(iv); iv = null; b.textContent = 'Start'; return; }}
      b.textContent = 'Pause';
      iv = setInterval(() => {{ if (rem > 0) {{ rem--; draw(); }} else {{ clearInterval(iv); iv = null; b.textContent = 'Done!'; }} }}, 1000);
    }},
    reset() {{ clearInterval(iv); iv = null; rem = secs; draw(); document.getElementById(btnId).textContent = 'Start'; }}
  }};
}}
const fixT = makeTimer('fix-disp', 'fix-btn', 600), pairT = makeTimer('pair-disp', 'pair-btn', 300);
function toggleFixTimer() {{ fixT.toggle(); }}
function resetFixTimer() {{ fixT.reset(); }}
function togglePairTimer() {{ pairT.toggle(); }}
function resetPairTimer() {{ pairT.reset(); }}

/* ABC Phonics & 3D Flashcards */
function speakWord(txt) {{ try {{ if ('speechSynthesis' in window) {{ window.speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(txt); u.lang = 'en-GB'; u.rate = 0.85; window.speechSynthesis.speak(u); }} }} catch (e) {{}} }}
function tapABC(btn) {{
  document.querySelectorAll('.abc-tile.lit').forEach(t => t.classList.remove('lit'));
  btn.classList.add('lit');
  const l = btn.dataset.ltr, ph = btn.dataset.ph, w = btn.dataset.word, ico = btn.dataset.ico;
  document.getElementById('abc-spot').textContent = ico + '  ' + l + ' ' + l.toLowerCase() + '  ·  ' + ph + '  ·  ' + w;
  speakWord(l + ', ' + w);
}}
function flipCard(btn) {{ btn.classList.toggle('flipped'); }}
function flipAll(state) {{ document.querySelectorAll('.flip-card').forEach(c => c.classList.toggle('flipped', state)); }}

/* Slide 9: 30-Word Missing Letters Team Game (All 30 / School 12 / Bank 18 + Shuffle!) */
let curML = ALL_ML.slice(), mlIdx = 0, mlStep = 0, activeTeam = 1, scores = [0, 0];
function setTeam(n) {{
  activeTeam = n;
  document.getElementById('t1-btn').style.outline = n === 1 ? '4px solid #fbbf24' : 'none';
  document.getElementById('t2-btn').style.outline = n === 2 ? '4px solid #4f46e5' : 'none';
}}
function setMissFilter(cat) {{
  curML = cat === 'all' ? ALL_ML.slice() : ALL_ML.filter(x => x.cat === cat);
  mlIdx = 0;
  ['all', 'school', 'bank'].forEach(k => {{
    const b = document.getElementById('mf-' + k);
    if (!b) return;
    const on = k === cat;
    b.style.background = on ? '#db2777' : '#fff';
    b.style.color = on ? '#fff' : '#0f172a';
  }});
  renderMiss();
}}
function shuffleMiss() {{
  for (let i = curML.length - 1; i > 0; i--) {{ const j = Math.floor(Math.random() * (i + 1)); const t = curML[i]; curML[i] = curML[j]; curML[j] = t; }}
  mlIdx = 0; renderMiss();
}}
function renderMiss() {{
  const item = curML[mlIdx];
  mlStep = 0;
  document.getElementById('ml-prog').textContent = (mlIdx + 1) + ' / ' + curML.length;
  const art = document.getElementById('ml-art');
  art.innerHTML = item.img ? '<img src="' + item.img + '" style="max-height:144px;max-width:230px;object-fit:contain;border-radius:12px;border:3px solid #cbd5e1;padding:6px;background:#fff;"/>' : '<span style="font-size:96px;line-height:1;">' + item.ico + '</span>';
  const slots = document.getElementById('ml-slots');
  slots.innerHTML = '';
  let bCount = 0;
  item.masked.split('   ').forEach((wordPart, wi) => {{
    if (wi > 0) {{ const gap = document.createElement('div'); gap.style.width = '24px'; slots.appendChild(gap); }}
    wordPart.split(' ').forEach(ch => {{
      if (!ch) return;
      const d = document.createElement('div');
      if (ch === '_') {{ d.className = 'mslot blank'; d.id = 'mb-' + bCount; d.textContent = '?'; bCount++; }}
      else {{ d.className = 'mslot'; d.textContent = ch; }}
      slots.appendChild(d);
    }});
  }});
  document.getElementById('ml-msg').textContent = 'Tap the missing letter(s) in order!';
  const pool = Array.from(new Set(item.miss.concat(['a', 'e', 'i', 'o', 'u', 'h', 'p', 'r'])));
  pool.sort();
  const keys = document.getElementById('ml-keys');
  keys.innerHTML = '';
  pool.forEach(lt => {{
    const b = document.createElement('button');
    b.className = 'lkey fd'; b.textContent = lt; b.onclick = () => pickMissLetter(lt);
    keys.appendChild(b);
  }});
}}
function pickMissLetter(lt) {{
  const item = curML[mlIdx];
  if (mlStep >= item.miss.length) return;
  if (lt === item.miss[mlStep]) {{
    const el = document.getElementById('mb-' + mlStep);
    if (el) {{ el.textContent = lt; el.className = 'mslot ok'; }}
    mlStep++;
    if (mlStep === item.miss.length) {{
      scores[activeTeam - 1]++;
      document.getElementById('t1-sc').textContent = scores[0];
      document.getElementById('t2-sc').textContent = scores[1];
      document.getElementById('ml-msg').textContent = '🎉 YES! "' + item.word + '" (+1 Team ' + activeTeam + '!)';
      speakWord(item.word);
    }} else {{ document.getElementById('ml-msg').textContent = '👍 Nice! Tap the next missing letter!'; }}
  }} else {{ document.getElementById('ml-msg').textContent = '🤔 Not "' + lt + '" — try again!'; }}
}}
function revealMiss() {{
  const item = curML[mlIdx];
  item.miss.forEach((lt, i) => {{ const el = document.getElementById('mb-' + i); if (el) {{ el.textContent = lt; el.className = 'mslot ok'; }} }});
  mlStep = item.miss.length;
  document.getElementById('ml-msg').textContent = '✅ ' + item.word;
  speakWord(item.word);
}}
function nextMiss() {{ mlIdx = (mlIdx + 1) % curML.length; renderMiss(); }}

/* Slide 10: Track 2 Interactive Hotspots & Audio Bar */
function revSpot(btn) {{
  btn.textContent = '✅ ' + btn.dataset.name;
  btn.style.background = '#d1fae5'; btn.style.borderColor = '#059669'; btn.style.color = '#065f46';
}}
function revAllSpots() {{ document.querySelectorAll('.t2-spot').forEach(revSpot); }}
function resetSpots() {{
  document.querySelectorAll('.t2-spot').forEach(b => {{
    b.textContent = '❓ Tap'; b.style.background = '#e2e8f0'; b.style.borderColor = '#64748b'; b.style.color = '#475569';
  }});
}}
function wireAudio(src, btnId, fillId, timeId, playLabel) {{
  const a = new Audio(src);
  a.addEventListener('timeupdate', () => {{
    const d = a.duration || 1, s = Math.floor(a.currentTime);
    document.getElementById(fillId).style.width = ((a.currentTime / d) * 100) + '%';
    document.getElementById(timeId).textContent = Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0');
  }});
  a.addEventListener('ended', () => {{ document.getElementById(btnId).textContent = playLabel; }});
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
function starPair(btn, n) {{ const on = btn.classList.toggle('done'); btn.querySelector('.p-star').textContent = on ? '⭐⭐⭐ Bravo!' : 'Tap after show!'; }}

setTeam(1); renderMiss(); renderSlide();
"""
