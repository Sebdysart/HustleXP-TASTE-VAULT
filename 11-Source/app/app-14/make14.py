import pathlib, re
s = pathlib.Path('../app13/app13.src.html').read_text()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
R('(design preview, App-13)</title>', '(design preview, App-14)</title>')
R('Design preview · Core screens, round App-13', 'Design preview · Core screens, round App-14')
R('<a href="app12.html">App-12</a> ·', '<a href="app13.html">App-13</a> · <a href="app12.html">App-12</a> ·')
R('<div class="segl">Progressive disclosure</div>', '<div class="segl">Row polish (App-14)</div><div class="sw"><button data-p14="on">On</button><button data-p14="off">Off (App-13)</button></div>\n  <div class="segl">Progressive disclosure</div>')
R("pd: q.get('pd') || 'on' }", "pd: q.get('pd') || 'on', p14: q.get('p14') || 'on' }")
R("H.toggle('x11', P.x === 'on');", "H.toggle('x11', P.x === 'on'); H.toggle('x14', P.p14 === 'on');")
R("document.querySelectorAll('[data-pd]').forEach(b => b.classList.toggle('on', b.dataset.pd === P.pd));", "document.querySelectorAll('[data-pd]').forEach(b => b.classList.toggle('on', b.dataset.pd === P.pd)); document.querySelectorAll('[data-p14]').forEach(b => b.classList.toggle('on', b.dataset.p14 === P.p14));")
R("document.querySelectorAll('[data-pd]').forEach(b => b.onclick = () => { P.pd = b.dataset.pd; render(false); });", "document.querySelectorAll('[data-pd]').forEach(b => b.onclick = () => { P.pd = b.dataset.pd; render(false); }); document.querySelectorAll('[data-p14]').forEach(b => b.onclick = () => { P.p14 = b.dataset.p14; render(false); });")
# icons for icon rows
R("  help:    [", """  pin:     [`<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z" ${DUO}/><circle cx="12" cy="10" r="2.4"/>`, 2],
  receipt: [`<path d="M6 3.5h12v17l-2.4-1.6-2.4 1.6-1.2-.8-1.2.8-2.4-1.6L6 20.5z" ${DUO}/><path d="M9 8h6M9 11.5h6M9 15h3.5"/>`, 2],
  work:    [`<rect x="4.5" y="4" width="15" height="16.5" rx="3.5" ${DUO}/><path d="M8.5 9h7M8.5 12.5h7M8.5 16h4"/>`, 2],
  help:    [""")
R("const STOCK = { back:", "const STOCK = { pin: ['<path d=\"M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z\"/><circle cx=\"12\" cy=\"10\" r=\"2.4\"/>', 2], receipt: ['<path d=\"M6 3.5h12v17l-2.4-1.6-2.4 1.6-1.2-.8-1.2.8-2.4-1.6L6 20.5z\"/>', 2], work: ['<rect x=\"4.5\" y=\"4\" width=\"15\" height=\"16.5\" rx=\"3.5\"/>', 2], back:")
# 1. request feed: plain-language rows (Apple Wallet)
R("const REQF = [", "const REQF14 = [['Sent to businesses near you', 'Nov 30 · 9:02 AM'], ['Quote received', 'HustleXP is checking it · 10:41 AM'], ['Quote ready', 'Business 236405 · 10:58 AM']];\nconst REQF = [")
R("REQF.slice(0, u + 1).reverse()", "(P.p14 === 'on' ? REQF14 : REQF).slice(0, u + 1).reverse()", 2)
R("<div class=\"lsub\">${ready ? 'HustleXP checked it before showing it to you.' : 'HustleXP checks each quote before you see it. Nothing is booked until you choose and pay.'}</div>",
  "<div class=\"lsub\">${P.p14 === 'on' ? (ready ? `<span class=\"vcheck\">${ic('check', 14)}Checked by HustleXP</span>` : 'Nothing is booked until you choose and pay.') : ready ? 'HustleXP checked it before showing it to you.' : 'HustleXP checks each quote before you see it. Nothing is booked until you choose and pay.'}</div>")
