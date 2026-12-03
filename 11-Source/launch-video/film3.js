/* Launch film v3: every style is a function of t (seconds); renderAt(t) resolves once both WebGL layers are drawn.
   A and C reuse the v2 timing and styles exactly (C shifted by +3.0 s). The phones, cards, sparkles and trust tiles are real 3D.
   Variants: ?a=1 (depth field of glints) | ?a=2 (one hero glint); ?e=1 (one promise at a time) | ?e=2 (row of three);
   ?t=cut: hard cuts customer → business (9.6 s) and approve → done (18.0 s internal) instead of whips (v5, round V3).
   v6 (round V3 answers): hard cuts by default (?t=whip for v4's whips); the slowed film clock in warp.json; the iPhone 18 Pro rebuild
   (?f=silver|black|glacier|burgundy); one move per beat with continuous drift; the whole keyboard in frame; iOS push transitions. */
import * as THREE from 'three';
import { createStage, createPhone, createShadow, roundedRect, PH } from '/lv/phone3d.js';
import { statusBar, homeIndicator, keyboard, typingState } from '/lv/ioskb.js';

const Q = new URLSearchParams(location.search), VA = Q.get('a') || '1', VE = Q.get('e') || '1', CUT = Q.get('t') !== 'whip', FIN = Q.get('f') || 'silver';
const TC1 = 9.6, TC2 = 18.0;   // cut points (internal clock), on the music's bar line and beat
const $ = s => document.querySelector(s);
const cb = (x1, y1, x2, y2) => { const B = (a, b, u) => 3 * (1 - u) * (1 - u) * u * a + 3 * (1 - u) * u * u * b + u * u * u;
  return x => { if (x <= 0) return 0; if (x >= 1) return 1; let lo = 0, hi = 1; for (let k = 0; k < 28; k++) { const m = (lo + hi) / 2; if (B(x1, x2, m) < x) lo = m; else hi = m; } return B(y1, y2, (lo + hi) / 2); }; };
const ease = cb(0.2, 0, 0, 1), whip = cb(0.7, 0, 0.16, 1), inout = cb(0.45, 0, 0.55, 1), out = cb(0.3, 0, 0.8, 0.15);
// camera move (v5, measured against the fomo films): speed peaks at 23% of the move, then a long glide to rest
const MV = cb(0.35, 0, 0.1, 1);
const lin = (t, a, d) => Math.max(0, Math.min(1, (t - a) / d));
const mix = (a, b, p) => a + (b - a) * p;
const f2 = v => v.toFixed(2), f4 = v => v.toFixed(4);
const DEG = Math.PI / 180;

/* ---------- timeline ---------- */
const SC = 3.0;     // C and D: v2 time + 3.0
const SE2 = 7.0;    // E2 (the v2 row): v2 time + 7.0
const SF = 7.2;     // F: v2 time + 7.2
// the film clock (v6): phone scenes play slower; A, C (with its hold), E1 and F at 1x. Internal time drives everything below.
const WARP = await (await fetch('/lv/warp.json')).json();
export const END = WARP.end;
function toInternal(T) {
  let F = 0;
  for (const s of WARP.segs) {
    if (s[0] === 'hold') { if (T < F + s[2]) return s[1]; F += s[2]; continue; }
    const [a, b, k] = s, d = (b - a) * k; if (T < F + d) return a + (T - F) / k; F += d;
  }
  return WARP.segs[WARP.segs.length - 1][1];
}
// scene C holds its line 0.3 s longer (founder, round V2): the film's clock pauses at 13.5 s for 0.3 s
const holdC = T => T < 13.5 ? T : T < 13.8 ? 13.5 : T - 0.3;

/* ---------- backgrounds (v2 B window unchanged; D window shifted) ---------- */
const RINGS = [[-16, 110, 1500], [-16, 110, 1150], [-16, 110, 820], [116, -12, 1300], [116, -12, 940], [116, -12, 600]];
$('#violet').innerHTML = RINGS.map(([x, y, d]) => `<i style="left:${x}%;top:${y}%;width:${d}px;height:${d}px;margin:${-d / 2}px 0 0 ${-d / 2}px"></i>`).join('');
const rings = [...document.querySelectorAll('#violet i')];
function violet(t) {
  let clip = 'inset(0 0 100% 0)';
  if (t >= 2.2 && t < 9.9) {
    const a = whip(lin(t, 2.22, 0.4)), b = CUT ? +(t >= TC1) : whip(lin(t, 9.45, 0.38));
    clip = `inset(${f2((1 - a) * 100)}% ${f2(b * 100)}% 0 0)`;
  } else if (t >= 11.2 + SC && t < (CUT ? TC2 : 17.95)) {
    const a = whip(lin(t, 11.22 + SC, 0.38)), b = CUT ? +(t >= TC2) : whip(lin(t, 17.55, 0.38));
    clip = `inset(0 0 ${f2(b * 100)}% ${f2((1 - a) * 100)}%)`;
  } else if (t >= 21.2 && t < 24.25) {      // E on the color field (the last third was all dark)
    const a = whip(lin(t, 21.22, 0.4)), b = whip(lin(t, 23.82, 0.38));
    clip = `inset(${f2(b * 100)}% 0 ${f2((1 - a) * 100)}% 0)`;
  }
  $('#violet').style.clipPath = clip;
  rings.forEach((r, k) => { r.style.transform = `scale(${f4(1 + 0.012 * t + 0.002 * k * t)})`; });
}

/* ---------- kinetic type (v2 function, unchanged) ---------- */
const kins = {};
document.querySelectorAll('.kin').forEach(k => { kins[k.id] = [...k.querySelectorAll('span')]; });
function kin(id, tin, tout, { stagger = 0.075, rise = 34, outRise = 70, blur = 18, scale0 = 1.04 } = {}) {
  const words = kins[id], el = $('#' + id);
  return t => {
    if (t < tin - 0.05 || t > tout + 0.6) { el.style.visibility = 'hidden'; return; }
    el.style.visibility = 'visible';
    words.forEach((w, k) => {
      const pin = ease(lin(t, tin + k * stagger, 0.5)), po = out(lin(t, tout + k * 0.03, 0.32));
      const b = (1 - pin) * blur + po * 14, y = (1 - pin) * rise - po * outRise, s = 1 + (1 - pin) * (scale0 - 1);
      w.style.opacity = f4(pin * (1 - po));
      w.style.filter = b > 0.05 ? `blur(${f2(b)}px)` : 'none';
      w.style.transform = `translateY(${f2(y)}px) scale(${f4(s)})`;
    });
  };
}
const K = [kin('kA', 0.15, 2.2, { stagger: 0.11 }), kin('kB1', 2.85, 4.6), kin('kB2', 4.95, 7.05), kin('kB3', 7.75, CUT ? 9.2 : 9.4),
  kin('kZ0', CUT ? 9.68 : 9.85, 12.45, { blur: 10, rise: 20 }), kin('kZ1', CUT ? 9.78 : 9.95, 12.45), kin('kZ2', 10.62, 12.45),
  kin('kC1', 9.75 + SC, 10.5 + SC, { stagger: 0.06 }), kin('kC2', 10.62 + SC, 11.2 + SC, { stagger: 0.1, scale0: 1.08 }),
  kin('kD1', 16.68, 17.5), kin('kDn', CUT ? 18.1 : 18.15, 21.0)];

