CRITICAL = r"""
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#0e0e10;color:#e8e6e1;font:400 17px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;overflow-x:hidden}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
.wrap{width:100%;max-width:760px;margin:0 auto;padding:0 22px}
.wrap-wide{width:100%;max-width:1120px;margin:0 auto;padding:0 22px}
.dsp{font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;font-weight:400;letter-spacing:-.015em;line-height:1.1}
.topbar{background:#08080a;border-bottom:1px solid rgba(201,169,97,.18)}
.topbar-in{display:flex;align-items:center;justify-content:center;gap:18px;padding:8px 18px;max-width:1120px;margin:0 auto;font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:#8a857d;text-align:center}
.topbar .hide-s{display:none}
.topbar b{color:#c9a961;font-weight:600}
.hdr{position:sticky;top:0;z-index:40;background:rgba(14,14,16,.94);border-bottom:1px solid rgba(201,169,97,.16)}
@supports (backdrop-filter:blur(6px)){.hdr{backdrop-filter:blur(10px)}}
.hdr-in{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 18px;max-width:1120px;margin:0 auto}
.brand{display:block;text-decoration:none;min-width:0;flex:1 1 auto}
.brand-t{display:block;font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;font-size:17px;line-height:1.06;letter-spacing:.005em;max-width:7.4em}
.brand-s{display:block;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;font-size:8.5px;letter-spacing:.34em;text-transform:uppercase;color:#c9a961;margin-top:4px}
.hdr-call{display:flex;align-items:center;gap:8px;flex:none}
.hdr-num{display:flex;flex-direction:column;justify-content:center;font-size:14px;letter-spacing:.01em;text-decoration:none;color:#e8e6e1;white-space:nowrap;padding:5px 12px;box-shadow:inset 0 0 0 1px rgba(201,169,97,.4)}
.hdr-num b{display:block;font-size:8.5px;letter-spacing:.2em;text-transform:uppercase;color:#c9a961;font-weight:500}
.hdr .hdr-quote{display:none}
.btn{display:inline-block;border:0;cursor:pointer;font:600 14px/1 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;letter-spacing:.1em;text-transform:uppercase;text-decoration:none;padding:14px 22px;background:#c9a961;color:#0e0e10;transition:background .18s}
.btn:hover{background:#dcbe79}
.btn-ghost{background:transparent;color:#c9a961;box-shadow:inset 0 0 0 1px rgba(201,169,97,.5)}
.btn-ghost:hover{background:rgba(201,169,97,.1)}
.btn-sm{padding:11px 15px;font-size:12px}
.nav-btn{display:flex;align-items:center;justify-content:center;width:44px;height:44px;background:transparent;border:1px solid rgba(201,169,97,.35);color:#c9a961;cursor:pointer;padding:0}
.nav-btn span{display:block;width:18px;height:1px;background:currentColor;position:relative}
.nav-btn span::before,.nav-btn span::after{content:"";position:absolute;left:0;width:18px;height:1px;background:currentColor}
.nav-btn span::before{top:-6px}.nav-btn span::after{top:6px}
.nav{display:none;border-top:1px solid rgba(201,169,97,.16);background:#08080a}
.nav.open{display:block}
.nav ul{list-style:none;margin:0;padding:8px 22px 18px;max-width:1120px;margin:0 auto}
.nav li{border-bottom:1px solid rgba(255,255,255,.06)}
.nav a{display:block;padding:13px 0;text-decoration:none;font-size:15px;letter-spacing:.02em}
.nav a:hover,.nav a[aria-current]{color:#c9a961}
.hero{position:relative;background:#08080a;overflow:hidden}
.hero-img{position:absolute;inset:0}
.hero-img picture,.hero-img img{width:100%;height:100%;display:block}
.hero-img img{object-fit:cover;object-position:50% 46%;opacity:.55}
.hero-img::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,8,10,.42) 0%,rgba(8,8,10,.2) 26%,rgba(8,8,10,.72) 66%,#0e0e10 100%)}
.hero-in{position:relative;z-index:2;display:flex;flex-direction:column;justify-content:flex-end;min-height:min(74vh,560px);padding:70px 22px 36px;max-width:804px;margin:0 auto}
.eyebrow{font-size:10px;letter-spacing:.22em;text-transform:uppercase;color:#c9a961;margin:0 0 14px}
h1{margin:0 0 18px;font-size:clamp(31px,8.2vw,62px)}
.hero h1{margin:0}
.hero p{margin:16px 0 0;font-size:16.5px;color:#c1bdb5;max-width:34em}
.hero-cta{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
main{display:block}
section{padding:62px 0}
h2{margin:0 0 18px;font-size:clamp(25px,5.6vw,38px)}
h3{margin:0 0 10px;font-size:19px;font-weight:600;letter-spacing:.01em}
p{margin:0 0 17px}
.lede{font-size:19px;color:#c8c4bc}
.rule{width:52px;height:2px;background:#c9a961;margin:0 0 22px}
.muted{color:#9c9790}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.callbar{position:fixed;left:0;right:0;bottom:0;z-index:60;display:grid;grid-template-columns:1fr 1fr;background:#08080a;border-top:1px solid rgba(201,169,97,.3)}
.callbar a{display:flex;align-items:center;justify-content:center;gap:7px;padding:15px 8px;text-decoration:none;font:600 13px/1 -apple-system,BlinkMacSystemFont,sans-serif;letter-spacing:.09em;text-transform:uppercase}
.callbar a:first-child{background:#c9a961;color:#0e0e10}
.callbar a:last-child{color:#c9a961}
body{padding-bottom:52px}
@media(min-width:430px){.topbar .hide-s{display:inline}}
@media(min-width:860px){
  .nav{display:block;border:0;background:transparent}
  .nav ul{display:flex;gap:28px;padding:0 22px 14px;margin:0 auto}
  .nav li{border:0}
  .nav a{padding:0;font-size:14px;letter-spacing:.04em}
  .nav-btn{display:none}
  .hdr .hdr-quote{display:inline-block}
  .hdr-in{padding:16px 22px;gap:18px}
  .brand{flex:none}
  .brand-t{font-size:21px;max-width:none;white-space:nowrap}
  .eyebrow{font-size:10.5px;letter-spacing:.3em}
  .hdr-num{font-size:16px;padding:6px 14px}
  .hero-in{min-height:min(78vh,620px);padding:96px 22px 64px;max-width:1120px}
  .hero-in>*{max-width:820px}
  .callbar{display:none}
  body{padding-bottom:0}
  section{padding:88px 0}
}
"""

