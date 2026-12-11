import pathlib
s = pathlib.Path('../app9/app9.src.html').read_text()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
R('(design preview, App-9)</title>', '(design preview, App-10)</title>')
R('Design preview · Core screens, round App-9', 'Design preview · Core screens, round App-10')
R('<a href="app8.html">App-8</a> ·', '<a href="app9.html">App-9</a> · <a href="app8.html">App-8</a> ·')
R('<div class="segl">Texture (Night)</div><div class="sw"><button data-t="on">Lit · tiles · wells</button><button data-t="off">Flat (App-8)</button></div>',
  '<div class="segl">Style (Night)</div><div class="sw"><button data-st="glass">Glass</button><button data-st="tex">App-9 texture</button></div>')
R("t: q.get('tx') || 'on' }", "st: q.get('st') || 'glass' }")
R("H.toggle('tex', P.c === 'night' && P.t === 'on');", "H.toggle('tex', P.c === 'night' && P.st === 'tex'); H.toggle('glass', P.c === 'night' && P.st === 'glass');")
R("document.querySelectorAll('[data-t]').forEach(b => b.classList.toggle('on', b.dataset.t === P.t));", "document.querySelectorAll('[data-st]').forEach(b => b.classList.toggle('on', b.dataset.st === P.st));")
R("document.querySelectorAll('[data-t]').forEach(b => b.onclick = () => { P.t = b.dataset.t; render(false); });", "document.querySelectorAll('[data-st]').forEach(b => b.onclick = () => { P.st = b.dataset.st; render(false); });")
# sheets grow out of the control you pressed
R("requestAnimationFrame(() => { bs.classList.add('on'); $('scrim').classList.add('on'); }); $('bsx').onclick = closeSheet; }",
  "morphIn(bs); $('bsx').onclick = closeSheet; }")
