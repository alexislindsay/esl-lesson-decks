"""Client-side JS: slide nav, clickable agenda hotspots, embedded Hello & Goodbye audio, 55-min timer & zoom."""

JS = r"""
let cur = 0, lastNonAgenda = 1, scaleVal = 1.0;

function render() {
  const s = SLIDES[cur];
  document.getElementById('slide-img').src = s.img;
  document.getElementById('slide-img').alt = s.title;
  document.getElementById('counter').textContent = `Slide ${cur + 1} / ${SLIDES.length}`;
  document.getElementById('prev-btn').disabled = cur === 0;
  document.getElementById('next-btn').disabled = cur === SLIDES.length - 1;
  document.getElementById('side-prev').disabled = cur === 0;
  document.getElementById('side-next').disabled = cur === SLIDES.length - 1;

  // Render clickable hotspots for Slide 1 (6 Plan Tiles + Hello Chant) or Slide 8 (Goodbye Chant)
  const hs = document.getElementById('hotspots');
  if (cur === 0) {
    const tiles = [
      [3.5, 45.5, 14.2, 23.0, 1, 'Go to 1. Hello'],
      [18.8, 45.5, 14.2, 23.0, 2, 'Go to 2. Elf Toss'],
      [34.2, 45.5, 14.2, 23.0, 3, 'Go to 3. Colours'],
      [49.5, 45.5, 14.2, 23.0, 4, 'Go to 4. Bobbie 1'],
      [64.8, 45.5, 14.2, 23.0, 5, 'Go to 5. Bobbie 2'],
      [80.2, 45.5, 14.2, 23.0, 7, 'Go to 6. Goodbye'],
    ];
    hs.innerHTML = tiles.map(([l,t,w,h,target,lbl]) =>
      `<button class="hotspot" style="left:${l}%;top:${t}%;width:${w}%;height:${h}%;" onclick="goTo(${target})" title="${lbl}"></button>`
    ).join('') +
    `<button class="hotspot" style="left:69.5%;top:12%;width:24%;height:28%;" onclick="toggleSong('hello')" title="Play / Pause Hello Song"></button>`;
  } else if (cur === 5) {
    hs.innerHTML =
      `<button class="draw-pip" onclick="openGifLightbox()" title="Tap to zoom drawing demo">` +
      `<img src="${DRAW_GIF}" alt="Brown hand drawing 4 favourite fruits"/>` +
      `<span class="zoom-tag">🔍 Tap Bigger</span></button>`;
  } else if (cur === 7) {
    hs.innerHTML =
      `<button class="hotspot" style="left:65.5%;top:17%;width:28%;height:33%;" onclick="toggleSong('goodbye')" title="Play / Pause Goodbye Song"></button>` +
      `<button class="hotspot" style="left:7%;top:55.5%;width:27.5%;height:19%;" onclick="toggleSong('goodbye')" title="Play / Pause Goodbye Song"></button>`;
  } else {
    hs.innerHTML = '';
  }

  // Show Hello Song ribbon on Slide 1-2, Goodbye Song ribbon on Slide 8
  document.getElementById('bar-hello').classList.toggle('show', cur === 0 || cur === 1);
  document.getElementById('bar-goodbye').classList.toggle('show', cur === 7);

  // Update Agenda toggle button label
  document.getElementById('agenda-btn').textContent = cur === 0 ? '↩ Back' : '📋 Agenda';

  // Dots
  const dots = document.getElementById('slide-dots');
  dots.innerHTML = SLIDES.map((_, i) => `<button class="dot ${i===cur?'active':''}" onclick="goTo(${i})" title="Slide ${i+1}"></button>`).join('');
}

function goTo(i) {
  if (i < 0 || i >= SLIDES.length) return;
  if (cur !== 0) lastNonAgenda = cur;
  cur = i;
  render();
}
function changeSlide(d) { goTo(cur + d); }
function toggleAgenda() { if (cur === 0) goTo(lastNonAgenda); else goTo(0); }

function openGifLightbox() { document.getElementById('gif-lightbox').classList.add('open'); }
function closeGifLightbox() { document.getElementById('gif-lightbox').classList.remove('open'); }

document.addEventListener('keydown', e => {
  if (e.key === 'Escape') { closeGifLightbox(); return; }
  if (['ArrowRight','PageDown','Space'].includes(e.code)) { e.preventDefault(); changeSlide(1); }
  if (['ArrowLeft','PageUp'].includes(e.code)) { e.preventDefault(); changeSlide(-1); }
});

/* Zoom */
function setZoom(v) {
  scaleVal = Math.min(1.05, Math.max(0.75, Math.round(v * 100) / 100));
  document.getElementById('safe-zone').style.transform = `scale(${scaleVal})`;
  document.getElementById('zoom-btn').textContent = `${Math.round(scaleVal * 100)}%`;
}
function adjustZoom(d) { setZoom(scaleVal + d); }

/* 55-Minute Countdown Timer */
const TOTAL_SECS = 55 * 60;
let rem = TOTAL_SECS, tIv = null;
function fmt(s) { return `${String(Math.floor(s/60)).padStart(2,'0')}:${String(Math.floor(s%60)).padStart(2,'0')}`; }
function updateTimer() {
  document.getElementById('timer-disp').textContent = fmt(rem);
  const pct = Math.max(0, (rem / TOTAL_SECS) * 100);
  const bar = document.getElementById('prog-fill');
  bar.style.width = `${pct}%`;
  bar.style.background = pct > 40 ? '#10b981' : (pct > 15 ? '#fbbf24' : '#f43f5e');
}
function toggleTimer() {
  const b = document.getElementById('timer-btn');
  if (tIv) { clearInterval(tIv); tIv = null; b.textContent = '▶ Resume'; b.style.background = '#10b981'; }
  else {
    b.textContent = '⏸ Pause'; b.style.background = '#f59e0b';
    tIv = setInterval(() => { if (rem > 0) { rem--; updateTimer(); } else { clearInterval(tIv); tIv = null; b.textContent = 'Done'; } }, 1000);
  }
}
function resetTimer() {
  clearInterval(tIv); tIv = null; rem = TOTAL_SECS; updateTimer();
  const b = document.getElementById('timer-btn'); b.textContent = '▶ Start'; b.style.background = '#10b981';
}

/* Embedded Offline Hello & Goodbye MP3 Audio Players */
const songs = {}, labels = { hello: 'Hello Song', goodbye: 'Goodbye Song' };
function fmtS(s) { if (!isFinite(s)) return '0:00'; return `${Math.floor(s/60)}:${String(Math.floor(s%60)).padStart(2,'0')}`; }
function initSongs() {
  ['hello', 'goodbye'].forEach(k => {
    const el = document.getElementById(`audio-${k}`);
    songs[k] = el;
    el.addEventListener('timeupdate', () => updateSong(k));
    el.addEventListener('loadedmetadata', () => updateSong(k));
    el.addEventListener('ended', () => {
      const b = document.getElementById(`btn-${k}`);
      b.textContent = `▶ Play ${labels[k]}`; b.classList.remove('playing'); updateSong(k);
    });
  });
}
function updateSong(k) {
  const el = songs[k]; if (!el) return;
  document.getElementById(`fill-${k}`).style.width = `${el.duration ? (el.currentTime / el.duration) * 100 : 0}%`;
  document.getElementById(`time-${k}`).textContent = `${fmtS(el.currentTime)} / ${fmtS(el.duration)}`;
}
function toggleSong(k) {
  const el = songs[k], b = document.getElementById(`btn-${k}`); if (!el) return;
  if (el.paused) {
    const other = k === 'hello' ? 'goodbye' : 'hello';
    if (songs[other] && !songs[other].paused) toggleSong(other);
    el.play().catch(() => {});
    b.textContent = `⏸ Pause ${labels[k]}`; b.classList.add('playing');
  } else {
    el.pause(); b.textContent = `▶ Play ${labels[k]}`; b.classList.remove('playing');
  }
}
function restartSong(k) { const el = songs[k]; if (!el) return; el.currentTime = 0; updateSong(k); if (el.paused) toggleSong(k); }
function seekSong(ev, k) {
  const el = songs[k]; if (!el || !el.duration) return;
  const r = ev.currentTarget.getBoundingClientRect();
  el.currentTime = Math.min(1, Math.max(0, (ev.clientX - r.left) / r.width)) * el.duration; updateSong(k);
}

window.onload = () => { initSongs(); updateTimer(); render(); };
"""
