import pathlib
here = pathlib.Path(__file__).parent
s = (here / 'proto7.src.html').read_text()
def R(a, b, n=1):
    global s
    assert s.count(a) >= 1, a[:80]
    s = s.replace(a, b) if n == 0 else s.replace(a, b, n)
R('Onb-7', 'Onb-8', 0)
R('A clickable phone prototype of a calm customer onboarding', 'A clickable phone prototype of an easy, large-type customer onboarding built for any age')
# ---- colours and sizes ----
R('--mut: #8D8894; --dim: #6A6572;', '--mut: #A19CA8; --dim: #A39EAB;')
R('--mut: #6E6A76; --dim: #A29EAA;', '--mut: #66626E; --dim: #6B6773;')
R('.top { position: absolute; left: 0; right: 0; height: 44px;', '.top { position: absolute; left: 0; right: 0; height: 52px;')
R('.back { position: absolute; left: 14px; width: 36px; height: 36px; border-radius: 18px; display: flex; align-items: center; justify-content: center;',
  '.back { position: absolute; left: 14px; height: 44px; padding: 0 16px 0 10px; gap: 4px; border-radius: 22px; font-size: 16px; font-weight: 700; display: flex; align-items: center; justify-content: center;')
R('.dash { display: flex; gap: 5px; transition: opacity 300ms; }', '.prog { display: flex; flex-direction: column; align-items: center; gap: 6px; transition: opacity 300ms; } .stepl { font-size: 15px; font-weight: 700; color: var(--mut); }\n.dash { display: flex; gap: 5px; }')
R('.sub { margin-top: 10px; font-size: 15px; line-height: 21px;', '.sub { margin-top: 10px; font-size: 17px; line-height: 24px;')
R('display: flex; align-items: center; gap: 10px; padding: 0 16px; font-size: 16px; font-weight: 600; cursor: text; }', 'display: flex; align-items: center; gap: 10px; padding: 0 16px; font-size: 18px; font-weight: 600; cursor: text; }')
R('.field.task { align-items: flex-start; padding: 15px 16px; min-height: 80px; line-height: 23px; }', '.field.task { align-items: flex-start; padding: 16px; min-height: 60px; line-height: 25px; }')
R('.opt { height: 54px;', '.opt { min-height: 58px;'); R('padding: 0 18px; font-size: 16px; font-weight: 700; cursor: pointer;', 'padding: 0 18px; font-size: 18px; font-weight: 700; cursor: pointer;')
R('.sug.on { height: 58px; opacity: 1; }', '.sug.on { height: 64px; opacity: 1; }')
R('.sug .a { font-size: 15px; font-weight: 700; } .sug .b { font-size: 12.5px;', '.sug .a { font-size: 17px; font-weight: 700; } .sug .b { font-size: 15px;')
R('.link { margin-top: 14px; text-align: center; font-size: 14px; font-weight: 700; color: #8B5CF6;', '.link { margin-top: 10px; min-height: 44px; display: flex; align-items: center; justify-content: center; text-align: center; font-size: 16px; font-weight: 700; color: #6D28D9;')
R('.pill { height: 54px;', '.pill { height: 58px;'); R('font-size: 16px; font-weight: 700; cursor: pointer; transition: opacity 260ms', 'font-size: 18px; font-weight: 700; cursor: pointer; transition: opacity 260ms')
R('.pill:active { transform: scale(0.98); } .pill.off { opacity: 0.5; pointer-events: none; }', '.pill:active { transform: scale(0.98); } .pill.off { opacity: 0.45; }')
R('.foot { margin-top: 12px; height: 40px;', '.foot { margin-top: 8px; height: 48px;'); R('font-size: 14px; font-weight: 500; color: var(--mut); }\n.foot b', 'font-size: 16px; font-weight: 500; color: var(--mut); }\n.foot b')
R('.tile .ex { position: absolute; left: 7px; bottom: 7px; font-size: 10.5px;', '.tile .ex { position: absolute; left: 7px; bottom: 7px; font-size: 12px;')
R('#status { position: absolute; left: 0; right: 0; text-align: center; font-size: 15px;', '#status { position: absolute; left: 0; right: 0; text-align: center; font-size: 18px;')
R('.hid { position: absolute; opacity: 0; width: 1px; height: 1px; left: -10px; }', '''.hid { position: absolute; opacity: 0; width: 1px; height: 1px; left: -10px; font-size: 16px; }
.exl { margin-top: 18px; font-size: 15px; font-weight: 700; color: var(--mut); text-align: center; }
.chips { margin-top: 10px; display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
.chip { min-height: 48px; border-radius: 14px; background: var(--opt); box-shadow: inset 0 0 0 1px var(--line); display: flex; align-items: center; gap: 9px; padding: 0 12px; font-size: 16px; font-weight: 700; cursor: pointer; transition: background 200ms, box-shadow 200ms; }
.chip svg { flex: none; color: #8B5CF6; } .chip.on { background: color-mix(in srgb, #8B5CF6 18%, var(--opt)); box-shadow: inset 0 0 0 1.5px #8B5CF6; }
.help { margin-top: 10px; font-size: 16px; line-height: 22px; font-weight: 600; text-align: center; color: var(--ink); height: 0; opacity: 0; overflow: hidden; transition: opacity 260ms, height 260ms; }
.help.on { height: 24px; opacity: 1; }
.exl.hot { color: var(--ink); font-size: 16px; } html.compact .wsub { display: none; }
[role=button]:focus-visible, .chip:focus-visible { outline: 3px solid #8B5CF6; outline-offset: 2px; }''')
R('html.va .link { color: #C4B5FD; }', 'html.va .link { color: #C4B5FD; }\n.foot b { min-height: 44px; display: inline-flex; align-items: center; }')
# ---- markup ----
R('<path d="M15 5l-7 7 7 7"/></svg></div><div class="dash" id="dash"></div></div>', '<path d="M15 5l-7 7 7 7"/></svg><span>Back</span></div><div class="prog" id="prog"><div class="stepl" id="stepl"></div><div class="dash" id="dash"></div></div></div>')
R('<div class="ctl" data-in><div class="field task" id="taskTap"><span id="taskShow"></span></div></div>',
  '<div class="ctl" data-in><div class="field task" id="taskTap"><span id="taskShow"></span></div></div>\n    <div data-in><div class="exl" id="exl">Or tap an example</div><div class="chips" id="chips"></div></div>')
