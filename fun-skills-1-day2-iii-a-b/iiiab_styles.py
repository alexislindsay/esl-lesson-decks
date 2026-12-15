"""Pure offline CSS for Classes III A & III B Day 2 HTML5 Smartboard deck (zero CDN, zero scrolling)."""

IIIAB_CSS = """
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent;}
html,body{width:100%;height:100%;overflow:hidden;font-family:'Trebuchet MS','Comic Sans MS','Segoe UI',system-ui,sans-serif;background:#1e1b4b;color:#0f172a;user-select:none;}
.fd{font-family:'Fredoka','Comic Sans MS','Trebuchet MS',sans-serif;}
button{cursor:pointer;font-family:inherit;border:none;}
.shell{width:100vw;height:100vh;display:flex;flex-direction:column;background:linear-gradient(135deg,#fffbeb 0%,#fef3c7 50%,#e0f2fe 100%);}
.topbar{height:50px;background:#fff;border-bottom:3px solid #f59e0b;display:flex;align-items:center;justify-content:space-between;padding:0 12px;gap:8px;flex-shrink:0;z-index:20;}
.top-l,.top-r{display:flex;align-items:center;gap:8px;}
.step-pill{background:#4f46e5;color:#fff;font-weight:900;font-size:13px;padding:4px 10px;border-radius:999px;white-space:nowrap;}
.top-title{font-weight:900;font-size:15px;color:#1e1b4b;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:34vw;}
.stage-wrap{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:8px 10px;gap:10px;}
.nav-arrow{width:54px;height:128px;border-radius:18px;background:#4f46e5;color:#fff;font-size:28px;font-weight:900;box-shadow:0 6px 14px rgba(30,27,75,.28);flex-shrink:0;transition:transform .12s;}
.nav-arrow:active{transform:scale(.93);}
.stage{flex:1;height:100%;max-width:1180px;background:rgba(255,255,255,.94);border:4px solid #fbbf24;border-radius:22px;box-shadow:0 10px 26px rgba(30,27,75,.16);position:relative;overflow:hidden;}
.slide{position:absolute;inset:0;padding:12px 16px;display:none;flex-direction:column;gap:9px;overflow:hidden;}
.slide.active{display:flex;}
.banner{background:#fef3c7;border:2.5px solid #f59e0b;border-radius:14px;padding:6px 14px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-shrink:0;}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:10px;flex:1;min-height:0;}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;flex:1;min-height:0;}
.card{background:#fff;border:3px solid #cbd5e1;border-radius:16px;padding:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;min-height:0;}
.sq-grid{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:10px;flex:1;min-height:0;}
.sq-tile{background:#fff;border:3px solid #cbd5e1;border-radius:16px;padding:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:5px;transition:transform .12s;}
.sq-tile:hover{transform:translateY(-2px);}
.sq-ico{font-size:32px;line-height:1;}
.sq-lbl{font-weight:900;font-size:19px;color:#1e1b4b;text-align:center;}
.sq-min{font-size:13px;font-weight:900;color:#fff;padding:3px 12px;border-radius:999px;}
.vid-bar{display:flex;align-items:center;gap:12px;background:#1e1b4b;color:#fff;border-radius:14px;padding:7px 14px;flex-shrink:0;}
.vid-box{width:146px;height:82px;border-radius:10px;overflow:hidden;border:2.5px solid #fbbf24;background:#000;flex-shrink:0;}
.vid-box video{width:100%;height:100%;object-fit:contain;display:block;}
.vid-box.expanded{position:fixed;inset:58px 26px 26px 26px;width:auto;height:auto;z-index:80;border:5px solid #fbbf24;box-shadow:0 0 0 9999px rgba(15,23,42,.82);}
.wbtn,.tbtn{background:#fff;border:2.5px solid #cbd5e1;border-radius:11px;padding:4px 8px;display:flex;flex-direction:column;align-items:center;font-weight:900;}
.wbtn.on,.tbtn.on{background:#fef3c7;border-color:#f59e0b;box-shadow:0 0 0 3px rgba(245,158,11,.25);}
.talk-svg{width:78px;height:56px;flex-shrink:0;}
.abc-grid{display:grid;grid-template-columns:repeat(7,1fr);grid-template-rows:repeat(4,1fr);gap:6px;flex:1;min-height:0;}
.abc-tile{background:#fff;border:2.5px solid #818cf8;border-radius:11px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:2px;transition:transform .1s;}
.abc-tile.vow{background:#fdf2f8;border-color:#ec4899;}
.abc-tile.lit{background:#fef3c7;border-color:#f59e0b;transform:scale(1.06);}
.pill-box{display:flex;align-items:center;gap:6px;background:#fff;border:2.5px solid #cbd5e1;border-radius:11px;padding:3px 9px;}
.ltr-slot{min-width:44px;height:58px;border-radius:12px;border:3px solid #6366f1;background:#fff;display:inline-flex;align-items:center;justify-content:center;font-size:32px;font-weight:900;color:#1e1b4b;padding:0 6px;}
.ltr-slot.gap{background:#fef3c7;border:3px dashed #d97706;color:#d97706;cursor:pointer;}
.ltr-slot.gap.rev{background:#d1fae5;border:3px solid #059669;color:#065f46;}
.audio-bar{display:flex;align-items:center;gap:10px;background:#1e1b4b;color:#fff;padding:8px 14px;border-radius:14px;flex-shrink:0;}
.song-btn{background:#10b981;color:#fff;font-weight:900;font-size:14.5px;padding:7px 14px;border-radius:10px;white-space:nowrap;}
.scrub{flex:1;height:11px;background:#475569;border-radius:999px;overflow:hidden;cursor:pointer;}
.scrub-fill{height:100%;width:0%;background:#fbbf24;}
.modal-bg{position:fixed;inset:0;background:rgba(15,23,42,.6);display:none;align-items:center;justify-content:center;z-index:90;}
.modal-bg.open{display:flex;}
.modal-card{background:#fff;border:4px solid #4f46e5;border-radius:20px;max-width:680px;width:92%;padding:18px 22px;box-shadow:0 20px 50px rgba(0,0,0,.35);}
"""
