import pathlib
s = pathlib.Path('../app15/app15.src.html').read_text()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
def RIN(fn, a, b):
    global s
    i = s.index(f'function {fn}() {{'); j = s.index('\n}\n', i); seg = s[i:j]
    assert seg.count(a) == 1, (seg.count(a), a[:60]); s = s[:i] + seg.replace(a, b) + s[j:]
R('(design preview, App-15)</title>', '(design preview, App-16)</title>')
R('Design preview · Core screens, round App-15', 'Design preview · Core screens, round App-16')
R('<a href="app14.html">App-14</a> ·', '<a href="app15.html">App-15</a> · <a href="app14.html">App-14</a> ·')
R('<div class="segl">Canvas texture (Night)</div>', '<div class="segl">Reference pass (App-16)</div><div class="sw"><button data-x16="on">On</button><button data-x16="off">Off (App-15)</button></div>\n  <div class="segl">Canvas texture (Night)</div>')
R("spk: q.get('spk') || 'on' }", "spk: q.get('spk') || 'on', x16: q.get('x16') || 'on' }")
R("H.toggle('x14', P.p14 === 'on');", "H.toggle('x14', P.p14 === 'on'); H.toggle('x16', P.x16 === 'on');")
R("document.querySelectorAll('[data-spk]').forEach(b => b.classList.toggle('on', b.dataset.spk === P.spk));", "document.querySelectorAll('[data-spk]').forEach(b => b.classList.toggle('on', b.dataset.spk === P.spk)); document.querySelectorAll('[data-x16]').forEach(b => b.classList.toggle('on', b.dataset.x16 === P.x16));")
R("document.querySelectorAll('[data-spk]').forEach(b => b.onclick = () => { P.spk = b.dataset.spk; render(false); });", "document.querySelectorAll('[data-spk]').forEach(b => b.onclick = () => { P.spk = b.dataset.spk; render(false); }); document.querySelectorAll('[data-x16]').forEach(b => b.onclick = () => { P.x16 = b.dataset.x16; render(false); });")
X = "P.x16 === 'on'"
# icons
R("  help:    [", """  leaf:    [`<path d="M5.5 18.5C5.5 10 11 5 19 5c0 8.5-5 13.5-13.5 13.5z" ${DUO}/><path d="M5.5 18.5 13 11"/>`, 2],
  torch:   [`<path d="M8 3.5h8l-1 5H9z" ${DUO}/><path d="M9 8.5h6v11a1.5 1.5 0 0 1-1.5 1.5h-3A1.5 1.5 0 0 1 9 19.5z"/><path d="M12 12.5v2.5"/>`, 2],
  camera:  [`<rect x="3.5" y="7" width="17" height="12.5" rx="3.5" ${DUO}/><path d="M8.5 7l1.3-2.5h4.4L15.5 7"/><circle cx="12" cy="13.2" r="3.2"/>`, 2],
  lock:    [`<rect x="5" y="10.5" width="14" height="10" rx="3" ${DUO}/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/>`, 2],
  help:    [""")
