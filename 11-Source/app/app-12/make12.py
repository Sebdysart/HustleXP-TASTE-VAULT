import pathlib
s = pathlib.Path('../app11/app11.src.html').read_text()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
def F(name, body):
    global s
    a = s.index(f'function {name}() {{'); b = s.index('\n}\n', a) + 3; s = s[:a] + body.strip('\n') + '\n' + s[b:]
R('(design preview, App-11)</title>', '(design preview, App-12)</title>')
R('Design preview · Core screens, round App-11', 'Design preview · Core screens, round App-12')
R('<a href="app10.html">App-10</a> ·', '<a href="app11.html">App-11</a> · <a href="app10.html">App-10</a> ·')
R('<div class="segl">App-11 additions</div>', '<div class="segl">Quote state (Proposal)</div><div class="sw"><button data-q="ready">Ready</button><button data-q="review">In review</button><button data-q="withdrawn">Withdrawn</button><button data-q="refunded">Refunded</button></div>\n  <div style="margin-top:8px;font-weight:500">Request: tap the live card for the next update. Business facts are placeholders until the data exists.</div>\n  <div class="segl">App-11 additions</div>')
R("x: q.get('x') || 'on' }, LA = { i: 0 }", "x: q.get('x') || 'on', q: q.get('q') || 'ready' }, LA = { i: 0 }, REQ = { i: 0 }")
R("document.querySelectorAll('[data-x]').forEach(b => b.classList.toggle('on', b.dataset.x === P.x));", "document.querySelectorAll('[data-x]').forEach(b => b.classList.toggle('on', b.dataset.x === P.x)); document.querySelectorAll('[data-q]').forEach(b => b.classList.toggle('on', b.dataset.q === P.q));")
R("document.querySelectorAll('[data-x]').forEach(b => b.onclick = () => { P.x = b.dataset.x; render(false); });", "document.querySelectorAll('[data-x]').forEach(b => b.onclick = () => { P.x = b.dataset.x; render(false); }); document.querySelectorAll('[data-q]').forEach(b => b.onclick = () => { P.q = b.dataset.q; P.s = 'proposal'; render(true); });")
R("Object.assign(S, { paid: false, proof: false, done: false, date: null, slot: null });", "Object.assign(S, { paid: false, proof: false, otw: false, done: false, date: null, slot: null }); REQ.i = 0; P.q = 'ready';")

F('request', r"""
const REQF = [['Sent to eligible businesses near you', 'Nov 30 · 9:02 AM'], ['Quote received · HustleXP is checking it', 'Nov 30 · 10:41 AM'], ['Quote ready · Business 236405', 'Nov 30 · 10:58 AM']];
function request() {
  const u = REQ.i, ready = u === 2, feed = REQF.slice(0, u + 1).reverse();
  return `<div class="nav" style="top:${insetTop}px">${BACK_()}${MORE_()}</div>
  <div class="scroll"><div class="pad" style="padding-top:${insetTop + 64}px;padding-bottom:${ready ? 140 : 60}px">
    <div class="lt">${ready ? 'Your quote is ready' : 'Waiting for quotes'}</div><div class="meta">Rake and bag the leaves · Requested Nov 30</div>
    <div class="track"><div class="bar"><div class="fill" id="fill"></div><div class="dots"><i class="on"></i><i class="cur"></i><i></i><i></i></div></div>
      <div class="lab"><span class="on">Requested</span><span class="on cur">Quotes</span><span>Booked</span><span>Done</span></div></div>
    <div class="lcard" id="live" role="button" tabindex="0" aria-label="Live updates. Tap for the next update.">
      <div class="radar${ready ? ' done' : ''}"><i></i><i></i><i></i><span class="ipt"></span></div>
      <div class="lfeed">${feed.map((f, k) => `<div class="lf${k === 0 ? ' now' : ''}"><b>${f[0]}</b><span class="mono">${f[1]}</span></div>`).join('')}</div></div>
    <p class="body" style="margin-top:16px">HustleXP checks each quote before you see it. Nothing is booked until you choose and pay.</p>
    <div class="photo"><img src="${IMG.req}" alt="Your photo of the backyard"><span class="cap">Your photos</span><span class="cnt">2</span></div>
    <div class="group"><div class="gh">Details</div><div class="list">
      <div class="row"><span class="k">When</span><span class="v">Flexible<small>Within 2 weeks</small></span></div>
      <div class="row"><span class="k">Where</span><span class="v">123 Example Ave NE<small>Redmond · address confirmed</small></span></div>
      <div class="row link"><span class="k">Work</span><span class="v">3 activities</span>${CHEV_()}</div>
      <div class="row link"><span class="k">Photos</span><span class="v">2 added</span>${CHEV_()}</div></div></div>
    <div class="group"><div class="list acts2"><div class="row link"><span class="k" style="color:var(--ink)">Share request</span><span class="v"></span>${CHEV_()}</div><div class="row link"><span class="k" style="color:var(--ink)">Contact support</span><span class="v"></span>${CHEV_()}</div><div class="row link red"><span class="k" style="color:inherit">Delete request</span><span class="v"></span></div></div></div>
  </div></div>${ready ? `<div class="dock" style="padding-bottom:${insetBottom + 12}px"><div class="pill" id="primary" role="button" tabindex="0">See your quote</div></div>` : ''}`;
}
""")

