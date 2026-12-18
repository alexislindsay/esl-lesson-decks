"""Interactive Drag-and-Drop (and Tap-to-Place) Label the Robot Slide 5 builder for HTML5 deck."""


def build_robot_drag_slide(rob_uri: str) -> str:
    # 3 left slots (head, arms, legs) + 3 right slots (body, hands, feet) aligned to robot_parts.jpg
    left_slots = [
        ("head", "22%", "#0284c7"),
        ("arms", "49%", "#dc2626"),
        ("legs", "75%", "#059669"),
    ]
    right_slots = [
        ("body", "38%", "#ca8a04"),
        ("hands", "60%", "#ea580c"),
        ("feet", "84%", "#7c3aed"),
    ]
    # Shuffled word bank pills at the bottom
    bank = [
        ("feet", "#7c3aed"), ("head", "#0284c7"), ("hands", "#ea580c"),
        ("body", "#ca8a04"), ("legs", "#059669"), ("arms", "#dc2626"),
    ]

    def slot_html(part: str, top: str, col: str, side: str) -> str:
        line = '<div style="flex:1;height:3px;border-top:3px dashed #64748b;min-width:26px;"></div>'
        dot = f'<div style="width:12px;height:12px;border-radius:50%;background:{col};flex-shrink:0;"></div>'
        box = (
            f'<div class="drop-slot fd" data-part="{part}" data-col="{col}" '
            f'ondragover="event.preventDefault();this.classList.add(\'over\')" '
            f'ondragleave="this.classList.remove(\'over\')" '
            f'ondrop="dropLbl(event,this)" onclick="tapSlot(this)">__________</div>'
        )
        inner = f"{box}{line}{dot}" if side == "left" else f"{dot}{line}{box}"
        pos = f"left:14px;right:61%;" if side == "left" else f"left:61%;right:14px;"
        return f'<div style="position:absolute;top:{top};transform:translateY(-50%);{pos}display:flex;align-items:center;gap:6px;">{inner}</div>'

    slots_html = "".join(slot_html(p, t, c, "left") for p, t, c in left_slots) + "".join(
        slot_html(p, t, c, "right") for p, t, c in right_slots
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
        <div class="card" style="flex:1;position:relative;border-color:#10b981;padding:6px;background:#fff;overflow:hidden;">
          <img src="{rob_uri}" alt="Colourful Robot" style="height:96%;max-width:44%;object-fit:contain;pointer-events:none;"/>
          {slots_html}
        </div>
        <div class="banner" style="background:#eef2ff;border-color:#4f46e5;justify-content:center;flex-wrap:wrap;gap:10px;padding:8px 12px;">
          <span class="fd" style="font-size:14.5px;font-weight:900;color:#3730a3;">🏷️ Labels:</span>
          {pills_html}
        </div>
      </section>"""


DRAG_CSS = """
.drop-slot{min-width:146px;padding:7px 14px;background:#fffbeb;border:3px dashed #94a3b8;border-radius:12px;font-size:21px;font-weight:900;color:#94a3b8;text-align:center;cursor:pointer;transition:all .15s;}
.drop-slot.over{border-color:#4f46e5;background:#eef2ff;transform:scale(1.05);}
.drop-slot.done{border-style:solid;border-color:#059669;background:#d1fae5;color:#065f46;}
.drop-slot.wrong{border-color:#dc2626;background:#fee2e2;color:#991b1b;}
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
  document.querySelectorAll('.drop-slot').forEach(s=>{ s.textContent='__________'; s.classList.remove('done','over','wrong'); });
  document.querySelectorAll('.drag-pill').forEach(p=>p.classList.remove('used','picked'));
  document.getElementById('rob-score').textContent = '0 / 6'; pickedPart = null;
}
"""
