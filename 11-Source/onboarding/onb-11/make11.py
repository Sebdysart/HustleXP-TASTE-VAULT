import pathlib
here = pathlib.Path(__file__).parent
s = (here / 'proto10.src.html').read_text()
def R(a, b, n=1):
    global s
    assert a in s, a[:90]; s = s.replace(a, b) if n == 0 else s.replace(a, b, n)
R('Onb-10', 'Onb-11', 0)
CSS = '''<style id="r11">
.help.on { height: auto; } .help.warn, html.vc .help.warn { color: #FCA5A5; }
.facts { margin-top: 18px; display: flex; flex-direction: column; gap: 10px; }
.fact { display: flex; gap: 12px; align-items: flex-start; font-size: 15px; line-height: 21px; color: var(--mut); text-align: left; } .fact svg { flex: none; color: var(--ink); margin-top: 1px; }
.consent { display: flex; gap: 12px; margin-top: 14px; font-size: 15px; line-height: 21px; color: var(--mut); cursor: pointer; min-height: 44px; align-items: flex-start; text-align: left; }
.consent .cb { flex: none; width: 24px; height: 24px; border-radius: 7px; box-shadow: inset 0 0 0 1.5px #55585E; position: relative; }
.consent.on .cb { background: #F5F5F7; box-shadow: none; } .consent.on .cb::after { content: ''; position: absolute; left: 8px; top: 4px; width: 6px; height: 11px; border: solid #111114; border-width: 0 2px 2px 0; transform: rotate(45deg); }
#p-chat { padding-top: 26px; }
.msgs { flex: 1; min-height: 0; overflow: hidden; display: flex; flex-direction: column; justify-content: flex-end; gap: 8px; padding-bottom: 12px; }
.m { max-width: 84%; padding: 12px 15px; border-radius: 20px; font-size: 17px; line-height: 23px; font-weight: 500; flex: none; }
.m.bot { align-self: flex-start; background: #25282C; color: #F5F5F7; border-bottom-left-radius: 6px; }
.m.me { align-self: flex-end; background: #F5F5F7; color: #111114; border-bottom-right-radius: 6px; font-weight: 600; }
.m.dots span { display: inline-block; width: 7px; height: 7px; border-radius: 4px; margin: 0 2px; background: #8E8E94; animation: dot 1s infinite; } .m.dots span:nth-child(2) { animation-delay: .15s; } .m.dots span:nth-child(3) { animation-delay: .3s; }
@keyframes dot { 0%, 60%, 100% { opacity: .35; } 30% { opacity: 1; } }
.m.pics { padding: 6px; } .thumbs { display: flex; gap: 6px; } .thumbs i { width: 64px; height: 64px; border-radius: 14px; background-size: cover; background-position: center; }
.sum { min-width: 230px; } .sum div { display: flex; justify-content: space-between; gap: 14px; padding: 5px 0; } .sum span { color: #A4A4AA; } .sum b { font-weight: 600; text-align: right; }
.dock { display: flex; flex-direction: column; gap: 8px; }
.qr { min-height: 52px; border-radius: 16px; background: #222529; color: #F5F5F7; display: flex; align-items: center; gap: 12px; padding: 0 18px; font-size: 17px; font-weight: 700; cursor: pointer; }
.qr.pri { background: #F5F5F7; color: #111114; justify-content: center; }
.composer { margin-top: 2px; display: flex; gap: 8px; }
.cin { flex: 1; min-height: 52px; border: 0; outline: 0; border-radius: 16px; background: #25282C; color: #F5F5F7; padding: 0 16px; font: inherit; font-size: 17px; font-weight: 500; }
.cin::placeholder { color: #9C9CA2; }
.send { flex: none; width: 52px; height: 52px; border-radius: 26px; background: #F5F5F7; color: #111114; display: flex; align-items: center; justify-content: center; cursor: pointer; }
#markHero { position: absolute; left: 45.6px; top: 45.6px; width: 148.8px; height: 148.8px; object-fit: contain; display: none; filter: drop-shadow(0 14px 26px rgba(124,58,237,0.45)); pointer-events: none; }
#markHero.sleep { animation: breathe 2.4s ease-in-out infinite; } @keyframes breathe { 50% { opacity: .55; transform: scale(.94); } }
.segl { font-size: 12px; font-weight: 700; color: #6E6A75; margin: 12px 0 -8px; }
#segp button { padding: 6px 9px; }
html.compact .csub { display: none; }
</style>'''
R('</head>', CSS + '\n</head>')
# ---- switches: lock C; intake and hero instead ----
R('<div class="seg" id="seg"><button data-v="a">A · Dark top</button><button data-v="b">B · Light top</button><button data-v="c">C · Dark mode</button></div></div>',
  '<div class="segl">Intake</div><div class="seg" id="seg"><button data-i="steps">Steps</button><button data-i="chat">Chat</button></div><div class="segl">Hero</div><div class="seg"><button data-h="orb">Orb</button><button data-h="faceless">Faceless</button><button data-h="mark">Bolt mark</button></div></div>')
