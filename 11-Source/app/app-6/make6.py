import pathlib
s = pathlib.Path('../app5/app5.src.html').read_text()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
R('(design preview, App-5)</title>', '(design preview, App-6)</title>')
R('Design preview · Core screens, round App-5', 'Design preview · Core screens, round App-6')
R('<a href="app4.html">App-4</a> ·', '<a href="app5.html">App-5</a> · <a href="app4.html">App-4</a> ·')
R("@media (prefers-reduced-motion", """/* ===== App-6: the pay moment's language on every screen ===== */
.amt .c, .pamt .c { color: #8A8494; } #bs.white .pamt .c { color: #8A8A91; }
.strk { position: relative; color: var(--mut); margin-right: 6px; } .strk::after { content: ''; position: absolute; left: -2px; right: -2px; top: 52%; height: 1.5px; background: currentColor; transform-origin: left; animation: strk 520ms 650ms cubic-bezier(0.2,0,0,1) both; }
@keyframes strk { from { transform: scaleX(0); } } .zero { animation: zin 420ms 1050ms cubic-bezier(0.2,0,0,1) both; } @keyframes zin { from { opacity: 0; filter: blur(5px); } }
@keyframes breathe { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.16); } }
html.sig .track .dots i.cur { background: radial-gradient(circle, #FFFFFF 0 28%, #E6B7FA 46%, #B69CFF 72%); box-shadow: 0 0 0 3px var(--base), 0 0 16px 5px rgba(182,156,255,0.5); animation: breathe 1.8s ease-in-out infinite; }
html.sig .pin { background: radial-gradient(circle, #FFFFFF 0 26%, #E6B7FA 44%, #B69CFF 70%); box-shadow: 0 0 22px 8px rgba(182,156,255,0.45), 0 0 0 16px rgba(182,156,255,0.08); animation: breathe 1.8s ease-in-out infinite; } html.sig .pin::after { display: none; }
.proc.dark { color: var(--ink); } .proc.dark .pglow { box-shadow: inset 0 0 22px 4px rgba(123,26,251,0.8), inset 0 0 70px 18px rgba(182,156,255,0.42), inset 0 0 150px 36px rgba(55,1,225,0.28); }
.proc.dark .pt2 { color: var(--mut); } .pdisc.w { background: #F5F5F7; } .pdisc.w .psp { border-color: rgba(11,12,14,0.18); border-top-color: #0B0C0E; } .pdisc.w .pck::after { border-color: #0B0C0E; }
.pjc { position: absolute; left: 24px; right: 24px; text-align: center; font-size: 30px; line-height: 34px; font-weight: 700; letter-spacing: -0.03em; opacity: 0; }
.proc.dark .pdone { color: var(--mut); } .proc.dark .pdone b { color: var(--ink); }
@media (prefers-reduced-motion""")
# proposal: grey cents, drawn strike
R('<div class="amt" id="amt"><sup>$</sup>132.12</div>', '<div class="amt" id="amt"><sup>$</sup>132<span class="c">.12</span></div>')
R('<s style="color:var(--mut);margin-right:6px">$9.00</s>$0.00', '<span class="strk">$9.00</span><span class="zero">$0.00</span>')
R("el.innerHTML = `<sup>$</sup>${(to * e).toFixed(2)}`;", "const [d, c] = (to * e).toFixed(2).split('.'); el.innerHTML = `<sup>$</sup>${d}<span class=\"c\">.${c}</span>`; el.style.filter = `blur(${(1 - Math.min(1, k * 2.2)) * 6}px)`;")
# entrances: blur-in instead of slide; task sheet slides only on first entry
R("items.forEach((el, i) => el.animate([{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }], { duration: 520, delay: i * 45, easing: E, fill: 'backwards' }));",
  "items.forEach((el, i) => el.animate([{ opacity: 0, filter: 'blur(6px)', transform: 'translateY(6px)' }, { opacity: 1, filter: 'blur(0)', transform: 'none' }], { duration: 560, delay: i * 55, easing: E, fill: 'backwards' }));")
R("""  if (P.s === 'task') { $('ush').animate([{ transform: 'translateY(60%)' }, { transform: 'none' }], { duration: 640, easing: E }); document.querySelector('.pin').animate""",
  """  if (P.s === 'task') { const first = lastS !== 'task'; lastS = 'task';
    [...document.querySelectorAll('.ush .scroll > *')].forEach((el, i) => el.animate([{ opacity: 0, filter: 'blur(6px)' }, { opacity: 1, filter: 'blur(0)' }], { duration: 520, delay: (first ? 260 : 0) + i * 50, easing: E, fill: 'backwards' }));
    document.querySelectorAll('.pair img, .strip img').forEach((im, i) => im.animate([{ filter: 'blur(14px) saturate(0.3) brightness(0.6)' }, { filter: 'none' }], { duration: 1000, delay: (first ? 500 : 200) + i * 160, easing: E, fill: 'backwards' }));
    document.querySelector('.mapchip').animate([{ opacity: 0, filter: 'blur(6px)', transform: 'translate(-50%, 6px)' }, { opacity: 1, filter: 'blur(0)', transform: 'translate(-50%, 0)' }], { duration: 480, delay: first ? 520 : 80, easing: E, fill: 'backwards' });
    if (!first) return; $('ush').animate([{ transform: 'translateY(60%)' }, { transform: 'none' }], { duration: 640, easing: E }); document.querySelector('.pin').animate""")
