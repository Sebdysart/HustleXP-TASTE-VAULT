// Onboarding hero: the HustleXP intake orb (orb.js) as the onboarding's living guide.
// Same interface the onboarding used for earlier heroes, plus: speech bubbles that pop out of it, step icons that orbit it,
// answers that fly into it, a code face, and sleep while verifying.
import { createOrb } from './orb.js';

const CSS = `
.oh-wrap { position: absolute; left: 0; top: 0; width: 220px; height: 220px; transform-origin: 0 0; will-change: transform; z-index: 3; }
.oh-wrap canvas { width: 220px; height: 220px; display: block; cursor: pointer; touch-action: none; }
.oh-bubbles { position: absolute; left: 0; top: 0; width: 393px; pointer-events: none; z-index: 3; }
.oh-b { position: absolute; right: 30px; max-width: 262px; padding: 11px 15px; border-radius: 18px 18px 18px 6px; font-size: 15px; line-height: 21px; font-weight: 600;
  pointer-events: auto; cursor: pointer; transform-origin: 30% 100%; transition: transform 520ms cubic-bezier(0.2,0,0,1), opacity 420ms; letter-spacing: -0.01em; }
html.va .oh-b { background: rgba(28,22,46,0.86); color: #F5F4F2; box-shadow: inset 0 0 0 1px rgba(196,181,253,0.22), 0 10px 30px -12px rgba(0,0,0,0.6); backdrop-filter: blur(10px); }
html.vb .oh-b { background: rgba(255,255,255,0.92); color: #15121B; box-shadow: 0 10px 28px -14px rgba(60,40,140,0.45), inset 0 0 0 1px rgba(124,58,237,0.12); backdrop-filter: blur(10px); }
.oh-b .k { display: inline-block; width: 1.5px; height: 17px; background: #A78BFA; vertical-align: -3px; margin-left: 1px; animation: ohk 1s steps(1) infinite; }
@keyframes ohk { 50% { opacity: 0; } }
.oh-st { position: absolute; right: -10px; top: -12px; width: 30px; height: 30px; border-radius: 15px; display: flex; align-items: center; justify-content: center; transform: scale(0);
  background: linear-gradient(180deg, #8B5CF6, #6D28D9); color: #fff; box-shadow: 0 4px 12px rgba(109,40,217,0.5), inset 0 1px 0 rgba(255,255,255,0.35); }
.oh-orbit { position: absolute; left: 0; top: 0; width: 393px; pointer-events: none; z-index: 2; }
.oh-i { position: absolute; left: 0; top: 0; width: 30px; height: 30px; margin: -15px 0 0 -15px; border-radius: 15px; display: flex; align-items: center; justify-content: center; transition: background 400ms, color 400ms, box-shadow 400ms; }
html.va .oh-i { background: rgba(255,255,255,0.08); color: rgba(255,255,255,0.55); box-shadow: inset 0 0 0 1px rgba(255,255,255,0.14); backdrop-filter: blur(6px); }
html.vb .oh-i { background: rgba(255,255,255,0.7); color: #6E6A76; box-shadow: 0 4px 12px -6px rgba(40,30,90,0.35); backdrop-filter: blur(6px); }
.oh-i.cur { background: linear-gradient(180deg, #F5F3FF, #DDD6FE) !important; color: #4C1D95 !important; box-shadow: 0 0 0 3px rgba(167,139,250,0.35), 0 6px 18px rgba(124,58,237,0.45) !important; }
.oh-i.done { background: linear-gradient(180deg, #8B5CF6, #6D28D9) !important; color: #fff !important; box-shadow: 0 4px 12px rgba(109,40,217,0.45) !important; }
.oh-track { position: absolute; left: 0; top: 0; pointer-events: none; z-index: 2; transition: opacity 400ms; }
.oh-shadow { position: absolute; left: 0; top: 0; width: 140px; height: 28px; margin: -14px 0 0 -70px; border-radius: 50%; pointer-events: none; z-index: 2;
  background: radial-gradient(closest-side, rgba(20,8,60,0.55), transparent); filter: blur(2px); }
html.vb .oh-shadow { background: radial-gradient(closest-side, rgba(70,40,160,0.35), transparent); }
.oh-fly { position: absolute; z-index: 6; pointer-events: none; transform-origin: 50% 50%; }
`;

