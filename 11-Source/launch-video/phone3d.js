// A real 3D phone for the film: extruded titanium body, black front glass, a self-lit screen with clearcoat reflections,
// side buttons, a soft shadow on the backdrop. The screen is a canvas (status bar + recorded app frame + home bar).
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

export function roundedRect(w, h, r) {
  const s = new THREE.Shape(), x = -w / 2, y = -h / 2;
  s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r);
  s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r);
  s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
  return s;
}
function uv01(geo, w, h) {
  const p = geo.attributes.position, uv = geo.attributes.uv;
  for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w + 0.5, p.getY(i) / h + 0.5);
  uv.needsUpdate = true; return geo;
}

// a dark studio with a few softboxes: crisp highlights on glass and metal, black everywhere else
function studio() {
  const env = new THREE.Scene(); env.background = new THREE.Color(0x000000);
  const box = (w, h, x, y, z, color, k) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(color).multiplyScalar(k), side: THREE.DoubleSide }));
    m.position.set(x, y, z); m.lookAt(0, 0, 0); env.add(m);
  };
  box(6, 2.2, -4, 5, 6, 0xffffff, 3.2);      // key softbox, upper left front
  box(0.6, 9, 7, 0, 2, 0xffffff, 4.0);       // strip, right (a crisp line on the titanium)
  box(0.6, 9, -7.5, 0, -1, 0xc9b2ff, 3.4);   // lavender rim strip, left back
  box(8, 1.2, 0, -6, 3, 0x6a3aff, 0.9);      // violet bounce from below (the backdrop)
  box(3, 3, 3, 4, -6, 0xffffff, 0.8);        // back top fill
  return env;
}

export function createStage(canvas, W, H, dpr, antialias = true) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias, alpha: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(dpr); renderer.setSize(W, H, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(studio(), 0.02).texture;
  const camera = new THREE.PerspectiveCamera(30, W / H, 1, 5000);
  const key = new THREE.DirectionalLight(0xffffff, 1.2); key.position.set(-300, 400, 600); scene.add(key);
  const rim = new THREE.DirectionalLight(0xd9c4ff, 1.6); rim.position.set(500, 200, -300); scene.add(rim);
  const kicker = new THREE.DirectionalLight(0xb89cff, 0); kicker.position.set(-600, 300, -500); scene.add(kicker);   // lavender edge light for dark scenes
  return { renderer, scene, camera, kicker };
}

// continuous-curvature corners (superellipse quadrants), the way iPhone bodies and displays are drawn
export function squircle(w, h, r, n = 5, N = 20) {
  const s = new THREE.Shape(), x0 = -w / 2, y0 = -h / 2, R = Math.min(r * 1.28, w / 2, h / 2), pts = [];
  const corner = (cx, cy, a0) => { for (let i = 0; i <= N; i++) { const th = a0 + (Math.PI / 2) * i / N, c = Math.cos(th), sn = Math.sin(th);
    pts.push([cx + R * Math.sign(c) * Math.pow(Math.abs(c), 2 / n), cy + R * Math.sign(sn) * Math.pow(Math.abs(sn), 2 / n)]); } };
  corner(x0 + w - R, y0 + R, -Math.PI / 2); corner(x0 + w - R, y0 + h - R, 0); corner(x0 + R, y0 + h - R, Math.PI / 2); corner(x0 + R, y0 + R, Math.PI);
  s.moveTo(pts[0][0], pts[0][1]); for (let k = 1; k < pts.length; k++) s.lineTo(pts[k][0], pts[k][1]); s.closePath();
  return s;
}