R("const STOCK = { pin:", "const STOCK = { leaf: ['<path d=\"M5.5 18.5C5.5 10 11 5 19 5c0 8.5-5 13.5-13.5 13.5z\"/>', 2], torch: ['<path d=\"M9 8.5h6v11H9z\"/>', 2], camera: ['<rect x=\"3.5\" y=\"7\" width=\"17\" height=\"12.5\" rx=\"3.5\"/>', 2], lock: ['<rect x=\"5\" y=\"10.5\" width=\"14\" height=\"10\" rx=\"3\"/>', 2], pin:")
# 1 + 2: Apple Pay-style pay sheet and Resy-style date picker
R("function dateSheet() {", "function dateSheet15() {"); R("function paySheet() {", "function paySheet15() {")
R("function proofSheet() {", r"""const DAYS = [{ w: 'Thu', d: 10, slot: '9 AM – 12 PM' }, { w: 'Fri', d: 11, slot: '1 PM – 4 PM' }, { w: 'Sat', d: 12, slot: null }, { w: 'Sun', d: 13, slot: '10 AM – 1 PM' }];
function dateSheet() {
  if (P.x16 !== 'on') return dateSheet15();
  let pick = null;
  openSheet(`<div class="bsh">When should they come?</div><p class="body" style="margin-top:6px">Business 236405 is free on these days in December.</p>
    <div class="days" id="days">${DAYS.map((x, i) => `<div class="day${x.slot ? '' : ' na'}" data-i="${i}" role="button" tabindex="${x.slot ? 0 : -1}" aria-disabled="${!x.slot}"><span>${x.w}</span><b>${x.d}</b><i></i></div>`).join('')}</div>
    <div class="slots" id="slots"><p class="body">Pick a day to see the arrival window.</p></div>
    <div class="cta" id="cta"><div class="pill" id="toPay" role="button" tabindex="0">Continue</div></div>`);
  $('days').onclick = e => { const o = e.target.closest('.day'); if (!o || o.classList.contains('na')) return; const x = DAYS[+o.dataset.i]; pick = x;
    [...$('days').children].forEach(n => n.classList.toggle('on', n === o));
    $('slots').innerHTML = `<div class="slotlab">Arrival window</div><div class="slot on">${ic('check', 16)}${x.slot}</div>`; $('slots').firstElementChild.animate([{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }], { duration: 300, easing: 'cubic-bezier(0.2,0,0,1)' });
    S.date = `Dec ${x.d}`; S.slot = x.slot; $('cta').classList.add('show'); };
  $('toPay').onclick = () => { if (!pick) return; closeSheet(); setTimeout(paySheet, 360); };
}
function paySheet() {
  if (P.x16 !== 'on') return paySheet15();
  const day = (DAYS.find(x => `Dec ${x.d}` === S.date) || DAYS[1]);
  openSheet(`<div class="merch"><span class="mtile">${ic('leaf', 24)}</span><span><b>Example Yard Co.</b><small>${day.w}, ${esc(S.date)} · ${esc(S.slot)}</small></span></div>
    <div class="pay ap"><div class="pr"><span>Business price</span><span>$120.00</span></div>
      <div class="pr"><span>Platform fee · first job free</span><span><span class="strk">$9.00</span> $0.00</span></div>
      <div class="pr"><span>Tax</span><span>$12.12</span></div>
      <div class="pr aptot"><span>Total</span><span>$132.12</span></div></div>
    <div class="pill" id="pay" role="button" tabindex="0" style="margin-top:18px">Pay $132.12</div>
    <p class="hold">${ic('lock', 16)}HustleXP holds your payment until you confirm the work.</p>`, true);
  $('pay').onclick = processPay;
}
function proofSheet() {""")
# 3: request with a hero photo; Delete moves to More, with a confirmation
RIN('request', """    <div class="lt">${ready ? 'Your quote is ready' : 'Waiting for quotes'}</div><div class="meta">Rake and bag the leaves · Requested Nov 30</div>
    <div class="track"><div class="bar"><div class="fill" id="fill"></div><div class="dots"><i class="on"></i><i class="cur"></i><i></i><i></i></div></div>
      <div class="lab"><span class="on">Requested</span><span class="on cur">Quotes</span><span>Booked</span><span>Done</span></div></div>
    <div class="lcard" id="live\"""", """    ${P.x16 === 'on' ? `<div class="hero" style="margin-top:-${insetTop + 64}px;height:${insetTop + 290}px"><img src="${IMG.req}" alt="Your photo of the backyard"><span class="hcap">Your photo · 2</span></div><div class="htitle">` : ''}<div class="lt">${ready ? 'Your quote is ready' : 'Waiting for quotes'}</div><div class="meta">Rake and bag the leaves · Requested Nov 30</div>${P.x16 === 'on' ? '</div>' : ''}
    <div class="track"><div class="bar"><div class="fill" id="fill"></div><div class="dots"><i class="on"></i><i class="cur"></i><i></i><i></i></div></div>
      <div class="lab"><span class="on">Requested</span><span class="on cur">Quotes</span><span>Booked</span><span>Done</span></div></div>
    <div class="lcard" id="live\"""")
RIN('request', """<div class="row link red"><span class="k" style="color:inherit">Delete request</span><span class="v"></span></div></div></div>
  </div></div>${ready ? `<div class="dock\"""", """${P.x16 === 'on' ? '' : '<div class="row link red"><span class="k" style="color:inherit">Delete request</span><span class="v"></span></div>'}</div></div>
  </div></div>${ready ? `<div class="dock\"""")
