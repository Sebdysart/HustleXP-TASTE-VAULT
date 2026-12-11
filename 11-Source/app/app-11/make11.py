import pathlib
s = pathlib.Path('../app10/app10.src.html').read_text()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
R('(design preview, App-10)</title>', '(design preview, App-11)</title>')
R('Design preview · Core screens, round App-10', 'Design preview · Core screens, round App-11')
R('<a href="app9.html">App-9</a> ·', '<a href="app10.html">App-10</a> · <a href="app9.html">App-9</a> ·')
R("@font-face { font-family: Manrope;", "@font-face { font-family: 'Geist Mono'; src: url(__MONO__) format('woff2'); font-weight: 100 900; }\n@font-face { font-family: Manrope;")
R('<button data-s="task">Task</button></div>', '<button data-s="task">Task</button><button data-s="lock">Lock screen</button></div>\n  <div class="segl">App-11 additions</div><div class="sw"><button data-x="on">On</button><button data-x="off">Off (App-10)</button></div>')
R("st: q.get('st') || 'glass' }", "st: q.get('st') || 'glass', x: q.get('x') || 'on' }, LA = { i: 0 }")
R("H.toggle('glass', P.c === 'night' && P.st === 'glass');", "H.toggle('glass', P.c === 'night' && P.st === 'glass'); H.toggle('x11', P.x === 'on');")
R("document.querySelectorAll('[data-st]').forEach(b => b.classList.toggle('on', b.dataset.st === P.st));", "document.querySelectorAll('[data-st]').forEach(b => b.classList.toggle('on', b.dataset.st === P.st)); document.querySelectorAll('[data-x]').forEach(b => b.classList.toggle('on', b.dataset.x === P.x));")
R("document.querySelectorAll('[data-st]').forEach(b => b.onclick = () => { P.st = b.dataset.st; render(false); });", "document.querySelectorAll('[data-st]').forEach(b => b.onclick = () => { P.st = b.dataset.st; render(false); }); document.querySelectorAll('[data-x]').forEach(b => b.onclick = () => { P.x = b.dataset.x; render(false); });")
R("$('back').onclick = () => toast('Back would return to Requests.');", "if ($('back')) $('back').onclick = () => toast('Back would return to Requests.');")
R("$('view').innerHTML = P.s === 'request' ? request() : P.s === 'proposal' ? proposal() : task();", "$('view').innerHTML = P.s === 'request' ? request() : P.s === 'proposal' ? proposal() : P.s === 'lock' ? lock() : task(); afterRender();")
# map: 3D plane, light trail, an anchor for the pin
R('<div class="map">${mapSVG()}', '<div class="map"><div class="m3d">${mapSVG()}</div><div class="fog"></div>')
R('stroke-dasharray="2 9" stroke-linecap="round" fill="none"/></svg>`;', 'stroke-dasharray="2 9" stroke-linecap="round" fill="none"/><path class="trail" d="M60 470 C 120 380, 150 300, 196 248" fill="none" stroke-linecap="round"/><circle id="mend" cx="196" cy="248" r="2" fill="none"/></svg>`;')
R("""<div class="mapchip" style="top:${Hd * 0.52 * 0.5 - 62}px">""", """<div class="mapchip${S.done ? '' : ' live'}" style="top:${Hd * 0.52 * 0.5 - 62}px">""")
R('<span>Step ${Math.min(st + 1, 5)} of 5</span>', '<span class="mono">Step ${Math.min(st + 1, 5)} of 5</span>')
R('<div class="code" id="code">482 913</div>', '<div class="code mono" id="code">482 913</div>')
# lock screen + live activity, after-render hooks, reactive glass
R("function go(sc) {", r"""const LAS = [
  { t: 'Example Yard Co. is on the way', p: 'Arrives around 1:20 PM · Rake and bag the leaves', w: 52, at: 0, isl: '12 min' },
  { t: 'Work in progress', p: 'Started 1:22 PM · proof photos come when it’s done', w: 72, at: 1, isl: 'Working' },
  { t: 'Proof is in. Check it.', p: 'Compare their photos with yours in HustleXP.', w: 88, at: 2, isl: 'Proof' },
  { t: 'Your completion code', code: '482 913', p: 'Share it only if the work matches.', w: 94, at: 2, isl: '482 913' },
  { t: 'Job complete', p: '$132.12 released to Example Yard Co.', w: 100, at: 3, isl: '✓' } ];
function lock() {
  const L = LAS[LA.i], stops = ['On the way', 'Working', 'Proof', 'Done'];
  return `<div class="lock"><div class="island"><span class="ipt"></span><span class="mono">${L.isl}</span></div>
    <div class="ldate">Thursday, December 11</div><div class="lclock">1:08</div>
    <div class="la" id="la" role="button" tabindex="0" aria-label="HustleXP Live Activity, tap to see the next state">
      <div class="ltop"><img src="__MARK__" alt=""><span>HustleXP</span><span class="mono lt">${['1:08 PM', '1:24 PM', '2:14 PM', '2:16 PM', '2:17 PM'][LA.i]}</span></div>
      <h3>${L.t}</h3>${L.code ? `<div class="lcode mono">${L.code}</div>` : ''}<p>${L.p}</p>
      <div class="lbar${L.w === 100 ? ' full' : ''}"><i style="width:${L.w}%"></i>${L.w < 100 ? `<b style="left:${L.w}%"></b>` : ''}</div>
      <div class="lstops">${stops.map((x, i) => `<span class="${i < L.at ? 'done' : i === L.at ? 'on' : ''}">${x}</span>`).join('')}</div></div>
    <div class="lbtn l"></div><div class="lbtn r"></div></div>`;
}
function afterRender() {
  const H = document.documentElement.classList;
  const la = $('la'); if (la) la.onclick = () => { LA.i = (LA.i + 1) % LAS.length; render(false); const n = $('la'); if (n && !reduced) n.animate([{ transform: 'scale(0.97)', filter: 'blur(3px)' }, { transform: 'none', filter: 'blur(0)' }], { duration: 420, easing: 'cubic-bezier(0.34,1.4,0.64,1)' }); };
  if (P.s === 'task') requestAnimationFrame(() => { const e = $('mend'), pin = document.querySelector('.pin'), chip = document.querySelector('.mapchip'); if (!e || !pin) return;
    if (!H.contains('x11')) { pin.style.left = '185px'; return; }
    const r = e.getBoundingClientRect(), a = $('app').getBoundingClientRect(), x = (r.left + r.width / 2 - a.left) / s, y = (r.top + r.height / 2 - a.top) / s;
    pin.style.left = (x - 11) + 'px'; pin.style.top = (y - 11) + 'px'; if (chip) { chip.style.top = (y - 62) + 'px'; chip.style.left = x + 'px'; } });
}
// reactive glass: a highlight that follows the finger
document.addEventListener('pointermove', e => { const g = e.target.closest && e.target.closest('.circ, .backlbl, .acts, .person .ic'); if (!g) return; const r = g.getBoundingClientRect(); g.style.setProperty('--mx', ((e.clientX - r.left) / r.width * 100) + '%'); g.style.setProperty('--my', ((e.clientY - r.top) / r.height * 100) + '%'); });
document.addEventListener('pointerdown', e => { const g = e.target.closest && e.target.closest('.circ, .backlbl, .acts, .person .ic'); if (!g) return; const r = g.getBoundingClientRect(); g.style.setProperty('--mx', ((e.clientX - r.left) / r.width * 100) + '%'); g.style.setProperty('--my', ((e.clientY - r.top) / r.height * 100) + '%'); });
function go(sc) {""")
R("@media (prefers-reduced-motion", r"""/* ===== App-11: live, deep, precise ===== */
.mono { font-family: 'Geist Mono', ui-monospace, monospace; font-variant-numeric: tabular-nums; }
html.x11 .seglab .mono { text-transform: uppercase; letter-spacing: 0.06em; font-weight: 500; }
html.x11 .mapchip { font-family: 'Geist Mono', monospace; font-weight: 500; letter-spacing: 0.01em; }
html.x11 #bs .code { font-family: 'Geist Mono', monospace; font-weight: 500; letter-spacing: 0.08em; }
html:not(.x11) .mono { font-family: inherit; }
/* 3D map: the plane tilts away, a light trail runs to the breathing pin */
.m3d { position: absolute; inset: 0; } .fog { display: none; }
html.x11 .m3d { transform: perspective(620px) rotateX(52deg) scale(2.05); transform-origin: 50% 78%; }
html.x11 .fog { display: block; position: absolute; inset: 0; pointer-events: none; background: linear-gradient(180deg, var(--base) 0%, rgba(19,17,26,0.85) 14%, rgba(19,17,26,0) 46%); }
html.x11.light .fog { background: linear-gradient(180deg, #FFFFFF 0%, rgba(255,255,255,0.8) 14%, rgba(255,255,255,0) 46%); }
.trail { display: none; } html.x11 .trail { display: inline; stroke: #B69CFF; stroke-width: 5; stroke-dasharray: 70 520; animation: trail 2.6s linear infinite; filter: drop-shadow(0 0 5px rgba(182,156,255,0.9)); }
html.x11.light .trail { stroke: #7B1AFB; filter: drop-shadow(0 0 4px rgba(123,26,251,0.6)); }
@keyframes trail { from { stroke-dashoffset: 590; } to { stroke-dashoffset: 0; } }
/* live chip: a lavender shimmer runs around its edge while the job is live */
@property --ang { syntax: '<angle>'; inherits: false; initial-value: 0deg; }
html.x11 .mapchip.live::after { content: ''; position: absolute; inset: -1px; border-radius: inherit; padding: 1.2px; pointer-events: none;
  background: conic-gradient(from var(--ang), transparent 0 62%, rgba(182,156,255,0.95) 80%, transparent 96%);
  -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0); -webkit-mask-composite: xor; mask-composite: exclude; animation: ang 2.8s linear infinite; }
@keyframes ang { to { --ang: 360deg; } }
/* reactive glass: stretches when pressed, highlight follows the finger, lavender rim while held */
html.x11.glass .circ, html.x11.glass .backlbl, html.x11.glass .acts > div, html.x11.glass .person .ic { transition: transform 420ms cubic-bezier(0.34,1.56,0.64,1), box-shadow 200ms; }
html.x11.glass .circ, html.x11.glass .backlbl, html.x11.glass .acts, html.x11.glass .person .ic { background: radial-gradient(90px circle at var(--mx, 50%) var(--my, 0%), rgba(255,255,255,0.16), rgba(255,255,255,0) 70%), var(--glass-bg); }
html.x11.glass .circ:active, html.x11.glass .backlbl:active, html.x11.glass .person .ic:active { transform: scale(1.08, 0.94); box-shadow: var(--glass-sh), inset 0 0 0 1px rgba(182,156,255,0.6); }
html.x11.glass .acts > div:active { transform: scale(1.06, 0.92); background: rgba(182,156,255,0.14); }
/* lock screen + Live Activity */
.lock { position: absolute; inset: 0; color: #FFFFFF; background: radial-gradient(110% 70% at 25% 5%, #3A2A68 0%, #1B1533 45%, #0B0912 100%); overflow: hidden; }
.lock .island { display: none; position: absolute; top: 11px; left: 50%; transform: translateX(-50%); height: 37px; border-radius: 19px; background: #000; align-items: center; gap: 64px; padding: 0 14px 0 12px; font-size: 15px; font-weight: 600; z-index: 31; }
body.framed .lock .island { display: flex; } .ipt { width: 14px; height: 14px; border-radius: 7px; background: radial-gradient(circle, #FFFFFF 0 28%, #E6B7FA 46%, #B69CFF 72%); box-shadow: 0 0 10px 3px rgba(182,156,255,0.5); animation: breathe 1.8s ease-in-out infinite; }
.ldate { position: absolute; top: 96px; left: 0; right: 0; text-align: center; font-size: 19px; font-weight: 600; opacity: 0.85; }
.lclock { position: absolute; top: 120px; left: 0; right: 0; text-align: center; font-size: 100px; line-height: 1; font-weight: 700; letter-spacing: -0.045em; }
.la { position: absolute; left: 12px; right: 12px; bottom: 130px; border-radius: 26px; padding: 16px 18px 16px; cursor: pointer; background: rgba(30,26,44,0.58); -webkit-backdrop-filter: blur(30px) saturate(170%); backdrop-filter: blur(30px) saturate(170%);
  box-shadow: inset 0 0 0 0.5px rgba(255,255,255,0.16), inset 0 1px 0.5px rgba(255,255,255,0.28), 0 20px 40px -20px rgba(0,0,0,0.6); }
.ltop { display: flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 600; color: rgba(255,255,255,0.72); } .ltop img { width: 24px; height: 24px; border-radius: 7px; background: #0B0912; padding: 3px; } .ltop .lt { margin-left: auto; color: #FFFFFF; }
.la h3 { margin-top: 10px; font-size: 20px; line-height: 25px; font-weight: 700; letter-spacing: -0.015em; } .la p { margin-top: 4px; font-size: 15px; line-height: 21px; color: rgba(255,255,255,0.74); }
.lcode { margin-top: 6px; font-size: 36px; font-weight: 500; letter-spacing: 0.08em; }
.lbar { position: relative; margin-top: 16px; height: 6px; border-radius: 3px; background: rgba(255,255,255,0.14); } .lbar i { position: absolute; left: 0; top: 0; bottom: 0; border-radius: 3px; background: #B69CFF; }
.lbar b { position: absolute; top: 50%; width: 16px; height: 16px; margin: -8px 0 0 -8px; border-radius: 8px; background: radial-gradient(circle, #FFFFFF 0 28%, #E6B7FA 46%, #B69CFF 72%); box-shadow: 0 0 12px 4px rgba(182,156,255,0.55); animation: breathe 1.8s ease-in-out infinite; }
.lbar.full i { background: linear-gradient(90deg, #A78BFA, #67E8F9, #F0ABFC, #FDE68A); }
.lstops { display: flex; justify-content: space-between; margin-top: 10px; font-size: 15px; font-weight: 600; color: rgba(255,255,255,0.5); } .lstops .done { color: rgba(255,255,255,0.8); } .lstops .on { color: #CDBBFF; }
.lbtn { position: absolute; bottom: 46px; width: 50px; height: 50px; border-radius: 25px; background: rgba(255,255,255,0.12); -webkit-backdrop-filter: blur(20px); backdrop-filter: blur(20px); } .lbtn.l { left: 46px; } .lbtn.r { right: 46px; }
@media (prefers-reduced-motion""")
R("Wed, Dec 10", "Thu, Dec 10"); R("Thu, Dec 11", "Fri, Dec 11"); R("Sat, Dec 13", "Sun, Dec 13"); R("Thursday, December 11", "Friday, December 11")
R('<span class="mono lt">', '<span class="mono ltime">'); R('.ltop .lt { margin-left: auto; color: #FFFFFF; }', '.ltop .ltime { margin-left: auto; color: #FFFFFF; }')
R("function afterRender() {\n  const H = document.documentElement.classList;", "function afterRender() {\n  const H = document.documentElement.classList; $('app').classList.toggle('lockmode', P.s === 'lock');")
R('/* lock screen + Live Activity */', '/* lock screen + Live Activity */\n#app.lockmode .sb span:first-child { visibility: hidden; }')
pathlib.Path('app11.src.html').write_text(s); print('ok')
