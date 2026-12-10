import pathlib
here = pathlib.Path(__file__).parent
s = (here / 'proto12.src.html').read_text()
def R(a, b, n=1):
    global s
    assert a in s, a[:90]; s = s.replace(a, b) if n == 0 else s.replace(a, b, n)
R('Onb-12', 'Onb-13', 0)
R("</head>", """<style id="r13">
#p-chat { padding-top: 6px; }
.msgs { justify-content: flex-start; overflow-y: auto; scrollbar-width: none; } .msgs::-webkit-scrollbar { display: none; }
.intro { flex: none; padding: 10px 0 18px; } .intro .h1 { margin: 0; } .intro .sub { margin-top: 10px; }
.offer { margin-top: 14px; display: flex; width: max-content; max-width: 100%; align-items: center; gap: 10px; min-height: 40px; padding: 8px 14px; border-radius: 14px; line-height: 20px; background: #222529; color: #F5F5F7; font-size: 15px; font-weight: 600; }
.offer svg { color: #F5F5F7; flex: none; }
.dock .qgrid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; } .dock .qgrid .qr { font-size: 16px; padding: 0 14px; gap: 10px; }
.topsign { position: absolute; right: 14px; height: 44px; display: flex; align-items: center; padding: 0 14px; border-radius: 22px; font-size: 16px; font-weight: 700; color: #F5F5F7; cursor: pointer; transition: opacity 300ms; }
html.va .link, .link { align-self: flex-start; }
.others { display: none; } .others.on { display: flex; }
.pane .fact.offerf svg { color: #F5F5F7; } .pane .fact.offerf { color: #F5F5F7; font-weight: 600; }
</style>
</head>""")
GIFT = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="8" width="17" height="4" rx="1"/><path d="M5 12v8h14v-8M12 8v12M12 8c-1.5-3-5-3.5-5-1.5S10 8 12 8zM12 8c1.5-3 5-3.5 5-1.5S14 8 12 8z"/></svg>'
# ---- 1. the chat is the first screen ----
R('<div class="dash" id="dash"></div></div></div>', '<div class="dash" id="dash"></div></div><div class="topsign" id="topSign" role="button" tabindex="0">Sign in</div></div>')
R("async function chatStart() { chatReset(); await bot(`Got it: ${esc(state.task)}.`, 350); await bot('When do you need it done?', 120); askWhen(); }",
  """function scrollMsgs() { requestAnimationFrame(() => { const m = $('msgs'); m.scrollTo({ top: m.scrollHeight, behavior: reduced ? 'auto' : 'smooth' }); }); }
const INTRO = `<div class="intro"><div class="h1">Your to-do list,<br>handled.</div><div class="sub">Get quotes from local businesses.</div><div class="offer">GIFT_No HustleXP platform fee on your first job.</div></div>`;
async function chatStart() { chatReset(); state.task = ''; state.ex = null; $('msgs').innerHTML = INTRO; await bot('What needs doing?', 250); askTask(); }
function askTask() { cur.free = v => takeTask(v); dock(EX.map(e => ({ t: e.s, icon: e.i, go: () => takeTask(e.t, e) })), true, 'Describe the job', true); }
async function takeTask(t, e) { const v = t.trim(); me(v); dock([], false); const n = nope(v);
  if (n) { await bot(esc(n), 250); askTask(); return; }
  if (v.length < 6) { await bot('Tell me a bit more about the job.', 250); askTask(); return; }
  state.task = v; state.ex = e || EX.find(x => x.t === v) || null; renderTask(); $('topSign').style.opacity = 0; $('topSign').style.pointerEvents = 'none';
  await bot(`Got it: ${esc(v)}.`, 300); await bot('When do you need it done?', 120); askWhen(); }""".replace('GIFT_', GIFT))
R("function dock(items, composer = true) {\n  $('dock').innerHTML = items.map(",
  "function dock(items, composer = true, ph = 'Or type a reply', grid = false) {\n  $('dock').innerHTML = (grid ? '<div class=\"qgrid\">' : '') + items.map(")