R('<div class="seg" id="segp"><button data-v="a">A</button><button data-v="b">B</button><button data-v="c">C</button></div>',
  '<div class="seg" id="segp"><button data-i="steps">Steps</button><button data-i="chat">Chat</button><button data-h="orb">Orb</button><button data-h="faceless">Plain</button><button data-h="mark">Bolt</button></div>')
R("let V = (location.search.match(/[?&]v=([abc])/) || [0, 'a'])[1];", "let V = 'c';")
R("try { const m = localStorage.getItem('onb7v'); if (m && !/[?&]v=/.test(location.search)) V = m; } catch (e) { /* no storage */ }", "")
R("document.querySelectorAll('[data-v]').forEach(b => b.addEventListener('click', () => setV(b.dataset.v)));", "")
# ---- hero: orb, faceless orb, or the bolt mark ----
R('<canvas id="orb" aria-label="The HustleXP helper. Tap it."></canvas>', '<canvas id="orb" aria-label="The HustleXP helper. Tap it."></canvas><img id="markHero" src="__MARK__" alt="">')
R("window.__orb = orb;", """const ORB = orb; if (!ORB.face) ORB.face = () => {};
let HERO = (location.search.match(/[?&]hero=(orb|faceless|mark)/) || [0, ''])[1], INTAKE = (location.search.match(/[?&]intake=(steps|chat)/) || [0, ''])[1];
try { HERO = HERO || localStorage.getItem('onb11h') || 'orb'; INTAKE = INTAKE || localStorage.getItem('onb11i') || 'steps'; } catch (e) { HERO = HERO || 'orb'; INTAKE = INTAKE || 'steps'; }
const MK = { hop: [{ transform: 'none' }, { transform: 'translateY(-16px) scale(1.06)', offset: 0.4 }, { transform: 'none' }], nod: [{ transform: 'none' }, { transform: 'scale(0.95, 1.05)', offset: 0.4 }, { transform: 'none' }],
  win: [{ transform: 'none' }, { transform: 'scale(1.16) rotate(-8deg)', offset: 0.45 }, { transform: 'none' }] };
function mark(kind) { if (HERO !== 'mark' || reduced) return; $('markHero').animate(MK[kind], { duration: kind === 'nod' ? 360 : 560, easing: 'cubic-bezier(0.34,1.4,0.5,1)' }); }
orb = { set(st) { ORB.set(st); $('markHero').classList.toggle('sleep', st === 'verify'); mark(st === 'happy' || st === 'done' ? 'win' : 'nod'); }, cheer() { ORB.cheer(); mark('hop'); }, nod() { ORB.nod(); mark('nod'); },
  code(n) { ORB.code(n); if (n) mark('nod'); }, talk: o => ORB.talk(o), look: (x, y) => ORB.look(x, y), hop: k => ORB.hop(k), dark: o => ORB.dark(o), get state() { return ORB.state; } };
function setHero(h) { HERO = h; try { localStorage.setItem('onb11h', h); } catch (e) { /* no storage */ } ORB.face(h !== 'faceless'); $('orb').style.visibility = h === 'mark' ? 'hidden' : 'visible'; $('markHero').style.display = h === 'mark' ? 'block' : 'none';
  document.querySelectorAll('[data-h]').forEach(b => b.classList.toggle('on', b.dataset.h === h)); }
function setIntake(i) { INTAKE = i; try { localStorage.setItem('onb11i', i); } catch (e) { /* no storage */ } document.querySelectorAll('[data-i]').forEach(b => b.classList.toggle('on', b.dataset.i === i)); }
document.querySelectorAll('[data-h]').forEach(b => b.addEventListener('click', () => setHero(b.dataset.h)));
document.querySelectorAll('[data-i]').forEach(b => b.addEventListener('click', () => { setIntake(b.dataset.i); restart(); }));
window.__orb = orb;""")
# ---- layout for the chat screen and the send ----
R("p.style.top = (p.id === 'p-welcome' ? topY() + WT() : paneTop()) + 'px';", "p.style.top = (p.id === 'p-welcome' ? topY() + WT() : p.id === 'p-chat' ? topY() + CH : paneTop()) + 'px';")
R("const TOPH = () =>", "const CH = 128;\nconst TOPH = () =>")
R("if (screen === 'welcome') return { y: topY() + WT() / 2 - 6, d: Math.min(141, (WT() - 44) * 0.8) };",
  "if (screen === 'welcome') return { y: topY() + WT() / 2 - 6, d: Math.min(141, (WT() - 44) * 0.8) };\n  if (screen === 'chat') return { y: topY() + CH / 2 - 4, d: 88 };")
