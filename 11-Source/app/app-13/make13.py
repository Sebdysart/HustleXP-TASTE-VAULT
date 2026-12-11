import pathlib
s = pathlib.Path('../app12/app12.src.html').read_text()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
R('(design preview, App-12)</title>', '(design preview, App-13)</title>')
R('Design preview · Core screens, round App-12', 'Design preview · Core screens, round App-13')
R('<a href="app11.html">App-11</a> ·', '<a href="app12.html">App-12</a> · <a href="app11.html">App-11</a> ·')
R('<div class="segl">Quote state (Proposal)</div>', '<div class="segl">Progressive disclosure</div><div class="sw"><button data-pd="on">On</button><button data-pd="off">Off (App-12)</button></div>\n  <div class="segl">Quote state (Proposal)</div>')
R("q: q.get('q') || 'ready' }", "q: q.get('q') || 'ready', pd: q.get('pd') || 'on' }, D = {}")
R("document.querySelectorAll('[data-q]').forEach(b => b.classList.toggle('on', b.dataset.q === P.q));", "document.querySelectorAll('[data-q]').forEach(b => b.classList.toggle('on', b.dataset.q === P.q)); document.querySelectorAll('[data-pd]').forEach(b => b.classList.toggle('on', b.dataset.pd === P.pd));")
R("document.querySelectorAll('[data-q]').forEach(b => b.onclick = () => { P.q = b.dataset.q; P.s = 'proposal'; render(true); });", "document.querySelectorAll('[data-q]').forEach(b => b.onclick = () => { P.q = b.dataset.q; P.s = 'proposal'; render(true); }); document.querySelectorAll('[data-pd]').forEach(b => b.onclick = () => { P.pd = b.dataset.pd; render(false); });")
R("e.target.closest('.pill, .acts > div, .row.link')", "e.target.closest('.pill, .acts > div, .row.link, .circ')")
# keep App-12 screens for the Off switch
R("function request() {", "function request12() {"); R("function proposal() {", "function proposal12() {"); R("function task() {", "function task12() {")
R("function mirror() {", r"""function disc(id, head, body, cls = '') {
  const o = !!D[id];
  return `<div class="disc ${cls}${o ? ' open' : ''}" data-d="${id}"><div class="dh" role="button" tabindex="0" aria-expanded="${o}" aria-controls="dc-${id}">${head}<span class="dchev">${ic('chev', 16)}</span></div><div class="dc" id="dc-${id}"${o ? '' : ' inert'}><div class="dci">${body}</div></div></div>`;
}
const DETAILS = () => `<div class="list">
      <div class="row"><span class="k">When</span><span class="v">Flexible<small>Within 2 weeks</small></span></div>
      <div class="row"><span class="k">Where</span><span class="v">123 Example Ave NE<small>Redmond · address confirmed</small></span></div>
      <div class="row link"><span class="k">Work</span><span class="v">3 activities</span>${CHEV_()}</div>
      <div class="row link"><span class="k">Photos</span><span class="v">2 added</span>${CHEV_()}</div></div>`;
function request() {
  if (P.pd === 'off') return request12();
  const u = REQ.i, ready = u === 2, feed = REQF.slice(0, u + 1).reverse(), last = feed[0], earlier = feed.slice(1);
  return `<div class="nav" style="top:${insetTop}px">${BACK_()}${MORE_()}</div>
  <div class="scroll"><div class="pad" style="padding-top:${insetTop + 64}px;padding-bottom:${ready ? 140 : 60}px">
    <div class="lt">${ready ? 'Your quote is ready' : 'Waiting for quotes'}</div><div class="meta">Rake and bag the leaves · Requested Nov 30</div>
    <div class="track"><div class="bar"><div class="fill" id="fill"></div><div class="dots"><i class="on"></i><i class="cur"></i><i></i><i></i></div></div>
      <div class="lab"><span class="on">Requested</span><span class="on cur">Quotes</span><span>Booked</span><span>Done</span></div></div>
    <div class="lcard" id="live" role="button" tabindex="0" aria-label="Latest update. Tap for the next update.">
      <div class="radar${ready ? ' done' : ''}"><i></i><i></i><i></i><span class="ipt"></span></div>
      <div class="lfeed"><div class="lf now"><b>${last[0]}</b><span class="mono">${last[1]}</span></div>
      <div class="lsub">${ready ? 'HustleXP checked it before showing it to you.' : 'HustleXP checks each quote before you see it. Nothing is booked until you choose and pay.'}</div></div></div>
    ${earlier.length ? disc('req-earlier', `<span class="dt">Earlier updates</span><span class="dn mono">${earlier.length}</span>`, `<div class="lfeed">${earlier.map(f => `<div class="lf"><b>${f[0]}</b><span class="mono">${f[1]}</span></div>`).join('')}</div>`, 'flat') : ''}
    <div class="group"><div class="gh">Your request</div>
    ${disc('req-details', `<img class="dthumb" src="${IMG.req}" alt=""><span class="dsum"><b>Rake and bag the leaves</b><small>Flexible · Redmond · 3 activities · 2 photos</small></span>`, `<div class="photo" style="margin-top:4px"><img src="${IMG.req}" alt="Your photo of the backyard"><span class="cap">Your photos</span><span class="cnt">2</span></div>${DETAILS()}`, 'card')}</div>
    <div class="group"><div class="list acts2"><div class="row link"><span class="k" style="color:var(--ink)">Contact support</span><span class="v"></span>${CHEV_()}</div><div class="row link red"><span class="k" style="color:inherit">Delete request</span><span class="v"></span></div></div></div>
  </div></div>${ready ? `<div class="dock" style="padding-bottom:${insetBottom + 12}px"><div class="pill" id="primary" role="button" tabindex="0">See your quote</div></div>` : ''}`;
}
function proposal() {
  if (P.pd === 'off') return proposal12();
  const q = P.q, rev = q === 'review', wd = q === 'withdrawn', rf = q === 'refunded', paid = S.paid || rf;
  const name = paid ? 'Example Yard Co.' : 'Business 236405', when = `${esc(S.date || 'Dec 11')}, ${esc(S.slot || '1 PM – 4 PM')}`;
  const chip = rf ? `<div class="chip state">${ic('check', 16)}Refunded · Sat, Dec 12</div>` : wd ? `<div class="chip state">${ic('decline', 16)}Withdrawn by the business · Dec 11</div>`
    : rev ? `<div class="chip state"><span class="ipt sm"></span>HustleXP is checking this quote</div>` : paid ? `<div class="chip ok">${ic('check', 16)}Paid · ${when}</div>` : `<div class="chip"><span class="mono">Valid until Sat, Dec 12 · 5:00 PM</span></div>`;
  const amt = rev ? `<div class="amt skel"><span></span></div>` : `<div class="amt${wd || rf ? ' void' : ''}" id="amt"><sup>$</sup>132<span class="c">.12</span></div>`;
  const lab = rev ? 'The price appears after review' : rf ? 'Refunded to your card' : wd ? 'This quote is no longer available' : 'Total, including tax';
  const trust = disc('prop-trust', `<span class="trustline">${ic('check', 16)}ID verified · licence on file · insured</span>`,
    `<div class="facts">
       <span>${ic('check', 16)}ID verified · Nov 2026</span><span>${ic('check', 16)}WA business licence on file</span><span>${ic('check', 16)}Insured</span><span>${ic('cal', 16)}On HustleXP since Oct 2026</span></div>
     <div class="pnote">Yard cleanup · Redmond area.${paid ? '' : ' The legal name is shown before you pay.'} Every quote is reviewed by HustleXP.</div>`, 'center');
  const job = `<div class="group${wd ? ' dim' : ''}" style="text-align:left"><div class="gh">The job</div><div class="list">
      <div class="row"><span class="k">Work</span><span class="v">Rake and bag leaves<small>Backyard · bags left at the curb</small></span></div>
      ${rev ? '' : '<div class="row"><span class="k">Window</span><span class="v">Thu, Dec 10 – Sun, Dec 13</span></div>'}</div></div>`;
  const price = rev ? `<div class="group" style="text-align:left"><div class="gh">A clear price</div><p class="body">You’ll see the full price, with every fee, as soon as HustleXP’s review is done.</p></div>`
    : `<div class="group${wd ? ' dim' : ''}" style="text-align:left"><div class="gh">A clear price</div><div class="list">
      <div class="row"><span class="k">Business price</span><span class="v">$120.00</span></div>
      <div class="row"><span class="k">HustleXP platform fee</span><span class="v"><span class="strk">$9.00</span><span class="zero">$0.00</span><small>First job</small></span></div>
      <div class="row"><span class="k">Tax</span><span class="v">$12.12</span></div>
      ${rf ? `<div class="row tot"><span class="k" style="color:var(--ink);font-weight:600">Refunded</span><span class="v" style="font-weight:700">−$132.12<small>To your card · Sat, Dec 12</small></span></div>` : ''}</div>
      ${rf ? '<p class="body" style="margin-top:12px">Your bank decides when the refund shows on your statement.</p>' : ''}</div>`;
  const acts = `<div class="acts" style="margin-top:28px"><div><span class="ic">${ic('msg')}</span>Message</div>${wd || rf ? '' : paid ? `<div><span class="ic">${ic('cal')}</span>Calendar</div>` : `<div><span class="ic">${ic('decline')}</span>Decline</div>`}<div><span class="ic">${ic('help')}</span>Help</div></div>`;
  const dock = rev ? `<div class="pill off" aria-disabled="true">Choose a date</div><p class="dockhint">Available after HustleXP’s review</p>`
    : wd ? '<div class="pill" id="primary" role="button" tabindex="0">See other quotes</div>' : rf ? '<div class="pill" id="primary" role="button" tabindex="0">Back to requests</div>'
    : `<div class="pill" id="primary" role="button" tabindex="0">${paid ? 'View task' : 'Choose a date'}</div>`;
  return `<div class="nav" style="top:${insetTop}px">${BACK_()}${MORE_()}</div>
  <div class="scroll"><div class="pad center" style="padding-top:${insetTop + 70}px;padding-bottom:${rev ? 220 : 200}px">
    <div class="av">B${VB_()}</div><div class="who">${name}</div>${trust}
    ${amt}<div class="amtlab">${lab}</div>${chip}${job}${price}${acts}
  </div></div>
  <div class="dock" style="padding-bottom:${insetBottom + 12}px">${dock}</div>`;
}
function task() {
  if (P.pd === 'off') return task12();
  const st = S.done ? 4 : S.proof ? 2 : 1, segs = ['Paid', S.otw ? 'On the way' : 'Scheduled', 'Proof', 'You confirm', 'Review'];
  const head = S.done ? ['Job complete', 'Thanks for confirming. A short review helps neighbours choose.'] : S.proof ? ['Proof is in. Check it.', 'Share your completion code only if the work matches what you agreed.']
    : S.otw ? ['On the way', 'Example Yard Co. expects to arrive around 1:20 PM.'] : ['Coming Fri, Dec 11', '1–4 PM. Example Yard Co. will let you know when they’re on the way.'];
  const tl = [['Quote accepted', 'Nov 30 · 10:58 AM'], ['Paid $132.12', 'Dec 9 · 4:12 PM'], ['Scheduled for Fri, Dec 11', '1–4 PM']];
  if (S.otw || S.proof || S.done) tl.push(['On the way', S.otw && !S.proof ? 'Arrives around 1:20 PM' : 'Dec 11 · 1:08 PM']);
  if (S.proof || S.done) tl.push(['Proof sent', 'Dec 11 · 2:14 PM']);
  if (S.done) tl.push(['You confirmed the work', 'Dec 11 · 2:17 PM']);
  const last = tl[tl.length - 1], chip = S.done ? 'Done · today' : S.proof ? 'Proof sent · 2:14 PM' : S.otw ? 'On the way · arrives 1:20 PM' : 'Fri, Dec 11 · 1–4 PM';
  const timeline = `<div class="tl">${tl.map((t, k) => `<div class="ti${k === tl.length - 1 ? ' now' : ''}"><i></i><div><b>${t[0]}</b><span class="mono">${t[1]}</span></div></div>`).join('')}</div>`;
  return `<div class="map${S.otw && !S.proof ? ' otw' : ''}"><div class="m3d">${mapSVG()}</div><div class="fog"></div><div class="pin" style="left:185px;top:${Hd * 0.52 * 0.5 - 11}px"></div>
    <div class="mapchip${S.done ? '' : ' live'}" style="top:${Hd * 0.52 * 0.5 - 62}px">${chip}</div></div>
  <div class="nav" style="top:${insetTop}px">${BACK_()}${MORE_()}</div>
  <div class="ush" id="ush"${Hd < 760 ? ' style="top:40%"' : ''}><div class="scroll">
    <div class="st">${head[0]}</div><p class="body" style="margin-top:8px">${head[1]}</p>
    <div class="seg${S.done ? ' done' : ''}">${segs.map((_, i) => `<i class="${i < st ? 'on' : i === st ? 'cur' : ''}"></i>`).join('')}</div>
    <div class="seglab"><b>${segs[Math.min(st, 4)]}</b><span class="mono">Step ${Math.min(st + 1, 5)} of 5</span></div>
    <div class="person"><div class="av">E${VB_()}</div><div class="nm">Example Yard Co.<small>ID verified · licence on file · insured</small></div><div class="ic" role="button" tabindex="0" aria-label="Message">${ic('msg')}</div></div>
    ${S.proof || S.done ? mirror() : ''}
    ${disc('task-tl', `<span class="latest"><i></i><span><b>${last[0]}</b><span class="mono">${last[1]}</span></span></span><span class="dn mono">All ${tl.length}</span>`, timeline, 'flat')}
    ${disc('task-details', `<span class="dsum"><b>Job details</b><small>Rake and bag leaves · 123 Example Ave NE · $132.12 paid</small></span>`, `<div class="list">
      <div class="row"><span class="k">Agreed</span><span class="v">Rake and bag leaves<small>Backyard · bags at the curb</small></span></div>
      <div class="row"><span class="k">Where</span><span class="v">123 Example Ave NE<small>Redmond</small></span></div>
      <div class="row"><span class="k">Paid</span><span class="v">$132.12<small>Dec 9 · first job, no fee</small></span></div></div>`, 'flat')}
    <div class="group" style="margin-top:12px"><div class="list acts2"><div class="row link"><span class="k" style="color:var(--ink)">Get help with this task</span><span class="v"></span>${CHEV_()}</div></div></div>
  </div></div>
  <div class="dock r" style="padding-bottom:${insetBottom + 12}px">${S.done ? '<div class="pill" id="primary">Leave a review</div>' : S.proof ? '<div class="pill" id="primary">Review completion proof</div>' : '<div class="pill" id="primary">Add to calendar</div>'}</div>`;
}
const MENU = { request: ['Share request', 'Contact support', 'Delete request'], proposal: ['Message the business', 'Decline this quote', 'Get help'], task: ['Message Example Yard Co.', 'Add to calendar', 'Get help with this task'] };
function moreMenu() {
  const items = MENU[P.s] || [];
  openSheet(`<div class="bsh">More</div><div class="list acts2 menu" style="margin-top:10px">${items.map(t => `<div class="row link${/Delete|Decline/.test(t) ? ' red' : ''}" role="button" tabindex="0"><span class="k" style="color:${/Delete|Decline/.test(t) ? 'inherit' : 'var(--ink)'}">${t}</span><span class="v"></span>${CHEV_()}</div>`).join('')}</div>`);
  document.querySelectorAll('#bs .menu .row').forEach(r => r.onclick = () => { closeSheet(); toast(r.textContent.trim() + ' would open here.'); });
}
function mirror() {""")
R("function afterRender() {", r"""function afterRender() {
  document.querySelectorAll('.disc .dh').forEach(h => h.onclick = e => { e.stopPropagation(); const d = h.parentElement, id = d.dataset.d, c = d.querySelector('.dc'); D[id] = !D[id];
    d.classList.toggle('open', D[id]); h.setAttribute('aria-expanded', D[id]); if (D[id]) c.removeAttribute('inert'); else c.setAttribute('inert', '');
    if (D[id] && !reduced) [...c.querySelectorAll('.dci > *')].forEach((el, i) => el.animate([{ opacity: 0, filter: 'blur(4px)' }, { opacity: 1, filter: 'blur(0)' }], { duration: 360, delay: 80 + i * 40, easing: 'cubic-bezier(0.2,0,0,1)', fill: 'backwards' })); });
  if (P.pd !== 'off') setTimeout(() => document.querySelectorAll('.nav .circ').forEach(m => m.onclick = moreMenu), 0);""")
