import pathlib
s = pathlib.Path('../app3/app3.src.html').read_text()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:70]); s = s.replace(a, b)
R("<title>HustleXP · Core screens (design preview, App-3)</title>", "<title>HustleXP · Core screens (design preview, App-4)</title>")
R("@font-face { font-family: Geist; src: url(__GEIST__) format('woff2'); font-weight: 100 900; }\n", "")
R("html { --ff: Geist, system-ui, sans-serif; } html.manrope { --ff: Manrope, sans-serif; }", "html { --ff: Manrope, system-ui, sans-serif; }")
# signature layer
R("@media (prefers-reduced-motion", """/* ===== HustleXP signature layer (html.sig) ===== */
html.sig { --base: #07060B; --raise: #15121B; --raise2: #29272E; --mut: #A9A4B5; --lav: #B69CFF; }
html.sig .list, html.sig .photo, html.sig .opt, html.sig .acts .ic, html.sig .person .ic { box-shadow: inset 0 0 0 1px rgba(255,255,255,0.08); }
html.sig .list { border-radius: 12px; } html.sig .photo { border-radius: 12px; } html.sig .opt { border-radius: 12px; } html.sig .strip img { border-radius: 10px; }
html.sig .row + .row::before { background: rgba(255,255,255,0.08); }
html.sig .track .fill { background: var(--ink); } html.sig .track .dots i { background: #2A2735; } html.sig .track .bar { background: #2A2735; }
html.sig .track .dots i.cur { background: var(--lav); animation-name: pulseL; } html.sig .track .lab span.cur { color: var(--lav); }
@keyframes pulseL { 0% { box-shadow: 0 0 0 3px var(--base), 0 0 0 3px rgba(182,156,255,.6); } 100% { box-shadow: 0 0 0 3px var(--base), 0 0 0 16px rgba(182,156,255,0); } }
html.sig .seg i { background: #2A2735; } html.sig .seg i.cur { background: rgba(182,156,255,0.35); } html.sig .seg i.cur::after { background: linear-gradient(90deg, transparent, var(--lav), transparent); }
html.sig .seglab b { color: var(--lav); } html.sig .seg.done i { background: var(--lav); }
html.sig .av { background: #29272E; box-shadow: inset 0 0 0 1px rgba(255,255,255,0.1); color: #EDEAF5; }
html.sig .av .vb { background: var(--lav); color: #07060B; }
html.sig .chip.ok { color: var(--lav); background: rgba(182,156,255,0.13); }
html.sig .opt.on { background: var(--raise2); color: var(--ink); box-shadow: inset 0 0 0 2px var(--lav); } html.sig .opt.on small { color: var(--mut); }
html.sig .ush { background: var(--raise); box-shadow: 0 -10px 40px rgba(0,0,0,0.6), inset 0 1px 0 rgba(255,255,255,0.08); } html.sig .ush::before { background: #3A3646; }
html.sig .mapchip { background: rgba(21,18,27,0.92); color: var(--ink); box-shadow: inset 0 0 0 1px rgba(255,255,255,0.1), 0 10px 30px -10px rgba(0,0,0,0.8); display: flex; align-items: center; gap: 8px; }
html.sig .mapchip::before { content: ''; width: 8px; height: 8px; border-radius: 4px; background: var(--lav); }
html.sig .pin { background: var(--lav); box-shadow: 0 0 0 6px rgba(182,156,255,0.2), 0 0 0 16px rgba(182,156,255,0.08); } html.sig .pin::after { background: #07060B; }
html.sig #bs { background: var(--raise); box-shadow: inset 0 1px 0 rgba(255,255,255,0.08); } html.sig #bs.white { background: #FFFFFF; }
html.sig .dock.r { background: linear-gradient(to bottom, rgba(21,18,27,0), var(--raise) 30%); }
.pair { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 18px; } .pair figure { margin: 0; } .pair img { width: 100%; aspect-ratio: 1; object-fit: cover; border-radius: 10px; display: block; box-shadow: inset 0 0 0 1px rgba(255,255,255,0.08); }
.pair figcaption { margin-top: 8px; font-size: 15px; font-weight: 600; } .pair figcaption small { display: block; font-size: 15px; font-weight: 500; color: var(--mut); }
#rise { position: absolute; left: -30%; right: -30%; bottom: 0; height: 100%; z-index: 20; pointer-events: none; opacity: 0; background: radial-gradient(ellipse 48% 26% at 50% 44%, rgba(182,156,255,0.55), rgba(123,26,251,0.45) 40%, rgba(55,1,225,0) 100%); }
@media (prefers-reduced-motion""")
R('<div id="scrim"></div>', '<div id="scrim"></div><div id="rise"></div>')
R('<div class="segl">Type</div><div class="sw"><button data-f="geist">Geist</button><button data-f="manrope">Manrope</button></div>',
  '<div class="segl">Look</div><div class="sw"><button data-g="on">HustleXP (App-4)</button><button data-g="off">App-3 (Uber look)</button></div>')