R("document.querySelectorAll('#bs .menu .row').forEach(r => r.onclick = () => { closeSheet(); toast(r.textContent.trim() + ' would open here.'); });",
  "document.querySelectorAll('#bs .menu .row').forEach(r => r.onclick = () => { const t = r.textContent.trim(); closeSheet(); if (t === 'Delete request' && P.x16 === 'on') return setTimeout(confirmDelete, 380); toast(t + ' would open here.'); });")
R("function moreMenu() {", r"""function confirmDelete() {
  openSheet(`<div class="bsh">Delete this request?</div><p class="body" style="margin-top:8px">Businesses will stop seeing it, and any quotes on it will be withdrawn. This can’t be undone.</p>
    <div class="pill danger" id="del" role="button" tabindex="0" style="margin-top:20px">Delete request</div><div class="row btn link" id="keep" style="margin-top:6px;color:var(--ink)">Keep request</div>`);
  $('del').onclick = () => { closeSheet(); toast('Demo: the request would be deleted.'); }; $('keep').onclick = closeSheet;
}
function moreMenu() {""")
# 4: business identity — tile + badges (Thumbtack)
R("""    <div class="av">B${VB_()}</div><div class="who">${name}</div>${trust}""",
  """    ${P.x16 === 'on' ? `<div class="btile">${ic('leaf', 30)}${VB_()}</div><div class="who">${name}<small>Yard cleanup · Redmond area</small></div>
    <div class="badges"><span>${ic('check', 14)}ID verified</span><span>${ic('check', 14)}Licensed</span><span>${ic('check', 14)}Insured</span></div>
    ${disc('prop-about', `<span class="tlink">About this business</span>`, `<div class="pnote">On HustleXP since Oct 2026 · ID verified Nov 2026 · WA business licence on file.${paid ? '' : ' The legal name is shown before you pay.'} Every quote is reviewed by HustleXP.</div>`, 'center textlink')}` : `<div class="av">B${VB_()}</div><div class="who">${name}</div>${trust}`}""")
