import pathlib
s = pathlib.Path('../app16/app16.src.html').read_text()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
def RIN(fn, a, b):
    global s
    i = s.index(f'function {fn}() {{'); j = s.index('\n}\n', i); seg = s[i:j]
    assert seg.count(a) == 1, (fn, seg.count(a), a[:60]); s = s[:i] + seg.replace(a, b) + s[j:]
X = "P.x17 === 'on'"
R('(design preview, App-16)</title>', '(design preview, App-17)</title>')
R('Design preview · Core screens, round App-16', 'Design preview · Core screens, round App-17')
R('<a href="app15.html">App-15</a> ·', '<a href="app16.html">App-16</a> · <a href="app15.html">App-15</a> ·')
R('<div class="segl">Reference pass (App-16)</div>', '<div class="segl">Second reference pass (App-17)</div><div class="sw"><button data-x17="on">On</button><button data-x17="off">Off (App-16)</button></div>\n  <div class="segl">Reference pass (App-16)</div>')
R("x16: q.get('x16') || 'on' }", "x16: q.get('x16') || 'on', x17: q.get('x17') || 'on' }")
R("H.toggle('x16', P.x16 === 'on');", "H.toggle('x16', P.x16 === 'on'); H.toggle('x17', P.x17 === 'on');")
R("document.querySelectorAll('[data-x16]').forEach(b => b.classList.toggle('on', b.dataset.x16 === P.x16));", "document.querySelectorAll('[data-x16]').forEach(b => b.classList.toggle('on', b.dataset.x16 === P.x16)); document.querySelectorAll('[data-x17]').forEach(b => b.classList.toggle('on', b.dataset.x17 === P.x17));")
R("document.querySelectorAll('[data-x16]').forEach(b => b.onclick = () => { P.x16 = b.dataset.x16; render(false); });", "document.querySelectorAll('[data-x16]').forEach(b => b.onclick = () => { P.x16 = b.dataset.x16; render(false); }); document.querySelectorAll('[data-x17]').forEach(b => b.onclick = () => { P.x17 = b.dataset.x17; render(false); });")
# 1. booked confirmation screen after paying (Airbnb)
R("else setTimeout(() => { closeSheet(); S.paid = true; setTimeout(() => render(true), 360); }, reduced ? 900 : 0);",
  "else setTimeout(() => { closeSheet(); S.paid = true; if (P.x17 === 'on') P.s = 'booked'; setTimeout(() => render(true), 360); }, reduced ? 900 : 0);")
R("P.s === 'lock' ? lock() : task(); afterRender();", "P.s === 'lock' ? lock() : P.s === 'booked' ? booked() : task(); afterRender();")
R("const pr = $('primary'); if (pr) pr.onclick = P.s === 'request' ?", "const pr = $('primary'); if (pr) pr.onclick = P.s === 'booked' ? () => go('task') : P.s === 'request' ?")
R("function lock() {", r"""function booked() {
  const day = (DAYS.find(x => `Dec ${x.d}` === S.date) || DAYS[1]), slot = S.slot || day.slot;
  return `<div class="scroll"><div class="pad center" style="padding-top:${insetTop + 56}px;padding-bottom:200px">
    <div class="bk-check">${ic('check', 34)}</div>
    <div class="lt" style="margin-top:22px">You’re booked</div>
    <div class="bk-when">${day.w}, ${esc(S.date || 'Dec 11')} · ${esc(slot)}</div>
    <div class="bk-card"><div class="btile sm">${ic('leaf', 22)}${VB_()}</div><div class="it"><b>Example Yard Co.</b><span>Rake and bag leaves · 123 Example Ave NE</span></div></div>
    <div class="bk-card"><span class="ii">${ic('lock', 20)}</span><div class="it"><b>$132.12 paid</b><span>HustleXP holds it until you confirm the work</span></div></div>
    <div class="group" style="text-align:left"><div class="gh">What happens next</div>
      <div class="steps"><div><i>1</i><span><b>They head over</b>You’ll get a notification when they’re on the way.</span></div>
      <div><i>2</i><span><b>They send proof</b>Photos of the finished work, next to yours.</span></div>
      <div><i>3</i><span><b>You confirm</b>Share your code only if it matches. Then we pay them.</span></div></div></div>
  </div></div>
  <div class="dock" style="padding-bottom:${insetBottom + 12}px"><div class="pill" id="primary" role="button" tabindex="0">View task</div><div class="row btn link" id="bkcal" style="margin-top:4px;color:var(--ink)">Add to calendar</div></div>`;
}
function lock() {""")
R("function afterRender() {", "function afterRender() {\n  const bc = $('bkcal'); if (bc) bc.onclick = () => toast('Add to calendar would open here.');\n  if (P.s === 'booked' && !reduced) { const c = document.querySelector('.bk-check'); if (c) c.animate([{ transform: 'scale(0.4)', opacity: 0 }, { transform: 'scale(1.08)', opacity: 1, offset: 0.7 }, { transform: 'none', opacity: 1 }], { duration: 620, easing: 'cubic-bezier(0.34,1.56,0.64,1)' }); }")
# 2. scheduled: the date once (Uber Reserve)
RIN('task', "S.otw ? ['On the way', 'Example Yard Co. expects to arrive around 1:20 PM.'] : ['Coming Fri, Dec 11', '1–4 PM. Example Yard Co. will let you know when they’re on the way.'];",
  "S.otw ? ['On the way', 'Example Yard Co. expects to arrive around 1:20 PM.'] : P.x17 === 'on' ? ['Fri, Dec 11 · 1–4 PM', 'You’ll get a notification when Example Yard Co. is on the way.'] : ['Coming Fri, Dec 11', '1–4 PM. Example Yard Co. will let you know when they’re on the way.'];")
