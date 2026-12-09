// HustleXP onboarding hero: a live 3D toolbox in the vault's clay style that packs itself as you answer.
import * as THREE from 'three';
import { RoundedBoxGeometry } from './RoundedBoxGeometry.js';
import { RoomEnvironment } from './RoomEnvironment.js';

const CLAY = { white: 0xF3F2F5, inner: 0xD9D6DF, grey: 0x4E4C56, purple: 0x6B34EE, lilac: 0xB79CFF, wood: 0xC9A57A };
const rb = (w, h, d, r = 0.06, seg = 5) => new RoundedBoxGeometry(w, h, d, seg, Math.min(r, w / 2 - 0.001, h / 2 - 0.001, d / 2 - 0.001));
const mat = (c, rough = 0.52, extra = {}) => new THREE.MeshPhysicalMaterial({ color: c, roughness: rough, metalness: 0, clearcoat: 0.35, clearcoatRoughness: 0.45, ...extra });

export function createHero(canvas, opts = {}) {
  const reduced = !!opts.reduced;
  const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, powerPreference: 'high-performance' });
  renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer); scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = 0.75;
  const camera = new THREE.PerspectiveCamera(26, 393 / 852, 0.1, 100); camera.position.set(0, 0, 16);
  const key = new THREE.DirectionalLight(0xffffff, 2.1); key.position.set(-5, 7, 6); scene.add(key);   // upper-left, per Brand-from-the-Mark
  const fill = new THREE.DirectionalLight(0xdcd6ff, 0.45); fill.position.set(5, 1, 4); scene.add(fill);
  const rim = new THREE.DirectionalLight(0x9c7bff, 0.0); rim.position.set(2, 4, -6); scene.add(rim);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x8a84a0, 0.35));

  // ---- the toolbox --------------------------------------------------------------------------------------------------------
  const root = new THREE.Group(); scene.add(root);          // screen placement + hops
  const spin = new THREE.Group(); root.add(spin);          // yaw (idle, drag) + pitch
  const box = new THREE.Group(); spin.add(box);            // squash
  const W = 2.4, H = 1.0, D = 1.34, T = 0.13;
  const mWhite = mat(CLAY.white), mInner = mat(CLAY.inner, 0.7), mGrey = mat(CLAY.grey, 0.55), mPurple = mat(CLAY.purple, 0.42, { clearcoat: 0.6 });
  const add = (g, m, x, y, z, p = box) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); p.add(o); return o; };
  add(rb(W + 0.08, 0.2, D + 0.08, 0.09), mGrey, 0, 0.1, 0);                         // base
  add(rb(W, T, D, 0.05), mInner, 0, 0.2 + T / 2, 0);                                 // floor
  add(rb(W, H, T, 0.06), mWhite, 0, 0.2 + H / 2, D / 2 - T / 2);                     // front
  add(rb(W, H, T, 0.06), mWhite, 0, 0.2 + H / 2, -D / 2 + T / 2);                    // back
  add(rb(T, H, D, 0.06), mWhite, -W / 2 + T / 2, 0.2 + H / 2, 0);                    // left
  add(rb(T, H, D, 0.06), mWhite, W / 2 - T / 2, 0.2 + H / 2, 0);                     // right
  add(rb(0.42, 0.26, 0.1, 0.05), mGrey, 0, 0.2 + H - 0.16, D / 2 + 0.03);           // latch
  for (const sx of [-1, 1]) add(rb(0.1, 0.34, 0.34, 0.04), mGrey, sx * (W / 2 + 0.03), 0.2 + H * 0.62, 0);   // side grips
  add(rb(W + 0.03, 0.12, D + 0.03, 0.05), mPurple, 0, 0.2 + H * 0.3, 0);   // band
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) add(new THREE.CylinderGeometry(0.11, 0.13, 0.08, 20), mGrey, sx * (W / 2 - 0.22), -0.02, sz * (D / 2 - 0.2));
  const TOP = 0.2 + H;
  // lid, hinged at the back edge
  const lidPivot = new THREE.Group(); lidPivot.position.set(0, TOP, -D / 2); box.add(lidPivot);
  add(rb(W + 0.08, 0.2, D + 0.08, 0.09), mPurple, 0, 0.1, D / 2, lidPivot);
  for (const sx of [-0.55, 0.55]) add(rb(0.14, 0.26, 0.2, 0.05), mGrey, sx, 0.3, D / 2, lidPivot);
  add(rb(1.36, 0.16, 0.24, 0.07), mGrey, 0, 0.46, D / 2, lidPivot);
  // tools already inside
  const contents = new THREE.Group(); box.add(contents);
  const tools = new THREE.Group(); contents.add(tools);
  const hammer = new THREE.Group(); tools.add(hammer);
  add(new THREE.CylinderGeometry(0.07, 0.08, 1.5, 20), mat(CLAY.wood, 0.6), 0, 0, 0, hammer);
  add(rb(0.62, 0.22, 0.22, 0.06), mGrey, 0.12, 0.72, 0, hammer);
  hammer.position.set(-0.62, TOP + 0.05, -0.18); hammer.rotation.set(0.15, 0.2, 0.42);
  const driver = new THREE.Group(); tools.add(driver);
  add(new THREE.CapsuleGeometry(0.11, 0.42, 8, 20), mPurple, 0, 0, 0, driver);
  add(new THREE.CylinderGeometry(0.03, 0.03, 0.7, 12), mGrey, 0, 0.55, 0, driver);
  driver.position.set(1.0, TOP + 0.02, -0.38); driver.rotation.set(-0.2, 0, -0.35);
  // soft contact shadow
  const sc = document.createElement('canvas'); sc.width = sc.height = 128; const sg = sc.getContext('2d');
  const grd = sg.createRadialGradient(64, 64, 6, 64, 64, 62); grd.addColorStop(0, 'rgba(0,0,0,0.55)'); grd.addColorStop(1, 'rgba(0,0,0,0)'); sg.fillStyle = grd; sg.fillRect(0, 0, 128, 128);
  const shadow = new THREE.Mesh(new THREE.PlaneGeometry(4.2, 2.6), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(sc), transparent: true, depthWrite: false, opacity: 0.5 }));
  shadow.rotation.x = -Math.PI / 2; shadow.position.y = 0.005; spin.add(shadow);

  // ---- pieces that drop in ---------------------------------------------------------------------------------------------------
  const pieces = [];
  function photoTex(kind, i) {
    const c = document.createElement('canvas'); c.width = 128; c.height = 96; const g = c.getContext('2d');
    const sets = { yard: [['#B9C7A8', '#7E9A5E', '#C8782F'], ['#8FA874', '#7E9A5E', '#D2873A']], room: [['#DCD6CC', '#A88F74', '#8E8A97'], ['#E6E1D8', '#B49A7E', '#6F6B78']], furn: [['#D3CEC4', '#A9A39A', '#8B6A4E'], ['#D8D2C6', '#B7AE9F', '#C49A6C']] };
    const [sky, ground, obj] = (sets[kind] || sets.furn)[i];
    g.fillStyle = sky; g.fillRect(0, 0, 128, 96); g.fillStyle = ground; g.fillRect(0, 62, 128, 34);
    g.fillStyle = obj; if (kind === 'yard') { g.beginPath(); g.ellipse(46, 70, 34, 12, 0, 0, 7); g.fill(); g.beginPath(); g.ellipse(88, 76, 30, 11, 0, 0, 7); g.fill(); }
    else if (kind === 'room') { g.fillRect(16, 46, 50, 28); g.fillStyle = '#EEF3F7'; g.fillRect(78, 14, 34, 40); }
    else { g.fillRect(30, 26, 68, 50); g.fillStyle = 'rgba(255,255,255,0.18)'; for (let k = 0; k < 3; k++) g.fillRect(36, 32 + k * 15, 56, 10); }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
  }
  function make(kind, arg) {
    const g = new THREE.Group();
    if (kind === 'calendar') {
      add(rb(0.78, 0.8, 0.2, 0.07), mWhite, 0, 0, 0, g); add(rb(0.78, 0.2, 0.21, 0.07), mPurple, 0, 0.34, 0, g);
      for (const x of [-0.2, 0.2]) add(new THREE.TorusGeometry(0.06, 0.022, 10, 20), mGrey, x, 0.46, 0, g);
      const dots = mat(CLAY.lilac, 0.5); for (let r = 0; r < 2; r++) for (let q = 0; q < 3; q++) add(rb(0.13, 0.1, 0.03, 0.02), r === 1 && q === 1 ? mPurple : dots, -0.22 + q * 0.22, 0.04 - r * 0.2, 0.11, g);
      g.userData = { rest: new THREE.Vector3(-0.55, TOP + 0.02, 0.05), rot: new THREE.Euler(-0.2, 0.25, 0.12) };
    } else if (kind === 'photo') {
      add(rb(0.74, 0.58, 0.04, 0.02), mWhite, 0, 0, 0, g);
      const pic = new THREE.Mesh(new THREE.PlaneGeometry(0.62, 0.46), new THREE.MeshStandardMaterial({ map: photoTex(arg.set, arg.i), roughness: 0.6 })); pic.position.z = 0.022; g.add(pic);
      g.userData = { rest: new THREE.Vector3(0.12 + arg.i * 0.36, TOP + 0.3 - arg.i * 0.04, -0.36 + arg.i * 0.1), rot: new THREE.Euler(-0.1, 0.42 - arg.i * 0.1, (arg.i ? -0.14 : 0.1)) };
    } else if (kind === 'pin') {
      add(new THREE.SphereGeometry(0.26, 32, 24), mPurple, 0, 0.36, 0, g);
      const cone = add(new THREE.ConeGeometry(0.2, 0.42, 32), mPurple, 0, 0.1, 0, g); cone.rotation.x = Math.PI;
      add(new THREE.SphereGeometry(0.1, 20, 16), mWhite, 0, 0.38, 0.2, g);
      g.userData = { rest: new THREE.Vector3(0.82, TOP - 0.08, 0.36), rot: new THREE.Euler(0, -0.3, -0.12) };
    } else if (kind === 'lock') {
      add(rb(0.5, 0.42, 0.2, 0.07), mGrey, 0, 0, 0, g);
      add(new THREE.CylinderGeometry(0.045, 0.045, 0.08, 16), mat(CLAY.lilac), 0, -0.02, 0.1, g).rotation.x = Math.PI / 2;
      const sh = new THREE.Group(); g.add(sh); const tor = add(new THREE.TorusGeometry(0.15, 0.045, 14, 32, Math.PI), mat(0xC8C6CE, 0.3, { metalness: 0.6 }), 0, 0, 0, sh);
      for (const x of [-0.15, 0.15]) add(new THREE.CylinderGeometry(0.045, 0.045, 0.16, 14), tor.material, x, -0.08, 0, sh);
      sh.position.y = 0.36; g.userData = { rest: new THREE.Vector3(0, 0.2 + H - 0.34, D / 2 + 0.16), rot: new THREE.Euler(0, 0, 0), shackle: sh };
    }
    return g;
  }
  function drop(kind, arg = {}, delay = 0) {
    const g = make(kind, arg); const u = g.userData; g.visible = false; (kind === 'lock' ? box : contents).add(g);
    const p = { g, kind, y: u.rest.y + 2.6, vy: 0, t0: performance.now() / 1000 + delay, landed: false, spinZ: (Math.random() - 0.5) * 4 };
    g.position.copy(u.rest); g.position.y = p.y; g.rotation.copy(u.rot); pieces.push(p);
    if (reduced) { p.y = u.rest.y; p.landed = true; g.visible = true; g.position.y = u.rest.y; }
    return p;
  }
  function removeKind(kind) { for (let i = pieces.length - 1; i >= 0; i--) if (pieces[i].kind === kind) { pieces[i].g.parent.remove(pieces[i].g); pieces.splice(i, 1); } }

  // ---- motion state ------------------------------------------------------------------------------------------------------
  const st = { x: 0, y: 0, size: 220, tx: 0, ty: 0, tsize: 220, vx: 0, vy: 0, vsz: 0,
    yaw: -0.55, vyaw: 0.0, pitch: 0.38, hopY: 0, vhop: 0, squash: 0, vsq: 0, lid: -1.95, tlid: -1.95, vlid: 0, lockP: 0, sealed: false,
    flying: 0, drag: null, lastDrag: 0, alpha: 1, idle: true, pack: 0, tpack: 0, vpack: 0 };
  let Hd = 852;
  function resize(w, h, pr) { Hd = h; renderer.setPixelRatio(pr); renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); }
  const wpp = () => 2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * camera.position.z / Hd;
  function setTarget(px, py, size, snap) { st.tx = px; st.ty = py; st.tsize = size; if (snap || reduced) { st.x = px; st.y = py; st.size = size; } }
  function hop(k = 1) { if (reduced) return; st.vhop += 5.2 * k; st.vyaw += 3.2 * k * (Math.random() < 0.5 ? -1 : 1); }
  function thump(k = 1) { if (!reduced) st.vsq -= 6 * k; }
  // drag to turn; it keeps spinning, then settles
  canvas.addEventListener('pointerdown', e => { if (!hit(e)) return; st.drag = { x: e.clientX, t: performance.now() }; canvas.setPointerCapture(e.pointerId); e.preventDefault(); });
  canvas.addEventListener('pointermove', e => { if (!st.drag) return; const now = performance.now(), dx = e.clientX - st.drag.x, dt = Math.max(8, now - st.drag.t) / 1000;
    const k = 0.012 / (opts.scale ? opts.scale() : 1); st.yaw += dx * k; st.vyaw = dx * k / dt * 0.6; st.drag = { x: e.clientX, t: now }; st.lastDrag = now; });
  const endDrag = () => { if (st.drag) { st.drag = null; st.lastDrag = performance.now(); } };
  canvas.addEventListener('pointerup', endDrag); canvas.addEventListener('pointercancel', endDrag);
  function hit(e) { const r = canvas.getBoundingClientRect(), sx = r.width / 393; const x = (e.clientX - r.left) / sx, y = (e.clientY - r.top) / sx; return Math.abs(x - st.x) < st.size * 0.62 && Math.abs(y - st.y) < st.size * 0.55; }

  // ---- loop --------------------------------------------------------------------------------------------------------------
  let last = performance.now() / 1000, running = true;
  function frame() {
    if (!running) return;
    const now = performance.now() / 1000, dt = Math.min(0.033, now - last); last = now;
    const spring = (p, v, t, k, d) => { st[v] += ((t - st[p]) * k - st[v] * d) * dt; st[p] += st[v] * dt; };
    spring('x', 'vx', st.tx, 90, 17); spring('y', 'vy', st.ty, 90, 17); spring('size', 'vsz', st.tsize, 80, 16);
    // yaw: free spin with friction while recent drag, then a spring back to the 3/4 idle sway
    const sinceDrag = (performance.now() - st.lastDrag) / 1000, idleYaw = -0.55 + Math.sin(now * 0.5) * 0.28;
    if (!st.drag) { if (sinceDrag < 1.1) { st.vyaw *= Math.pow(0.12, dt); st.yaw += st.vyaw * dt; }
      else { const tgt = idleYaw + Math.round((st.yaw - idleYaw) / (2 * Math.PI)) * 2 * Math.PI; st.vyaw += ((tgt - st.yaw) * 14 - st.vyaw * 5.5) * dt; st.yaw += st.vyaw * dt; } }
    if (reduced) st.yaw = -0.55;
    spring('hopY', 'vhop', 0, 60, 7); st.hopY = Math.max(st.hopY, -0.05);
    spring('squash', 'vsq', 0, 260, 12);
    spring('pack', 'vpack', st.tpack, 120, 18); contents.position.y = -0.5 * st.pack; contents.scale.set(1 - 0.2 * st.pack, 1 - 0.4 * st.pack, 1 - 0.2 * st.pack); contents.visible = !(st.pack > 0.8 && st.lid > -0.6);
    spring('lid', 'vlid', st.tlid, st.tlid > -0.1 ? 220 : 60, st.tlid > -0.1 ? 16 : 9); if (st.lid > 0) { st.lid = 0; st.vlid = -st.vlid * 0.3; if (Math.abs(st.vlid) > 0.4) thump(0.25); }
    // pieces fall in, bounce, settle; the box squashes when they land
    for (const p of pieces) {
      if (now < p.t0) continue; p.g.visible = true; if (p.landed) { p.g.position.y = p.g.userData.rest.y; continue; }
      p.vy -= 26 * dt; p.y += p.vy * dt; const rest = p.g.userData.rest.y;
      if (p.y <= rest) { p.y = rest; if (Math.abs(p.vy) < 1.4) { p.landed = true; } else { thump(Math.min(1, Math.abs(p.vy) / 9)); p.vy = -p.vy * 0.32; } }
      p.g.position.y = p.y; p.g.rotation.z = p.g.userData.rot.z + (p.landed ? 0 : p.spinZ * (p.y - rest) * 0.12);
    }
    // the lock: each digit lowers the shackle; six snaps it shut
    for (const p of pieces) if (p.kind === 'lock') { const sh = p.g.userData.shackle, tgt = st.sealed ? 0.2 : 0.36 - st.lockP * 0.1; sh.position.y += (tgt - sh.position.y) * Math.min(1, dt * (st.sealed ? 30 : 10)); }
    // fly off
    let fy = 0, fs = 1, fr = 0;
    if (st.flying) { const u = now - st.flying; fy = u > 0.18 ? Math.pow(u - 0.18, 2) * 22 : -u * 1.2; fs = Math.max(0, 1 - Math.max(0, u - 0.3) * 1.3); fr = u * u * 7; if (fs <= 0) { st.alpha = 0; } }
    const w = wpp(), sc = st.size * w / 2.9;
    root.position.set((st.x - 196) * w, (Hd / 2 - st.y) * w + (st.hopY + fy) * sc, 0); root.scale.setScalar(sc * fs);
    spin.rotation.set(st.pitch, st.yaw + fr, 0, 'XYZ'); spin.position.y = -0.75;
    box.scale.set(1 - st.squash * 0.35, 1 + st.squash, 1 - st.squash * 0.35);
    lidPivot.rotation.x = st.lid;
    shadow.material.opacity = 0.42 * Math.max(0, 1 - st.hopY * 0.5) * (st.flying ? fs : 1);
    renderer.render(scene, camera);
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);

  return {
    resize, setTarget, hop, thump,
    get state() { return st; },
    theme(v, tint) { const dark = v === 'a'; renderer.toneMappingExposure = dark ? 1.05 : 1.0; rim.intensity = dark ? 2.2 : 0.6; if (tint) rim.color.set(tint); scene.environmentIntensity = dark ? 0.6 : 0.8; key.intensity = dark ? 2.3 : 2.0; },
    open() { st.tlid = -1.95; st.sealed = false; st.tpack = 0; },
    close() { st.tpack = 1; setTimeout(() => { st.tlid = 0; }, reduced ? 0 : 260); },
    pick() { hop(1.2); },
    add(kind, arg) { if (kind === 'photos') { removeKind('photo'); drop('photo', { set: arg, i: 0 }); drop('photo', { set: arg, i: 1 }, 0.16); } else { removeKind(kind); drop(kind, arg); } },
    remove: removeKind,
    lockProgress(p) { st.lockP = p; if (p > 0 && !pieces.some(q => q.kind === 'lock')) drop('lock'); if (p > 0) { st.vyaw += (Math.random() - 0.5) * 0.8; thump(0.12); } },
    seal() { st.sealed = true; st.lockP = 1; thump(0.6); },
    flyOff() { st.tpack = 1; st.tlid = 0; setTimeout(() => { st.flying = performance.now() / 1000; }, reduced ? 0 : 420); },
    reset() { for (const p of pieces) p.g.parent.remove(p.g); pieces.length = 0; st.tpack = 0; st.pack = 0; st.flying = 0; st.alpha = 1; st.sealed = false; st.lockP = 0; st.tlid = -1.95; st.lid = -1.95; },
    stop() { running = false; },
  };
}