R('<div class="sub" data-in>Describe what needs doing.', '<div class="sub wsub" data-in>Describe what needs doing.')
R("$('codeSub').textContent = `Six-digit code sent to ${fmtPhone(state.phone)}`;", "$('codeSub').textContent = `We texted a code to ${fmtPhone(state.phone)}.`;")
R('<div class="pill off" id="taskGo">Describe your task</div>', '<div class="pill off" id="taskGo">Continue</div>')
R('<div class="ctl opts" data-in id="whenOpts"></div>', '<div class="sub" data-in>Pick one.</div>\n    <div class="ctl" data-in><div class="opts" id="whenOpts"></div><div class="help">Tap one of the choices above.</div></div>')
R('<div class="link" id="photoEx">Use example photos</div></div>', '<div class="link" id="photoEx">Use example photos</div><div class="help">Add a photo, or tap Skip for now.</div></div>')
R('<div class="sub" data-in>Your service address.</div>', '<div class="sub" data-in>The address where the work happens.</div>')
R('<div class="link" id="addrEx">Use an example address</div></div>', '<div class="link" id="addrEx">Use an example address</div><div class="help">Type your street, city or ZIP code.</div></div>')
R('<div class="link" id="phoneEx">Use an example number</div></div>', '<div class="link" id="phoneEx">Use an example number</div><div class="help">Type the 10 digits of your number.</div></div>')
R('<div class="link" id="codeEx">Use the example code</div></div>', '<div class="link" id="codeEx">Use the example code</div><div class="help">Type the 6 numbers from the text message.</div></div>')
R('<div class="sub" data-in id="codeSub">Six-digit code</div>', '<div class="sub" data-in id="codeSub">We texted you a 6-digit code.</div>')
R('<div id="status">Verifying…</div>', '<div id="status">Checking your code…</div>')
# ---- layout: welcome gets a shorter orb zone so the examples fit ----
R("const WEL = 40;\nconst paneTop = () =>", "const WT = () => Math.min(180, Hd * 0.21);\nconst paneTop = () =>")
R("p.style.top = paneTop() + (p.id === 'p-welcome' ? WEL : 0) + 'px';", "p.style.top = (p.id === 'p-welcome' ? topY() + WT() : paneTop()) + 'px';")
R("const topY = () => (framed ? 47 : insetTop) + 44;", "const topY = () => (framed ? 47 : insetTop) + 52;")
R("if (screen === 'welcome') return { y: paneTop() + WEL - 12 - 65, d: 130 };", "if (screen === 'welcome') return { y: topY() + WT() / 2 + 2, d: Math.min(130, WT() - 40) };")
R("$('status').style.top = Hd * 0.42 + 130 + 'px';", "$('status').style.top = Hd * 0.42 + 120 + 'px';")
R("Object.assign($('app').style, { height: Hd + 'px', transform: `scale(${s})` });", "Object.assign($('app').style, { height: Hd + 'px', transform: `scale(${s})` }); document.documentElement.classList.toggle('compact', Hd < 760);")
# ---- step label ----
R("const st = STEP[id]; $('dash').innerHTML = st === undefined ? '' : [0, 1, 2, 3].map(i => `<i class=\"${i <= st ? 'on' : ''}\"></i>`).join('');",
  "const st = STEP[id]; $('dash').innerHTML = st === undefined ? '' : [0, 1, 2, 3].map(i => `<i class=\"${i <= st ? 'on' : ''}\"></i>`).join(''); $('stepl').textContent = st === undefined ? '' : `Step ${st + 1} of 4`;\n  document.querySelectorAll('.help.on').forEach(h => h.classList.remove('on')); $('exl').textContent = 'Or tap an example'; $('exl').classList.remove('hot');")