# 2. no step counter: the stage's one useful fact instead (Uber Eats)
R('<span class="mono">Step ${Math.min(st + 1, 5)} of 5</span>', "${P.p14 === 'on' ? `<span class=\"sfact\">${sFact()}</span>` : `<span class=\"mono\">Step ${Math.min(st + 1, 5)} of 5</span>`}", 2)
R("function mirror() {", "function sFact() { return S.done ? 'Confirmed 2:17 PM' : S.proof ? 'Proof sent 2:14 PM' : S.otw ? 'Arrives ~1:20 PM' : ''; }\nfunction irow(icon, title, sub, link) { return `<div class=\"irow${link ? ' link' : ''}\"${link ? ' role=\"button\" tabindex=\"0\"' : ''}><span class=\"ii\">${ic(icon, 20)}</span><span class=\"it\"><b>${title}</b>${sub ? `<span>${sub}</span>` : ''}</span>${link ? CHEV_() : ''}</div>`; }\nfunction mirror() {")
# 3. proposal job + price (Apple Pay sheet)
R("  const acts = `<div class=\"acts\" style=\"margin-top:28px\">", r"""  const job14 = `<div class="group${wd ? ' dim' : ''}" style="text-align:left"><div class="gh">The job</div><div class="jb"><b>Rake and bag leaves</b><span>Backyard · bags left at the curb</span>
      ${rev ? '' : `<span class="dchip">${ic('cal', 16)}Thu, Dec 10 – Sun, Dec 13</span>`}</div></div>`;
  const price14 = rev ? price : `<div class="group${wd ? ' dim' : ''}" style="text-align:left"><div class="gh">A clear price</div><div class="pay">
      <div class="pr"><span>Business price</span><span>$120.00</span></div>
      <div class="pr"><span>Platform fee · first job free</span><span><span class="strk">$9.00</span> <span class="zero">$0.00</span></span></div>
      <div class="pr"><span>Tax</span><span>$12.12</span></div>
      <div class="pr ptot"><span>${rf ? 'Refunded' : 'Total'}</span><span>${rf ? '−' : ''}$132.12</span></div></div>
      ${rf ? '<p class="body" style="margin-top:12px">Your bank decides when the refund shows on your statement.</p>' : ''}</div>`;
  const acts = `<div class="acts" style="margin-top:28px">""")
R("${amt}<div class=\"amtlab\">${lab}</div>${chip}${job}${price}${acts}", "${amt}<div class=\"amtlab\">${lab}</div>${chip}${P.p14 === 'on' ? job14 + price14 : job + price}${acts}")
# 4. task: latest row + text link, icon rows (Airbnb)
a = s.index("    ${disc('task-tl',"); b = s.index('<div class="dock r"', a); b = s.rindex('  </div></div>\n', a, b)
old = s[a:b]
new = r"""    ${P.p14 === 'on' ? `<div class="lrow"><i></i><b>${last[0]}</b><span>${last[1].replace(/^Dec \d+ · /, '').replace('Arrives around ', '~')}</span></div>
    ${tl.length > 1 ? disc('task-tl14', `<span class="tlink" data-c="See all ${tl.length} updates">${D['task-tl14'] ? 'Hide earlier updates' : `See all ${tl.length} updates`}</span>`, `<div class="tl">${tl.slice(0, -1).reverse().map(t => `<div class="ti"><i></i><div class="tirow"><b>${t[0]}</b><span>${t[1]}</span></div></div>`).join('')}</div>`, 'textlink') : ''}
    <div class="group"><div class="gh">Job details</div>
      ${irow('work', 'Rake and bag leaves', 'Backyard · bags at the curb')}${irow('pin', '123 Example Ave NE', 'Redmond')}${irow('receipt', '$132.12 paid', 'Dec 9 · first job, no platform fee')}</div>
    <div class="group" style="margin-top:8px">${irow('help', 'Get help with this task', '', true)}</div>` : `""" + old + "`}\n"