export function createHero(root, opts = {}) {
  const reduced = !!opts.reduced, scale = opts.scale || (() => 1);
  if (!document.getElementById('oh-css')) { const st = document.createElement('style'); st.id = 'oh-css'; st.textContent = CSS; document.head.append(st); }
  const app = root.parentElement;
  const wrap = document.createElement('div'); wrap.className = 'oh-wrap'; const canvas = document.createElement('canvas'); wrap.append(canvas);
  const bubbles = document.createElement('div'); bubbles.className = 'oh-bubbles';
  const orbit = document.createElement('div'); orbit.className = 'oh-orbit';
  const NS = 'http://www.w3.org/2000/svg', track = document.createElementNS(NS, 'svg'); track.setAttribute('class', 'oh-track'); track.setAttribute('width', 393); track.setAttribute('height', 900);
  const ell = document.createElementNS(NS, 'ellipse'); ell.setAttribute('fill', 'none'); ell.setAttribute('stroke-width', '1.2'); ell.setAttribute('stroke-dasharray', '2 5'); track.append(ell);
  const shadow = document.createElement('div'); shadow.className = 'oh-shadow';
  root.append(track, shadow, orbit, wrap, bubbles);
  const orb = createOrb(canvas, { reduced });
  if (!orb) throw new Error('no webgl');
  const P = { x: 196, y: 300, s: 1, vx: 0, vy: 0, vs: 0, tx: 196, ty: 300, ts: 1, fly: 0, alpha: 1 };
  const D = 136;   // the orb's diameter inside the 220 px canvas at scale 1
  let icons = [], step = -1, orbitOn = false, orbitA = 0;
  function setTarget(px, py, size, snap) { P.tx = px; P.ty = py; P.ts = size / D; if (snap || reduced) { P.x = px; P.y = py; P.s = P.ts; } }
  let last = performance.now();
  (function tick(now) {
    now = now || performance.now(); const dt = Math.min(0.033, (now - last) / 1000); last = now;
    for (const [k, v, t] of [['x', 'vx', P.tx], ['y', 'vy', P.ty], ['s', 'vs', P.ts]]) { P[v] += ((t - P[k]) * 130 - P[v] * 18) * dt; P[k] += P[v] * dt; }
    let fy = 0, fa = 1;
    if (P.fly) { const u = (now - P.fly) / 1000; fy = u > 0.1 ? -Math.pow(u - 0.1, 2) * 1400 : u * 120; fa = Math.max(0, 1 - Math.max(0, u - 0.25) * 2.2); }
    const sc = P.s, ox = P.x - 110 * sc, oy = P.y - 110 * sc + fy;
    wrap.style.transform = `translate(${ox}px, ${oy}px) scale(${sc})`; wrap.style.opacity = fa;
    // bubbles sit above the orb
    bubbles.style.transform = `translate(0, ${P.y - D * sc / 2 - 18}px)`;
    // the step icons orbit the orb on a tilted ring; the ones in front are bigger and brighter
    orbitA += dt * (reduced ? 0 : 0.35);
    const on = orbitOn && !P.fly && D * P.s > 84;
    icons.forEach((el, i) => {
      const a = orbitA + i * Math.PI / 2 + Math.PI / 2, depth = Math.sin(a);
      const orbR = D * sc * 0.5, x = P.x + Math.cos(a) * (orbR + 46) * 1.18, y = P.y + depth * (orbR + 20) * 0.62 + (depth > 0 ? orbR * 0.42 : 0);
      const k = (0.78 + 0.22 * (depth + 1) / 2) * (i === step ? 1.12 : 1);
      el.style.transform = `translate(${x}px, ${y}px) scale(${on ? k : 0.001})`; el.style.opacity = on ? (0.55 + 0.45 * (depth + 1) / 2) * fa : 0;
      el.style.zIndex = depth > 0 ? 4 : 1;
    });
    orbit.style.zIndex = 4;
    { const orbR = D * sc * 0.5; ell.setAttribute('cx', P.x); ell.setAttribute('cy', P.y + orbR * 0.21); ell.setAttribute('rx', (orbR + 46) * 1.18); ell.setAttribute('ry', (orbR + 20) * 0.62);
      ell.setAttribute('stroke', document.documentElement.classList.contains('vb') ? 'rgba(109,40,217,0.28)' : 'rgba(196,181,253,0.3)'); track.style.opacity = on ? fa : 0;
      shadow.style.transform = `translate(${P.x}px, ${P.y + orbR + 14}px) scale(${sc * (1 - Math.min(0.4, Math.abs(fy) / 400))})`; shadow.style.opacity = fa * 0.9; }
    requestAnimationFrame(tick);
  })();

  // speech bubbles that pop out of the orb
  function say(text, iconSvg, onTap) {
    const b = document.createElement('div'); b.className = 'oh-b';
    b.innerHTML = `<span class="t"></span><span class="k"></span>${iconSvg ? `<span class="oh-st">${iconSvg}</span>` : ''}`;
    b.style.bottom = '0px'; b.style.transform = 'translate(-60px, 30px) scale(0.2)'; b.style.opacity = '0';
    const kids = [...bubbles.children];
    bubbles.append(b);
    b.querySelector('.t').textContent = text; const h = b.offsetHeight + 10; b.querySelector('.t').textContent = '';
    b.style.minHeight = (h - 10) + 'px';
    kids.forEach(k => { const y = (+k.dataset.y || 0) + h; k.dataset.y = y; k.style.transform = `translate(0, ${-y}px) scale(1)`; k.style.opacity = y > h * 2.2 ? '0' : '0.5'; if (y > 320) k.remove(); });
    requestAnimationFrame(() => { b.style.transform = 'translate(0, 0) scale(1)'; b.style.opacity = '1'; });
    if (onTap) b.addEventListener('click', () => onTap(b));
    orb.look(0.35, -0.9); orb.talk(true);
    const t = b.querySelector('.t'); let k = 0;
    return new Promise(res => {
      const iv = setInterval(() => {
        k++; t.textContent = text.slice(0, k);
        if (k >= text.length) { clearInterval(iv); orb.talk(false); orb.look(null); b.querySelector('.k').remove();
          const s = b.querySelector('.oh-st'); if (s) s.animate([{ transform: 'scale(0) rotate(-30deg)' }, { transform: 'scale(1.2) rotate(8deg)', offset: 0.6 }, { transform: 'scale(1) rotate(0)' }], { duration: reduced ? 1 : 520, easing: 'ease-out', fill: 'forwards' });
          res(b); }
      }, reduced ? 1 : 32);
    });
  }
  function clearBubbles() { [...bubbles.children].forEach(b => { b.style.opacity = '0'; setTimeout(() => b.remove(), 400); }); }

  // something the customer chose flies into the orb, which swallows it happily
  function feed(fromEl, html, cls = '') {
    if (!fromEl || reduced) { orb.cheer(); return; }
    const a = app.getBoundingClientRect(), r = fromEl.getBoundingClientRect(), s = scale();
    const f = { x: (r.left - a.left) / s, y: (r.top - a.top) / s, w: r.width / s, h: r.height / s };
    const n = document.createElement('div'); n.className = 'oh-fly ' + cls; n.innerHTML = html;
    Object.assign(n.style, { left: f.x + 'px', top: f.y + 'px', width: f.w + 'px', height: f.h + 'px' }); app.append(n);
    const dx = P.x - (f.x + f.w / 2), dy = P.y - (f.y + f.h / 2);
    orb.look(Math.max(-1, Math.min(1, -dx / 150)), Math.max(-1, Math.min(1, -dy / 200)));
    n.animate([{ transform: 'none', opacity: 1 }, { transform: `translate(${dx * 0.5}px, ${dy * 0.5 - 60}px) scale(0.7)`, opacity: 1, offset: 0.55 }, { transform: `translate(${dx}px, ${dy}px) scale(0.05)`, opacity: 0.2 }],
      { duration: 620, easing: 'cubic-bezier(0.4,0,0.2,1)' }).finished.then(() => { n.remove(); orb.look(null); orb.cheer(); });
  }

  return {
    orb, say, clearBubbles, feed,
    get state() { return { x: P.x, y: P.y, size: D * P.s }; },
    resize(w, h) { root.style.height = h + 'px'; },
    setTarget, theme() {},
    setIcons(list) { orbit.innerHTML = ''; icons = list.map(svg => { const d = document.createElement('div'); d.className = 'oh-i'; d.innerHTML = svg; orbit.append(d); return d; }); },
    orbit(i) { orbitOn = i >= 0; step = i; icons.forEach((el, j) => { el.classList.toggle('cur', j === i); el.classList.toggle('done', j < i); }); },
    typing(on) { orb.talk(!!on); }, pick() { orb.cheer(); }, hop(k) { orb.hop(k); }, add() { orb.cheer(); }, nod() { orb.nod(); },
    mood(m) { orb.set(m); }, listen(on) { orb.set(on ? 'listen' : 'ask'); },
    lockProgress(p) { if (orb.state !== 'code') orb.set('code'); orb.code(Math.round(p * 6)); },
    seal() { setTimeout(() => orb.set('done'), reduced ? 0 : 320); },
    verifying() { orb.set('verify'); },
    flyOff() { orbitOn = false; P.fly = performance.now(); },
    reset() { P.fly = 0; orbitOn = false; step = -1; clearBubbles(); orb.set('idle'); },
  };
}