R("$('sheet').style.top = (screen === 'verify' ? Hd + 40 : screen === 'welcome' ? topY() + WT() : paneTop()) + 'px';",
  "$('sheet').style.top = (screen === 'verify' || screen === 'sending' ? Hd + 40 : screen === 'welcome' ? topY() + WT() : screen === 'chat' ? topY() + CH : paneTop()) + 'px';")
R("if (screen === 'verify') return { y: Hd * 0.42, d: 136 };", "if (screen === 'verify') return { y: Hd * 0.42, d: 136 };\n  if (screen === 'sending') return { y: t + TOPH() * 0.5 - 6, d: 120 };")
# ---- order: scope, then account, then address ----
R("const ORDER = ['welcome', 'when', 'photos', 'where', 'save', 'phone', 'code'];", "")
R("const STEP = { when: 0, photos: 1, where: 2, save: 3, phone: 3, code: 3 };", "const STEPS = { steps: [{ when: 0, photos: 1, save: 2, phone: 2, code: 2, where: 3 }, 4], chat: [{ chat: 0, save: 1, phone: 1, code: 1, where: 2 }, 3] };")
R("const MOOD = { welcome: 'idle', when: 'ask', photos: 'ask', where: 'ask', save: 'happy', phone: 'listen', code: 'code' };", "const MOOD = { welcome: 'idle', when: 'ask', photos: 'ask', chat: 'listen', where: 'ask', save: 'happy', phone: 'listen', code: 'code' };")
R("const st = STEP[id]; $('dash').innerHTML = st === undefined ? '' : [0, 1, 2, 3].map(i => `<i class=\"${i <= st ? 'on' : ''}\"></i>`).join(''); $('stepl').textContent = st === undefined ? '' : `Step ${st + 1} of 4`;",
  "const [SM, TOT] = STEPS[INTAKE], st = SM[id]; $('dash').innerHTML = st === undefined ? '' : [...Array(TOT)].map((_, i) => `<i class=\"${i <= st ? 'on' : ''}\"></i>`).join(''); $('stepl').textContent = st === undefined ? '' : `Step ${st + 1} of ${TOT}`;\n  if (id === 'chat') chatStart();")
