"""Client-side JS: nav, 110m timer, audio, 3D vocab flip, 30s team combo rush, reading worksheet check."""

JS = r"""
const slides = Array.from(document.querySelectorAll('.slide'));
let cur = 0;

function updateView() {
  slides.forEach((s, i) => s.classList.toggle('active', i === cur));
  const a = slides[cur];
  document.getElementById('hdr-step').textContent = a.dataset.step || '';
  document.getElementById('hdr-time').textContent = a.dataset.target || '';
  document.getElementById('counter').textContent = `${cur + 1} / ${slides.length}`;
  ['prev-btn','side-prev'].forEach(id => document.getElementById(id).disabled = cur === 0);
  ['next-btn','side-next'].forEach(id => document.getElementById(id).disabled = cur === slides.length - 1);
  const dc = document.getElementById('slide-dots');
  dc.innerHTML = slides.map((_, i) => `<button class="dot ${i===cur?'active':''}" onclick="goTo(${i})"></button>`).join('');
}
function goTo(i) {
  if (i >= 0 && i < slides.length) {
    const v = document.getElementById('skit-video');
    if (v && !v.paused && i !== 5) v.pause();
    cur = i; updateView();
  }
}
function toggleSkitVid() {
  const box = document.getElementById('skit-vid-box'), btn = document.getElementById('vid-exp-btn');
  const big = box.classList.toggle('expanded');
  btn.textContent = big ? '✕ Show Script' : '⛶ Bigger';
}
function changeSlide(d) { goTo(cur + d); }
document.addEventListener('keydown', e => {
  if (e.key === 'ArrowRight' || e.key === 'PageDown') changeSlide(1);
  if (e.key === 'ArrowLeft' || e.key === 'PageUp') changeSlide(-1);
});

/* Audio Chime + Embedded Base64 Hello & Goodbye Players */
let actx = null;
function playDing() {
  try {
    if (!actx) actx = new (window.AudioContext || window.webkitAudioContext)();
    if (actx.state === 'suspended') actx.resume();
    const t = actx.currentTime;
    [523.25, 659.25, 783.99].forEach((f, i) => {
      const o = actx.createOscillator(), g = actx.createGain();
      o.frequency.setValueAtTime(f, t + i * 0.08);
      g.gain.setValueAtTime(0.18, t + i * 0.08);
      g.gain.exponentialRampToValueAtTime(0.001, t + i * 0.08 + 0.32);
      o.connect(g); g.connect(actx.destination); o.start(t + i * 0.08); o.stop(t + i * 0.08 + 0.34);
    });
  } catch (e) {}
}

const songs = {}, slbls = { hello: 'Hello Song', goodbye: 'Goodbye Song' };
function fmtS(s) { return isFinite(s) ? `${Math.floor(s/60)}:${String(Math.floor(s%60)).padStart(2,'0')}` : '0:00'; }
function initSongs() {
  ['hello', 'goodbye'].forEach(k => {
    const el = document.getElementById(`audio-${k}`); songs[k] = el;
    el.addEventListener('timeupdate', () => updSong(k));
    el.addEventListener('loadedmetadata', () => updSong(k));
    el.addEventListener('ended', () => {
      const b = document.getElementById(`btn-${k}`);
      b.textContent = `▶ Play ${slbls[k]}`; b.classList.remove('playing'); updSong(k);
    });
  });
}
function updSong(k) {
  const el = songs[k]; if (!el) return;
  document.getElementById(`fill-${k}`).style.width = `${el.duration ? (el.currentTime/el.duration)*100 : 0}%`;
  document.getElementById(`time-${k}`).textContent = `${fmtS(el.currentTime)} / ${fmtS(el.duration)}`;
}
function toggleSong(k) {
  const el = songs[k], b = document.getElementById(`btn-${k}`); if (!el) return;
  if (el.paused) {
    const o = k === 'hello' ? 'goodbye' : 'hello';
    if (songs[o] && !songs[o].paused) toggleSong(o);
    el.play().catch(() => {}); b.textContent = `⏸ Pause ${slbls[k]}`; b.classList.add('playing');
  } else { el.pause(); b.textContent = `▶ Play ${slbls[k]}`; b.classList.remove('playing'); }
}
function restartSong(k) { const el = songs[k]; if (!el) return; el.currentTime = 0; updSong(k); if (el.paused) toggleSong(k); }
function seekSong(ev, k) {
  const el = songs[k]; if (!el || !el.duration) return;
  const r = ev.currentTarget.getBoundingClientRect();
  el.currentTime = Math.min(1, Math.max(0, (ev.clientX - r.left)/r.width)) * el.duration; updSong(k);
}

/* 110-Min Two-Half Timer */
const modes = [{l:'H1 · 55m',s:3300},{l:'H2 · 55m',s:3300},{l:'Full · 110m',s:6600}];
let mIdx = 0, totS = 3300, remS = 3300, mainIv = null;
function fmtMMSS(s) { return `${String(Math.floor(s/60)).padStart(2,'0')}:${String(s%60).padStart(2,'0')}`; }
function updTimer() {
  document.getElementById('t-disp').textContent = fmtMMSS(remS);
  const p = Math.max(0, (remS / totS) * 100), b = document.getElementById('prog-fill');
  b.style.width = `${p}%`; b.style.background = p > 40 ? '#10b981' : (p > 15 ? '#fbbf24' : '#f43f5e');
}
function cycleMode() {
  clearInterval(mainIv); mainIv = null; mIdx = (mIdx + 1) % modes.length;
  totS = remS = modes[mIdx].s; document.getElementById('t-mode').textContent = modes[mIdx].l;
  const b = document.getElementById('t-btn'); b.textContent = '▶ Start'; b.style.background = '#10b981'; updTimer();
}
function toggleTimer() {
  const b = document.getElementById('t-btn');
  if (mainIv) { clearInterval(mainIv); mainIv = null; b.textContent = '▶ Resume'; b.style.background = '#10b981'; }
  else {
    b.textContent = '⏸ Pause'; b.style.background = '#f59e0b';
    mainIv = setInterval(() => { if (remS > 0) { remS--; updTimer(); } else { clearInterval(mainIv); mainIv = null; playDing(); } }, 1000);
  }
}
function resetTimer() { clearInterval(mainIv); mainIv = null; remS = totS; const b = document.getElementById('t-btn'); b.textContent = '▶ Start'; b.style.background = '#10b981'; updTimer(); }

/* Slides 2-6 Helpers */
const dates = ['Friday, 11 December', 'Monday, 14 December', 'Wednesday, 16 December']; let dIdx = 0, swapped = false;
function cycleDate() { dIdx = (dIdx + 1) % dates.length; document.getElementById('date-text').textContent = dates[dIdx]; }
function setWeather(b) {
  document.querySelectorAll('.wbtn').forEach(x => x.classList.remove('on'));
  b.classList.add('on');
  const word = (b.querySelector('.fd')?.textContent || 'sunny').toLowerCase();
  document.querySelectorAll('.w-fill').forEach(el => el.textContent = word);
  playDing();
}
function swapSides() {
  swapped = !swapped;
  const L = document.getElementById('left-half'), R = document.getElementById('right-half');
  const tmp = L.innerHTML, tmpBg = L.style.background, tmpBd = L.style.borderColor;
  L.innerHTML = R.innerHTML; L.style.background = R.style.background; L.style.borderColor = R.style.borderColor;
  R.innerHTML = tmp; R.style.background = tmpBg; R.style.borderColor = tmpBd; playDing();
}
function flipVocab(b) { b.classList.toggle('flipped'); playDing(); }
function flipAllVocab(show) { document.querySelectorAll('.flip-card').forEach(x => x.classList.toggle('flipped', show)); playDing(); }
function pulseHL(id) { ['hl-a','hl-an','hl-s'].forEach(x => document.getElementById(x).classList.remove('pulse-hl')); document.getElementById(id).classList.add('pulse-hl'); playDing(); }
let d5 = 300, d5Iv = null;
function toggleDraw5() { const b = document.getElementById('draw5-btn'); if (d5Iv) { clearInterval(d5Iv); d5Iv = null; b.textContent = 'Resume'; } else { b.textContent = 'Pause'; d5Iv = setInterval(() => { if (d5 > 0) { d5--; document.getElementById('draw5-disp').textContent = fmtMMSS(d5); } else { clearInterval(d5Iv); d5Iv = null; playDing(); } }, 1000); } }
function resetDraw5() { clearInterval(d5Iv); d5Iv = null; d5 = 300; document.getElementById('draw5-disp').textContent = '05:00'; document.getElementById('draw5-btn').textContent = 'Start 5m'; }

const banks = { col1:['blue','red','green','pink','orange','purple'], col2:['blue','red','green','pink','orange','purple'], a:['ruler','pencil','book','pen','notebook'], an:['eraser','apple'], pl:['crayons','books','pencils','erasers','apples','rulers'], put:['ruler','eraser','crayons','pencil','book'] };
const bSt = {};
function cycleBlank(btn, k) { bSt[k] = ((bSt[k] ?? -1) + 1) % banks[k].length; btn.textContent = banks[k][bSt[k]]; btn.classList.add('filled'); playDing(); }
function setGTab(n) { [1,2,3].forEach(i => { document.getElementById(`gp${i}`).style.display = i===n?'grid':'none'; document.getElementById(`gt${i}`).classList.toggle('on', i===n); }); }
function revQC(b) {
  const pill = b.querySelector('.qc'), shown = b.dataset.shown === '1';
  b.dataset.shown = shown ? '0' : '1';
  pill.textContent = shown ? '👆 Tap' : `✅ ${b.dataset.ans}`;
  pill.style.background = shown ? b.dataset.col : '#10b981';
  b.style.background = shown ? '#fff' : '#ecfdf5'; playDing();
}

/* Slide 7: 30-Second Team Combo Rush (Drag or Tap!) */
let team = 1, scores = {1:0,2:0}, rushS = 30, rushIv = null, wsIdx = 0, built = [null, null, null];
const deskSvg = '<svg viewBox="0 0 64 56" style="width:42px;height:36px;"><rect x="6" y="12" width="52" height="10" rx="3" fill="#b45309" stroke="#1e293b" stroke-width="3"/><rect x="10" y="22" width="7" height="28" fill="#92400e" stroke="#1e293b" stroke-width="2.5"/><rect x="47" y="22" width="7" height="28" fill="#92400e" stroke="#1e293b" stroke-width="2.5"/><rect x="17" y="22" width="30" height="12" fill="#d97706" stroke="#1e293b" stroke-width="2.5"/><circle cx="32" cy="28" r="2.5" fill="#fde047"/></svg>';
const wsQs = [
  { ico:'📏', starters:['This is',"It's"], art:'a', obj:'ruler.' },
  { ico:'🖍️🖍️🖍️', starters:['These are',"They're"], art:'— (none)', obj:'crayons.' },
  { ico:'🧼', starters:['This is',"It's"], art:'an', obj:'eraser.' },
  { ico:'📚📚', starters:['These are',"They're"], art:'— (none)', obj:'books.' },
  { ico:'✏️', starters:['This is',"It's"], art:'a', obj:'pencil.' },
  { ico:'🍎🍎', starters:['These are',"They're"], art:'— (none)', obj:'apples.' },
  { ico:'🪑', starters:['This is',"It's"], art:'a', obj:'chair.' },
  { ico:'📏📏📏', starters:['These are',"They're"], art:'— (none)', obj:'rulers.' },
  { ico:'🍎', starters:['This is',"It's"], art:'an', obj:'apple.' },
  { ico:'✏️✏️✏️', starters:['These are',"They're"], art:'— (none)', obj:'pencils.' },
  { ico:'🖍️', starters:['This is',"It's"], art:'a', obj:'crayon.' },
  { ico:'🧼🧼', starters:['These are',"They're"], art:'— (none)', obj:'erasers.' },
  { ico:'📖', starters:['This is',"It's"], art:'a', obj:'book.' },
  { ico:'🪑🪑', starters:['These are',"They're"], art:'— (none)', obj:'chairs.' },
  { ico:deskSvg, starters:['This is',"It's"], art:'a', obj:'desk.' },
  { ico:deskSvg + deskSvg, starters:['These are',"They're"], art:'— (none)', obj:'desks.' },
];
function setTeam(n) {
  team = n;
  document.getElementById('t1-btn').style.background = n===1?'#4f46e5':'#e0e7ff';
  document.getElementById('t1-btn').style.color = n===1?'#fff':'#1e1b4b';
  document.getElementById('t2-btn').style.background = n===2?'#f59e0b':'#fef3c7';
}
function toggleRush30() {
  const b = document.getElementById('rush-btn');
  if (rushIv) { clearInterval(rushIv); rushIv = null; b.textContent = 'Resume'; }
  else {
    if (rushS === 0) rushS = 30;
    b.textContent = 'Pause';
    rushIv = setInterval(() => {
      if (rushS > 0) { rushS--; document.getElementById('rush-disp').textContent = fmtMMSS(rushS); }
      else { clearInterval(rushIv); rushIv = null; b.textContent = 'Start 30s'; document.getElementById('ws-feedback').textContent = `⏰ TIME! Team ${team}: ${scores[team]}!`; playDing(); }
    }, 1000);
  }
}
function resetRush30() { clearInterval(rushIv); rushIv = null; rushS = 30; document.getElementById('rush-disp').textContent = '00:30'; document.getElementById('rush-btn').textContent = 'Start 30s'; scores = {1:0,2:0}; document.getElementById('t1-sc').textContent = '0'; document.getElementById('t2-sc').textContent = '0'; loadBuilderQ(); }
function loadBuilderQ() { const q = wsQs[wsIdx]; document.getElementById('ws-icon').innerHTML = q.ico; document.getElementById('ws-q').textContent = q.art === '— (none)' ? '❓ "What are these?"' : '❓ "What\'s this?"'; clearBuilder(); }
function dragChip(ev, el) { ev.dataTransfer.setData('text/plain', JSON.stringify({slotIdx: Number(el.dataset.slot), val: el.dataset.val})); }
function placeChip(el) { placePiece(Number(el.dataset.slot), el.dataset.val); }
function allowDrop(ev, el) { ev.preventDefault(); el.classList.add('over'); }
function leaveDrop(el) { el.classList.remove('over'); }
function dropChip(ev, targetSlot) { ev.preventDefault(); leaveDrop(ev.currentTarget); try { const d = JSON.parse(ev.dataTransfer.getData('text/plain')); placePiece(targetSlot, d.val); } catch(e) {} }
function placePiece(slotIdx, val) {
  built[slotIdx] = val;
  const el = document.getElementById(`slot-${slotIdx}`);
  document.getElementById(`slot-txt-${slotIdx}`).textContent = val;
  el.classList.add('filled'); el.classList.remove('correct','wrong'); checkBuilder();
}
function clearSlot(slotIdx) { built[slotIdx] = null; const el = document.getElementById(`slot-${slotIdx}`); document.getElementById(`slot-txt-${slotIdx}`).textContent = 'Drop / Tap'; el.classList.remove('filled','correct','wrong'); document.getElementById('ws-feedback').textContent = ''; }
function clearBuilder() { [0,1,2].forEach(clearSlot); }
function checkBuilder() {
  if (built.some(x => x === null)) return;
  const q = wsQs[wsIdx], ok = [q.starters.includes(built[0]), built[1] === q.art, built[2] === q.obj];
  ok.forEach((v, i) => { const el = document.getElementById(`slot-${i}`); el.classList.toggle('correct', v); el.classList.toggle('wrong', !v); });
  const fb = document.getElementById('ws-feedback');
  if (ok.every(Boolean)) {
    scores[team]++; document.getElementById(`t${team}-sc`).textContent = scores[team];
    fb.textContent = `🎉 +1 Team ${team}!`; fb.style.color = '#059669'; playDing();
    setTimeout(nextBuilderQ, 650);
  } else { fb.textContent = '❌ Fix red slot!'; fb.style.color = '#e11d48'; }
}
function nextBuilderQ() { wsIdx = (wsIdx + 1) % wsQs.length; loadBuilderQ(); }

/* Slide 8 TPR, Slide 9 Prep, Slide 10 B&W Reading Worksheet Check */
const tprs = [['✏️ ➡️ 🎒','"Put the pencil <u style=\'color:#059669\'>IN</u> the bag, please!"'],['📏 ➡️ 🪑','"Put the ruler <u style=\'color:#0284c7\'>ON</u> the chair, please!"'],['🧼 ➡️ 👝','"Put the eraser <u style=\'color:#059669\'>IN</u> the pencil case!"'],['📖 ➡️ 🧠','"Put the book <u style=\'color:#0284c7\'>ON</u> your head!"'],['🖍️ ➡️ 🎒','"Put the crayons <u style=\'color:#059669\'>IN</u> the bag!"'],['🖊️ ➡️ 🪑','"Put the pen <u style=\'color:#0284c7\'>ON</u> the desk!"']];
let tIdx = 0, prepS = 600, prepIv = null, selL = null;
function nextTPR() { tIdx = (tIdx + 1) % tprs.length; document.getElementById('tpr-cnt').textContent = `${tIdx+1} / ${tprs.length}`; document.getElementById('tpr-ico').textContent = tprs[tIdx][0]; document.getElementById('tpr-txt').innerHTML = tprs[tIdx][1]; playDing(); }
function togglePrep() { const b = document.getElementById('prep-btn'); if (prepIv) { clearInterval(prepIv); prepIv = null; b.textContent = 'Resume'; } else { b.textContent = 'Pause'; prepIv = setInterval(() => { if (prepS > 0) { prepS--; document.getElementById('prep-disp').textContent = fmtMMSS(prepS); } else { clearInterval(prepIv); prepIv = null; playDing(); } }, 1000); } }
function resetPrep() { clearInterval(prepIv); prepIv = null; prepS = 600; document.getElementById('prep-disp').textContent = '10:00'; document.getElementById('prep-btn').textContent = 'Start'; }
function starGroup(b, n) { const on = b.dataset.on === '1'; b.dataset.on = on ? '0' : '1'; b.style.background = on ? '#fff' : '#fde68a'; b.style.borderColor = on ? '#cbd5e1' : '#d97706'; b.textContent = on ? `Group ${n}` : `⭐ Group ${n}`; if (!on) playDing(); }
function setWsTab(n) { document.getElementById('wp1').style.display = n===1?'grid':'none'; document.getElementById('wp2').style.display = n===2?'grid':'none'; [1,2].forEach(i => document.getElementById(`wt${i}`).classList.toggle('on', i===n)); }
let selStarter = null;
function pickStarter(k, btn) {
  document.querySelectorAll('.m-start').forEach(x => x.style.outline = 'none');
  selStarter = k; btn.style.outline = '4px solid #4f46e5';
  const st = document.getElementById('m-status');
  if (selL) { checkMatch(selStarter, selL); return; }
  st.textContent = '👉 Now tap a matching word on the right!';
}
function pickLeft(b) {
  if (b.classList.contains('ok')) return;
  if (selStarter) { checkMatch(selStarter, b); return; }
  document.querySelectorAll('.m-left').forEach(x => x.classList.remove('sel'));
  selL = b; b.classList.add('sel');
  document.getElementById('m-status').textContent = '👈 Now tap its starter on the left!';
}
function checkMatch(k, nounBtn) {
  const st = document.getElementById('m-status');
  const pref = k === 'a' ? 'This is a' : (k === 'an' ? 'This is an' : 'These are');
  if (nounBtn.dataset.pair === k) {
    if (!nounBtn.dataset.orig) nounBtn.dataset.orig = nounBtn.innerHTML;
    nounBtn.classList.remove('sel'); nounBtn.classList.add('ok');
    nounBtn.innerHTML = `<span class="fd" style="font-size:15px;color:#065f46;">✅ ${pref} ${nounBtn.textContent.replace(/^\d+\.\s*/, '')}</span>`;
    st.textContent = '✅ Correct!'; selL = null; playDing();
  } else {
    st.textContent = '❌ Check 1 vs 2+ or vowel (a,e,i,o,u)!';
  }
}
function resetMatch() { selL = null; selStarter = null; document.querySelectorAll('.m-start').forEach(x => x.style.outline = 'none'); document.querySelectorAll('.m-left').forEach(b => { b.classList.remove('ok','sel'); if (b.dataset.orig) b.innerHTML = b.dataset.orig; }); document.querySelectorAll('#wp2 button').forEach(b => { b.dataset.on = '0'; b.style.background = '#fff'; const s = b.querySelector('.w2a'); if (s) { s.textContent = '👆 Tap Answer'; s.style.background = '#0284c7'; } }); }
function revWs2(b) { const on = b.dataset.on === '1'; b.dataset.on = on ? '0' : '1'; const s = b.querySelector('.w2a'); s.textContent = on ? '👆 Tap Answer' : `✅ ${b.dataset.ans}`; s.style.background = on ? '#0284c7' : '#10b981'; b.style.background = on ? '#fff' : '#ecfdf5'; playDing(); }

window.onload = () => { initSongs(); updateView(); updTimer(); loadBuilderQ(); };
"""
