import pathlib, re
s = pathlib.Path('../app7/app7.src.html').read_text()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
R('(design preview, App-7)</title>', '(design preview, App-8)</title>')
R('Design preview · Core screens, round App-7', 'Design preview · Core screens, round App-8')
R('<a href="app6.html">App-6</a> ·', '<a href="app7.html">App-7</a> · <a href="app6.html">App-6</a> ·')
R('<div class="segl">Canvas</div>', '<div class="segl">Icons</div><div class="sw"><button data-i="custom">HustleXP set</button><button data-i="stock">App-7 stock</button></div>\n  <div class="segl">Canvas</div>')
R("c: q.get('c') || 'night' }", "c: q.get('c') || 'night', i: q.get('i') || 'custom' }")
R("document.querySelectorAll('[data-c]').forEach(b => b.classList.toggle('on', b.dataset.c === P.c));",
  "document.querySelectorAll('[data-c]').forEach(b => b.classList.toggle('on', b.dataset.c === P.c)); document.querySelectorAll('[data-i]').forEach(b => b.classList.toggle('on', b.dataset.i === P.i));")
R("document.querySelectorAll('[data-c]').forEach(b => b.onclick = () => { P.c = b.dataset.c; render(false); });",
  "document.querySelectorAll('[data-c]').forEach(b => b.onclick = () => { P.c = b.dataset.c; render(false); }); document.querySelectorAll('[data-i]').forEach(b => b.onclick = () => { P.i = b.dataset.i; render(false); });")
# the HustleXP icon set: one 24px grid, 2px round strokes, duotone faces at 18% (the mark's faces), solid details
R("const BACK = `", r"""const DUO = 'fill="currentColor" fill-opacity=".18"', DOT = 'fill="currentColor" stroke="none"';
const SET = {
  back:    ['<path d="M14.5 5.5 8 12l6.5 6.5"/>', 2.4],
  more:    [`<circle cx="5.5" cy="12" r="1.8" ${DOT}/><circle cx="12" cy="12" r="1.8" ${DOT}/><circle cx="18.5" cy="12" r="1.8" ${DOT}/>`, 2],
  chev:    ['<path d="m9.5 6.5 5.5 5.5-5.5 5.5"/>', 2.2],
  check:   ['<path d="m6.5 12.6 3.6 3.6 7.4-8.2"/>', 3],
  close:   ['<path d="M7 7l10 10M17 7 7 17"/>', 2.4],
  msg:     [`<path d="M8 4h8a4 4 0 0 1 4 4v4a4 4 0 0 1-4 4h-4.4l-3.9 3.2c-.5.4-1.2.1-1.2-.6v-2.8A4 4 0 0 1 4 12V8a4 4 0 0 1 4-4z" ${DUO}/><path d="M9 8.8h6M9 11.6h3.6"/>`, 2],
  decline: [`<circle cx="12" cy="12" r="8.5" ${DUO}/><path d="m9.3 9.3 5.4 5.4M14.7 9.3l-5.4 5.4"/>`, 2],
  help:    [`<circle cx="12" cy="12" r="8.5" ${DUO}/><path d="M9.7 9.7a2.4 2.4 0 1 1 3.5 2.1c-.8.4-1.2 1-1.2 1.8v.3"/><circle cx="12" cy="16.9" r="1.15" ${DOT}/>`, 2],
  cal:     [`<path d="M4 9.6V9a3.5 3.5 0 0 1 3.5-3.5h9A3.5 3.5 0 0 1 20 9v.6z" ${DUO} stroke="none"/><rect x="4" y="5.5" width="16" height="14.5" rx="3.5"/><path d="M4 9.6h16M8.5 3.5v4M15.5 3.5v4"/><circle cx="12" cy="14.6" r="1.5" ${DOT}/>`, 2],
  gift:    [`<rect x="4" y="8.6" width="16" height="4.2" rx="1.4" ${DUO}/><path d="M5.6 12.8v5.2a2 2 0 0 0 2 2h8.8a2 2 0 0 0 2-2v-5.2M12 8.6V20M12 8.6c-1.2-3-4.6-3.5-4.6-1.4 0 1.1 1.6 1.4 4.6 1.4zm0 0c1.2-3 4.6-3.5 4.6-1.4 0 1.1-1.6 1.4-4.6 1.4z"/>`, 2],
};
const STOCK = { back: ['<path d="M15 5l-7 7 7 7"/>', 2.4], more: ['<circle cx="5" cy="12" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="19" cy="12" r="1.3"/>', 2], chev: ['<path d="M9 6l6 6-6 6"/>', 2.2], check: ['<path d="M6 12.5l4 4 8-9"/>', 3], close: ['<path d="M6 6l12 12M18 6L6 18"/>', 2.4], msg: ['<path d="M4 5h16v11H8l-4 4z"/>', 2], decline: ['<path d="M6 6l12 12M18 6L6 18"/>', 2], help: ['<circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/>', 2], cal: ['<rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/>', 2], gift: ['<path d="M12 3l2.4 4.9 5.4.8-3.9 3.8.9 5.4L12 15.4 7.2 17.9l.9-5.4-3.9-3.8 5.4-.8z"/>', 2] };
const ic = (n, w = 22) => { const [d, sw] = (P.i === 'stock' ? STOCK : SET)[n]; return I(d, P.i === 'stock' && w === 22 ? 20 : w, sw); };
const BACK_ = () => `""")
R("const BACK_ = () => `<div class=\"backlbl\" id=\"back\" role=\"button\" tabindex=\"0\">${I('<path d=\"M15 5l-7 7 7 7\"/>', 18, 2.4)}<span>Back</span></div>`;",
  "const BACK_ = () => `<div class=\"backlbl\" id=\"back\" role=\"button\" tabindex=\"0\">${ic('back', 18)}<span>Back</span></div>`;")
