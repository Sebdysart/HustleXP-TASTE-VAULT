import pathlib
s = pathlib.Path('../app4/app4.src.html').read_text()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
R('(design preview, App-4)</title>', '(design preview, App-5)</title>')
R('Design preview · Core screens, round App-4', 'Design preview · Core screens, round App-5')
R('<button data-g="on">HustleXP (App-4)</button>', '<button data-g="on">HustleXP</button>')
R('<a href="app3.html">App-3</a> ·', '<a href="app4.html">App-4</a> · <a href="app3.html">App-3</a> ·')
R("@media (prefers-reduced-motion", """/* ===== Pay processing (modelled on the Lift to pay reference, 7.0–8.5 s), contained in the Pay to book panel ===== */
#bs > *:not(.proc) { transition: opacity 260ms var(--cb); } #bs.busy > *:not(.proc) { opacity: 0; pointer-events: none; }
.proc { position: absolute; inset: 0; border-radius: inherit; overflow: hidden; pointer-events: none; color: #0B0C0E; }
.pglow { position: absolute; inset: 0; border-radius: inherit; opacity: 0; --a: -30%; --b: -30%;
  box-shadow: inset 0 0 22px 4px rgba(123,26,251,0.55), inset 0 0 70px 18px rgba(182,156,255,0.6), inset 0 0 150px 36px rgba(55,1,225,0.10);
  -webkit-mask-image: linear-gradient(to bottom, transparent var(--a), #000 calc(var(--a) + 28%), #000 var(--b), transparent calc(var(--b) + 28%));
          mask-image: linear-gradient(to bottom, transparent var(--a), #000 calc(var(--a) + 28%), #000 var(--b), transparent calc(var(--b) + 28%)); }
.porb { position: absolute; left: 50%; top: 92px; width: 0; height: 0; }
.porb i { position: absolute; left: -45px; top: -45px; width: 90px; height: 90px; border-radius: 45px; opacity: 0; transform: scale(0.3);
  background: radial-gradient(circle, #FFFFFF 0 7%, #E6B7FA 12%, rgba(182,156,255,0.75) 26%, rgba(123,26,251,0.32) 46%, rgba(123,26,251,0) 70%); }
.pdisc { position: absolute; left: 50%; top: 64px; width: 56px; height: 56px; margin-left: -28px; border-radius: 28px; background: #0B0C0E; opacity: 0; transform: scale(0.6); display: flex; align-items: center; justify-content: center; }
.psp { width: 20px; height: 20px; border-radius: 10px; border: 2.4px solid rgba(255,255,255,0.22); border-top-color: #fff; animation: sp .8s linear infinite; }
.pck { width: 20px; height: 20px; position: relative; } .pck::after { content: ''; position: absolute; left: 6px; top: 1px; width: 6px; height: 12px; border: solid #fff; border-width: 0 2.6px 2.6px 0; transform: rotate(45deg); }
.ptxt, .pamt, .pdone { position: absolute; left: 24px; right: 24px; text-align: center; opacity: 0; }
.ptxt { top: 150px; } .pt1 { font-size: 17px; font-weight: 600; letter-spacing: -0.01em; } .pt1 .lv { color: #6D28D9; } .pt2 { margin-top: 6px; font-size: 15px; font-weight: 500; color: #5C5C63; }
.pamt { top: 136px; font-size: 46px; line-height: 50px; font-weight: 700; letter-spacing: -0.035em; } .pamt .c { color: #8A8A91; }
.pdone { top: 198px; font-size: 16px; font-weight: 500; color: #5C5C63; } .pdone b { color: #0B0C0E; font-weight: 600; } .pdone .pt2 { margin-top: 4px; }
@media (prefers-reduced-motion""")
# reset processing state whenever a sheet opens
R("function openSheet(html, white) { $('toast').classList.remove('on'); const bs = $('bs');",
  "function openSheet(html, white) { $('toast').classList.remove('on'); const bs = $('bs'); bs.style.height = ''; delete bs.dataset.proc;")
R("""$('pay').onclick = () => { const rz = $('rise'); if (P.g === 'on' && !reduced) rz.animate([{ opacity: 0, transform: 'translateY(35%)' }, { opacity: 1, transform: 'none', offset: 0.55 }, { opacity: 1, transform: 'none', offset: 0.8 }, { opacity: 0, transform: 'translateY(-10%)' }], { duration: 2100, easing: 'cubic-bezier(0.2,0,0,1)' });
    commit($('pay'), 'Paid', 1000, () => { closeSheet(); S.paid = true; setTimeout(() => render(true), 360); }); };""",
  """$('pay').onclick = processPay;""")
