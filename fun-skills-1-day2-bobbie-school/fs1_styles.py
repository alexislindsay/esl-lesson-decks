"""Pure-CSS offline styling for Class III C Day 2 HTML5 deck (zero CDN, Smartboard-safe central stage!)."""

FS1_CSS = """
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent;}
html,body{height:100%;width:100%;overflow:hidden;font-family:'Segoe UI',system-ui,-apple-system,sans-serif;background:#1e1b4b;color:#0f172a;user-select:none;}
.fd{font-family:'Trebuchet MS','Segoe UI',system-ui,sans-serif;}
button{cursor:pointer;border:none;font-family:inherit;transition:transform .12s,box-shadow .12s;}
button:active{transform:scale(.96);}
.shell{display:flex;flex-direction:column;height:100vh;width:100vw;padding:8px 12px;gap:7px;}
.topbar{display:flex;align-items:center;justify-content:space-between;background:#fff;border-radius:14px;padding:6px 14px;border:3px solid #6366f1;flex-shrink:0;gap:10px;}
.top-l{display:flex;align-items:center;gap:10px;min-width:0;}
.step-pill{background:#4f46e5;color:#fff;font-weight:900;font-size:13px;padding:4px 12px;border-radius:999px;white-space:nowrap;}
.top-title{font-size:16px;font-weight:900;color:#1e1b4b;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.top-r{display:flex;align-items:center;gap:8px;flex-shrink:0;}
.stage-wrap{position:relative;flex:1;min-height:0;display:flex;align-items:stretch;gap:8px;}
.nav-arrow{width:46px;flex-shrink:0;background:rgba(255,255,255,.94);color:#312e81;border:3px solid #818cf8;border-radius:16px;font-size:28px;font-weight:900;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 12px rgba(0,0,0,.22);}
.nav-arrow:hover{background:#eef2ff;}
.stage{flex:1;min-width:0;min-height:0;background:#fffbeb;border-radius:20px;border:4px solid #fbbf24;padding:12px 16px;display:flex;flex-direction:column;overflow:hidden;position:relative;}
.slide{display:none;flex:1;min-height:0;flex-direction:column;gap:9px;overflow:hidden;}
.slide.active{display:flex;}
.banner{display:flex;align-items:center;justify-content:space-between;border:3px solid #cbd5e1;border-radius:14px;padding:6px 14px;gap:10px;flex-shrink:0;}
.card{background:#fff;border:3px solid #cbd5e1;border-radius:16px;padding:10px 12px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:10px;flex:1;min-height:0;}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;flex:1;min-height:0;}
.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:9px;flex:1;min-height:0;}
.agenda-wrap{display:grid;grid-template-columns:1fr 1fr;gap:10px;flex:1;min-height:0;}
.hour-box{border:3px solid #a5b4fc;border-radius:16px;padding:8px 10px;display:flex;flex-direction:column;gap:7px;min-height:0;}
.sq-grid{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(2,1fr);gap:7px;flex:1;min-height:0;}
.sq-tile{background:#fff;border:3px solid #6366f1;border-radius:14px;padding:6px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;min-height:0;}
.sq-ico{font-size:clamp(22px,3.2vh,30px);line-height:1;}
.sq-lbl{font-size:13px;font-weight:900;color:#1e1b4b;line-height:1.15;}
.sq-min{font-size:11px;font-weight:900;color:#fff;padding:1px 8px;border-radius:999px;}
.talk-svg{width:84px;height:60px;flex-shrink:0;}
.wbtn{flex:1;background:#fff;border:2.5px solid #7dd3fc;border-radius:11px;padding:4px 6px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;font-weight:800;color:#0c4a6e;}
.wbtn.on{background:#0284c7;color:#fff;border-color:#0369a1;box-shadow:0 3px 10px rgba(2,132,199,.35);}
.tbtn{flex:1;background:#fff;border:2.5px solid #fda4af;border-radius:11px;padding:4px 6px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;font-weight:800;color:#881337;}
.tbtn.on{background:#e11d48;color:#fff;border-color:#be123c;box-shadow:0 3px 10px rgba(225,29,72,.35);}
.bank-grid{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:10px;flex:1;min-height:0;}
.bank-box{border:3px solid #cbd5e1;border-radius:16px;padding:8px 10px;display:flex;flex-direction:column;gap:7px;min-height:0;}
.bank-words{display:grid;grid-template-columns:1fr 1fr;gap:7px;flex:1;min-height:0;}
.w-chip{background:#fff;border:2.5px solid #cbd5e1;border-radius:12px;display:flex;align-items:center;justify-content:center;gap:6px;font-size:clamp(18px,2.7vh,24px);font-weight:900;color:#0f172a;padding:4px 8px;}
.w-chip:hover{transform:scale(1.03);}
.tricky{color:#db2777;text-decoration:underline;text-decoration-thickness:3px;}
.no-hl .tricky{color:inherit;text-decoration:none;}
.abc-grid{display:grid;grid-template-columns:repeat(7,1fr);grid-template-rows:repeat(4,1fr);gap:6px;flex:1;min-height:0;}
.abc-tile{background:#fff;border:2.5px solid #818cf8;border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:3px;gap:1px;}
.abc-tile.vow{background:#fdf2f8;border-color:#ec4899;}
.abc-tile.lit{background:#fef08a;border-color:#ca8a04;transform:scale(1.05);box-shadow:0 4px 12px rgba(202,138,4,.35);}
.v-grid{display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);gap:9px;flex:1;min-height:0;}
.flip-card{perspective:900px;background:transparent;padding:0;min-height:0;}
.flip-inner{position:relative;width:100%;height:100%;transition:transform .42s;transform-style:preserve-3d;}
.flip-card.flipped .flip-inner{transform:rotateY(180deg);}
.flip-face{position:absolute;inset:0;backface-visibility:hidden;border-radius:15px;border:3px solid #38bdf8;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:6px;gap:3px;overflow:hidden;}
.flip-back{transform:rotateY(180deg);background:#e0f2fe;border-color:#0284c7;}
.fc-img{max-width:92%;max-height:78%;object-fit:contain;border-radius:8px;}
.fc-img-sm{max-width:75%;max-height:56%;object-fit:contain;border-radius:6px;}
.fc-lbl{font-size:clamp(16px,2.4vh,22px);font-weight:900;color:#0c4a6e;}
.miss-slots{display:flex;align-items:center;justify-content:center;gap:8px;flex-wrap:wrap;}
.mslot{min-width:46px;height:56px;border-radius:12px;border:3px solid #4f46e5;background:#eef2ff;font-size:32px;font-weight:900;color:#1e1b4b;display:flex;align-items:center;justify-content:center;padding:0 10px;}
.mslot.blank{border-style:dashed;border-color:#db2777;background:#fdf2f8;color:#db2777;}
.mslot.ok{border-style:solid;border-color:#059669;background:#d1fae5;color:#065f46;}
.lkey{background:#fff;border:3px solid #818cf8;border-radius:13px;font-size:26px;font-weight:900;color:#1e1b4b;padding:8px 18px;min-width:56px;}
.lkey:hover{background:#eef2ff;}
.vid-box{background:#1e1b4b;border:3px solid #f59e0b;border-radius:16px;padding:8px 10px;display:flex;flex-direction:column;gap:6px;min-height:0;}
.vid-box.expanded{position:fixed;inset:24px;z-index:200;box-shadow:0 20px 60px rgba(0,0,0,.7);}
.vid-el{width:100%;flex:1;min-height:0;border-radius:10px;background:#000;object-fit:contain;}
.audio-bar{display:flex;align-items:center;gap:10px;background:#1e1b4b;color:#fff;border:3px solid #f59e0b;border-radius:14px;padding:7px 14px;flex-shrink:0;}
.song-btn{background:#10b981;color:#fff;font-weight:900;font-size:14px;padding:7px 14px;border-radius:10px;white-space:nowrap;}
.scrub{flex:1;height:12px;background:#312e81;border-radius:999px;overflow:hidden;cursor:pointer;}
.scrub-fill{height:100%;width:0%;background:#fbbf24;transition:width .1s linear;}
.pill-box{display:flex;align-items:center;gap:6px;background:#fff;border:2px solid #cbd5e1;border-radius:11px;padding:3px 9px;}
.modal-bg{display:none;position:fixed;inset:0;background:rgba(15,23,42,.68);z-index:300;align-items:center;justify-content:center;padding:24px;}
.modal-bg.open{display:flex;}
.modal-card{background:#fff;border:4px solid #4f46e5;border-radius:20px;padding:18px 22px;max-width:720px;width:100%;box-shadow:0 20px 50px rgba(0,0,0,.45);}
.pair-btn{background:#fff;border:3px solid #818cf8;border-radius:14px;padding:8px 6px;font-weight:900;font-size:17px;color:#1e1b4b;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;}
.pair-btn.done{background:#d1fae5;border-color:#059669;color:#065f46;}
"""
