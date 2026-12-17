"""Generate 100% offline zero-Wi-Fi HTML5 deck for Class IV C Hour 2 (Fun Skills 2, Unit 2: Fun in the park!)."""

import base64
import json
from pathlib import Path

from park_data import ASSETS, BASE_DIR, FC_DIR, PARK_FC, PARK_VERBS, TEACHER_NOTES, YES_NO_QS


def to_uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def build_html():
    fc_uris = {slug: to_uri(FC_DIR / f"{slug}.jpg", "image/jpeg") for slug, _l, _c in PARK_FC}
    gif_uri = to_uri(ASSETS / "notebook_write.gif", "image/gif")
    gb_uri = to_uri(ASSETS / "goodbye_chant.mp3", "audio/mpeg")

    fc_html = "".join(
        f'<button class="card" onclick="openFC(\'{slug}\',\'{lbl.upper()}\',\'{c}\')" style="border-color:{c};gap:4px;padding:6px;">'
        f'<img src="{fc_uris[slug]}" alt="{lbl}" style="height:70px;max-width:92%;object-fit:contain;"/>'
        f'<span class="fd" style="background:{c};color:#fff;font-weight:900;font-size:13.5px;padding:2px 10px;border-radius:999px;">👆 Tap</span></button>'
        for slug, lbl, c in PARK_FC
    )
    verbs_html = "".join(
        f'<button class="card" onclick="speak(\'{ex}\')" style="border-color:{c};gap:5px;">'
        f'<div style="font-size:44px;line-height:1;">{ico}</div>'
        f'<div class="fd" style="font-size:21px;font-weight:900;color:{c};">{v}</div>'
        f'<div class="fd" style="font-size:14.5px;font-weight:800;color:#1e1b4b;">"{ex}"</div></button>'
        for ico, v, ex, c in PARK_VERBS
    )
    wb_html = "".join(
        f'<button onclick="speak(\'{lbl}\')" class="fd" style="background:#e0f2fe;border:2px solid {c};border-radius:9px;padding:5px 8px;font-size:17px;font-weight:900;color:#1e1b4b;">{lbl}</button>'
        for _s, lbl, c in PARK_FC
    )
    yn_js = [{"ico": i, "st": s, "yes": y, "corr": c} for i, s, y, c in YES_NO_QS]

    html = f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
