"""Client-side JS: slide nav, zoom, timers, 3D flip cards, embedded Hello/Goodbye audio & beat."""

JS = r"""
const slides = Array.from(document.querySelectorAll('.slide'));
let currentSlide = 0;

function buildDots() {
  const c = document.getElementById('slide-dots');
  c.innerHTML = '';
  slides.forEach((_, idx) => {
    const d = document.createElement('button');
    d.className = 'dot' + (idx === currentSlide ? ' active' : '');
    d.title = `Slide ${idx + 1}`;
    d.onclick = () => goToSlide(idx);
    c.appendChild(d);
  });
}

function updateSlideView() {
  slides.forEach((s, i) => s.classList.toggle('active', i === currentSlide));
  const cur = slides[currentSlide];
  document.getElementById('header-step-label').textContent = cur.dataset.step || '';
  document.getElementById('header-target-time').textContent = cur.dataset.target || '';
  document.getElementById('slide-counter-badge').textContent = `Slide ${currentSlide + 1} / ${slides.length}`;
  document.getElementById('prev-btn').disabled = currentSlide === 0;
  document.getElementById('next-btn').disabled = currentSlide === slides.length - 1;
  document.getElementById('side-prev').disabled = currentSlide === 0;
  document.getElementById('side-next').disabled = currentSlide === slides.length - 1;
  buildDots();
}
function changeSlide(d) { goToSlide(currentSlide + d); }
function goToSlide(i) { if (i >= 0 && i < slides.length) { currentSlide = i; updateSlideView(); } }
document.addEventListener('keydown', e => {
  if (e.key === 'ArrowRight' || e.key === 'PageDown') changeSlide(1);
  if (e.key === 'ArrowLeft' || e.key === 'PageUp') changeSlide(-1);
});

/* Zoom / Scale Adjuster */
let currentScale = 1.0;
function setZoom(v) {
  currentScale = Math.min(1.05, Math.max(0.75, Math.round(v * 100) / 100));
  document.getElementById('safe-zone').style.transform = `scale(${currentScale})`;
  document.getElementById('zoom-reset-btn').textContent = `${Math.round(currentScale * 100)}%`;
}
function adjustZoom(d) { setZoom(currentScale + d); }

/* 55-Minute Lesson Countdown Timer */
const TOTAL_SECS = 55 * 60;
let remSecs = TOTAL_SECS, mainIv = null;
function fmtTime(s) {
  const m = Math.floor(s / 60), r = Math.floor(s % 60);
  return `${String(m).padStart(2, '0')}:${String(r).padStart(2, '0')}`;
}
function updateTimerUI() {
  document.getElementById('timer-display').textContent = fmtTime(remSecs);
  const pct = Math.max(0, (remSecs / TOTAL_SECS) * 100);
  const bar = document.getElementById('timer-progress-bar');
  bar.style.width = `${pct}%`;
  bar.style.background = pct > 40 ? '#10b981' : (pct > 15 ? '#fbbf24' : '#f43f5e');
}
function toggleMainTimer() {
  const btn = document.getElementById('timer-toggle-btn');
  if (mainIv) {
    clearInterval(mainIv); mainIv = null;
    btn.textContent = '▶ Resume'; btn.style.background = '#10b981';
  } else {
    btn.textContent = '⏸ Pause'; btn.style.background = '#f59e0b';
    mainIv = setInterval(() => {
      if (remSecs > 0) { remSecs--; updateTimerUI(); }
      else { clearInterval(mainIv); mainIv = null; btn.textContent = 'Done'; playChime(); }
    }, 1000);
  }
}
function resetMainTimer() {
  clearInterval(mainIv); mainIv = null; remSecs = TOTAL_SECS; updateTimerUI();
  const btn = document.getElementById('timer-toggle-btn');
  btn.textContent = '▶ Start'; btn.style.background = '#10b981';
}

/* Slide 2 Weather & Slide 3 Classroom Commands & Slide 6 Vocab Spotlight */
function selectWeather(btn) {
  document.querySelectorAll('.weather-btn').forEach(b => b.classList.remove('selected'));
  btn.classList.add('selected'); playDing();
}
function highlightCmd(btn) {
  document.querySelectorAll('.cmd-card').forEach(c => c.classList.remove('lit'));
  btn.classList.add('lit'); playDing();
}
function randomCommand() {
  const cards = Array.from(document.querySelectorAll('.cmd-card'));
  if (!cards.length) return;
  highlightCmd(cards[Math.floor(Math.random() * cards.length)]);
}
function highlightVocab(btn) {
  document.querySelectorAll('.vocab-card').forEach(c => c.classList.remove('lit'));
  btn.classList.add('lit'); playDing();
}

/* Slide 4 Colour & Category Spotlight */
function selectColour(name, bg, fg) {
  const box = document.getElementById('colour-spotlight');
  const p = document.getElementById('colour-spotlight-prompt');
  const sub = document.getElementById('colour-spotlight-sub');
  box.style.background = bg; box.style.borderColor = bg; p.style.color = fg; sub.style.color = fg;
  p.textContent = `Touch Something ${name}!`; sub.textContent = `🏃 Point to or touch ${name}!`;
  playDing();
}
function selectCategory(lbl, bg, fg, subText) {
  const box = document.getElementById('colour-spotlight');
  const p = document.getElementById('colour-spotlight-prompt');
  const sub = document.getElementById('colour-spotlight-sub');
  box.style.background = bg; box.style.borderColor = fg; p.style.color = fg; sub.style.color = fg;
  p.textContent = lbl; sub.textContent = subText || '🧝 Catch the Elf & name one!';
  playDing();
}

/* Slide 5: 30-Second Brainstorm Timer & 3D Flip-Over Picture Cards */
let bsSecs = 30, bsIv = null;
function toggleBrainstormTimer() {
  const btn = document.getElementById('brainstorm-btn'), disp = document.getElementById('brainstorm-display');
  if (bsIv) { clearInterval(bsIv); bsIv = null; btn.textContent = 'Start'; }
  else {
    if (bsSecs <= 0) bsSecs = 30;
    btn.textContent = 'Pause';
    bsIv = setInterval(() => {
      bsSecs--;
      disp.textContent = `0:${String(bsSecs).padStart(2, '0')}`;
      disp.style.color = bsSecs <= 5 ? '#e11d48' : '#0c4a6e';
      if (bsSecs <= 0) { clearInterval(bsIv); bsIv = null; btn.textContent = 'Restart'; playChime(); }
    }, 1000);
  }
}
function resetBrainstormTimer() {
  clearInterval(bsIv); bsIv = null; bsSecs = 30;
  const disp = document.getElementById('brainstorm-display');
  disp.textContent = '0:30'; disp.style.color = '#0c4a6e';
  document.getElementById('brainstorm-btn').textContent = 'Start';
}
function flipBagCard(cardBtn) {
  const nowFlipped = cardBtn.classList.toggle('flipped');
  if (nowFlipped) playDing();
}
function resetAllBagCards() {
  document.querySelectorAll('.flip-card').forEach(c => c.classList.remove('flipped'));
}

/* Slide 7: Stand Up If It's True! Flashcard Deck */
const flashcards = [
  { emoji: '📏', text: 'I\'ve got a <span style="color:#ea580c;text-decoration:underline;text-decoration-thickness:4px;">ruler</span> in my school bag!', silly: false },
  { emoji: '✏️', text: 'I\'ve got a <span style="color:#ea580c;text-decoration:underline;text-decoration-thickness:4px;">pencil</span>!', silly: false },
  { emoji: '🧼', text: 'I\'ve got an <span style="color:#ea580c;text-decoration:underline;text-decoration-thickness:4px;">eraser</span>!', silly: false },
  { emoji: '📓', text: 'I\'ve got a <span style="color:#ea580c;text-decoration:underline;text-decoration-thickness:4px;">notebook</span>!', silly: false },
  { emoji: '🖊️', text: 'I\'ve got a <span style="color:#e11d48;text-decoration:underline;text-decoration-thickness:4px;">red pen</span>!', silly: false },
  { emoji: '✏️✏️✏️', text: 'I\'ve got <span style="color:#0284c7;text-decoration:underline;text-decoration-thickness:4px;">three pencils</span>!', silly: false },
  { emoji: '🐘', text: 'I\'ve got an <span style="color:#9333ea;text-decoration:underline;text-decoration-thickness:4px;">ELEPHANT</span> in my school bag!', silly: true },
];
let fcIdx = 0;
function nextFlashcard() {
  fcIdx = (fcIdx + 1) % flashcards.length;
  const it = flashcards[fcIdx], card = document.getElementById('true-flashcard'), em = document.getElementById('fc-emoji');
  document.getElementById('fc-counter').textContent = `${fcIdx + 1} / ${flashcards.length}`;
  em.textContent = it.emoji;
  document.getElementById('fc-sentence').innerHTML = `"${it.text}"`;
  card.classList.toggle('silly', it.silly);
  em.style.transform = 'scale(1.22)'; setTimeout(() => { em.style.transform = 'scale(1)'; }, 160);
  playDing();
}

/* Embedded Hello & Goodbye MP3 Audio Players (100% Offline Base64!) */
const songEls = {};
const songLabels = { hello: 'Hello Song', goodbye: 'Goodbye Song' };
function fmtSec(s) {
  if (!isFinite(s)) return '0:00';
  const m = Math.floor(s / 60), r = Math.floor(s % 60);
  return `${m}:${String(r).padStart(2, '0')}`;
}
function initSongs() {
  ['hello', 'goodbye'].forEach(slot => {
    const el = document.getElementById(`audio-${slot}`);
    songEls[slot] = el;
    el.addEventListener('timeupdate', () => updateSongUI(slot));
    el.addEventListener('loadedmetadata', () => updateSongUI(slot));
    el.addEventListener('ended', () => {
      const btn = document.getElementById(`play-${slot}`);
      btn.textContent = `▶ Play ${songLabels[slot]}`; btn.classList.remove('playing');
      updateSongUI(slot);
    });
  });
}
function updateSongUI(slot) {
  const el = songEls[slot]; if (!el) return;
  const pct = el.duration ? (el.currentTime / el.duration) * 100 : 0;
  document.getElementById(`fill-${slot}`).style.width = `${pct}%`;
  document.getElementById(`time-${slot}`).textContent = `${fmtSec(el.currentTime)} / ${fmtSec(el.duration)}`;
}
function toggleSong(slot) {
  const el = songEls[slot], btn = document.getElementById(`play-${slot}`);
  if (!el) return;
  if (el.paused) {
    // Pause other song or beat if running
    const other = slot === 'hello' ? 'goodbye' : 'hello';
    if (songEls[other] && !songEls[other].paused) toggleSong(other);
    if (isBeatPlaying) toggleHouseBeat();
    el.play().catch(() => {});
    btn.textContent = `⏸ Pause ${songLabels[slot]}`; btn.classList.add('playing');
  } else {
    el.pause();
    btn.textContent = `▶ Play ${songLabels[slot]}`; btn.classList.remove('playing');
  }
}
function restartSong(slot) {
  const el = songEls[slot]; if (!el) return;
  el.currentTime = 0; updateSongUI(slot);
  if (el.paused) toggleSong(slot);
}
function seekSong(ev, slot) {
  const el = songEls[slot]; if (!el || !el.duration) return;
  const rect = ev.currentTarget.getBoundingClientRect();
  const ratio = Math.min(1, Math.max(0, (ev.clientX - rect.left) / rect.width));
  el.currentTime = ratio * el.duration; updateSongUI(slot);
}

/* Web Audio Ding, Chime & Optional 122 BPM House Beat */
let audioCtx = null, isBeatPlaying = false, beatStep = 0, beatTimer = null;
function ensureAudio() {
  if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
  if (audioCtx.state === 'suspended') audioCtx.resume();
}
function playDing() {
  try {
    ensureAudio();
    const o = audioCtx.createOscillator(), g = audioCtx.createGain();
    o.type = 'sine'; o.frequency.setValueAtTime(660, audioCtx.currentTime);
    o.frequency.exponentialRampToValueAtTime(880, audioCtx.currentTime + 0.09);
    g.gain.setValueAtTime(0.18, audioCtx.currentTime);
    g.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.22);
    o.connect(g); g.connect(audioCtx.destination); o.start(); o.stop(audioCtx.currentTime + 0.23);
  } catch (e) {}
}
function playChime() {
  try {
    ensureAudio(); const now = audioCtx.currentTime;
    [523.25, 659.25, 783.99].forEach((f, i) => {
      const o = audioCtx.createOscillator(), g = audioCtx.createGain();
      o.frequency.setValueAtTime(f, now + i * 0.12);
      g.gain.setValueAtTime(0.24, now + i * 0.12);
      g.gain.exponentialRampToValueAtTime(0.001, now + i * 0.12 + 0.42);
      o.connect(g); g.connect(audioCtx.destination); o.start(now + i * 0.12); o.stop(now + i * 0.12 + 0.44);
    });
  } catch (e) {}
}
function toggleHouseBeat() {
  try { ensureAudio(); } catch (e) { return; }
  isBeatPlaying = !isBeatPlaying;
  const btns = document.querySelectorAll('.house-beat-btn'), icos = document.querySelectorAll('.beat-icon');
  if (isBeatPlaying) {
    ['hello','goodbye'].forEach(s => { if (songEls[s] && !songEls[s].paused) toggleSong(s); });
    beatStep = 0;
    const stepMs = (60 / 122 / 4) * 1000;
    const tick = () => {
      const t = audioCtx.currentTime, st = beatStep % 16;
      if (st % 4 === 0) {
        const o = audioCtx.createOscillator(), g = audioCtx.createGain();
        o.frequency.setValueAtTime(140, t); o.frequency.exponentialRampToValueAtTime(42, t + 0.12);
        g.gain.setValueAtTime(0.75, t); g.gain.exponentialRampToValueAtTime(0.001, t + 0.2);
        o.connect(g); g.connect(audioCtx.destination); o.start(t); o.stop(t + 0.22);
      }
      if (st === 0 || st === 6 || st === 10) {
        const notes = [65.41, 87.31, 98.0, 65.41], f = notes[Math.floor(beatStep / 16) % 4];
        const o = audioCtx.createOscillator(), g = audioCtx.createGain();
        o.type = 'triangle'; o.frequency.setValueAtTime(f, t);
        g.gain.setValueAtTime(0.25, t); g.gain.exponentialRampToValueAtTime(0.001, t + 0.18);
        o.connect(g); g.connect(audioCtx.destination); o.start(t); o.stop(t + 0.2);
      }
      beatStep++;
    };
    tick(); beatTimer = setInterval(tick, stepMs);
    btns.forEach(b => { b.textContent = '⏹ Beat'; b.classList.add('active'); });
    icos.forEach(ic => ic.classList.add('beat-thump'));
  } else {
    clearInterval(beatTimer); beatTimer = null;
    btns.forEach(b => { b.textContent = '🥁 Beat'; b.classList.remove('active'); });
    icos.forEach(ic => ic.classList.remove('beat-thump'));
  }
}

window.onload = () => { initSongs(); updateSlideView(); updateTimerUI(); };
"""
