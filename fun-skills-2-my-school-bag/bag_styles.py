"""100% zero-Wi-Fi Smart Board Safe-Zone CSS (includes 3D flip cards & embedded audio controls)."""

CSS = """
:root {
  --font-display: 'Fredoka', 'Trebuchet MS', 'Segoe UI', system-ui, sans-serif;
  --font-body: 'Nunito', 'Segoe UI', system-ui, -apple-system, sans-serif;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 100vw; height: 100vh; overflow: hidden;
  background: #1e293b; font-family: var(--font-body); color: #1e293b;
  user-select: none; -webkit-tap-highlight-color: transparent;
}
h1, h2, h3, .f-disp { font-family: var(--font-display); }
button { font-family: inherit; cursor: pointer; border: none; transition: transform .14s, background .15s, border-color .15s; }
button:active { transform: scale(.96); }
button:disabled { opacity: .4; cursor: default; transform: none; }

/* Outer Smart Board Dead-Zone Margin (Extra bottom clearance above pen tray / taskbar!) */
.viewport {
  width: 100vw; height: 100vh;
  padding: 5vh 8vw 14vh 8vw;
  display: flex; align-items: center; justify-content: center; overflow: hidden;
  position: relative;
}
.safe-zone {
  width: 100%; height: 100%; max-width: 940px; max-height: 74vh;
  background: #fff; border-radius: 28px; border: 4px solid #cbd5e1;
  box-shadow: 0 24px 60px rgba(0,0,0,.45);
  display: flex; flex-direction: column; justify-content: space-between;
  overflow: hidden; transform-origin: center center; transition: transform .2s ease-out;
  position: relative;
}

/* Chest-Height Side Navigation Arrows (No translateY conflict with :active scale!) */
.side-nav {
  position: fixed; top: calc(44% - 48px); z-index: 9999; pointer-events: auto;
  width: 58px; height: 96px; border-radius: 20px;
  background: #4f46e5; color: #fff; border: 3px solid #fde047;
  font-family: var(--font-display); font-size: 30px; font-weight: 900;
  display: flex; align-items: center; justify-content: center;
  box-shadow: 0 10px 26px rgba(0,0,0,.4);
}
.side-nav.left { left: max(10px, 1.5vw); background: #334155; border-color: #94a3b8; }
.side-nav.right { right: max(10px, 1.5vw); }
.side-nav:disabled { opacity: .25; pointer-events: none; }

/* Header & Top Control Bar (ALL controls safely at TOP, zero bottom cutoff risk!) */
.top-bar { padding: 8px 16px 7px; background: #f1f5f9; border-bottom: 2px solid #cbd5e1; flex-shrink: 0; display: flex; flex-direction: column; gap: 6px; }
.top-controls { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 6px; }
.top-meta { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
.tag-class { background: #4f46e5; color: #fff; font-weight: 800; font-size: 12.5px; padding: 2px 9px; border-radius: 8px; }
.step-lbl { font-weight: 800; color: #1e293b; font-size: 14.5px; }
.target-pill { font-weight: 800; font-size: 12.5px; color: #4f46e5; background: #eef2ff; padding: 2px 9px; border-radius: 8px; border: 1.5px solid #c7d2fe; }
.prog-track { width: 100%; height: 9px; background: #e2e8f0; border-radius: 999px; overflow: hidden; }
.prog-fill { height: 100%; background: #10b981; border-radius: 999px; transition: width .5s, background .3s; }

/* Main Stage & Slides */
.main-stage { flex: 1; padding: 12px 20px; overflow: hidden; display: flex; align-items: center; justify-content: center; background: rgba(255,251,235,.45); min-height: 0; }
.slide { display: none; width: 100%; height: 100%; flex-direction: column; justify-content: space-between; gap: 10px; animation: fadeSlide .22s ease-out; }
.slide.active { display: flex; }
@keyframes fadeSlide { from { opacity: 0; transform: translateY(4px); } to { opacity: 1; transform: translateY(0); } }

/* Shared Grids & Cards */
.grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; flex: 1; min-height: 0; }
.grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; flex: 1; min-height: 0; }
.grid-5 { display: grid; grid-template-columns: repeat(5, 1fr); gap: 8px; }
.grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; }
.plan-card { border-radius: 18px; border: 3px solid transparent; padding: 8px; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; box-shadow: 0 2px 6px rgba(0,0,0,.06); }
.plan-card:hover { filter: brightness(.97); }
.plan-badge { margin-top: 4px; font-weight: 900; font-size: 12px; padding: 2px 9px; border-radius: 999px; }

/* Slide 3 Classroom Commands & Slide 6 Vocab Intro Cards */
.cmd-card { border-radius: 20px; border: 3px solid transparent; padding: 8px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; text-align: center; box-shadow: 0 3px 8px rgba(0,0,0,.06); }
.cmd-ico { font-size: clamp(34px, 5vh, 48px); line-height: 1; }
.cmd-lbl { font-weight: 800; font-size: clamp(14px, 1.8vw, 19px); line-height: 1.15; }
.cmd-card.lit { transform: scale(1.06); box-shadow: 0 0 0 4px #4f46e5, 0 10px 22px rgba(79,70,229,.28); z-index: 2; }
.vocab-card { background: #fff; border: 3px solid #fbbf24; border-radius: 18px; padding: 8px 10px; display: flex; align-items: center; justify-content: center; gap: 10px; box-shadow: 0 3px 8px rgba(0,0,0,.06); color: #1e293b; }
.vocab-card:hover { background: #fffbeb; border-color: #f59e0b; }
.vocab-ico { font-size: clamp(28px, 4vh, 40px); line-height: 1; }
.vocab-word { font-weight: 800; font-size: clamp(16px, 2.2vw, 22px); text-align: left; line-height: 1.1; }
.vocab-card.lit { background: #fef3c7; border-color: #d97706; transform: scale(1.05); box-shadow: 0 0 0 4px rgba(245,158,11,.45); z-index: 2; }

/* Embedded Audio Player Bar */
.audio-bar { background: #312e81; color: #fff; border-radius: 16px; padding: 8px 14px; display: flex; align-items: center; justify-content: space-between; gap: 10px; box-shadow: 0 4px 12px rgba(0,0,0,.15); flex-wrap: wrap; }
.audio-controls { display: flex; align-items: center; gap: 8px; flex: 1; min-width: 240px; }
.audio-btn { background: #10b981; color: #fff; font-family: var(--font-display); font-weight: 800; font-size: 14px; padding: 7px 14px; border-radius: 12px; box-shadow: 0 2px 6px rgba(0,0,0,.2); white-space: nowrap; }
.audio-btn.playing { background: #f43f5e; }
.audio-restart { background: #4338ca; color: #fff; font-weight: 800; font-size: 14px; padding: 7px 10px; border-radius: 10px; }
.scrub-wrap { flex: 1; display: flex; align-items: center; gap: 8px; min-width: 110px; }
.scrub-bar { flex: 1; height: 10px; background: #4338ca; border-radius: 999px; overflow: hidden; cursor: pointer; position: relative; }
.scrub-fill { height: 100%; width: 0%; background: #fbbf24; border-radius: 999px; transition: width .12s linear; }
.audio-time { font-size: 12px; font-weight: 800; color: #fde68a; font-variant-numeric: tabular-nums; white-space: nowrap; }
.beat-btn { background: #fbbf24; color: #0f172a; font-family: var(--font-display); font-weight: 800; font-size: 12.5px; padding: 6px 11px; border-radius: 10px; white-space: nowrap; }
.beat-btn.active { background: #f43f5e; color: #fff; }
@keyframes thump { 0%,100% { transform: scale(1); } 30% { transform: scale(1.18); } }
.beat-thump { animation: thump .4918s infinite; display: inline-block; }

/* Slide 2 Weather & Banners */
.banner { border-radius: 18px; padding: 10px 16px; display: flex; align-items: center; justify-content: space-between; gap: 12px; border: 3px solid transparent; }
.weather-btn { background: #fff; border: 3px solid #e2e8f0; border-radius: 16px; padding: 10px 4px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; }
.weather-btn.selected { background: #fde68a; border-color: #f59e0b; transform: scale(1.05); box-shadow: 0 0 0 3px rgba(251,191,36,.45); }

/* Slide 4 Colour Spotlight */
.spotlight { flex: 1; border-radius: 22px; border: 4px solid #cbd5e1; background: #fff; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; padding: 10px 18px; transition: background .2s, border-color .2s; }
.col-row { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; }
.col-btn { font-family: var(--font-display); font-weight: 800; font-size: 16px; padding: 7px 15px; border-radius: 12px; border: 2.5px solid rgba(0,0,0,.22); box-shadow: 0 3px 6px rgba(0,0,0,.1); }

/* Slide 5: 3D Flip-Over Brainstorm Cards (Image Front -> Image + Word Back) */
.flip-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; flex: 1; min-height: 0; }
.flip-card { background: transparent; perspective: 950px; width: 100%; height: 100%; padding: 0; }
.flip-inner { position: relative; width: 100%; height: 100%; transform-style: preserve-3d; transition: transform .48s cubic-bezier(.22,1.2,.36,1); }
.flip-card.flipped .flip-inner { transform: rotateY(180deg); }
.flip-face {
  position: absolute; inset: 0; backface-visibility: hidden; -webkit-backface-visibility: hidden;
  border-radius: 18px; display: flex; flex-direction: column; align-items: center; justify-content: center;
  box-shadow: 0 3px 8px rgba(0,0,0,.08); padding: 6px;
}
.flip-front { background: #fff; border: 3px solid #94a3b8; }
.flip-front:hover { background: #f0f9ff; border-color: #0284c7; }
.flip-front .front-ico { font-size: clamp(38px, 5.2vh, 56px); line-height: 1; }
.flip-front .tap-dot { position: absolute; top: 7px; right: 9px; font-size: 13px; font-weight: 900; color: #94a3b8; }
.flip-back {
  transform: rotateY(180deg);
  background: #d1fae5; border: 3.5px solid #10b981; color: #064e3b;
  flex-direction: row; gap: 8px; padding: 6px 10px;
}
.flip-back .back-ico { font-size: clamp(26px, 3.6vh, 36px); }
.flip-back .back-word { font-family: var(--font-display); font-weight: 800; font-size: clamp(16px, 2.2vw, 22px); text-align: left; line-height: 1.1; }
.flip-back .back-chk { position: absolute; top: 6px; right: 8px; font-size: 15px; }

/* Slide 6: Lined Notebook + Looping Drawing GIF */
.notebook {
  flex: 1; width: 100%; border-radius: 22px; border: 5px solid #7c3aed; padding: 14px 18px;
  background-color: #fffef7;
  background-image: repeating-linear-gradient(to bottom, transparent 0, transparent 28px, #cbd5e1 28px, #cbd5e1 30px);
  background-position: 0 16px;
  display: flex; flex-direction: column; justify-content: space-between; gap: 8px; min-height: 0;
}
.draw-layout { display: grid; grid-template-columns: 1.12fr 1fr; gap: 14px; flex: 1; align-items: center; min-height: 0; }
.gif-frame { height: 100%; max-height: 100%; background: #fffdf5; border: 3px solid #a855f7; border-radius: 18px; overflow: hidden; display: flex; align-items: center; justify-content: center; box-shadow: 0 4px 12px rgba(124,58,237,.15); }
.gif-frame img { width: 100%; height: 100%; object-fit: contain; display: block; }
.frame-box { background: rgba(255,255,255,.96); border: 4px solid #f59e0b; border-radius: 18px; padding: 14px 16px; display: flex; flex-direction: column; justify-content: center; gap: 8px; box-shadow: 0 4px 10px rgba(0,0,0,.07); }

/* Slide 7 Flashcard */
.true-card { flex: 1; background: #fff; border: 4px solid #fb923c; border-radius: 24px; padding: 14px; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; gap: 8px; box-shadow: 0 6px 18px rgba(0,0,0,.08); }
.true-card.silly { background: #faf5ff; border-color: #a855f7; }

/* Footer Control Dock */
.dock { padding: 8px 16px; background: #f1f5f9; border-top: 2px solid #e2e8f0; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; flex-shrink: 0; }
.dock-pill { display: flex; align-items: center; gap: 6px; background: #fff; border: 2px solid #cbd5e1; border-radius: 12px; padding: 4px 8px; }
.dot { width: 10px; height: 10px; border-radius: 50%; background: #cbd5e1; padding: 0; }
.dot.active { background: #4f46e5; transform: scale(1.25); }
@media (prefers-reduced-motion: reduce) {
  .flip-inner { transition: none; }
  .beat-thump { animation: none; }
}
"""
