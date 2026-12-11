import pathlib
s = pathlib.Path('../app6/app6.src.html').read_text()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
R('(design preview, App-6)</title>', '(design preview, App-7)</title>')
R('Design preview · Core screens, round App-6', 'Design preview · Core screens, round App-7')
R('<a href="app5.html">App-5</a> ·', '<a href="app6.html">App-6</a> · <a href="app5.html">App-5</a> ·')
R('<div class="segl">Look</div><div class="sw"><button data-g="on">HustleXP</button><button data-g="off">App-3 (Uber look)</button></div>',
  '<div class="segl">Canvas</div><div class="sw"><button data-c="light">Light</button><button data-c="night">Night</button><button data-c="app6">App-6 black</button></div>')
R("const P = { s: q.get('s') || 'request', g: q.get('g') || 'on' }", "const P = { s: q.get('s') || 'request', g: 'on', c: q.get('c') || 'night' }")
R("<button data-c=\"light\">Light</button><button data-c=\"night\">Night</button>", "<button data-c=\"night\">Night</button><button data-c=\"light\">Light</button>")
R("document.documentElement.classList.toggle('sig', P.g === 'on');",
  "document.documentElement.classList.toggle('sig', P.g === 'on'); const H = document.documentElement.classList; H.toggle('light', P.c === 'light'); H.toggle('night', P.c === 'night'); H.toggle('open', P.c !== 'app6');")
