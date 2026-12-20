"""Slide 6 ('Point to...!' Vocab Cards) & Slide 7 (Drag-and-Drop 1-4 Frosty Story Order + Falling Snow Overlay)."""

from xmas_data import POINT_TO_CARDS, STORY_ORDER


def build_point_and_order_slides(stills: dict) -> str:
    pt_cards = "".join(
        f'<button class="card" onclick="openPt({i})" style="border-color:{col};padding:8px;gap:8px;">'
        f'<img src="{stills[fn]}" alt="{prompt}" style="height:210px;width:100%;object-fit:cover;border-radius:12px;"/>'
        f'<span class="fd" style="background:{col};color:#fff;font-size:17px;font-weight:900;padding:5px 14px;border-radius:10px;width:100%;">{prompt}</span></button>'
        for i, (fn, prompt, col) in enumerate(POINT_TO_CARDS)
    )

    slots_html = "".join(
        f'<div class="ord-slot fd" data-step="{step}" '
        f'ondragover="event.preventDefault();this.classList.add(\'over\')" '
        f'ondragleave="this.classList.remove(\'over\')" '
        f'ondrop="dropOrd(event,this)" onclick="tapOrdSlot(this)">'
        f'<span class="ord-num">{step}</span><span class="ord-hint">{hint}</span></div>'
        for step, _fn, hint in STORY_ORDER
    )

    # Shuffled tray order: 3, 1, 4, 2
    shuffled = [STORY_ORDER[2], STORY_ORDER[0], STORY_ORDER[3], STORY_ORDER[1]]
    tray_html = "".join(
        f'<div class="ord-card" draggable="true" data-step="{step}" '
        f'ondragstart="dragOrd(event,this)" onclick="pickOrdCard(this)">'
        f'<img src="{stills[fn]}" alt="Frosty scene" style="width:100%;height:100%;object-fit:cover;border-radius:10px;pointer-events:none;"/></div>'
        for step, fn, _hint in shuffled
    )

    return f"""
      <!-- S6: POINT TO... VOCABULARY CHECK! -->
      <section class="slide" data-step="6. Point to the...!" data-target="5 min · Vocab Check!">
        <div class="banner" style="background:#eef2ff;border-color:#4f46e5;">
          <h2 class="fd" style="font-size:20px;color:#1e1b4b;">👆 Point to the...! (Tap Any Picture to Zoom BIG &amp; Hear!)</h2>
          <span class="fd" style="background:#4f46e5;color:#fff;padding:4px 12px;border-radius:9px;font-weight:900;font-size:12.5px;">Scarf · Snowman · Santa</span>
        </div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;flex:1;min-height:0;">{pt_cards}</div>
      </section>

      <!-- S7: DRAG & DROP FROSTY STORY ORDER (1 -> 4) + FALLING SNOW! -->
      <section class="slide" data-step="7. Put Frosty's Story in Order! (1–4)" data-target="6 min · Drag &amp; Drop!">
        <div class="banner" style="background:#e0f2fe;border-color:#0284c7;">
          <h2 class="fd" style="font-size:19.5px;color:#0c4a6e;">⛄ Put Frosty's Story in Order! Drag (or Tap) 1 → 2 → 3 → 4!</h2>
          <div style="display:flex;gap:6px;align-items:center;">
            <span id="ord-score" class="fd" style="background:#0284c7;color:#fff;font-weight:900;font-size:13px;padding:4px 11px;border-radius:9px;">0 / 4</span>
            <button onclick="startSnow()" class="fd" style="background:#7c3aed;color:#fff;font-weight:900;font-size:12.5px;padding:5px 10px;border-radius:9px;">❄️ Snow!</button>
            <button onclick="resetOrd()" class="fd" style="background:#fff;border:2px solid #0284c7;color:#0c4a6e;font-weight:900;font-size:12.5px;padding:4px 10px;border-radius:9px;">↺ Reset</button>
          </div>
        </div>
        <div id="ord-stage" style="position:relative;flex:1;min-height:0;display:flex;flex-direction:column;gap:10px;">
          <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;flex:1.15;min-height:0;">{slots_html}</div>
          <div class="banner" style="background:#fffbeb;border-color:#f59e0b;padding:8px 12px;justify-content:center;gap:12px;flex:0.95;min-height:0;">
            <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;width:100%;height:100%;">{tray_html}</div>
          </div>
          <canvas id="snow-canvas" style="display:none;position:absolute;inset:0;width:100%;height:100%;pointer-events:none;border-radius:16px;z-index:20;"></canvas>
          <div id="snow-win" class="fd" style="display:none;position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);background:rgba(30,27,75,.92);color:#fde68a;border:4px solid #38bdf8;border-radius:20px;padding:14px 30px;font-size:30px;font-weight:900;text-align:center;z-index:25;box-shadow:0 10px 30px rgba(0,0,0,.35);pointer-events:none;">❄️ HOORAY! MERRY CHRISTMAS! ⛄</div>
        </div>
      </section>"""


