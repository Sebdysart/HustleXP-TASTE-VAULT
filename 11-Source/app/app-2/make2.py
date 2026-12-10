import pathlib, re
here = pathlib.Path(__file__).parent
s = (here / 'ab.src.html').read_text()
def R(a, b, n=1):
    global s
    assert a in s, a[:80]; s = s.replace(a, b, n)
R('Core screens A/B (design preview, App-1)', 'Core screens (design preview, App-2)', 0)
R('round App-1', 'round App-2')
CSS = r'''<style id="app2">
#app::after { content: ''; position: absolute; inset: 0; pointer-events: none; z-index: 19; opacity: .05; mix-blend-mode: overlay;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/></filter><rect width='160' height='160' filter='url(%23n)'/></svg>"); }
.head { padding: 14px 22px 4px; } .head .job { font-size: 20px; line-height: 26px; font-weight: 700; letter-spacing: -0.02em; margin-top: 4px; }
.rail { padding: 10px 22px 26px; }
.dl { display: flex; align-items: center; gap: 12px; min-height: 36px; font-size: 15px; color: var(--mut); font-weight: 600; }
.dl .tk { flex: none; width: 20px; height: 20px; border-radius: 10px; background: #3A3D42; position: relative; } .dl .tk::after { content: ''; position: absolute; left: 7px; top: 3.5px; width: 5px; height: 9px; border: solid #F5F5F7; border-width: 0 2px 2px 0; transform: rotate(45deg); }
.dl .dm { margin-left: auto; font-weight: 500; }
.tl { display: flex; align-items: center; gap: 12px; min-height: 34px; font-size: 15px; color: #8A8A90; font-weight: 600; } .tl .ring { flex: none; width: 20px; height: 20px; border-radius: 10px; box-shadow: inset 0 0 0 1.5px #3A3D42; }
.card { margin: 10px 0; padding: 20px; border-radius: 24px; background: linear-gradient(180deg, #1C1E22, #17191C); box-shadow: inset 0 1px 0 rgba(255,255,255,0.07), 0 18px 40px -18px rgba(0,0,0,0.7); }
.gl { width: 52px; height: 52px; border-radius: 16px; background: #F5F5F7; color: #111114; display: flex; align-items: center; justify-content: center; margin-bottom: 16px; }
.card .stage { font-size: 30px; line-height: 34px; font-weight: 800; letter-spacing: -0.035em; } .card .sub { margin-top: 8px; }
.hero { margin-top: 18px; } .hero b { display: block; font-size: 46px; line-height: 50px; font-weight: 800; letter-spacing: -0.04em; } .hero span { display: block; margin-top: 4px; font-size: 15px; font-weight: 600; color: var(--mut); }
.chips { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 16px; } .chips span { min-height: 36px; display: inline-flex; align-items: center; padding: 0 14px; border-radius: 18px; background: var(--fill2); font-size: 15px; font-weight: 600; }
.bigthumbs { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 8px; margin-top: 18px; } .bigthumbs i { aspect-ratio: 1; border-radius: 16px; background-size: cover; box-shadow: inset 0 0 0 1px rgba(255,255,255,0.06); }
.sheet2 { background: var(--sheet); border-radius: 30px 30px 0 0; padding: 28px 22px 230px; box-shadow: 0 -12px 40px rgba(0,0,0,0.4), inset 0 1px 0 rgba(255,255,255,0.06); position: relative; }
.sheet2::before { content: ''; position: absolute; top: 9px; left: 50%; width: 38px; height: 5px; margin-left: -19px; border-radius: 3px; background: #3A3D42; }
.sheet2 .h3:first-child { margin-top: 0; }
.block { box-shadow: inset 0 1px 0 rgba(255,255,255,0.05); }
.more { overflow: hidden; height: 0; } .more ul { list-style: none; padding: 0 0 12px; } .more li { font-size: 16px; line-height: 22px; padding: 6px 0 6px 18px; position: relative; color: var(--ink); } .more li::before { content: ''; position: absolute; left: 2px; top: 15px; width: 6px; height: 6px; border-radius: 3px; background: #A78BFA; }
.fact, .opt, .pill, .dl, .chips span { transition: transform 140ms var(--cb); } .fact:active, .opt:active { transform: scale(0.99); }
.pill { box-shadow: inset 0 -2px 0 rgba(0,0,0,0.12), 0 10px 30px -12px rgba(245,245,247,0.35); }
#winCard { position: absolute; left: 22px; right: 22px; bottom: 120px; padding: 18px; border-radius: 22px; background: #F5F5F7; color: #111114; display: flex; gap: 14px; align-items: center; opacity: 0; z-index: 18; pointer-events: none; }
#winCard .ck2 { flex: none; width: 44px; height: 44px; border-radius: 22px; background: #111114; position: relative; } #winCard .ck2::after { content: ''; position: absolute; left: 16px; top: 9px; width: 9px; height: 18px; border: solid #fff; border-width: 0 3px 3px 0; transform: rotate(45deg); }
#winCard b { display: block; font-size: 18px; } #winCard span { font-size: 15px; color: #5E5E64; font-weight: 500; }
</style>'''
R('</head>', CSS + '\n</head>')
R('''  <div class="segl">Layout</div><div class="seg"><button data-l="x">X</button><button data-l="y">Y</button></div>
  <div class="segl">Status band</div><div class="seg"><button data-b="charcoal">Charcoal</button><button data-b="glow">Violet glow</button></div>
  <div class="segl">Job-complete moment (Task)</div><div class="seg"><button data-w="flood">Flood + edge</button><button data-w="edge">Edge + check</button></div>''',
'''  <div class="segl">Job-complete moment (Task)</div><div class="seg"><button data-w="flood">Flood and ribbons</button><button data-w="edge">Quiet edge</button></div>
  <div style="margin-top:14px"><a class="restart" href="app1.html" style="text-decoration:none">Compare with App-1</a></div>''')