R("""document.querySelector('.mapchip').animate([{ opacity: 0, transform: 'translate(-50%, 8px)' }, { opacity: 1, transform: 'translate(-50%, 0)' }], { duration: 420, delay: 520, easing: E, fill: 'backwards' }); return; }""",
  "return; }\n  lastS = P.s;")
R("function render(anim) {", "let lastS = null;\nfunction render(anim) {")
# completion: same sequence as paying, contained in the code sheet, then the iridescent edge
R("""  $('match').onclick = () => { openSheet(`<div class="bsh">Read this code to the business</div><p class="body" style="margin-top:8px">Only share it if the work matches.</p><div class="code">482 913</div><div class="wait"><span class="spin"></span>Waiting for Business 236405 to enter it…</div>`);
    setTimeout(() => { closeSheet(); setTimeout(win, 360); }, reduced ? 500 : 2400); };""",
  """  $('match').onclick = codeSheet;""")
R("function proofSheet() {", r"""function codeSheet() {
  openSheet(`<div class="bsh">Read this code to the business</div><p class="body" style="margin-top:8px">Sharing it confirms the job and releases your payment.</p><div class="code" id="code">482 913</div><div class="wait" id="wait"><span class="spin"></span>Waiting for Business 236405 to enter it…</div>`);
  const bs = $('bs'), code = $('code'); bs.style.height = bs.offsetHeight + 'px'; bs.dataset.proc = 1;
  const pr = document.createElement('div'); pr.className = 'proc dark';
  const dTop = Math.max(24, Math.round((parseFloat(bs.style.height) - 172) / 2));
  pr.innerHTML = `<div class="pglow"></div><div class="pdisc w" style="top:${dTop}px"><span class="psp"></span></div><div class="pjc" style="top:${dTop + 72}px">Job complete</div>
    <div class="pdone" style="top:${dTop + 116}px"><div>$132.12 released to <b>Example Yard Co.</b></div><div class="pt2">You confirmed the agreed work</div></div>`;
  bs.appendChild(pr);
  const q = c => pr.querySelector(c), glow = q('.pglow'), disc = q('.pdisc'), jc = q('.pjc'), done = q('.pdone'), wait = $('wait');
  const cl = x => Math.max(0, Math.min(1, x)), seg = (t, a, b) => cl((t - a) / (b - a)), ease = k => 1 - Math.pow(1 - k, 3), io = k => k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
  let checked = false, busy = false; const t0 = performance.now(), END = 4700;
  (function f(n) {
    const t = reduced ? 4000 : n - t0;
    if (!bs.contains(pr) || (t > 400 && !bs.classList.contains('on'))) return;   // closed early
    // commitment light: wraps the panel while you read the code, brightens when it's entered, gathers at the bottom, fades
    const A = io(seg(t, 150, 1000)), B = io(seg(t, 2700, 3350));
    glow.style.setProperty('--b', (-30 + 130 * A) + '%'); glow.style.setProperty('--a', (-30 + 92 * B) + '%');
    glow.style.opacity = (0.45 + 0.55 * seg(t, 2350, 2650)) * seg(t, 150, 500) * (1 - seg(t, 3600, 4200)) * (0.86 + 0.14 * Math.sin(t / 160));
    // the code is entered: digits draw together into the disc
    const c = seg(t, 2400, 2780); code.style.opacity = 1 - c; code.style.filter = `blur(${c * 8}px)`; code.style.letterSpacing = `${0.06 - c * 0.3}em`; code.style.transform = `scale(${1 - 0.55 * ease(c)})`;
    if (t >= 2450 && !busy) { busy = true; [...bs.children].forEach(el => { if (el !== pr && el !== code) el.animate([{ opacity: 1, filter: 'blur(0)' }, { opacity: 0, filter: 'blur(6px)' }], { duration: 300, fill: 'forwards' }); }); }
    const di = ease(seg(t, 2600, 2900)); disc.style.opacity = di; disc.style.transform = `scale(${0.6 + 0.4 * di + (checked ? 0.06 * Math.sin(Math.PI * seg(t, 3250, 3500)) : 0)})`;
    if (t >= 3250 && !checked) { checked = true; disc.innerHTML = '<span class="pck"></span>'; }
    const ji = seg(t, 3300, 3650); jc.style.opacity = ji; jc.style.filter = `blur(${(1 - ji) * 6}px)`;
    const pd = ease(seg(t, 3450, 3800)); done.style.opacity = pd; done.style.transform = `translateY(${(1 - pd) * 8}px)`;
    if (t < END && !reduced) requestAnimationFrame(f);
    else setTimeout(() => { closeSheet(); setTimeout(win, 360); }, reduced ? 900 : 0);
  })(t0);
}
function proofSheet() {""")
# the win keeps only the iridescent edge in the HustleXP look (the check already happened in the sheet)
R("c.style.opacity = inn * out;", "c.style.opacity = P.g === 'on' ? 0 : inn * out;")
pathlib.Path('app6.src.html').write_text(s); print('ok')
