"""Animated 3D Pop-Up Dice engine, Slide 10-17 interactive games, and main render router."""

JS_GAMES = r"""
function gridBoxes(vals, grid) {
  const cw = (89.8 - 13.0) / 6, ch = (96.0 - 29.5) / 4;
  return vals.map((val, r) => {
    if (!val) return '';
    return `<div class="p17-hi" style="left:${13.0+(val-1)*cw}%;top:${29.5+r*ch}%;width:${cw}%;height:${ch}%;border-color:${grid[r].color}"></div>`;
  }).join('');
}

function outfitSlots(vals, grid) {
  return `<div class="outfit-strip">${grid.map((row, r) => {
    const v = vals[r];
    if (!v) return `<div class="slot-card"><div class="pill" style="background:${row.color};font-size:13px;">${row.label}</div><div style="font-size:28px;color:#94a3b8;">🎲 ?</div></div>`;
    const [ik, word] = row.items[v - 1];
    return `<div class="slot-card filled" style="border-color:${row.color};">
      <div class="pill" style="background:${row.color};font-size:12px;padding:2px 10px;">#${v}</div>
      <img src="${IMGS[ik]}"/><div style="font-size:17px;font-weight:900;color:#0f172a;text-align:center;">${word}</div>
    </div>`;
  }).join('')}</div>`;
}

function renderPart2(s) {
  if (s.kind === 'dice_demo') {
    const shown = s.demoRolls.map((v, i) => i < demoStep ? v : null);
    return `<div style="display:grid;grid-template-columns:1.25fr 1fr;gap:14px;flex:1;min-height:0;align-items:stretch;">
      <div style="display:flex;align-items:center;justify-content:center;min-height:0;min-width:0;"><div class="p17-wrap"><img src="${IMGS.p17}"/>${gridBoxes(shown, s.grid)}</div></div>
      <div style="display:flex;flex-direction:column;gap:10px;">
        <div style="display:flex;gap:8px;">
          <button class="big-btn" style="flex:1;" onclick="runDemoRoll()">🎲 ${demoStep<4 ? `ROLL THROW ${demoStep+1}!` : 'REPLAY DEMO!'}</button>
          <button class="big-btn slate" onclick="demoStep=0;render()">↺</button>
        </div>
        ${outfitSlots(shown, s.grid)}
      </div></div>`;
  }
  if (s.kind === 'dice_game') {
    const nxt = liveRolls.findIndex(v => v === null);
    return `<div style="display:grid;grid-template-columns:1.25fr 1fr;gap:14px;flex:1;min-height:0;align-items:stretch;">
      <div style="display:flex;align-items:center;justify-content:center;min-height:0;min-width:0;"><div class="p17-wrap" style="border-color:#0d9488;"><img src="${IMGS.p17}"/>${gridBoxes(liveRolls, s.grid)}</div></div>
      <div style="display:flex;flex-direction:column;gap:10px;">
        <div style="display:flex;gap:8px;">
          <button class="big-btn" style="flex:1;" onclick="openLiveSpin()">🎲 ${nxt>=0 ? `SPIN THROW ${nxt+1}!` : 'SPIN NEW!'}</button>
          <button class="big-btn teal" onclick="rollAllInstant()">⚡ ALL 4</button>
          <button class="big-btn slate" onclick="liveRolls=[null,null,null,null];sfxTick();render()">↺ NEXT</button>
        </div>
        ${outfitSlots(liveRolls, s.grid)}
      </div></div>`;
  }
  if (s.kind === 'draw_video') {
    return `<div style="display:flex;flex-direction:column;gap:8px;flex:1;min-height:0;align-items:center;">
      <div class="img-box" style="flex:1;width:78%;border-color:#7c3aed;background:#fffdf5;">
        <img id="drawGif" src="${IMGS.draw_gif}" alt="Hand Drawing Demo" style="max-height:100%;"/>
      </div>
      <div class="word-strip">${s.wordStrip.map(([ik, w]) => `<div class="wchip"><img src="${IMGS[ik]}"/><span>${w}</span></div>`).join('')}</div>
    </div>`;
  }
  if (s.kind === 'runway') {
    return `<div class="grid3">
      <div class="card" style="background:#eff6ff;border-color:#2563eb;"><div style="font-size:66px;">🚶‍♂️✨</div><div style="font-size:24px;font-weight:900;color:#2563eb;">1. WALK!</div></div>
      <div class="card" style="background:#f0fdfa;border-color:#0d9488;"><div style="font-size:66px;">🗣️🎨</div><div style="font-size:24px;font-weight:900;color:#0d9488;">2. "MY ___!"</div></div>
      <div class="card" style="background:#fff1f2;border-color:#e11d48;"><div style="font-size:66px;">✋👯</div><div style="font-size:24px;font-weight:900;color:#e11d48;">3. "ME TOO!"</div></div>
    </div>
    <div class="card" style="border-color:#581c87;background:#f5f3ff;padding:12px 20px;gap:8px;">
      <div style="display:flex;width:100%;align-items:center;justify-content:space-between;">
        <span style="font-size:22px;font-weight:900;color:#581c87;">🏆 APPLAUSE METER!</span>
        <div style="display:flex;gap:8px;">
          <button class="big-btn" onclick="clapPct=Math.min(100,clapPct+25);clapPct===100?sfxWin():sfxDing();render()">👏 CLAP!</button>
          <button class="big-btn slate" onclick="clapPct=0;render()">↺ NEXT KID</button>
        </div>
      </div>
      <div class="meter-bg"><div class="meter-fill" style="width:${clapPct}%"></div></div>
    </div>`;
  }
  if (s.kind === 'odd_pics') {
    const r = s.rounds[oddRound % s.rounds.length];
    return `<div style="display:flex;justify-content:space-between;align-items:center;">
      <span class="pill" style="background:#7c3aed;font-size:18px;">ROUND ${(oddRound%s.rounds.length)+1} / ${s.rounds.length}</span>
      <button class="big-btn teal" onclick="oddRound++;oddHit=false;sfxTick();render()">NEXT ROUND ▶</button>
    </div>
    <div class="grid4">${r.pics.map(([ik, w], i) => {
      const isOdd = oddHit && i === r.odd;
      return `<div class="card tap ${isOdd?'pop-in':''}" onclick="if(${i}===${r.odd}){oddHit=true;sfxWin();addStar(1);}else{sfxZap();}render()" style="border-color:${isOdd?'#e11d48':'#7c3aed'};background:${isOdd?'#fff1f2':'#fff'};">
        <div class="pill" style="background:${isOdd?'#e11d48':'#7c3aed'};font-size:22px;width:46px;">${i+1}</div>
        <img src="${IMGS[ik]}" style="height:125px;object-fit:contain;"/><div style="font-size:22px;font-weight:900;">${w}</div>
      </div>`;
    }).join('')}</div>
    <div class="pill ${oddHit?'pop-in':'hidden'}" style="background:#e11d48;font-size:26px;padding:10px;">⭐ ${r.why} ⭐</div>`;
  }
  if (s.kind === 'weather_mime') {
    const w = weatherPick;
    return `<div class="img-box" style="border-color:#0d9488;max-height:155px;"><img src="${IMGS.act7}"/></div>
    <div style="display:grid;grid-template-columns:1fr 1.2fr;gap:14px;flex:1;min-height:0;">
      <div class="card tap ${w?'pop-in':''}" onclick="spinWeather()" style="background:${w?w.bg:'#581c87'};border-color:${w?w.c:'#fde047'};color:${w?w.c:'#fff'};">
        <div style="font-size:74px;">${w?w.icon:'🎲'}</div>
        <div style="font-size:32px;font-weight:900;">${w?w.name:'SPIN WEATHER!'}</div>
        ${w ? `<div class="pill" style="background:${w.c};">${w.hint}</div>` : ''}
      </div>
      <div class="card" style="background:#f5f3ff;border-color:#7c3aed;gap:12px;">
        <button class="big-btn amber" style="font-size:22px;padding:14px 28px;" onclick="spinWeather()">🎲 SPIN WEATHER!</button>
        <div style="font-size:20px;font-weight:900;color:#581c87;">🎭 MIME + SHOUT 1 WORD!</div>
      </div>
    </div>`;
  }
  if (s.kind === 'spy_eyes') {
    const cols = [['#e11d48','red'],['#2563eb','blue'],['#facc15','yellow'],['#16a34a','green'],['#0f172a','black'],['#fff','white']];
    const icos = ['👕','🧥','👖','🩳','👟','🧦'];
    return `<div class="grid3">${spyClues.map(([col,ico],ci) => `<div class="card tap" onclick="spySlot=${ci};sfxTick();render()" style="border-color:${spySlot===ci?'#e11d48':'#cbd5e1'};background:${spySlot===ci?'#fff1f2':'#fff'};">
      <div class="pill" style="background:${spySlot===ci?'#e11d48':'#64748b'};">CLUE ${ci+1}</div>
      <div style="display:flex;align-items:center;gap:14px;">
        <span style="width:58px;height:58px;border-radius:50%;background:${col||'#e2e8f0'};border:3px solid #334155;display:inline-block;"></span>
        <span style="font-size:64px;">${ico||'❓'}</span>
      </div>
    </div>`).join('')}</div>
    <div style="display:flex;justify-content:space-between;align-items:center;background:#fff;border:3px solid #581c87;border-radius:16px;padding:10px 16px;gap:10px;">
      <div style="display:flex;gap:8px;">${cols.map(([c]) => `<div class="swatch" style="background:${c};" onclick="spyClues[spySlot][0]='${c}';sfxTick();render()"></div>`).join('')}</div>
      <div style="display:flex;gap:8px;">${icos.map(ic => `<button class="big-btn purple" style="font-size:26px;padding:6px 12px;" onclick="spyClues[spySlot][1]='${ic}';spySlot=(spySlot+1)%3;sfxDing();render()">${ic}</button>`).join('')}</div>
      <button class="big-btn slate" onclick="spyClues=[[null,null],[null,null],[null,null]];spySlot=0;render()">↺</button>
    </div>`;
  }
  if (s.kind === 'exit_flash') {
    const c = exitCard;
    return `<div class="grid2">
      <div style="display:flex;flex-direction:column;gap:12px;">
        <div class="card" style="background:#f0fdfa;border-color:#0d9488;flex:1;flex-direction:row;gap:16px;"><span style="font-size:52px;">📕➡️🎒</span><span style="font-size:24px;font-weight:900;color:#0d9488;">PACK BOOK!</span></div>
        <div class="card" style="background:#eff6ff;border-color:#2563eb;flex:1;flex-direction:row;gap:16px;"><span style="font-size:52px;">✏️➡️🎒</span><span style="font-size:24px;font-weight:900;color:#2563eb;">PENCILS AWAY!</span></div>
      </div>
      <div class="card tap ${c?'pop-in':''}" onclick="flashExit()" style="background:#fff;border:5px solid #fde047;">
        ${c ? `<img src="${IMGS[c[0]]}" style="height:165px;object-fit:contain;"/><div class="pill" style="background:#e11d48;font-size:24px;">✋ ${c[1]}!</div>` : `<div style="font-size:74px;">✋⚡</div><div style="font-size:28px;font-weight:900;color:#581c87;">TAP FLASH CARD!</div>`}
      </div>
    </div>`;
  }
  return '';
}

function renderModal() {
  const m = document.getElementById('modalHost');
  if (!m) return;
  if (!diceModal) { m.innerHTML = ''; return; }
  const isSpin = diceModal.spinning;
  const tapStop = isSpin && diceModal.manualStop ? 'onpointerdown="stopLiveSpin()" onclick="stopLiveSpin()"' : '';
  m.innerHTML = `<div class="dice-modal" ${tapStop}>
    <div style="font-size:32px;font-weight:900;color:#fde047;">${diceModal.title}</div>
    <div id="die3dFace" class="die-3d ${isSpin?'spin':''}">${diePips(spinVal)}</div>
    ${isSpin && diceModal.manualStop ? `<button class="big-btn" style="font-size:28px;padding:16px 44px;" onpointerdown="event.stopPropagation();stopLiveSpin()" onclick="event.stopPropagation();stopLiveSpin()">🛑 STOP!</button>` : `<div class="pill pop-in" style="background:#16a34a;font-size:28px;padding:10px 26px;">${diceModal.landedText || '...'}</div>`}
  </div>`;
}

function updateDieFaceOnly() {
  const face = document.getElementById('die3dFace');
  if (face) face.innerHTML = diePips(spinVal);
}

function runDemoRoll() {
  const s = SLIDES[idx];
  if (demoStep >= 4) { demoStep = 0; render(); return; }
  const target = s.demoRolls[demoStep], rowIdx = demoStep;
  diceModal = {title: `THROW ${rowIdx+1}!`, spinning: true, manualStop: false};
  renderModal();
  let ticks = 0;
  clearInterval(spinIv);
  spinIv = setInterval(() => {
    spinVal = 1 + Math.floor(Math.random() * 6); sfxTick(); updateDieFaceOnly();
    if (++ticks >= 11) {
      clearInterval(spinIv); spinVal = target;
      const word = s.grid[rowIdx].items[target - 1][1];
      diceModal = {title: `THROW ${rowIdx+1} = ${target}!`, spinning: false, landedText: word.toUpperCase() + '!'};
      sfxWin(); renderModal();
      setTimeout(() => { diceModal = null; demoStep++; renderModal(); render(); }, 900);
    }
  }, 65);
}

function openLiveSpin() {
  let nxt = liveRolls.findIndex(v => v === null);
  if (nxt === -1) { liveRolls = [null,null,null,null]; nxt = 0; }
  diceModal = {title: `THROW ${nxt+1} — SHOUT STOP!`, spinning: true, manualStop: true, rowIdx: nxt};
  renderModal();
  clearInterval(spinIv);
  spinIv = setInterval(() => { spinVal = 1 + Math.floor(Math.random() * 6); sfxTick(); updateDieFaceOnly(); }, 65);
}

function stopLiveSpin() {
  if (!diceModal || !diceModal.spinning) return;
  clearInterval(spinIv);
  const s = SLIDES[idx], rIdx = diceModal.rowIdx, val = spinVal;
  const word = s.grid[rIdx].items[val - 1][1];
  diceModal = {title: `THROW ${rIdx+1} = ${val}!`, spinning: false, landedText: word.toUpperCase() + '!'};
  sfxWin(); renderModal();
  setTimeout(() => { liveRolls[rIdx] = val; diceModal = null; renderModal(); render(); }, 900);
}

function rollAllInstant() {
  liveRolls = [0,0,0,0].map(() => 1 + Math.floor(Math.random() * 6));
  sfxWin(); render();
}
function pickTouchColor() { const c = SLIDES[idx].colors; touchColor = c[Math.floor(Math.random()*c.length)]; sfxDing(); render(); }
function pickPose() { const m = SLIDES[idx].matches; posePick = m[Math.floor(Math.random()*m.length)]; sfxWin(); render(); }
function spinTpr() { const c = SLIDES[idx].cards; tprPick = c[Math.floor(Math.random()*c.length)]; sfxWin(); render(); }
function zapOne(len) { zappedIdx = Math.floor(Math.random() * len); sfxZap(); render(); }
function spinWeather() { const w = SLIDES[idx].weathers; weatherPick = w[Math.floor(Math.random()*w.length)]; sfxWin(); render(); }
function flashExit() { const d = SLIDES[idx].deck; exitCard = d[Math.floor(Math.random()*d.length)]; sfxDing(); render(); }
function revealTo(n) { step = Math.max(step, n); sfxDing(); render(); }

function render() {
  const s = SLIDES[idx];
  const el = document.getElementById('slide');
  el.className = 'slide' + (s.dark ? ' dark' : '');
  const body = renderPart1(s) ?? renderPart2(s);
  el.innerHTML = `<div class="top-row"><div class="badge" style="background:${s.badgeBg}">${s.badge}</div><div style="font-weight:900;font-size:15px;opacity:.75;">${idx+1} / ${SLIDES.length}</div></div>
    <h1>${s.title}</h1><div class="sub">${s.subtitle}</div><div class="body">${body}</div><div id="modalHost"></div>`;
  document.getElementById('counter').textContent = `${idx+1} / ${SLIDES.length}`;
  document.getElementById('notesTitle').textContent = `📋 Slide ${idx+1}/${SLIDES.length}: ${s.title}`;
  document.getElementById('notesBody').textContent = s.notes || '';
  if (notesWin && !notesWin.closed) { notesWin.document.getElementById('t').textContent = `Slide ${idx+1}: ${s.title}`; notesWin.document.getElementById('n').textContent = s.notes || ''; }
}

function next() { clearInterval(spinIv); diceModal = null; const s = SLIDES[idx]; if (step < (s.clicks||0)) { step++; sfxDing(); render(); return; } if (idx < SLIDES.length - 1) { idx++; step = 0; zappedIdx = -1; render(); } }
function prev() { clearInterval(spinIv); diceModal = null; if (step > 0) { step--; render(); return; } if (idx > 0) { idx--; step = SLIDES[idx].clicks || 0; render(); } }
function toggleNotes() { document.getElementById('notesOverlay').classList.toggle('open'); }
function closeNotes() { document.getElementById('notesOverlay').classList.remove('open'); }
function toggleFs() { if (!document.fullscreenElement) document.documentElement.requestFullscreen(); else document.exitFullscreen(); }
function openNotesWindow() {
  if (notesWin && !notesWin.closed) { notesWin.focus(); return; }
  notesWin = window.open('', 'CoolClothesNotes', 'width=500,height=600,resizable=yes');
  if (!notesWin) { toggleNotes(); return; }
  notesWin.document.write('<!doctype html><html><body style="font-family:Segoe UI,sans-serif;background:#0f172a;color:#f8fafc;padding:18px;"><h2 id="t" style="color:#fde047;"></h2><pre id="n" style="white-space:pre-wrap;font-size:16px;line-height:1.5;"></pre></body></html>');
  notesWin.document.close(); render();
}
document.addEventListener('keydown', e => {
  if (diceModal && diceModal.spinning && diceModal.manualStop && ['Space','Enter'].includes(e.code)) { e.preventDefault(); stopLiveSpin(); return; }
  if (e.key === 'Escape') { closeNotes(); clearInterval(spinIv); diceModal = null; renderModal(); return; }
  if (['ArrowRight','Space','PageDown'].includes(e.code)) { e.preventDefault(); next(); }
  else if (['ArrowLeft','PageUp'].includes(e.code)) { e.preventDefault(); prev(); }
  else if (e.key.toLowerCase() === 'n') toggleNotes();
  else if (e.key.toLowerCase() === 'p') openNotesWindow();
  else if (e.key.toLowerCase() === 'f') toggleFs();
});
render();
"""