// phone in millimetres: iPhone Pro proportions, display kept at the app's 393 x 852 aspect, thin even bezel
export const PH = { w: 71.5, h: 150.6, d: 8.25, r: 11.0, bez: 1.55 };
export function createPhone(screenW, screenH) {
  const g = new THREE.Group();
  // titanium band: flat sides, small rounded edges front and back (not a pill)
  const band = new THREE.MeshPhysicalMaterial({ color: 0x46444b, metalness: 1, roughness: 0.3, clearcoat: 0.25, clearcoatRoughness: 0.35, envMapIntensity: 2.0 });
  const body = new THREE.Mesh(new THREE.ExtrudeGeometry(squircle(PH.w - 0.9, PH.h - 0.9, PH.r - 0.45), { depth: PH.d - 0.9, bevelEnabled: true, bevelThickness: 0.45, bevelSize: 0.45, bevelSegments: 5, curveSegments: 8 }), band);
  body.position.z = -PH.d / 2 + 0.45; g.add(body);
  // a thin polished edge where the glass meets the band
  const ring = squircle(PH.w + 0.04, PH.h + 0.04, PH.r + 0.02); ring.holes.push(squircle(PH.w - 0.7, PH.h - 0.7, PH.r - 0.35));
  const chamfer = new THREE.Mesh(new THREE.ExtrudeGeometry(ring, { depth: 0.22, bevelEnabled: true, bevelThickness: 0.12, bevelSize: 0.12, bevelSegments: 3, curveSegments: 8 }),
    new THREE.MeshPhysicalMaterial({ color: 0x75737c, metalness: 1, roughness: 0.12, clearcoat: 1, clearcoatRoughness: 0.04, envMapIntensity: 3.0 }));
  chamfer.position.z = PH.d / 2 - 0.36; g.add(chamfer);
  // antenna lines: short plastic breaks in the band
  const plastic = new THREE.MeshPhysicalMaterial({ color: 0x1f1e22, metalness: 0, roughness: 0.55 });
  const gap = (x, y, horizontal) => { const m = new THREE.Mesh(new THREE.BoxGeometry(horizontal ? 0.8 : 0.5, horizontal ? 0.5 : 0.8, PH.d - 1.6), plastic); m.position.set(x, y, 0); g.add(m); };
  for (const sx of [-1, 1]) { gap(sx * (PH.w / 2 - 0.2), PH.h / 2 - 14, false); gap(sx * (PH.w / 2 - 0.2), -PH.h / 2 + 14, false); }
  gap(-PH.w / 2 + 16, PH.h / 2 - 0.2, true); gap(PH.w / 2 - 16, -PH.h / 2 + 0.2, true);
  // front glass (black), the whole face
  const glass = new THREE.Mesh(new THREE.ShapeGeometry(squircle(PH.w - 0.5, PH.h - 0.5, PH.r - 0.25)),
    new THREE.MeshPhysicalMaterial({ color: 0x030304, metalness: 0, roughness: 0.05, clearcoat: 1, clearcoatRoughness: 0.02, reflectivity: 0.6 }));
  glass.position.z = PH.d / 2 + 0.02; g.add(glass);
  // the display: self-lit canvas (true app colours, no tone mapping) under the same glossy coat
  const sh = PH.h - 2 * 1.15, sw = sh * screenW / screenH;
  const cvs = document.createElement('canvas'); cvs.width = screenW; cvs.height = screenH;
  const tex = new THREE.CanvasTexture(cvs); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; tex.generateMipmaps = true; tex.minFilter = THREE.LinearMipmapLinearFilter;
  const screenGeo = uv01(new THREE.ShapeGeometry(squircle(sw, sh, sw * 55 / 393)), sw, sh);
  const screen = new THREE.Mesh(screenGeo, new THREE.MeshPhysicalMaterial({ color: 0x000000, emissive: 0xffffff, emissiveMap: tex, emissiveIntensity: 1.0, roughness: 0.1, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.02, toneMapped: false }));
  screen.position.z = PH.d / 2 + 0.06; g.add(screen);
  // glass sheen: a soft reflection that drifts across the glass as the phone turns
  const sc = document.createElement('canvas'); sc.width = 1024; sc.height = 1024;
  const sx = sc.getContext('2d'), sg = sx.createLinearGradient(0, 0, 1024, 0);
  sg.addColorStop(0, 'rgba(255,255,255,0)'); sg.addColorStop(0.42, 'rgba(255,255,255,0)'); sg.addColorStop(0.48, 'rgba(255,255,255,0.06)');
  sg.addColorStop(0.5, 'rgba(255,255,255,0.13)'); sg.addColorStop(0.52, 'rgba(255,255,255,0.06)'); sg.addColorStop(0.6, 'rgba(255,255,255,0.02)'); sg.addColorStop(1, 'rgba(255,255,255,0)');
  sx.fillStyle = sg; sx.fillRect(0, 0, 1024, 1024);
  const st = new THREE.CanvasTexture(sc); st.wrapS = st.wrapT = THREE.ClampToEdgeWrapping; st.center.set(0.5, 0.5); st.rotation = -0.5;
  const sheenGeo = uv01(new THREE.ShapeGeometry(squircle(PH.w - 0.5, PH.h - 0.5, PH.r - 0.25)), PH.w - 0.5, PH.h - 0.5);
  const sheen = new THREE.Mesh(sheenGeo, new THREE.MeshBasicMaterial({ map: st, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, opacity: 1 }));
  sheen.position.z = PH.d / 2 + 0.1; g.add(sheen);
  // the button set: Action, volume up and down (left); side button and Camera Control (right)
  const btnMat = new THREE.MeshPhysicalMaterial({ color: 0x46444b, metalness: 1, roughness: 0.28, envMapIntensity: 2.0 });
  const camMat = new THREE.MeshPhysicalMaterial({ color: 0x18171b, metalness: 0.2, roughness: 0.08, clearcoat: 1, clearcoatRoughness: 0.02 });
  const btn = (x, yTop, len, mat = btnMat) => { const m = new THREE.Mesh(new THREE.CapsuleGeometry(0.8, len, 6, 12), mat); m.scale.set(0.55, 1, 1); m.position.set(x, PH.h / 2 - yTop - len / 2, 0); g.add(m); };
  btn(-PH.w / 2 - 0.12, 26, 6); btn(-PH.w / 2 - 0.12, 40, 9); btn(-PH.w / 2 - 0.12, 53, 9);
  btn(PH.w / 2 + 0.12, 42, 16); btn(PH.w / 2 + 0.06, 92, 11, camMat);
  return { group: g, canvas: cvs, tex, screen, glass, sheen, sheenTex: st, body, screenMM: [sw, sh] };
}

// a soft shadow cast on the backdrop behind the phone
export function createShadow() {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const x = c.getContext('2d'), gr = x.createRadialGradient(128, 128, 10, 128, 128, 128);
  gr.addColorStop(0, 'rgba(12,4,40,0.55)'); gr.addColorStop(0.55, 'rgba(12,4,40,0.22)'); gr.addColorStop(1, 'rgba(12,4,40,0)');
  x.fillStyle = gr; x.fillRect(0, 0, 256, 256);
  const t = new THREE.CanvasTexture(c);
  return new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false }));
}
