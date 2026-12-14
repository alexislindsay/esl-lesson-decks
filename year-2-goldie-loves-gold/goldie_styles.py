"""100% zero-Wi-Fi pure CSS for Year 2 'Goldie Loves Gold!' (Android Smartboard safe, zero Tailwind CDN)."""

CSS = """
:root { --fd: 'Fredoka','Trebuchet MS','Segoe UI',system-ui,sans-serif; --fb: 'Nunito','Segoe UI',system-ui,sans-serif; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: 100%; height: 100%; overflow: hidden; background: #0b132b; font-family: var(--fb); color: #1e293b; user-select: none; -webkit-tap-highlight-color: transparent; }
h1, h2, h3, .fd { font-family: var(--fd); }
button { font-family: inherit; cursor: pointer; border: none; transition: transform .13s, background .15s, border-color .15s; }
button:active { transform: scale(.96); }
button:disabled { opacity: .28; cursor: default; transform: none; }

.app { width: 100%; height: 100%; display: flex; flex-direction: column; padding: 10px 72px 16px 72px; background: radial-gradient(circle at top,#162447,#0b132b); }
.deck { flex: 1; min-height: 0; max-width: 1180px; width: 100%; margin: 0 auto; background: linear-gradient(180deg,#fffdf7,#fef9ec); border-radius: 24px; border: 4px solid #f59e0b; display: flex; flex-direction: column; overflow: hidden; box-shadow: 0 22px 55px rgba(0,0,0,.55); position: relative; }

/* Chest-Height Side Arrows (5'5" friendly, no translateY bug) */
.side-nav { position: fixed; top: calc(46% - 46px); z-index: 9999; width: 54px; height: 92px; border-radius: 18px; background: #d97706; color: #fff; border: 3px solid #fef08a; font-size: 28px; font-weight: 900; display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 24px rgba(0,0,0,.45); }
.side-nav.left { left: 10px; background: #334155; border-color: #94a3b8; }
.side-nav.right { right: 10px; }
.side-nav:disabled { pointer-events: none; }

.top-bar { padding: 7px 14px; background: #fef3c7; border-bottom: 2px solid #fbbf24; display: flex; flex-direction: column; gap: 5px; flex-shrink: 0; }
.top-row { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 6px; }
.pill-box { display: flex; align-items: center; gap: 5px; background: #fff; border: 2px solid #fcd34d; border-radius: 11px; padding: 3px 7px; }
.prog-track { width: 100%; height: 7px; background: #fde68a; border-radius: 999px; overflow: hidden; }
.prog-fill { height: 100%; background: #d97706; border-radius: 999px; transition: width .5s; }
.dot { width: 9px; height: 9px; border-radius: 50%; background: #cbd5e1; padding: 0; }
.dot.active { background: #d97706; transform: scale(1.25); }

.stage { flex: 1; min-height: 0; padding: 14px 20px; overflow: hidden; display: flex; position: relative; }
.slide { display: none; width: 100%; height: 100%; flex-direction: column; justify-content: space-between; gap: 10px; position: relative; }
.slide.active { display: flex; }

.g2 { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; flex: 1; min-height: 0; }
.g3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; flex: 1; min-height: 0; }
.g3x2 { display: grid; grid-template-columns: repeat(3, 1fr); grid-template-rows: repeat(2, 1fr); gap: 12px; flex: 1; min-height: 0; }
.card { background: #fff; border-radius: 20px; border: 3px solid #fcd34d; padding: 12px; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; gap: 6px; min-height: 0; }
.story-img { width: 100%; height: 100%; object-fit: contain; border-radius: 16px; }

.gold-word { display: inline-block; background: linear-gradient(120deg,#b45309,#f59e0b,#fde047,#d97706); color: #fff; padding: 0 9px; border-radius: 9px; font-weight: 800; text-shadow: 0 1px 2px rgba(120,53,15,.6); }
.gold-btn { background: linear-gradient(135deg,#b45309,#f59e0b,#fef08a,#d97706); color: #451a03; font-family: var(--fd); font-weight: 800; border: 3px solid #fbbf24; border-radius: 16px; padding: 10px 16px; font-size: 20px; width: 100%; box-shadow: 0 6px 16px rgba(217,119,6,.3); }
.v-pill { display: inline-block; background: #dcfce7; color: #166534; border: 2px solid #86efac; padding: 0 8px; border-radius: 9px; font-weight: 800; }

.xmas-card { background: #fff; border: 4px solid #cbd5e1; border-radius: 20px; padding: 8px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; min-height: 0; }
.xmas-card img { width: 100%; max-height: 125px; object-fit: contain; }
.xmas-card.spot { border-color: #d97706; background: #fffbeb; transform: scale(1.04); box-shadow: 0 0 0 5px rgba(245,158,11,.4); }
.xmas-card.hid { background: #f3e8ff; border-color: #9333ea; }

.col-btn { border-radius: 22px; font-family: var(--fd); font-weight: 800; font-size: 34px; border: 4px solid rgba(255,255,255,.65); box-shadow: 0 8px 18px rgba(0,0,0,.15); display: flex; align-items: center; justify-content: center; }
.col-overlay { position: absolute; inset: 8px; border-radius: 24px; z-index: 40; display: none; flex-direction: column; align-items: center; justify-content: center; border: 6px solid #fff; box-shadow: 0 18px 45px rgba(0,0,0,.45); cursor: pointer; }
.col-overlay.open { display: flex; }

.audio-bar { background: #1e1b4b; color: #fff; border-radius: 12px; padding: 6px 10px; display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.song-btn { background: #10b981; color: #fff; font-family: var(--fd); font-weight: 800; font-size: 13px; padding: 5px 11px; border-radius: 9px; }
.song-btn.playing { background: #f43f5e; }
.scrub { flex: 1; min-width: 80px; height: 9px; background: #4338ca; border-radius: 999px; overflow: hidden; cursor: pointer; }
.scrub-fill { height: 100%; width: 0%; background: #fbbf24; }

.sparkle { position: fixed; pointer-events: none; font-size: 30px; z-index: 9999; animation: spFloat 1.1s ease-out forwards; }
@keyframes spFloat { 0% { opacity: 1; transform: translate(0,0) scale(.6); } 100% { opacity: 0; transform: translate(var(--tx),var(--ty)) scale(1.4); } }
.loud-on { box-shadow: 0 0 0 6px rgba(245,158,11,.55); transform: scale(1.02); }
"""