R("${esc(it.t)}</div>`).join('') +\n    (composer ? `<div class=\"composer\"><input class=\"cin\" id=\"cin\" placeholder=\"Or type a reply\"",
  "${esc(it.t)}</div>`).join('') + (grid ? '</div>' : '') +\n    (composer ? `<div class=\"composer\"><input class=\"cin\" id=\"cin\" placeholder=\"${ph}\"")
R("if (!reduced) [...$('dock').children].forEach((c, i) => c.animate(", "scrollMsgs(); if (!reduced) [...$('dock').children].forEach((c, i) => c.animate(")
R("function addMsg(cls, html) { const m = document.createElement('div'); m.className = 'm ' + cls; m.innerHTML = html; $('msgs').append(m);",
  "function addMsg(cls, html) { const m = document.createElement('div'); m.className = 'm ' + cls; m.innerHTML = html; $('msgs').append(m); scrollMsgs();")
R("d.className = 'm bot'; d.innerHTML = html; orb.talk(false); res();", "d.className = 'm bot'; d.innerHTML = html; orb.talk(false); scrollMsgs(); res();")
R("function chatReset() { chatT.forEach(clearTimeout); chatT = [];", "function chatReset() { chatT.forEach(clearTimeout); chatT = []; $('topSign').style.opacity = 1; $('topSign').style.pointerEvents = 'auto';")
R("$('back').style.opacity = id === 'welcome' ? 0 : 1; $('back').style.pointerEvents = id === 'welcome' ? 'none' : 'auto';",
  "const noBack = id === 'welcome' || id === 'chat'; $('back').style.opacity = noBack ? 0 : 1; $('back').style.pointerEvents = noBack ? 'none' : 'auto'; $('topSign').style.display = id === 'chat' ? '' : 'none';")
R("chat: 'welcome', ", "")
R("show('welcome');", "show('chat');", 0)
R("const on = document.querySelector('.pane.on'); if (on) on.classList.remove('on'); show('where'); }, 3300);",
  "const on = document.querySelector('.pane.on'); if (on) on.classList.remove('on'); show(state.task ? 'where' : 'chat'); }, 3300);")
R("$('sms').addEventListener('click',", "$('topSign').addEventListener('click', () => { chatReset(); show('save'); });\n$('sms').addEventListener('click',")
# signed-in person coming back to the chat keeps the verified state and skips sign-in later (afterScope already does)
# ---- 2. one sign-in choice up front ----
R("""    <div class="ctl opts" data-in>
      <div class="opt" data-go="phone">""", """    <div class="ctl opts others" data-in id="others">
      <div class="opt" data-go="phone">""")
R("""    <div data-in><div class="foot">Already have an account? <b data-go="phone">Sign in</b></div></div>
  </section>""", """    <div data-in><div class="pill" data-go="phone" id="phoneFirst">Continue with phone</div><div class="foot"><b id="otherWays">Other ways to sign in</b></div></div>
  </section>""")
R("$('sms').addEventListener('click',", "$('otherWays').addEventListener('click', () => { const o = $('others'), on = o.classList.toggle('on'); $('otherWays').textContent = on ? 'Fewer options' : 'Other ways to sign in';\n  if (on && !reduced) [...o.children].forEach((c, i) => c.animate([{ opacity: 0, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }], { duration: 280, delay: i * 40, easing: CB, fill: 'backwards' })); });\n$('sms').addEventListener('click',")
# remove the phone row from the "other ways" list (phone is the main button now)
import re
m = re.search(r'\n      <div class="opt" data-go="phone"><span class="l"><svg[^\n]*?<path d="M5 3h4[^\n]*?Continue with phone</span></div>', s)
assert m; s = s[:m.start()] + s[m.end():]
R("if (id === 'save') {", "if (id === 'save') { $('others').classList.remove('on'); $('otherWays').textContent = 'Other ways to sign in';")
# ---- 3. current location and a street-number check ----
R('<div class="link" id="addrEx">Use an example address</div>', '<div class="link" id="addrEx"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="margin-right:8px"><path d="M12 2l7 19-7-4-7 4z" transform="rotate(45 12 12)"/></svg>Use my current location</div>')
R("$('addrEx').addEventListener('click', () => typeInto($('addrIn'), '123 Example Ave NE, Redmond, WA 98052', showAddr, 28));",
  "$('addrEx').addEventListener('click', () => { const h = $('p-where').querySelector('.help'); h.classList.remove('warn'); h.textContent = 'Finding your location…'; h.classList.add('on'); setTimeout(() => { h.classList.remove('on'); typeInto($('addrIn'), '123 Example Ave NE, Redmond, WA 98052', showAddr, 22); }, reduced ? 0 : 900); });")
