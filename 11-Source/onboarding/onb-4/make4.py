import pathlib, re
s = pathlib.Path('proto3.src.html').read_text()
def R(a, b, cnt=1):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b, cnt)
s = s.replace('Onb-3', 'Onb-4')
R('3D helper characters burst out of the logo and can be dragged;', 'a 3D toolbox you can spin packs itself as you answer;')
R("<style>\n@font-face", "<script type=\"importmap\">{\"imports\":{\"three\":\"./three.module.min.js\"}}</script>\n<style>\n@font-face")
s = re.sub(r"#ring \{[^\n]*\n", "", s)
s, n = re.subn(r"/\* the cast: 3D helpers, draggable \*/\n#cast[^\n]*\n\.ch \{[^\n]*\n[^\n]*\n[^\n]*\n\.ch img[^\n]*\n#markc[^\n]*\n",
  "#hero3d { position: absolute; left: 0; top: 0; width: 393px; z-index: 3; touch-action: none; cursor: grab; }\n#hero3d:active { cursor: grabbing; }\n", s)
assert n == 1, 'css cast'
R(".scr.on { opacity: 1; pointer-events: auto; }", ".scr.on { opacity: 1; pointer-events: none; } .scr.on > :not(.top) { pointer-events: auto; }")
R(".ex img { width: 28px; height: 28px; border-radius: 14px; background: color-mix(in srgb, var(--ink) 8%, transparent); object-fit: cover; object-position: 50% 15%; }",
  ".ex .ei { width: 28px; height: 28px; border-radius: 14px; background: color-mix(in srgb, var(--ink) 8%, transparent); display: flex; align-items: center; justify-content: center; }")
R('Businesses, requests, photos and characters are illustrative.', 'Businesses, requests and photos are illustrative.')
R('''  <svg id="ring"><circle id="ringBg" fill="none" stroke-width="3"/><circle id="ringP" fill="none" stroke-width="3" stroke-linecap="round"/></svg>
  <img id="markc" src="__MARK__" alt="">
  <div id="cast"></div>
''', '''  <canvas id="hero3d" aria-label="A 3D toolbox that packs itself as you answer. Drag to spin it."></canvas>
''')
R("<script>\n{\n'use strict';", "<script type=\"module\">\nimport { createHero } from './hero3d.js';\n{")
s = re.sub(r"const CHAR = \{[^\n]*\n", "", s)
start = s.index("// ---- the cast: springs, drag, burst out of the mark")
end = s.index("// ---- welcome ------")
s = s[:start] + '''// ---- the hero: a live 3D toolbox that packs itself -----------------------------------------------------------------------
let hero; try { hero = createHero($('hero3d'), { reduced, scale: () => s }); } catch (e) {   // no WebGL: the flow still works without the toolbox
  const noop = () => {}; hero = new Proxy({ state: { x: 0, y: 0, size: 0 } }, { get: (t, k) => k in t ? t[k] : noop }); $('hero3d').style.display = 'none'; }
window.__hero = hero;
const photoSet = () => { const k = state.ex ? state.ex.k : guessKind(state.task); return k === 'landscaper' ? 'yard' : k === 'cleaner' || k === 'painter' ? 'room' : 'furn'; };
function placeHero(snap) {
  const tb = (framed ? 47 : insetTop) + 44;
  if (moment === 'welcome') { const bottom = skyH() * 0.97; hero.setTarget(196, tb + (bottom - tb) * 0.56, Math.min(210, (bottom - tb) * 0.64), snap); }
  else { const st = rectIn($('sheet')).y, avail = Math.max(70, st - tb); hero.setTarget(196, tb + avail * 0.6, Math.min(200, avail * 0.82), snap); }
}
const rectIn = el => { const a = $('app').getBoundingClientRect(), r = el.getBoundingClientRect(); return { x: (r.left - a.left) / s, y: (r.top - a.top) / s, w: r.width / s, h: r.height / s }; };

''' + s[end:]
R("  for (const id of ['footfx', 'ring', 'cast']) { const c = $(id); c.style.height = Hd + 'px'; if (id === 'footfx') { c.width = 393; c.height = Math.round(Hd); } }\n  $('ring').setAttribute('viewBox', `0 0 393 ${Hd}`); $('ring').setAttribute('width', 393); $('ring').setAttribute('height', Hd);\n",
  "  const fc = $('footfx'); fc.style.height = Hd + 'px'; fc.width = 393; fc.height = Math.round(Hd);\n  $('hero3d').style.height = Hd + 'px'; if (heroOn) { hero.resize(393, Hd, Math.min(2.5, s * (window.devicePixelRatio || 1))); placeHero(true); }\n")