/* ---------- WebGL layers ---------- */
const W = 1920, H = 1080, DPR = window.devicePixelRatio || 1;
// at 2x the frame is supersampled anyway: no MSAA buffers (they quadruple GPU memory at 4K)
const back = createStage($('#glb'), W, H, DPR, DPR < 2), front = createStage($('#glf'), W, H, DPR, DPR < 2);
const DIST = (H / 2) / Math.tan(15 * DEG);
for (const st of [back, front]) { st.camera.position.set(0, 0, DIST); st.camera.lookAt(0, 0, 0); st.camera.near = 100; st.camera.far = 8000; st.camera.updateProjectionMatrix(); }
// a frame pixel at depth z (z toward the camera) in world space
const worldAt = (px, py, z = 0) => new THREE.Vector3((px - W / 2) * (DIST - z) / DIST, (H / 2 - py) * (DIST - z) / DIST, z);

/* ---------- phones ---------- */
const S = 5.936;                    // px per mm at zoom 1 (the v2 phone's size)
const SW = 1572, SH = 3408, KX = 4; // screen canvas: 393 x 852 css at 4x
function makePhone() {
  const ph = createPhone(SW, SH, FIN, back.phoneEnv);
  ph.group.scale.setScalar(S);
  const shadow = createShadow(); shadow.scale.set(PH.w * 1.7, PH.h * 1.2, 1); shadow.position.set(6, -16, -40); ph.group.add(shadow);
  back.scene.add(ph.group);
  return { ph, ctx: ph.canvas.getContext('2d'), key: '', shadow, cards: {} };
}
const phA = makePhone(), phB = makePhone();
const [SWmm, SHmm] = phA.ph.screenMM;
const local = (sx, sy, dz = 0) => new THREE.Vector3((sx / 393 - 0.5) * SWmm, (0.5 - sy / 852) * SHmm, PH.d / 2 + 0.06 + dz);

/* recorded app frames (the real app on a virtual clock), 30 fps, 4x */
// v7: the app re-recorded at 60 fps (JPEG q97) for the 60 fps film
const AFPS = 60, COUNT = { intake: 600, proposal: 252, bizhome: 144, bizquote: 264, done: 264 };
const imgCache = new Map();
function frameImg(name, tau) {
  const i = Math.max(1, Math.min(COUNT[name], Math.round(tau * AFPS) + 1));
  const src = `/lv/appframes60/${name}/${String(i).padStart(4, '0')}.jpg`;
  let im = imgCache.get(src);
  if (!im) { im = new Image(); im.src = src; im.ready = im.decode().then(() => im).catch(() => im); imgCache.set(src, im);
    if (imgCache.size > 6) imgCache.delete(imgCache.keys().next().value); }
  return im;
}
// remap tables: [t0, t1, name, tau0, tau1]
const REMAP = {
  // typing plays 1:1 (25 characters a second), the full line holds before Send, the AI's wait is cut short, the question holds a second
  B: [[2.3, 2.6, 'intake', 0.15, 0.45], [2.6, 4.08, 'intake', 0.45, 1.93], [4.08, 4.6, 'intake', 1.93, 2.58], [4.6, 4.92, 'intake', 2.58, 3.9],
      [4.92, 6.15, 'intake', 3.9, 5.1], [6.15, 7.0, 'intake', 5.1, 5.95], [7.0, 7.3, 'intake', 5.95, 6.42], [7.3, 7.62, 'intake', 6.42, 7.55], [7.62, 10.0, 'intake', 7.55, 9.93]],
  // v6: business home → (iOS push at 10.45) → the quote screen, which waits out the push before the price is typed
  Z: [[9.3, 10.45, 'bizhome', -0.1, 0.95], [10.45, 10.85, 'bizquote', 0.38, 0.38], [10.85, 11.45, 'bizquote', 0.38, 1.05], [11.45, 11.95, 'bizquote', 1.05, 1.3],
      [11.95, 12.25, 'bizquote', 1.3, 2.0], [12.25, 13.0, 'bizquote', 2.0, 2.75]],
  D: [[14.2, 15.45, 'proposal', -0.2, 0.55], [15.45, 17.4, 'proposal', 1.4, 3.35], [17.4, 18.3, 'proposal', 3.35, 4.2]],
  N: [[17.55, 18.6, 'done', -0.15, 0.8], [18.6, 19.25, 'done', 0.8, 1.45], [19.25, 20.05, 'done', 1.45, 1.9], [20.05, 20.55, 'done', 1.9, 3.15], [20.55, 21.7, 'done', 3.15, 4.3]],
};
function appAt(scene, t) {
  const m = REMAP[scene]; let s = m[0];
  for (const seg of m) if (t >= seg[0]) s = seg;
  return [s[2], mix(s[3], s[4], Math.min(1, (t - s[0]) / (s[1] - s[0])))];
}

/* cards that lift off the screen (css rects in the app frame, below the 59 px status bar) */
const CARDS = {
  ready: { x: 18, y: 127, w: 355, h: 300, r: 22, dx: -22, ry: 12 },
  quote: { x: 20, y: 311, w: 353, h: 245, r: 22, dx: 24, ry: -12 },
  photo: { x: 18, y: 178, w: 357, h: 220, r: 16, dx: -13, ry: 12 },
};
function makeCard(P, key) {
  const c = CARDS[key], wmm = c.w / 393 * SWmm, hmm = c.h / 852 * SHmm, rmm = c.r / 393 * SWmm;
  const cvs = document.createElement('canvas'); cvs.width = c.w * KX; cvs.height = c.h * KX;
  const tex = new THREE.CanvasTexture(cvs); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const g = new THREE.Group();
  const geo = new THREE.ShapeGeometry(roundedRect(wmm, hmm, rmm), 32);
  const p = geo.attributes.position, uv = geo.attributes.uv;
  for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / wmm + 0.5, p.getY(i) / hmm + 0.5);
  const face = new THREE.Mesh(geo, new THREE.MeshPhysicalMaterial({ color: 0x000000, emissive: 0xffffff, emissiveMap: tex, roughness: 0.15, clearcoat: 1, clearcoatRoughness: 0.03, toneMapped: false }));
  face.position.z = 0.9; g.add(face);
  const edge = new THREE.Mesh(new THREE.ExtrudeGeometry(roundedRect(wmm - 0.3, hmm - 0.3, rmm - 0.15), { depth: 0.3, bevelEnabled: true, bevelThickness: 0.05, bevelSize: 0.15, bevelSegments: 2, curveSegments: 32 }),
    new THREE.MeshPhysicalMaterial({ color: 0x2a2140, metalness: 0.7, roughness: 0.25, clearcoat: 1, envMapIntensity: 2 }));
  g.add(edge);
  const sh = createShadow(); sh.material.opacity = 0; sh.scale.set(wmm * 1.25, hmm * 1.3, 1); P.ph.group.add(sh);
  g.visible = false; P.ph.group.add(g);
  return P.cards[key] = { c, cvs, cx: cvs.getContext('2d'), tex, g, sh, wmm, hmm, src: '' };
}
makeCard(phA, 'ready'); makeCard(phA, 'quote'); makeCard(phB, 'photo');