R("const useAddr = () => { if (screen !== 'where') return;", """const useAddr = () => { if (screen !== 'where') return;
  if (!/^\\s*\\d+[a-z]?\\s+\\S+/i.test($('addrIn').value)) { const h = $('p-where').querySelector('.help'); h.textContent = 'Add your street number so businesses can quote.'; h.classList.add('on', 'warn');
    if (!reduced) $('p-where').querySelector('.ctl').animate([{ transform: 'none' }, { transform: 'translateX(-7px)' }, { transform: 'translateX(6px)' }, { transform: 'none' }], { duration: 360 }); $('addrIn').focus({ preventScroll: true }); return; }""")
R("$('addrIn').addEventListener('input', () => {", "$('addrIn').addEventListener('input', () => { const wh = $('p-where').querySelector('.help'); if (wh.classList.contains('warn')) wh.classList.remove('on', 'warn');")
# ---- first-job line on the address screen too ----
R('<div class="facts" data-in><div class="fact">', '<div class="facts" data-in><div class="fact offerf">' + GIFT + 'No HustleXP platform fee on your first job.</div>\n      <div class="fact">')
# ---- 4. what happens after sending ----
R("successLine: 'Ready for quotes.'", "successLine: \"We'll let you know when quotes arrive.\"")
(here / 'proto13.src.html').write_text(s)

# ---- engine: review-screen contrast (founder unlock 2026-12-09) ----
e = (here / 'engine8.html').read_text()
assert '#77727E' in e and '.row6 span:first-child { color: #77727E; font-weight: 500; }' in e
e = e.replace('#77727E', '#8D8894').replace("color:#6F6A76", "color:#8D8894").replace("txt(CFG.paidAt, KX, DISC_Y + 144, 12, 500, '#6F6A76')", "txt(CFG.paidAt, KX, DISC_Y + 144, 15, 500, '#8D8894')")
e = e.replace('justify-content: space-between; font-size: 14px; border-bottom: 1px solid rgba(255,255,255,0.07); }', 'justify-content: space-between; font-size: 15px; border-bottom: 1px solid rgba(255,255,255,0.07); }')
(here / 'engine13.html').write_text(e)
print('ok')

# ================= fix pass (critic, filtered through the Keep Register) =================
s = (here / 'proto13.src.html').read_text()
def F(a, b, n=1):
    global s
    assert a in s, a[:90]; s = s.replace(a, b) if n == 0 else s.replace(a, b, n)
