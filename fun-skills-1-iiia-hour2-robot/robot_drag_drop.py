"""Interactive Drag-and-Drop (and Tap-to-Place) Label the Robot Slide 5 with classic diagonal-to-horizontal callout lines."""


def build_robot_drag_slide(rob_uri: str) -> str:
    # (part, dot_x, dot_y, elbow_x, elbow_y, box_x, side, col) in 1000x500 diagram space (robot spans x=320..680, y=10..490)
    callouts = [
        ("head",  446, 140, 345,  90, 240, "left",  "#0284c7"),
        ("arms",  417, 250, 325, 235, 240, "left",  "#dc2626"),
        ("legs",  464, 370, 345, 395, 240, "left",  "#059669"),
        ("body",  548, 242, 655, 110, 755, "right", "#ca8a04"),
        ("hands", 618, 298, 690, 270, 755, "right", "#ea580c"),
        ("feet",  560, 423, 665, 420, 755, "right", "#7c3aed"),
    ]
    bank = [
        ("feet", "#7c3aed"), ("head", "#0284c7"), ("hands", "#ea580c"),
        ("body", "#ca8a04"), ("legs", "#059669"), ("arms", "#dc2626"),
    ]

    svg_lines = []
    slot_boxes = []
    for part, dx, dy, ex, ey, bx, side, col in callouts:
        svg_lines.append(
            f'<polyline points="{dx},{dy} {ex},{ey} {bx},{ey}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="{dx}" cy="{dy}" r="8" fill="{col}" stroke="#ffffff" stroke-width="3"/>'
        )
        top_pct = f"{ey / 5:.1f}%"
        pos = "left:2%;width:22%;" if side == "left" else "left:75.5%;width:22%;"
        slot_boxes.append(
            f'<div class="drop-slot fd" data-part="{part}" data-col="{col}" '
            f'style="position:absolute;top:{top_pct};transform:translateY(-50%);{pos}border-color:{col};" '
            f'ondragover="event.preventDefault();this.classList.add(\'over\')" '
            f'ondragleave="this.classList.remove(\'over\')" '
            f'ondrop="dropLbl(event,this)" onclick="tapSlot(this)">________</div>'
        )

    pills_html = "".join(
        f'<div class="drag-pill fd" draggable="true" data-part="{p}" data-col="{c}" '
        f'ondragstart="dragLbl(event,this)" onclick="pickLbl(this)" '
        f'style="background:{c};color:#fff;">{p}</div>'
        for p, c in bank
    )

    return f"""
      <!-- SLIDE 5: DRAG, DROP & LABEL THE ROBOT! -->
      <section class="slide" data-step="5. Label the Robot! (Drag &amp; Drop)" data-target="8 min · 6 Body Parts">
        <div class="banner" style="background:#ecfdf5;border-color:#10b981;">
          <h2 class="fd" style="font-size:19.5px;color:#065f46;">🤖 Drag (or Tap) Each Body Part Label onto the Blank Line!</h2>
          <div style="display:flex;gap:6px;align-items:center;">
            <span id="rob-score" class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:13px;padding:4px 11px;border-radius:9px;">0 / 6</span>
            <button onclick="revAllSlots()" class="fd" style="background:#059669;color:#fff;font-weight:900;font-size:12.5px;padding:5px 10px;border-radius:9px;">👁️ Reveal All</button>
            <button onclick="resetSlots()" class="fd" style="background:#fff;border:2px solid #10b981;color:#065f46;font-weight:900;font-size:12.5px;padding:4px 10px;border-radius:9px;">↺ Reset</button>
          </div>
        </div>
        <div class="card" style="flex:1;border-color:#10b981;padding:6px;background:#fff;overflow:hidden;">
          <div style="position:relative;aspect-ratio:2/1;height:100%;max-width:100%;margin:0 auto;">
            <img src="{rob_uri}" alt="Colourful Robot" style="position:absolute;left:32%;top:2%;width:36%;height:96%;object-fit:contain;pointer-events:none;"/>
            <svg viewBox="0 0 1000 500" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none;">{"".join(svg_lines)}</svg>
            {"".join(slot_boxes)}
          </div>
        </div>
        <div class="banner" style="background:#eef2ff;border-color:#4f46e5;justify-content:center;flex-wrap:wrap;gap:10px;padding:8px 12px;">
          <span class="fd" style="font-size:14.5px;font-weight:900;color:#3730a3;">🏷️ Labels:</span>
          {pills_html}
        </div>
      </section>"""


DRAG_CSS = """
.drop-slot{padding:7px 10px;background:#fffbeb;border:3px dashed #94a3b8;border-radius:12px;font-size:20px;font-weight:900;color:#94a3b8;text-align:center;cursor:pointer;transition:all .15s;}
.drop-slot.over{border-color:#4f46e5;background:#eef2ff;transform:translateY(-50%) scale(1.06)!important;}
.drop-slot.done{border-style:solid;border-color:#059669!important;background:#d1fae5;color:#065f46;}
.drop-slot.wrong{border-color:#dc2626!important;background:#fee2e2;color:#991b1b;}
.drag-pill{padding:7px 20px;border-radius:999px;font-size:20px;font-weight:900;cursor:grab;box-shadow:0 3px 8px rgba(15,23,42,.18);transition:transform .12s,opacity .15s;}
.drag-pill.picked{outline:4px solid #f59e0b;transform:scale(1.1);}
.drag-pill.used{opacity:.28;pointer-events:none;text-decoration:line-through;}
"""

DRAG_JS = """
let pickedPart = null;
function dragLbl(ev, el){ pickedPart = el.dataset.part; ev.dataTransfer.setData('text/plain', pickedPart); }
function pickLbl(el){
  document.querySelectorAll('.drag-pill').forEach(p=>p.classList.remove('picked'));
  pickedPart = el.dataset.part; el.classList.add('picked'); speak(pickedPart);
}
function placePart(slot, part){
  if(!part || slot.classList.contains('done')) return;
  if(slot.dataset.part === part){
    slot.textContent = '✅ ' + part.toUpperCase();
    slot.classList.remove('over','wrong'); slot.classList.add('done');
    const pill = document.querySelector('.drag-pill[data-part="'+part+'"]');
    if(pill){ pill.classList.remove('picked'); pill.classList.add('used'); }
    pickedPart = null; speak(part);
    const n = document.querySelectorAll('.drop-slot.done').length;
    document.getElementById('rob-score').textContent = n + ' / 6';
  } else {
    slot.classList.remove('over'); slot.classList.add('wrong');
    setTimeout(()=>slot.classList.remove('wrong'), 550);
  }
}
function dropLbl(ev, slot){ ev.preventDefault(); placePart(slot, ev.dataTransfer.getData('text/plain') || pickedPart); }
function tapSlot(slot){ if(pickedPart) placePart(slot, pickedPart); }
function revAllSlots(){
  document.querySelectorAll('.drop-slot').forEach(s=>{ s.textContent='✅ '+s.dataset.part.toUpperCase(); s.classList.add('done'); });
  document.querySelectorAll('.drag-pill').forEach(p=>{ p.classList.remove('picked'); p.classList.add('used'); });
  document.getElementById('rob-score').textContent = '6 / 6'; pickedPart = null;
}
function resetSlots(){
  document.querySelectorAll('.drop-slot').forEach(s=>{ s.textContent='________'; s.classList.remove('done','over','wrong'); });
  document.querySelectorAll('.drag-pill').forEach(p=>p.classList.remove('used','picked'));
  document.getElementById('rob-score').textContent = '0 / 6'; pickedPart = null;
}
"""