RIN('task', "const tl = [['Quote accepted', 'Nov 30 · 10:58 AM'], ['Paid $132.12', 'Dec 9 · 4:12 PM'], ['Scheduled for Fri, Dec 11', '1–4 PM']];",
  "const tl = [['Quote accepted', 'Nov 30 · 10:58 AM'], ['Paid $132.12', 'Dec 9 · 4:12 PM'], P.x17 === 'on' ? ['Booked', 'Dec 9 · 4:12 PM'] : ['Scheduled for Fri, Dec 11', '1–4 PM']];")
RIN('task', ": S.otw ? 'On the way · arrives 1:20 PM' : 'Fri, Dec 11 · 1–4 PM';", ": S.otw ? 'On the way · arrives 1:20 PM' : P.x17 === 'on' ? 'Your address' : 'Fri, Dec 11 · 1–4 PM';")
# 3. in review: a calm status card, no fake price, no dead button (Airbnb pending)
RIN('proposal', "${amt}<div class=\"amtlab\">${lab}</div>${chip}${P.p14 === 'on' ? job14 + price14 : job + price}${acts}",
  "${rev && P.x17 === 'on' ? `<div class=\"rvcard\"><div class=\"radar\"><i></i><i></i><i></i><span class=\"ipt\"></span></div><div class=\"it\"><b>HustleXP is checking this quote</b><span>You’ll see the full price, with every fee, as soon as it’s ready. We’ll notify you.</span></div></div>${job14}` : `${amt}<div class=\"amtlab\">${lab}</div>${chip}${P.p14 === 'on' ? job14 + price14 : job + price}`}${acts}")
RIN('proposal', "const dock = rev ? `<div class=\"pill off\"", "const dock = rev && P.x17 === 'on' ? '' : rev ? `<div class=\"pill off\"")
# 4. request: what happens next + a useful tip (Thumbtack)
RIN('request', '<div class="group"><div class="list acts2"><div class="row link"><span class="k" style="color:var(--ink)">Contact support',
  """${P.x17 === 'on' ? `<div class="group"><div class="gh">What happens next</div><div class="steps"><div><i>1</i><span><b>Quotes arrive</b>Each one is checked by HustleXP first.</span></div><div><i>2</i><span><b>You choose</b>Compare price and timing, then pick a day.</span></div><div><i>3</i><span><b>Pay to book</b>HustleXP holds it until you confirm the work.</span></div></div></div>
    <div class="tip" role="button" tabindex="0"><span class="ii">${ic('camera', 20)}</span><div class="it"><b>Add a photo of the front yard</b><span>More photos help businesses quote accurately.</span></div>${CHEV_()}</div>` : ''}<div class="group"><div class="list acts2"><div class="row link"><span class="k" style="color:var(--ink)">Contact support""")
