import pathlib
s = pathlib.Path('../app14/app14.src.html').read_text()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
R('(design preview, App-14)</title>', '(design preview, App-15)</title>')
R('Design preview · Core screens, round App-14', 'Design preview · Core screens, round App-15')
R('<a href="app13.html">App-13</a> ·', '<a href="app14.html">App-14</a> · <a href="app13.html">App-13</a> ·')
R('<div class="segl">Row polish (App-14)</div>', '<div class="segl">Canvas texture (Night)</div><div class="sw"><button data-spk="on">Speckle</button><button data-spk="off">Flat (App-14)</button></div>\n  <div class="segl">Row polish (App-14)</div>')
R("p14: q.get('p14') || 'on' }", "p14: q.get('p14') || 'on', spk: q.get('spk') || 'on' }")
R("H.toggle('x14', P.p14 === 'on');", "H.toggle('x14', P.p14 === 'on'); H.toggle('spk', P.spk === 'on' && P.c === 'night');")
R("document.querySelectorAll('[data-p14]').forEach(b => b.classList.toggle('on', b.dataset.p14 === P.p14));", "document.querySelectorAll('[data-p14]').forEach(b => b.classList.toggle('on', b.dataset.p14 === P.p14)); document.querySelectorAll('[data-spk]').forEach(b => b.classList.toggle('on', b.dataset.spk === P.spk));")
R("document.querySelectorAll('[data-p14]').forEach(b => b.onclick = () => { P.p14 = b.dataset.p14; render(false); });", "document.querySelectorAll('[data-p14]').forEach(b => b.onclick = () => { P.p14 = b.dataset.p14; render(false); }); document.querySelectorAll('[data-spk]').forEach(b => b.onclick = () => { P.spk = b.dataset.spk; render(false); });")
R("@media (prefers-reduced-motion", r"""/* ===== App-15: speckle canvas behind the glass (founder's texture, violet, a third of the strength) ===== */
html.night.spk #app { background: url(__SPK__) 0 0 / 192px 192px, radial-gradient(85% 55% at 8% 0%, rgba(123,26,251,0.16), rgba(123,26,251,0) 70%), radial-gradient(55% 35% at 0% 0%, rgba(230,183,250,0.06), rgba(230,183,250,0) 70%), #13111A; }
html.night.spk .map::after { content: ''; position: absolute; inset: 0; pointer-events: none; background: url(__SPK__) 0 0 / 192px 192px; z-index: 0; }
html.night.spk .map .pin, html.night.spk .map .mapchip { z-index: 1; }
@media (prefers-reduced-motion""")
pathlib.Path('app15.src.html').write_text(s); print('ok')
