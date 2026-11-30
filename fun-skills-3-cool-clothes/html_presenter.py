"""Self-contained 100% offline 16-slide HTML5 Presenter with live digital dice & Pop-Out Notes."""

import json
from pathlib import Path
from html_data_p1 import build_slides_part1
from html_data_p2 import build_slides_part2

CSS = """
*{box-sizing:border-box;margin:0;padding:0;font-family:'Segoe UI',system-ui,sans-serif;}
body{background:#0f172a;color:#0f172a;height:100vh;display:flex;flex-direction:column;overflow:hidden;}
.stage{flex:1;display:flex;align-items:center;justify-content:center;padding:12px;}
.slide{width:min(96vw,calc((100vh - 74px)*16/9));aspect-ratio:16/9;background:#f8fafc;border-radius:16px;padding:24px 32px;display:flex;flex-direction:column;gap:12px;box-shadow:0 20px 55px rgba(0,0,0,.45);overflow:hidden;}
.slide.dark{background:#581c87;color:#fff;}
.badge{align-self:flex-start;padding:5px 15px;border-radius:999px;color:#fff;font-weight:800;font-size:12.5px;letter-spacing:.4px;}
h1{font-size:clamp(22px,2.4vw,34px);color:#581c87;line-height:1.12;}
.slide.dark h1{color:#fff;}
.sub{font-size:clamp(14px,1.25vw,18px);color:#475569;margin-top:-6px;}
.slide.dark .sub{color:#fde047;}
.body{flex:1;display:flex;flex-direction:column;gap:10px;min-height:0;}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;flex:1;min-height:0;}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px;flex:1;min-height:0;}
.card{border:2.5px solid #cbd5e1;border-radius:14px;padding:14px 16px;background:#fff;display:flex;flex-direction:column;justify-content:flex-start;}
.num-pill{width:54px;height:48px;border-radius:14px;color:#fff;font-size:26px;font-weight:900;display:flex;align-items:center;justify-content:center;margin:0 auto 10px;}
.img-box{display:flex;align-items:center;justify-content:center;background:#fff;border:3px solid #7c3aed;border-radius:14px;padding:6px;overflow:hidden;}
.img-box img{max-width:100%;max-height:100%;object-fit:contain;border-radius:8px;}
.row{display:flex;align-items:center;justify-content:space-between;gap:14px;border:2.5px solid #cbd5e1;border-radius:14px;padding:12px 18px;font-size:clamp(15px,1.35vw,20px);font-weight:700;}
.pill{padding:8px 16px;border-radius:999px;color:#fff;font-weight:800;font-size:clamp(14px,1.25vw,18px);text-align:center;white-space:nowrap;transition:opacity .25s,transform .25s;}
.hidden{opacity:0!important;transform:scale(.93);pointer-events:none;}
.banner{background:#581c87;color:#fff;border:2.5px solid #fde047;border-radius:14px;padding:10px 16px;text-align:center;font-weight:800;font-size:clamp(15px,1.3vw,19px);}
.tpr-pill{width:78%;margin:0 auto;padding:12px 20px;border-radius:16px;color:#fff;border:2.5px solid #fde047;text-align:center;font-weight:900;font-size:clamp(18px,1.7vw,25px);transition:opacity .25s,transform .25s;}
.swatch-bar{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px;}
.swatch{padding:5px 14px;border-radius:999px;font-weight:800;font-size:14px;border:1.5px solid #334155;}
.dice-layout{display:grid;grid-template-columns:1.35fr 1fr;gap:14px;flex:1;min-height:0;align-items:center;}
.p17-wrap{position:relative;display:inline-block;max-height:100%;max-width:100%;margin:0 auto;border:3px solid #7c3aed;border-radius:14px;background:#fff;overflow:hidden;}
.p17-wrap img{display:block;width:100%;height:auto;max-height:calc(100vh - 235px);object-fit:contain;}
.p17-hi{position:absolute;border:4px solid #7c3aed;border-radius:10px;background:rgba(255,255,255,.12);box-shadow:0 0 0 2px #fff,0 6px 14px rgba(0,0,0,.22);pointer-events:none;transition:all .2s;}
.dice-ctrl{background:#581c87;color:#fff;border:2.5px solid #fde047;border-radius:14px;padding:12px;display:flex;flex-direction:column;gap:10px;}
.die-face{width:78px;height:78px;border-radius:16px;background:#fff;border:3px solid #fde047;display:grid;grid-template:repeat(3,1fr)/repeat(3,1fr);padding:9px;gap:5px;cursor:pointer;transition:transform .14s;flex-shrink:0;}
.die-face:hover{transform:scale(1.06);}
.die-face.rolling{transform:rotate(18deg) scale(1.09);}
.pip{width:100%;height:100%;border-radius:50%;background:#e11d48;}
.dbtn{padding:8px 12px;border:none;border-radius:10px;font-weight:800;font-size:13.5px;cursor:pointer;color:#fff;background:#e11d48;}
.dbtn.teal{background:#0d9488;}.dbtn.amber{background:#d97706;}.dbtn.slate{background:#475569;}
.slot{display:inline-block;padding:2px 8px;border-radius:7px;background:#fef3c7;color:#92400e;font-weight:900;border:1.5px solid #f59e0b;}
.odd-row{display:grid;grid-template-columns:repeat(4,1fr) 2.2fr;gap:10px;align-items:stretch;}
.odd-word{border-radius:12px;border:2.5px solid #7c3aed;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:800;font-size:clamp(14px,1.2vw,17px);padding:8px;}
.odd-ans{border-radius:12px;border:2.5px solid #fde047;color:#fff;display:flex;align-items:center;padding:8px 14px;font-weight:800;font-size:clamp(13.5px,1.15vw,16px);transition:opacity .25s;}
.bar{height:54px;background:#1e293b;color:#f8fafc;display:flex;align-items:center;justify-content:space-between;padding:0 18px;gap:10px;border-top:1px solid #334155;}
.bar button{background:#334155;color:#fff;border:none;border-radius:8px;padding:7px 13px;font-weight:700;cursor:pointer;font-size:13.5px;}
.bar button:hover{background:#475569;}.bar button.primary{background:#7c3aed;}.bar button.pop{background:#0d9488;}
.notes-drawer{display:none;background:#020617;color:#e2e8f0;padding:12px 22px;max-height:26vh;overflow:auto;border-top:2px solid #7c3aed;white-space:pre-wrap;font-size:14.5px;line-height:1.45;}
.notes-drawer.open{display:block;}
"""