F('proposal', r"""
function proposal() {
  const q = P.q, rev = q === 'review', wd = q === 'withdrawn', rf = q === 'refunded', paid = S.paid || rf;
  const name = paid ? 'Example Yard Co.' : 'Business 236405', when = `${esc(S.date || 'Dec 11')}, ${esc(S.slot || '1 PM – 4 PM')}`;
  const chip = rf ? `<div class="chip state">${ic('check', 16)}Refunded · Sat, Dec 12</div>` : wd ? `<div class="chip state">${ic('decline', 16)}Withdrawn by the business · Dec 11</div>`
    : rev ? `<div class="chip state"><span class="ipt sm"></span>HustleXP is checking this quote</div>` : paid ? `<div class="chip ok">${ic('check', 16)}Paid · ${when}</div>` : `<div class="chip"><span class="mono">Valid until Sat, Dec 12 · 5:00 PM</span></div>`;
  const amt = rev ? `<div class="amt skel"><span></span></div>` : `<div class="amt${wd || rf ? ' void' : ''}" id="amt"><sup>$</sup>132<span class="c">.12</span></div>`;
  const lab = rev ? 'The price appears after review' : rf ? 'Refunded to your card' : wd ? 'This quote is no longer available' : 'Total, including tax';
  const acts = `<div class="acts"><div><span class="ic">${ic('msg')}</span>Message</div>${wd || rf ? '' : paid ? `<div><span class="ic">${ic('cal')}</span>Calendar</div>` : `<div><span class="ic">${ic('decline')}</span>Decline</div>`}<div><span class="ic">${ic('help')}</span>Help</div></div>`;
  const pass = `<div class="group" style="text-align:left"><div class="gh">Who’s coming</div><div class="pass">
      <div class="ptop"><div class="logo">B</div><div><b>${name}</b><small>Yard cleanup · Redmond area</small></div></div>
      <div class="facts"><span>${ic('check', 16)}ID verified · Nov 2026</span><span>${ic('check', 16)}WA business licence on file</span><span>${ic('check', 16)}Insured</span><span>${ic('cal', 16)}On HustleXP since Oct 2026</span></div>
      ${paid ? '' : '<div class="pnote">The legal name is shown before you pay.</div>'}</div></div>`;
  const price = rev ? `<div class="group" style="text-align:left"><div class="gh">A clear price</div><p class="body">HustleXP checks each quote before you see it. You’ll get a notification when it’s ready.</p></div>`
    : `<div class="group${wd ? ' dim' : ''}" style="text-align:left"><div class="gh">A clear price</div><div class="list">
      <div class="row"><span class="k">Business price</span><span class="v">$120.00</span></div>
      <div class="row"><span class="k">HustleXP platform fee</span><span class="v"><span class="strk">$9.00</span><span class="zero">$0.00</span><small>First job</small></span></div>
      <div class="row"><span class="k">Tax</span><span class="v">$12.12</span></div>
      ${rf ? `<div class="row tot"><span class="k" style="color:var(--ink);font-weight:600">Refunded</span><span class="v" style="font-weight:700">−$132.12<small>To your card · Sat, Dec 12</small></span></div>` : ''}</div>
      ${rf ? '<p class="body" style="margin-top:12px">Your bank decides when the refund shows on your statement.</p>' : ''}</div>`;
  const deal = rev ? '' : `<div class="group${wd ? ' dim' : ''}" style="text-align:left"><div class="gh">Proposal</div><div class="list">
      <div class="row"><span class="k">Window</span><span class="v">Thu, Dec 10 – Sun, Dec 13</span></div>
      <div class="row"><span class="k">Work</span><span class="v">Rake and bag leaves<small>Backyard · bags left at the curb</small></span></div>
      <div class="row link"><span class="k">Reviewed</span><span class="v">By HustleXP</span>${CHEV_()}</div></div></div>`;
  const dock = rev ? `<div class="pill off" aria-disabled="true">Choose a date</div><p class="dockhint">Available after HustleXP’s review</p>`
    : wd ? '<div class="pill" id="primary" role="button" tabindex="0">See other quotes</div>' : rf ? '<div class="pill" id="primary" role="button" tabindex="0">Back to requests</div>'
    : `<div class="pill" id="primary" role="button" tabindex="0">${paid ? 'View task' : 'Choose a date'}</div>`;
  return `<div class="nav" style="top:${insetTop}px">${BACK_()}${MORE_()}</div>
  <div class="scroll"><div class="pad center" style="padding-top:${insetTop + 74}px;padding-bottom:${rev ? 220 : 200}px">
    <div class="av">B${VB_()}</div><div class="who">${name}<small>Yard cleanup</small></div>
    ${amt}<div class="amtlab">${lab}</div>${chip}${acts}${pass}${price}${deal}
  </div></div>
  <div class="dock" style="padding-bottom:${insetBottom + 12}px">${dock}</div>`;
}
""")