REST = r"""
.quote{background:#15151a;box-shadow:inset 0 0 0 1px rgba(201,169,97,.2)}
.quote-head{padding:26px 24px 0}
.quote h2{font-size:26px;margin-bottom:8px}
.quote .sub{margin:0 0 4px;font-size:14.5px;color:#9c9790}
form{padding:20px 24px 26px;display:grid;gap:13px}
.f2{display:grid;gap:13px}
label{display:block;font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:#8a857d;margin-bottom:6px}
input,textarea,select{width:100%;background:#0e0e10;border:1px solid rgba(255,255,255,.12);color:#e8e6e1;font-family:inherit;font-size:16px;line-height:1.5;padding:12px 13px;border-radius:0;-webkit-appearance:none;appearance:none}
select{background-image:linear-gradient(45deg,transparent 50%,#c9a961 50%),linear-gradient(135deg,#c9a961 50%,transparent 50%);background-position:calc(100% - 17px) 21px,calc(100% - 11px) 21px;background-size:6px 6px,6px 6px;background-repeat:no-repeat;padding-right:36px}
input:focus,textarea:focus,select:focus{outline:0;border-color:#c9a961}
textarea{min-height:96px;resize:vertical}
.form-note{margin:2px 0 0;font-size:12.5px;color:#79746d;line-height:1.5}
.form-err{margin:0;padding:11px 13px;background:rgba(201,169,97,.12);box-shadow:inset 0 0 0 1px rgba(201,169,97,.45);color:#e0cd9e;font-size:14px}
.sent{padding:26px 24px 30px}
.sent h3{font-family:"Iowan Old Style",Palatino,Georgia,serif;font-size:23px;font-weight:400;margin-bottom:12px}
.sent p{font-size:15.5px;color:#c8c4bc}
.sent-alt{color:#9c9790;font-size:14px}
.sent pre{margin:0;padding:14px;background:#0e0e10;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);font:400 13px/1.7 ui-monospace,SFMono-Regular,Menlo,monospace;color:#b8b4ac;white-space:pre-wrap;word-break:break-word}
.trust{display:flex;flex-wrap:wrap;gap:8px 16px;padding:0 24px 22px;font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;color:#8a857d}
.trust span{display:flex;align-items:center;gap:6px}
.trust span::before{content:"";width:5px;height:5px;background:#c9a961;flex:none}
.svc{list-style:none;margin:0;padding:0;border-top:1px solid rgba(201,169,97,.2)}
.svc li{border-bottom:1px solid rgba(201,169,97,.2)}
.svc a{display:grid;grid-template-columns:auto 1fr;gap:0 20px;align-items:baseline;padding:26px 0;text-decoration:none;transition:padding .2s}
.svc a:hover{padding-left:8px}
.svc .n{font-family:"Iowan Old Style",Palatino,Georgia,serif;font-size:15px;color:#c9a961;letter-spacing:.06em}
.svc .t{font-family:"Iowan Old Style",Palatino,Georgia,serif;font-size:clamp(23px,5.4vw,32px);line-height:1.15}
.svc .d{grid-column:2;margin:8px 0 0;font-size:15.5px;color:#9c9790;max-width:40em}
.svc .more{grid-column:2;margin-top:12px;font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:#c9a961}
.band{background:#08080a;border-top:1px solid rgba(201,169,97,.18);border-bottom:1px solid rgba(201,169,97,.18)}
.stats{display:grid;grid-template-columns:repeat(2,1fr);gap:30px 20px;text-align:center}
.stats .v{font-family:"Iowan Old Style",Palatino,Georgia,serif;font-size:40px;color:#c9a961;line-height:1}
.stats .k{margin-top:8px;font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:#8a857d}
.grid2{display:grid;gap:34px}
.figset{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}
figure{margin:0}
figure img{width:100%;aspect-ratio:1;object-fit:cover}
figcaption{margin-top:8px;font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;color:#79746d}
.gal{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}
.gal figure img{aspect-ratio:1}
.ticks{list-style:none;margin:0 0 22px;padding:0}
.ticks li{position:relative;padding:0 0 11px 24px;color:#c8c4bc}
.ticks li::before{content:"";position:absolute;left:0;top:11px;width:9px;height:1px;background:#c9a961}
.steps{list-style:none;counter-reset:s;margin:0;padding:0}
.steps li{counter-increment:s;position:relative;padding:0 0 26px 48px}
.steps li::before{content:counter(s,decimal-leading-zero);position:absolute;left:0;top:-2px;font-family:"Iowan Old Style",Palatino,Georgia,serif;font-size:15px;color:#c9a961}
.quotes{display:grid;gap:22px}
blockquote{margin:0;padding:26px 24px;background:#15151a;box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
blockquote p{font-family:"Iowan Old Style",Palatino,Georgia,serif;font-size:18px;line-height:1.55;color:#ddd9d1;margin:0 0 14px}
blockquote cite{font-style:normal;font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:#c9a961}
.stars{color:#c9a961;letter-spacing:.24em;font-size:13px;margin:0 0 12px}
.areas{display:grid;grid-template-columns:repeat(2,1fr);gap:1px;background:rgba(201,169,97,.2);border:1px solid rgba(201,169,97,.2)}
.areas a{background:#0e0e10;padding:16px 14px;text-decoration:none;font-size:14.5px}
.areas a:hover{background:#15151a;color:#c9a961}
.areas .pc{display:block;font-size:11px;color:#79746d;margin-top:3px;letter-spacing:.08em}
.cta{background:#c9a961;color:#0e0e10;text-align:center}
.cta h2{color:#0e0e10}
.cta p{color:#3a3121;max-width:32em;margin-left:auto;margin-right:auto}
.cta .btn{background:#0e0e10;color:#f2ede2}
.cta .btn:hover{background:#26262b}
.cta-nums{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:24px}
.crumb{font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:#79746d;padding:20px 0 0}
.crumb a{text-decoration:none}.crumb a:hover{color:#c9a961}
footer{background:#08080a;border-top:1px solid rgba(201,169,97,.18);padding:54px 0 34px;font-size:14.5px}
.fgrid{display:grid;gap:34px}
footer h4{margin:0 0 14px;font-size:10.5px;letter-spacing:.24em;text-transform:uppercase;color:#c9a961;font-weight:600}
footer ul{list-style:none;margin:0;padding:0}
footer li{margin-bottom:9px}
footer a{text-decoration:none;color:#b8b4ac}
footer a:hover{color:#c9a961}
.legal{margin-top:38px;padding-top:22px;border-top:1px solid rgba(255,255,255,.07);font-size:12.5px;color:#6f6b64;display:flex;flex-wrap:wrap;gap:6px 20px}
@media(min-width:700px){
  .f2{grid-template-columns:1fr 1fr}
  .stats{grid-template-columns:repeat(4,1fr)}
  .gal{grid-template-columns:repeat(3,1fr)}
  .areas{grid-template-columns:repeat(3,1fr)}
  .fgrid{grid-template-columns:1.4fr 1fr 1fr}
}
@media(min-width:960px){
  .grid2{grid-template-columns:1.05fr .95fr;gap:56px;align-items:start}
  .quotes{grid-template-columns:repeat(2,1fr)}
  .gal{grid-template-columns:repeat(4,1fr)}
  .areas{grid-template-columns:repeat(4,1fr)}
}
"""