R("$('back').addEventListener('click', () => { const i = ORDER.indexOf(screen); if (i > 0) show(screen === 'phone' ? 'save' : ORDER[i - 1], true); });",
  "const scopeEnd = () => INTAKE === 'chat' ? 'chat' : 'photos';\nconst BACK = { when: 'welcome', chat: 'welcome', photos: 'when', save: scopeEnd, phone: 'save', code: 'phone', where: scopeEnd };\n$('back').addEventListener('click', () => { const b = BACK[screen]; if (b) show(typeof b === 'function' ? b() : b, true); });\nconst afterScope = () => show(state.verified ? 'where' : 'save');")
R("$('photoGo').addEventListener('click', () => show('where'));", "$('photoGo').addEventListener('click', afterScope);")
R("$('photoSkip').addEventListener('click', () => { state.photos = []; show('where'); });", "$('photoSkip').addEventListener('click', () => { state.photos = []; afterScope(); });")
R("const useAddr = () => { state.where = $('addrIn').value.trim(); $('addrIn').blur(); orb.cheer(); setTimeout(() => show('save'), 260); };",
  """const useAddr = () => { if (screen !== 'where') return; state.where = $('addrIn').value.trim(); $('addrIn').blur(); orb.cheer();
  const cur = $('p-where'); [...cur.querySelectorAll('[data-in]')].forEach((k, i) => k.animate([{ opacity: 1 }, { opacity: 0, transform: 'translateY(10px)' }], { duration: 260, delay: i * 25, fill: 'forwards' }));
  $('prog').style.opacity = 0; $('back').style.opacity = 0; screen = 'sending'; place(false); setTimeout(() => { O.fly = performance.now(); }, 380); setTimeout(review, 760); };""")
# ---- the code check now leads to the address ----
R("setTimeout(() => { O.fly = performance.now(); }, 3300);\n", "")
R("setTimeout(() => { review(); setTimeout(() => { p.classList.remove('lit'); p.textContent = 'Verify code'; $('footfx').style.opacity = 0; }, 600); }, 3700);",
  "setTimeout(() => { state.verified = true; p.classList.remove('lit'); p.textContent = 'Verify code'; $('footfx').style.opacity = 0; verifying = false; $('prog').style.opacity = 1; $('back').style.opacity = 1;\n    const on = document.querySelector('.pane.on'); if (on) on.classList.remove('on'); show('where'); }, 3300);")
# ---- not offered yet ----
R("$('taskGo').addEventListener('click', () => { $('taskIn').blur(); show('when'); });", """const NOPE = [[/plumb|pipe|faucet|toilet|drain|water heater|sewer/i, "Plumbing isn't offered yet."], [/electric|wiring|outlet|breaker|light switch|circuit/i, "Electrical work isn't offered yet."],
  [/babysit|nanny|child ?care|pet ?sit|dog ?walk|walk my dog|elder|senior care|caregiv/i, "Caring for people or pets isn't offered."], [/truck|haul away|haul it|deliver|tow |towing|dump run/i, "Businesses can't bring a vehicle. Moving and loading labor is fine."]];
function nope(t) { const i = NOPE.findIndex(([r]) => r.test(t)); return i < 0 ? '' : NOPE[i][1] + (i < 3 ? ' Try something else, like cleaning or furniture assembly.' : ''); }
$('taskGo').addEventListener('click', () => { const n = nope(state.task), h = $('p-welcome').querySelector('.help');
  if (n) { h.textContent = n; h.classList.add('on', 'warn'); orb.nod(); if (!reduced) $('p-welcome').querySelector('.ctl').animate([{ transform: 'none' }, { transform: 'translateX(-7px)' }, { transform: 'translateX(6px)' }, { transform: 'none' }], { duration: 360 }); return; }
  $('taskIn').blur(); show(INTAKE === 'chat' ? 'chat' : 'when'); });""")
