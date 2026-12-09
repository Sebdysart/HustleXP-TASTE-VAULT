import pathlib
s = pathlib.Path('proto4.src.html').read_text()
def R(a, b, cnt=1):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b, cnt)
s = s.replace('Onb-4', 'Onb-5')
R("a 3D toolbox you can spin packs itself as you answer;", "a glossy 3D pill character watches your finger, shows typing dots and turns into your code as you enter it;")
R("import { createHero } from './hero3d.js';", "import { createHero } from './mascot.js';")
R('aria-label="A 3D toolbox that packs itself as you answer. Drag to spin it."', 'aria-label="A glossy pill character that reacts as you answer. Tap or pull it."')
# sizes: the pill is wide and short
R("hero.setTarget(196, tb + (bottom - tb) * 0.56, Math.min(210, (bottom - tb) * 0.64), snap); }", "hero.setTarget(196, tb + (bottom - tb) * 0.5, Math.min(290, (bottom - tb) * 0.95), snap); }")
R("hero.setTarget(196, tb + avail * 0.6, Math.min(200, avail * 0.82), snap); }", "hero.setTarget(196, tb + avail * 0.52, Math.min(250, avail * 1.35), snap); }")
# welcome: typing dots while the example types itself, its face while it holds
R("  if (phDir > 0) { phK++; if (phK >= t.length) { phDir = -1; phTimer = setTimeout(phCycle, 1600); renderComp(); return; } }",
  "  if (phDir > 0) { if (phK === 0) hero.typing(true); phK++; if (phK >= t.length) { phDir = -1; hero.typing(false); phTimer = setTimeout(phCycle, 1600); renderComp(); return; } }")
R("  if (state.task) clearTimeout(phTimer); else phCycle();", "  if (state.task) { clearTimeout(phTimer); hero.typing(false); } else phCycle();")
R("$('taskGo').addEventListener('click', () => { $('taskIn').blur(); hero.hop(0.8); toSteps(0); });",
  "$('taskGo').addEventListener('click', () => { $('taskIn').blur(); hero.typing(false); hero.pick(); toSteps(0); });")
R("state.when = c.textContent; setVal(0, esc(state.when)); hero.add('calendar');", "state.when = c.textContent; setVal(0, esc(state.when)); hero.add();")
R("hero.add('photos', photoSet());", "hero.add();")
R("hero.add('pin'); setTimeout(() => { setStep(3); acct('choose'); }, 420); }", "hero.add(); setTimeout(() => { setStep(3); acct('choose'); }, 420); }")
# account: listens while you type your number; becomes the code
R("  if (m === 'phone') { showPhone();", "  hero.listen(m === 'phone'); if (m !== 'code') hero.typing(false);\n  if (m === 'phone') { showPhone();")
R("  if (m === 'code') { $('codeIn').value = ''; lastLen = 0; showCode();", "  if (m === 'code') { $('codeIn').value = ''; lastLen = 0; hero.lockProgress(0); showCode();")
R("hero.lockProgress(d.length / 6); if (d.length === 6) { hero.seal(); hero.close(); } }", "hero.lockProgress(d.length / 6); if (d.length === 6) hero.seal(); }")
R("$('back').addEventListener('click', () => {", "$('back').addEventListener('click', () => { hero.typing(false);")
pathlib.Path('proto5.src.html').write_text(s)
print('ok')