R("@media (prefers-reduced-motion", r"""/* ===== App-13: progressive disclosure ===== */\n#device, #app { overflow: clip; }
.disc { margin-top: 14px; text-align: left; } .disc.card { margin-top: 0; background: var(--raise); border-radius: 18px; box-shadow: inset 0 0 0 0.5px rgba(255,255,255,0.08); }
.disc .dh { display: flex; align-items: center; gap: 12px; min-height: 48px; cursor: pointer; } .disc.card .dh { padding: 12px 14px; } .disc.card .dci { padding: 0 14px 6px; }
.disc.flat { border-top: 0.5px solid rgba(255,255,255,0.10); } .disc.flat + .disc.flat { margin-top: 0; } .disc.flat .dh { padding: 10px 2px; }
.disc.center { margin-top: 6px; } .disc.center .dh { justify-content: center; min-height: 44px; } .disc.center .dci { padding-top: 4px; } .disc.center .facts { justify-content: center; } .disc.center .pnote { text-align: center; }
.dchev { margin-left: auto; color: var(--mut); display: flex; transform: rotate(90deg); transition: transform 320ms cubic-bezier(0.2,0,0,1); } .disc.center .dchev { margin-left: 0; } .disc.open .dchev { transform: rotate(-90deg); }
.dc { display: grid; grid-template-rows: 0fr; transition: grid-template-rows 380ms cubic-bezier(0.2,0,0,1); } .disc.open .dc { grid-template-rows: 1fr; } .dci { overflow: hidden; min-height: 0; }
.dt { font-size: 16px; font-weight: 600; } .dn { font-size: 15px; color: var(--mut); margin-left: auto; } .dn + .dchev { margin-left: 8px; }
.dthumb { width: 52px; height: 52px; border-radius: 12px; object-fit: cover; flex: none; } .dsum { display: flex; flex-direction: column; min-width: 0; } .dsum b { font-size: 17px; font-weight: 600; } .dsum small { font-size: 15px; color: var(--mut); font-weight: 500; margin-top: 2px; }
.trustline { display: inline-flex; align-items: center; gap: 6px; font-size: 15px; font-weight: 600; color: var(--ink); } .trustline svg { color: var(--lav); }
.lsub { font-size: 15px; line-height: 21px; color: var(--mut); }
.latest { display: flex; gap: 12px; align-items: flex-start; min-width: 0; } .latest > i { width: 10px; height: 10px; border-radius: 5px; margin-top: 6px; flex: none; background: radial-gradient(circle, #FFFFFF 0 28%, #E6B7FA 46%, #B69CFF 72%); box-shadow: 0 0 10px 3px rgba(182,156,255,0.5); animation: breathe 1.8s ease-in-out infinite; }
.latest b { display: block; font-size: 16px; font-weight: 600; } .latest .mono { font-size: 15px; color: var(--mut); }
.disc .tl { padding: 0 0 8px 2px; } .disc .list { margin-top: 2px; }
html.light .disc.flat { border-color: rgba(0,0,0,0.09); }
@media (prefers-reduced-motion""")
pathlib.Path('app13.src.html').write_text(s); print('ok')