R("document.querySelectorAll('[data-g]').forEach(b => b.classList.toggle('on', b.dataset.g === P.g));", "document.querySelectorAll('[data-c]').forEach(b => b.classList.toggle('on', b.dataset.c === P.c));")
R("document.querySelectorAll('[data-g]').forEach(b => b.onclick = () => { P.g = b.dataset.g; render(false); });", "document.querySelectorAll('[data-c]').forEach(b => b.onclick = () => { P.c = b.dataset.c; render(false); });")
# map palettes
R("const sg = P.g === 'on', C = sg ? {", "const lt = P.c === 'light', sg = P.g === 'on' && !lt, C = lt ? { bg: '#EFECF5', rd: '#FFFFFF', pk: '#E4DEF0', wt: '#DDE2F1', rt: '#7B1AFB', ro: '.55' } : sg ? {")
# totals get a receipt rule
R('<div class="row"><span class="k" style="color:var(--ink);font-weight:600">Total</span>', '<div class="row tot"><span class="k" style="color:var(--ink);font-weight:600">Total</span>')
# completion sheet follows the canvas
R("pr.className = 'proc dark';", "pr.className = P.c === 'light' ? 'proc' : 'proc dark';")
R('<div class="pdisc w" style="top:${dTop}px">', '<div class="pdisc${P.c === \'light\' ? \'\' : \' w\'}" style="top:${dTop}px">')
R("@media (prefers-reduced-motion", r"""/* ===== App-7: canvases and open (receipt) lists ===== */
[role=button]:focus, .pill:focus { outline: none; } [role=button]:focus-visible, .pill:focus-visible { outline: 2px solid #B69CFF; outline-offset: 3px; }
/* open lists: facts read like a receipt, not like input boxes */
html.open .list { background: transparent; box-shadow: none; border-radius: 0; overflow: visible; }
html.open .row { padding: 14px 2px; min-height: 52px; } html.open .row + .row::before { left: 2px; right: 2px; }
html.open .row.tot { padding-top: 18px; font-size: 19px; } html.open .row.tot::before { height: 1.5px; background: var(--ink); opacity: .85; }
html.open .list:has(.btn) { background: var(--raise); border-radius: 14px; } html.open .list:has(.btn) .row { padding: 12px 16px; } html.open .list:has(.btn) .row + .row::before { left: 16px; right: 16px; }
html.open .gh { font-size: 15px; color: var(--mut); margin: 0 2px 2px; letter-spacing: .01em; }
html.open .group { margin-top: 30px; }
html.open .acts .ic { box-shadow: none; } html.open .photo { box-shadow: none; }
/* Night: lifted violet night, not black */
html.night { --base: #13111A; --raise: #1C1A25; --raise2: #272431; --mut: #ABA6B8; }
html.night body, html.night #app, html.night #device { background: var(--base); }
html.night .dock { background: linear-gradient(to bottom, rgba(19,17,26,0), var(--base) 30%); } html.night .dock.r { background: linear-gradient(to bottom, rgba(28,26,37,0), var(--raise) 30%); }
html.night .track .bar, html.night .track .dots i, html.night .seg i { background: #34303F; }
/* Light: the pay panel's white, everywhere */
html.light { --base: #FFFFFF; --raise: #F4F3F8; --raise2: #ECEAF2; --ink: #0B0C0E; --mut: #5F5B6B; --lav: #6D28D9; }
html.light body { color: var(--ink); } html.light #app, html.light #device { background: var(--base); }
html.light .sb { color: var(--ink); } html.light .hi { background: #0B0C0E; opacity: .8; }
html.light .circ, html.light .backlbl { background: rgba(244,243,248,0.9); box-shadow: inset 0 0 0 0.5px rgba(0,0,0,0.06); color: var(--ink); }
html.light .row + .row::before { background: rgba(11,12,14,0.09); } html.light .row .chev { color: #9A96A6; } html.light .row.red { color: #C4321F; }
html.light .track .bar, html.light .track .dots i { background: #E6E3EE; } html.light .track .fill { background: var(--ink); } html.light .track .dots i.on { background: var(--ink); }
html.light .track .lab { color: #77737F; } html.light .track .lab span.on { color: var(--ink); } html.light .track .lab span.cur { color: #6D28D9; }
html.light .track .dots i.cur { background: radial-gradient(circle, #FFFFFF 0 22%, #A78BFA 38%, #7B1AFB 72%); box-shadow: 0 0 0 3px var(--base), 0 0 16px 5px rgba(123,26,251,0.35); }
html.light .av { background: #EFEDF5; color: #2A2635; box-shadow: none; } html.light .av .vb { background: #7B1AFB; color: #FFFFFF; box-shadow: 0 0 0 3px var(--base); }
html.light .chip { background: var(--raise2); } html.light .chip.ok { color: #5B21B6; background: rgba(123,26,251,0.10); }
html.light .acts .ic { background: var(--raise); color: var(--ink); } html.light .acts div { color: var(--mut); }
html.light .amt .c { color: #9A96A6; }
html.light .pill { background: #0B0C0E; color: #FFFFFF; } html.light .pill .spin { border-color: rgba(255,255,255,0.25); border-top-color: #fff; } html.light .pill .chk { background: #fff; } html.light .pill .chk::after { border-color: #0B0C0E; }
html.light .dock { background: linear-gradient(to bottom, rgba(255,255,255,0), #FFFFFF 30%); } html.light .dock.r { background: linear-gradient(to bottom, rgba(255,255,255,0), #FFFFFF 30%); }
html.light .ush { background: #FFFFFF; box-shadow: 0 -12px 40px rgba(40,20,80,0.14); } html.light .ush::before { background: #D9D6E1; }
html.light .seg i { background: #E6E3EE; } html.light .seg i.on { background: var(--ink); } html.light .seg i.cur { background: rgba(123,26,251,0.25); } html.light .seg i.cur::after { background: linear-gradient(90deg, transparent, #7B1AFB, transparent); }
html.light .seg.done i { background: #7B1AFB; } html.light .seglab b { color: #6D28D9; }
html.light .person { border-color: rgba(11,12,14,0.09); } html.light .person .ic { background: var(--raise); box-shadow: none; color: var(--ink); }
html.light .mapchip { background: #FFFFFF; color: var(--ink); box-shadow: 0 8px 24px -8px rgba(40,20,80,0.3), inset 0 0 0 1px rgba(0,0,0,0.05); } html.light .mapchip::before { background: #7B1AFB; }
html.light .pin { background: radial-gradient(circle, #FFFFFF 0 24%, #A78BFA 40%, #7B1AFB 72%); box-shadow: 0 0 22px 8px rgba(123,26,251,0.3), 0 0 0 16px rgba(123,26,251,0.08); }
html.light #bs { background: #FFFFFF; color: var(--ink); box-shadow: 0 -8px 40px rgba(40,20,80,0.18); } html.light #bs .opt { background: var(--raise); box-shadow: none; } html.light #bs .opt.on { background: #FFFFFF; color: var(--ink); box-shadow: inset 0 0 0 2px #7B1AFB; }
html.light #bs .x { background: rgba(11,12,14,0.06); } html.light .wait .spin { border-color: rgba(11,12,14,0.18); border-top-color: #0B0C0E; } html.light .wait { color: var(--mut); }
html.light .toast { background: #0B0C0E; color: #FFFFFF; } html.light .pair img, html.light .strip img { box-shadow: none; }
html.light .photo .cap, html.light .photo .cnt { color: #F5F5F7; }
html.light #scrim { background: rgba(20,14,34,0.35); }
@media (prefers-reduced-motion""")
pathlib.Path('app7.src.html').write_text(s); print('ok')