R("if (screen === 'welcome') showEx();", "if (screen === 'welcome') { showEx(); h.textContent = 'Type what you need, or tap an example.'; h.classList.remove('warn'); }")
R("$('taskIn').addEventListener('input', () => {", "$('taskIn').addEventListener('input', () => { const wh = $('p-welcome').querySelector('.help'); if (wh.classList.contains('warn')) { wh.classList.remove('on', 'warn'); }")
# ---- welcome help element text default ----
assert '<div class="ctl" data-in><div class="field task" id="taskTap"><span id="taskShow"></span></div><div class="help">Type what you need, or tap an example.</div></div>' in s
# ---- where: what a quote includes, and the insurance line ----
R('<div class="sub" data-in>The address where the work happens.</div>', '<div class="sub csub" data-in>The address where the work happens.</div>')
R('<div class="link" id="addrEx">Use an example address</div><div class="help">Type your street, city or ZIP code.</div></div>',
  '''<div class="link" id="addrEx">Use an example address</div><div class="help">Type your street, city or ZIP code.</div></div>
    <div class="facts" data-in><div class="fact"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/></svg>Quotes show the business price, the HustleXP platform fee and tax before you pay.</div>
      <div class="fact"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>You can only pay businesses that have shown proof of insurance.</div></div>''')
R('<div data-in><div class="pill off" id="addrGo">Continue</div></div>', '<div data-in><div class="pill off" id="addrGo">Review request</div></div>')
# ---- save: Apple first ----
R('<div class="sub" data-in>Create an account to send it.</div>', '<div class="sub" data-in>Create an account to get quotes.</div>')
R('<div class="ctl opts" data-in>\n      <div class="opt" data-go="phone"><span class="l"><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M5 3h4',
  '<div class="ctl opts" data-in>\n      <div class="opt" data-go="phone"><span class="l"><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg>Continue with Apple</span></div>\n      <div class="opt" data-go="phone"><span class="l"><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M5 3h4')
# ---- phone: text-message consent (optional, unticked) ----
R('<div class="link" id="phoneEx">Use an example number</div><div class="help">Type the 10 digits of your number.</div></div>',
  '<div class="link" id="phoneEx">Use an example number</div><div class="help">Type the 10 digits of your number.</div>\n      <div class="consent" id="sms" role="checkbox" aria-checked="false" tabindex="0"><span class="cb"></span><span>Text me updates about my request. Msg &amp; data rates may apply. Reply STOP to opt out.</span></div></div>')
R('<div class="sub" data-in>Enter your U.S. phone number.</div>', '<div class="sub csub" data-in>We\'ll text you a code to sign in.</div>')
# ---- chat pane ----
R('<section class="pane" id="p-when">', '''<section class="pane" id="p-chat">
    <div class="msgs" id="msgs" aria-live="polite"></div>
    <div class="dock" id="dock"></div>
  </section>

  <section class="pane" id="p-when">''')
