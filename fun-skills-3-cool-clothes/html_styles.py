"""Smartboard-ready zero-Wi-Fi CSS (huge touch targets, 3D pop-up dice animation)."""

CSS = """
*{box-sizing:border-box;margin:0;padding:0;font-family:'Segoe UI',system-ui,sans-serif;-webkit-tap-highlight-color:transparent;}
body{background:#0f172a;color:#0f172a;height:100vh;display:flex;flex-direction:column;overflow:hidden;user-select:none;}
.stage{flex:1;display:flex;align-items:center;justify-content:center;padding:10px;position:relative;}
.slide{width:min(97vw,calc((100vh - 68px)*16/9));aspect-ratio:16/9;background:#f8fafc;border-radius:18px;padding:18px 26px;display:flex;flex-direction:column;gap:10px;box-shadow:0 20px 55px rgba(0,0,0,.45);overflow:hidden;position:relative;}
.slide.dark{background:linear-gradient(135deg,#4c1d95,#6d28d9);color:#fff;}
.top-row{display:flex;align-items:center;justify-content:space-between;gap:12px;}
.badge{padding:5px 14px;border-radius:999px;color:#fff;font-weight:900;font-size:13px;letter-spacing:.4px;}
h1{font-size:clamp(22px,2.5vw,36px);color:#581c87;line-height:1.1;}
.slide.dark h1{color:#fff;}
.sub{font-size:clamp(15px,1.4vw,20px);color:#475569;font-weight:700;margin-top:-4px;}
.slide.dark .sub{color:#fde047;}
.body{flex:1;display:flex;flex-direction:column;gap:10px;min-height:0;}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px;flex:1;min-height:0;}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;flex:1;min-height:0;}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;flex:1;min-height:0;}
.grid6{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;flex:1;min-height:0;}
.card{border:3px solid #cbd5e1;border-radius:16px;padding:12px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;transition:transform .15s,opacity .25s;}
.card.tap{cursor:pointer;}.card.tap:active{transform:scale(.96);}
.img-box{display:flex;align-items:center;justify-content:center;background:#fff;border:3px solid #7c3aed;border-radius:16px;padding:6px;overflow:hidden;min-height:0;}
.img-box img{max-width:100%;max-height:100%;object-fit:contain;border-radius:10px;}
.big-btn{padding:11px 20px;border:none;border-radius:14px;font-weight:900;font-size:clamp(15px,1.4vw,20px);cursor:pointer;color:#fff;background:#e11d48;box-shadow:0 4px 0 rgba(0,0,0,.22);transition:transform .12s;}
.big-btn:active{transform:translateY(2px) scale(.97);}
.big-btn.teal{background:#0d9488;}.big-btn.purple{background:#7c3aed;}.big-btn.amber{background:#d97706;}.big-btn.blue{background:#2563eb;}.big-btn.slate{background:#475569;}
.pill{padding:7px 14px;border-radius:999px;color:#fff;font-weight:900;font-size:clamp(14px,1.3vw,18px);text-align:center;}
.hidden{opacity:0!important;transform:scale(.9);pointer-events:none;}
.pop-in{animation:popIn .35s cubic-bezier(.22,1.3,.36,1);}
@keyframes popIn{0%{transform:scale(.45);opacity:0;}100%{transform:scale(1);opacity:1;}}
@keyframes dieTumble{0%{transform:scale(1.05) rotate(-18deg);}25%{transform:scale(1.18) rotate(16deg) translateY(-10px);}50%{transform:scale(1.08) rotate(-14deg);}75%{transform:scale(1.16) rotate(14deg) translateY(-8px);}100%{transform:scale(1.05) rotate(-18deg);}}
@keyframes glowPulse{0%,100%{box-shadow:0 0 0 3px #fff,0 0 18px rgba(250,204,21,.95);}50%{box-shadow:0 0 0 5px #fde047,0 0 28px rgba(225,29,72,.95);}}
.dice-modal{position:absolute;inset:0;background:rgba(15,23,42,.58);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;z-index:40;animation:popIn .22s ease-out;}
.die-3d{width:170px;height:170px;border-radius:28px;background:linear-gradient(145deg,#fff,#e2e8f0);border:6px solid #fde047;box-shadow:0 18px 40px rgba(0,0,0,.55),inset 0 -8px 0 #cbd5e1;display:grid;grid-template:repeat(3,1fr)/repeat(3,1fr);padding:20px;gap:10px;}
.die-3d.spin{animation:dieTumble .28s linear infinite;}
.pip{width:100%;height:100%;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fb7185,#be123c);}
.p17-wrap{position:relative;aspect-ratio:363/285;height:100%;max-height:100%;max-width:100%;width:auto;align-self:center;justify-self:center;border:3.5px solid #7c3aed;border-radius:14px;background:#fff;overflow:hidden;}
.p17-wrap img{display:block;width:100%;height:100%;object-fit:fill;}
.p17-hi{position:absolute;border:4.5px solid #7c3aed;border-radius:10px;background:rgba(253,224,71,.18);pointer-events:none;animation:glowPulse 1.1s infinite;}
.outfit-strip{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;flex:1;}
.slot-card{border:3px dashed #94a3b8;border-radius:14px;background:#fff;padding:6px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;min-height:0;}
.slot-card.filled{border-style:solid;animation:popIn .35s ease;}
.slot-card img{height:64px;width:auto;object-fit:contain;border-radius:8px;}
.swatch{width:46px;height:46px;border-radius:50%;border:3px solid #fff;box-shadow:0 3px 8px rgba(0,0,0,.22);cursor:pointer;transition:transform .12s;}
.swatch:active{transform:scale(.9);}
.word-strip{display:flex;gap:8px;overflow-x:auto;padding:4px 2px;justify-content:center;flex-wrap:wrap;}
.wchip{display:flex;align-items:center;gap:6px;background:#fff;border:2.5px solid #0d9488;border-radius:12px;padding:4px 10px;font-weight:900;font-size:15px;}
.wchip img{height:34px;width:auto;border-radius:6px;}
.meter-bg{width:100%;height:34px;background:#e2e8f0;border-radius:999px;overflow:hidden;border:3px solid #581c87;}
.meter-fill{height:100%;background:linear-gradient(90deg,#16a34a,#facc15,#e11d48);transition:width .2s;}
.bar{height:56px;background:#1e293b;color:#f8fafc;display:flex;align-items:center;justify-content:space-between;padding:0 14px;gap:8px;border-top:2px solid #334155;}
.bar button{background:#334155;color:#fff;border:none;border-radius:10px;padding:8px 12px;font-weight:800;cursor:pointer;font-size:14px;}
.bar button.primary{background:#7c3aed;}.bar button.gold{background:#d97706;}.bar button.teal{background:#0d9488;}
.notes-overlay{display:none;position:fixed;inset:0;background:rgba(15,23,42,.55);z-index:60;align-items:center;justify-content:center;padding:24px;}
.notes-overlay.open{display:flex;animation:popIn .18s ease-out;}
.notes-popup{width:min(680px,92vw);max-height:80vh;background:#0f172a;color:#f8fafc;border:4px solid #fde047;border-radius:20px;box-shadow:0 24px 60px rgba(0,0,0,.6);display:flex;flex-direction:column;overflow:hidden;}
.notes-head{display:flex;align-items:center;justify-content:space-between;padding:14px 20px;background:#1e293b;border-bottom:2px solid #334155;gap:12px;}
.notes-head h3{color:#fde047;font-size:20px;font-weight:900;}
.notes-body{padding:18px 22px;overflow:auto;white-space:pre-wrap;font-size:18px;line-height:1.55;color:#f1f5f9;}
.notes-foot{display:flex;justify-content:space-between;align-items:center;padding:12px 20px;background:#1e293b;border-top:2px solid #334155;}
"""
