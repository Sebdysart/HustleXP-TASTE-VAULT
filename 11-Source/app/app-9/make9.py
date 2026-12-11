import pathlib
s = pathlib.Path('../app8/app8.src.html').read_text()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
R('(design preview, App-8)</title>', '(design preview, App-9)</title>')
R('Design preview · Core screens, round App-8', 'Design preview · Core screens, round App-9')
R('<a href="app7.html">App-7</a> ·', '<a href="app8.html">App-8</a> · <a href="app7.html">App-7</a> ·')
R('<div class="segl">Canvas</div>', '<div class="segl">Texture (Night)</div><div class="sw"><button data-t="on">Lit · tiles · wells</button><button data-t="off">Flat (App-8)</button></div>\n  <div class="segl">Canvas</div>')
R("i: q.get('i') || 'custom' }", "i: q.get('i') || 'custom', t: q.get('tx') || 'on' }")
R("H.toggle('open', P.c !== 'app6');", "H.toggle('open', P.c !== 'app6'); H.toggle('tex', P.c === 'night' && P.t === 'on');")
R("document.querySelectorAll('[data-i]').forEach(b => b.classList.toggle('on', b.dataset.i === P.i));",
  "document.querySelectorAll('[data-i]').forEach(b => b.classList.toggle('on', b.dataset.i === P.i)); document.querySelectorAll('[data-t]').forEach(b => b.classList.toggle('on', b.dataset.t === P.t));")
R("document.querySelectorAll('[data-i]').forEach(b => b.onclick = () => { P.i = b.dataset.i; render(false); });",
  "document.querySelectorAll('[data-i]').forEach(b => b.onclick = () => { P.i = b.dataset.i; render(false); }); document.querySelectorAll('[data-t]').forEach(b => b.onclick = () => { P.t = b.dataset.t; render(false); });")
R("@media (prefers-reduced-motion", r"""/* ===== App-9: three blacks — lit canvas, raised tiles, sunk wells (violet-tinted, light from the upper left) ===== */
html.night.tex { --base: #13111A; --tile: linear-gradient(180deg, #2B2834 0%, #1F1C27 100%); --tile-sh: inset 0 1px 0 rgba(255,255,255,0.09), inset 0 -1px 0 rgba(0,0,0,0.28), 0 12px 26px -14px rgba(0,0,0,0.75);
  --well: #0B0A10; --well-sh: inset 0 1px 2px rgba(0,0,0,0.65), 0 1px 0 rgba(255,255,255,0.05); }
html.night.tex #app { background:
  radial-gradient(70% 45% at 100% 100%, rgba(58,53,72,0.45), rgba(58,53,72,0) 70%),
  radial-gradient(120% 75% at 0% 0%, #312C3E 0%, #1C1925 36%, #0F0D15 70%, #0C0A11 100%); }
html.night.tex #app::before { content: ''; position: absolute; inset: 0; pointer-events: none; opacity: 0.05; mix-blend-mode: overlay;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E"); }
html.night.tex #view { z-index: 1; }
/* raised tiles: things you press */
html.night.tex .circ, html.night.tex .backlbl, html.night.tex .acts .ic, html.night.tex .person .ic, html.night.tex .chip:not(.ok), html.night.tex .av, html.night.tex .mapchip,
html.night.tex .list:has(.btn), html.night.tex #bs:not(.white) .opt { background: var(--tile); box-shadow: var(--tile-sh); backdrop-filter: none; }
html.night.tex #bs:not(.white) .opt.on { box-shadow: var(--tile-sh), inset 0 0 0 2px var(--lav); }
html.night.tex #bs:not(.white) { background: linear-gradient(180deg, #24212D 0%, #1A1822 100%); box-shadow: inset 0 1px 0 rgba(255,255,255,0.1), 0 -10px 40px rgba(0,0,0,0.6); }
html.night.tex .ush { background: linear-gradient(180deg, #221F2A 0%, #17151E 60%); box-shadow: inset 0 1px 0 rgba(255,255,255,0.1), 0 -12px 40px rgba(0,0,0,0.65); }
html.night.tex .dock { background: linear-gradient(to bottom, rgba(14,12,19,0), rgba(14,12,19,0.94) 32%); } html.night.tex .dock.r { background: linear-gradient(to bottom, rgba(23,21,30,0), #17151E 32%); }
/* sunk wells: things that hold something */
html.night.tex .acts .ic, html.night.tex .person .ic { position: relative; } html.night.tex .acts .ic svg, html.night.tex .person .ic svg { position: relative; z-index: 1; }
html.night.tex .acts .ic::before, html.night.tex .person .ic::before { content: ''; position: absolute; inset: 8px; border-radius: 50%; background: var(--well); box-shadow: var(--well-sh); }
html.night.tex .track .bar, html.night.tex .seg i { background: var(--well); box-shadow: var(--well-sh); } html.night.tex .seg i.on, html.night.tex .seg.done i { box-shadow: none; }
html.night.tex .track .dots i:not(.on):not(.cur) { background: #2C2936; } html.night.tex .track .dots i.on:not(.cur) { background: var(--ink); }
#bs:not(.on) { box-shadow: none !important; }
html.night.tex #bs .code { background: var(--well); box-shadow: var(--well-sh); border-radius: 18px; padding: 16px 0; margin: 20px 0 12px; }
html.night.tex .photo, html.night.tex .pair img { box-shadow: 0 14px 30px -16px rgba(0,0,0,0.8), inset 0 0 0 1px rgba(255,255,255,0.06); }
@media (prefers-reduced-motion""")
pathlib.Path('app9.src.html').write_text(s); print('ok')