STORY_CSS = """
.ord-slot{background:#f8fafc;border:3.5px dashed #0284c7;border-radius:16px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:6px;cursor:pointer;position:relative;overflow:hidden;transition:all .15s;}
.ord-slot.over{background:#e0f2fe;border-color:#4f46e5;transform:scale(1.03);}
.ord-slot.done{border-style:solid;border-color:#059669;background:#d1fae5;padding:4px;}
.ord-slot.wrong{border-color:#dc2626;background:#fee2e2;}
.ord-num{width:42px;height:42px;border-radius:50%;background:#0284c7;color:#fff;font-size:24px;font-weight:900;display:flex;align-items:center;justify-content:center;}
.ord-hint{font-size:15px;font-weight:900;color:#475569;}
.ord-badge{position:absolute;top:8px;left:8px;background:#059669;color:#fff;font-weight:900;font-size:16px;padding:3px 10px;border-radius:999px;box-shadow:0 2px 6px rgba(0,0,0,.25);}
.ord-card{background:#fff;border:3px solid #f59e0b;border-radius:14px;padding:4px;cursor:grab;overflow:hidden;box-shadow:0 4px 10px rgba(15,23,42,.12);transition:transform .12s,opacity .15s;}
.ord-card.picked{outline:5px solid #4f46e5;transform:scale(1.05);}
.ord-card.used{opacity:.22;pointer-events:none;}
"""

STORY_JS = """
let pickedOrd = null, snowRaf = null, flakes = [];
function openPt(i){
  const p = PT_CARDS[i];
  document.getElementById('rc-img').src = p.img;
  document.getElementById('rc-q').textContent = p.prompt;
  document.getElementById('rc-ans').style.display = 'none';
  document.getElementById('rc-hint').textContent = '👆 Tap anywhere to hear again (or click ✕ Back)';
  document.getElementById('rc-modal').classList.add('open');
  speak(p.prompt.replace(/[^a-zA-Z !]/g,''));
}
function dragOrd(ev, el){ pickedOrd = el.dataset.step; ev.dataTransfer.setData('text/plain', pickedOrd); }
function pickOrdCard(el){
  document.querySelectorAll('.ord-card').forEach(c=>c.classList.remove('picked'));
  pickedOrd = el.dataset.step; el.classList.add('picked');
}
function placeOrd(slot, step){
  if(!step || slot.classList.contains('done')) return;
  if(slot.dataset.step === step){
    const card = document.querySelector('.ord-card[data-step="'+step+'"]');
    const imgSrc = card ? card.querySelector('img').src : '';
    slot.classList.remove('over','wrong'); slot.classList.add('done');
    slot.innerHTML = '<img src="'+imgSrc+'" style="width:100%;height:100%;object-fit:cover;border-radius:11px;"/><span class="ord-badge fd">✅ '+step+'</span>';
    if(card){ card.classList.remove('picked'); card.classList.add('used'); }
    pickedOrd = null;
    const n = document.querySelectorAll('.ord-slot.done').length;
    document.getElementById('ord-score').textContent = n + ' / 4';
    if(n === 4){ speak('Hooray! Merry Christmas!'); startSnow(); } else { speak('Great job!'); }
  } else {
    slot.classList.remove('over'); slot.classList.add('wrong');
    setTimeout(()=>slot.classList.remove('wrong'), 550);
  }
}
function dropOrd(ev, slot){ ev.preventDefault(); placeOrd(slot, ev.dataTransfer.getData('text/plain') || pickedOrd); }
function tapOrdSlot(slot){ if(pickedOrd) placeOrd(slot, pickedOrd); }
function startSnow(){
  const cv = document.getElementById('snow-canvas'), st = document.getElementById('ord-stage');
  cv.style.display = 'block'; document.getElementById('snow-win').style.display = 'block';
  cv.width = st.clientWidth; cv.height = st.clientHeight;
  const cx = cv.getContext('2d');
  flakes = Array.from({length: 90}, () => ({x: Math.random()*cv.width, y: Math.random()*cv.height, r: 2.5+Math.random()*5, v: 1+Math.random()*2.3, d: Math.random()*Math.PI*2}));
  if(snowRaf) cancelAnimationFrame(snowRaf);
  function draw(){
    cx.clearRect(0,0,cv.width,cv.height);
    cx.fillStyle = 'rgba(255,255,255,0.92)';
    cx.shadowColor = '#38bdf8'; cx.shadowBlur = 6;
    flakes.forEach(f => {
      f.y += f.v; f.x += Math.sin(f.d += 0.03) * 0.9;
      if(f.y > cv.height){ f.y = -8; f.x = Math.random()*cv.width; }
      cx.beginPath(); cx.arc(f.x, f.y, f.r, 0, Math.PI*2); cx.fill();
    });
    snowRaf = requestAnimationFrame(draw);
  }
  draw();
}
function stopSnow(){
  if(snowRaf){ cancelAnimationFrame(snowRaf); snowRaf = null; }
  const cv = document.getElementById('snow-canvas'); if(cv) cv.style.display = 'none';
  const w = document.getElementById('snow-win'); if(w) w.style.display = 'none';
}
function resetOrd(){
  stopSnow();
  const hints = ['First!','Next!','Then!','Last!'];
  document.querySelectorAll('.ord-slot').forEach((s,i)=>{
    s.classList.remove('done','over','wrong');
    s.innerHTML = '<span class="ord-num">'+(i+1)+'</span><span class="ord-hint">'+hints[i]+'</span>';
  });
  document.querySelectorAll('.ord-card').forEach(c=>c.classList.remove('used','picked'));
  document.getElementById('ord-score').textContent = '0 / 4'; pickedOrd = null;
}
"""