function drawScreen(P, img, lift, kb, push, taps = []) {
  const key = img.src + (lift ? `|${lift.key}` : '') + (kb ? `|${kb.slide.toFixed(3)}|${kb.type}|${kb.pressed}|${kb.shift}|${kb.raise.toFixed(1)}|${kb.suggestions}` : '')
    + (push ? `|push${push.p.toFixed(4)}` : '') + taps.map(q => `|tap${q.x},${q.a.toFixed(3)},${q.r.toFixed(2)}`).join('');
  if (P.key === key) return; P.key = key;
  const c = P.ctx;
  c.fillStyle = 'rgb(7,7,11)'; c.fillRect(0, 0, SW, SH);
  if (push) {        // iOS push: the new screen slides in from the right over the old one, which moves a third of the way left and dims
    const w = 393 * KX, y0 = 59 * KX, hh = 759 * KX, q = push.p, nx = w * (1 - q);
    c.save(); c.beginPath(); c.rect(0, y0, w, hh); c.clip();
    c.drawImage(push.img, -0.3 * w * q, y0, w, hh);
    c.fillStyle = `rgba(0,0,0,${f4(0.28 * q)})`; c.fillRect(0, y0, w, hh);
    const g = c.createLinearGradient(nx - 18 * KX, 0, nx, 0); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${f4(0.32 * (1 - q))})`);
    c.fillStyle = g; c.fillRect(nx - 18 * KX, y0, 18 * KX, hh);
    c.drawImage(img, nx, y0, w, hh);
    c.restore();
  } else c.drawImage(img, 0, 59 * KX, 393 * KX, 759 * KX);
  if (kb && kb.raise > 0.5) {   // the chat's input bar rides up on the keyboard, as it does on iOS
    const y0 = 598, hh = 759 - y0;
    c.fillStyle = 'rgb(7,7,11)'; c.fillRect(0, (59 + y0 - kb.raise) * KX, SW, (hh + kb.raise) * KX);
    c.drawImage(img, 0, y0 * 4, 393 * 4, hh * 4, 0, (59 + y0 - kb.raise) * KX, 393 * KX, hh * KX);
  }
  if (lift) {           // the card has left its place: the page shows through underneath
    const r = lift.card.c; c.fillStyle = 'rgb(7,7,11)'; c.beginPath(); c.roundRect(r.x * KX, (59 + r.y) * KX, r.w * KX, r.h * KX, r.r * KX); c.fill();
  }
  c.save(); c.scale(KX, KX);
  if (kb) keyboard(c, kb);
  for (const q of taps) {          // touch circles: soft, light, no glow; they ride the old screen when a push starts
    const y = q.bar && kb ? q.y - kb.raise : q.y, x = q.x - (push ? 0.3 * 393 * push.p : 0);
    c.globalAlpha = q.a; c.fillStyle = 'rgba(235,235,245,0.4)'; c.strokeStyle = 'rgba(255,255,255,0.55)'; c.lineWidth = 1;
    c.beginPath(); c.arc(x, y, q.r, 0, Math.PI * 2); c.fill(); c.stroke(); c.globalAlpha = 1;
  }
  statusBar(c); homeIndicator(c);
  c.restore();
  P.ph.tex.needsUpdate = true;
}
// the iOS keyboard for each typing moment (slides in film time; keys follow the recorded typing exactly)
const kbEase = cb(0.38, 0.7, 0.125, 1);
const D1 = 'Clean the gutters on my 2-story house.', R1 = 'About 140 feet.';
function keyboardFor(scene, t, tau) {
  if (scene === 'B') {
    const k1 = kbEase(lin(t, 2.42, 0.34)) * (1 - kbEase(lin(t, 4.6, 0.3))), k2 = kbEase(lin(t, 6.0, 0.32)) * (1 - kbEase(lin(t, 7.27, 0.3)));
    if (k1 > 0.001) return { ...typingState(D1, 0.45, 0.04, tau), slide: k1, raise: 0 };
    if (k2 > 0.001) return { ...typingState(R1, 5.1, 0.06, tau), slide: k2, raise: 276 * k2 };
  }
  if (scene === 'Z' && t >= 10.78) {
    const k = kbEase(lin(t, 10.78, 0.3)) * (1 - kbEase(lin(t, 11.38, 0.3)));
    if (k > 0.001) return { type: 'decimal', pressed: typingState('180', 0.45, 0.17, tau).pressed, shift: false, suggestions: null, slide: k, raise: 0 };
  }
  return null;
}
function updateCard(P, key, img, amt, t) {
  const C = P.cards[key];
  if (!amt) { C.g.visible = false; C.sh.material.opacity = 0; return null; }
  if (C.src !== img.src) {
    const r = C.c; C.cx.clearRect(0, 0, C.cvs.width, C.cvs.height); C.cx.save(); C.cx.beginPath(); C.cx.roundRect(0, 0, C.cvs.width, C.cvs.height, r.r * KX); C.cx.clip();
    C.cx.drawImage(img, r.x * KX, r.y * KX, r.w * KX, r.h * KX, 0, 0, C.cvs.width, C.cvs.height); C.cx.restore(); C.tex.needsUpdate = true; C.src = img.src;
  }
  // the card leaves the glass: forward, out past the phone's edge toward open frame, bigger, turned to the camera
  const r = C.c, ctr = local(r.x + r.w / 2, 59 + r.y + r.h / 2), lift = 30 * amt;
  C.g.visible = true;
  C.g.position.set(ctr.x + r.dx * amt, ctr.y + 5 * amt, ctr.z - 0.3 + lift);
  C.g.rotation.set(-6 * DEG * amt + 1.6 * DEG * Math.sin(t * 2.1) * amt, r.ry * DEG * amt, -1.5 * DEG * amt * Math.sign(r.dx));
  C.g.scale.setScalar(1 + 0.22 * amt);
  C.sh.position.set(ctr.x + r.dx * 0.55 * amt, ctr.y - 7 * amt, ctr.z + 0.04); C.sh.material.opacity = 0.9 * amt; C.sh.scale.set(C.wmm * (1.25 + 0.2 * amt), C.hmm * (1.3 + 0.2 * amt), 1);
  return { card: C, key: `${key}${amt > 0 ? 1 : 0}` };
}

/* pose a phone: the screen point (fx, fy) of 393 x 852 lands on frame pixel (tx, ty) at apparent zoom z */
const _e = new THREE.Euler(), _q = new THREE.Quaternion();
function placePhone(P, p) {
  const z = DIST * (1 - 1 / p.zoom);
  const target = worldAt(p.tx, p.ty, z);
  _e.set(p.rx * DEG, p.ry * DEG, (p.rz || 0) * DEG); _q.setFromEuler(_e);
  const L = local(p.fx, p.fy).multiplyScalar(S).applyQuaternion(_q);
  P.ph.group.position.copy(target.sub(L));
  P.ph.group.quaternion.copy(_q);
  P.ph.sheenTex.offset.set(-p.ry / 45 - 0.15 + (p.tx - 960) / 3600 + (p.zoom - 1) * 0.09 + 0.06 * Math.sin(p.t * 0.7), p.rx / 70 + (p.ty - 540) / 5000);
  P.ph.sheen.visible = false;          // v7: no glimmer or light streak on the screen (founder, round V4)
  P.ph.group.visible = true;
}
const phoneWorld = (P, sx, sy, dz = 0) => local(sx, sy, dz).applyMatrix4(P.ph.group.matrixWorld);

function keyed(keys, t) {
  if (t <= keys[0][0]) return { ...keys[0][1] };
  for (let i = 1; i < keys.length; i++) if (t < keys[i][0]) {
    const p = (keys[i][2] || inout)((t - keys[i - 1][0]) / (keys[i][0] - keys[i - 1][0])), a = keys[i - 1][1], b = keys[i][1], o = {};
    for (const k in a) o[k] = mix(a[k], b[k], p); return o;
  }
  return { ...keys[keys.length - 1][1] };
}
const P_ = (zoom, fx, fy, tx, ty, rx, ry) => ({ zoom, fx, fy, tx, ty, rx, ry });
// v6: one camera move per beat on MV (a key's third item is the curve of the segment that ends there); between moves the pose holds
// and a slow continuous drift (scenePhones) keeps the camera alive. Typing shots frame the text and the whole keyboard (S2);
// the AI's question is framed tight (S3). Keys before 2.62 (A's segment), at or after 12.25 (C's lead-in), up to 14.65 (C's exit)
// and from 20.55 (into E1) are v4's, untouched.
const KEYS = {
  B: [[2.40, P_(1.02, 196, 426, 1300, 540, 8, -18)], [2.62, P_(1.08, 196, 426, 1300, 540, 7, -16)],
      [3.45, P_(1.8, 196, 570, 1300, 545, 3, -7), MV], [4.75, P_(1.8, 196, 570, 1300, 545, 3, -7)],         // the text and the whole keyboard; Send, the push
      [5.45, P_(1.6, 196, 385, 1300, 540, 2.5, -6), MV], [5.9, P_(1.6, 196, 385, 1300, 540, 2.5, -6)],     // the AI's question with the request card and reply bar below (S2: fuller)
      [6.55, P_(1.85, 196, 590, 1300, 545, 3, -7), MV], [7.05, P_(1.85, 196, 590, 1300, 545, 3, -7)],      // the reply bar and the keyboard
      [7.95, P_(1.25, 196, 330, 1300, 540, 4, -10), MV], [9.6, P_(1.25, 196, 330, 1300, 540, 4, -10)]],   // out to the ready request
  Z: [[9.45, P_(1.05, 196, 426, 700, 540, 6, 18)], [9.7, P_(1.06, 196, 426, 700, 540, 5, 12)],
      [10.35, P_(1.75, 196, 424, 680, 520, 3, 7), MV], [10.45, P_(1.75, 196, 424, 680, 520, 3, 7)],        // in on the request
      [11.05, P_(2.15, 196, 640, 640, 540, 3, 6), MV], [11.4, P_(2.15, 196, 640, 640, 540, 3, 6)],         // the price and the whole number pad
      [11.9, P_(2.25, 196, 615, 640, 540, 3, 7), MV],                                                     // $180 → $193.50
      [12.25, P_(1.45, 196, 542, 700, 540, 6, 14), MV], [12.6, P_(1.5, 196, 542, 700, 540, 5, 16)]],
  D: [[14.2, P_(1.1, 196, 426, 660, 540, 6, 13)], [14.65, P_(1.3, 196, 492, 660, 540, 6, 15)], [15.3, P_(1.32, 196, 492, 660, 540, 5, 14)],
      [16.1, P_(2.5, 120, 294, 620, 520, 3, 6), MV], [16.4, P_(2.5, 120, 294, 620, 520, 3, 6)],           // straight in to $193.50, held
      [17.05, P_(1.3, 196, 624, 660, 540, 3, 6), MV], [18.0, P_(1.3, 196, 624, 660, 540, 3, 6)]],         // out to Approve
  N: [[17.7, P_(1.08, 196, 426, 1320, 540, 4, -8)], [18.25, P_(1.08, 196, 426, 1320, 540, 4, -8)],
      [19.05, P_(1.55, 196, 347, 1350, 520, 3, -7), MV], [19.85, P_(1.55, 196, 347, 1350, 520, 3, -7)],    // in on the proof
      [20.55, P_(2.6, 140, 459, 1340, 520, 5, -15), MV], [21.3, P_(2.65, 145, 459, 1340, 520, 5, -16)]],   // the code, held
};
// slow continuous drift (S1). Holds: the camera keeps pushing in at 2% a second (internal), and the next move starts from where
// the drift left it, so nothing accumulates across a scene. Plus a gentle turn. Both stay out of the locked hand-overs.
const HOLD_PUSH = 0.035, HOLD_RISE = 14;   // v7 (S3): 3.5% a second and 14 px a second of travel (internal time)
function driftKeys(keys, protectFrom = Infinity) {
  const out = [[keys[0][0], { ...keys[0][1] }]];
  for (let i = 1; i < keys.length; i++) {
    const [t, p, curve] = keys[i], a = out[i - 1], hold = !curve && p.zoom === keys[i - 1][1].zoom && p.fx === keys[i - 1][1].fx && p.fy === keys[i - 1][1].fy;
    if (hold && t <= protectFrom) out.push([t, { ...p, zoom: a[1].zoom * (1 + HOLD_PUSH * (t - a[0])), ty: a[1].ty - HOLD_RISE * (t - a[0]) }, x => x]);
    else out.push([t, { ...p }, curve]);
  }
  return out;
}
for (const [k, from] of [['B', Infinity], ['Z', 12.25], ['D', Infinity], ['N', 20.55]]) KEYS[k] = driftKeys(KEYS[k], from);
function drift(p, t, t0, dir, fade = 1) {
  const d = Math.max(0, t - t0) * fade;
  p.ry += dir * 0.4 * d;
}
// taps (v7): [time, x, y in screen points, rides the raised reply bar]
const TAPS = { B: [[4.52, 332, 431], [7.28, 344.5, 757.2, true]], Z: [[10.33, 206.5, 634.3], [12.45, 196.5, 544.3]],
  D: [[15.3, 95.3, 581.3], [17.05, 196.5, 721.3]], N: [[18.38, 196.5, 502.3]] };
function tapsFor(scene, t) {
  const out = [];
  for (const [t0, x, y, bar] of TAPS[scene] || []) {
    const u = t - t0 + 0.06;                       // the circle lands a hair before the press registers
    if (u < 0 || u > 0.5) continue;
    const a = u < 0.07 ? u / 0.07 : u < 0.2 ? 1 : 1 - (u - 0.2) / 0.3, r = 21 * (u < 0.07 ? 0.75 + 0.25 * u / 0.07 : 1 + 0.12 * Math.max(0, u - 0.2) / 0.3);
    out.push({ x, y, bar, a: Math.max(0, a), r });
  }
  return out;
}
// iOS push transitions (S4): [start, old screen, old frame time, new screen's first usable frame time]
const PUSH = { B: [4.6, 'intake', 2.57, 2.6], Z: [10.45, 'bizhome', 0.95, 0.38], D: [15.45, 'proposal', 0.55, 1.4], N: [18.5, 'done', 0.7, 0.95] };
const PUSHD = 0.45, pushEase = cb(0.25, 0.8, 0.2, 1);
function pushFor(scene, t, tau) {
  const q = PUSH[scene]; if (!q || t < q[0]) return { tau, push: null };
  const p = pushEase(lin(t, q[0], PUSHD));
  return { tau: Math.max(tau, q[3]), push: p < 1 ? { old: q[1], oldTau: q[2], p } : null };
}
function scenePhones(t) {
  const list = [];
  if (t >= 2.3 && t < (CUT ? TC1 : 9.95)) {          // B: the customer's intake on violet
    const p = keyed(KEYS.B, t), e = ease(lin(t, 2.32, 0.85)), x = CUT ? 0 : whip(lin(t, 9.45, 0.4));
    p.ty += (1 - e) * 900; p.rx += (1 - e) * 34; p.ry += (1 - e) * -10;
    p.tx -= x * 1700; p.ry += x * 30;
    drift(p, t, 2.4, -1);
    const [name, tau0] = appAt('B', t), lift = ease(lin(t, 7.95, 0.5)), { tau, push } = pushFor('B', t, tau0);
    list.push({ P: phA, p, name, tau, push, taps: tapsFor('B', t), card: tau >= 7.6 ? ['ready', lift] : null, kb: keyboardFor('B', t, tau) });
  }
  if (t >= (CUT ? TC1 : 9.45) && t < 12.95) {         // business beat: request in, quote out
    const p = keyed(KEYS.Z, t), xi = CUT ? 1 : whip(lin(t, 9.48, 0.42)), xo = whip(lin(t, 12.5, 0.4));
    p.tx += (1 - xi) * 1500; p.ry += (1 - xi) * -35; p.tx -= xo * 1500; p.ry += xo * 35;
    drift(p, t, 9.6, 1, 1 - MV(lin(t, 11.9, 0.35)));     // gone by 12.25, C's lead-in
    const [name, tau0] = appAt('Z', t), { tau, push } = pushFor('Z', t, tau0);
    list.push({ P: phB, p, name, tau, push, taps: tapsFor('Z', t), card: null, kb: keyboardFor('Z', t, tau), glow: 1 - xo });
  }
  if (t >= 11.2 + SC && t < (CUT ? TC2 : 17.95)) {   // D: choose and approve, on violet
    const p = keyed(KEYS.D, t), e = ease(lin(t, 11.24 + SC, 0.8)), x = CUT ? 0 : whip(lin(t, 17.55, 0.4));
    p.tx += (1 - e) * 1400; p.rx += (1 - e) * 4; p.ry += (1 - e) * 21;
    p.zoom *= 1 - Math.sin(Math.PI * lin(t, 17.05, 0.22)) * 0.012;
    p.ty += x * 1300; p.rx += x * 30;
    drift(p, t, 14.65, 1);
    const [name, tau0] = appAt('D', t), { tau, push } = pushFor('D', t, tau0);
    const lift = tau < 0.6 ? ease(lin(t, 14.55, 0.38)) * (1 - ease(lin(t, 15.3, 0.12))) : 0;
    list.push({ P: phA, p, name, tau, push, taps: tapsFor('D', t), card: tau < 0.6 ? ['quote', lift] : null });
  }
  if (t >= (CUT ? TC2 : 17.55) && t < 21.65) {       // done: proof, then the completion code
    const p = keyed(KEYS.N, t), xi = CUT ? 1 : whip(lin(t, 17.62, 0.42)), xo = whip(lin(t, 21.2, 0.4));
    p.tx += (1 - xi) * 1500; p.ry += (1 - xi) * -30; p.ty -= xo * 1300; p.rx -= xo * 30;
    drift(p, t, 18.0, -1, 1 - MV(lin(t, 19.85, 0.7)));   // gone by 20.55, before the hand-over to E1
    const [name, tau0] = appAt('N', t), { tau, push } = pushFor('N', t, tau0);
    const lift = ease(lin(t, 19.3, 0.3)) * (1 - ease(lin(t, 19.85, 0.15)));
    list.push({ P: phB, p, name, tau, push, taps: tapsFor('N', t), card: tau >= 1.3 && tau <= 1.95 ? ['photo', lift] : null, glow: 1 - xo });
  }
  return list;
}

/* ---------- 3D glints ---------- */
function starGeo() {
  const s = new THREE.Shape(), k = 0.16;
  s.moveTo(0, 1); s.quadraticCurveTo(k, k, 1, 0); s.quadraticCurveTo(k, -k, 0, -1); s.quadraticCurveTo(-k, -k, -1, 0); s.quadraticCurveTo(-k, k, 0, 1);
  const g = new THREE.ExtrudeGeometry(s, { depth: 0.04, bevelEnabled: true, bevelThickness: 0.16, bevelSize: 0.07, bevelSegments: 3, curveSegments: 10 });
  g.center(); return g;
}
function spriteTex(draw, w = 256, h = 256) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
const GLOW = spriteTex((x, w, h) => { const g = x.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2);
  g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.12, 'rgba(240,226,255,0.7)'); g.addColorStop(0.4, 'rgba(178,140,255,0.18)'); g.addColorStop(1, 'rgba(120,70,255,0)'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
const STREAK = spriteTex((x, w, h) => { const g = x.createLinearGradient(0, 0, w, 0);
  g.addColorStop(0, 'rgba(200,170,255,0)'); g.addColorStop(0.5, 'rgba(255,255,255,1)'); g.addColorStop(1, 'rgba(200,170,255,0)'); x.fillStyle = g;
  const v = x.createLinearGradient(0, 0, 0, h); x.fillRect(0, h / 2 - 3, w, 6); x.globalCompositeOperation = 'destination-in'; v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(0.5, '#000'); v.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = v; x.fillRect(0, 0, w, h); }, 512, 32);
const BOKEH = spriteTex((x, w, h) => { const g = x.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2);
  g.addColorStop(0, 'rgba(196,170,255,0.30)'); g.addColorStop(0.7, 'rgba(184,156,255,0.34)'); g.addColorStop(0.86, 'rgba(214,196,255,0.40)'); g.addColorStop(1, 'rgba(214,196,255,0)'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
const SGEO = starGeo();
// a soft violet backlight behind the phone on the dark scenes (glows allowed in video, founder round V2)
const BACKLIGHT = new THREE.Sprite(new THREE.SpriteMaterial({ map: GLOW, color: 0x6c3dff, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, toneMapped: false, opacity: 0 }));
BACKLIGHT.renderOrder = -1; back.scene.add(BACKLIGHT);
function makeGlint(scene) {
  const mesh = new THREE.Mesh(SGEO, new THREE.MeshPhysicalMaterial({ color: 0xffffff, emissive: 0xd8c8ff, emissiveIntensity: 0.55, metalness: 0.15, roughness: 0.1,
    clearcoat: 1, clearcoatRoughness: 0.02, iridescence: 0.9, iridescenceIOR: 1.7, envMapIntensity: 3, transparent: true }));
  const glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: GLOW, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, toneMapped: false }));
  const streak = new THREE.Sprite(new THREE.SpriteMaterial({ map: STREAK, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, toneMapped: false }));
  const bokeh = new THREE.Sprite(new THREE.SpriteMaterial({ map: BOKEH, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, toneMapped: false }));
  for (const o of [mesh, glow, streak, bokeh]) { o.visible = false; scene.add(o); }
  glow.renderOrder = streak.renderOrder = bokeh.renderOrder = 5;
  return { mesh, glow, streak, bokeh };
}
const POOL = { back: Array.from({ length: 16 }, () => makeGlint(back.scene)), front: Array.from({ length: 30 }, () => makeGlint(front.scene)) };
/* g: { pos (world), size (px half-extent), a (0..1), spin, tilt, flare (0..1), kind: 'star' | 'bokeh' } */
function drawGlints(list) {
  const used = { back: 0, front: 0 };
  for (const g of list) {
    const layer = g.layer || (g.pos.z >= 0 ? 'front' : 'back'), pool = POOL[layer];
    if (used[layer] >= pool.length) continue;
    const o = pool[used[layer]++];
    if (g.kind === 'bokeh') {
      o.bokeh.visible = true; o.bokeh.position.copy(g.pos); o.bokeh.scale.set(g.size * 2 * (g.stretch || 1), g.size * 2, 1); o.bokeh.material.opacity = g.a; o.bokeh.material.rotation = g.angle || 0;
      continue;
    }
    o.mesh.visible = g.a > 0.01; o.mesh.position.copy(g.pos); o.mesh.scale.set(g.size, g.size, g.size * 0.9);
    o.mesh.rotation.set(g.tilt || 0.35, g.spin || 0, (g.roll || 0)); o.mesh.material.opacity = Math.min(1, g.a * 1.3);
    o.glow.visible = true; o.glow.position.copy(g.pos); o.glow.scale.setScalar(g.size * (3.2 + 3.5 * (g.flare || 0))); o.glow.material.opacity = g.a * (0.5 + 0.5 * (g.flare || 0));
    if (g.flare > 0.02) { o.streak.visible = true; o.streak.position.copy(g.pos); o.streak.scale.set(g.size * 16 * g.flare, g.size * 0.9, 1); o.streak.material.opacity = g.flare * g.a * 0.85; }
  }
  for (const layer of ['back', 'front']) for (let i = used[layer]; i < POOL[layer].length; i++) { const o = POOL[layer][i]; o.mesh.visible = o.glow.visible = o.streak.visible = o.bokeh.visible = false; }
  return used;
}
// a short burst: anchor (world) + offsets [dx, dy, size, delay, dz]
function burst(list, t, t0, anchor, items, opts = {}) {
  for (const [dx, dy, size, delay, dz = 0] of items) {
    const p = lin(t, t0 + delay, opts.life || 0.62); if (p <= 0 || p >= 1) continue;
    const k = Math.sin(Math.PI * p), A = anchor();
    list.push({ pos: new THREE.Vector3(A.x + dx, A.y - dy, A.z + dz + 40), size: 22 * size * (0.25 + 0.75 * k), a: k,
      spin: -0.75 + 1.5 * p, tilt: 0.4 - 0.3 * p, roll: 0.3 * p, flare: Math.max(0, Math.sin(Math.PI * lin(p, 0.15, 0.5))) * (size > 0.8 ? 1 : 0.35), layer: opts.layer });
  }
}
const textAnchor = (el, fx, fy, z = 0) => () => { const r = el.getBoundingClientRect(); return worldAt(r.left + r.width * fx, r.top + r.height * fy, z); };
// variant A1: six sharp glints within about 1.5 cap heights of the line, kept clear of the letters; three defocused glints crossing
// close to the lens (size, softness and speed rise with nearness); the hero glint flares on the full stop with a light sweep.
const rnd = (s => () => (s = (s * 16807) % 2147483647) / 2147483647)(9157);
let FIELD = null;
function fieldFor(box, glyphs) {
  const pts = [], keep = 26;
  const clear = (x, y) => glyphs.every(g => x < g.left - keep || x > g.right + keep || y < g.top - keep || y > g.bottom + keep);
  const slots = [[-0.06, 0.08], [0.2, -0.16], [0.52, -0.2], [1.03, 0.22], [0.86, 1.1], [0.1, 1.08]];
  slots.forEach(([u, v], k) => {
    let x = box.left + box.width * u, y = box.top + box.height * v, tries = 0;
    while (!clear(x, y) && tries++ < 40) { x += (u < 0.5 ? -9 : 9); y += (v < 0.5 ? -7 : 7); }
    pts.push({ x, y, z: [-180, 120, -60, 160, -120, 60][k], t0: 1.16 + 0.09 * k + 0.05 * rnd(), life: 0.62, size: [0.42, 0.55, 0.36, 0.62, 0.4, 0.48][k], spin: 6 * rnd() });
  });
  const near = [[-0.25, 0.9, 1250, -1], [1.18, -0.25, 1150, 1], [0.62, 1.5, 1050, 1]].map(([u, v, z, d], k) => ({ u, v, z, d, t0: 1.12 + 0.18 * k, life: 0.9 }));
  return { pts, near };
}
function sweepHd(t) {
  const hd = kins.kA[3], p = lin(t, 1.32, 0.62);
  if (VA !== '1' || p <= 0 || p >= 1) { hd.style.backgroundImage = ''; return; }
  const x = -30 + 160 * cb(0.35, 0, 0.25, 1)(p), a = Math.sin(Math.PI * p) * 0.85;
  hd.style.backgroundImage = `linear-gradient(104deg, rgba(255,255,255,0) ${f2(x - 9)}%, rgba(255,250,255,${f2(a)}) ${f2(x)}%, rgba(255,255,255,0) ${f2(x + 9)}%), linear-gradient(116deg, #6a3aff 0%, #7242ff 37.7%, #9a37fb 38.3%, #a849fb 73.7%, #e4b2fa 74.3%, #efcbfc 100%)`;
}
function sparkA(list, t) {
  sweepHd(t);
  if (t < 1.05 || t > 2.45) return;
  const hd = kins.kA[3], box = $('#kA').getBoundingClientRect(), r = hd.getBoundingClientRect();
  const hero = worldAt(r.right - 4, r.top + 26, 120);
  if (VA === '1') {
    if (!FIELD) FIELD = fieldFor(box, kins.kA.map(w => w.getBoundingClientRect()));
    const dolly = 160 * (t - 1.1);
    for (const f of FIELD.pts) {
      const p = lin(t, f.t0, f.life); if (p <= 0 || p >= 1) continue;
      const k = Math.sin(Math.PI * p), pos = worldAt(f.x, f.y, f.z); pos.z += dolly;
      list.push({ pos, size: 22 * f.size * (0.3 + 0.7 * k), a: k, spin: 0.8 * Math.sin(f.spin + 3 * p), tilt: 0.45, roll: 0.25, flare: 0, layer: 'front' });
    }
    for (const n of FIELD.near) {         // close to the lens: large, soft, moving fast across the frame
      const p = lin(t, n.t0, n.life); if (p <= 0 || p >= 1) continue;
      const k = Math.sin(Math.PI * p), px = box.left + box.width * n.u + n.d * 520 * (p - 0.5), py = box.top + box.height * n.v - 120 * (p - 0.5);
      list.push({ kind: 'bokeh', pos: worldAt(px, py, n.z), size: 95 + 40 * (n.z - 1000) / 250, a: 0.2 * k, stretch: 1.9, angle: -0.22 * n.d, layer: 'front' });
    }
    burst(list, t, 1.42, () => hero, [[0, 0, 1.35, 0], [44, -36, 0.5, 0.08, -160]], { life: 0.7, layer: 'front' });
  } else {
    // one hero glint flies in from deep behind the line, turns to catch the key light, flares on the full stop, then rests
    const p = cb(0.15, 0.6, 0.2, 1)(lin(t, 1.08, 0.42)), fade = 1 - ease(lin(t, 1.95, 0.32)), arrive = Math.sin(Math.PI * lin(t, 1.42, 0.34));
    const from = worldAt(r.right + 330, r.top - 230, -1600);
    const pos = from.clone().lerp(hero, p);
    list.push({ pos, size: 42 * (0.35 + 0.65 * p) * (1 + 0.12 * arrive), a: Math.min(1, lin(t, 1.08, 0.12)) * fade,
      spin: (1 - p) * 4 * Math.PI + 0.5 * (t - 1.5), tilt: 0.55 - 0.3 * p, roll: (1 - p) * 0.8, flare: arrive, layer: pos.z >= 0 ? 'front' : 'back' });
    burst(list, t, 1.5, () => hero, [[46, -38, 0.45, 0, -200], [-34, 30, 0.32, 0.1, 160]], { life: 0.6 });
  }
}

/* ---------- trust tiles (E) ---------- */
const ICONS = ['hx-i-price-24', 'hx-i-insured-24', 'hx-i-reviewed-24'];
function iconTex(id) {
  const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d');
  const g = x.createLinearGradient(0, 0, 512, 512); g.addColorStop(0, '#2a1a44'); g.addColorStop(0.55, '#150d24'); g.addColorStop(1, '#0d0817'); x.fillStyle = g; x.fillRect(0, 0, 512, 512);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const sym = document.getElementById(id), ser = new XMLSerializer();
  const inner = [...sym.childNodes].map(n => ser.serializeToString(n)).join('');
  const im = new Image(); im.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="300" height="300">${inner}</svg>`);
  t.ready = im.decode().then(() => { x.drawImage(im, 106, 106, 300, 300); t.needsUpdate = true; });
  return t;
}
const ITEX = ICONS.map(iconTex);
function makeTile() {
  const g = new THREE.Group(), r = 0.235;
  const body = new THREE.Mesh(new THREE.ExtrudeGeometry(roundedRect(0.94, 0.94, r), { depth: 0.12, bevelEnabled: true, bevelThickness: 0.03, bevelSize: 0.03, bevelSegments: 4, curveSegments: 24 }),
    new THREE.MeshPhysicalMaterial({ color: 0x1d1233, metalness: 0.8, roughness: 0.2, clearcoat: 1, clearcoatRoughness: 0.04, envMapIntensity: 2.6, iridescence: 0.35 }));
  body.position.z = -0.06; g.add(body);
  const faceGeo = new THREE.ShapeGeometry(roundedRect(0.9, 0.9, r - 0.02), 24); const p = faceGeo.attributes.position, uv = faceGeo.attributes.uv;
  for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / 0.9 + 0.5, p.getY(i) / 0.9 + 0.5);
  const mk = () => new THREE.Mesh(faceGeo, new THREE.MeshPhysicalMaterial({ color: 0x000000, emissive: 0xffffff, emissiveMap: ITEX[0], roughness: 0.12, clearcoat: 1, clearcoatRoughness: 0.02 }));
  const f = mk(), b = mk(); f.position.z = 0.0961; b.position.z = -0.0961; b.rotation.y = Math.PI; g.add(f, b);
  g.visible = false; back.scene.add(g);
  return { g, f, b };
}
const TILES = [makeTile(), makeTile(), makeTile()];
const trust = [...document.querySelectorAll('#trust .t')], trust1 = [...document.querySelectorAll('#trust1 p')];
function trustE(t) {
  const tv = t - SE2;                      // v2 time (row variant)
  $('#trust').style.visibility = VE === '2' && tv > 14.3 && tv < 17.1 ? 'visible' : 'hidden';
  $('#trust1').style.visibility = VE === '1' && t > 21.25 && t < 24.15 ? 'visible' : 'hidden';
  TILES.forEach(T => { T.g.visible = false; });
  if (VE === '2') {
    if (!(tv > 14.3 && tv < 17.1)) return;
    const o = 1 - ease(lin(tv, 16.55, 0.35));
    trust.forEach((el, k) => {
      const p = ease(lin(tv, 14.58 + k * 0.32, 0.55)), ic = el.querySelector('svg'), tx = el.querySelector('p');
      ic.style.visibility = 'hidden';
      const r = ic.getBoundingClientRect(), T = TILES[k];
      T.g.visible = p * o > 0.001; T.f.material.emissiveMap = ITEX[k];
      T.g.position.copy(worldAt(r.left + r.width / 2, r.top + r.height / 2 + (1 - p) * 40, -40 + (1 - p) * -300));
      T.g.scale.setScalar(150 * (0.7 + 0.3 * p) * (0.92 + 0.08 * o));
      T.g.rotation.set((1 - p) * 0.9 + 0.12, (1 - p) * -1.6 + 0.28 * Math.sin(tv * 1.6 + k * 1.3) - (1 - o) * 0.9, 0);
      const q = ease(lin(tv, 14.66 + k * 0.32, 0.55));
      tx.style.opacity = f4(q * o); tx.style.filter = q < 1 ? `blur(${f2((1 - q) * 12)}px)` : 'none'; tx.style.transform = `translateY(${f2((1 - q) * 24 - (1 - o) * 30)}px)`;
    });
    return;
  }
  if (!(t > 21.25 && t < 24.15)) return;
  // one promise at a time: a single tile turns to show each promise; its line swaps beside it
  const SL = [21.45, 22.4, 23.25], o = 1 - ease(lin(t, 23.82, 0.3)), e = ease(lin(t, 21.28, 0.45));
  const T = TILES[0]; T.g.visible = true;
  const flip = k => ease(lin(t, SL[k] - 0.22, 0.2));
  const turns = flip(1) + flip(2), cur = Math.min(2, Math.floor(turns + 0.5));
  const lo = Math.floor(turns), frac = turns - lo;
  T.f.material.emissiveMap = ITEX[lo % 2 === 0 ? Math.min(lo, 2) : Math.min(lo + 1, 2)];
  T.b.material.emissiveMap = ITEX[lo % 2 === 0 ? Math.min(lo + 1, 2) : Math.min(lo, 2)];
  T.g.position.copy(worldAt(700, 540 + (1 - e) * 60, -260 * (1 - e) - (1 - o) * 200));
  T.g.scale.setScalar(250 * (0.75 + 0.25 * e));
  T.g.rotation.set(0.16 + (1 - e) * 0.6 + 0.04 * Math.sin(t * 1.7), -0.32 + (1 - e) * -1.4 + Math.PI * turns + 0.08 * Math.sin(t * 1.3), (1 - e) * 0.2);
  T.f.material.needsUpdate = T.b.material.needsUpdate = false;
  trust1.forEach((p, k) => {
    const a = ease(lin(t, SL[k] - 0.05, 0.3)), b = k < 2 ? ease(lin(t, SL[k + 1] - 0.26, 0.16)) : 1 - o;
    const v = a * (1 - b);
    p.style.top = '492px'; p.style.opacity = f4(v); p.style.filter = v < 0.999 ? `blur(${f2((1 - a) * 14 + b * 10)}px)` : 'none';
    p.style.transform = `translateY(${f2((1 - a) * 26 - b * 30)}px)`;
  });
  T.g.visible = o > 0.001; T.g.scale.multiplyScalar(0.9 + 0.1 * o);
}

/* ---------- end card (v2 timing + 6.2) and the store badge row ---------- */
function endCard(t) {
  const tv = t - SF, show = tv > 16.7;
  $('#end').style.visibility = show ? 'visible' : 'hidden';
  if (!show) return;
  const r = (el, p, y, s0) => { el.style.opacity = f4(p); el.style.transform = `translateY(${f2((1 - p) * y)}px)` + (s0 ? ` scale(${f4(s0 + (1 - s0) * p)})` : ''); el.style.filter = p < 1 ? `blur(${f2((1 - p) * 10)}px)` : 'none'; };
  r($('#lock img'), ease(lin(tv, 16.85, 0.7)), 0, 0.85);
  r($('#lock span'), ease(lin(tv, 16.98, 0.6)), 18);
  r($('#end-h'), ease(lin(tv, 17.35, 0.6)), 26);
  r($('#end-cta'), ease(lin(tv, 17.8, 0.55)), 16);
  $('#stores').style.opacity = f4(ease(lin(tv, 18.05, 0.55)));
  r($('#end-area'), ease(lin(tv, 18.3, 0.55)), 10);
}

/* ---------- render ---------- */
window.renderAt = async T => {
  const t = toInternal(T);
  violet(t);
  K.forEach(k => k(t));
  phA.ph.group.visible = phB.ph.group.visible = false;
  for (const C of [...Object.values(phA.cards), ...Object.values(phB.cards)]) { C.g.visible = false; C.sh.material.opacity = 0; }
  const shots = scenePhones(t), waits = [];
  BACKLIGHT.material.opacity = 0;
  for (const s of shots) {
    s.p.t = t; placePhone(s.P, s.p);
    if (s.glow) { BACKLIGHT.position.copy(s.P.ph.group.position).add(new THREE.Vector3(0, 0, -420)); BACKLIGHT.scale.setScalar(1500 * Math.max(1, s.p.zoom * 0.8)); BACKLIGHT.material.opacity = 0.26 * s.glow; }
    const img = frameImg(s.name, s.tau); waits.push(img.ready.then(() => s.img = img));
    if (s.push) { const o = frameImg(s.push.old, s.push.oldTau); waits.push(o.ready.then(() => s.push.img = o)); }
  }
  await Promise.all(waits);
  for (const s of shots) {
    s.P.ph.group.updateMatrixWorld(true);
    const lift = s.card && s.card[1] > 0.001 ? updateCard(s.P, s.card[0], s.img, s.card[1], t) : null;
    drawScreen(s.P, s.img, lift, s.kb || null, s.push || null, s.taps || []);
  }
  trustE(t);
  endCard(t);
  const note = CUT
    ? Math.max(t >= TC1 ? 1 - ease(lin(t, 12.5, 0.3)) : 0, ease(lin(t, 14.6, 0.5)) * (1 - ease(lin(t, 21.15, 0.3))))   // on from the cut, through D and done
    : Math.max(ease(lin(t, 9.75, 0.4)) * (1 - ease(lin(t, 12.5, 0.3))), ease(lin(t, 14.6, 0.5)) * (1 - ease(lin(t, 17.5, 0.3))),
      ease(lin(t, 17.95, 0.4)) * (1 - ease(lin(t, 21.15, 0.3))));
  $('#note').style.opacity = f4(note);
  $('#note').style.right = (CUT ? t >= TC2 : t > 17.7) && t < 21.6 ? '1353px' : '64px';
  // a lavender edge light on the dark scenes, so the phone's silhouette holds against the canvas
  back.kicker.intensity = 3.2 * Math.max((CUT ? +(t >= TC1) : lin(t, 9.4, 0.3)) * (1 - lin(t, 12.8, 0.2)), (CUT ? +(t >= TC2) : lin(t, 17.55, 0.3)) * (1 - lin(t, 21.5, 0.2)));

  // glints: anchored to text (front/back of the text plane) or to a phone's screen (in front of the glass)
  const G = [];
  sparkA(G, t);
  const on = (P, sx, sy) => () => phoneWorld(P, sx, sy, 3);
  if (t > 25.1 && t < 26.0) burst(G, t, 18.0 + SF, textAnchor($('#end-h .hd'), 1, 0, 80), [[-6, 20, 1.0, 0], [34, -14, 0.5, 0.08, -160]], { layer: 'front' });
  if (VE === '1' && t > 21.45 && t < 22.2) burst(G, t, 21.55, () => TILES[0].g.position.clone().add(new THREE.Vector3(112, 112, 40)), [[0, 0, 0.75, 0]], { layer: 'back' });
  const used = drawGlints(G);

  back.renderer.render(back.scene, back.camera);
  const fv = used.front > 0;
  $('#glf').style.visibility = fv ? 'visible' : 'hidden';
  if (fv) front.renderer.render(front.scene, front.camera);
  $('#black').style.opacity = f4(lin(t, 27.1, 0.6));
  return true;
};
window.filmReady = (async () => {
  await document.fonts.ready; await document.fonts.load('600 17px Manrope');
  await Promise.all([...document.images].map(i => i.decode().catch(() => {})));
  await Promise.all(ITEX.map(t => t.ready));
  return true;
})();
