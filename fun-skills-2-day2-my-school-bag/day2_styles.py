"""100% zero-Wi-Fi pure CSS for Class IV C Day 2 (fixes Android accordion collapse + square agenda + drag-drop)."""

CSS = """
:root { --fd: 'Fredoka','Trebuchet MS','Segoe UI',system-ui,sans-serif; --fb: 'Nunito','Segoe UI',system-ui,sans-serif; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: 100%; height: 100%; overflow: hidden; background: #0f172a; font-family: var(--fb); color: #1e293b; user-select: none; -webkit-tap-highlight-color: transparent; }
h1, h2, h3, .fd { font-family: var(--fd); }
button { font-family: inherit; cursor: pointer; border: none; transition: transform .13s, background .15s, border-color .15s; }
button:active { transform: scale(.96); }
button:disabled { opacity: .28; cursor: default; transform: none; }

/* Full-Viewport Flex Layout (Never collapses into a vertical accordion on Android Smartboards!) */
.app { width: 100%; height: 100%; display: flex; flex-direction: column; padding: 10px 72px 18px 72px; background: #0f172a; }
.deck { flex: 1; min-height: 0; max-width: 1180px; width: 100%; margin: 0 auto; background: #fff; border-radius: 24px; border: 4px solid #334155; display: flex; flex-direction: column; overflow: hidden; box-shadow: 0 20px 55px rgba(0,0,0,.5); }

/* Chest-Height Side Arrows (No translateY conflict!) */
.side-nav { position: fixed; top: calc(46% - 46px); z-index: 9999; width: 54px; height: 92px; border-radius: 18px; background: #4f46e5; color: #fff; border: 3px solid #fde047; font-size: 28px; font-weight: 900; display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 24px rgba(0,0,0,.45); }
.side-nav.left { left: 10px; background: #334155; border-color: #94a3b8; }
.side-nav.right { right: 10px; }
.side-nav:disabled { pointer-events: none; }

/* Top Control Bar (Zero bottom-edge cutoff!) */
.top-bar { padding: 7px 14px; background: #f1f5f9; border-bottom: 2px solid #cbd5e1; display: flex; flex-direction: column; gap: 5px; flex-shrink: 0; }
.top-row { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 6px; }
.pill-box { display: flex; align-items: center; gap: 5px; background: #fff; border: 2px solid #cbd5e1; border-radius: 11px; padding: 3px 7px; }
.prog-track { width: 100%; height: 8px; background: #e2e8f0; border-radius: 999px; overflow: hidden; }
.prog-fill { height: 100%; background: #10b981; border-radius: 999px; transition: width .5s, background .3s; }
.dot { width: 9px; height: 9px; border-radius: 50%; background: #cbd5e1; padding: 0; }
.dot.active { background: #4f46e5; transform: scale(1.25); }

/* Main Stage */
.stage { flex: 1; min-height: 0; padding: 12px 18px; background: #f8fafc; overflow: hidden; display: flex; }
.slide { display: none; width: 100%; height: 100%; flex-direction: column; justify-content: space-between; gap: 10px; }
.slide.active { display: flex; }

/* Square-Grid Agenda (Slide 1: 3x2 for Hour 1 + 2x2 for Hour 2 — NO skinny rectangles!) */
.agenda-wrap { display: grid; grid-template-columns: 1.35fr 1fr; gap: 12px; flex: 1; min-height: 0; }
.hour-box { border-radius: 20px; border: 3px solid transparent; padding: 10px 12px; display: flex; flex-direction: column; gap: 8px; min-height: 0; }
.sq-grid-3x2 { display: grid; grid-template-columns: repeat(3, 1fr); grid-template-rows: repeat(2, 1fr); gap: 8px; flex: 1; min-height: 0; }
.sq-grid-2x2 { display: grid; grid-template-columns: repeat(2, 1fr); grid-template-rows: repeat(2, 1fr); gap: 8px; flex: 1; min-height: 0; }
.sq-tile { background: #fff; border-radius: 16px; border: 2.5px solid #cbd5e1; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 3px; padding: 6px; text-align: center; box-shadow: 0 2px 6px rgba(0,0,0,.06); }
.sq-tile:hover { filter: brightness(.97); transform: translateY(-1px); }
.sq-ico { font-size: clamp(24px, 3.6vh, 34px); line-height: 1; }
.sq-lbl { font-family: var(--fd); font-weight: 800; font-size: clamp(12.5px, 1.45vw, 16px); color: #1e293b; line-height: 1.1; }
.sq-min { font-size: 11px; font-weight: 900; padding: 1px 8px; border-radius: 999px; color: #fff; }

/* Common Grids & Cards */
.g2 { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; flex: 1; min-height: 0; }
.g3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; flex: 1; min-height: 0; }
.g4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; flex: 1; min-height: 0; }
.card { background: #fff; border-radius: 18px; border: 3px solid #cbd5e1; padding: 12px; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; gap: 6px; }
.banner { border-radius: 16px; border: 3px solid transparent; padding: 8px 14px; display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; }

/* Embedded Audio Bar */
.audio-bar { background: #1e1b4b; color: #fff; border-radius: 14px; padding: 7px 12px; display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; }
.song-btn { background: #10b981; color: #fff; font-family: var(--fd); font-weight: 800; font-size: 13.5px; padding: 6px 13px; border-radius: 10px; white-space: nowrap; }
.song-btn.playing { background: #f43f5e; }
.scrub { flex: 1; min-width: 100px; height: 10px; background: #4338ca; border-radius: 999px; overflow: hidden; cursor: pointer; }
.scrub-fill { height: 100%; width: 0%; background: #fbbf24; border-radius: 999px; }
.song-time { font-size: 12px; font-weight: 800; color: #fde68a; font-variant-numeric: tabular-nums; white-space: nowrap; }

/* Weather, Tabs & Matching */
.wbtn { flex: 1; background: #fff; border: 2px solid #cbd5e1; border-radius: 12px; padding: 6px 4px; display: flex; flex-direction: column; align-items: center; gap: 2px; }
.wbtn.on { background: #fde68a; border-color: #f59e0b; transform: scale(1.05); }
.tab-btn { background: #fff; color: #334155; border: 3px solid #cbd5e1; border-radius: 14px; padding: 8px; font-family: var(--fd); font-weight: 800; font-size: 15px; }
.tab-btn.on { background: #4f46e5; color: #fff; border-color: #312e81; }
.m-left { background: #fff; border: 3px solid #cbd5e1; border-radius: 14px; padding: 8px; display: flex; align-items: center; justify-content: center; gap: 8px; font-family: var(--fd); font-weight: 800; font-size: 17px; }
.m-left.sel { border-color: #4f46e5; background: #eef2ff; box-shadow: 0 0 0 3px rgba(79,70,229,.35); }
.m-left.ok { border-color: #10b981; background: #d1fae5; color: #064e3b; }

/* Slide 3: 3D Flip Flashcards (4x3 grid = 12 cards: 9 bag + desk, chair, whiteboard/smartboard!) */
.v-grid { display: grid; grid-template-columns: repeat(4, 1fr); grid-template-rows: repeat(3, 1fr); gap: 8px; flex: 1; min-height: 0; }
.flip-card { background: transparent; padding: 0; perspective: 900px; width: 100%; height: 100%; }
.flip-inner { position: relative; width: 100%; height: 100%; transition: transform .48s cubic-bezier(.4,.2,.2,1); transform-style: preserve-3d; -webkit-transform-style: preserve-3d; }
.flip-card.flipped .flip-inner { transform: rotateY(180deg); }
.flip-face { position: absolute; inset: 0; border-radius: 16px; display: flex; align-items: center; justify-content: center; gap: 8px; padding: 6px 8px; backface-visibility: hidden; -webkit-backface-visibility: hidden; box-shadow: 0 3px 9px rgba(0,0,0,.08); }
.flip-front { background: #fff; border: 3px solid #f59e0b; flex-direction: column; gap: 2px; }
.flip-back { background: #fef3c7; border: 3px solid #10b981; transform: rotateY(180deg); font-family: var(--fd); font-weight: 800; font-size: clamp(15px, 1.65vw, 20px); color: #064e3b; line-height: 1.1; }
.talk-svg { width: 88px; height: 64px; flex-shrink: 0; }

/* Slide 6: Script Lines, Under-Blank Prompts & Expandable Video Inlay */
.skit-split { position: relative; display: grid; grid-template-columns: 1.55fr 1fr; gap: 10px; flex: 1; min-height: 0; }
.script-line { display: flex; align-items: flex-start; gap: 6px; padding: 1px 0; font-size: 14.5px; font-weight: 800; line-height: 1.2; }
.spk { min-width: 32px; font-family: var(--fd); font-weight: 900; }
.blank-wrap { display: inline-flex; flex-direction: column; align-items: center; vertical-align: middle; margin: 0 2px; }
.blank-btn { min-width: 82px; background: #fff; border: none; border-bottom: 3px solid #4f46e5; border-radius: 6px 6px 0 0; padding: 1px 6px; font-family: var(--fd); font-weight: 800; font-size: 14px; color: #1e1b4b; }
.blank-btn.filled { background: #fef3c7; border-bottom-color: #d97706; color: #78350f; }
.blank-sub { font-size: 9.5px; font-weight: 800; font-style: italic; color: #64748b; margin-top: 1px; }
.vid-box { background: #1e1b4b; border: 3px solid #6366f1; border-radius: 18px; padding: 8px; display: flex; flex-direction: column; gap: 6px; min-height: 0; }
.vid-box.expanded { position: absolute; inset: 0; z-index: 40; padding: 10px; background: #0f172a; border-color: #fbbf24; box-shadow: 0 12px 36px rgba(0,0,0,.55); }
.vid-el { width: 100%; flex: 1; min-height: 0; border-radius: 12px; background: #000; object-fit: contain; }

/* Slide 9: Drag-and-Drop + Tap Sentence Builder */
.builder-top { display: flex; align-items: center; justify-content: space-between; background: #eef2ff; border: 3px solid #818cf8; border-radius: 16px; padding: 8px 14px; gap: 10px; }
.drop-row { display: grid; grid-template-columns: 1.2fr .85fr 1.2fr; gap: 10px; }
.drop-slot { min-height: 66px; border: 3.5px dashed #6366f1; border-radius: 16px; background: #fff; display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 6px; cursor: pointer; transition: background .15s, border-color .15s; }
.drop-slot.over { background: #fef3c7; border-color: #f59e0b; }
.drop-slot.filled { border-style: solid; background: #e0e7ff; color: #1e1b4b; }
.drop-slot.correct { border-color: #10b981; background: #d1fae5; color: #064e3b; }
.drop-slot.wrong { border-color: #f43f5e; background: #ffe4e6; color: #881337; }
.bank-row { display: grid; grid-template-columns: 1.2fr .85fr 1.2fr; gap: 10px; flex: 1; min-height: 0; }
.bank-col { background: #fff; border: 2.5px solid #cbd5e1; border-radius: 16px; padding: 8px; display: flex; flex-direction: column; gap: 6px; overflow: auto; }
.drag-chip { background: #f8fafc; border: 2.5px solid #94a3b8; border-radius: 11px; padding: 7px 10px; font-family: var(--fd); font-weight: 800; font-size: 16px; color: #1e293b; text-align: center; cursor: grab; }
.drag-chip:hover { background: #fef3c7; border-color: #f59e0b; }

/* Subtle Animations */
@keyframes pulseHL { 0%,100% { transform: scale(1); } 50% { transform: scale(1.13); box-shadow: 0 0 0 6px rgba(245,158,11,.35); } }
.pulse-hl { animation: pulseHL 1s infinite; }
@keyframes dropIn { 0%,100% { transform: translateY(-16px); } 50% { transform: translateY(5px); } }
.anim-in { animation: dropIn 2.2s ease-in-out infinite; }
@keyframes landOn { 0%,100% { transform: translateY(-14px); } 50% { transform: translateY(0); } }
.anim-on { animation: landOn 2.2s ease-in-out infinite; }
"""