R("  layoutSky(); homes();\n}", "  layoutSky();\n}")
R("let s = 1, Hd = 852,", "let heroOn = false;\nlet s = 1, Hd = 852,")
R("  document.querySelectorAll('[data-v]').forEach(b => b.classList.toggle('on', b.dataset.v === v)); paintSky(moment);",
  "  document.querySelectorAll('[data-v]').forEach(b => b.classList.toggle('on', b.dataset.v === v)); paintSky(moment);")
R("document.documentElement.style.setProperty('--c2', c2); layoutSky(); }",
  "document.documentElement.style.setProperty('--c2', c2); layoutSky(); if (heroOn) hero.theme(V, SKY[m][0][1]); }")
R("$('exs').innerHTML = EX.map((e, i) => `<div class=\"ex\" data-i=\"${i}\"><img src=\"${CHAR[e.k]}\" alt=\"\">${esc(e.chip)}</div>`).join('');",
  "const EXI = { assembler: '<path d=\"M14 6l4 4-8 8H6v-4z\"/><path d=\"M13 7l4 4\"/>', mover: '<path d=\"M4 8l8-4 8 4v8l-8 4-8-4z\"/><path d=\"M4 8l8 4 8-4M12 12v8\"/>', cleaner: '<path d=\"M12 3v6M8 9h8l1 12H7z\"/>', landscaper: '<path d=\"M12 21V10M12 10c-4 0-6-3-6-6 4 0 6 2 6 6zM12 13c3 0 6-2 6-6-4 0-6 2-6 6z\"/>', painter: '<rect x=\"4\" y=\"3\" width=\"14\" height=\"6\" rx=\"2\"/><path d=\"M18 6h2v5h-8v3M12 14v7\"/>' };\n$('exs').innerHTML = EX.map((e, i) => `<div class=\"ex\" data-i=\"${i}\"><span class=\"ei\">${SV(EXI[e.k], 16)}</span>${esc(e.chip)}</div>`).join('');")
R("  const k = state.ex ? state.ex.k : state.task.length > 5 ? guessKind(state.task) : null; const h = k ? byK(k) : null;\n  if (h !== hero) { hero = h; homes(); hop(h, 0.8); }\n", "")
R("  state.ex = e; clearTimeout(phTimer); hero = byK(e.k); homes(); hop(hero, fromDrag ? 0.6 : 1.1);", "  state.ex = e; clearTimeout(phTimer); hero.pick();")
R("$('taskGo').addEventListener('click', () => { $('taskIn').blur(); if (!hero) hero = byK(guessKind(state.task)); toSteps(0); });",
  "$('taskGo').addEventListener('click', () => { $('taskIn').blur(); hero.hop(0.8); toSteps(0); });")
R("  sizeBodies(now); paintSky(i); homes(); hop(hero, 0.7);", "  sizeBodies(now); paintSky(i);")
R("function toWelcome() { $('s-steps').classList.remove('on'); $('s-welcome').classList.add('on'); paintSky('welcome'); homes(); ring(0, false); if (!state.task) phCycle(); }",
  "function toWelcome() { $('s-steps').classList.remove('on'); $('s-welcome').classList.add('on'); paintSky('welcome'); if (!state.task) phCycle(); }")
R("state.when = c.textContent; setVal(0, esc(state.when)); setTimeout(() => setStep(1), 380); });",
  "state.when = c.textContent; setVal(0, esc(state.when)); hero.add('calendar'); setTimeout(() => setStep(1), 520); });")
