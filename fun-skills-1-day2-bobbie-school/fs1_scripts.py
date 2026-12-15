"""Interactive offline JavaScript for Class III C Day 2 HTML5 deck (zero syntax bugs, verified with Node.js!)."""

import json
from fs1_pptx_helpers import MISSING_ITEMS, TEACHER_NOTES


def build_fs1_js(fc_uris: dict, gb_mp3_uri: str) -> str:
    # Build missing-letters payload with embedded data URIs for official Cambridge illustrations!
    ml_payload = []
    emoji_map = {"three": "3️⃣", "yellow": "🟡", "hello": "👋", "apple": "🍎", "blueberry": "🫐"}
    for full, masked, miss, img_name in MISSING_ITEMS:
        slug = img_name.replace(".jpg", "") if img_name else ""
        ml_payload.append({
            "word": full,
            "masked": masked,
            "miss": miss,
            "img": fc_uris.get(slug, ""),
            "ico": emoji_map.get(full, "✨"),
        })

    notes_json = json.dumps(TEACHER_NOTES)
    ml_json = json.dumps(ml_payload)
    gb_json = json.dumps(gb_mp3_uri)

    return f"""
const NOTES = {notes_json};
const ML_ITEMS = {ml_json};
const GB_SRC = {gb_json};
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
  if (cur !== 9) {{ const sv = document.getElementById('skit-video'); if (sv && !sv.paused) sv.pause(); }}
}}
function goTo(i) {{ cur = Math.max(0, Math.min(slides.length - 1, i)); renderSlide(); }}
function stepSlide(d) {{ goTo(cur + d); }}
document.addEventListener('keydown', e => {{
  if (e.key === 'ArrowRight' || e.key === 'PageDown') stepSlide(1);
  if (e.key === 'ArrowLeft' || e.key === 'PageUp') stepSlide(-1);
  if (e.key === 'Escape') {{ closeNotes(); closeZoom(); }}
}});

/* Teacher Notes Pop-Up */
function openNotes() {{ document.getElementById('notes-modal').classList.add('open'); }}
function closeNotes() {{ document.getElementById('notes-modal').classList.remove('open'); }}

/* Slide 1 & 10 Video Controls + Auto-Stop Greeting Clip (0:00-0:07!) */
function playHello() {{
  const v = document.getElementById('hello-video');
  if (v.paused) v.play(); else v.pause();
}}
function toggleExp(boxId, btnId) {{
  const b = document.getElementById(boxId);
  const on = b.classList.toggle('expanded');
  document.getElementById(btnId).textContent = on ? '✕ Smaller' : '⛶ Bigger';
}}
let clipMode = false;
const skitVid = document.getElementById('skit-video');
if (skitVid) {{
  skitVid.addEventListener('timeupdate', () => {{
    if (clipMode && skitVid.currentTime >= 6.85) {{
      skitVid.pause();
      clipMode = false;
    }}
  }});
}}
function playGreetingClip() {{
  if (!skitVid) return;
  clipMode = true;
  skitVid.currentTime = 0;
  skitVid.play();
}}

/* Slide 2: Date & 2-Part Weather Combo Builder (Sunny + Cold -> "sunny and cold"!) */
const DATES = ['Tuesday, 15 December', 'Wednesday, 16 December', 'Friday, 18 December'];
let dateIdx = 0, curSky = 'sunny', curTemp = 'cold';
function cycleDate() {{
  dateIdx = (dateIdx + 1) % DATES.length;
  document.getElementById('date-text').textContent = DATES[dateIdx];
}}
function updateWeatherText() {{
  const combo = curSky + ' and ' + curTemp;
  document.querySelectorAll('.w-fill').forEach(el => el.textContent = combo);
}}
function pickSky(btn) {{
  document.querySelectorAll('.wbtn').forEach(b => b.classList.remove('on'));
  btn.classList.add('on');
  curSky = btn.dataset.sky;
  updateWeatherText();
}}
function pickTemp(btn) {{
  document.querySelectorAll('.tbtn').forEach(b => b.classList.remove('on'));
  btn.classList.add('on');
  curTemp = btn.dataset.temp;
  updateWeatherText();
}}
function swapSides() {{
  const l = document.getElementById('left-half'), r = document.getElementById('right-half');
  const tmp = l.innerHTML; l.innerHTML = r.innerHTML; r.innerHTML = tmp;
}}

/* Slides 4 & 5: Bobbie Reveal Helpers */
function revItem(btn) {{
  const t = btn.querySelector('.rev-txt');
  if (t) t.textContent = btn.dataset.ans;
  btn.style.background = '#d1fae5';
  btn.style.borderColor = '#059669';
}}
function revealAll(grp) {{
  document.querySelectorAll('.rev-btn[data-grp="' + grp + '"]').forEach(b => revItem(b));
}}

/* Slide 6: 18-Word Spelling Detective Zoom + Tricky Toggle + 10-Min Timer */
let trickyOn = true;
function toggleTricky() {{
  trickyOn = !trickyOn;
  document.getElementById('bank-wrap').classList.toggle('no-hl', !trickyOn);
  document.getElementById('hl-btn').textContent = trickyOn ? '✨ Tricky Letters: ON' : '✨ Tricky Letters: OFF';
}}
function zoomWord(btn) {{
  document.getElementById('z-ico').textContent = btn.dataset.ico;
  const zt = document.getElementById('z-word');
  zt.innerHTML = btn.dataset.pre + '<span class="tricky">' + btn.dataset.hi + '</span>' + btn.dataset.post;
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
      iv = setInterval(() => {{
        if (rem > 0) {{ rem--; draw(); }}
        else {{ clearInterval(iv); iv = null; b.textContent = 'Done!'; }}
      }}, 1000);
    }},
    reset() {{ clearInterval(iv); iv = null; rem = secs; draw(); document.getElementById(btnId).textContent = 'Start'; }}
  }};
}}
const fixT = makeTimer('fix-disp', 'fix-btn', 600);
const pairT = makeTimer('pair-disp', 'pair-btn', 300);
function toggleFixTimer() {{ fixT.toggle(); }}
function resetFixTimer() {{ fixT.reset(); }}
function togglePairTimer() {{ pairT.toggle(); }}
function resetPairTimer() {{ pairT.reset(); }}

/* Slide 7: ABC Phonics Board */
function speakWord(txt) {{
  try {{
    if ('speechSynthesis' in window) {{
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(txt);
      u.lang = 'en-GB';
      u.rate = 0.85;
      window.speechSynthesis.speak(u);
    }}
  }} catch (e) {{}}
}}
function tapABC(btn) {{
  document.querySelectorAll('.abc-tile.lit').forEach(t => t.classList.remove('lit'));
  btn.classList.add('lit');
  const l = btn.dataset.ltr, ph = btn.dataset.ph, w = btn.dataset.word, ico = btn.dataset.ico;
  document.getElementById('abc-spot').textContent = ico + '  ' + l + ' ' + l.toLowerCase() + '  ·  ' + ph + '  ·  ' + w;
  speakWord(l + ', ' + w);
}}

/* Slide 8: 12 Cambridge 3D-Flip Flashcards */
function flipCard(btn) {{ btn.classList.toggle('flipped'); }}
function flipAll(state) {{ document.querySelectorAll('.flip-card').forEach(c => c.classList.toggle('flipped', state)); }}

/* Slide 9: Missing Letters Team Game */
let mlIdx = 0, mlStep = 0, activeTeam = 1, scores = [0, 0];
function setTeam(n) {{
  activeTeam = n;
  const b1 = document.getElementById('t1-btn'), b2 = document.getElementById('t2-btn');
  b1.style.outline = n === 1 ? '4px solid #fbbf24' : 'none';
  b2.style.outline = n === 2 ? '4px solid #4f46e5' : 'none';
}}
function renderMiss() {{
  const item = ML_ITEMS[mlIdx];
  mlStep = 0;
  document.getElementById('ml-prog').textContent = 'Word ' + (mlIdx + 1) + ' / ' + ML_ITEMS.length;
  const art = document.getElementById('ml-art');
  art.innerHTML = item.img ? '<img src="' + item.img + '" style="max-height:150px;max-width:240px;object-fit:contain;border-radius:12px;border:3px solid #cbd5e1;padding:6px;background:#fff;"/>' : '<span style="font-size:100px;line-height:1;">' + item.ico + '</span>';
  const slots = document.getElementById('ml-slots');
  slots.innerHTML = '';
  let bCount = 0;
  item.masked.split(' ').forEach(ch => {{
    const d = document.createElement('div');
    if (ch === '_') {{ d.className = 'mslot blank'; d.id = 'mb-' + bCount; d.textContent = '?'; bCount++; }}
    else {{ d.className = 'mslot'; d.textContent = ch; }}
    slots.appendChild(d);
  }});
  document.getElementById('ml-msg').textContent = 'Tap the missing letter(s) in order!';
  const pool = Array.from(new Set(item.miss.concat(['a', 'e', 'i', 'o', 'u', 'p', 'r'])));
  pool.sort();
  const keys = document.getElementById('ml-keys');
  keys.innerHTML = '';
  pool.forEach(lt => {{
    const b = document.createElement('button');
    b.className = 'lkey fd';
    b.textContent = lt;
    b.onclick = () => pickMissLetter(lt);
    keys.appendChild(b);
  }});
}}
function pickMissLetter(lt) {{
  const item = ML_ITEMS[mlIdx];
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
    }} else {{
      document.getElementById('ml-msg').textContent = '👍 Nice! Now tap the next missing letter!';
    }}
  }} else {{
    document.getElementById('ml-msg').textContent = '🤔 Not "' + lt + '" — try again!';
  }}
}}
function revealMiss() {{
  const item = ML_ITEMS[mlIdx];
  item.miss.forEach((lt, i) => {{
    const el = document.getElementById('mb-' + i);
    if (el) {{ el.textContent = lt; el.className = 'mslot ok'; }}
  }});
  mlStep = item.miss.length;
  document.getElementById('ml-msg').textContent = '✅ ' + item.word;
  speakWord(item.word);
}}
function nextMiss() {{ mlIdx = (mlIdx + 1) % ML_ITEMS.length; renderMiss(); }}

/* Slide 11: 10 Pairs Showtime Stars */
function starPair(btn, n) {{
  const on = btn.classList.toggle('done');
  btn.querySelector('.p-star').textContent = on ? '⭐⭐⭐ Bravo!' : 'Tap after show!';
}}

/* Slide 12: Custom Goodbye Song MP3 Player */
const gbAudio = new Audio(GB_SRC);
gbAudio.addEventListener('timeupdate', () => {{
  const d = gbAudio.duration || 1;
  document.getElementById('fill-gb').style.width = ((gbAudio.currentTime / d) * 100) + '%';
  const s = Math.floor(gbAudio.currentTime);
  document.getElementById('time-gb').textContent = Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0');
}});
gbAudio.addEventListener('ended', () => {{ document.getElementById('btn-gb').textContent = '▶ Play Goodbye Song'; }});
function toggleGB() {{
  if (gbAudio.paused) {{ gbAudio.play(); document.getElementById('btn-gb').textContent = '⏸ Pause'; }}
  else {{ gbAudio.pause(); document.getElementById('btn-gb').textContent = '▶ Play Goodbye Song'; }}
}}
function restartGB() {{ gbAudio.currentTime = 0; gbAudio.play(); document.getElementById('btn-gb').textContent = '⏸ Pause'; }}
function seekGB(e) {{
  const rect = e.currentTarget.getBoundingClientRect();
  gbAudio.currentTime = ((e.clientX - rect.left) / rect.width) * (gbAudio.duration || 0);
}}

setTeam(1);
renderMiss();
renderSlide();
"""