# 5. code sheet: Uber PIN (name, boxes, one short line)
R("""openSheet(`<div class="bsh">Read this code to the business</div><p class="body" style="margin-top:8px">Sharing it confirms the job and releases your payment.</p><div class="code mono" id="code">482 913</div><div class="wait" id="wait"><span class="spin"></span>Waiting for Business 236405 to enter it…</div>`);""",
  """openSheet(P.x17 === 'on' ? `<div class="bsh">Your code</div><p class="body" style="margin-top:8px">Share it with Example Yard Co. only if the work matches. It releases your payment.</p><div class="code pinbox" id="code">${'482913'.split('').map(d => `<span>${d}</span>`).join('')}</div><div class="wait" id="wait"><span class="spin"></span>Waiting for Example Yard Co.</div>`
    : `<div class="bsh">Read this code to the business</div><p class="body" style="margin-top:8px">Sharing it confirms the job and releases your payment.</p><div class="code mono" id="code">482 913</div><div class="wait" id="wait"><span class="spin"></span>Waiting for Business 236405 to enter it…</div>`);""")
# 6. quieter, less regular map (Uber dark)
R("function mapSVG() { return P.x16 === 'on' ? mapSVG16() : mapSVG15(); }", "function mapSVG() { return P.x16 === 'on' ? mapSVG16() : mapSVG15(); }")
R("function mapSVG16() {\n  const lt = P.c === 'light', C = lt ?", "function mapSVG16() {\n  const q = P.x17 === 'on', lt = P.c === 'light', C = lt ?")
R(": { bg: '#0C0A14', blk: '#121020', bt: '#2A2540', bs: '#191528', rd: '#262138', rc: '#0A0912', pk: '#12182A', wt: '#0E1024', lab: '#77708F', rt: '#B69CFF' };",
  ": q ? { bg: '#0B0912', blk: '#100E18', bt: '#1D1A28', bs: '#14121D', rd: '#1F1C2B', rc: '#0A0912', pk: '#101626', wt: '#0C0E1E', lab: '#5F5A72', rt: '#B69CFF' } : { bg: '#0C0A14', blk: '#121020', bt: '#2A2540', bs: '#191528', rd: '#262138', rc: '#0A0912', pk: '#12182A', wt: '#0E1024', lab: '#77708F', rt: '#B69CFF' };")
R("const XS = [-40, 70, 170, 280, 400], YS = [-40, 60, 160, 262, 360, 470];", "const XS = q ? [-40, 58, 170, 262, 400] : [-40, 70, 170, 280, 400], YS = q ? [-40, 44, 168, 262, 348, 470] : [-40, 60, 160, 262, 360, 470], RW = q ? 6 : 8;")
R("if (rnd() < 0.18) continue;", "if (rnd() < (q ? 0.34 : 0.18)) continue;")
R("XS.forEach(x => roads += `<rect x=\"${x - 8}\" y=\"-60\" width=\"16\" height=\"600\" fill=\"${C.rd}\"/>`); YS.forEach(y => roads += `<rect x=\"-60\" y=\"${y - 8}\" width=\"520\" height=\"16\" fill=\"${C.rd}\"/>`);",
  "XS.forEach(x => roads += `<rect x=\"${x - RW}\" y=\"-60\" width=\"${RW * 2}\" height=\"600\" fill=\"${C.rd}\"/>`); YS.forEach(y => roads += `<rect x=\"-60\" y=\"${y - RW}\" width=\"520\" height=\"${RW * 2}\" fill=\"${C.rd}\"/>`);")
R("""<text x="175" y="132" font-size="9" font-family="Manrope, sans-serif" font-weight="600" fill="${C.lab}" transform="rotate(90 175 132)">Example Ave NE</text>
      <text x="96" y="357" font-size="9" font-family="Manrope, sans-serif" font-weight="600" fill="${C.lab}">NE 84th St</text>""",
  """${q ? `<text x="176" y="120" font-size="8" font-family="Manrope, sans-serif" font-weight="600" fill="${C.lab}" transform="rotate(90 176 120)">Example Ave NE</text>` : `<text x="175" y="132" font-size="9" font-family="Manrope, sans-serif" font-weight="600" fill="${C.lab}" transform="rotate(90 175 132)">Example Ave NE</text>
      <text x="96" y="357" font-size="9" font-family="Manrope, sans-serif" font-weight="600" fill="${C.lab}">NE 84th St</text>`}""")