R("function addPhotos(list) { list.forEach(u => { if (state.photos.length < 3) state.photos.push(u); }); drawTiles(); hop(hero, 0.5);",
  "function addPhotos(list) { list.forEach(u => { if (state.photos.length < 3) state.photos.push(u); }); drawTiles(); hero.hop(0.3);")
R("function useAddr() { state.where = $('addrIn').value.trim(); $('addrIn').blur(); setVal(2, esc(state.where)); setStep(3); acct('choose'); }",
  "function useAddr() { state.where = $('addrIn').value.trim(); $('addrIn').blur(); setVal(2, esc(state.where)); hero.add('pin'); setTimeout(() => { setStep(3); acct('choose'); }, 420); }")
R("  ring(m === 'code' ? 0 : 0, m === 'code'); sizeBodies(); pillFor();", "  sizeBodies(); pillFor();")
R("  if (d.length > lastLen) { if (!reduced) bx.children[d.length - 1].animate([{ transform: 'scale(0.86)' }, { transform: 'scale(1.08)', offset: 0.6 }, { transform: 'none' }], { duration: 300, easing: CB }); hop(hero, 0.35); }\n  lastLen = d.length; ring(d.length / 6, true); pillFor();",
  "  if (d.length > lastLen) { if (!reduced) bx.children[d.length - 1].animate([{ transform: 'scale(0.86)' }, { transform: 'scale(1.08)', offset: 0.6 }, { transform: 'none' }], { duration: 300, easing: CB }); hero.lockProgress(d.length / 6); if (d.length === 6) { hero.seal(); hero.close(); } }\n  lastLen = d.length; pillFor();")
R("  if (step === 1) { const n = state.photos.length; setVal(1, state.photos.map(u => `<span class=\"th\" style=\"background-image:url('${u.url}')\"></span>`).join('') || 'None'); void n; setStep(2); }",
  "  if (step === 1) { setVal(1, state.photos.map(u => `<span class=\"th\" style=\"background-image:url('${u.url}')\"></span>`).join('') || 'None'); hero.add('photos', photoSet()); setTimeout(() => setStep(2), 520); }")
R("  const p = $('pill'); p.classList.add('lit'); p.textContent = 'Verifying…'; $('codeIn').blur(); light.target = 0.85; $('footfx').style.opacity = 1; hop(hero, 1.2);\n  setTimeout(() => { setVal(3, 'Verified'); light.target = 0; review();",
  "  const p = $('pill'); p.classList.add('lit'); p.textContent = 'Verifying…'; $('codeIn').blur(); light.target = 0.85; $('footfx').style.opacity = 1; hero.hop(0.6);\n  setTimeout(() => { setVal(3, 'Verified'); hero.flyOff(); }, 1300);\n  setTimeout(() => { light.target = 0; review();")
R("}, 1500);\n}\n\n// ---- the foot light", "}, 2200);\n}\n\n// ---- the foot light")
R("light.g += (light.target - light.g) * 0.08; aurora(now / 1000, light.g); castTick(dt, now / 1000); requestAnimationFrame(tick); })();",
  "light.g += (light.target - light.g) * 0.08; aurora(now / 1000, light.g); if (heroOn) placeHero(false); requestAnimationFrame(tick); })();")
R("  Object.assign(state, { task: '', ex: null, when: '', photos: [], where: '', phone: '' }); hero = null;",
  "  Object.assign(state, { task: '', ex: null, when: '', photos: [], where: '', phone: '' }); hero.reset();")
R("toWelcome(); homes(); burst();\n}", "toWelcome(); placeHero(true);\n}")
R("setV(V); fit();", "heroOn = true; setV(V); fit();")
R("$('s-welcome').classList.add('on'); paintSky('welcome'); homes(); burst(); phCycle();", "$('s-welcome').classList.add('on'); paintSky('welcome'); placeHero(true); phCycle();")
for bad in ['byK(', 'hop(hero', ' ring(', 'burst(', 'castTick', 'markPos', 'CHAR[', 'homes(']:
    assert bad not in s, bad
pathlib.Path('proto4.src.html').write_text(s)
print('ok')
