"""Assemble interactive Year 5 Christmas Special HTML5 deck (5B, 5C & PET · 100–110 min · Zero CDN)."""

import base64
import json
from pathlib import Path
from y5_data import BASE_DIR, CB_QUESTIONS, PF_ORDER, PL_ORDER, STILLS_DIR, TEACHER_NOTES
from y5_slides import build_y5_slides


def b64(path: Path, mime: str) -> str:
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def build_html():
    fns = {fn for _, fn, _ in PL_ORDER} | {fn for _, fn, _ in PF_ORDER}
    stills = {fn: b64(STILLS_DIR / fn, "image/jpeg") for fn in fns}
    slides_html = build_y5_slides(stills)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
<title>Year 5 Christmas Film Festival · 5B, 5C &amp; PET</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}}
html,body{{width:100%;height:100%;overflow:hidden;font-family:'Trebuchet MS','Segoe UI',sans-serif;background:#1e1b4b;color:#0f172a;user-select:none}}
.fd{{font-family:'Trebuchet MS','Segoe UI',Arial,sans-serif}}
button{{cursor:pointer;font-family:inherit;border:none;transition:transform .1s}} button:active{{transform:scale(.97)}}
.shell{{width:100vw;height:100vh;display:flex;flex-direction:column;background:linear-gradient(135deg,#fffbeb 0%,#e0f2fe 55%,#fdf2f8 100%)}}
.topbar{{height:50px;background:#fff;border-bottom:3px solid #f59e0b;display:flex;align-items:center;justify-content:space-between;padding:0 12px;gap:8px;flex-shrink:0}}
.top-l,.top-r{{display:flex;align-items:center;gap:8px}}
.step-pill{{background:#4f46e5;color:#fff;font-weight:900;font-size:13px;padding:4px 10px;border-radius:999px}}
.pill{{color:#fff;padding:3px 14px;border-radius:999px;font-size:13px;font-weight:900}}
.stage-wrap{{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:8px 10px;gap:10px}}
.nav-arrow{{width:54px;height:130px;border-radius:18px;background:#4f46e5;color:#fff;font-size:28px;font-weight:900;box-shadow:0 6px 14px rgba(30,27,75,.28);flex-shrink:0}}
.stage{{flex:1;height:100%;max-width:1180px;background:rgba(255,255,255,.96);border:4px solid #fbbf24;border-radius:22px;position:relative;overflow:hidden}}
.slide{{position:absolute;inset:0;padding:12px 16px;display:none;flex-direction:column;gap:9px;overflow:hidden}}
.slide.active{{display:flex}}
.banner{{background:#fef3c7;border:2.5px solid #f59e0b;border-radius:14px;padding:7px 14px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-shrink:0}}
.card{{background:#fff;border:3px solid #cbd5e1;border-radius:16px;padding:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;min-height:0}}
.vid-area{{flex:1;min-height:0;background:#0f172a;border-radius:16px;border:3px solid #fbbf24;overflow:hidden;display:flex;align-items:center;justify-content:center}}
.vid-area video{{width:100%;height:100%;object-fit:contain;display:block}}
.pill-box{{display:flex;align-items:center;gap:6px;background:#eef2ff;border:2.5px solid #6366f1;border-radius:11px;padding:3px 8px}}
.wx-btn{{border:3.5px solid;border-radius:16px;font-size:23px;font-weight:900;color:#1e1b4b;display:flex;align-items:center;justify-content:center}}
.wc-chip{{background:#fff;border:2px solid #f59e0b;color:#78350f;font-weight:900;font-size:13px;padding:3px 10px;border-radius:999px}}
.wc-word{{padding:6px 16px;border-radius:999px;font-weight:900;color:#fff;cursor:pointer;box-shadow:0 3px 8px rgba(15,23,42,.15);animation:pop .2s ease-out}}
@keyframes pop{{from{{transform:scale(.6);opacity:0}}to{{transform:scale(1);opacity:1}}}}
.ord-slot{{background:#f8fafc;border:3.5px dashed #0284c7;border-radius:16px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:6px;cursor:pointer;position:relative;overflow:hidden;transition:all .15s}}
.ord-slot.over{{background:#e0f2fe;border-color:#4f46e5;transform:scale(1.03)}}
.ord-slot.done{{border-style:solid;border-color:#059669;background:#d1fae5;padding:4px}}
.ord-slot.wrong{{border-color:#dc2626;background:#fee2e2}}
.ord-num{{width:42px;height:42px;border-radius:50%;color:#fff;font-size:24px;font-weight:900;display:flex;align-items:center;justify-content:center}}
.ord-hint{{font-size:15px;font-weight:900;color:#475569}}
.ord-badge{{position:absolute;top:8px;left:8px;background:#059669;color:#fff;font-weight:900;font-size:16px;padding:3px 10px;border-radius:999px}}
.ord-card{{background:#fff;border:3px solid #f59e0b;border-radius:14px;padding:4px;cursor:grab;overflow:hidden;box-shadow:0 4px 10px rgba(15,23,42,.12);transition:transform .12s,opacity .15s}}
.ord-card.picked{{outline:5px solid #4f46e5;transform:scale(1.05)}}
.ord-card.used{{opacity:.22;pointer-events:none}}
.bar-bg{{width:100%;height:16px;background:#e2e8f0;border-radius:999px;overflow:hidden}}
.bar-fill{{height:100%;width:0%;transition:width .25s}}
.modal-bg{{position:fixed;inset:0;background:rgba(15,23,42,.78);display:none;align-items:center;justify-content:center;z-index:90;padding:20px}}
.modal-bg.open{{display:flex}}
.modal-card{{background:#fff;border:4px solid #4f46e5;border-radius:22px;max-width:780px;width:92%;padding:22px 26px}}
</style>
</head>
<body>
<div class="shell">
  <header class="topbar">
    <div class="top-l">
      <button onclick="goTo(0)" class="step-pill fd">🎄 Agenda</button>
      <span id="top-step" class="step-pill fd" style="background:#f59e0b;color:#0f172a;">1 / 10</span>
      <span id="top-title" class="fd" style="font-weight:900;font-size:15px;color:#1e1b4b;">1. Today's Agenda (100–110 Min)</span>
    </div>
    <div class="top-r">
      <div class="pill-box">
        <span id="cls-dot" style="width:9px;height:9px;border-radius:50%;background:#94a3b8;display:inline-block;"></span>
        <button id="cls-clock" onclick="toggleCls()" class="fd" style="background:transparent;font-weight:900;font-size:14px;min-width:46px;">00:00</button>
        <button onclick="resetCls()" style="background:#e2e8f0;font-weight:900;font-size:11px;padding:2px 6px;border-radius:6px;">↺</button>
      </div>
      <span id="top-target" class="fd" style="font-size:13px;font-weight:900;color:#475569;background:#f1f5f9;padding:4px 10px;border-radius:999px;">Year 5 · 5B · 5C · PET</span>
      <button onclick="openNotes()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:13px;padding:5px 12px;border-radius:10px;">📋 Notes</button>
    </div>
  </header>

  <div class="stage-wrap">
    <button class="nav-arrow" onclick="stepSlide(-1)">◀</button>
    <main class="stage">{slides_html}</main>
    <button class="nav-arrow" onclick="stepSlide(1)">▶</button>
  </div>
</div>

<!-- DISCUSSION QUESTION SPOTLIGHT MODAL -->
<div id="q-modal" class="modal-bg" onclick="this.classList.remove('open')">
  <div class="modal-card" onclick="event.stopPropagation()" style="text-align:center;display:flex;flex-direction:column;gap:16px;">
    <div id="qm-q" class="fd" style="font-size:32px;font-weight:900;color:#1e1b4b;line-height:1.3;"></div>
    <div id="qm-st" class="fd" style="font-size:22px;font-weight:800;color:#4f46e5;background:#eef2ff;padding:12px 18px;border-radius:14px;"></div>
    <button onclick="document.getElementById('q-modal').classList.remove('open')" class="step-pill fd" style="align-self:center;padding:8px 22px;font-size:16px;">✕ Back to All 3</button>
  </div>
</div>

<!-- TEACHER NOTES MODAL -->
<div id="notes-bg" class="modal-bg" onclick="if(event.target===this)closeNotes()">
  <div class="modal-card">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;"><h2 class="fd" style="color:#4f46e5;">📋 Teacher Notes (Year 5 · 5B, 5C &amp; PET)</h2><button onclick="closeNotes()" class="step-pill fd" style="background:#e11d48;padding:5px 14px;">✕ Close</button></div>
    <p id="notes-body" style="font-size:17px;line-height:1.6;"></p>
  </div>
</div>

<script>
const NOTES = {json.dumps(TEACHER_NOTES)};
const CB_QS = {json.dumps(CB_QUESTIONS)};
const slides = Array.from(document.querySelectorAll('.slide'));
let cur = 0, sec = 0, tmr = null, clsOn = false, w1 = '', w2 = '', picked = null, snowRaf = null;
const cloudCols = ['#4f46e5','#059669','#db2777','#d97706','#0284c7','#7c3aed','#dc2626'];
const cloudCounts = {{}};
const poll = {{pl:0, cb:0, pf:0}};

function startCls(){{ if(clsOn)return; clsOn=true; document.getElementById('cls-dot').style.background='#10b981'; tmr=setInterval(()=>{{sec++;drawClk();}},1000); }}
function drawClk(){{ document.getElementById('cls-clock').textContent=String(Math.floor(sec/60)).padStart(2,'0')+':'+String(sec%60).padStart(2,'0'); }}
function toggleCls(){{ if(!clsOn){{startCls();return;}} if(tmr){{clearInterval(tmr);tmr=null;document.getElementById('cls-dot').style.background='#f59e0b';}}else{{document.getElementById('cls-dot').style.background='#10b981';tmr=setInterval(()=>{{sec++;drawClk();}},1000);}} }}
function resetCls(){{ clearInterval(tmr);tmr=null;sec=0;clsOn=false;drawClk();document.getElementById('cls-dot').style.background='#94a3b8'; }}
function speak(t){{ try{{ if('speechSynthesis' in window){{ speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(t); u.lang='en-GB'; u.rate=0.9; speechSynthesis.speak(u); }} }}catch(e){{}} }}

function goTo(i){{
  const n = Math.max(0, Math.min(slides.length - 1, i)); if(n !== cur) startCls(); cur = n;
  slides.forEach((s, idx) => s.classList.toggle('active', idx === cur));
  ['v-pl','v-cb','v-pf'].forEach(id=>{{const v=document.getElementById(id);if(v&&!v.paused)v.pause();}});
  stopAllSnow();
  document.getElementById('top-step').textContent = (cur + 1) + ' / ' + slides.length;
  document.getElementById('top-title').textContent = slides[cur].dataset.step || '';
  document.getElementById('top-target').textContent = slides[cur].dataset.target || '';
  document.getElementById('notes-body').textContent = NOTES[cur] || '';
}}
function stepSlide(d){{ goTo(cur + d); }}
function openNotes(){{ document.getElementById('notes-bg').classList.add('open'); }}
function closeNotes(){{ document.getElementById('notes-bg').classList.remove('open'); }}
document.addEventListener('keydown', e => {{
  if(document.activeElement && document.activeElement.tagName === 'INPUT') return;
  if(e.key==='ArrowRight')stepSlide(1); if(e.key==='ArrowLeft')stepSlide(-1);
  if(e.key==='Escape'){{closeNotes();document.getElementById('q-modal').classList.remove('open');}}
}});

// Weather
function pickWx(s, w){{ if(s===1){{w1=w;document.getElementById('wx1').textContent=w;}}else{{w2=w;document.getElementById('wx2').textContent=w;}} speak(w1&&w2?('Today is '+w1+' and '+w2+'!'):w); }}
function resetWx(){{ w1='';w2='';document.getElementById('wx1').textContent='________';document.getElementById('wx2').textContent='________'; }}

// Live Christmas Word Cloud
function addCloudWord(raw){{
  const w = raw.trim(); if(!w) return;
  const k = w.toLowerCase(); cloudCounts[k] = (cloudCounts[k] || 0) + 1;
  const emp = document.getElementById('wc-empty'); if(emp) emp.style.display = 'none';
  let el = document.querySelector('.wc-word[data-k="'+k+'"]');
  if(!el){{
    el = document.createElement('span'); el.className = 'wc-word fd'; el.dataset.k = k; el.textContent = w;
    el.style.background = cloudCols[Object.keys(cloudCounts).length % cloudCols.length];
    el.onclick = () => addCloudWord(w);
    document.getElementById('wc-box').appendChild(el);
  }}
  el.style.fontSize = Math.min(46, 20 + cloudCounts[k] * 6) + 'px';
  speak(w);
}}
function submitCloud(){{ const inp = document.getElementById('wc-in'); addCloudWord(inp.value); inp.value = ''; inp.focus(); }}
function clearCloud(){{
  Object.keys(cloudCounts).forEach(k => delete cloudCounts[k]);
  document.querySelectorAll('.wc-word').forEach(e => e.remove());
  document.getElementById('wc-empty').style.display = 'block';
}}

// Drag & Drop Story Order + Falling Snow (works for both pl & pf!)
function dragOrd(ev, el){{ picked = {{g: el.dataset.game, s: el.dataset.step}}; ev.dataTransfer.setData('text/plain', JSON.stringify(picked)); }}
function pickOrdCard(el){{
  document.querySelectorAll('.ord-card[data-game="'+el.dataset.game+'"]').forEach(c=>c.classList.remove('picked'));
  picked = {{g: el.dataset.game, s: el.dataset.step}}; el.classList.add('picked');
}}
function placeOrd(slot, data){{
  if(!data || slot.classList.contains('done') || slot.dataset.game !== data.g) return;
  if(slot.dataset.step === data.s){{
    const card = document.querySelector('.ord-card[data-game="'+data.g+'"][data-step="'+data.s+'"]');
    const src = card ? card.querySelector('img').src : '';
    slot.classList.remove('over','wrong'); slot.classList.add('done');
    slot.innerHTML = '<img src="'+src+'" style="width:100%;height:100%;object-fit:cover;border-radius:11px;"/><span class="ord-badge fd">✅ '+data.s+'</span>';
    if(card){{ card.classList.remove('picked'); card.classList.add('used'); }}
    picked = null;
    const n = document.querySelectorAll('.ord-slot.done[data-game="'+data.g+'"]').length;
    document.getElementById('sc-' + data.g).textContent = n + ' / 4';
    if(n === 4){{ speak('Well done! All four scenes in order!'); startSnow(data.g); }} else speak('Great job!');
  }} else {{ slot.classList.remove('over'); slot.classList.add('wrong'); setTimeout(()=>slot.classList.remove('wrong'), 550); }}
}}
function dropOrd(ev, slot){{ ev.preventDefault(); let d = picked; try{{ d = JSON.parse(ev.dataTransfer.getData('text/plain')); }}catch(e){{}} placeOrd(slot, d); }}
function tapOrdSlot(slot){{ if(picked) placeOrd(slot, picked); }}

function startSnow(g){{
  stopAllSnow();
  const cv = document.getElementById('cv-'+g), st = document.getElementById('st-'+g);
  cv.style.display = 'block'; document.getElementById('win-'+g).style.display = 'block';
  cv.width = st.clientWidth; cv.height = st.clientHeight;
  const cx = cv.getContext('2d');
  const fl = Array.from({{length: 90}}, () => ({{x: Math.random()*cv.width, y: Math.random()*cv.height, r: 2.5+Math.random()*5, v: 1+Math.random()*2.3, d: Math.random()*6.28}}));
  function draw(){{
    cx.clearRect(0,0,cv.width,cv.height); cx.fillStyle='rgba(255,255,255,.92)'; cx.shadowColor='#38bdf8'; cx.shadowBlur=6;
    fl.forEach(f => {{ f.y+=f.v; f.x+=Math.sin(f.d+=0.03)*0.9; if(f.y>cv.height){{f.y=-8;f.x=Math.random()*cv.width;}} cx.beginPath(); cx.arc(f.x,f.y,f.r,0,Math.PI*2); cx.fill(); }});
    snowRaf = requestAnimationFrame(draw);
  }}
  draw();
}}
function stopAllSnow(){{
  if(snowRaf){{ cancelAnimationFrame(snowRaf); snowRaf = null; }}
  ['pl','pf'].forEach(g => {{ const c=document.getElementById('cv-'+g), w=document.getElementById('win-'+g); if(c)c.style.display='none'; if(w)w.style.display='none'; }});
}}
function resetOrd(g){{
  stopAllSnow(); const hints = ['First!','Next!','Then!','Last!'];
  const col = g==='pl' ? '#059669' : '#db2777';
  document.querySelectorAll('.ord-slot[data-game="'+g+'"]').forEach((s,i)=>{{ s.classList.remove('done','over','wrong'); s.innerHTML='<span class="ord-num" style="background:'+col+';">'+(i+1)+'</span><span class="ord-hint">'+hints[i]+'</span>'; }});
  document.querySelectorAll('.ord-card[data-game="'+g+'"]').forEach(c=>c.classList.remove('used','picked'));
  document.getElementById('sc-'+g).textContent = '0 / 4'; picked = null;
}}

// Discussion Spotlight & Film Poll
function spotQ(i){{ document.getElementById('qm-q').textContent = CB_QS[i][0]; document.getElementById('qm-st').textContent = '💬 Starter: ' + CB_QS[i][1]; document.getElementById('q-modal').classList.add('open'); speak(CB_QS[i][0]); }}
function voteFilm(k){{ poll[k]++; updatePoll(); }}
function resetPoll(){{ poll.pl=0; poll.cb=0; poll.pf=0; updatePoll(); }}
function updatePoll(){{
  const tot = Math.max(1, poll.pl + poll.cb + poll.pf);
  ['pl','cb','pf'].forEach(k => {{ document.getElementById('p-'+k).textContent = poll[k]; document.getElementById('b-'+k).style.width = ((poll[k]/tot)*100) + '%'; }});
}}
goTo(0);
</script>
</body></html>"""
    out = BASE_DIR / "Year5_Christmas_Special_5B_5C_PET.html"
    out.write_text(html, encoding="utf-8")
    print(f"Saved HTML ({out.stat().st_size / 1024:.1f} KB): {out}")


if __name__ == "__main__":
    build_html()