s = s[:a] + new + s[b:]
R("@media (prefers-reduced-motion", r"""/* ===== App-14: rows that read like an app, not a spreadsheet ===== */
html.x14 .lf .mono, html.x14 .ti .mono, html.x14 .latest .mono, html.x14 .mapchip, html.x14 .chip .mono, html.x14 .dn, html.x14 .ltime { font-family: var(--ff); text-transform: none; letter-spacing: 0; }
html.x14 .lf b { font-size: 17px; } html.x14 .lf span { font-size: 15px; color: var(--mut); }
.vcheck { display: inline-flex; align-items: center; gap: 6px; color: var(--mut); } .vcheck svg { color: var(--lav); }
.sfact { font-size: 15px; font-weight: 500; color: var(--mut); }
.jb { display: flex; flex-direction: column; gap: 4px; padding-top: 2px; } .jb b { font-size: 19px; font-weight: 600; letter-spacing: -0.01em; } .jb > span:not(.dchip) { font-size: 15px; color: var(--mut); }
.dchip { display: inline-flex; align-self: flex-start; align-items: center; gap: 8px; margin-top: 10px; min-height: 36px; padding: 0 14px; border-radius: 18px; background: var(--raise2); font-size: 15px; font-weight: 600; } .dchip svg { color: var(--lav); }
.pay { display: flex; flex-direction: column; } .pr { display: flex; justify-content: space-between; align-items: baseline; gap: 16px; padding: 9px 0; font-size: 16px; } .pr > span:first-child { color: var(--mut); } .pr > span:last-child { font-weight: 500; white-space: nowrap; }
.ptot { margin-top: 6px; padding-top: 14px; border-top: 0.5px solid rgba(255,255,255,0.16); font-size: 19px; } .ptot > span:first-child { color: var(--ink); font-weight: 600; } .ptot > span:last-child { font-weight: 700; }
.lrow { display: flex; align-items: center; gap: 12px; margin-top: 18px; padding: 14px 0 6px; border-top: 0.5px solid rgba(255,255,255,0.10); } .lrow > i { width: 10px; height: 10px; border-radius: 5px; flex: none; background: radial-gradient(circle, #FFFFFF 0 28%, #E6B7FA 46%, #B69CFF 72%); box-shadow: 0 0 10px 3px rgba(182,156,255,0.5); animation: breathe 1.8s ease-in-out infinite; }
.lrow b { font-size: 17px; font-weight: 600; flex: 1; } .lrow span { font-size: 15px; color: var(--mut); font-weight: 500; white-space: nowrap; }
.disc.textlink { margin-top: 0; } .disc.textlink .dh { min-height: 44px; padding-left: 22px; } .disc.textlink .dchev { display: none; } .tlink { font-size: 15px; font-weight: 600; color: var(--lav); }
.disc.textlink .tl { padding-left: 0; } .tirow { display: flex; justify-content: space-between; gap: 12px; width: 100%; } .tirow b { font-size: 16px; font-weight: 500; color: var(--mut); } .tirow span { font-size: 15px; color: var(--mut); white-space: nowrap; } .ti > div.tirow { flex: 1; }
.irow { display: flex; align-items: center; gap: 14px; padding: 10px 0; } .irow.link { cursor: pointer; } .ii { width: 40px; height: 40px; border-radius: 12px; flex: none; display: flex; align-items: center; justify-content: center; background: var(--raise2); color: var(--ink); }
.it { flex: 1; min-width: 0; display: flex; flex-direction: column; } .it b { font-size: 16px; font-weight: 600; } .it span { font-size: 15px; color: var(--mut); margin-top: 1px; } .irow .chev { color: #6E6E75; }
html.light .ptot { border-color: rgba(0,0,0,0.14); } html.light .lrow { border-color: rgba(0,0,0,0.09); } html.light .tlink { color: #6D28D9; }
@media (prefers-reduced-motion""")
R("d.classList.toggle('open', D[id]); h.setAttribute('aria-expanded', D[id]);", "d.classList.toggle('open', D[id]); h.setAttribute('aria-expanded', D[id]); const tk = h.querySelector('.tlink'); if (tk) tk.textContent = D[id] ? 'Hide earlier updates' : tk.dataset.c;")
pathlib.Path('app14.src.html').write_text(s); print('ok')