R("// ---- when ---", """// ---- chat intake: the orb asks the same things in a conversation ----------------------------------------------------------
let chatT = [], cur = { free: () => {} };
const ICAM = '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>', IPLUS = '<path d="M12 5v14M5 12h14"/>', ISKIP = '<path d="M5 12h14M13 6l6 6-6 6"/>';
function chatReset() { chatT.forEach(clearTimeout); chatT = []; $('msgs').innerHTML = ''; $('dock').innerHTML = ''; cur.free = () => {}; }
function addMsg(cls, html) { const m = document.createElement('div'); m.className = 'm ' + cls; m.innerHTML = html; $('msgs').append(m);
  if (!reduced) m.animate([{ opacity: 0, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }], { duration: 280, easing: CB }); return m; }
function bot(html, wait = 0) { return new Promise(res => { chatT.push(setTimeout(() => { if (screen !== 'chat') return; const d = addMsg('bot dots', '<span></span><span></span><span></span>'); orb.talk(true);
  chatT.push(setTimeout(() => { d.className = 'm bot'; d.innerHTML = html; orb.talk(false); res(); }, reduced ? 0 : 700)); }, reduced ? 0 : wait)); }); }
function me(t) { addMsg('me', esc(t)); }
function dock(items, composer = true) {
  $('dock').innerHTML = items.map((it, i) => `<div class="qr${it.pri ? ' pri' : ''}" role="button" tabindex="0" data-k="${i}">${it.icon ? SV(it.icon, 18) : ''}${esc(it.t)}</div>`).join('') +
    (composer ? `<div class="composer"><input class="cin" id="cin" placeholder="Or type a reply" aria-label="Type a reply"><div class="send" id="csend" role="button" tabindex="0" aria-label="Send">${SV('<path d="M12 19V5M5 12l7-7 7 7"/>', 20)}</div></div>` : '');
  $('dock').querySelectorAll('.qr').forEach(q => { q.onclick = () => items[+q.dataset.k].go(); });
  const cin = $('cin'); if (cin) { const go = () => { const v = cin.value.trim(); if (v) cur.free(v); }; $('csend').onclick = go; cin.onkeydown = e => { if (e.key === 'Enter') go(); }; }
  if (!reduced) [...$('dock').children].forEach((c, i) => c.animate([{ opacity: 0, transform: 'translateY(10px)' }, { opacity: 1, transform: 'none' }], { duration: 320, delay: i * 50, easing: CB, fill: 'backwards' })); }
async function chatStart() { chatReset(); await bot(`Got it: ${esc(state.task)}.`, 350); await bot('When do you need it done?', 120); askWhen(); }
function askWhen() { cur.free = v => answerWhen(v); dock(WHEN.map(([t, ic]) => ({ t, icon: ic, go: () => answerWhen(t) }))); }
async function answerWhen(t) { state.when = t; me(t); dock([], false); orb.cheer(); await bot('Want to add photos? They help businesses see the job.', 300); askPhotos(); }
function askPhotos() { cur.free = v => { me(v); dock([], false); summary(); };
  dock([{ t: 'Use example photos', icon: ICAM, go: () => { state.photos = PH[photoSet()].map(url => ({ url, ex: true })); showPics(); } }, { t: 'Add my own photos', icon: IPLUS, go: () => $('fileIn').click() },
    { t: 'Skip photos', icon: ISKIP, go: () => { state.photos = []; me('Skip photos'); dock([], false); summary(); } }]); }
function showPics() { addMsg('me pics', `<div class="thumbs">${state.photos.map(p => `<i style="background-image:url('${p.url}')"></i>`).join('')}</div>`); dock([], false); orb.cheer(); summary(); }
async function summary() { const n = state.photos.length;
  await bot(`Here's your request:<div class="sum"><div><span>Job</span><b>${esc(state.task)}</b></div><div><span>When</span><b>${esc(state.when)}</b></div><div><span>Photos</span><b>${n ? n + ' added' : 'None'}</b></div></div>`, 300);
  await bot('Does that look right?', 120); cur.free = v => { me(v); dock([], false); fixIt(); };
  dock([{ t: 'Yes, save my request', pri: true, go: () => { me('Yes, save my request'); dock([], false); orb.cheer(); chatT.push(setTimeout(afterScope, 600)); } }, { t: 'Change something', go: () => { me('Change something'); dock([], false); fixIt(); } }], false); }
async function fixIt() { await bot('No problem. When do you need it done?', 300); askWhen(); }

// ---- when ---""")
R("$('fileIn').addEventListener('change', e => { addPhotos(", "$('fileIn').addEventListener('change', e => { if (screen === 'chat') { const l = [...e.target.files].filter(f => f.type.startsWith('image/')).slice(0, 3).map(f => ({ url: URL.createObjectURL(f) })); e.target.value = ''; if (l.length) { state.photos = l; showPics(); } return; } addPhotos(")
R("$('sms')", "$('sms')") if "$('sms')" in s else None
R("// ---- a greyed button tells you what it needs", "$('sms').addEventListener('click', () => { const on = $('sms').classList.toggle('on'); $('sms').setAttribute('aria-checked', on); });\n// ---- a greyed button tells you what it needs")
# ---- restart resets the new state ----
R("verifying = false; [...$('chips').children]", "verifying = false; state.verified = false; chatReset(); $('sms').classList.remove('on'); $('p-welcome').querySelector('.help').classList.remove('on', 'warn'); [...$('chips').children]")
R("buttons(); setV(V); fit();", "buttons(); setV(V); setHero(HERO); setIntake(INTAKE); fit();")