F("</head>", """<style id="r13fix">
html.vc .sug, .sug { box-shadow: none; background: #222529; }
.boxes { justify-content: space-between; } .box { width: 52px; }
.tlinks { gap: 8px; } .tlinks b { min-height: 44px; padding: 0 16px; border-radius: 22px; background: #25282C; color: #F5F5F7; font-size: 15px; }
.msgs { -webkit-mask-image: linear-gradient(to bottom, transparent 0, #000 22px); mask-image: linear-gradient(to bottom, transparent 0, #000 22px); }
.offer { text-wrap: balance; } .fact { text-wrap: pretty; }
#others { margin-bottom: 8px; }
</style>
</head>""")
# 1 + 2: the street-number rule decides the button and the suggestion row; a picked address hides the row
F("const ok = v.trim().length >= 5; $('sugA').textContent = v.trim(); $('sug').classList.toggle('on', ok); $('addrGo').classList.toggle('off', !ok);",
  "const st = /^\\s*\\d+[a-z]?\\s+\\S+/i.test(v), ok = st && v.trim().length >= 8; $('sugA').textContent = v.trim(); $('sug').classList.toggle('on', ok && !addrPicked); $('addrGo').classList.toggle('off', !ok);\n  const wh = $('p-where').querySelector('.help'); if (v.trim().length >= 5 && !st) { wh.textContent = 'Add the street number, like 123 NE 85th St.'; wh.classList.add('on', 'warn'); } else if (wh.classList.contains('warn')) wh.classList.remove('on', 'warn');")
F("function showAddr() {", "let addrPicked = false;\nfunction showAddr() {")
F("$('addrIn').addEventListener('input', () => {", "$('addrIn').addEventListener('input', () => { addrPicked = false;")
F("setTimeout(() => { h.classList.remove('on'); typeInto($('addrIn'), '123 Example Ave NE, Redmond, WA 98052', showAddr, 22); }, reduced ? 0 : 900);",
  "setTimeout(() => { h.classList.remove('on'); typeInto($('addrIn'), '123 Example Ave NE, Redmond, WA 98052', showAddr, 22); setTimeout(() => { addrPicked = true; showAddr(); }, reduced ? 0 : 22 * 40); }, reduced ? 0 : 900);")
F("$('sug').addEventListener('click', useAddr);", "$('sug').addEventListener('click', () => { addrPicked = true; showAddr(); $('addrIn').blur(); });")
# the greyed Review button explains the street number
F("if (screen === 'welcome') { const nv = nope(state.task);", "if (screen === 'where' && $('addrIn').value.trim().length >= 5) { h.textContent = 'Add the street number, like 123 NE 85th St.'; h.classList.add('warn'); }\n  if (screen === 'welcome') { const nv = nope(state.task);")
F("h.textContent = 'Add your street number so businesses can quote.';", "h.textContent = 'Add the street number, like 123 NE 85th St.';")
# 3: other ways appear right above the phone button
import re
m = re.search(r'    <div class="ctl opts others" data-in id="others">\n(.*?)\n    </div>\n', s, re.S)
assert m; block = m.group(0); s = s.replace(block, '')
F('<div data-in><div class="pill" data-go="phone" id="phoneFirst">', '<div data-in>' + block.replace('    <div class="ctl opts others" data-in id="others">', '<div class="opts others" id="others">').strip() + '<div class="pill" data-go="phone" id="phoneFirst">')
F("$('otherWays').textContent = on ? 'Fewer options' : 'Other ways to sign in';", "$('otherWays').textContent = on ? 'Hide other ways' : 'Other ways to sign in';")
# the fee line no longer reads as a contradiction of the first-job line
F("Quotes show the business price, the HustleXP platform fee and tax before you pay.", "Quotes show the business price, the HustleXP platform fee (none on your first job) and tax before you pay.")
# moving is labor only: say it once when the job is a move
F("await bot(`Got it: ${esc(v)}.`, 300);", "await bot(`Got it: ${esc(v)}.`, 300); if (/\\bmov(e|ing)\\b|couch|sofa|piano|load|unload/i.test(v)) await bot('Movers on HustleXP bring the help, not the truck.', 120);")
# what comes next, with the admin review in it
F("['Next', 'Local businesses quote it']", "['Next', 'Quotes, checked by HustleXP']")
(here / 'proto13.src.html').write_text(s)
e = (here / 'engine13.html').read_text()
e = e.replace('.row6 span:first-child { color: #8D8894;', '.row6 span:first-child { color: #A4A4AA;')
(here / 'engine13.html').write_text(e)
print('fix ok')
