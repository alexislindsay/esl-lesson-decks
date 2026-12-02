"""Offline Web Audio SFX, Smartboard toolbar state, and Slide 1-9 game renderers."""

JS_CORE = r"""
let idx = 0, step = 0, stars = 0, sfxOn = true, notesWin = null;
let sockCount = 0, touchColor = null, posePick = null, tprPick = null;
let zapTab = 0, zappedIdx = -1, demoStep = 0, liveRolls = [null, null, null, null];
let diceModal = null, spinIv = null, spinVal = 6, timerIv = null, timerSec = 0;
let clapPct = 0, oddRound = 0, oddHit = false, weatherPick = null;
let spyClues = [[null,null],[null,null],[null,null]], spySlot = 0, exitCard = null;

const PIP_MAP = {1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]};
let audioCtx = null;
function beep(freq, dur, type='sine', vol=0.14) {
  if (!sfxOn) return;
  try {
    if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    const o = audioCtx.createOscillator(), g = audioCtx.createGain();
    o.type = type; o.frequency.value = freq; g.gain.value = vol;
    o.connect(g); g.connect(audioCtx.destination);
    o.start(); g.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + dur);
    o.stop(audioCtx.currentTime + dur);
  } catch (e) {}
}
function sfxDing() { beep(587, 0.12); setTimeout(() => beep(880, 0.22), 90); }
function sfxTick() { beep(340 + Math.random()*240, 0.045, 'triangle', 0.1); }
function sfxZap() { beep(620, 0.08, 'sawtooth', 0.09); setTimeout(() => beep(240, 0.16, 'sawtooth', 0.09), 70); }
function sfxWin() { [523,659,784,1046].forEach((f,i) => setTimeout(() => beep(f, 0.16), i*85)); }

function diePips(n) {
  const on = new Set(PIP_MAP[n] || [4]);
  return Array.from({length:9}, (_,i) => on.has(i) ? '<span class="pip"></span>' : '<span></span>').join('');
}
function addStar(d) { stars = Math.max(0, stars + d); if (d > 0) sfxDing(); document.getElementById('starBtn').textContent = `⭐ ${stars}`; }
function toggleSfx() { sfxOn = !sfxOn; document.getElementById('sfxBtn').textContent = sfxOn ? '🔊 SFX' : '🔇 Muted'; }
function toggleTimer() {
  if (timerIv) { clearInterval(timerIv); timerIv = null; timerSec = 0; document.getElementById('timerBtn').textContent = '⏱ 60s'; return; }
  timerSec = 60;
  document.getElementById('timerBtn').textContent = '⏱ 60s';
  timerIv = setInterval(() => {
    timerSec--;
    document.getElementById('timerBtn').textContent = `⏱ ${timerSec}s`;
    if (timerSec <= 3 && timerSec > 0) sfxTick();
    if (timerSec <= 0) { clearInterval(timerIv); timerIv = null; sfxWin(); document.getElementById('timerBtn').textContent = '⏱ DONE!'; }
  }, 1000);
}

function renderPart1(s) {
  if (s.kind === 'welcome_color') {
    const tc = touchColor;
    return `<div class="grid3">
      <div class="card" style="background:#f0fdfa;border-color:#0d9488;"><div style="font-size:64px;">📖</div><div style="font-size:28px;font-weight:900;color:#0d9488;">PAGE 16</div></div>
      <div class="card" style="background:#eff6ff;border-color:#2563eb;"><div style="font-size:64px;">✏️🎨</div><div style="font-size:28px;font-weight:900;color:#2563eb;">PENCIL + COLORS</div></div>
      <div class="card tap" onclick="pickTouchColor()" style="background:${tc?tc[1]:'#fff1f2'};border-color:#fde047;color:${tc?tc[2]:'#e11d48'};">
        <div style="font-size:52px;">👆</div>
        <div style="font-size:28px;font-weight:900;">${tc ? tc[0].toUpperCase() + '!' : 'COLOR TOUCH!'}</div>
        <div class="pill" style="background:rgba(0,0,0,.25);font-size:14px;">Tap for new color</div>
      </div>
    </div>`;
  }
  if (s.kind === 'riddle_pics') {
    return `<div class="grid4">${s.items.map((it,i) => {
      const open = i < step;
      const pic = it.img ? `<img src="${IMGS[it.img]}" style="height:105px;object-fit:contain;"/>` : `<div style="font-size:84px;">${it.emoji}</div>`;
      return `<div class="card tap ${open?'pop-in':''}" onclick="revealTo(${i+1})" style="background:${open?it.bg:'#581c87'};border-color:${open?it.c:'#fde047'};color:${open?it.c:'#fff'};">
        ${open ? `${pic}<div style="font-size:26px;font-weight:900;">${it.word}</div>` : `<div style="font-size:54px;font-weight:900;color:#fde047;">${it.letter}</div><div style="font-size:42px;">❓</div>`}
      </div>`;
    }).join('')}</div>
    <div style="display:flex;align-items:center;justify-content:center;gap:14px;background:#fff;border:3px solid #7c3aed;border-radius:16px;padding:8px 18px;">
      <span style="font-size:24px;font-weight:900;color:#581c87;">🧦 ROOM SOCKS: <span style="color:#e11d48;font-size:32px;">${sockCount}</span></span>
      <button class="big-btn purple" onclick="sockCount+=2;sfxDing();render()">+2 🧦</button>
      <button class="big-btn slate" onclick="sockCount=0;render()">↺ 0</button>
    </div>`;
  }
  if (s.kind === 'p16_finger') {
    return `<div class="grid2"><div class="img-box"><img src="${IMGS.p16}" alt="P16"/></div>
      <div style="display:flex;flex-direction:column;gap:10px;">${s.targets.map((t,i) => {
        const open = i < step;
        return `<div class="card tap" onclick="revealTo(${i+1})" style="flex-direction:row;justify-content:space-between;background:${open?'#f0fdfa':'#eff6ff'};border-color:${t.c};padding:8px 16px;flex:1;">
          <div style="display:flex;align-items:center;gap:12px;"><img src="${IMGS[t.img]}" style="height:74px;border-radius:10px;"/><span style="font-size:26px;font-weight:900;color:${t.c};">${t.lbl}</span></div>
          ${open ? `<div class="pop-in" style="display:flex;align-items:center;gap:10px;"><img src="${IMGS[t.ansImg]}" style="height:74px;border-radius:10px;border:3px solid ${t.c};"/><span class="pill" style="background:${t.c};font-size:18px;">${t.ans}</span></div>` : `<span class="pill" style="background:#94a3b8;font-size:22px;">✋ 1 2 3 4 ?</span>`}
        </div>`;
      }).join('')}</div></div>`;
  }
  if (s.kind === 'p16_pose') {
    return `<div class="grid2"><div class="img-box" style="border-color:#0d9488;"><img src="${IMGS.p16}" alt="P16"/></div>
      <div style="display:flex;flex-direction:column;gap:10px;">
        <div class="grid2" style="flex:1.2;">${s.matches.map((m,i) => {
          const open = i < step;
          return `<div class="card tap" onclick="revealTo(${i+1})" style="background:${open?m.c:'#f0fdfa'};border-color:${m.c};color:${open?'#fff':m.c};">
            ${open ? `<img src="${IMGS[m.img]}" style="height:68px;border-radius:10px;border:2px solid #fff;"/><div style="font-size:22px;font-weight:900;">${m.t}</div>` : `<div style="font-size:28px;font-weight:900;">${i+1} ↔ ?</div>`}
          </div>`;
        }).join('')}</div>
        <div class="card tap" onclick="pickPose()" style="background:#581c87;border-color:#fde047;color:#fff;flex-direction:row;gap:16px;padding:10px 18px;">
          ${posePick ? `<img class="pop-in" src="${IMGS[posePick.img]}" style="height:82px;border-radius:12px;border:3px solid #fde047;"/><div><div style="font-size:24px;font-weight:900;color:#fde047;">🗿 FREEZE: ${posePick.who.toUpperCase()}!</div><div style="font-size:15px;">Tap for next pose!</div></div>` : `<div style="font-size:24px;font-weight:900;color:#fde047;">🎲 TAP FOR STATUE POSE!</div>`}
        </div>
      </div></div>`;
  }
  if (s.kind === 'act3_battle') {
    return `<div style="display:grid;grid-template-columns:220px 1fr;gap:14px;flex:1;min-height:0;">
      <div class="img-box" style="border-color:#2563eb;"><img src="${IMGS.baseball}" style="width:100%;height:auto;"/></div>
      <div style="display:flex;flex-direction:column;gap:10px;">${s.battles.map((b,i) => {
        const open = i < step;
        return `<div class="card tap" onclick="revealTo(${i+1})" style="flex-direction:row;justify-content:space-around;flex:1;background:#eff6ff;border-color:#2563eb;padding:8px;">
          ${b.opts.map(([ico, im, w, ok]) => `<div style="display:flex;align-items:center;gap:8px;padding:8px 14px;border-radius:14px;border:4px solid ${open&&ok?'#16a34a':'transparent'};background:${open&&ok?'#dcfce7':(open?'rgba(255,255,255,.35)':'#fff')};opacity:${open&&!ok?0.35:1};">
            <span style="font-size:28px;">${ico}</span><img src="${IMGS[im]}" style="height:56px;border-radius:8px;"/><span style="font-size:19px;font-weight:900;">${w}</span>${open&&ok?'<span style="font-size:26px;">✅</span>':''}
          </div>`).join('')}
        </div>`;
      }).join('')}</div></div>`;
  }
  if (s.kind === 'act4_mime') {
    return `<div class="grid3">${s.chars.map((c,i) => {
      const open = i < step;
      return `<div class="card tap" onclick="revealTo(${i+1})" style="background:${c.bg};border-color:${c.c};justify-content:flex-start;padding:14px;">
        <img src="${IMGS[c.img]}" style="height:135px;border-radius:14px;border:3px solid ${c.c};"/>
        <div class="pill" style="background:${c.c};width:100%;font-size:20px;">${c.name}</div>
        <div style="display:flex;flex-direction:column;gap:8px;width:100%;margin-top:4px;" class="${open?'pop-in':'hidden'}">
          ${c.tags.map(([dot, txt]) => `<div style="display:flex;align-items:center;gap:10px;background:#fff;padding:7px 12px;border-radius:12px;border:2px solid #cbd5e1;font-size:19px;font-weight:900;"><span style="width:22px;height:22px;border-radius:50%;background:${dot};display:inline-block;"></span>${txt}</div>`).join('')}
        </div>
      </div>`;
    }).join('')}</div>`;
  }
  if (s.kind === 'tpr_spin') {
    const p = tprPick;
    return `<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;">
      <div class="card tap ${p?'pop-in':''}" onclick="spinTpr()" style="width:74%;height:260px;background:${p?p.c:'#fff'};border:6px solid #fde047;color:${p?'#fff':'#581c87'};">
        <div style="font-size:105px;line-height:1;">${p ? p.emoji : '🎲'}</div>
        <div style="font-size:48px;font-weight:900;">${p ? p.lbl : 'TAP TO SPIN!'}</div>
      </div>
      <button class="big-btn amber" style="font-size:24px;padding:14px 36px;" onclick="spinTpr()">🎲 SPIN COLOR POP!</button>
    </div>`;
  }
  if (s.kind === 'zap_vocab') {
    const tab = s.tabs[zapTab % s.tabs.length];
    return `<div style="display:flex;align-items:center;justify-content:space-between;gap:10px;">
      <div style="display:flex;gap:8px;">${s.tabs.map((t,ti) => `<button class="big-btn ${ti===zapTab?'purple':'slate'}" onclick="zapTab=${ti};zappedIdx=-1;sfxTick();render()">${t.name}</button>`).join('')}</div>
      <div style="display:flex;gap:8px;">
        <button class="big-btn" onclick="zapOne(${tab.tiles.length})">⚡ ZAP ONE!</button>
        <button class="big-btn teal" onclick="zappedIdx=-1;sfxDing();render()">👀 SHOW ALL</button>
      </div>
    </div>
    <div class="grid6">${tab.tiles.map((t,ti) => {
      const zapped = ti === zappedIdx;
      return `<div class="card tap ${zapped?'pop-in':''}" onclick="zappedIdx=(zappedIdx===${ti}?-1:${ti});sfxDing();render()" style="background:${zapped?'#581c87':'#fff'};border-color:${zapped?'#fde047':tab.c};padding:8px;">
        <div class="pill" style="background:${tab.c};font-size:15px;padding:3px 11px;">${t.n}</div>
        ${zapped ? `<div style="font-size:64px;color:#fde047;">❓</div>` : `<img src="${IMGS[t.img]}" style="height:105px;width:100%;object-fit:contain;"/><div style="font-size:17px;font-weight:900;text-align:center;">${t.w}</div>`}
      </div>`;
    }).join('')}</div>
    ${s.showColors ? `<div style="display:flex;gap:10px;justify-content:center;align-items:center;background:#fff;border:2.5px solid #581c87;border-radius:14px;padding:8px;">
      ${s.colors.map(([n,bg,fg]) => `<span class="pill" style="background:${bg};color:${fg};border:2px solid #334155;font-size:15px;padding:5px 12px;">${n}</span>`).join('')}
    </div>` : ''}`;
  }
  return null;
}
"""