R('<div class="msg"><div class="ck"></div>', '<div class="msg"><div class="ck"></div>')
R('<div id="edge"></div>', '<div id="edge"></div><div id="winCard"><span class="ck2"></span><div><b>Job complete</b><span>You confirmed the agreed work.</span></div></div>')

# ---- new data + render ----
a = s.index('function data(s) {'); b = s.index('function go(s) {')
NEW = r'''const G = {
  quotes: '<path d="M4 13h4l2 3h4l2-3h4"/><path d="M5 13l2-8h10l2 8v6H5z"/>',
  pay: '<rect x="3" y="6" width="18" height="13" rx="2.5"/><path d="M3 10h18M7 15h4"/>',
  cal: '<rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/><path d="M9 14.5l2 2 4-4"/>',
  proof: '<rect x="3" y="6" width="18" height="14" rx="3"/><circle cx="12" cy="13" r="3.5"/><path d="M8 6l1.5-2h5L16 6"/>',
  star: '<path d="M12 3.5l2.6 5.3 5.9.9-4.2 4.1 1 5.8L12 16.9l-5.3 2.7 1-5.8-4.2-4.1 5.9-.9z"/>' };
const gl = k => `<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">${G[k]}</svg>`;
function data(s) {
  if (s === 'request') return { top: 'Request', cat: 'Assembly & mounting', job: 'Assemble an IKEA desk',
    done: [['Request sent', 'Nov 30']], todo: ['Approve and pay', 'Scheduled', 'Work done'],
    card: { g: 'quotes', t: 'Waiting for quotes', sub: 'Sent to every eligible local business. HustleXP checks each quote before you see it.', hero: '<div class="chips"><span>Nothing booked yet</span><span>Free to request</span></div>' },
    sections: [['Details', [['When', 'Flexible', 'Within 2 weeks'], ['Where', '123 Example Ave NE', '<span class="ok">✓</span> Address confirmed'], ['Work', '3 activities', '', 'See all', ['Unbox and sort the parts', 'Assemble the desk frame and drawers', 'Flatten the boxes for your recycling']], ['Photos', 'None yet', 'Photos help businesses quote']]]],
    primary: ['Add photos', () => toast('Photo picker would open here.')], links: ['Share request', 'Contact support', 'Delete request'] };
  if (s === 'proposal' && !S.paid) return { top: 'Proposal', cat: 'Assemble an IKEA desk', job: 'Business 236405',
    done: [['Request sent', 'Nov 30'], ['Quotes', '1 ready']], todo: ['Scheduled', 'Work done'],
    card: { g: 'pay', t: 'Your first quote is ready', sub: 'Reviewed by HustleXP before it reached you. Verified business.', hero: '<div class="hero"><b>$88.08</b><span>Total · your first job has no HustleXP platform fee</span></div>' },
    sections: [['Quote', 'MONEY'], ['Details', [['Window', 'Dec 10 – Dec 13', ''], ['Work', '1. Assemble an IKEA desk', 'Assembly only, you supply the parts'], ['Valid until', 'Dec 12, 5:00 PM', ''], ['Legal name', 'Shown before you pay', '']]]],
    primary: ['Choose a date', dateSheet], secondary: ['Message', () => toast('The conversation would open here.')], links: ['Decline'] };
  if (s === 'proposal') return { top: 'Proposal', cat: 'Assemble an IKEA desk', job: 'Example Assembly Co.',
    done: [['Request sent', 'Nov 30'], ['Quotes', '1 ready'], ['Paid', '$88.08 · Dec 9']], todo: ['Work done'],
    card: { g: 'cal', t: "You're booked", sub: 'Example Assembly Co. (Business 236405) has your date.', hero: `<div class="hero"><b>${esc(S.chose || 'Dec 11')}</b><span>${esc(S.slot || '1 PM – 4 PM')} · work continues in your task</span></div>` },
    sections: [['Quote', 'MONEY'], ['Details', [['Work', '1. Assemble an IKEA desk', 'Assembly only, you supply the parts']]]],
    primary: ['View task', () => go('task')], links: ['Message', 'Help'] };
  if (!S.completed) return { top: 'Task', cat: 'Lawn care', job: 'Mow the lawn',
    done: [['Paid', '$87.39 · Dec 2'], ['Scheduled', 'Dec 9']], todo: ['You confirm', 'Leave a review'],
    card: { g: 'proof', t: 'Proof is in. Check it.', sub: 'Share your completion code only if the work matches what you agreed.', hero: '<div class="bigthumbs">' + LAWN.map(u => `<i style="background-image:url('${u}')"></i>`).join('') + '</div>' },
    sections: [['Details', [['Agreed', '1. Mow the lawn', 'Lawn care'], ['Business', 'Business 236405', '', 'Message'], ['Proof sent', 'Today, 2:14 PM', '']]]],
    primary: ['Review completion proof', proofSheet], links: ['Photos', 'Activity', 'Help'] };
  return { top: 'Task', cat: 'Lawn care', job: 'Mow the lawn',
    done: [['Paid', '$87.39 · Dec 2'], ['Scheduled', 'Dec 9'], ['Proof checked', 'Today'], ['You confirmed', 'Today']], todo: [],
    card: { g: 'star', t: 'Job complete', sub: 'Thanks for confirming. A short review helps other neighbours choose.', hero: '<div class="chips"><span>Agreed work done</span><span>Business 236405 told</span></div>' },
    sections: [['Details', [['Agreed', '1. Mow the lawn', 'Lawn care'], ['Business', 'Business 236405', '', 'Message']]]],
    primary: ['Leave a review', () => toast('The review form would open here.')], links: ['Photos', 'Activity', 'Help'] };
}
const moneyRows = () => `<div class="block">
  <div class="fact"><span class="l">Business price</span><span class="v">$80.00</span></div>
  <div class="fact"><span class="l">HustleXP platform fee</span><span class="v"><s>$6.00</s>$0.00<small>First job, no fee</small></span></div>
  <div class="fact"><span class="l">Tax</span><span class="v">$8.08</span></div>
  <div class="fact total"><span class="l">Total</span><span class="v">$88.08</span></div></div>`;
const factHTML = (f, i) => `<div class="fact" ${f[4] ? `data-more="${i}"` : ''}><span class="l">${f[0]}</span><span class="v">${f[1]}${f[2] ? `<small>${f[2]}</small>` : ''}</span>${f[3] ? `<span class="act" role="button" tabindex="0">${f[3]}</span>` : ''}</div>${f[4] ? `<div class="more" id="more${i}"><ul>${f[4].map(x => `<li>${esc(x)}</li>`).join('')}</ul></div>` : ''}`;

function render(mode) {
  const d = data(P.s); $('toptitle').textContent = d.top; document.body.classList.add('lx');
  const actions = `<div class="dock" id="dock">${d.primary ? `<div class="pill" id="primary" role="button" tabindex="0">${esc(d.primary[0])}</div>` : ''}${d.secondary ? `<div class="pill sec" id="secondary" role="button" tabindex="0">${esc(d.secondary[0])}</div>` : ''}
    ${d.links.length ? `<div class="links">${d.links.map(l => `<b role="button" tabindex="0">${esc(l)}</b>`).join('')}</div>` : '<div style="height:12px"></div>'}</div>`;
  $('view').innerHTML = `<div class="scroll" id="sc"><div class="head"><div class="cat">${esc(d.cat)}</div><div class="job">${esc(d.job)}</div></div>
    <div class="rail">${d.done.map(([t, m]) => `<div class="dl"><span class="tk"></span>${esc(t)}<span class="dm">${esc(m)}</span></div>`).join('')}
      <div class="card"><div class="gl">${gl(d.card.g)}</div><div class="stage">${esc(d.card.t)}</div><div class="sub">${esc(d.card.sub)}</div>${d.card.hero}</div>
      ${d.todo.map(t => `<div class="tl"><span class="ring"></span>${esc(t)}</div>`).join('')}</div>
    <div class="sheet2">${d.sections.map(([h, rows]) => `<div class="h3">${h}</div>` + (rows === 'MONEY' ? moneyRows() : `<div class="block">${rows.map(factHTML).join('')}</div>`)).join('')}</div></div>${actions}`;
  if (d.primary) $('primary').onclick = d.primary[1]; if (d.secondary) $('secondary').onclick = d.secondary[1];
  $('view').querySelectorAll('.links b').forEach(b => { b.onclick = () => toast(b.textContent + ' would open here.'); });
  $('view').querySelectorAll('.act').forEach(b => { const f = b.closest('.fact'); b.onclick = () => {
    if (f.dataset.more === undefined) return toast(b.textContent + ' would open here.');
    const m = $('more' + f.dataset.more), open = !m.classList.contains('open'); m.classList.toggle('open', open); b.textContent = open ? 'Hide' : 'See all';
    const h = m.scrollHeight; m.animate([{ height: open ? '0px' : h + 'px' }, { height: open ? h + 'px' : '0px' }], { duration: reduced ? 1 : 320, easing: 'cubic-bezier(0.2,0,0,1)' }); m.style.height = open ? 'auto' : '0px'; }; });
  document.querySelectorAll('[data-s]').forEach(b => b.classList.toggle('on', b.dataset.s === P.s)); document.querySelectorAll('[data-w]').forEach(b => b.classList.toggle('on', b.dataset.w === P.w));
  if (reduced || !mode) return;
  const E = 'cubic-bezier(0.2,0,0,1)', v = $('view');
  if (mode === 'advance') {
    const dls = v.querySelectorAll('.dl'), last = dls[dls.length - 1];
    if (last) { last.animate([{ opacity: 0, transform: 'translateY(30px)' }, { opacity: 1, transform: 'none' }], { duration: 420, easing: E });
      last.querySelector('.tk').animate([{ transform: 'scale(0.3)' }, { transform: 'scale(1.25)', offset: 0.6 }, { transform: 'none' }], { duration: 460, delay: 200, easing: 'ease-out', fill: 'backwards' }); }
    v.querySelector('.card').animate([{ opacity: 0, transform: 'translateY(28px) scale(0.97)' }, { opacity: 1, transform: 'none' }], { duration: 560, delay: 120, easing: E, fill: 'backwards' });
    v.querySelector('.gl').animate([{ transform: 'scale(0.6) rotate(-12deg)' }, { transform: 'scale(1.08)', offset: 0.6 }, { transform: 'none' }], { duration: 520, delay: 260, easing: 'ease-out', fill: 'backwards' });
    v.querySelectorAll('.card .hero, .card .chips, .card .bigthumbs').forEach(h => h.animate([{ opacity: 0, transform: 'translateY(10px)' }, { opacity: 1, transform: 'none' }], { duration: 420, delay: 420, easing: E, fill: 'backwards' }));
    v.querySelector('.sheet2').animate([{ transform: 'translateY(40px)' }, { transform: 'none' }], { duration: 560, easing: E });
    return; }
  const parts = [...v.querySelectorAll('.head > *, .rail > *'), v.querySelector('.sheet2')];
  parts.forEach((p, i) => p.animate([{ opacity: 0, transform: 'translateY(16px)' }, { opacity: 1, transform: 'none' }], { duration: 520, delay: 30 + i * 45, easing: E, fill: 'backwards' }));
  v.querySelectorAll('.dl .tk').forEach((t, i) => t.animate([{ transform: 'scale(0.3)' }, { transform: 'scale(1.2)', offset: 0.6 }, { transform: 'none' }], { duration: 420, delay: 160 + i * 90, easing: 'ease-out', fill: 'backwards' }));
}
// the current stage folds into a tick, the next one grows in its place
function advance(mut) { const c = $('view').querySelector('.card');
  if (!c || reduced) { mut(); render(false); return; }
  const a = c.animate([{ opacity: 1, transform: 'none', maxHeight: c.offsetHeight + 'px' }, { opacity: 0, transform: 'translateY(-12px) scale(0.96)', maxHeight: '36px' }], { duration: 300, easing: 'cubic-bezier(0.4,0,1,1)', fill: 'forwards' });
  a.onfinish = () => { mut(); render('advance'); $('sc').scrollTo({ top: 0 }); }; }
'''
s = s[:a] + NEW + s[b:]
R("function go(s) { P.s = s; render(true); }", "function go(s) { P.s = s; render(true); }")
R("$('pay').onclick = () => commit($('pay'), 'Paid', 1100, () => { closeSheet(); S.paid = true; setTimeout(() => { render(true); toast('Paid. Business 236405 has your date.'); }, 380); });",
  "$('pay').onclick = () => commit($('pay'), 'Paid', 1100, () => { closeSheet(); setTimeout(() => advance(() => { S.paid = true; }), 420); });")