F('task', r"""
function task() {
  const st = S.done ? 4 : S.proof ? 2 : 1, segs = ['Paid', S.otw ? 'On the way' : 'Scheduled', 'Proof', 'You confirm', 'Review'];
  const head = S.done ? ['Job complete', 'Thanks for confirming. A short review helps neighbours choose.'] : S.proof ? ['Proof is in. Check it.', 'Share your completion code only if the work matches what you agreed.']
    : S.otw ? ['On the way', 'Example Yard Co. expects to arrive around 1:20 PM.'] : ['Coming Fri, Dec 11', '1–4 PM. Example Yard Co. will let you know when they’re on the way.'];
  const tl = [['Quote accepted', 'Nov 30 · 10:58 AM'], ['Paid $132.12', 'Dec 9 · 4:12 PM'], ['Scheduled for Fri, Dec 11', '1–4 PM']];
  if (S.otw || S.proof || S.done) tl.push(['On the way', S.otw && !S.proof ? 'Arrives around 1:20 PM' : 'Dec 11 · 1:08 PM']);
  if (S.proof || S.done) tl.push(['Proof sent', 'Dec 11 · 2:14 PM']);
  if (S.done) tl.push(['You confirmed the work', 'Dec 11 · 2:17 PM']);
  const chip = S.done ? 'Done · today' : S.proof ? 'Proof sent · 2:14 PM' : S.otw ? 'On the way · arrives 1:20 PM' : 'Fri, Dec 11 · 1–4 PM';
  return `<div class="map${S.otw && !S.proof ? ' otw' : ''}"><div class="m3d">${mapSVG()}</div><div class="fog"></div><div class="pin" style="left:185px;top:${Hd * 0.52 * 0.5 - 11}px"></div>
    <div class="mapchip${S.done ? '' : ' live'}" style="top:${Hd * 0.52 * 0.5 - 62}px">${chip}</div></div>
  <div class="nav" style="top:${insetTop}px">${BACK_()}${MORE_()}</div>
  <div class="ush" id="ush"${Hd < 760 ? ' style="top:40%"' : ''}><div class="scroll">
    <div class="st">${head[0]}</div><p class="body" style="margin-top:8px">${head[1]}</p>
    <div class="seg${S.done ? ' done' : ''}">${segs.map((_, i) => `<i class="${i < st ? 'on' : i === st ? 'cur' : ''}"></i>`).join('')}</div>
    <div class="seglab"><b>${segs[Math.min(st, 4)]}</b><span class="mono">Step ${Math.min(st + 1, 5)} of 5</span></div>
    <div class="person"><div class="av">E${VB_()}</div><div class="nm">Example Yard Co.<small>ID verified · licence on file · insured</small></div><div class="ic" role="button" tabindex="0" aria-label="Message">${ic('msg')}</div></div>
    ${S.proof || S.done ? (P.g === 'on' ? mirror() : `<div class="strip"><img src="${IMG.bag}" alt="Proof photo: bagged leaves"><img src="${IMG.p2}" alt="Proof photo: the backyard"></div>`) : ''}
    <div class="group"><div class="gh">Timeline</div><div class="tl">${tl.map((t, k) => `<div class="ti${k === tl.length - 1 ? ' now' : ''}"><i></i><div><b>${t[0]}</b><span class="mono">${t[1]}</span></div></div>`).join('')}</div></div>
    <div class="group"><div class="list">
      <div class="row"><span class="k">Agreed</span><span class="v">Rake and bag leaves<small>Backyard · bags at the curb</small></span></div>
      <div class="row"><span class="k">Where</span><span class="v">123 Example Ave NE<small>Redmond</small></span></div>
      <div class="row"><span class="k">Paid</span><span class="v">$132.12<small>Dec 9 · first job, no fee</small></span></div></div></div>
    <div class="group" style="margin-top:12px"><div class="list acts2"><div class="row link"><span class="k" style="color:var(--ink)">Get help with this task</span><span class="v"></span>${CHEV_()}</div></div></div>
  </div></div>
  <div class="dock r" style="padding-bottom:${insetBottom + 12}px">${S.done ? '<div class="pill" id="primary">Leave a review</div>' : S.proof ? '<div class="pill" id="primary">Review completion proof</div>' : '<div class="pill" id="primary">Add to calendar</div>'}</div>`;
}
""")
# primary actions: request → proposal; withdrawn/refunded → request; task demo steps scheduled → on the way → proof
R("const pr = $('primary'); if (pr) pr.onclick = P.s === 'proposal' ? (S.paid ? () => go('task') : dateSheet) : S.done ? () => toast('The review form would open here.') : S.proof ? proofSheet : () => { S.proof = true; render(true); toast('Demo: jumped ahead to proof submitted.'); };",
  "const pr = $('primary'); if (pr) pr.onclick = P.s === 'request' ? () => { P.q = 'ready'; go('proposal'); } : P.s === 'proposal' ? (P.q === 'withdrawn' || P.q === 'refunded' ? () => { P.q = 'ready'; go('request'); } : S.paid ? () => go('task') : dateSheet) : S.done ? () => toast('The review form would open here.') : S.proof ? proofSheet : S.otw ? () => { S.proof = true; render(true); toast('Demo: jumped ahead to proof submitted.'); } : () => { S.otw = true; render(true); toast('Demo: jumped ahead to on the way.'); };\n  const lv = $('live'); if (lv) lv.onclick = () => { REQ.i = Math.min(2, REQ.i + 1); render(true); };")
