"""Pure-CSS offline styling for Class IV C Day 3 HTML5 deck (zero CDN, Smartboard-safe central stage!)."""

IVC_CSS = """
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
.stage{flex:1;min-width:0;min-height:0;background:#fffbeb;border-radius:20px;border:4px solid #fbbf24;padding:11px 15px;display:flex;flex-direction:column;overflow:hidden;position:relative;}
.slide{display:none;flex:1;min-height:0;flex-direction:column;gap:8px;overflow:hidden;}
.slide.active{display:flex;}
.banner{display:flex;align-items:center;justify-content:space-between;border:3px solid #cbd5e1;border-radius:14px;padding:6px 12px;gap:10px;flex-shrink:0;}
.card{background:#fff;border:3px solid #cbd5e1;border-radius:16px;padding:9px 12px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:10px;flex:1;min-height:0;}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;flex:1;min-height:0;}
.sq-grid-3x2{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(2,1fr);gap:9px;flex:1;min-height:0;}
.sq-tile{background:#fff;border:3px solid #6366f1;border-radius:16px;padding:8px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;min-height:0;}
.sq-ico{font-size:clamp(26px,4vh,36px);line-height:1;}
.sq-lbl{font-size:15.5px;font-weight:900;color:#1e1b4b;line-height:1.15;}
.sq-min{font-size:12px;font-weight:900;color:#fff;padding:2px 10px;border-radius:999px;}
.talk-svg{width:80px;height:56px;flex-shrink:0;}
.wbtn{flex:1;background:#fff;border:2.5px solid #7dd3fc;border-radius:11px;padding:4px 5px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;font-weight:800;color:#0c4a6e;}
.wbtn.on{background:#0284c7;color:#fff;border-color:#0369a1;}
.tbtn{flex:1;background:#fff;border:2.5px solid #fda4af;border-radius:11px;padding:4px 5px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;font-weight:800;color:#881337;}
.tbtn.on{background:#e11d48;color:#fff;border-color:#be123c;}
.v-grid{display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);gap:8px;flex:1;min-height:0;}
.flip-card{perspective:900px;background:transparent;padding:0;min-height:0;}
.flip-inner{position:relative;width:100%;height:100%;transition:transform .42s;transform-style:preserve-3d;}
.flip-card.flipped .flip-inner{transform:rotateY(180deg);}
.flip-face{position:absolute;inset:0;backface-visibility:hidden;border-radius:14px;border:3px solid #38bdf8;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:5px;gap:2px;overflow:hidden;}
.flip-back{transform:rotateY(180deg);background:#e0f2fe;border-color:#0284c7;}
.fc-img{max-width:92%;max-height:74%;object-fit:contain;border-radius:7px;}
.fc-img-sm{max-width:74%;max-height:54%;object-fit:contain;border-radius:6px;}
.fc-lbl{font-size:clamp(15px,2.3vh,20px);font-weight:900;color:#0c4a6e;}
.drop-row{display:grid;grid-template-columns:1fr 1fr 1.25fr;gap:8px;flex-shrink:0;}
.drop-slot{background:#fff;border:3px dashed #818cf8;border-radius:14px;padding:6px 10px;display:flex;flex-direction:column;align-items:center;justify-content:center;cursor:pointer;min-height:66px;}
.drop-slot.filled{border-style:solid;background:#eef2ff;border-color:#4f46e5;}
.drop-slot.good{border-style:solid;background:#d1fae5;border-color:#059669;}
.bank-row{display:grid;grid-template-columns:.85fr .75fr 2.1fr;gap:8px;flex:1;min-height:0;}
.bank-col{background:#fff;border:3px solid #cbd5e1;border-radius:14px;padding:6px 8px;display:flex;flex-direction:column;gap:5px;min-height:0;overflow-y:auto;}
.drag-chip{background:#f8fafc;border:2px solid #94a3b8;border-radius:10px;padding:5px 8px;font-weight:900;font-size:15px;text-align:center;cursor:pointer;color:#0f172a;}
.drag-chip:hover{background:#eef2ff;border-color:#6366f1;}
.abc-grid{display:grid;grid-template-columns:repeat(7,1fr);grid-template-rows:repeat(4,1fr);gap:6px;flex:1;min-height:0;}
.abc-tile{background:#fff;border:2.5px solid #818cf8;border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:3px;gap:1px;}
.abc-tile.vow{background:#fdf2f8;border-color:#ec4899;}
.abc-tile.lit{background:#fef08a;border-color:#ca8a04;transform:scale(1.05);}
.qa-btn{background:#fff;border:3px solid #818cf8;border-radius:14px;padding:10px 14px;font-weight:900;font-size:19px;text-align:left;color:#1e1b4b;display:flex;align-items:center;justify-content:space-between;}
.qa-btn.sel{background:#fef08a;border-color:#ca8a04;box-shadow:0 0 0 3px #fde047;}
.qa-btn.ok{background:#d1fae5;border-color:#059669;color:#065f46;}
.vid-box{background:#1e1b4b;border:3px solid #f59e0b;border-radius:15px;padding:7px 10px;display:flex;gap:10px;min-height:0;}
.vid-box.expanded{position:fixed;inset:24px;z-index:200;flex-direction:column!important;height:auto!important;box-shadow:0 20px 60px rgba(0,0,0,.7);}
.vid-el{width:100%;flex:1;min-height:0;border-radius:10px;background:#000;object-fit:contain;}
.audio-bar{display:flex;align-items:center;gap:10px;background:#1e1b4b;color:#fff;border:3px solid #f59e0b;border-radius:14px;padding:7px 14px;flex-shrink:0;}
.song-btn{background:#10b981;color:#fff;font-weight:900;font-size:14px;padding:7px 14px;border-radius:10px;white-space:nowrap;}
.scrub{flex:1;height:12px;background:#312e81;border-radius:999px;overflow:hidden;cursor:pointer;}
.scrub-fill{height:100%;width:0%;background:#fbbf24;transition:width .1s linear;}
.pill-box{display:flex;align-items:center;gap:6px;background:#fff;border:2px solid #cbd5e1;border-radius:11px;padding:3px 9px;}
.modal-bg{display:none;position:fixed;inset:0;background:rgba(15,23,42,.68);z-index:300;align-items:center;justify-content:center;padding:24px;}
.modal-bg.open{display:flex;}
.modal-card{background:#fff;border:4px solid #4f46e5;border-radius:20px;padding:18px 22px;max-width:720px;width:100%;}
"""