JS = r"""
let idx = 0, step = 0, rolls = [null, null, null, null], lastDie = 6, isRolling = false, notesWin = null;
const PIP_MAP = {1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]};

function dieHtml(n) {
  const on = new Set(PIP_MAP[n] || [4]);
  return Array.from({length:9}, (_,i) => on.has(i) ? '<span class="pip"></span>' : '<span></span>').join('');
}

function gridBoxesHtml(vals, grid) {
  const cw = (89.8 - 13.0) / 6, ch = (96.0 - 29.5) / 4;
  return vals.map((val, rIdx) => {
    if (!val) return '';
    const lx = 13.0 + (val - 1) * cw, ty = 29.5 + rIdx * ch;
    return `<div class="p17-hi" style="left:${lx}%;top:${ty}%;width:${cw}%;height:${ch}%;border-color:${grid[rIdx].color}"></div>`;
  }).join('');
}

function render() {
  const s = SLIDES[idx];
  const el = document.getElementById('slide');
  el.className = 'slide' + (s.dark ? ' dark' : '');
  let h = `<div class="badge" style="background:${s.badgeBg}">${s.badge}</div><h1>${s.title}</h1><div class="sub">${s.subtitle}</div><div class="body">`;

  if (s.kind === 'cards3') {
    h += `<div class="three">${s.cards.map(c => `<div class="card" style="background:${c.bg};border-color:${c.c};text-align:center;justify-content:center;"><div class="num-pill" style="background:${c.c}">${c.num}</div><div style="font-size:21px;font-weight:900;color:${c.c};margin-bottom:8px;">${c.h}</div><div style="font-size:17.5px;font-weight:600;color:#0f172a;">${c.t}</div></div>`).join('')}</div>`;
    if (s.footer) h += `<div class="card" style="border-color:#fde047;text-align:center;font-weight:900;color:#581c87;font-size:17.5px;padding:10px;">${s.footer}</div>`;
  } else if (s.kind === 'rows_reveal') {
    h += s.rows.map((r,i) => `<div class="row" style="background:${r.bg};border-color:${r.c}"><span>${r.q}</span><span class="pill ${i<step?'':'hidden'}" style="background:${r.c}">${r.a}</span></div>`).join('');
    if (s.footer) h += `<div class="card" style="background:#fef3c7;border-color:#d97706;color:#b45309;font-weight:800;font-size:17px;padding:10px 16px;">${s.footer}</div>`;
  } else if (s.kind === 'p16_act1') {
    h += `<div class="two"><div class="img-box"><img src="${s.img}" alt="Page 16"/></div><div style="display:flex;flex-direction:column;gap:12px;">
      <div class="card" style="background:#eff6ff;border-color:#2563eb;gap:10px;"><b style="color:#2563eb;font-size:19px;">Activity 1 — Who Is It?</b>
        ${s.q1.map((x,i) => `<div class="row" style="padding:8px 12px;background:#fff;border-color:#cbd5e1;"><span>${x.q}</span><span class="pill ${i<step?'':'hidden'}" style="background:${x.c};font-size:15px;">${x.a}</span></div>`).join('')}
      </div>
      <div class="card ${step>=4?'':'hidden'}" style="background:#fef3c7;border-color:#d97706;transition:opacity .25s;"><b style="color:#d97706;font-size:17px;">BONUS: Which other sports need a helmet?</b><div style="margin-top:6px;font-weight:800;font-size:17px;">${s.bonus}</div></div>
    </div></div>`;
  } else if (s.kind === 'p16_act2') {
    h += `<div class="two"><div class="img-box" style="border-color:#0d9488;"><img src="${s.img}" alt="Page 16"/></div><div style="display:flex;flex-direction:column;gap:12px;">
      <div class="card" style="background:#f0fdfa;border-color:#0d9488;flex:1;"><b style="color:#0d9488;font-size:19px;">Match 1–4 with A–D (Click to check!):</b>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:16px;">${s.matches.map((m,i) => `<div class="pill ${i<step?'':'hidden'}" style="background:${m.c};padding:14px;">${m.t}</div>`).join('')}</div>
      </div>
      <div class="card" style="background:#f5f3ff;border-color:#7c3aed;"><b style="color:#7c3aed;font-size:17.5px;">FUN CHECK — STRIKE THE POSE!</b><div style="margin-top:5px;font-weight:700;font-size:16px;">Volunteers stand up, copy the exact pose in the photo, and shout the letter!</div></div>
    </div></div>`;
  } else if (s.kind === 'act4_cards') {
    h += `<div class="banner">${s.banner}</div><div class="three">${s.cards.map((c,i) => `<div class="card" style="background:${c.bg};border-color:${c.c};"><div class="pill" style="background:${c.c};margin-bottom:12px;">${c.h}</div><div class="${i<step?'':'hidden'}" style="font-size:18.5px;font-weight:800;transition:opacity .25s;">${c.t}</div></div>`).join('')}</div>`;
  } else if (s.kind === 'tpr') {
    h += `<div style="display:flex;flex-direction:column;gap:10px;justify-content:center;flex:1;">${s.prompts.map((p,i) => `<div class="tpr-pill ${i<step?'':'hidden'}" style="background:${p.c}">${p.t}</div>`).join('')}</div>`;
  } else if (s.kind === 'wordbank1') {
    h += `<div class="two">${s.cols.map(c => `<div class="card" style="background:${c.bg};border-color:${c.c};font-size:18.5px;"><div style="font-weight:900;color:${c.c};margin-bottom:10px;">${c.title}</div>${c.items.map(it => `<div style="margin-top:10px;font-weight:800;">${it}</div>`).join('')}</div>`).join('')}</div>`;
    h += `<div class="card" style="border-color:#581c87;padding:10px 14px;"><div style="font-weight:900;color:#581c87;font-size:14px;">COLORS BOX — Always add a COLOR word before the clothing item!</div><div class="swatch-bar">${s.colors.map(([n,bg,fg]) => `<span class="swatch" style="background:${bg};color:${fg}">${n}</span>`).join('')}</div></div>`;
  } else if (s.kind === 'wordbank2') {
    h += `<div class="three">${s.cols.map(c => `<div class="card" style="background:${c.bg};border-color:${c.c};font-size:17px;"><div style="font-weight:900;color:${c.c};margin-bottom:8px;">${c.title}</div>${c.items.map(it => `<div style="margin-top:8px;font-weight:800;">${it}</div>`).join('')}</div>`).join('')}</div>`;
  } else if (s.kind === 'dice_demo') {
    const shown = s.demoRolls.map((v, i) => i < step ? v : null);
    const ch = (i) => shown[i] ? s.grid[i].items[shown[i] - 1] : `throw ${i + 1}`;
    h += `<div class="dice-layout"><div class="p17-wrap"><img src="${s.img}" alt="Page 17 Grid"/>${gridBoxesHtml(shown, s.grid)}</div>
    <div style="display:flex;flex-direction:column;gap:12px;">
      <div class="dice-ctrl"><div style="font-weight:900;color:#fde047;font-size:15px;">Teacher's Book Demo Roll (Click 1 → 4):</div>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;">${s.demoRolls.map((v,i) => `<div class="pill ${i<step?'':'hidden'}" style="background:${s.grid[i].color};border:2px solid #fff;">T${i+1}: ${v}</div>`).join('')}</div>
      </div>
      <div class="card" style="border-color:#2563eb;font-size:18px;flex:1;"><div style="font-weight:900;color:#2563eb;margin-bottom:8px;">Party Story Model (Page 17):</div>
        For the party last Saturday, I put on my <span class="slot">${ch(0)}</span> and my <span class="slot">${ch(1)}</span>. Then, I put my <span class="slot">${ch(2)}</span> on my head. I had my <span class="slot">${ch(3)}</span> with me. At the party, my friends were very surprised!
      </div>
    </div></div>`;
  } else if (s.kind === 'dice_game') {
    const nextThrow = rolls.findIndex(v => v === null);
    const ch = (i) => rolls[i] ? s.grid[i].items[rolls[i] - 1] : `throw ${i + 1}`;
    h += `<div class="dice-layout"><div class="p17-wrap" style="border-color:#0d9488;"><img src="${s.img}" alt="Page 17 Grid"/>${gridBoxesHtml(rolls, s.grid)}</div>
    <div style="display:flex;flex-direction:column;gap:12px;">
      <div class="dice-ctrl"><div style="font-weight:900;color:#fde047;font-size:15px;">${nextThrow >= 0 ? `CLICK DICE FOR THROW ${nextThrow + 1}!` : 'ALL 4 THROWS READY!'}</div>
        <div style="display:flex;align-items:center;gap:14px;">
          <div id="dieFace" class="die-face ${isRolling?'rolling':''}" onclick="rollNext()" title="Roll 1-6">${dieHtml(lastDie)}</div>
          <div style="display:flex;flex-direction:column;gap:6px;">
            <button class="dbtn" onclick="rollNext()">🎲 Roll Next (${nextThrow>=0?'T'+(nextThrow+1):'Done'})</button>
            <button class="dbtn teal" onclick="rollAll4()">🎲 Roll All 4 Random</button>
            <div style="display:flex;gap:6px;"><button class="dbtn amber" onclick="demoSample()">⭐ Roll 4-3-4-5</button><button class="dbtn slate" onclick="clearDice()">↺ Next Student</button></div>
          </div>
        </div>
      </div>
      <div class="card" style="border-color:#2563eb;font-size:17.5px;flex:1;"><div style="font-weight:900;color:#2563eb;margin-bottom:6px;">Live Class Party Story (Page 17):</div>
        For the party last Saturday, I put on my <span class="slot">${ch(0)}</span> and <span class="slot">${ch(1)}</span>. Then, I put my <span class="slot">${ch(2)}</span> on my head. I had my <span class="slot">${ch(3)}</span> with me. At the party, my friends were very surprised!
      </div>
    </div></div>`;
  } else if (s.kind === 'draw_label') {
    h += `<div class="three">${s.steps.map(st => `<div class="card" style="background:${st.bg};border-color:${st.c};"><div style="font-size:24px;font-weight:900;color:${st.c};margin-bottom:8px;">${st.h}</div><div style="font-weight:700;font-size:17px;">${st.t}</div></div>`).join('')}</div>`;
    h += `<div class="card" style="border-color:#0d9488;font-size:16.5px;"><div style="font-weight:900;color:#0d9488;margin-bottom:6px;">LABEL SPELLING BANK (Copy onto your drawing!):</div>${s.checklist.map(l => `<div style="margin-top:5px;font-weight:700;">• ${l}</div>`).join('')}</div>`;
  } else if (s.kind === 'show_tell') {
    h += `<div class="banner">${s.banner}</div><div class="three">${s.steps.map(st => `<div class="card" style="background:${st.bg};border-color:${st.c};"><div style="font-size:24px;font-weight:900;color:${st.c};margin-bottom:10px;">${st.h}</div><div style="font-weight:700;font-size:18px;">${st.t}</div></div>`).join('')}</div>`;
  } else if (s.kind === 'odd_one_out') {
    h += `<div style="display:flex;flex-direction:column;gap:14px;flex:1;justify-content:center;">${s.puzzles.map((p,i) => `<div class="odd-row">${p.words.map(w => `<div class="odd-word" style="background:${p.bg};border-color:${p.c}">${w}</div>`).join('')}<div class="odd-ans ${i<step?'':'hidden'}" style="background:${p.c}">${p.ans}</div></div>`).join('')}</div>`;
  } else if (s.kind === 'speaking') {
    h += `<div class="img-box" style="border-color:#0d9488;max-width:82%;margin:0 auto;"><img src="${s.img}" alt="Activity 7 Bubbles" style="max-height:175px;"/></div>`;
    h += `<div class="three">${s.bubbles.map((b,i) => `<div class="card ${i<step?'':'hidden'}" style="background:${b.bg};border-color:${b.c};"><div style="font-size:15px;font-weight:900;color:${b.c};margin-bottom:6px;">${b.q}</div><div style="font-weight:800;font-size:17.5px;">${b.a}</div></div>`).join('')}</div>`;
    h += `<div class="banner">${s.bonus}</div>`;
  } else if (s.kind === 'detective') {
    h += `<div style="display:flex;flex-direction:column;gap:12px;flex:1;justify-content:center;">${s.clues.map((c,i) => `<div class="row ${i<step?'':'hidden'}" style="background:${c.bg};border-color:${c.c};justify-content:flex-start;transition:opacity .25s;"><span style="color:${c.c};font-weight:900;margin-right:10px;">${c.lbl}</span><span>${c.t}</span></div>`).join('')}</div>`;
    h += `<div class="banner">${s.footer}</div>`;
  }

  h += '</div>';
  el.innerHTML = h;
  document.getElementById('counter').textContent = `Slide ${idx+1} / ${SLIDES.length}` + (s.clicks ? ` • Reveal ${step}/${s.clicks}` : '');
  document.getElementById('notes').textContent = s.notes || '';
  syncNotesWindow();
}

function animateRoll(cb) {
  isRolling = true; let ticks = 0;
  const iv = setInterval(() => { lastDie = 1 + Math.floor(Math.random() * 6); render(); if (++ticks >= 6) { clearInterval(iv); isRolling = false; cb(); render(); } }, 55);
}
function rollNext() {
  const n = rolls.findIndex(v => v === null);
  if (n === -1) { rolls = [null,null,null,null]; rollNext(); return; }
  animateRoll(() => { const v = 1 + Math.floor(Math.random() * 6); lastDie = v; rolls[n] = v; });
}
function rollAll4() { animateRoll(() => { rolls = [0,0,0,0].map(() => 1 + Math.floor(Math.random() * 6)); lastDie = rolls[3]; }); }
function demoSample() { rolls = [4, 3, 4, 5]; lastDie = 5; render(); }
function clearDice() { rolls = [null, null, null, null]; render(); }
function next() { const s = SLIDES[idx]; if (step < (s.clicks||0)) { step++; render(); return; } if (idx < SLIDES.length - 1) { idx++; step = 0; render(); } }
function prev() { if (step > 0) { step--; render(); return; } if (idx > 0) { idx--; step = SLIDES[idx].clicks || 0; render(); } }
function toggleNotes() { document.getElementById('notes').classList.toggle('open'); }
function toggleFs() { if (!document.fullscreenElement) document.documentElement.requestFullscreen(); else document.exitFullscreen(); }

function openNotesWindow() {
  if (notesWin && !notesWin.closed) { notesWin.focus(); syncNotesWindow(); return; }
  notesWin = window.open('', 'CoolClothesNotes', 'width=540,height=680,resizable=yes,scrollbars=yes');
  if (!notesWin) { alert('Allow pop-ups for this local file so the Teacher Notes window can open!'); return; }
  notesWin.document.write('<!doctype html><html><head><title>Teacher Notes — Fun Skills 3</title><style>body{font-family:Segoe UI,sans-serif;background:#0f172a;color:#f8fafc;padding:18px;line-height:1.55;}h2{color:#fde047;margin:0 0 8px;font-size:19px;}.meta{color:#38bdf8;font-weight:700;margin-bottom:12px;font-size:13.5px;}pre{white-space:pre-wrap;font-family:inherit;font-size:15.5px;background:#1e293b;padding:16px;border-radius:12px;border:1px solid #334155;}.btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px;}button{padding:9px 14px;border:none;border-radius:8px;font-weight:700;cursor:pointer;background:#7c3aed;color:#fff;}button.sec{background:#334155;}button.dice{background:#e11d48;}</style></head><body><h2 id="t"></h2><div id="m" class="meta"></div><pre id="n"></pre><div class="btns"><button class="sec" onclick="opener.prev()">◀ Back</button><button onclick="opener.next()">Next ▶</button><button class="dice" onclick="opener.rollNext()">🎲 Roll Next</button><button class="dice" onclick="opener.clearDice()">↺ Reset Dice</button></div></body></html>');
  notesWin.document.close();
  syncNotesWindow();
}
function syncNotesWindow() {
  if (!notesWin || notesWin.closed) return;
  const s = SLIDES[idx];
  notesWin.document.getElementById('t').textContent = `Slide ${idx+1}/${SLIDES.length}: ${s.title}`;
  notesWin.document.getElementById('m').textContent = s.badge + (s.clicks ? ` • Reveal ${step}/${s.clicks}` : '');
  notesWin.document.getElementById('n').textContent = s.notes || '';
}
document.addEventListener('keydown', e => {
  if (['ArrowRight','Space','PageDown'].includes(e.code)) { e.preventDefault(); next(); }
  else if (['ArrowLeft','PageUp'].includes(e.code)) { e.preventDefault(); prev(); }
  else if (e.key.toLowerCase() === 'n') toggleNotes();
  else if (e.key.toLowerCase() === 'p') openNotesWindow();
  else if (e.key.toLowerCase() === 'f') toggleFs();
});
render();
"""