R("function proofSheet() {", r"""function processPay() {
  const bs = $('bs'); if (bs.dataset.proc) return; bs.dataset.proc = 1;
  bs.style.height = bs.offsetHeight + 'px'; bs.classList.add('busy');
  const pr = document.createElement('div'); pr.className = 'proc';
  pr.innerHTML = `<div class="pglow"></div><div class="porb"><i></i></div><div class="pdisc"><span class="psp"></span></div>
    <div class="ptxt"><div class="pt1">Sending <b>$132.12</b> to <span class="lv">Example Yard Co.</span></div><div class="pt2">Yard cleanup · ${esc(S.date)}, ${esc(S.slot)}</div></div>
    <div class="pamt"><span class="d">$0</span><span class="c">.00</span></div>
    <div class="pdone"><div>Paid to <b>Example Yard Co.</b></div><div class="pt2">Dec 9, 2026 · booked for ${esc(S.date)}, ${esc(S.slot)}</div></div>`;
  bs.appendChild(pr);
  const q = c => pr.querySelector(c), glow = q('.pglow'), orb = q('.porb i'), disc = q('.pdisc'), txt = q('.ptxt'), amt = q('.pamt'), done = q('.pdone');
  const cl = x => Math.max(0, Math.min(1, x)), seg = (t, a, b) => cl((t - a) / (b - a)), ease = k => 1 - Math.pow(1 - k, 3), io = k => k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
  const fmt = v => { const [d, c] = v.toFixed(2).split('.'); return [ '$' + Number(d).toLocaleString('en-US'), '.' + c ]; };
  const T = reduced ? { end: 900 } : { end: 3900 }; let checked = false, t0 = performance.now();
  (function f(n) {
    const t = reduced ? 3000 : n - t0;
    // orb: appears, breathes, then gives way to the disc
    const oi = ease(seg(t, 150, 520)), oo = seg(t, 1450, 1700);
    orb.style.opacity = oi * (1 - oo); orb.style.transform = `scale(${(0.3 + 0.7 * oi) * (1 + 0.07 * Math.sin(t / 170)) * (1 - 0.5 * oo)})`;
    // "Sending" line comes in from a blur, leaves the same way
    const ti = seg(t, 350, 700), to = seg(t, 1450, 1650); txt.style.opacity = ti * (1 - to); txt.style.filter = `blur(${(1 - ti) * 6 + to * 6}px)`;
    // edge light: flows down from the top, wraps the panel, gathers at the bottom edge, fades
    const A = io(seg(t, 380, 1250)), B = io(seg(t, 1350, 2050));
    glow.style.setProperty('--b', (-30 + 130 * A) + '%'); glow.style.setProperty('--a', (-30 + 92 * B) + '%');
    glow.style.opacity = seg(t, 380, 700) * (1 - seg(t, 2250, 2900)) * (0.88 + 0.12 * Math.sin(t / 140));
    // disc + amount counting up, then the check
    const di = ease(seg(t, 1550, 1850)); disc.style.opacity = di; disc.style.transform = `scale(${0.6 + 0.4 * di + (checked ? 0.06 * Math.sin(Math.PI * seg(t, 2300, 2550)) : 0)})`;
    const ai = seg(t, 1600, 1850); amt.style.opacity = ai; amt.style.filter = `blur(${(1 - ai) * 5}px)`;
    const [d, c] = fmt(132.12 * ease(seg(t, 1650, 2300))); amt.firstElementChild.textContent = d; amt.lastElementChild.textContent = c;
    if (t >= 2300 && !checked) { checked = true; disc.innerHTML = '<span class="pck"></span>'; }
    const pd = ease(seg(t, 2400, 2750)); done.style.opacity = pd; done.style.transform = `translateY(${(1 - pd) * 8}px)`;
    if (t < T.end && !reduced) requestAnimationFrame(f);
    else setTimeout(() => { closeSheet(); S.paid = true; setTimeout(() => render(true), 360); }, reduced ? 900 : 0);
  })(t0);
}
function proofSheet() {""")
R("if (P.s === 'proposal') countUp($('amt'), 132.12);", "if (P.s === 'proposal' && !S.paid) countUp($('amt'), 132.12);")
pathlib.Path('app5.src.html').write_text(s); print('ok')