# ================= fix pass (critic, filtered through the Keep Register) =================
R('</head>', """<style id="r11fix">
html.vc .field, html.vc .tile, html.vc .box, html.vc .cin { background: #2A2D31; } html.vc .pill.off { background: #222529; color: #94949A; }
.recap { margin-top: 14px; background: #25282C; border-radius: 14px; padding: 4px 6px 4px 14px; display: flex; gap: 10px; align-items: center; font-size: 15px; line-height: 21px; text-align: left; }
.recap b { font-weight: 600; flex: 1; } .recap .ed { min-height: 44px; display: flex; align-items: center; padding: 0 10px; font-weight: 700; cursor: pointer; }
.excap { margin-top: 10px; font-size: 15px; color: var(--mut); text-align: center; }
.tlinks { display: flex; justify-content: center; gap: 28px; } .tlinks b { min-height: 44px; display: flex; align-items: center; font-size: 15px; font-weight: 600; color: var(--mut); cursor: pointer; }
html.compact .wsub { display: block; }
</style>
</head>""")
R("function renderTask() { const v = $('taskIn').value;", "function renderTask() { const v = $('taskIn').value; const nv = v.trim().length >= 6 ? nope(v) : '', wh = $('p-welcome').querySelector('.help');\n  if (nv) { wh.textContent = nv; wh.classList.add('on', 'warn'); } else if (wh.classList.contains('warn')) wh.classList.remove('on', 'warn');")
R("$('taskGo').classList.toggle('off', v.trim().length < 6); }", "$('taskGo').classList.toggle('off', v.trim().length < 6 || !!nv); }")
R("if (screen === 'welcome') { showEx(); h.textContent = 'Type what you need, or tap an example.'; h.classList.remove('warn'); }",
  "if (screen === 'welcome') { const nv = nope(state.task); if (nv) { h.textContent = nv; h.classList.add('warn'); } else { showEx(); h.textContent = 'Type what you need, or tap an example.'; h.classList.remove('warn'); } }")
R("const NOPE = [", "var NOPE = [")
R("Text me updates about my request. Msg &amp; data rates may apply. Reply STOP to opt out.", "Text me updates about my request from HustleXP. Msg frequency varies. Msg &amp; data rates may apply. Reply STOP to opt out, HELP for help.")
R("You can only pay businesses that have shown proof of insurance.</div></div>", """You can only pay businesses that have passed HustleXP verification, including proof of insurance.</div>
      <div class="fact"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4M8 11l2 2 4-4"/></svg>Every quote is reviewed by HustleXP before you see it.</div></div>""")
