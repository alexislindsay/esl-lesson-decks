"""Client-side JS for Year 2 'Goldie Loves Gold!' (nav, timers, offline audio, sparkles, Xmas & colour games)."""

JS = r"""
const slides = Array.from(document.querySelectorAll('.slide'));
let cur = 0;
function updateView() {
  slides.forEach((s, i) => s.classList.toggle('active', i === cur));
  const a = slides[cur];
  document.getElementById('hdr-step').textContent = a.dataset.step || '';
  document.getElementById('counter').textContent = `${cur + 1} / ${slides.length}`;
  ['prev-btn','side-prev'].forEach(id => document.getElementById(id).disabled = cur === 0);
  ['next-btn','side-next'].forEach(id => document.getElementById(id).disabled = cur === slides.length - 1);
  document.getElementById('slide-dots').innerHTML = slides.map((_, i) => `<button class="dot ${i===cur?'active':''}" onclick="goTo(${i})"></button>`).join('');
}
function goTo(i) {
  if (i >= 0 && i < slides.length) {
    document.querySelectorAll('video').forEach(v => { if (!v.paused) v.pause(); });
    cur = i; updateView();
  }
}
function changeSlide(d) { goTo(cur + d); }
document.addEventListener('keydown', e => {
  if (e.key === 'ArrowRight' || e.key === 'PageDown') changeSlide(1);
  if (e.key === 'ArrowLeft' || e.key === 'PageUp') changeSlide(-1);
});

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
      g.gain.exponentialRampToValueAtTime(0.001, t + i * 0.08 + 0.3);
      o.connect(g); g.connect(actx.destination); o.start(t + i * 0.08); o.stop(t + i * 0.08 + 0.32);
    });
  } catch(e) {}
}

/* Embedded Offline Hello & Goodbye Audio */
const songs = {}, slbls = { hello:'Hello Song', goodbye:'Goodbye Song' };
function fmtS(s) { return isFinite(s) ? `${Math.floor(s/60)}:${String(Math.floor(s%60)).padStart(2,'0')}` : '0:00'; }
function initSongs() {
  ['hello','goodbye'].forEach(k => {
    const el = document.getElementById(`audio-${k}`); songs[k] = el;
    el.addEventListener('timeupdate', () => updSong(k));
    el.addEventListener('ended', () => { const b = document.getElementById(`btn-${k}`); b.textContent = `▶ Play ${slbls[k]}`; b.classList.remove('playing'); });
  });
}
function updSong(k) { const el = songs[k]; if (!el) return; document.getElementById(`fill-${k}`).style.width = `${el.duration?(el.currentTime/el.duration)*100:0}%`; document.getElementById(`time-${k}`).textContent = `${fmtS(el.currentTime)}/${fmtS(el.duration)}`; }
function toggleSong(k) {
  const el = songs[k], b = document.getElementById(`btn-${k}`); if (!el) return;
  if (el.paused) { const o = k==='hello'?'goodbye':'hello'; if (songs[o] && !songs[o].paused) toggleSong(o); el.play().catch(()=>{}); b.textContent = `⏸ Pause ${slbls[k]}`; b.classList.add('playing'); }
  else { el.pause(); b.textContent = `▶ Play ${slbls[k]}`; b.classList.remove('playing'); }
}
function seekSong(ev, k) { const el = songs[k]; if (!el || !el.duration) return; const r = ev.currentTarget.getBoundingClientRect(); el.currentTime = Math.min(1, Math.max(0, (ev.clientX-r.left)/r.width))*el.duration; updSong(k); }

/* 55m Lesson Timer + 15m Craft Timer */
let remS = 3300, mainIv = null, craftS = 900, craftIv = null;
function fmtMMSS(s) { return `${String(Math.floor(s/60)).padStart(2,'0')}:${String(s%60).padStart(2,'0')}`; }
function updMain() { document.getElementById('t-disp').textContent = fmtMMSS(remS); document.getElementById('prog-fill').style.width = `${(remS/3300)*100}%`; }
function toggleTimer() { const b = document.getElementById('t-btn'); if (mainIv) { clearInterval(mainIv); mainIv = null; b.textContent = '▶ Start'; } else { b.textContent = '⏸ Pause'; mainIv = setInterval(() => { if (remS>0){remS--;updMain();} else {clearInterval(mainIv);mainIv=null;playDing();} }, 1000); } }
function resetTimer() { clearInterval(mainIv); mainIv = null; remS = 3300; document.getElementById('t-btn').textContent = '▶ Start'; updMain(); }
function toggleCraft() { const b = document.getElementById('craft-btn'); if (craftIv) { clearInterval(craftIv); craftIv = null; b.textContent = '▶ Resume'; } else { b.textContent = '⏸ Pause'; craftIv = setInterval(() => { if (craftS>0){craftS--;document.getElementById('craft-disp').textContent=fmtMMSS(craftS);} else {clearInterval(craftIv);craftIv=null;b.textContent='🎉 Tidy Up!';playDing();} }, 1000); } }
function resetCraft() { clearInterval(craftIv); craftIv = null; craftS = 900; document.getElementById('craft-disp').textContent = '15:00'; document.getElementById('craft-btn').textContent = '▶ Start 15m'; }

/* Slide 1 Media Tabs + Slide 2 Greeting */
function switchTab(t) {
  document.getElementById('pan-hello').style.display = t==='hello'?'flex':'none';
  document.getElementById('pan-days').style.display = t==='days'?'flex':'none';
  document.getElementById('tab-hello').style.background = t==='hello'?'#dc2626':'#e2e8f0';
  document.getElementById('tab-hello').style.color = t==='hello'?'#fff':'#334155';
  document.getElementById('tab-days').style.background = t==='days'?'#d97706':'#e2e8f0';
  document.getElementById('tab-days').style.color = t==='days'?'#fff':'#334155';
}
function setGreetMode(m) {
  const L = document.getElementById('g-left'), R = document.getElementById('g-right'), b = document.getElementById('g-badge');
  L.classList.toggle('loud-on', m==='loud'); R.classList.toggle('loud-on', m==='loud');
  L.style.opacity = m==='whisper' ? '.82' : '1'; R.style.opacity = m==='whisper' ? '.82' : '1';
  b.textContent = m==='loud' ? '📢 LOUD VOICES!' : '🤫 Shhh... Whisper!'; playDing();
}
function swapGreet() {
  const L = document.getElementById('g-left'), R = document.getElementById('g-right');
  const tmp = L.innerHTML, bg = L.style.background, bd = L.style.borderColor;
  L.innerHTML = R.innerHTML; L.style.background = R.style.background; L.style.borderColor = R.style.borderColor;
  R.innerHTML = tmp; R.style.background = bg; R.style.borderColor = bd; playDing();
}

/* Gold Sparkles */
function goldSparkle() {
  const icons = ['✨','⭐','🌟','💛']; playDing();
  for (let i=0;i<16;i++) {
    const s = document.createElement('span'); s.className = 'sparkle'; s.textContent = icons[i%4];
    s.style.left = `${window.innerWidth/2 + (Math.random()*360-180)}px`;
    s.style.top = `${window.innerHeight/2 + (Math.random()*200-100)}px`;
    s.style.setProperty('--tx', `${(Math.random()-.5)*260}px`);
    s.style.setProperty('--ty', `${-90-Math.random()*160}px`);
    document.body.appendChild(s); setTimeout(() => s.remove(), 1150);
  }
}

/* Slide 8 Christmas Cards (Spotlight & Hide One!) */
function clearXmas() { document.querySelectorAll('.xmas-card').forEach(c => c.classList.remove('spot')); }
function tapXmas(el) {
  const ban = document.getElementById('xmas-ban');
  if (el.dataset.hid === '1') {
    el.dataset.hid = '0'; el.classList.remove('hid');
    el.querySelector('img').style.visibility = 'visible';
    el.querySelector('.xlbl').textContent = el.dataset.word;
    ban.textContent = `🎉 It's ${el.dataset.word}!`;
  } else { ban.textContent = `👉 Point to ${el.dataset.word}!`; }
  clearXmas(); el.classList.add('spot'); playDing();
}
function randXmas() { showAllXmas(); const cs = document.querySelectorAll('.xmas-card'); tapXmas(cs[Math.floor(Math.random()*cs.length)]); }
function hideXmas() {
  showAllXmas(); const cs = document.querySelectorAll('.xmas-card'), c = cs[Math.floor(Math.random()*cs.length)];
  c.dataset.hid = '1'; c.classList.add('hid');
  c.querySelector('img').style.visibility = 'hidden';
  c.querySelector('.xlbl').textContent = '❓ Missing!';
  document.getElementById('xmas-ban').textContent = "🙈 What's missing? Tap ❓ to check!"; playDing();
}
function showAllXmas() {
  clearXmas();
  document.querySelectorAll('.xmas-card').forEach(c => { c.dataset.hid = '0'; c.classList.remove('hid'); c.querySelector('img').style.visibility = 'visible'; c.querySelector('.xlbl').textContent = c.dataset.word; });
  document.getElementById('xmas-ban').textContent = 'Tap any card or roll! 🎲';
}

/* Slide 9 Colour Spotlight */
const cols = [
  {n:'RED',bg:'#dc2626',tc:'#fff'},{n:'BLUE',bg:'#2563eb',tc:'#fff'},{n:'GREEN',bg:'#16a34a',tc:'#fff'},
  {n:'YELLOW',bg:'#facc15',tc:'#1e293b'},{n:'WHITE',bg:'#ffffff',tc:'#0f172a'},{n:'✨ GOLD ✨',bg:'linear-gradient(135deg,#b45309,#f59e0b,#fef08a,#d97706)',tc:'#451a03'}
];
function openCol(i) {
  const c = cols[i], ov = document.getElementById('col-ov');
  ov.style.background = c.bg; ov.style.color = c.tc;
  document.getElementById('col-name').textContent = c.n + '!';
  ov.classList.add('open'); playDing();
}
function closeCol() { document.getElementById('col-ov').classList.remove('open'); }
function randCol() { openCol(Math.floor(Math.random()*cols.length)); }

window.onload = () => { initSongs(); updateView(); updMain(); };
"""