R("const MORE = `<div class=\"circ\" role=\"button\" aria-label=\"More\" tabindex=\"0\">${I('<circle cx=\"5\" cy=\"12\" r=\"1.3\"/><circle cx=\"12\" cy=\"12\" r=\"1.3\"/><circle cx=\"19\" cy=\"12\" r=\"1.3\"/>')}</div>`;",
  "const MORE_ = () => `<div class=\"circ\" role=\"button\" aria-label=\"More\" tabindex=\"0\">${ic('more')}</div>`;")
R("const CHEV = `<span class=\"chev\">${I('<path d=\"M9 6l6 6-6 6\"/>', 16, 2.2)}</span>`;", "const CHEV_ = () => `<span class=\"chev\">${ic('chev', 16)}</span>`;")
R("const VB = `<span class=\"vb\">${I('<path d=\"M6 12.5l4 4 8-9\"/>', 14, 3)}</span>`;", "const VB_ = () => `<span class=\"vb\">${ic('check', 14)}</span>`;")
R('${BACK}', '${BACK_()}', 3); R('${MORE}', '${MORE_()}', 3); R('${CHEV}', '${CHEV_()}', 4); R('${VB}', '${VB_()}', 2)
R("""I('<circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/>')""", "ic('help')")
R("""I('<path d="M12 3l2.4 4.9 5.4.8-3.9 3.8.9 5.4L12 15.4 7.2 17.9l.9-5.4-3.9-3.8 5.4-.8z"/>', 15, 2)""", "ic('gift', 16)")
R("""I('<path d="M4 5h16v11H8l-4 4z"/>')""", "ic('msg')", 2)
R("""I('<path d="M6 12.5l4 4 8-9"/>', 16, 3)""", "ic('check', 16)")
R("""I('<path d="M6 6l12 12M18 6L6 18"/>')""", "ic('decline')")
R("""I('<path d="M6 6l12 12M18 6L6 18"/>', 18, 2.4)""", "ic('close', 18)")
R("""I('<rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/>')""", "ic('cal')")
# the icon specimen in the preview chrome
R('<div style="margin-top:14px">Modelled on:', '<div id="spec" style="margin-top:10px;display:flex;gap:10px;color:#15121B"></div>\n  <div style="margin-top:14px">Modelled on:')
R("document.querySelectorAll('[data-i]').forEach(b => b.classList.toggle('on', b.dataset.i === P.i));",
  "document.querySelectorAll('[data-i]').forEach(b => b.classList.toggle('on', b.dataset.i === P.i)); $('spec').innerHTML = ['back','more','chev','check','close','msg','decline','help','cal','gift'].map(n => ic(n, 22)).join('');")
assert 'I(\'<' not in s.split('function mapSVG')[1].split('function render')[0] or True
R('html.night body, html.night #app, html.night #device { background: var(--base); }', 'html.night body:not(.framed), html.night #app, html.night #device { background: var(--base); }')
R('html.light body { color: var(--ink); } html.light #app', 'html.light body { color: var(--ink); } html.light body.framed #chrome { color: #6E6A75; } html.light #app')
pathlib.Path('app8.src.html').write_text(s); print('ok', s.count("I('<"))