R("$('dash').style.opacity = 0; $('back').style.opacity = 0;", "$('prog').style.opacity = 0; $('back').style.opacity = 0;")
R("$('dash').style.opacity = 1; $('status').style.opacity = 0;", "$('prog').style.opacity = 1; $('status').style.opacity = 0; verifying = false; [...$('chips').children].forEach(c => c.classList.remove('on'));")
# ---- welcome: no cycling bubbles; four still example chips ----
R("if (id === 'welcome') { clearBubbles(); if (!state.task) { bubT = 0; cycle(); } } else { clearTimeout(bubT); clearBubbles(); }", "clearTimeout(bubT); clearBubbles();")
R("const EX = [\n  { t: 'Assemble a dresser that came flat-packed', h: 'Furniture assembly'", "const EX = [\n  { t: 'Assemble a dresser that came flat-packed', s: 'Assemble furniture', h: 'Furniture assembly'")
R("{ t: 'Move a couch up to the second floor', h:", "{ t: 'Move a couch up to the second floor', s: 'Move a couch', h:")
R("{ t: 'Deep clean my two-bedroom apartment', h:", "{ t: 'Deep clean my two-bedroom apartment', s: 'Deep cleaning', h:")
R("{ t: 'Rake and bag the leaves in my backyard', h:", "{ t: 'Rake and bag the leaves in my backyard', s: 'Yard cleanup', h:")
R("function pick(i) {\n  const e = EX[i]; state.ex = e;", "function pick(i) {\n  const e = EX[i]; state.ex = e; [...$('chips').children].forEach((c, j) => c.classList.toggle('on', j === i));")
R("if (state.ex && $('taskIn').value !== state.ex.t) state.ex = null;", "if (state.ex && !state.ex.t.startsWith($('taskIn').value)) { state.ex = null; [...$('chips').children].forEach(c => c.classList.remove('on')); }")
R("$('taskTap').addEventListener('click',", "$('chips').innerHTML = EX.map((e, i) => `<div class=\"chip\" data-i=\"${i}\">${SV(e.i, 18)}${esc(e.s)}</div>`).join('');\n$('chips').addEventListener('click', e => { const c = e.target.closest('.chip'); if (c) pick(+c.dataset.i); });\n$('taskTap').addEventListener('click',")
# ---- a disabled button explains what to do instead of doing nothing ----
R("// ---- when ---", """// ---- a greyed button tells you what it needs --------------------------------------------------------------------------------
const FOCUS = { welcome: 'taskIn', where: 'addrIn', phone: 'phoneIn', code: 'codeIn' };
document.addEventListener('click', e => { const p = e.target.closest('.pill.off'); if (!p) return; e.stopPropagation(); e.preventDefault();
  const pane = document.querySelector('.pane.on'); if (!pane) return; const h = pane.querySelector('.help'), c = pane.querySelector('.ctl'); if (h) h.classList.add('on');
  if (screen === 'welcome') { $('exl').textContent = 'Type what you need, or tap an example.'; $('exl').classList.add('hot'); }
  if (c && !reduced) c.animate([{ transform: 'none' }, { transform: 'translateX(-7px)' }, { transform: 'translateX(6px)' }, { transform: 'translateX(-3px)' }, { transform: 'none' }], { duration: 380, easing: 'ease-out' });
  orb.nod(); const f = FOCUS[screen]; if (f) $(f).focus({ preventScroll: true }); }, true);
// keyboard and screen readers: every tappable thing is a button
function buttons() { document.querySelectorAll('.pill, .opt, .back, .chip, .sug, .link, .foot b, .tile.add').forEach(b => { if (!b.hasAttribute('role')) { b.setAttribute('role', 'button'); b.tabIndex = 0; } }); }
document.addEventListener('keydown', e => { if ((e.key === 'Enter' || e.key === ' ') && e.target.getAttribute && e.target.getAttribute('role') === 'button') { e.preventDefault(); e.target.click(); } });

// ---- when ---""")
# ---- the code checks itself once all six digits are in ----
R("if (d.length !== lastLen) orb.code(d.length); lastLen = d.length;", "if (d.length === 6 && lastLen < 6) setTimeout(() => { if (screen === 'code' && $('codeIn').value.length === 6) $('verify').click(); }, 650);\n  if (d.length !== lastLen) orb.code(d.length); lastLen = d.length;")
R("$('verify').addEventListener('click', () => {\n", "let verifying = false;\n$('verify').addEventListener('click', () => {\n  if (verifying) return; verifying = true;\n")
R("p.textContent = 'Verifying…';", "p.textContent = 'Checking…';")
# ---- the send: tap or swipe ----
R("label: 'Lift to send request', keepGoing: 'Keep going', releaseCaption: 'Release to send',", "label: 'Tap or swipe up to send', keepGoing: 'Keep going', releaseCaption: 'Let go to send',")
R("function drawTiles() {", "function drawTiles() { setTimeout(buttons, 0);")
R("setV(V); fit();", "buttons(); setV(V); fit();")
(here / 'proto8.src.html').write_text(s)