R("S.chose = o.dataset.d.replace(/^\\w+, /, '');", "S.chose = o.dataset.d; S.slot = o.querySelector('small').textContent;")
R("Example Assembly Co. (Business 236405) · ${esc(S.chose)}", "Example Assembly Co. (Business 236405) · ${esc(S.chose)}, ${esc(S.slot)}")
# ---- win v2 ----
a = s.index('function win() {'); b = s.index('// ---- device fit')
WIN = r'''function win() {
  const W = $('win'), c = $('wc'), x = c.getContext('2d'), msg = W.querySelector('.msg'), edge = $('edge'), card = $('winCard');
  c.width = 393 * 2; c.height = Hd * 2; c.style.height = Hd + 'px'; c.style.width = '393px'; x.setTransform(2, 0, 0, 2, 0, 0);
  const flood = P.w === 'flood' && !reduced, t0 = performance.now(); W.style.display = 'block'; msg.style.opacity = 0; card.style.opacity = 0;
  const pill = $('primary') ? $('primary').getBoundingClientRect() : null, ar = $('app').getBoundingClientRect(), py = pill ? (pill.top - ar.top) / s + 29 : Hd - 80;
  const END = flood ? 3.4 : 2.6;
  (function f(now) {
    const t = (now - t0) / 1000; x.clearRect(0, 0, 393, Hd);
    if (flood) {
      const rise = Math.min(1, t / 0.9), e = 1 - Math.pow(1 - rise, 3), y = py - e * (py + 80), fade = t < 1.0 ? 1 : Math.max(0, 1 - (t - 1.0) / 0.35);
      if (fade > 0) { const g = x.createLinearGradient(0, y - 40, 0, Hd); g.addColorStop(0, `rgba(196,181,253,${fade})`); g.addColorStop(0.35, `rgba(139,92,246,${fade})`); g.addColorStop(1, `rgba(91,33,182,${fade})`);
        x.fillStyle = g; x.beginPath(); x.moveTo(0, Hd); const amp = 18 * (1 - e * 0.5);
        for (let i = 0; i <= 393; i += 4) x.lineTo(i, y + Math.sin(i / 38 + t * 8) * amp + Math.sin(i / 19 - t * 5) * amp * 0.4); x.lineTo(393, Hd); x.closePath(); x.fill(); }
      if (t > 0.85) { x.fillStyle = `rgba(12,13,15,${Math.min(0.97, (t - 0.85) / 0.3) * (t > END - 0.45 ? Math.max(0, (END - t) / 0.45) : 1)})`; x.fillRect(0, 0, 393, Hd); }
      if (t > 0.95 && t < END) { const k = Math.min(1, (t - 0.95) / 0.55), out = t > END - 0.7 ? Math.max(0, (END - t) / 0.7) : 1;
        for (const [yy, ph, dir] of [[Hd * 0.16, 0, 1], [Hd * 0.86, 2, -1]]) {
          const gr = x.createLinearGradient(0, 0, 393, 0); gr.addColorStop(0, `rgba(167,139,250,${0.95 * out})`); gr.addColorStop(1, `rgba(109,40,217,${0.95 * out})`);
          x.strokeStyle = gr; x.lineWidth = 58; x.lineCap = 'round'; x.beginPath(); const x0 = dir > 0 ? -40 : 433, span = 473 * k;
          for (let i = 0; i <= 60; i++) { const px = x0 + dir * span * i / 60, py2 = yy + Math.sin(i / 7 + t * 4 + ph) * 22; if (i) x.lineTo(px, py2); else x.moveTo(px, py2); } x.stroke(); } }
    } else if (t < END) { x.fillStyle = `rgba(12,13,15,${Math.min(0.45, t / 0.3) * (t > END - 0.4 ? Math.max(0, (END - t) / 0.4) : 1)})`; x.fillRect(0, 0, 393, Hd); }
    const showAt = flood ? 1.05 : 0.2, inn = Math.min(1, Math.max(0, (t - showAt) / 0.35)), outv = t > END - 0.45 ? Math.max(0, (END - t) / 0.45) : 1;
    if (flood) { msg.style.opacity = inn * outv; const sp = inn < 1 ? 0.7 + 0.38 * inn - 0.08 * Math.sin(inn * Math.PI) : 1; msg.style.transform = `scale(${Math.min(1.04, sp)})`; }
    else { card.style.opacity = inn * outv; card.style.transform = `translateY(${(1 - inn) * 24}px)`; }
    edge.style.opacity = (t < showAt ? 0 : Math.min(1, (t - showAt) / 0.3)) * outv; edge.style.setProperty('--a', (reduced ? 0 : (flood ? t * 120 : (t - showAt) * 300)) + 'deg');
    if (t < END) requestAnimationFrame(f); else { W.style.display = 'none'; edge.style.opacity = 0; card.style.opacity = 0; advance(() => { S.completed = true; }); }
  })(t0);
}

'''
s = s[:a] + WIN + s[b:]
R("document.querySelectorAll('[data-l]').forEach(b => b.onclick = () => { P.l = b.dataset.l; render(true); });\n", "")
R("document.querySelectorAll('[data-b]').forEach(b => b.onclick = () => { P.b = b.dataset.b; render(false); });\n", "")
R("$('restart').onclick = () => { Object.assign(S, { paid: false, completed: false, chose: null }); closeSheet(); render(true); };",
  "$('restart').onclick = () => { Object.assign(S, { paid: false, completed: false, chose: null, slot: null }); closeSheet(); render(true); };")
(here / 'ab2.src.html').write_text(s)
print('ok')
