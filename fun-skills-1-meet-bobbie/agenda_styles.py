"""100% zero-Wi-Fi Smartboard Safe-Zone CSS (Top controls + chest-height side arrows)."""

CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, -apple-system, sans-serif; }
html, body {
  width: 100vw; height: 100vh; overflow: hidden; background: #1e293b; color: #1e293b;
  user-select: none; -webkit-tap-highlight-color: transparent;
}
button { font-family: inherit; cursor: pointer; border: none; transition: transform .13s, background .15s; }
button:active { transform: scale(.96); }
button:disabled { opacity: .28; cursor: default; transform: none; }

/* Outer Smart Board Dead-Zone Margin (Extra bottom clearance above pen tray / taskbar!) */
.viewport {
  width: 100vw; height: 100vh; padding: 4vh 7.5vw 13vh 7.5vw;
  display: flex; align-items: center; justify-content: center; overflow: hidden; position: relative;
}
.safe-zone {
  width: 100%; height: 100%; max-width: 1040px; max-height: 78vh;
  background: #0f172a; border-radius: 24px; border: 4px solid #cbd5e1;
  box-shadow: 0 24px 60px rgba(0,0,0,.48);
  display: flex; flex-direction: column; overflow: hidden;
  transform-origin: center center; transition: transform .2s ease-out;
}

/* Chest-Height Side Navigation Arrows (5'5" Sweet Spot — NEVER near bottom cutoff!) */
.side-nav {
  position: fixed; top: 44%; transform: translateY(-50%); z-index: 30;
  width: 58px; height: 96px; border-radius: 20px;
  background: #4f46e5; color: #fff; border: 3px solid #fde047;
  font-size: 30px; font-weight: 900; display: flex; align-items: center; justify-content: center;
  box-shadow: 0 10px 26px rgba(0,0,0,.42);
}
.side-nav.left { left: max(10px, 1.4vw); background: #334155; border-color: #94a3b8; }
.side-nav.right { right: max(10px, 1.4vw); }

/* Top Control Bar */
.top-bar {
  padding: 8px 14px 7px; background: #f1f5f9; border-bottom: 2px solid #cbd5e1;
  display: flex; flex-direction: column; gap: 6px; flex-shrink: 0;
}
.top-row { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 6px; }
.dock-pill { display: flex; align-items: center; gap: 6px; background: #fff; border: 2px solid #cbd5e1; border-radius: 12px; padding: 4px 8px; }
.prog-track { width: 100%; height: 8px; background: #e2e8f0; border-radius: 999px; overflow: hidden; }
.prog-fill { height: 100%; background: #10b981; border-radius: 999px; transition: width .5s, background .3s; }
.dot { width: 10px; height: 10px; border-radius: 50%; background: #cbd5e1; padding: 0; }
.dot.active { background: #4f46e5; transform: scale(1.25); }

/* 16:9 Slide Visual Stage */
.stage-wrap {
  flex: 1; min-height: 0; background: #1e293b;
  display: flex; align-items: center; justify-content: center; padding: 8px;
}
.slide-frame {
  position: relative; aspect-ratio: 16 / 9; height: 100%; max-width: 100%; max-height: 100%;
  border-radius: 14px; overflow: hidden; box-shadow: 0 12px 30px rgba(0,0,0,.35); background: #fff;
}
.slide-img { width: 100%; height: 100%; object-fit: fill; display: block; }

/* Clickable Hotspot Overlays on Slide 1 (6 Plan Tiles + Hello Card) & Slide 8 (Goodbye Card) */
.hotspot {
  position: absolute; background: transparent; border: 3px solid transparent; border-radius: 14px;
  transition: background .15s, border-color .15s;
}
.hotspot:hover { background: rgba(253, 224, 71, 0.16); border-color: rgba(253, 224, 71, 0.85); }

/* Embedded Song Control Ribbon (Docked cleanly inside Top Bar whenever Hello or Goodbye slide is open!) */
.song-bar {
  display: none; background: #1e1b4b; color: #fff; padding: 7px 14px;
  align-items: center; justify-content: space-between; gap: 10px; border-bottom: 2px solid #fbbf24; flex-shrink: 0;
}
.song-bar.show { display: flex; }
.song-btn { background: #10b981; color: #fff; font-weight: 800; font-size: 14.5px; padding: 7px 16px; border-radius: 11px; white-space: nowrap; }
.song-btn.playing { background: #f43f5e; }
.song-rst { background: #4338ca; color: #fff; font-weight: 800; font-size: 14px; padding: 7px 11px; border-radius: 10px; }
.scrub-bar { flex: 1; height: 11px; background: #4338ca; border-radius: 999px; overflow: hidden; cursor: pointer; min-width: 120px; }
.scrub-fill { height: 100%; width: 0%; background: #fbbf24; border-radius: 999px; transition: width .12s linear; }
.song-time { font-size: 13px; font-weight: 800; color: #fde68a; font-variant-numeric: tabular-nums; white-space: nowrap; }
"""