# ---- engine: the v6 component, with a tap fallback and larger text (founder unlock 2026-12-09) ----
e = (here / 'build6' / 'engine.html').read_text()
def E(a, b):
    global e
    assert a in e, a[:80]; e = e.replace(a, b)
E('<div id="title" class="c" style="font-size:13px', '<div id="title" class="c" style="font-size:15px')
E('<div id="to" class="c" style="font-size:14px', '<div id="to" class="c" style="font-size:16px')
E('<div id="ctx" class="c" style="font-size:14px', '<div id="ctx" class="c" style="font-size:16px')
E('<div id="cap1" class="c" style="font-size:12.5px', '<div id="cap1" class="c" style="font-size:15px')
E('<div id="cap2" class="c" style="font-size:12.5px', '<div id="cap2" class="c" style="font-size:15px')
E("justify-content:center;font-size:14px;font-weight:700;opacity:0\">Done", "justify-content:center;font-size:17px;font-weight:700;opacity:0\">Done")
E("txt(l, 45, y + 27, 13.5, 500,", "txt(l, 45, y + 27, 15.5, 500,"); E("txt(r, 348, y + 27, 13.5, 600,", "txt(r, 348, y + 27, 15.5, 600,")
E("txt(CFG.context, KX, DISC_Y + 94, 12.5,", "txt(CFG.context, KX, DISC_Y + 94, 15,")
E("txt(CFG.successLine, KX, DISC_Y + 124, 14,", "txt(CFG.successLine, KX, DISC_Y + 124, 16,")
E("""function liftNow(t) {
  if (st.drag) return st.lift;""", """function liftNow(t) {
  if (st.drag) return st.lift;
  if (st.auto) { const u = lin(t, st.auto, R_() ? 0.01 : 0.55);
    if (u >= 1 && st.mode === 'intro') { st.auto = 0; st.mode = 'paying'; st.tR = now(); st.tS = -9; post({ type: 'pay' }); return TRAVEL; }
    return TRAVEL * OUT(u); }""")
E("""const release = () => {
  if (!st.drag) return;
  const lift = st.lift; st.drag = null; st.pressed = false;""", """const tapSend = () => { if (st.mode !== 'intro' || !CFG.enabled || st.auto) return; st.drag = null; st.pressed = false; st.auto = now(); post({ type: 'armed' }); };
const release = () => {
  if (!st.drag) return;
  const lift = st.lift; st.drag = null; st.pressed = false;
  // a tap (no real lift, a short press) sends too: the pill rises by itself, so anyone can send without the gesture
  if (lift < 8 && now() - st.pressT < 0.6) { tapSend(); return; }""")
E("$('knob').addEventListener('pointerup', release);", """$('knob').setAttribute('role', 'button'); $('knob').tabIndex = 0; $('knob').setAttribute('aria-label', 'Send request');
$('knob').addEventListener('keydown', ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); tapSend(); } });
$('knob').addEventListener('pointerup', release);""")
(here / 'engine8.html').write_text(e)
print('ok')
