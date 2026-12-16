"""Assemble unified 100% offline 2-Hour Class III A HTML5 deck (zero CDN, auto-start count-up clock)."""

import base64
import json
from pathlib import Path

from iiia2h_data import ASSETS, BASE_DIR, MISSING_WORDS, TEACHER_NOTES
from iiia2h_slides import build_slides


def to_uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def build_html():
    u = {
        "hello": to_uri(ASSETS / "hello_song.mp4", "video/mp4"),
        "doc": to_uri(ASSETS / "doctor_doctor.mp4", "video/mp4"),
        "hs": to_uri(ASSETS / "head_shoulders.mp4", "video/mp4"),
        "t2mp3": to_uri(ASSETS / "track2_classroom.mp3", "audio/mpeg"),
        "gb": to_uri(ASSETS / "goodbye_chant.mp3", "audio/mpeg"),
        "rasp": to_uri(ASSETS / "raspberry.png", "image/png"),
        "gif": to_uri(ASSETS / "notebook_write.gif", "image/gif"),
        "t2b": to_uri(ASSETS / "track2_blank.jpg", "image/jpeg"),
        "t2a": to_uri(ASSETS / "track2_answers.jpg", "image/jpeg"),
        "rob": to_uri(ASSETS / "robot_parts.jpg", "image/jpeg"),
    }
    slides_html = build_slides(u)
    mg_payload = [{"w": w, "g": g, "ico": ico} for w, g, ico in MISSING_WORDS]

    html = f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