def build_offline_html(assets_dir: Path, output_html: Path):
    slides = build_slides_part1(assets_dir) + build_slides_part2(assets_dir)
    data_json = json.dumps(slides, ensure_ascii=False)
    html = (
        '<!doctype html><html lang="en"><head><meta charset="utf-8"/>'
        '<title>Fun Skills 3 — Unit 3: Cool Clothes! (17-Slide Offline Presenter)</title>'
        f'<style>{CSS}</style></head><body>'
        '<div class="stage"><div id="slide" class="slide"></div></div>'
        '<div id="notes" class="notes-drawer"></div>'
        '<div class="bar"><div style="display:flex;gap:8px;align-items:center;">'
        '<button onclick="prev()">◀ Back</button><button class="primary" onclick="next()">Next / Reveal ▶</button>'
        '<span id="counter" style="font-weight:700;margin-left:8px;color:#cbd5e1;"></span></div>'
        '<div style="display:flex;gap:8px;">'
        '<button onclick="toggleNotes()">Notes (N)</button>'
        '<button class="pop" onclick="openNotesWindow()">Pop-Out Notes (P)</button>'
        '<button onclick="toggleFs()">Fullscreen (F)</button></div></div>'
        f'<script>const SLIDES = {data_json};\n{JS}</script></body></html>'
    )
    output_html.write_text(html, encoding="utf-8")
    return output_html