<title>Class IV C · Unit 2: Fun in the Park! (Hour 2 · 55 Min)</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent;}}
html,body{{width:100%;height:100%;overflow:hidden;font-family:'Trebuchet MS','Comic Sans MS',system-ui,sans-serif;background:#1e1b4b;color:#0f172a;user-select:none;}}
.fd{{font-family:'Fredoka','Comic Sans MS','Trebuchet MS',sans-serif;}} button{{cursor:pointer;font-family:inherit;border:none;}}
.shell{{width:100vw;height:100vh;display:flex;flex-direction:column;background:linear-gradient(135deg,#ecfdf5 0%,#fef3c7 55%,#e0f2fe 100%);}}
.topbar{{height:50px;background:#fff;border-bottom:3px solid #10b981;display:flex;align-items:center;justify-content:space-between;padding:0 12px;gap:8px;flex-shrink:0;}}
.top-l,.top-r{{display:flex;align-items:center;gap:8px;}} .step-pill{{background:#059669;color:#fff;font-weight:900;font-size:13px;padding:4px 10px;border-radius:999px;}}
.stage-wrap{{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:8px 10px;gap:10px;}}
.nav-arrow{{width:54px;height:128px;border-radius:18px;background:#059669;color:#fff;font-size:28px;font-weight:900;flex-shrink:0;}}
.stage{{flex:1;height:100%;max-width:1180px;background:rgba(255,255,255,.95);border:4px solid #34d399;border-radius:22px;position:relative;overflow:hidden;}}
.slide{{position:absolute;inset:0;padding:12px 16px;display:none;flex-direction:column;gap:9px;overflow:hidden;}} .slide.active{{display:flex;}}
.banner{{background:#ecfdf5;border:2.5px solid #10b981;border-radius:14px;padding:6px 14px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-shrink:0;}}
.card{{background:#fff;border:3px solid #cbd5e1;border-radius:16px;padding:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;min-height:0;}}
.pill-box{{display:flex;align-items:center;gap:6px;background:#fff;border:2.5px solid #cbd5e1;border-radius:11px;padding:3px 9px;}}
.audio-bar{{display:flex;align-items:center;gap:10px;background:#1e1b4b;color:#fff;padding:8px 14px;border-radius:14px;flex-shrink:0;}}
.song-btn{{background:#10b981;color:#fff;font-weight:900;font-size:14.5px;padding:7px 14px;border-radius:10px;}}
.scrub{{flex:1;height:11px;background:#475569;border-radius:999px;overflow:hidden;cursor:pointer;}} .scrub-fill{{height:100%;width:0%;background:#fbbf24;}}
.modal-bg{{position:fixed;inset:0;background:rgba(15,23,42,.68);display:none;align-items:center;justify-content:center;z-index:90;}} .modal-bg.open{{display:flex;}}
.modal-card{{background:#fff;border:4px solid #059669;border-radius:22px;max-width:740px;width:90%;padding:20px 24px;}}
</style></head><body>
<div class="shell">
  <header class="topbar">
    <div class="top-l"><button onclick="goTo(0)" class="step-pill fd">🌳 Unit 2</button><span id="top-step" class="step-pill fd" style="background:#f59e0b;color:#0f172a;">1 / 6</span><span id="top-title" class="fd" style="font-weight:900;font-size:15px;color:#1e1b4b;">Fun in the Park!</span></div>
    <div class="top-r">
      <div class="pill-box" style="background:#ecfdf5;border-color:#10b981;padding:3px 8px;"><span id="cls-dot" style="width:9px;height:9px;border-radius:50%;background:#94a3b8;display:inline-block;"></span><button id="cls-clock" onclick="toggleCls()" class="fd" style="background:transparent;font-weight:900;font-size:14px;min-width:46px;">00:00</button><button onclick="resetCls()" style="background:#e2e8f0;font-weight:900;font-size:11px;padding:2px 6px;border-radius:6px;">↺</button></div>
      <span id="top-target" class="fd" style="font-size:13px;font-weight:900;color:#475569;background:#f1f5f9;padding:4px 10px;border-radius:999px;">IV C · Hour 2</span>
      <button onclick="openNotes()" class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:13px;padding:5px 12px;border-radius:10px;">📋 Notes</button>
    </div>
  </header>
  <div class="stage-wrap">
    <button class="nav-arrow" onclick="stepSlide(-1)">◀</button>
    <main class="stage">
      <!-- SLIDE 1: UNIT 2 LAUNCH -->
      <section class="slide active" data-step="1. Unit 2: Fun in the Park!" data-target="Fri 18 Dec · Hour 2">
        <div class="banner"><h1 class="fd" style="font-size:22px;color:#065f46;">🌳 Unit 2: Fun in the Park! (Class IV C · Hour 2)</h1><span class="fd" style="background:#059669;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;">55 Min</span></div>
        <div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:12px;flex:1;min-height:0;">
          <button class="card" onclick="goTo(1)" style="border-color:#0284c7;gap:6px;"><span style="font-size:38px;">🦆</span><b class="fd" style="font-size:22px;">1. 12 Park Flashcards</b><span class="fd" style="background:#0284c7;color:#fff;padding:3px 13px;border-radius:999px;font-size:13px;font-weight:900;">10 min</span></button>
          <button class="card" onclick="goTo(2)" style="border-color:#4f46e5;gap:6px;"><span style="font-size:38px;">🚴</span><b class="fd" style="font-size:22px;">2. 6 Park Actions (-ing)</b><span class="fd" style="background:#4f46e5;color:#fff;padding:3px 13px;border-radius:999px;font-size:13px;font-weight:900;">7 min</span></button>
          <button class="card" onclick="goTo(3)" style="border-color:#d97706;gap:6px;"><span style="font-size:38px;">🤫</span><b class="fd" style="font-size:22px;">3. Silent YES / NO Game!</b><span class="fd" style="background:#d97706;color:#fff;padding:3px 13px;border-radius:999px;font-size:13px;font-weight:900;">12 min</span></button>
          <button class="card" onclick="goTo(4)" style="border-color:#059669;gap:6px;"><span style="font-size:38px;">✏️</span><b class="fd" style="font-size:22px;">4. Draw &amp; Label Your Park!</b><span class="fd" style="background:#059669;color:#fff;padding:3px 13px;border-radius:999px;font-size:13px;font-weight:900;">25 min</span></button>
        </div>
      </section>

      <!-- SLIDE 2: 12 GIANT SPOTLIGHT PARK FLASHCARDS -->
      <section class="slide" data-step="2. 12 Park Flashcards!" data-target="10 min · Tap to Zoom!">
        <div class="banner" style="background:#e0f2fe;border-color:#0284c7;"><h2 class="fd" style="font-size:20px;color:#0c4a6e;">🌳 Tap Any Park Card to Zoom BIG &amp; Elicit! (Cambridge Starters)</h2></div>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);gap:8px;flex:1;min-height:0;">{fc_html}</div>
      </section>

      <!-- SLIDE 3: 6 PARK ACTION VERBS (-ING!) -->
      <section class="slide" data-step="3. Park Action Verbs (-ing)!" data-target="7 min · Tap &amp; Mime!">
        <div class="banner" style="background:#eef2ff;border-color:#4f46e5;"><h2 class="fd" style="font-size:20px;color:#1e1b4b;">🏃 Park Actions (-ing)! Tap Any Card to Hear &amp; Mime!</h2></div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:10px;flex:1;min-height:0;">{verbs_html}</div>
      </section>

      <!-- SLIDE 4: CALM SILENT YES / NO CARD GAME -->
      <section class="slide" data-step="4. Silent YES / NO Game!" data-target="12 min · Hold Up Cards!">
        <div class="banner" style="background:#fef3c7;border-color:#f59e0b;">
          <h2 class="fd" style="font-size:20px;color:#78350f;">🤫 Silent Game: Hold Up YES or NO! (<span id="yn-num">1</span> / 8)</h2>
          <div style="display:flex;gap:7px;">
            <button onclick="prevYN()" class="fd" style="background:#e2e8f0;font-weight:900;font-size:14px;padding:5px 12px;border-radius:9px;">◀ Prev</button>
            <button onclick="revYN()" class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:14px;padding:5px 14px;border-radius:9px;">👁️ Reveal Answer!</button>
            <button onclick="nextYN()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:14px;padding:5px 14px;border-radius:9px;">Next ▶</button>
          </div>
        </div>
        <div id="yn-card" class="card" style="flex:1;border-color:#f59e0b;gap:14px;padding:18px;">
          <div id="yn-ico" style="font-size:84px;line-height:1;">🚴</div>
          <div id="yn-stmt" class="fd" style="font-size:38px;font-weight:900;color:#1e1b4b;">"She is riding a bike!"</div>
          <div id="yn-ans" class="fd" style="font-size:28px;font-weight:900;min-height:42px;color:#059669;"></div>
        </div>
        <div class="banner" style="justify-content:center;"><span class="fd" style="font-size:17px;font-weight:900;color:#065f46;">📝 Write big <b>YES</b> on one side of paper &amp; <b>NO</b> on the other → Hold it up SILENTLY!</span></div>
      </section>

      <!-- SLIDE 5: 22-MIN CALM CRAFT — DRAW & LABEL YOUR PARK SCENE! -->
      <section class="slide" data-step="5. Craft: Draw &amp; Label YOUR Park!" data-target="22 min · Quiet Craft!">
        <div class="banner">
          <h2 class="fd" style="font-size:20px;color:#065f46;">✏️ Draw &amp; Label YOUR Park Scene! (5 Labels + 1 Sentence!)</h2>
          <div class="pill-box"><span>⏱️</span><span id="cr-disp" class="fd" style="font-weight:900;font-size:17px;width:54px;text-align:center;">20:00</span><button id="cr-btn" onclick="toggleCr()" class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:12.5px;padding:4px 10px;border-radius:8px;">Start 20m</button><button onclick="resetCr()" style="background:#e2e8f0;font-weight:900;font-size:12px;padding:4px 7px;border-radius:8px;">↺</button></div>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1.35fr;gap:12px;flex:1;min-height:0;">
          <div class="card" style="background:#ecfdf5;border-color:#10b981;justify-content:space-between;padding:12px;"><div class="fd" style="font-size:19.5px;font-weight:900;color:#1e1b4b;text-align:left;line-height:1.55;">1️⃣ <b>DRAW</b> a fun park scene!<br/>2️⃣ <b>LABEL</b> 5+ park things!<br/>3️⃣ <b>WRITE</b> 1 sentence:<br/><span style="color:#059669;">"A dog is running!"</span></div><img src="{gif_uri}" style="width:185px;border-radius:12px;border:3px solid #4f46e5;"/></div>
          <div class="card" style="border-color:#0284c7;justify-content:space-between;padding:10px;gap:8px;">
            <div class="fd" style="background:#0284c7;color:#fff;font-weight:900;font-size:15px;padding:4px 12px;border-radius:8px;width:100%;">PARK WORD BANK (Tap to Hear!)</div>
            <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px;width:100%;">{wb_html}</div>
            <div class="fd" style="background:#eef2ff;border:2px solid #6366f1;border-radius:10px;padding:7px 10px;font-size:15px;font-weight:900;color:#312e81;width:100%;">ACTIONS: riding a bike · throwing a ball · kicking a football · running · flying a kite</div>
          </div>
        </div>
      </section>

      <!-- SLIDE 6: SHOW & GOODBYE -->
      <section class="slide" data-step="6. Show Your Park &amp; Goodbye!" data-target="3 min · Wrap-Up">
        <div class="card" style="flex:1;background:#ecfdf5;border-color:#10b981;gap:12px;"><div style="font-size:52px;">🌳🪁🐕🎉</div><div class="fd" style="font-size:32px;font-weight:900;color:#065f46;">Hold Up Your Park Scene!<br/>"In my park, a ________ is ________ing!"</div></div>
        <div class="audio-bar">
          <span class="fd" style="font-size:14.5px;font-weight:900;color:#fde68a;">🎧 Your Goodbye Song</span>
          <button id="btn-gb" class="song-btn fd" onclick="toggleGB()">▶ Play Goodbye Song</button>
          <button onclick="restartGB()" style="background:#4338ca;color:#fff;font-weight:900;padding:7px 11px;border-radius:9px;">↺</button>
          <div class="scrub" onclick="seekGB(event)"><div id="fill-gb" class="scrub-fill"></div></div>
          <span id="time-gb" class="fd" style="font-weight:900;font-size:13px;min-width:44px;text-align:right;">0:00</span>
        </div>
      </section>
    </main>
    <button class="nav-arrow" onclick="stepSlide(1)">▶</button>
  </div>
</div>

<div id="fc-modal" class="modal-bg" onclick="if(event.target===this)closeFC()">
  <div class="modal-card" onclick="tapFC()" style="text-align:center;min-height:68vh;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;cursor:pointer;position:relative;">
    <button onclick="event.stopPropagation();closeFC()" class="fd" style="position:absolute;top:14px;right:14px;background:#e11d48;color:#fff;font-weight:900;padding:6px 14px;border-radius:10px;">✕ Back</button>
    <img id="fc-img" src="" style="height:48vh;max-width:88%;object-fit:contain;border-radius:14px;"/>
    <div id="fc-lbl" class="fd" style="font-size:50px;font-weight:900;min-height:60px;"></div>
    <div id="fc-hint" class="fd" style="font-size:16px;font-weight:900;color:#4f46e5;background:#eef2ff;padding:5px 16px;border-radius:999px;">👆 Tap card to reveal word!</div>
  </div>
</div>
<div id="notes-modal" class="modal-bg" onclick="if(event.target===this)closeNotes()"><div class="modal-card"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;"><h3 class="fd" style="font-size:20px;color:#065f46;">📋 Teacher Notes</h3><button onclick="closeNotes()" class="fd" style="background:#e11d48;color:#fff;font-weight:900;padding:5px 12px;border-radius:9px;">✕ Close</button></div><p id="notes-body" style="font-size:17px;line-height:1.55;"></p></div></div>
<script>
const NOTES={json.dumps(TEACHER_NOTES)}, FCS={json.dumps(fc_uris)}, YN={json.dumps(yn_js)}, GB_SRC={json.dumps(gb_uri)};
const slides=Array.from(document.querySelectorAll('.slide'));
let cur=0, ynIdx=0, clsSec=0, clsIv=null, clsOn=false, crRem=1200, crIv=null, fcW='', fcR=false;
const drawCls=()=>{{ const e=document.getElementById('cls-clock'); e.textContent=String(Math.floor(clsSec/60)).padStart(2,'0')+':'+String(clsSec%60).padStart(2,'0'); e.style.color=clsSec>=3000?'#dc2626':'#059669'; }};
function startCls(){{ if(clsOn)return; clsOn=true; document.getElementById('cls-dot').style.background='#10b981'; clsIv=setInterval(()=>{{clsSec++;drawCls();}},1000); drawCls(); }}
function toggleCls(){{ if(!clsOn){{startCls();return;}} if(clsIv){{clearInterval(clsIv);clsIv=null;document.getElementById('cls-dot').style.background='#f59e0b';}}else{{document.getElementById('cls-dot').style.background='#10b981';clsIv=setInterval(()=>{{clsSec++;drawCls();}},1000);}} }}
function resetCls(){{ clearInterval(clsIv);clsIv=null;clsSec=0;clsOn=false;document.getElementById('cls-dot').style.background='#94a3b8';document.getElementById('cls-clock').textContent='00:00'; }}
function render(){{ slides.forEach((s,i)=>s.classList.toggle('active',i===cur)); const s=slides[cur]; document.getElementById('top-step').textContent=(cur+1)+' / '+slides.length; document.getElementById('top-title').textContent=s.dataset.step||''; document.getElementById('top-target').textContent=s.dataset.target||''; document.getElementById('notes-body').textContent=NOTES[cur]||''; }}
function goTo(i){{ const n=Math.max(0,Math.min(slides.length-1,i)); if(n!==cur)startCls(); cur=n; render(); }}
function stepSlide(d){{ goTo(cur+d); }}
document.addEventListener('keydown',e=>{{ if(e.key==='ArrowRight')stepSlide(1); if(e.key==='ArrowLeft')stepSlide(-1); if(e.key==='Escape'){{closeNotes();closeFC();}} }});
function openNotes(){{ document.getElementById('notes-modal').classList.add('open'); }} function closeNotes(){{ document.getElementById('notes-modal').classList.remove('open'); }}
function speak(t){{ try{{ if('speechSynthesis'in window){{ window.speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(t); u.lang='en-GB'; u.rate=0.86; window.speechSynthesis.speak(u); }} }}catch(e){{}} }}
function openFC(slug,w,c){{ fcW=w; fcR=false; document.getElementById('fc-img').src=FCS[slug]; document.getElementById('fc-lbl').textContent=''; document.getElementById('fc-lbl').style.color=c; document.getElementById('fc-hint').textContent='👆 Tap card to reveal word!'; document.getElementById('fc-modal').classList.add('open'); }}
function tapFC(){{ if(!fcR){{ fcR=true; document.getElementById('fc-lbl').textContent=fcW; document.getElementById('fc-hint').textContent='✅ Tap again to go back!'; speak(fcW.toLowerCase()); }}else closeFC(); }}
function closeFC(){{ document.getElementById('fc-modal').classList.remove('open'); }}
function renderYN(){{ const q=YN[ynIdx]; document.getElementById('yn-num').textContent=ynIdx+1; document.getElementById('yn-ico').textContent=q.ico; document.getElementById('yn-stmt').textContent='"'+q.st+'"'; document.getElementById('yn-ans').textContent=''; document.getElementById('yn-card').style.background='#fff'; document.getElementById('yn-card').style.borderColor='#f59e0b'; }}
function revYN(){{ const q=YN[ynIdx]; const el=document.getElementById('yn-ans'); el.textContent=(q.yes?'✅ ':'❌ ')+q.corr; el.style.color=q.yes?'#059669':'#dc2626'; document.getElementById('yn-card').style.background=q.yes?'#ecfdf5':'#fef2f2'; document.getElementById('yn-card').style.borderColor=q.yes?'#059669':'#dc2626'; speak(q.corr); }}
function nextYN(){{ ynIdx=(ynIdx+1)%YN.length; renderYN(); }} function prevYN(){{ ynIdx=(ynIdx-1+YN.length)%YN.length; renderYN(); }}
const drawCr=()=>{{ document.getElementById('cr-disp').textContent=String(Math.floor(crRem/60)).padStart(2,'0')+':'+String(crRem%60).padStart(2,'0'); }};
function toggleCr(){{ const b=document.getElementById('cr-btn'); if(crIv){{clearInterval(crIv);crIv=null;b.textContent='Start 20m';return;}} b.textContent='Pause'; crIv=setInterval(()=>{{ if(crRem>0){{crRem--;drawCr();}}else{{clearInterval(crIv);crIv=null;b.textContent='Time!';}} }},1000); }}
function resetCr(){{ clearInterval(crIv);crIv=null;crRem=1200;drawCr();document.getElementById('cr-btn').textContent='Start 20m'; }}
const gbAudio=new Audio(GB_SRC);
gbAudio.addEventListener('timeupdate',()=>{{ const d=gbAudio.duration||1, s=Math.floor(gbAudio.currentTime); document.getElementById('fill-gb').style.width=((gbAudio.currentTime/d)*100)+'%'; document.getElementById('time-gb').textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0'); }});
gbAudio.addEventListener('ended',()=>{{ document.getElementById('btn-gb').textContent='▶ Play Goodbye Song'; }});
function toggleGB(){{ if(gbAudio.paused){{gbAudio.play();document.getElementById('btn-gb').textContent='⏸ Pause';}}else{{gbAudio.pause();document.getElementById('btn-gb').textContent='▶ Play Goodbye Song';}} }}
function restartGB(){{ gbAudio.currentTime=0;gbAudio.play();document.getElementById('btn-gb').textContent='⏸ Pause'; }}
function seekGB(e){{ const r=e.currentTarget.getBoundingClientRect(); gbAudio.currentTime=((e.clientX-r.left)/r.width)*(gbAudio.duration||0); }}
renderYN(); render();
</script></body></html>"""
    out = BASE_DIR / "Class_IV_C_Unit2_Fun_In_The_Park_OFFLINE.html"
    out.write_text(html, encoding="utf-8")
    print(f"Created {out.name} ({out.stat().st_size/(1024*1024):.2f} MB)")


if __name__ == "__main__":
    build_html()
