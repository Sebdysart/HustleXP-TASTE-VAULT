import pathlib
s = pathlib.Path('proto5.src.html').read_text()
def R(a, b, cnt=1):
    global s
    assert a in s, a[:90]
    s = s.replace(a, b, cnt)
s = s.replace('Onb-5', 'Onb-6')
R("a glossy 3D pill character watches your finger, shows typing dots and turns into your code as you enter it;",
  "the HustleXP intake orb, a glossy violet character, talks example requests out as bubbles, watches you type, swallows each answer, wears your code on its face and sleeps while verifying;")
R("<script type=\"importmap\">{\"imports\":{\"three\":\"./three.module.min.js\"}}</script>\n", "")
R("import { createHero } from './mascot.js';", "import { createHero } from './orbhero.js';")
R("#hero3d { position: absolute; left: 0; top: 0; width: 393px; z-index: 3; touch-action: none; cursor: grab; }\n#hero3d:active { cursor: grabbing; }",
  "#hero3d { position: absolute; left: 0; top: 0; width: 393px; z-index: 5; pointer-events: none; }\n#hero3d canvas, #hero3d .oh-b { pointer-events: auto; }\n.exs { display: none !important; }")
R('<canvas id="hero3d" aria-label="A glossy pill character that reacts as you answer. Tap or pull it."></canvas>', '<div id="hero3d" aria-hidden="true"></div>')
# placement: on welcome the orb sits low in the sky with its bubbles above; on the steps it docks above the sheet with the step icons orbiting
R("if (moment === 'welcome') { const bottom = skyH() * 0.97; hero.setTarget(196, tb + (bottom - tb) * 0.5, Math.min(290, (bottom - tb) * 0.95), snap); }",
  "if (moment === 'welcome') { const bottom = skyH() * 0.97; hero.setTarget(196, tb + (bottom - tb) * 0.8, Math.min(122, (bottom - tb) * 0.42), snap); }")
R("else { const st = rectIn($('sheet')).y, avail = Math.max(70, st - tb); hero.setTarget(196, tb + avail * 0.52, Math.min(250, avail * 1.35), snap); }",
  "else { const st = rectIn($('sheet')).y, avail = Math.max(70, st - tb); hero.setTarget(196, tb + avail * 0.5, Math.min(118, avail * 0.6), snap); }")
# welcome: example requests come out of the orb as speech bubbles; tap one to use it
start = s.index("function phCycle() {"); end = s.index("function renderComp() {")
s = s[:start] + '''function phCycle() {   // the orb says example requests; each pops out of it as a bubble (Hive reference, but tappable)
  clearTimeout(phTimer); renderComp(); if (state.task || moment !== 'welcome') return;
  const i = phI++ % EX.length, e = EX[i];
  hero.say(e.t, SV(EXI[e.k], 15), b => { hero.feed(b, b.outerHTML.replace('oh-b', 'oh-b oh-b-fly')); pickEx(i); }).then(() => { if (!state.task && moment === 'welcome') phTimer = setTimeout(phCycle, 1500); });
}
''' + s[end:]
R("""  $('compT').innerHTML = v ? esc(v) + '<span class="caret"></span>' : `<span class="ph">${esc(EX[phI % EX.length].t.slice(0, phK))}</span><span class="caret" style="opacity:.6"></span>`;""",
  """  $('compT').innerHTML = v ? esc(v) + '<span class="caret"></span>' : '<span class="ph">For example, deep clean my apartment this weekend</span>';""")
R("  if (state.task) { clearTimeout(phTimer); hero.typing(false); } else phCycle();", "  if (state.task) { clearTimeout(phTimer); } else if (!phTimer) phCycle();")
R("$('taskIn').addEventListener('input', showTask);",
  "$('taskIn').addEventListener('input', () => { showTask(); hero.nod(); });\n$('taskIn').addEventListener('focus', () => hero.mood('listen'));\n$('taskIn').addEventListener('blur', () => { if (moment === 'welcome') hero.mood('idle'); });")
R("$('taskGo').addEventListener('click', () => { $('taskIn').blur(); hero.typing(false); hero.pick(); toSteps(0); });",
  "$('taskGo').addEventListener('click', () => { $('taskIn').blur(); hero.feed($('comp'), `<div class=\"comp\" style=\"margin:0\">${esc(state.task)}</div>`); hero.clearBubbles(); toSteps(0); });")
R("  moment = 0; setStep(i, true); clearTimeout(phTimer);", "  moment = 0; setStep(i, true); clearTimeout(phTimer); phTimer = 0; hero.clearBubbles();")
R("function toWelcome() { $('s-steps').classList.remove('on'); $('s-welcome').classList.add('on'); paintSky('welcome'); if (!state.task) phCycle(); }",
  "function toWelcome() { $('s-steps').classList.remove('on'); $('s-welcome').classList.add('on'); paintSky('welcome'); hero.orbit(-1); hero.mood('idle'); if (!state.task) { phTimer = 0; phCycle(); } }")