# trail and route only while the business is actually on the way
R('<path d="M60 470 C 120 380, 150 300, 196 248" stroke="${C.rt}"', '<path class="route" d="M60 470 C 120 380, 150 300, 196 248" stroke="${C.rt}"')
R("@media (prefers-reduced-motion", r"""/* ===== App-12: who's coming, live waiting, one price story, timeline, designed states ===== */
.map:not(.otw) .trail, .map:not(.otw) .route { display: none; }
.amtlab { margin-top: 2px; font-size: 15px; font-weight: 500; color: var(--mut); } .amtlab + .chip { margin-top: 14px; }
.amt.void { color: var(--mut); } .amt.void .c { color: #6E6A7A; }
.amt.skel span { display: inline-block; width: 210px; height: 58px; margin: 6px 0; border-radius: 18px; background: linear-gradient(90deg, rgba(255,255,255,0.05), rgba(182,156,255,0.20), rgba(255,255,255,0.05)); background-size: 200% 100%; animation: skel 1.6s linear infinite; }
@keyframes skel { from { background-position: 200% 0; } to { background-position: -200% 0; } }
.chip.state { color: var(--ink); } .ipt.sm { width: 10px; height: 10px; flex: none; }
.pass { background: var(--raise); border-radius: 20px; padding: 16px; box-shadow: inset 0 0 0 0.5px rgba(255,255,255,0.08), inset 0 1px 0 rgba(255,255,255,0.06); }
.ptop { display: flex; gap: 12px; align-items: center; } .ptop b { display: block; font-size: 17px; } .ptop small { font-size: 15px; color: var(--mut); font-weight: 500; }
.logo { width: 48px; height: 48px; border-radius: 14px; flex: none; display: flex; align-items: center; justify-content: center; font-size: 20px; font-weight: 700; background: var(--raise2); box-shadow: inset 0 0 0 0.5px rgba(255,255,255,0.1); }
.facts { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; } .facts span { display: inline-flex; align-items: center; gap: 6px; min-height: 34px; padding: 0 12px; border-radius: 17px; background: rgba(182,156,255,0.10); font-size: 15px; font-weight: 600; } .facts svg { color: var(--lav); }
.pnote { margin-top: 12px; font-size: 15px; color: var(--mut); }
.group.dim { opacity: 0.55; } .row .v small + small, .row .v .zero + small { display: block; }
.pill.off { opacity: 0.42; cursor: default; } .dockhint { text-align: center; margin-top: 8px; font-size: 15px; color: var(--mut); font-weight: 500; }
html.open .list.acts2 { background: transparent; } html.open .list.acts2 .row { padding: 14px 2px; justify-content: space-between; } html.open .list.acts2 .row + .row::before { left: 2px; right: 2px; }
.list.acts2 .row.red .k { color: #FF7A7A; }
.lcard { display: flex; gap: 14px; align-items: flex-start; margin-top: 22px; padding: 16px; border-radius: 20px; background: var(--raise); box-shadow: inset 0 0 0 0.5px rgba(255,255,255,0.08), inset 0 1px 0 rgba(255,255,255,0.06); cursor: pointer; }
.radar { position: relative; width: 52px; height: 52px; flex: none; } .radar i { position: absolute; inset: 0; border-radius: 50%; border: 1.5px solid rgba(182,156,255,0.6); animation: ping 2.4s cubic-bezier(0,0,0.2,1) infinite; }
.radar i:nth-child(2) { animation-delay: 0.8s; } .radar i:nth-child(3) { animation-delay: 1.6s; } .radar .ipt { position: absolute; left: 50%; top: 50%; margin: -7px 0 0 -7px; } .radar.done i { display: none; }
@keyframes ping { from { transform: scale(0.25); opacity: 1; } to { transform: scale(1.35); opacity: 0; } }
.lfeed { flex: 1; display: flex; flex-direction: column; gap: 10px; } .lf b { display: block; font-size: 16px; line-height: 21px; font-weight: 600; color: var(--mut); } .lf.now b { color: var(--ink); } .lf span { font-size: 15px; color: var(--mut); }
.tl { margin-top: 4px; } .ti { display: flex; gap: 14px; padding: 8px 0; position: relative; } .ti > i { width: 10px; height: 10px; border-radius: 5px; background: #4A4558; margin-top: 6px; flex: none; position: relative; z-index: 1; }
.ti:not(:last-child)::before { content: ''; position: absolute; left: 4.5px; top: 22px; bottom: -8px; width: 1px; background: rgba(255,255,255,0.14); }
.ti b { display: block; font-size: 16px; line-height: 21px; font-weight: 600; color: var(--mut); } .ti span { font-size: 15px; color: var(--mut); }
.ti.now > i { background: radial-gradient(circle, #FFFFFF 0 28%, #E6B7FA 46%, #B69CFF 72%); box-shadow: 0 0 10px 3px rgba(182,156,255,0.5); animation: breathe 1.8s ease-in-out infinite; } .ti.now b { color: var(--ink); }
html.light .facts span { background: rgba(123,26,251,0.08); } html.light .facts svg { color: #6D28D9; } html.light .radar i { border-color: rgba(123,26,251,0.5); } html.light .ti > i { background: #CFCBD9; } html.light .ti:not(:last-child)::before { background: rgba(0,0,0,0.12); }
html.glass .dock::before { top: -56px; background: linear-gradient(rgba(19,17,26,0), rgba(19,17,26,0.8) 60%); }
@media (prefers-reduced-motion""")
R("if (P.s === 'proposal' && !S.paid) countUp($('amt'), 132.12);", "if (P.s === 'proposal' && !S.paid && $('amt') && P.q === 'ready') countUp($('amt'), 132.12);")
R("if (chip) { chip.style.top = (y - 62) + 'px'; chip.style.left = x + 'px'; }", "if (chip) { chip.style.left = x + 'px'; chip.style.top = (y - 18 - chip.offsetHeight) + 'px'; }")
pathlib.Path('app12.src.html').write_text(s); print('ok')