<title>Class III A · 2-Hour Combined — Spelling, Track 2, Secret Message &amp; Robot!</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent;}}
html,body{{width:100%;height:100%;overflow:hidden;font-family:'Trebuchet MS','Comic Sans MS',system-ui,sans-serif;background:#1e1b4b;color:#0f172a;user-select:none;}}
.fd{{font-family:'Fredoka','Comic Sans MS','Trebuchet MS',sans-serif;}} button{{cursor:pointer;font-family:inherit;border:none;}}
.shell{{width:100vw;height:100vh;display:flex;flex-direction:column;background:linear-gradient(135deg,#fffbeb 0%,#fef3c7 50%,#e0f2fe 100%);}}
.topbar{{height:50px;background:#fff;border-bottom:3px solid #f59e0b;display:flex;align-items:center;justify-content:space-between;padding:0 12px;gap:8px;flex-shrink:0;}}
.top-l,.top-r{{display:flex;align-items:center;gap:8px;}} .step-pill{{background:#4f46e5;color:#fff;font-weight:900;font-size:13px;padding:4px 10px;border-radius:999px;}}
.stage-wrap{{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:8px 10px;gap:10px;}}
.nav-arrow{{width:54px;height:128px;border-radius:18px;background:#4f46e5;color:#fff;font-size:28px;font-weight:900;flex-shrink:0;}}
.stage{{flex:1;height:100%;max-width:1180px;background:rgba(255,255,255,.95);border:4px solid #fbbf24;border-radius:22px;position:relative;overflow:hidden;}}
.slide{{position:absolute;inset:0;padding:11px 15px;display:none;flex-direction:column;gap:8px;overflow:hidden;}} .slide.active{{display:flex;}}
.banner{{background:#fef3c7;border:2.5px solid #f59e0b;border-radius:14px;padding:5px 12px;display:flex;align-items:center;justify-content:space-between;gap:8px;flex-shrink:0;}}
.g2{{display:grid;grid-template-columns:1fr 1fr;gap:10px;flex:1;min-height:0;}}
.card{{background:#fff;border:3px solid #cbd5e1;border-radius:16px;padding:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;min-height:0;}}
.wbtn,.tbtn{{background:#fff;border:2.5px solid #cbd5e1;border-radius:10px;padding:3px 7px;display:flex;flex-direction:column;align-items:center;font-weight:900;}}
.wbtn.on,.tbtn.on{{background:#fef3c7;border-color:#f59e0b;}}
.ltr-slot{{min-width:42px;height:54px;border-radius:11px;border:3px solid #6366f1;background:#fff;display:inline-flex;align-items:center;justify-content:center;font-size:30px;font-weight:900;padding:0 5px;}}
.ltr-slot.gap{{background:#fef3c7;border:3px dashed #d97706;color:#d97706;}} .ltr-slot.gap.rev{{background:#d1fae5;border:3px solid #059669;color:#065f46;}}
.pill-box{{display:flex;align-items:center;gap:6px;background:#fff;border:2.5px solid #cbd5e1;border-radius:11px;padding:3px 8px;}}
.vid-bar,.audio-bar{{display:flex;align-items:center;gap:10px;background:#1e1b4b;color:#fff;border-radius:14px;padding:7px 13px;flex-shrink:0;}}
.vid-box{{width:146px;height:82px;border-radius:10px;overflow:hidden;border:2.5px solid #fbbf24;background:#000;flex-shrink:0;}}
.vid-box video{{width:100%;height:100%;object-fit:contain;display:block;}}
.vid-box.expanded{{position:fixed;inset:58px 26px 26px 26px;width:auto;height:auto;z-index:80;border:5px solid #fbbf24;box-shadow:0 0 0 9999px rgba(15,23,42,.82);}}
.song-btn{{background:#10b981;color:#fff;font-weight:900;font-size:14px;padding:7px 13px;border-radius:10px;}}
.scrub{{flex:1;height:11px;background:#475569;border-radius:999px;overflow:hidden;cursor:pointer;}} .scrub-fill{{height:100%;width:0%;background:#fbbf24;}}
.modal-bg{{position:fixed;inset:0;background:rgba(15,23,42,.65);display:none;align-items:center;justify-content:center;z-index:90;}} .modal-bg.open{{display:flex;}}
.modal-card{{background:#fff;border:4px solid #4f46e5;border-radius:20px;max-width:680px;width:92%;padding:18px 22px;}}
</style></head><body>
<div class="shell">
  <header class="topbar">
    <div class="top-l"><button onclick="goTo(0)" class="step-pill fd">🏠 Plan</button><span id="top-step" class="step-pill fd" style="background:#f59e0b;color:#0f172a;">1 / 11</span><span id="top-title" class="fd" style="font-weight:900;font-size:15px;color:#1e1b4b;">Class III A · 2-Hour Plan!</span></div>
    <div class="top-r">
      <div class="pill-box" style="background:#eef2ff;border-color:#6366f1;padding:3px 8px;"><span id="cls-dot" style="width:9px;height:9px;border-radius:50%;background:#94a3b8;display:inline-block;"></span><button id="cls-clock" onclick="toggleCls()" class="fd" style="background:transparent;font-weight:900;font-size:14px;min-width:46px;">00:00</button><button onclick="resetCls()" style="background:#e2e8f0;font-weight:900;font-size:11px;padding:2px 6px;border-radius:6px;">↺</button></div>
      <span id="top-target" class="fd" style="font-size:13px;font-weight:900;color:#475569;background:#f1f5f9;padding:4px 10px;border-radius:999px;">Thu 17 Dec · 2 Hrs</span>
      <button onclick="openNotes()" class="fd" style="background:#4f46e5;color:#fff;font-weight:900;font-size:13px;padding:5px 12px;border-radius:10px;">📋 Notes</button>
    </div>
  </header>
  <div class="stage-wrap">
    <button class="nav-arrow" onclick="stepSlide(-1)">◀</button>
    <main class="stage">{slides_html}</main>
    <button class="nav-arrow" onclick="stepSlide(1)">▶</button>
  </div>
</div>
<div id="sim-modal" class="modal-bg" onclick="this.classList.remove('open')"><div class="modal-card" style="text-align:center;display:flex;flex-direction:column;align-items:center;gap:12px;"><div id="sim-ico" style="font-size:96px;line-height:1;"></div><div id="sim-w" class="fd" style="font-size:50px;font-weight:900;"></div><div id="sim-cmd" class="fd" style="font-size:25px;font-weight:900;color:#059669;"></div></div></div>
<div id="notes-modal" class="modal-bg" onclick="if(event.target===this)closeNotes()"><div class="modal-card"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;"><h3 class="fd" style="font-size:20px;color:#312e81;">📋 Teacher Notes</h3><button onclick="closeNotes()" class="fd" style="background:#e11d48;color:#fff;font-weight:900;padding:5px 12px;border-radius:9px;">✕ Close</button></div><p id="notes-body" style="font-size:17px;line-height:1.55;"></p></div></div>
<script>
const NOTES={json.dumps(TEACHER_NOTES)}, MG={json.dumps(mg_payload)}, RASP={json.dumps(u['rasp'])}, T2_SRC={json.dumps(u['t2mp3'])}, GB_SRC={json.dumps(u['gb'])};
const slides=Array.from(document.querySelectorAll('.slide')), DIST=['a','e','i','o','u','r','s','t','l','n','p','c','k','y','b'];
let cur=0, clsSec=0, clsIv=null, clsOn=false, curSky='sunny', curTemp='cold', mgIdx=0, mgLen=30, mgRem=30, mgIv=null, t2Pic=false, secOn=false, crRem=1500, crIv=null;
const drawCls=()=>{{ const e=document.getElementById('cls-clock'); e.textContent=String(Math.floor(clsSec/60)).padStart(2,'0')+':'+String(clsSec%60).padStart(2,'0'); e.style.color=clsSec>=6600?'#dc2626':'#059669'; }};
function startCls(){{ if(clsOn)return; clsOn=true; document.getElementById('cls-dot').style.background='#10b981'; clsIv=setInterval(()=>{{clsSec++;drawCls();}},1000); drawCls(); }}
function toggleCls(){{ if(!clsOn){{startCls();return;}} if(clsIv){{clearInterval(clsIv);clsIv=null;document.getElementById('cls-dot').style.background='#f59e0b';}}else{{document.getElementById('cls-dot').style.background='#10b981';clsIv=setInterval(()=>{{clsSec++;drawCls();}},1000);}} }}
function resetCls(){{ clearInterval(clsIv);clsIv=null;clsSec=0;clsOn=false;document.getElementById('cls-dot').style.background='#94a3b8';document.getElementById('cls-clock').textContent='00:00'; }}
function render(){{ slides.forEach((s,i)=>s.classList.toggle('active',i===cur)); const s=slides[cur]; document.getElementById('top-step').textContent=(cur+1)+' / '+slides.length; document.getElementById('top-title').textContent=s.dataset.step||''; document.getElementById('top-target').textContent=s.dataset.target||''; document.getElementById('notes-body').textContent=NOTES[cur]||''; ['h-vid','doc-vid','hs-vid'].forEach(id=>{{const v=document.getElementById(id);if(v&&!v.paused)v.pause();}}); if(cur!==3&&!t2Audio.paused){{t2Audio.pause();document.getElementById('btn-t2').textContent='▶ Play Track 2';}} }}
function goTo(i){{ const n=Math.max(0,Math.min(slides.length-1,i)); if(n!==cur)startCls(); cur=n; render(); }}
function stepSlide(d){{ goTo(cur+d); }}
document.addEventListener('keydown',e=>{{ if(e.key==='ArrowRight')stepSlide(1); if(e.key==='ArrowLeft')stepSlide(-1); if(e.key==='Escape'){{closeNotes();document.getElementById('sim-modal').classList.remove('open');}} }});
function openNotes(){{ document.getElementById('notes-modal').classList.add('open'); }} function closeNotes(){{ document.getElementById('notes-modal').classList.remove('open'); }}
function playV(id){{ const v=document.getElementById(id); if(v.paused){{startCls();v.play();}}else v.pause(); }}
function toggleExp(b,btn){{ const on=document.getElementById(b).classList.toggle('expanded'); document.getElementById(btn).textContent=on?'✕ Smaller':'⛶ Bigger'; }}
document.getElementById('h-vid')?.addEventListener('play',startCls);
function pickSky(b){{ document.querySelectorAll('.wbtn').forEach(x=>x.classList.remove('on')); b.classList.add('on'); curSky=b.dataset.sky; document.querySelectorAll('.w-fill').forEach(e=>e.textContent=curSky+' and '+curTemp); }}
function pickTemp(b){{ document.querySelectorAll('.tbtn').forEach(x=>x.classList.remove('on')); b.classList.add('on'); curTemp=b.dataset.temp; document.querySelectorAll('.w-fill').forEach(e=>e.textContent=curSky+' and '+curTemp); }}
function speak(t){{ try{{ if('speechSynthesis'in window){{ window.speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(t); u.lang='en-GB'; u.rate=0.86; window.speechSynthesis.speak(u); }} }}catch(e){{}} }}
const drawMGT=()=>{{ const e=document.getElementById('mg-disp'); e.textContent='00:'+String(mgRem).padStart(2,'0'); e.style.color=mgRem<=5?'#dc2626':'#0f172a'; }};
function setMGSec(s){{ mgLen=s; resetMGTimer(); document.getElementById('mg-m30').style.background=s===30?'#0284c7':'#fff'; document.getElementById('mg-m30').style.color=s===30?'#fff':'#0c4a6e'; document.getElementById('mg-m45').style.background=s===45?'#0284c7':'#fff'; document.getElementById('mg-m45').style.color=s===45?'#fff':'#0c4a6e'; }}
function toggleMGTimer(){{ const b=document.getElementById('mg-tbtn'); if(mgIv){{clearInterval(mgIv);mgIv=null;b.textContent='Start';return;}} if(mgRem===0)mgRem=mgLen; b.textContent='Pause'; mgIv=setInterval(()=>{{ if(mgRem>0){{mgRem--;drawMGT();}}else{{clearInterval(mgIv);mgIv=null;b.textContent='Time!';document.getElementById('mg-fb').textContent='⏰ TIME! Tap Reveal & check (+1 ⭐)!';}} }},1000); }}
function resetMGTimer(){{ clearInterval(mgIv);mgIv=null;mgRem=mgLen;drawMGT();document.getElementById('mg-tbtn').textContent='Start'; }}
function renderMG(){{ resetMGTimer(); const it=MG[mgIdx]; document.getElementById('mg-num').textContent=mgIdx+1; document.getElementById('mg-fb').style.color='#0284c7'; document.getElementById('mg-fb').textContent='✏️ Write the full word in your notebook! Then check below!'; const ib=document.getElementById('mg-ico'); ib.innerHTML=it.ico==='RASPBERRY'?'<img src="'+RASP+'" style="height:64px;object-fit:contain;"/>':it.ico; const sl=document.getElementById('mg-slots'); sl.innerHTML=''; const need=[]; Array.from(it.w).forEach((ch,i)=>{{ if(ch===' '){{const sp=document.createElement('span');sp.style.width='18px';sl.appendChild(sp);return;}} const el=document.createElement('button'); const g=it.g.includes(i); el.className=g?'ltr-slot gap fd':'ltr-slot fd'; el.textContent=g?'_':ch; el.dataset.ch=ch; if(g){{need.push(ch);el.onclick=()=>{{el.textContent=ch;el.classList.add('rev');}};}} sl.appendChild(el); }}); const pool=Array.from(new Set(need)); for(const d of DIST){{if(pool.length>=Math.max(7,need.length+3))break;if(!pool.includes(d))pool.push(d);}} pool.sort(); const bk=document.getElementById('mg-bank'); bk.innerHTML=''; pool.forEach(l=>{{ const b=document.createElement('button'); b.className='fd'; b.textContent=l; b.style.cssText='min-width:50px;height:50px;border-radius:12px;background:#fff;border:3px solid #4f46e5;font-size:25px;font-weight:900;color:#1e1b4b;'; b.onclick=()=>pickMGL(l,b); bk.appendChild(b); }}); }}
function pickMGL(l,b){{ const open=Array.from(document.querySelectorAll('#mg-slots .gap:not(.rev)')); const m=open.find(e=>e.dataset.ch===l); const fb=document.getElementById('mg-fb'); if(m){{m.textContent=l;m.classList.add('rev');if(open.filter(e=>e.dataset.ch===l).length<=1){{b.style.background='#d1fae5';b.style.borderColor='#059669';}} if(!document.querySelectorAll('#mg-slots .gap:not(.rev)').length){{fb.style.color='#059669';fb.textContent='🎉 '+MG[mgIdx].w.toUpperCase()+'! (+1 ⭐!)';speak(MG[mgIdx].w);}}else{{fb.style.color='#059669';fb.textContent='✅ Yes! "'+l+'"!';}}}}else{{b.style.background='#fee2e2';fb.style.color='#dc2626';fb.textContent='🤔 Try another letter!';setTimeout(()=>b.style.background='#fff',400);}} }}
function revealMG(){{ document.querySelectorAll('#mg-slots .gap').forEach(e=>{{e.textContent=e.dataset.ch;e.classList.add('rev');}}); }} function speakMG(){{ speak(MG[mgIdx].w); }} function nextMG(){{ mgIdx=(mgIdx+1)%MG.length; renderMG(); }} function prevMG(){{ mgIdx=(mgIdx-1+MG.length)%MG.length; renderMG(); }}
function toggleT2Mode(){{ t2Pic=!t2Pic; document.getElementById('t2-gap-box').style.display=t2Pic?'none':'grid'; document.getElementById('t2-pic-box').style.display=t2Pic?'flex':'none'; document.getElementById('t2-mode-btn').textContent=t2Pic?'📝 Switch to Gap-Fill':'🖼️ Switch to Picture'; }}
function revSpot(b){{ b.textContent=b.dataset.name; b.style.background='#d1fae5'; b.style.borderColor='#059669'; }} function revGap(b){{ b.textContent=b.dataset.name; b.style.background='#d1fae5'; b.style.border='2px solid #059669'; }}
function revAllSpots(){{ document.querySelectorAll('.t2-spot').forEach(revSpot); document.querySelectorAll('.t2-gap').forEach(revGap); }}
function resetSpots(){{ document.querySelectorAll('.t2-spot').forEach(b=>{{b.textContent='❓ Tap';b.style.background='#e2e8f0';}}); document.querySelectorAll('.t2-gap').forEach(b=>{{b.textContent='❓ Tap';b.style.background='#fef3c7';b.style.border='2px dashed #d97706';}}); }}
function buildSec(id,str){{ const bx=document.getElementById(id); bx.innerHTML=''; Array.from(str).forEach(ch=>{{ if(ch===' '){{const s=document.createElement('span');s.style.width='20px';bx.appendChild(s);return;}} if(ch==="'"||ch==='!'){{const p=document.createElement('span');p.className='fd';p.style.cssText='font-size:30px;font-weight:900;color:#4f46e5;';p.textContent=ch;bx.appendChild(p);return;}} const b=document.createElement('button'); b.className='ltr-slot gap sec-tile fd'; b.dataset.ch=ch; b.textContent='_'; b.onclick=()=>{{b.textContent=ch;b.classList.add('rev');}}; bx.appendChild(b); }}); }}
function toggleSecret(){{ secOn=!secOn; document.querySelectorAll('.sec-tile').forEach(b=>{{b.textContent=secOn?b.dataset.ch:'_';b.classList.toggle('rev',secOn);}}); document.getElementById('sec-btn').textContent=secOn?'🙈 Hide':'👁️ Reveal Secret Message!'; if(secOn)speak("I like ice cream! I don't like peas!"); }}
function resetSecret(){{ secOn=false; document.querySelectorAll('.sec-tile').forEach(b=>{{b.textContent='_';b.classList.remove('rev');}}); document.getElementById('sec-btn').textContent='👁️ Reveal Secret Message!'; }}
function spotSimon(ico,w,cmd,c){{ document.getElementById('sim-ico').textContent=ico; document.getElementById('sim-w').textContent=w; document.getElementById('sim-w').style.color=c; document.getElementById('sim-cmd').textContent='Simon says, '+cmd; document.getElementById('sim-modal').classList.add('open'); speak('Simon says, '+cmd); }}
function revPart(b,w){{ b.querySelector('.rp-lbl').textContent=b.dataset.txt; b.style.background='#d1fae5'; speak(w); }} function revAllParts(){{ document.querySelectorAll('.r-part').forEach(b=>{{b.querySelector('.rp-lbl').textContent=b.dataset.txt;b.style.background='#d1fae5';}}); }} function resetParts(){{ document.querySelectorAll('.r-part').forEach(b=>{{b.querySelector('.rp-lbl').textContent='👆 Tap';b.style.background='#fff';}}); }}
const drawCr=()=>{{ document.getElementById('cr-disp').textContent=String(Math.floor(crRem/60)).padStart(2,'0')+':'+String(crRem%60).padStart(2,'0'); }};
function toggleCr(){{ const b=document.getElementById('cr-btn'); if(crIv){{clearInterval(crIv);crIv=null;b.textContent='Start 25m';return;}} b.textContent='Pause'; crIv=setInterval(()=>{{ if(crRem>0){{crRem--;drawCr();}}else{{clearInterval(crIv);crIv=null;b.textContent='Time!';}} }},1000); }}
function resetCr(){{ clearInterval(crIv);crIv=null;crRem=1500;drawCr();document.getElementById('cr-btn').textContent='Start 25m'; }}
function wireA(src,btn,fill,tm,lbl){{ const a=new Audio(src); a.addEventListener('timeupdate',()=>{{const d=a.duration||1,s=Math.floor(a.currentTime);document.getElementById(fill).style.width=((a.currentTime/d)*100)+'%';document.getElementById(tm).textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0');}}); a.addEventListener('ended',()=>{{document.getElementById(btn).textContent=lbl;}}); return a; }}
const t2Audio=wireA(T2_SRC,'btn-t2','fill-t2','time-t2','▶ Play Track 2'), gbAudio=wireA(GB_SRC,'btn-gb','fill-gb','time-gb','▶ Play Goodbye Song');
function toggleT2(){{ if(t2Audio.paused){{t2Audio.play();document.getElementById('btn-t2').textContent='⏸ Pause';}}else{{t2Audio.pause();document.getElementById('btn-t2').textContent='▶ Play Track 2';}} }} function restartT2(){{ t2Audio.currentTime=0;t2Audio.play();document.getElementById('btn-t2').textContent='⏸ Pause'; }} function seekT2(e){{ const r=e.currentTarget.getBoundingClientRect(); t2Audio.currentTime=((e.clientX-r.left)/r.width)*(t2Audio.duration||0); }}
function toggleGB(){{ if(gbAudio.paused){{gbAudio.play();document.getElementById('btn-gb').textContent='⏸ Pause';}}else{{gbAudio.pause();document.getElementById('btn-gb').textContent='▶ Play Goodbye Song';}} }} function restartGB(){{ gbAudio.currentTime=0;gbAudio.play();document.getElementById('btn-gb').textContent='⏸ Pause'; }} function seekGB(e){{ const r=e.currentTarget.getBoundingClientRect(); gbAudio.currentTime=((e.clientX-r.left)/r.width)*(gbAudio.duration||0); }}
buildSec('sec-row-1','I LIKE ICE CREAM!'); buildSec('sec-row-2',"I DON'T LIKE PEAS!"); renderMG(); render();
</script></body></html>"""
    out = BASE_DIR / "Class_III_A_2Hr_Combined_Spelling_Track2_Robot_OFFLINE.html"
    out.write_text(html, encoding="utf-8")
    print(f"Created {out.name} ({out.stat().st_size/(1024*1024):.2f} MB)")


if __name__ == "__main__":
    build_html()