R("'<span class=\"ph\">Street, city or ZIP</span>'", "'<span class=\"ph\">Street address</span>'")
R("typeInto($('addrIn'), 'Redmond, WA 98052', showAddr, 45)", "typeInto($('addrIn'), '123 Example Ave NE, Redmond, WA 98052', showAddr, 28)")
R('<div class="help">Type your street, city or ZIP code.</div>', '<div class="help">Type your street address, including the city.</div>')
R('<div class="sub" data-in>Create an account to get quotes.</div>', '<div class="sub" data-in>Create an account to get quotes.</div>\n    <div class="recap" data-in id="recap"></div>')
R("if (id === 'chat') chatStart();", """if (id === 'chat') chatStart();
  if (id === 'save') { const r = $('recap'), n = state.photos.length; r.style.display = INTAKE === 'steps' ? '' : 'none';
    r.innerHTML = `<b>${esc(state.task)} · ${esc(state.when || "I'm flexible")} · ${n ? n + (n > 1 ? ' photos' : ' photo') : 'No photos'}</b><span class="ed" role="button" tabindex="0">Edit</span>`; r.querySelector('.ed').onclick = () => show('when', true); }""")
R("${u.ex ? '<span class=\"ex\">Example</span>' : ''}", "")
R('<div class="link" id="photoEx">Use example photos</div>', '<div class="excap" id="excap" style="display:none">Example photos</div><div class="link" id="photoEx">Use example photos</div>')
R("$('photoGo').classList.toggle('off', !p.length);", "$('photoGo').classList.toggle('off', !p.length); $('excap').style.display = p.some(u => u.ex) ? '' : 'none';")
R('<div class="link" id="codeEx">Use the example code</div><div class="help">Type the 6 numbers from the text message.</div>',
  '<div class="link" id="codeEx">Use the example code</div><div class="help">Type the 6 numbers from the text message.</div><div class="tlinks"><b id="resend" role="button" tabindex="0">Resend code</b><b data-go="phone" role="button" tabindex="0">Change number</b></div>')
R("$('codeEx').addEventListener('click',", "$('resend').addEventListener('click', () => { const h = $('p-code').querySelector('.help'); h.textContent = 'We sent a new code.'; h.classList.add('on'); orb.nod(); });\n$('codeEx').addEventListener('click',")
R("setTimeout(() => { $('status').style.opacity = 0; orb.set('done'); light.target = 0; }, 2300);", "setTimeout(() => { $('status').textContent = 'Code accepted'; orb.set('done'); light.target = 0; }, 2300);")
R("setTimeout(() => { state.verified = true;", "setTimeout(() => { $('status').style.opacity = 0; setTimeout(() => { $('status').textContent = 'Checking your code…'; }, 400); state.verified = true;")
R("setTimeout(() => { O.fly = performance.now(); }, 380); setTimeout(review, 760); };",
  "$('status').textContent = 'Sending your request…'; $('status').style.top = orbTarget().y + 78 + 'px'; $('status').style.opacity = 1;\n  setTimeout(() => { O.fly = performance.now(); }, 380); setTimeout(review, 760); setTimeout(() => { $('status').style.opacity = 0; setTimeout(() => { $('status').textContent = 'Checking your code…'; }, 400); }, 1100); };")
R("const WT = () => Hd < 760 ? Hd * 0.22 :", "const WT = () => Hd < 760 ? Hd * 0.19 :")

(here / 'proto11.src.html').write_text(s)
print('ok')
s = (here / 'proto11.src.html').read_text()
def R3(a, b, n=1):
    global s
    assert a in s, a[:80]; s = s.replace(a, b) if n == 0 else s.replace(a, b, n)
R3("const TOPH = () => Math.min(210, Hd * 0.26);", "const TOPH = () => Hd < 760 ? Hd * 0.17 : Math.min(210, Hd * 0.26);")
R3("return { y: t + TOPH() * 0.5 - 6, d: 120 };", "return { y: t + TOPH() * 0.5 - 6, d: Math.min(120, TOPH() - 34) };", 0)
R3("</head>", "<style>html.compact .facts { gap: 6px; margin-top: 12px; } html.compact .fact { line-height: 20px; } html.compact .sug.on { height: 58px; }</style>\n</head>")
(here / 'proto11.src.html').write_text(s)
print('compact ok')
