"""Build interactive offline HTML5 deck for Year 2 Christmas Special (Classes 2A & 2C · 55 min)."""

import base64
import json
from pathlib import Path
from xmas_data import ASSETS, BASE_DIR, FROSTY_RECAP, STILLS_DIR, TEACHER_NOTES


def b64(path: Path, mime: str) -> str:
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def build_html():
    gb_uri = b64(ASSETS / "goodbye_chant.mp3", "audio/mpeg")
    stills = {fn: b64(STILLS_DIR / fn, "image/jpeg") for fn, *_ in FROSTY_RECAP}
    recap_js = json.dumps([
        {"img": stills[fn], "title": t, "q": q, "ans": a, "col": c}
        for fn, t, q, a, c in FROSTY_RECAP
    ])
    recap_cards = "".join(
        f'<button class="card" id="rc-{i}" onclick="openRecap({i})" style="border-color:{c};padding:6px;gap:5px;">'
        f'<img src="{stills[fn]}" alt="Frosty scene {i+1}" style="height:140px;width:100%;object-fit:cover;border-radius:10px;"/>'
        f'<span class="rc-lbl fd" style="background:{c};color:#fff;font-size:14px;font-weight:900;padding:3px 13px;border-radius:999px;">👆 Scene {i+1}</span></button>'
        for i, (fn, _t, _q, _a, c) in enumerate(FROSTY_RECAP)
    )

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
<title>Year 2 English · Christmas Special (2A &amp; 2C)</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}}
html,body{{width:100%;height:100%;overflow:hidden;font-family:'Trebuchet MS','Comic Sans MS',system-ui,sans-serif;background:#1e1b4b;color:#0f172a;user-select:none}}
.fd{{font-family:'Fredoka','Comic Sans MS','Trebuchet MS',sans-serif}}
button{{cursor:pointer;font-family:inherit;border:none;transition:transform .1s}} button:active{{transform:scale(.97)}}
.shell{{width:100vw;height:100vh;display:flex;flex-direction:column;background:linear-gradient(135deg,#fffbeb 0%,#e0f2fe 55%,#fdf2f8 100%)}}
.topbar{{height:50px;background:#fff;border-bottom:3px solid #f59e0b;display:flex;align-items:center;justify-content:space-between;padding:0 12px;gap:8px;flex-shrink:0}}
.top-l,.top-r{{display:flex;align-items:center;gap:8px}}
.step-pill{{background:#4f46e5;color:#fff;font-weight:900;font-size:13px;padding:4px 10px;border-radius:999px}}
.stage-wrap{{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:8px 10px;gap:10px}}
.nav-arrow{{width:54px;height:130px;border-radius:18px;background:#4f46e5;color:#fff;font-size:28px;font-weight:900;box-shadow:0 6px 14px rgba(30,27,75,.28);flex-shrink:0}}
.stage{{flex:1;height:100%;max-width:1180px;background:rgba(255,255,255,.96);border:4px solid #fbbf24;border-radius:22px;position:relative;overflow:hidden}}
.slide{{position:absolute;inset:0;padding:12px 16px;display:none;flex-direction:column;gap:9px;overflow:hidden}}
.slide.active{{display:flex}}
.banner{{background:#fef3c7;border:2.5px solid #f59e0b;border-radius:14px;padding:7px 14px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-shrink:0}}
.card{{background:#fff;border:3px solid #cbd5e1;border-radius:16px;padding:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;min-height:0}}
.vid-area{{flex:1;min-height:0;background:#0f172a;border-radius:16px;border:3px solid #fbbf24;overflow:hidden;display:flex;align-items:center;justify-content:center}}
.vid-area video{{width:100%;height:100%;object-fit:contain;display:block}}
.pill-box{{display:flex;align-items:center;gap:6px;background:#fff;border:2.5px solid #cbd5e1;border-radius:11px;padding:3px 9px}}
.choice-btn{{background:#f8fafc;border:4px solid #94a3b8;border-radius:18px;font-size:24px;font-weight:900;color:#1e1b4b;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:10px}}
.load-lbl{{background:#4f46e5;color:#fff;font-weight:900;font-size:12.5px;padding:5px 12px;border-radius:9px;cursor:pointer}}
.audio-bar{{display:flex;align-items:center;gap:10px;background:#1e1b4b;color:#fff;padding:8px 14px;border-radius:14px;flex-shrink:0}}
.song-btn{{background:#10b981;color:#fff;font-weight:900;font-size:14px;padding:6px 14px;border-radius:10px}}
.scrub{{flex:1;height:10px;background:#475569;border-radius:999px;overflow:hidden;cursor:pointer}}
.scrub-fill{{height:100%;width:0;background:#fbbf24}}
.modal-bg{{position:fixed;inset:0;background:rgba(15,23,42,.78);display:none;align-items:center;justify-content:center;z-index:90;padding:20px}}
.modal-bg.open{{display:flex}}
.modal-card{{background:#fff;border:4px solid #4f46e5;border-radius:22px;max-width:860px;width:92%;padding:18px 22px}}
</style>
</head>
<body>
<div class="shell">
  <header class="topbar">
    <div class="top-l">
      <button onclick="goTo(0)" class="step-pill fd">⛄ Plan</button>
      <span id="top-step" class="step-pill fd" style="background:#f59e0b;color:#0f172a;">1 / 7</span>
      <span id="top-title" class="fd" style="font-weight:900;font-size:15px;color:#1e1b4b;">1. Lesson Plan (55 Min)</span>
    </div>
    <div class="top-r">
      <div class="pill-box" style="background:#eef2ff;border-color:#6366f1;padding:3px 8px;">
        <span id="cls-dot" style="width:9px;height:9px;border-radius:50%;background:#94a3b8;display:inline-block;"></span>
        <button id="cls-clock" onclick="toggleCls()" class="fd" style="background:transparent;font-weight:900;font-size:14px;min-width:46px;">00:00</button>
        <button onclick="resetCls()" style="background:#e2e8f0;font-weight:900;font-size:11px;padding:2px 6px;border-radius:6px;">↺</button>
      </div>
      <span id="top-target" class="fd" style="font-size:13px;font-weight:900;color:#475569;background:#f1f5f9;padding:4px 10px;border-radius:999px;">Year 2 · 2A &amp; 2C</span>
      <button onclick="openNotes()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:13px;padding:5px 12px;border-radius:10px;">📋 Notes</button>
    </div>
  </header>

  <div class="stage-wrap">
    <button class="nav-arrow" onclick="stepSlide(-1)">◀</button>
    <main class="stage">
      <!-- S1: PLAN -->
      <section class="slide active" data-step="1. Lesson Plan (55 Min)" data-target="Year 2 · 2A &amp; 2C">
        <div class="banner"><h1 class="fd" style="font-size:22px;color:#1e1b4b;">🎄⛄ Year 2 English: Christmas Special!</h1><span class="fd" style="background:#db2777;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;">55 Min</span></div>
        <div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:12px;flex:1;min-height:0;">
          <button class="card" onclick="goTo(1)" style="border-color:#f59e0b;gap:6px;"><span style="font-size:40px;">👋</span><b class="fd" style="font-size:21px;">1. Hello &amp; Weather</b><span class="fd" style="background:#f59e0b;color:#fff;padding:3px 14px;border-radius:999px;font-size:13px;font-weight:900;">5 min</span></button>
          <button class="card" onclick="goTo(2)" style="border-color:#0284c7;gap:6px;"><span style="font-size:40px;">🎵</span><b class="fd" style="font-size:21px;">2. We Wish You a Merry Christmas</b><span class="fd" style="background:#0284c7;color:#fff;padding:3px 14px;border-radius:999px;font-size:13px;font-weight:900;">5 min</span></button>
          <button class="card" onclick="goTo(3)" style="border-color:#db2777;gap:6px;"><span style="font-size:40px;">💃</span><b class="fd" style="font-size:21px;">3. Miss Linky Dance!</b><span class="fd" style="background:#db2777;color:#fff;padding:3px 14px;border-radius:999px;font-size:13px;font-weight:900;">10 min</span></button>
          <button class="card" onclick="goTo(4)" style="border-color:#059669;gap:6px;"><span style="font-size:40px;">⛄</span><b class="fd" style="font-size:21px;">4. Frosty the Snowman + Recap!</b><span class="fd" style="background:#059669;color:#fff;padding:3px 14px;border-radius:999px;font-size:13px;font-weight:900;">30 min</span></button>
        </div>
      </section>

      <!-- S2: HELLO & WEATHER -->
      <section class="slide" data-step="2. Hello &amp; Weather!" data-target="5 min · Tap to Hear!">
        <div class="banner"><h2 class="fd" style="font-size:21px;color:#1e1b4b;">👋 Hello! How are you? · What's the weather?</h2><span class="fd" style="background:#f59e0b;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;">5 min</span></div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;flex:1;min-height:0;">
          <div style="display:grid;grid-template-rows:repeat(3,1fr);gap:9px;">
            <button class="choice-btn" onclick="speak('I am happy!')" style="border-color:#10b981;background:#ecfdf5;"><span>😊 I'm happy!</span></button>
            <button class="choice-btn" onclick="speak('I am great!')" style="border-color:#f59e0b;background:#fffbeb;"><span>🤩 I'm great!</span></button>
            <button class="choice-btn" onclick="speak('I am sleepy!')" style="border-color:#6366f1;background:#eef2ff;"><span>😴 I'm sleepy!</span></button>
          </div>
          <div style="display:grid;grid-template-rows:repeat(3,1fr);gap:9px;">
            <button class="choice-btn" onclick="speak('It is sunny!')" style="border-color:#f59e0b;background:#fef3c7;"><span>☀️ It's sunny!</span></button>
            <button class="choice-btn" onclick="speak('It is cold!')" style="border-color:#3b82f6;background:#eff6ff;"><span>🥶 It's cold!</span></button>
            <button class="choice-btn" onclick="speak('It is snowy!')" style="border-color:#0284c7;background:#e0f2fe;"><span>❄️ It's snowy!</span></button>
          </div>
        </div>
      </section>

      <!-- S3: WE WISH YOU A MERRY CHRISTMAS -->
      <section class="slide" data-step="3. We Wish You a Merry Christmas!" data-target="5 min · Sing!">
        <div class="banner">
          <h2 class="fd" style="font-size:20px;color:#1e1b4b;">🎵 We Wish You a Merry Christmas!</h2>
          <label class="load-lbl fd">📂 Load Video<input type="file" accept="video/*" style="display:none;" onchange="loadVid(event,'v-xmas')"/></label>
        </div>
        <div class="vid-area"><video id="v-xmas" controls playsinline preload="metadata" src="we_wish_you.mp4" onplay="startCls()"></video></div>
      </section>

      <!-- S4: MISS LINKY CHRISTMAS FREEZE DANCE -->
      <section class="slide" data-step="4. Miss Linky Christmas Freeze Dance!" data-target="10 min · Dance!">
        <div class="banner">
          <h2 class="fd" style="font-size:20px;color:#1e1b4b;">💃 Miss Linky: Christmas Freeze Dance!</h2>
          <label class="load-lbl fd" style="background:#db2777;">📂 Load Freeze Dance (.mp4)<input type="file" accept="video/*" style="display:none;" onchange="loadVid(event,'v-dance')"/></label>
        </div>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;flex-shrink:0;">
          <button class="card" onclick="speak('Santa Boogie!')" style="padding:6px;border-color:#ef4444;"><b>🎅 Santa Boogie</b></button>
          <button class="card" onclick="speak('Reindeer Gallop!')" style="padding:6px;border-color:#92400e;"><b>🦌 Reindeer Gallop</b></button>
          <button class="card" onclick="speak('Elf Dance!')" style="padding:6px;border-color:#16a34a;"><b>🧝 Elf Dance</b></button>
          <button class="card" onclick="speak('Snowman Shuffle!')" style="padding:6px;border-color:#0284c7;"><b>⛄ Snowman Shuffle</b></button>
        </div>
        <div class="vid-area"><video id="v-dance" controls playsinline preload="metadata" src="miss_linky_christmas.mp4" onplay="startCls()"></video></div>
      </section>

      <!-- S5: FROSTY THE SNOWMAN -->
      <section class="slide" data-step="5. Frosty the Snowman (1969)" data-target="25 min · Movie!">
        <div class="banner">
          <h2 class="fd" style="font-size:20px;color:#1e1b4b;">⛄ Frosty the Snowman (1969)</h2>
          <label class="load-lbl fd" style="background:#059669;">📂 Load Frosty (.mp4)<input type="file" accept="video/*" style="display:none;" onchange="loadVid(event,'v-frosty')"/></label>
        </div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;flex-shrink:0;">
          <button class="card" onclick="speak('Hat! Touch your head!')" style="padding:6px;border-color:#6366f1;"><b>🎩 HAT → Touch head</b></button>
          <button class="card" onclick="speak('Snow! Wiggle your fingers!')" style="padding:6px;border-color:#0284c7;"><b>❄️ SNOW → Wiggle fingers</b></button>
          <button class="card" onclick="speak('Frosty! Hug yourself!')" style="padding:6px;border-color:#f59e0b;"><b>⛄ FROSTY → Hug yourself</b></button>
        </div>
        <div class="vid-area"><video id="v-frosty" controls playsinline preload="metadata" src="frosty_the_snowman.mp4" onplay="startCls()"></video></div>
      </section>

      <!-- S6: FROSTY PICTURE RECAP (5 STILLS — GIANT SPOTLIGHT!) -->
      <section class="slide" data-step="6. Frosty Recap: Happy or Sad?" data-target="5 min · Tap to Zoom!">
        <div class="banner" style="background:#eef2ff;border-color:#4f46e5;">
          <h2 class="fd" style="font-size:20px;color:#1e1b4b;">⛄ Frosty Story Recap! Tap a Picture — Happy 😊 or Sad 😢?</h2>
          <span class="fd" style="background:#4f46e5;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;font-size:12.5px;">5 Movie Moments</span>
        </div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:10px;flex:1;min-height:0;">{recap_cards}</div>
      </section>

      <!-- S7: WRAP-UP & GOODBYE SONG -->
      <section class="slide" data-step="7. Did You Like Frosty? + Goodbye!" data-target="5 min · Merry Christmas!">
        <div class="banner"><h2 class="fd" style="font-size:21px;color:#1e1b4b;">⭐ Did you like Frosty? · Merry Christmas! 🎄</h2><button onclick="resetVotes()" class="fd" style="background:#e2e8f0;color:#1e1b4b;font-weight:900;font-size:12px;padding:4px 10px;border-radius:8px;">↺ Reset Votes</button></div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;flex:1;min-height:0;">
          <button class="choice-btn" onclick="vote('yes')" style="border-color:#16a34a;background:#f0fdf4;"><span style="font-size:62px;">👍</span><span>YES! Happy!</span><span id="v-yes" class="fd" style="background:#16a34a;color:#fff;padding:3px 16px;border-radius:999px;font-size:20px;">0</span></button>
          <button class="choice-btn" onclick="vote('no')" style="border-color:#ef4444;background:#fef2f2;"><span style="font-size:62px;">👎</span><span>NO! Sad!</span><span id="v-no" class="fd" style="background:#ef4444;color:#fff;padding:3px 16px;border-radius:999px;font-size:20px;">0</span></button>
        </div>
        <div class="audio-bar">
          <span class="fd" style="font-size:14.5px;font-weight:900;color:#fde68a;">🎵 Goodbye Song</span>
          <button id="btn-gb" class="song-btn fd" onclick="toggleGB()">▶ Play Goodbye Song</button>
          <button onclick="restartGB()" style="background:#4338ca;color:#fff;font-weight:900;padding:6px 10px;border-radius:9px;">↺</button>
          <div class="scrub" onclick="seekGB(event)"><div id="fill-gb" class="scrub-fill"></div></div>
          <span id="time-gb" class="fd" style="font-weight:900;font-size:13px;min-width:44px;text-align:right;">0:00</span>
        </div>
      </section>
    </main>
    <button class="nav-arrow" onclick="stepSlide(1)">▶</button>
  </div>
</div>

<!-- FROSTY RECAP SPOTLIGHT MODAL -->
<div id="rc-modal" class="modal-bg" onclick="if(event.target===this)this.classList.remove('open')">
  <div class="modal-card" onclick="tapRecap()" style="text-align:center;display:flex;flex-direction:column;align-items:center;gap:12px;cursor:pointer;position:relative;">
    <button onclick="event.stopPropagation();document.getElementById('rc-modal').classList.remove('open')" class="fd" style="position:absolute;top:12px;right:12px;background:#e11d48;color:#fff;font-weight:900;padding:5px 12px;border-radius:9px;">✕ Back</button>
    <img id="rc-img" src="" alt="" style="max-width:95%;height:52vh;object-fit:contain;border-radius:14px;border:3px solid #f59e0b;"/>
    <div id="rc-q" class="fd" style="font-size:24px;font-weight:900;color:#1e1b4b;"></div>
    <div id="rc-ans" class="fd" style="font-size:38px;font-weight:900;display:none;"></div>
    <div id="rc-hint" class="fd" style="font-size:15px;font-weight:900;color:#4f46e5;background:#eef2ff;padding:4px 16px;border-radius:999px;">👆 Tap to reveal answer!</div>
  </div>
</div>

<!-- TEACHER NOTES MODAL -->
<div id="notes-bg" class="modal-bg" onclick="if(event.target===this)closeNotes()">
  <div class="modal-card">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;"><h2 class="fd" style="color:#4f46e5;">📋 Teacher Notes (2A &amp; 2C)</h2><button onclick="closeNotes()" class="step-pill fd" style="background:#e11d48;padding:5px 14px;">✕ Close</button></div>
    <p id="notes-body" style="font-size:17px;line-height:1.6;"></p>
  </div>
</div>

<script>
const NOTES = {json.dumps(TEACHER_NOTES)};
const RECAP = {recap_js};
const GB_SRC = {json.dumps(gb_uri)};
const slides = Array.from(document.querySelectorAll('.slide'));
let cur = 0, sec = 0, tmr = null, clsOn = false, rcIdx = 0, rcRev = false, vYes = 0, vNo = 0;

function startCls(){{ if(clsOn)return; clsOn=true; document.getElementById('cls-dot').style.background='#10b981'; tmr=setInterval(()=>{{sec++;drawClk();}},1000); }}
function drawClk(){{ document.getElementById('cls-clock').textContent=String(Math.floor(sec/60)).padStart(2,'0')+':'+String(sec%60).padStart(2,'0'); }}
function toggleCls(){{ if(!clsOn){{startCls();return;}} if(tmr){{clearInterval(tmr);tmr=null;document.getElementById('cls-dot').style.background='#f59e0b';}}else{{document.getElementById('cls-dot').style.background='#10b981';tmr=setInterval(()=>{{sec++;drawClk();}},1000);}} }}
function resetCls(){{ clearInterval(tmr);tmr=null;sec=0;clsOn=false;drawClk();document.getElementById('cls-dot').style.background='#94a3b8'; }}
function goTo(i){{
  const n = Math.max(0, Math.min(slides.length - 1, i)); if(n !== cur) startCls(); cur = n;
  slides.forEach((s, idx) => s.classList.toggle('active', idx === cur));
  ['v-xmas','v-dance','v-frosty'].forEach(id=>{{const v=document.getElementById(id);if(v&&!v.paused)v.pause();}});
  document.getElementById('top-step').textContent = (cur + 1) + ' / ' + slides.length;
  document.getElementById('top-title').textContent = slides[cur].dataset.step || '';
  document.getElementById('top-target').textContent = slides[cur].dataset.target || '';
  document.getElementById('notes-body').textContent = NOTES[cur] || '';
}}
function stepSlide(d){{ goTo(cur + d); }}
function openNotes(){{ document.getElementById('notes-bg').classList.add('open'); }}
function closeNotes(){{ document.getElementById('notes-bg').classList.remove('open'); }}
document.addEventListener('keydown', e => {{ if(e.key==='ArrowRight')stepSlide(1); if(e.key==='ArrowLeft')stepSlide(-1); if(e.key==='Escape'){{closeNotes();document.getElementById('rc-modal').classList.remove('open');}} }});
function speak(t){{ try{{ if('speechSynthesis' in window){{ speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(t); u.lang='en-GB'; u.rate=0.88; speechSynthesis.speak(u); }} }}catch(e){{}} }}
function loadVid(ev, id){{ const f=ev.target.files[0]; if(!f)return; const v=document.getElementById(id); v.src=URL.createObjectURL(f); v.play(); }}

function openRecap(i){{
  rcIdx=i; rcRev=false; const r=RECAP[i];
  document.getElementById('rc-img').src=r.img; document.getElementById('rc-q').textContent=r.q;
  const a=document.getElementById('rc-ans'); a.style.display='none'; a.style.color=r.col;
  document.getElementById('rc-hint').style.display='block';
  document.getElementById('rc-modal').classList.add('open'); speak(r.q);
}}
function tapRecap(){{
  const r=RECAP[rcIdx];
  if(!rcRev){{ rcRev=true; const a=document.getElementById('rc-ans'); a.textContent=r.ans; a.style.display='block'; document.getElementById('rc-hint').style.display='none';
    const card=document.getElementById('rc-'+rcIdx); if(card) card.querySelector('.rc-lbl').textContent=r.ans;
    speak(r.ans.replace(/[^a-zA-Z !]/g,''));
  }} else document.getElementById('rc-modal').classList.remove('open');
}}
function vote(w){{ if(w==='yes'){{vYes++;document.getElementById('v-yes').textContent=vYes;speak('Yes! Happy!');}}else{{vNo++;document.getElementById('v-no').textContent=vNo;speak('No! Sad!');}} }}
function resetVotes(){{ vYes=0;vNo=0;document.getElementById('v-yes').textContent='0';document.getElementById('v-no').textContent='0'; }}

const gb=new Audio(GB_SRC);
gb.addEventListener('timeupdate',()=>{{ const d=gb.duration||1, s=Math.floor(gb.currentTime); document.getElementById('fill-gb').style.width=((gb.currentTime/d)*100)+'%'; document.getElementById('time-gb').textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0'); }});
gb.addEventListener('ended',()=>{{ document.getElementById('btn-gb').textContent='▶ Play Goodbye Song'; }});
function toggleGB(){{ if(gb.paused){{gb.play();document.getElementById('btn-gb').textContent='⏸ Pause';}}else{{gb.pause();document.getElementById('btn-gb').textContent='▶ Play Goodbye Song';}} }}
function restartGB(){{ gb.currentTime=0;gb.play();document.getElementById('btn-gb').textContent='⏸ Pause'; }}
function seekGB(e){{ const r=e.currentTarget.getBoundingClientRect(); gb.currentTime=((e.clientX-r.left)/r.width)*(gb.duration||0); }}
goTo(0);
</script>
</body></html>"""
    out = BASE_DIR / "Year2_Christmas_Special_2A_2C.html"
    out.write_text(html, encoding="utf-8")
    print(f"Saved HTML ({out.stat().st_size / 1024:.1f} KB): {out}")


if __name__ == "__main__":
    build_html()