R('Design preview · Core screens, round App-3', 'Design preview · Core screens, round App-4')
R('<a href="app2.html">App-2</a> · <a href="app1.html">App-1</a>', '<a href="app3.html">App-3</a> · <a href="app2.html">App-2</a> · <a href="app1.html">App-1</a>')
R("P = { s: q.get('s') || 'request', f: q.get('f') || 'geist' }", "P = { s: q.get('s') || 'request', g: q.get('g') || 'on' }")
R("document.documentElement.classList.toggle('manrope', P.f === 'manrope');", "document.documentElement.classList.toggle('sig', P.g === 'on');")
R("document.querySelectorAll('[data-f]').forEach(b => b.classList.toggle('on', b.dataset.f === P.f));", "document.querySelectorAll('[data-g]').forEach(b => b.classList.toggle('on', b.dataset.g === P.g));")
R("document.querySelectorAll('[data-f]').forEach(b => b.onclick = () => { P.f = b.dataset.f; render(false); });", "document.querySelectorAll('[data-g]').forEach(b => b.onclick = () => { P.g = b.dataset.g; render(false); });")
R("window.__S = S; window.__P = P;", "window.__S = S; window.__P = P; const sig = () => P.g === 'on';")
# tracker current label
R('<span class="on">Quotes</span>', '<span class="on cur">Quotes</span>')
# proposal: brand word
R("""<div class="group" style="text-align:left"><div class="list">
      <div class="row"><span class="k">Business price</span>""", """<div class="group" style="text-align:left">${P.g === 'on' ? '<div class="gh">A clear price</div>' : ''}<div class="list">
      <div class="row"><span class="k">Business price</span>""")
# map palette
R("""function mapSVG() {
  let r = '';""", """function mapSVG() {
  const sg = P.g === 'on', C = sg ? { bg: '#0A0814', rd: '#18152B', pk: '#110F22', wt: '#0E0C1E', rt: '#B69CFF', ro: '.45' } : { bg: '#111215', rd: '#202227', pk: '#13241C', wt: '#0F1A26', rt: '#F5F5F7', ro: '.25' };
  let r = '';""")
R('stroke="#202227" stroke-width="${i % 3 ? 7 : 12}"', 'stroke="${C.rd}" stroke-width="${i % 3 ? 7 : 12}"')
R('stroke="#202227" stroke-width="${i % 3 ? 6 : 11}"', 'stroke="${C.rd}" stroke-width="${i % 3 ? 6 : 11}"')
R('<rect width="393" height="480" fill="#111215"/>', '<rect width="393" height="480" fill="${C.bg}"/>${sg ? \'<defs><radialGradient id="ul" cx="0" cy="0" r="1"><stop offset="0" stop-color="#7B1AFB" stop-opacity=".16"/><stop offset="1" stop-color="#7B1AFB" stop-opacity="0"/></radialGradient></defs>\' : \'\'}')
R('fill="#13241C"/><path d="M-10 300', 'fill="${C.pk}"/><path d="M-10 300')
R('fill="#13241C" opacity=".8"/>', 'fill="${C.pk}" opacity=".8"/>')
R('fill="#0F1A26"/>${r}', 'fill="${C.wt}"/>${r}${sg ? \'<rect width="393" height="480" fill="url(#ul)" transform="scale(1.6)"/>\' : \'\'}')
R('stroke="#F5F5F7" stroke-opacity=".25" stroke-width="4"', 'stroke="${C.rt}" stroke-opacity="${C.ro}" stroke-width="4"')
# task: done class + mirror
R("""<div class="seg">${segs""", """<div class="seg${S.done ? ' done' : ''}">${segs""")
R("""${S.proof || S.done ? `<div class="strip"><img src="${IMG.bag}" alt="Proof photo: bagged leaves"><img src="${IMG.p2}" alt="Proof photo: the backyard"></div>` : ''}""",
  """${S.proof || S.done ? (P.g === 'on' ? mirror() : `<div class="strip"><img src="${IMG.bag}" alt="Proof photo: bagged leaves"><img src="${IMG.p2}" alt="Proof photo: the backyard"></div>`) : ''}""")
R("function render(anim) {", """function mirror() { return `<div class="pair"><figure><img src="${IMG.req}" alt="Your photo before the job"><figcaption>You asked<small>Your photo · Nov 30</small></figcaption></figure><figure><img src="${IMG.bag}" alt="The business's proof photo"><figcaption>They did<small>Proof · today, 2:14 PM</small></figcaption></figure></div>`; }
function render(anim) {""")
R("""<div class="bsh">Check the work</div><p class="body" style="margin-top:8px">Business 236405 sent these today at 2:14 PM.</p><div class="strip"><img src="${IMG.bag}" alt=""><img src="${IMG.p2}" alt=""></div>""",
  """<div class="bsh">Check the work</div><p class="body" style="margin-top:8px">${P.g === 'on' ? 'Compare their proof with what you asked for.' : 'Business 236405 sent these today at 2:14 PM.'}</p>${P.g === 'on' ? mirror() : `<div class="strip"><img src="${IMG.bag}" alt=""><img src="${IMG.p2}" alt=""></div>`}""")
# rising light at the pay commitment
R("""$('pay').onclick = () => commit($('pay'), 'Paid', 1000, () => { closeSheet(); S.paid = true; setTimeout(() => render(true), 360); });""",
  """$('pay').onclick = () => { const rz = $('rise'); if (P.g === 'on' && !reduced) rz.animate([{ opacity: 0, transform: 'translateY(35%)' }, { opacity: 1, transform: 'none', offset: 0.55 }, { opacity: 1, transform: 'none', offset: 0.8 }, { opacity: 0, transform: 'translateY(-10%)' }], { duration: 2100, easing: 'cubic-bezier(0.2,0,0,1)' });
    commit($('pay'), 'Paid', 1000, () => { closeSheet(); S.paid = true; setTimeout(() => render(true), 360); }); };""")
pathlib.Path('app4.src.html').write_text(s); print('ok')