R("""<div class="person"><div class="av">E${VB_()}</div>""", """<div class="person">${P.x16 === 'on' ? `<div class="btile sm">${ic('leaf', 22)}${VB_()}</div>` : `<div class="av">E${VB_()}</div>`}""", 2)
# 5: a map with streets, blocks and buildings (Apple Maps dark)
R("function mapSVG() {", r"""function mapSVG() { return P.x16 === 'on' ? mapSVG16() : mapSVG15(); }
function mapSVG16() {
  const lt = P.c === 'light', C = lt ? { bg: '#EEEBF4', blk: '#E6E2EE', bt: '#F7F5FB', bs: '#D9D4E4', rd: '#FFFFFF', rc: '#DCD7E6', pk: '#DDE9DC', wt: '#D6DFF0', lab: '#8E89A0', rt: '#7B1AFB' }
    : { bg: '#0C0A14', blk: '#121020', bt: '#2A2540', bs: '#191528', rd: '#262138', rc: '#0A0912', pk: '#12182A', wt: '#0E1024', lab: '#77708F', rt: '#B69CFF' };
  const rnd = (a => () => (a = (a * 9301 + 49297) % 233280) / 233280)(11);
  const XS = [-40, 70, 170, 280, 400], YS = [-40, 60, 160, 262, 360, 470];
  let blocks = '', bld = '';
  for (let i = 0; i < XS.length - 1; i++) for (let j = 0; j < YS.length - 1; j++) {
    const x0 = XS[i] + 9, x1 = XS[i + 1] - 9, y0 = YS[j] + 9, y1 = YS[j + 1] - 9;
    if (i === 3 && j === 1) { blocks += `<rect x="${x0}" y="${y0}" width="${x1 - x0}" height="${y1 - y0}" rx="10" fill="${C.pk}"/>`; for (let t = 0; t < 14; t++) bld += `<circle cx="${x0 + 8 + rnd() * (x1 - x0 - 16)}" cy="${y0 + 8 + rnd() * (y1 - y0 - 16)}" r="${3 + rnd() * 3}" fill="${lt ? '#C9DCC6' : '#1A2236'}"/>`; continue; }
    blocks += `<rect x="${x0}" y="${y0}" width="${x1 - x0}" height="${y1 - y0}" rx="6" fill="${C.blk}"/>`;
    for (let yy = y0 + 6; yy < y1 - 16; yy += 22) for (let xx = x0 + 6; xx < x1 - 16; xx += 26) {
      if (rnd() < 0.18) continue; const w = 12 + rnd() * 8, h = 10 + rnd() * 6, hgt = 3 + rnd() * 4;
      bld += `<rect x="${xx}" y="${yy}" width="${w}" height="${h}" rx="2" fill="${C.bs}"/><rect x="${xx - 1}" y="${yy - hgt}" width="${w}" height="${h}" rx="2" fill="${C.bt}"/>`;
    }
  }
  let roads = ''; XS.forEach(x => roads += `<rect x="${x - 8}" y="-60" width="16" height="600" fill="${C.rd}"/>`); YS.forEach(y => roads += `<rect x="-60" y="${y - 8}" width="520" height="16" fill="${C.rd}"/>`);
  return `<svg viewBox="0 0 393 480" preserveAspectRatio="xMidYMid slice"><rect width="393" height="480" fill="${C.bg}"/>
    <g transform="rotate(-9 196 248)">${roads}${blocks}<path d="M300 390 q60 -20 120 10 l0 140 -160 0z" fill="${C.wt}"/>${bld}
      <rect x="181" y="248" width="22" height="16" rx="3" fill="none" stroke="${C.rt}" stroke-width="1.6" opacity=".9"/>
      <text x="175" y="132" font-size="9" font-family="Manrope, sans-serif" font-weight="600" fill="${C.lab}" transform="rotate(90 175 132)">Example Ave NE</text>
      <text x="96" y="357" font-size="9" font-family="Manrope, sans-serif" font-weight="600" fill="${C.lab}">NE 84th St</text>
      <path class="route" d="M70 520 L70 360 L170 360 L170 256 L180 256" stroke="${C.rt}" stroke-opacity=".5" stroke-width="4" stroke-dasharray="2 9" stroke-linecap="round" fill="none"/>
      <path class="trail" d="M70 520 L70 360 L170 360 L170 256 L180 256" fill="none" stroke-linecap="round"/><circle id="mend" cx="192" cy="256" r="2" fill="none"/></g></svg>`;
}
function mapSVG15() {""")
# lock screen buttons get their icons
R('<div class="lbtn l"></div><div class="lbtn r"></div></div>`;', '<div class="lbtn l">${ic(\'torch\', 22)}</div><div class="lbtn r">${ic(\'camera\', 22)}</div></div>`;')
R("@media (prefers-reduced-motion", r"""/* ===== App-16: reference pass ===== */
.lbtn { display: flex; align-items: center; justify-content: center; color: #FFFFFF; }
/* pay sheet — Apple Pay */
.merch { display: flex; align-items: center; gap: 12px; padding-right: 50px; } .merch b { display: block; font-size: 19px; font-weight: 700; letter-spacing: -0.01em; } .merch small { font-size: 15px; color: #5C5C63; font-weight: 500; }
.mtile { width: 48px; height: 48px; border-radius: 14px; flex: none; display: flex; align-items: center; justify-content: center; background: #F1EEF8; color: #5B21B6; }
.pay.ap { margin-top: 18px; border-top: 0.5px solid rgba(0,0,0,0.1); padding-top: 6px; } #bs.white .pay.ap .pr > span:first-child { color: #5C5C63; } #bs.white .pay.ap .pr > span:last-child { color: #0B0C0E; }
.aptot { margin-top: 8px; padding-top: 14px; border-top: 0.5px solid rgba(0,0,0,0.14); font-size: 24px !important; } #bs.white .aptot > span:first-child { color: #0B0C0E !important; font-weight: 700; } .aptot > span:last-child { font-weight: 800 !important; letter-spacing: -0.02em; }
.hold { display: flex; align-items: center; justify-content: center; gap: 6px; margin-top: 12px; font-size: 15px; color: #5C5C63; font-weight: 500; text-align: center; } .hold svg { color: #5B21B6; flex: none; }
/* date picker — Resy */
.days { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-top: 18px; }
.day { min-height: 82px; border-radius: 18px; background: rgba(255,255,255,0.06); box-shadow: inset 0 0 0 0.5px rgba(255,255,255,0.08); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; cursor: pointer; position: relative; transition: transform 200ms cubic-bezier(0.34,1.56,0.64,1), background 200ms; }
.day span { font-size: 15px; font-weight: 600; color: var(--mut); } .day b { font-size: 26px; font-weight: 700; letter-spacing: -0.02em; } .day i { width: 5px; height: 5px; border-radius: 3px; background: var(--lav); margin-top: 4px; }
.day.na { opacity: 0.35; cursor: default; } .day.na i { background: transparent; } .day:not(.na):active { transform: scale(0.95); }
.day.on { background: #F5F5F7; color: #0B0C0E; box-shadow: 0 10px 24px -12px rgba(0,0,0,0.6); } .day.on span { color: #5C5C63; } .day.on i { background: #6D28D9; }
.slots { margin-top: 18px; min-height: 76px; } .slotlab { font-size: 15px; font-weight: 600; color: var(--mut); margin-bottom: 8px; }
.slot { display: inline-flex; align-items: center; gap: 8px; min-height: 48px; padding: 0 18px; border-radius: 24px; font-size: 17px; font-weight: 600; background: rgba(182,156,255,0.14); box-shadow: inset 0 0 0 1.5px var(--lav); } .slot svg { color: var(--lav); }
.cta { max-height: 0; opacity: 0; overflow: hidden; transition: max-height 380ms cubic-bezier(0.2,0,0,1), opacity 300ms; } .cta.show { max-height: 90px; opacity: 1; } .cta .pill { margin-top: 14px; }
/* request hero — Wallet order */
.hero { position: relative; margin-left: -20px; margin-right: -20px; overflow: hidden; } .hero img { width: 100%; height: 100%; object-fit: cover; display: block; }
.hero::after { content: ''; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(19,17,26,0.55) 0%, rgba(19,17,26,0) 30%, rgba(19,17,26,0) 50%, rgba(19,17,26,0.85) 82%, #13111A 100%); }
html.light .hero::after { background: linear-gradient(180deg, rgba(255,255,255,0.4) 0%, rgba(255,255,255,0) 30%, rgba(255,255,255,0) 50%, rgba(255,255,255,0.88) 82%, #FFFFFF 100%); }
.hcap { position: absolute; right: 16px; bottom: 96px; z-index: 1; padding: 6px 12px; border-radius: 14px; background: rgba(11,12,14,0.55); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); color: #F5F5F7; font-size: 15px; font-weight: 600; }
.htitle { position: relative; z-index: 1; margin-top: -70px; } .htitle .lt { text-shadow: 0 2px 20px rgba(0,0,0,0.35); }
.pill.danger { background: #E5484D; color: #FFFFFF; }
/* business identity — Thumbtack */
.btile { position: relative; width: 76px; height: 76px; margin: 0 auto; border-radius: 22px; display: flex; align-items: center; justify-content: center; color: #E6DDFF;
  background: linear-gradient(160deg, #2E2846, #1C1829); box-shadow: inset 0 0 0 0.5px rgba(255,255,255,0.12), inset 0 1px 0 rgba(255,255,255,0.14), 0 14px 30px -14px rgba(0,0,0,0.8); }
.btile .vb { position: absolute; right: -6px; bottom: -6px; width: 26px; height: 26px; border-radius: 13px; display: flex; align-items: center; justify-content: center; background: var(--lav, #B69CFF); color: #07060B; box-shadow: 0 0 0 3px var(--base); } .btile.sm { width: 52px; height: 52px; border-radius: 16px; margin: 0; flex: none; } .btile.sm .vb { width: 20px; height: 20px; border-radius: 10px; right: -4px; bottom: -4px; } .btile.sm .vb svg { width: 12px; height: 12px; }
html.light .btile { background: linear-gradient(160deg, #F1EEF8, #E6E1F2); color: #5B21B6; box-shadow: inset 0 0 0 0.5px rgba(0,0,0,0.06); }
.badges { display: flex; justify-content: center; flex-wrap: wrap; gap: 8px; margin-top: 12px; } .badges span { display: inline-flex; align-items: center; gap: 5px; min-height: 32px; padding: 0 12px; border-radius: 16px; background: rgba(182,156,255,0.12); font-size: 15px; font-weight: 600; } .badges svg { color: var(--lav); }
html.light .badges span { background: rgba(123,26,251,0.08); } html.light .badges svg { color: #6D28D9; }
.disc.textlink.center .dh { justify-content: center; padding-left: 0; }
@media (prefers-reduced-motion""")
pathlib.Path('app16.src.html').write_text(s); print('ok')