R("function closeSheet() {", r"""let lastPress = null;
document.addEventListener('pointerdown', e => { const t = e.target.closest && e.target.closest('.pill, .acts > div, .row.link'); lastPress = t ? { r: t.getBoundingClientRect(), at: performance.now(), bg: getComputedStyle(t).backgroundColor, rad: parseFloat(getComputedStyle(t).borderTopLeftRadius) || 16 } : null; }, true);
function morphIn(bs) {
  const lp = lastPress; lastPress = null;
  if (!document.documentElement.classList.contains('glass') || reduced || !lp || performance.now() - lp.at > 900) { requestAnimationFrame(() => { bs.classList.add('on'); $('scrim').classList.add('on'); }); return; }
  bs.style.transition = 'none'; bs.classList.add('on'); $('scrim').classList.add('on');
  const f = bs.getBoundingClientRect(), r = lp.r, finalBg = getComputedStyle(bs).backgroundColor;
  const t = (r.top - f.top) / s, l = (r.left - f.left) / s, rr = (f.right - r.right) / s, b = (f.bottom - r.bottom) / s;
  bs.animate([{ clipPath: `inset(${t}px ${rr}px ${b}px ${l}px round ${lp.rad}px)`, backgroundColor: lp.bg }, { clipPath: 'inset(0px 0px 0px 0px round 34px)', backgroundColor: finalBg }], { duration: 560, easing: 'cubic-bezier(0.2,0,0,1)' });
  [...bs.children].forEach(el => el.animate([{ opacity: 0, filter: 'blur(6px)' }, { opacity: 1, filter: 'blur(0)' }], { duration: 380, delay: 200, easing: 'cubic-bezier(0.2,0,0,1)', fill: 'backwards' }));
  requestAnimationFrame(() => requestAnimationFrame(() => { bs.style.transition = ''; }));
}
function closeSheet() {""")
R("@media (prefers-reduced-motion", r"""/* ===== App-10: glass pass — flat Night content layer, floating glass controls over it ===== */
html.glass { --glass-bg: linear-gradient(180deg, rgba(255,255,255,0.14), rgba(255,255,255,0.03) 46%, rgba(255,255,255,0.06)), rgba(46,42,60,0.40);
  --glass-sh: inset 0 0 0 0.5px rgba(255,255,255,0.16), inset 0 1px 0.5px rgba(255,255,255,0.30), inset 0 -1px 0.5px rgba(255,255,255,0.07), 0 10px 30px -12px rgba(0,0,0,0.6); }
html.glass .circ, html.glass .backlbl, html.glass .mapchip, html.glass .acts, html.glass .person .ic, html.glass #bs .x { background: var(--glass-bg); -webkit-backdrop-filter: blur(22px) saturate(180%); backdrop-filter: blur(22px) saturate(180%); box-shadow: var(--glass-sh); }
html.glass #bs.white .x { background: rgba(11,12,14,0.06); box-shadow: none; backdrop-filter: none; }
/* one glass action bar instead of three circles */
html.glass .acts { width: fit-content; margin: 24px auto 0; gap: 0; padding: 5px; border-radius: 30px; }
html.glass .acts > div { flex-direction: row; gap: 8px; height: 46px; padding: 0 16px; border-radius: 23px; color: var(--ink); position: relative; transition: background 160ms; }
html.glass .acts > div + div::before { content: ''; position: absolute; left: 0; top: 14px; bottom: 14px; width: 1px; background: rgba(255,255,255,0.12); }
html.glass .acts > div:active { background: rgba(255,255,255,0.10); }
html.glass .acts .ic { width: auto; height: auto; background: none; box-shadow: none; }
/* scroll edges: content softens under the floating controls (top and bottom) */
html.glass .nav::before { content: ''; position: absolute; left: 0; right: 0; top: -60px; bottom: -22px; z-index: -1; pointer-events: none;
  -webkit-backdrop-filter: blur(14px); backdrop-filter: blur(14px); background: linear-gradient(rgba(19,17,26,0.85), rgba(19,17,26,0.4) 60%, rgba(19,17,26,0));
  -webkit-mask-image: linear-gradient(#000 50%, transparent); mask-image: linear-gradient(#000 50%, transparent); }
html.glass .dock { background: none; } html.glass .dock::before { content: ''; position: absolute; left: 0; right: 0; top: -34px; bottom: 0; z-index: -1; pointer-events: none;
  -webkit-backdrop-filter: blur(12px); backdrop-filter: blur(12px); background: linear-gradient(rgba(19,17,26,0), rgba(19,17,26,0.6));
  -webkit-mask-image: linear-gradient(transparent, #000 55%); mask-image: linear-gradient(transparent, #000 55%); }
html.glass .dock.r::before { background: linear-gradient(rgba(28,26,37,0), rgba(28,26,37,0.7)); }
html.glass .dock .pill { box-shadow: 0 14px 34px -12px rgba(0,0,0,0.7); }
/* sheets: frosted, readable */
html.glass #bs:not(.white) { background: rgba(34,31,44,0.84); -webkit-backdrop-filter: blur(30px) saturate(160%); backdrop-filter: blur(30px) saturate(160%);
  box-shadow: inset 0 0 0 0.5px rgba(255,255,255,0.14), inset 0 1px 0 rgba(255,255,255,0.22), 0 -10px 40px rgba(0,0,0,0.5); }
html.glass #bs:not(.white) .opt { background: rgba(255,255,255,0.06); box-shadow: inset 0 0 0 0.5px rgba(255,255,255,0.08); } html.glass #bs:not(.white) .opt.on { background: rgba(182,156,255,0.12); box-shadow: inset 0 0 0 2px var(--lav); }
html.glass .ush { border-radius: 30px 30px 0 0; box-shadow: inset 0 1px 0 rgba(255,255,255,0.10), 0 -12px 40px rgba(0,0,0,0.5); }
@media (prefers-reduced-motion""")
pathlib.Path('app10.src.html').write_text(s); print('ok')