R("""<path class="route" d="M70 520 L70 360 L170 360 L170 256 L180 256\"""", """<path class="route" d="${q ? 'M58 520 L58 348 L170 348 L170 256 L180 256' : 'M70 520 L70 360 L170 360 L170 256 L180 256'}\"""")
R("""<path class="trail" d="M70 520 L70 360 L170 360 L170 256 L180 256\"""", """<path class="trail" d="${q ? 'M58 520 L58 348 L170 348 L170 256 L180 256' : 'M70 520 L70 360 L170 360 L170 256 L180 256'}\"""")
R("@media (prefers-reduced-motion", r"""/* ===== App-17: second reference pass ===== */
.bk-check { width: 84px; height: 84px; margin: 0 auto; border-radius: 42px; display: flex; align-items: center; justify-content: center; background: #F5F5F7; color: #0B0C0E; box-shadow: 0 0 0 10px rgba(182,156,255,0.10), 0 0 0 22px rgba(182,156,255,0.05), 0 20px 40px -16px rgba(0,0,0,0.7); }
.bk-when { margin-top: 8px; font-size: 19px; font-weight: 600; color: var(--ink); }
.bk-card { display: flex; align-items: center; gap: 14px; text-align: left; margin-top: 14px; padding: 14px 16px; border-radius: 18px; background: var(--raise); box-shadow: inset 0 0 0 0.5px rgba(255,255,255,0.08), inset 0 1px 0 rgba(255,255,255,0.06); } .bk-when + .bk-card { margin-top: 28px; }
.steps { display: flex; flex-direction: column; gap: 14px; margin-top: 4px; } .steps > div { display: flex; gap: 14px; align-items: flex-start; }
.steps i { width: 28px; height: 28px; border-radius: 14px; flex: none; display: flex; align-items: center; justify-content: center; font-style: normal; font-size: 15px; font-weight: 700; background: rgba(182,156,255,0.14); color: var(--lav); }
.steps span { font-size: 15px; line-height: 21px; color: var(--mut); } .steps b { display: block; font-size: 16px; color: var(--ink); font-weight: 600; margin-bottom: 1px; }
.tip { display: flex; align-items: center; gap: 14px; margin-top: 22px; padding: 14px 16px; border-radius: 18px; background: rgba(182,156,255,0.08); box-shadow: inset 0 0 0 0.5px rgba(182,156,255,0.25); cursor: pointer; } .tip .ii { background: rgba(182,156,255,0.16); color: var(--lav); }
.rvcard { display: flex; gap: 14px; align-items: center; text-align: left; margin-top: 26px; padding: 18px; border-radius: 20px; background: var(--raise); box-shadow: inset 0 0 0 0.5px rgba(255,255,255,0.08), inset 0 1px 0 rgba(255,255,255,0.06); } .rvcard b { font-size: 17px; } .rvcard span { line-height: 21px; }
.pinbox { display: flex; justify-content: center; gap: 8px; letter-spacing: 0 !important; margin: 22px 0 12px; } .pinbox span { width: 44px; height: 58px; border-radius: 14px; display: flex; align-items: center; justify-content: center; font-size: 30px; font-weight: 700; background: rgba(255,255,255,0.08); box-shadow: inset 0 0 0 0.5px rgba(255,255,255,0.12); }
.pinbox span:nth-child(3) { margin-right: 10px; }
html.light .bk-card, html.light .rvcard { box-shadow: inset 0 0 0 0.5px rgba(0,0,0,0.06); } html.light .steps i { background: rgba(123,26,251,0.1); color: #6D28D9; } html.light .tip { background: rgba(123,26,251,0.06); } html.light .pinbox span { background: rgba(0,0,0,0.05); }
@media (prefers-reduced-motion""")
pathlib.Path('app17.src.html').write_text(s); print('ok')