# steps: the step icons orbit the orb; it asks each question; answers fly into it
R("  sizeBodies(now); paintSky(i);", "  sizeBodies(now); paintSky(i); hero.orbit(i); if (i < 3) hero.mood('ask');")
R("state.when = c.textContent; setVal(0, esc(state.when)); hero.add();", "state.when = c.textContent; setVal(0, esc(state.when)); hero.feed(c, c.outerHTML);")
R("|| 'None'); hero.add(); setTimeout(", "|| 'None'); { const tl = $('tiles').querySelector('.tile:not(.add):not(.ph)'); hero.feed(tl, tl ? tl.outerHTML : ''); } setTimeout(")
R("setVal(2, esc(state.where)); hero.add(); setTimeout(() => { setStep(3); acct('choose'); }, 420); }",
  "setVal(2, esc(state.where)); hero.feed($('sug'), $('sug').outerHTML); setTimeout(() => { setStep(3); acct('choose'); }, 520); }")
R("  ps.innerHTML = shown; pillFor();", "  ps.innerHTML = shown; pillFor(); hero.nod();")
R("$('codeIn').blur(); light.target = 0.85; $('footfx').style.opacity = 1; hero.hop(0.6);", "$('codeIn').blur(); light.target = 0.85; $('footfx').style.opacity = 1; hero.verifying();")
R("$('steps').innerHTML = STEPS.map(", "hero.setIcons(STEPS.map(st => SV(st.ico, 17)));\n$('steps').innerHTML = STEPS.map(")
R("  sub = 'choose'; acct('choose'); showAddr(); phI = 0; phK = 0; phDir = 1;", "  sub = 'choose'; acct('choose'); showAddr(); phI = 0; phK = 0; phDir = 1; phTimer = 0;")
R("  const noop = () => {}; hero = new Proxy({ state: { x: 0, y: 0, size: 0 } }, { get: (t, k) => k in t ? t[k] : noop }); $('hero3d').style.display = 'none'; }",
  "  const noop = () => {}; hero = new Proxy({ state: { x: 0, y: 0, size: 0 }, say: () => new Promise(() => {}) }, { get: (t, k) => k in t ? t[k] : noop }); $('hero3d').style.display = 'none'; }")
s = s.replace("A glossy pill character", "The intake orb")
# done badges stay violet whatever the sky colour; the When step gets a Continue anchor; a softer light while verifying
R(".st.done .ico { background: color-mix(in srgb, var(--c2) 26%, transparent); color: var(--ink); }", ".st.done .ico { background: color-mix(in srgb, #8B5CF6 30%, transparent); color: var(--ink); }")
R("const cfg = step === 0 ? null :", "const cfg = step === 0 ? ['Continue', !!state.when] :")
R("light.target = 0.85; $('footfx').style.opacity = 1; hero.verifying();", "light.target = 0.5; $('footfx').style.opacity = 1; hero.verifying();")
R("  if (step === 1) { setVal(1,", "  if (step === 0) { if (state.when) setStep(1); return; }\n  if (step === 1) { setVal(1,")
R("#footfx { position: absolute; left: 0; top: 0; width: 393px; filter: blur(16px); pointer-events: none; opacity: 0; transition: opacity 320ms; z-index: 5; }",
  "#footfx { position: absolute; left: 0; top: 0; width: 393px; filter: blur(16px); pointer-events: none; opacity: 0; transition: opacity 320ms; z-index: 4; }")
R("html.va #sheet { background: linear-gradient(180deg, #0B0A0F, #000 120px);", "html.va #sheet { background: linear-gradient(180deg, #0B0A0F, rgba(0,0,0,0.94) 140px, rgba(0,0,0,0.5));")
R("html.vb #sheet { box-shadow:", "html.vb #sheet { background: linear-gradient(180deg, #fff 60%, rgba(255,255,255,0.78)); box-shadow:")
# tidier sheet: compact finished rows, a clear option list, a real phone field, visible disabled buttons
R(".st .sh { height: 50px;", ".st .sh { height: 42px;")
R(".rq { display: flex; flex-direction: column; gap: 2px; padding: 0 2px 14px;", ".rq { display: flex; flex-direction: column; gap: 2px; padding: 0 2px 10px;")
R(".chips { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 16px; }", ".chips { display: flex; flex-direction: column; gap: 8px; margin-top: 16px; }")
R(".chip { height: 42px; padding: 0 16px; border-radius: 21px;", ".chip { height: 46px; padding: 0 18px; border-radius: 14px; justify-content: space-between;")
R(".pill:active { transform: scale(0.98); } .pill.off { opacity: 0.35; pointer-events: none; }", ".pill:active { transform: scale(0.98); } .pill.off { opacity: 0.5; pointer-events: none; }")
R(".big { font-size: 34px; font-weight: 700; letter-spacing: -0.03em; margin-top: 14px; }", ".big { font-size: 30px; font-weight: 700; letter-spacing: -0.03em; margin-top: 14px; height: 60px; display: flex; align-items: center; padding: 0 16px; border-radius: 16px; background: var(--surf); box-shadow: inset 0 0 0 1px var(--line); cursor: text; }")
pathlib.Path('proto6.src.html').write_text(s)
print('ok')
