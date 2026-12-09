// HustleXP onboarding hero: "the pill", our v6 white pill inflated into a soft glossy character.
// Its face is the interface: it blinks and watches your finger, shows typing dots, turns into the code dots, and goes iridescent on the win.
import * as THREE from 'three';
import { RoundedBoxGeometry } from './RoundedBoxGeometry.js';
import { RoomEnvironment } from './RoomEnvironment.js';

export function createHero(canvas, opts = {}) {
  const reduced = !!opts.reduced;
  const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, powerPreference: 'high-performance' });
  renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.NeutralToneMapping; renderer.toneMappingExposure = 1.0;
  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer); scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.35).texture;
  scene.environmentIntensity = 0.95;
  const camera = new THREE.PerspectiveCamera(24, 393 / 852, 0.1, 100); camera.position.set(0, 0, 18);
  const key = new THREE.DirectionalLight(0xffffff, 1.5); key.position.set(-4, 6, 7); scene.add(key);
  const rim = new THREE.DirectionalLight(0xbfa8ff, 1.2); rim.position.set(3, 2, -6); scene.add(rim);
  const under = new THREE.DirectionalLight(0x9db8ff, 0.5); under.position.set(0, -6, 3); scene.add(under);

  // ---- body: a rounded pill, inflated so the faces bulge like a balloon --------------------------------------------------------
  const BW = 3.0, BH = 1.5, BD = 1.2;
  const geo = new RoundedBoxGeometry(BW, BH, BD, 14, 0.62);
  { const p = geo.attributes.position, v = new THREE.Vector3();
    for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i);
      const ux = Math.min(1, Math.abs(v.x) / (BW / 2)), uy = Math.min(1, Math.abs(v.y) / (BH / 2));
      const puff = (1 - ux * ux) * (1 - uy * uy * 0.8);
      v.z *= 1 + 0.62 * puff; v.y *= 1 + 0.08 * (1 - ux * ux); p.setXYZ(i, v.x, v.y, v.z); }
    geo.computeVertexNormals();
    // colour: pale lilac-white on top, deeper lilac towards the bottom and the rounded ends
    const top = new THREE.Color(0xF4EFFF), low = new THREE.Color(0x9C82FF), end = new THREE.Color(0xBCA8FF), col = [], c = new THREE.Color();
    for (let i = 0; i < p.count; i++) { const y = p.getY(i) / (BH * 0.54), x = Math.abs(p.getX(i)) / (BW / 2);
      c.copy(top).lerp(low, Math.min(1, Math.max(0, (0.45 - y) * 0.7))).lerp(end, Math.pow(x, 3) * 0.6); col.push(c.r, c.g, c.b); }
    geo.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); }
  const base = new THREE.Color(0xffffff);
  const bodyMat = new THREE.MeshPhysicalMaterial({ color: base, vertexColors: true, roughness: 0.32, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.28,
    sheen: 1, sheenColor: new THREE.Color(0xB9A4FF), sheenRoughness: 0.5,
    iridescence: 0, iridescenceIOR: 1.8, iridescenceThicknessRange: [120, 900], emissive: new THREE.Color(0x7B62E8), emissiveIntensity: 0.08 });
  const root = new THREE.Group(); scene.add(root);
  const tilt = new THREE.Group(); root.add(tilt);
  const jelly = new THREE.Group(); tilt.add(jelly);
  const body = new THREE.Mesh(geo, bodyMat); jelly.add(body);
  const zAt = (x, y) => { const ux = Math.min(1, Math.abs(x) / (BW / 2)), uy = Math.min(1, Math.abs(y) / (BH / 2)); return BD / 2 * (1 + 0.55 * (1 - ux * ux) * (1 - uy * uy * 0.8)); };

  // ---- face ---------------------------------------------------------------------------------------------------------------
  const ink = new THREE.MeshPhysicalMaterial({ color: 0x17132A, roughness: 0.25, clearcoat: 1, clearcoatRoughness: 0.1 });
  const white = new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.2, clearcoat: 1 });
  const face = new THREE.Group(); jelly.add(face);
  const eyes = [];
  for (const sx of [-1, 1]) {
    const x = sx * 0.42, y = 0.16, e = new THREE.Group(); e.position.set(x, y, zAt(x, y) - 0.06); face.add(e);
    const sclera = new THREE.Mesh(new THREE.SphereGeometry(0.21, 32, 24), white); sclera.scale.set(0.86, 1.08, 0.42); e.add(sclera);
    const pupil = new THREE.Group(); e.add(pupil);
    const pm = new THREE.Mesh(new THREE.SphereGeometry(0.13, 28, 20), ink); pm.scale.set(0.9, 1.1, 0.5); pm.position.z = 0.07; pupil.add(pm);
    const hl = new THREE.Mesh(new THREE.SphereGeometry(0.035, 12, 10), white); hl.position.set(-0.04, 0.06, 0.135); pupil.add(hl);
    const arcPts = []; for (let k = 0; k <= 14; k++) { const a = Math.PI * (k / 14); arcPts.push(new THREE.Vector3(Math.cos(a) * 0.15, Math.sin(a) * 0.11 - 0.03, 0.04)); }
    const arc = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(arcPts), 20, 0.034, 10, false), ink); e.add(arc);
    eyes.push({ e, pupil, sclera, arc });
  }
  // mouth: a tube along a curve we rebuild as the expression changes
  const mouth = new THREE.Mesh(new THREE.BufferGeometry(), ink); face.add(mouth);
  let mouthKey = '';
  function setMouth(curve, w) {   // curve: +1 smile, 0 flat, -0.4 small o
    const k = curve.toFixed(2) + w.toFixed(2); if (k === mouthKey) return; mouthKey = k;
    const pts = []; for (let i = 0; i <= 16; i++) { const t = i / 16 - 0.5, x = t * w, y = -0.2 - curve * 0.12 * (1 - 4 * t * t); pts.push(new THREE.Vector3(x, y, zAt(x, y) + 0.005)); }
    mouth.geometry.dispose(); mouth.geometry = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 24, 0.032, 10, false);
  }
  // cheeks
  const blush = new THREE.MeshBasicMaterial({ color: 0xFF9EC4, transparent: true, opacity: 0.0, depthWrite: false });
  for (const sx of [-1, 1]) { const x = sx * 0.78, y = -0.12, c = new THREE.Mesh(new THREE.CircleGeometry(0.13, 24), blush); c.position.set(x, y, zAt(x, y) + 0.01); c.scale.y = 0.6; face.add(c); }

  // ---- other faces it can wear: typing dots, the code, the check ------------------------------------------------------------
  const dotsG = new THREE.Group(); jelly.add(dotsG);
  const dots = [-0.36, 0, 0.36].map(x => { const d = new THREE.Mesh(new THREE.SphereGeometry(0.11, 24, 16), ink); d.scale.z = 0.5; d.position.set(x, 0, zAt(x, 0) - 0.02); dotsG.add(d); return d; });
  const codeG = new THREE.Group(); jelly.add(codeG);
  const codeDots = [...Array(6)].map((_, i) => { const x = -0.8 + i * 0.32, y = 0.02;
    const g = new THREE.Group(); g.position.set(x, y, zAt(x, y) + 0.02); codeG.add(g);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(0.1, 0.022, 10, 28), ink); g.add(ring);
    const fill = new THREE.Mesh(new THREE.SphereGeometry(0.12, 24, 16), ink); fill.scale.set(1, 1, 0.45); fill.scale.multiplyScalar(0.001); g.add(fill);
    return { g, ring, fill, on: 0, v: 0 }; });
  const checkG = new THREE.Group(); jelly.add(checkG);
  { const pts = [[-0.34, 0.0], [-0.08, -0.26], [0.4, 0.26]].map(([x, y]) => new THREE.Vector3(x, y, zAt(x, y) + 0.01));
    const path = new THREE.CurvePath(); path.add(new THREE.LineCurve3(pts[0], pts[1])); path.add(new THREE.LineCurve3(pts[1], pts[2]));
    checkG.add(new THREE.Mesh(new THREE.TubeGeometry(path, 40, 0.07, 14, false), ink));
    for (const p of [pts[0], pts[2]]) { const cap = new THREE.Mesh(new THREE.SphereGeometry(0.07, 16, 12), ink); cap.position.copy(p); checkG.add(cap); } }

  // ---- sparkle and a soft shadow ------------------------------------------------------------------------------------------
  const sparkTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'); g.fillStyle = '#fff';
    g.beginPath(); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, r = i % 2 ? 6 : 30; g.lineTo(32 + Math.cos(a) * r, 32 + Math.sin(a) * r); } g.closePath(); g.fill();
    const t = new THREE.CanvasTexture(c); return t; })();
  const spark = new THREE.Sprite(new THREE.SpriteMaterial({ map: sparkTex, transparent: true, depthWrite: false })); spark.position.set(-1.05, 0.55, 0.9); spark.scale.setScalar(0.32); jelly.add(spark);
  const shTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); const gr = g.createRadialGradient(64, 64, 4, 64, 64, 62);
    gr.addColorStop(0, 'rgba(40,20,90,0.5)'); gr.addColorStop(1, 'rgba(40,20,90,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
  const shadow = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 0.9), new THREE.MeshBasicMaterial({ map: shTex, transparent: true, depthWrite: false })); shadow.position.set(0, -1.25, 0); root.add(shadow);

  // ---- state ---------------------------------------------------------------------------------------------------------------
  const st = { x: 196, y: 220, size: 220, tx: 196, ty: 220, tsize: 220, vx: 0, vy: 0, vsz: 0,
    hop: 0, vhop: 0, sqx: 0, vsqx: 0, rz: 0, vrz: 0, look: new THREE.Vector2(), tlook: new THREE.Vector2(),
    mode: 'face', modeT: 0, mix: { face: 1, dots: 0, code: 0, check: 0 }, smile: 0.9, tsmile: 0.9, happy: 0, blink: 0, nextBlink: 1.5,
    code: 0, irid: 0, tirid: 0, flying: 0, gone: false, drag: null };
  let Hd = 852;
  function resize(w, h, pr) { Hd = h; renderer.setPixelRatio(pr); renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); }
  const wpp = () => 2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * camera.position.z / Hd;
  function setTarget(px, py, size, snap) { st.tx = px; st.ty = py; st.tsize = size; if (snap || reduced) { st.x = px; st.y = py; st.size = size; } }
  const hop = (k = 1) => { if (reduced) return; st.vhop += 7 * k; st.vsqx -= 5 * k; st.vrz += (Math.random() - 0.5) * 3 * k; };
  const squish = (k = 1) => { if (!reduced) st.vsqx += 7 * k; };
  function cheer(ms = 1100) { st.happy = performance.now() / 1000 + ms / 1000; hop(0.8); }
  function mode(m) { if (st.mode === m) return; st.mode = m; st.modeT = performance.now() / 1000; squish(0.6); }

  // eyes follow the pointer; a tap squishes it, a drag pulls it like jelly
  const toLocal = e => { const r = canvas.getBoundingClientRect(), k = r.width / 393; return { x: (e.clientX - r.left) / k, y: (e.clientY - r.top) / k }; };
  const hit = p => Math.abs(p.x - st.x) < st.size * 0.55 && Math.abs(p.y - st.y) < st.size * 0.3;
  window.addEventListener('pointermove', e => { const p = toLocal(e); st.tlook.set(Math.max(-1, Math.min(1, (p.x - st.x) / 160)), Math.max(-1, Math.min(1, (p.y - st.y) / 220)));
    if (st.drag) { st.dragOff = { x: (p.x - st.drag.x) * 0.35, y: (p.y - st.drag.y) * 0.35 }; } });
  canvas.addEventListener('pointerdown', e => { const p = toLocal(e); if (!hit(p)) return; st.drag = p; st.dragOff = { x: 0, y: 0 }; canvas.setPointerCapture(e.pointerId); squish(1.2); });
  const up = () => { if (!st.drag) return; st.drag = null; st.dragOff = null; cheer(700); };
  canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);

  let last = performance.now() / 1000;
  function frame() {
    const now = performance.now() / 1000, dt = Math.min(0.033, now - last); last = now;
    const sp = (p, v, t, k, d) => { st[v] += ((t - st[p]) * k - st[v] * d) * dt; st[p] += st[v] * dt; };
    const off = st.dragOff || { x: 0, y: 0 };
    sp('x', 'vx', st.tx + off.x, 110, 16); sp('y', 'vy', st.ty + off.y, 110, 16); sp('size', 'vsz', st.tsize, 90, 16);
    sp('hop', 'vhop', 0, 70, 8); sp('sqx', 'vsqx', st.drag ? 0.12 : 0, 240, 9); sp('rz', 'vrz', st.drag ? -off.x * 0.004 : 0, 120, 9);
    st.look.lerp(st.tlook, Math.min(1, dt * 8));
    // modes cross-fade: features shrink away and the next ones pop in with a little overshoot
    for (const m of ['face', 'dots', 'code', 'check']) { const t = m === st.mode ? 1 : 0; st.mix[m] += (t - st.mix[m]) * Math.min(1, dt * (t ? 9 : 16)); }
    const pop = m => { const u = st.mix[m]; return u < 0.01 ? 0.0001 : u * (1 + 0.25 * Math.sin(Math.min(1, u) * Math.PI)); };
    face.scale.setScalar(pop('face')); dotsG.scale.setScalar(pop('dots')); codeG.scale.setScalar(pop('code')); checkG.scale.setScalar(pop('check'));
    face.visible = st.mix.face > 0.01; dotsG.visible = st.mix.dots > 0.01; codeG.visible = st.mix.code > 0.01; checkG.visible = st.mix.check > 0.01;
    dots.forEach((d, i) => { d.position.y = Math.max(0, Math.sin(now * 7 - i * 0.7)) * 0.12; });
    codeDots.forEach((c, i) => { const t = i < st.code ? 1 : 0; c.v += ((t - c.on) * 260 - c.v * 14) * dt; c.on += c.v * dt; c.fill.scale.set(Math.max(0.001, c.on), Math.max(0.001, c.on), Math.max(0.001, c.on * 0.45)); c.ring.visible = c.on < 0.6; });
    // face: blink, look, smile, happy squint
    const happy = now < st.happy;
    if (now > st.nextBlink) { st.blink = 1; st.nextBlink = now + 2.2 + Math.random() * 2.6; }
    st.blink = Math.max(0, st.blink - dt * 7);
    eyes.forEach(o => { o.pupil.position.set(st.look.x * 0.06, -st.look.y * 0.06 + (st.listen ? -0.05 : 0), 0);
      const open = happy ? 0 : 1 - Math.sin(Math.min(1, st.blink) * Math.PI) * 0.92;
      o.sclera.visible = o.pupil.visible = !happy; o.arc.visible = happy; o.sclera.scale.y = 1.08 * open; o.pupil.scale.y = Math.max(0.05, open); });
    st.tsmile = happy ? 1.5 : st.listen ? 0.25 : 0.9; st.smile += (st.tsmile - st.smile) * Math.min(1, dt * 10); setMouth(Math.round(st.smile * 20) / 20, happy ? 0.42 : 0.32);
    blush.opacity += ((happy ? 0.55 : 0.22) - blush.opacity) * Math.min(1, dt * 6);
    // the win: iridescent skin
    st.irid += (st.tirid - st.irid) * Math.min(1, dt * 3); bodyMat.iridescence = st.irid; const hue = (0.72 + 0.28 * Math.sin(now * 0.9)) % 1; if (st.irid > 0.01) { bodyMat.sheenColor.setHSL(hue, 0.9, 0.7); bodyMat.emissive.setHSL((hue + 0.15) % 1, 0.85, 0.55); } else { bodyMat.sheenColor.set(0xB9A4FF); bodyMat.emissive.set(0x7B62E8); } bodyMat.emissiveIntensity = (st.darkE || 0.08) + 0.22 * st.irid;
    spark.material.opacity = 0.5 + 0.5 * Math.sin(now * 2.4); spark.scale.setScalar(0.26 + 0.08 * Math.sin(now * 2.4));
    // placement, float, jelly
    let fy = 0, fs = 1; if (st.flying) { const u = now - st.flying; fy = u > 0.15 ? Math.pow(u - 0.15, 2) * 26 : -u * 2; fs = Math.max(0, 1 - Math.max(0, u - 0.35) * 1.4); }
    const w = wpp(), sc = st.size * w / 3.4, bob = reduced ? 0 : Math.sin(now * 1.6) * 0.06;
    root.position.set((st.x - 196) * w, (Hd / 2 - st.y) * w + (st.hop + bob + fy) * sc, 0); root.scale.setScalar(sc * fs);
    tilt.rotation.set(st.look.y * 0.18 + 0.05, st.look.x * 0.32, st.rz + Math.sin(now * 1.1) * 0.03);
    const breath = reduced ? 0 : Math.sin(now * 1.6 + 1) * 0.012;
    jelly.scale.set(1 + st.sqx + breath, 1 - st.sqx * 0.9 - breath, 1 + st.sqx * 0.5);
    shadow.material.opacity = Math.max(0, 0.9 - st.hop * 0.4 - bob) * fs; shadow.position.y = -1.25 - st.hop - bob;
    renderer.render(scene, camera); requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);

  return {
    resize, setTarget, hop, get state() { return st; },
    theme(v) { const dark = v === 'a'; scene.environmentIntensity = dark ? 0.85 : 1.0; rim.intensity = dark ? 1.8 : 1.0; st.darkE = dark ? 0.12 : 0.06; },
    pick() { mode('face'); cheer(); },
    typing(on) { mode(on ? 'dots' : 'face'); },
    listen(on) { st.listen = on; },
    add() { mode('face'); cheer(900); },
    lockProgress(p) { mode('code'); const n = Math.round(p * 6); if (n > st.code) squish(0.35); st.code = n; },
    seal() { setTimeout(() => { mode('check'); st.tirid = 1; cheer(1200); }, reduced ? 0 : 260); },
    open() {}, close() {}, remove() {},
    flyOff() { setTimeout(() => { st.flying = performance.now() / 1000; }, reduced ? 0 : 500); },
    reset() { st.flying = 0; st.code = 0; st.tirid = 0; st.irid = 0; st.listen = false; mode('face'); },
  };
}
