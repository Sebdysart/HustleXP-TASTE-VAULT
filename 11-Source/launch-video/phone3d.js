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

// phone in millimetres (about a 6.1" phone)
export const PH = { w: 71.6, h: 147.6, d: 8.25, r: 11.5, bez: 2.0 };
export function createPhone(screenW, screenH) {
  const g = new THREE.Group();
  // body: extruded rounded rectangle with a soft bevel on the edges
  const bodyShape = roundedRect(PH.w - 2.4, PH.h - 2.4, PH.r - 1.2);
  const body = new THREE.Mesh(new THREE.ExtrudeGeometry(bodyShape, { depth: PH.d - 2.4, bevelEnabled: true, bevelThickness: 1.2, bevelSize: 1.2, bevelSegments: 8, curveSegments: 48 }),
    new THREE.MeshPhysicalMaterial({ color: 0x45434d, metalness: 1, roughness: 0.2, clearcoat: 0.6, clearcoatRoughness: 0.12, envMapIntensity: 2.6 }));
  body.position.z = -PH.d / 2 + 1.2; g.add(body);
  // polished chamfer ring where the glass meets the band: catches a thin specular line
  const ring = roundedRect(PH.w + 0.1, PH.h + 0.1, PH.r + 0.05); ring.holes.push(roundedRect(PH.w - 1.1, PH.h - 1.1, PH.r - 0.55));
  const chamfer = new THREE.Mesh(new THREE.ExtrudeGeometry(ring, { depth: 0.35, bevelEnabled: true, bevelThickness: 0.2, bevelSize: 0.2, bevelSegments: 4, curveSegments: 48 }),
    new THREE.MeshPhysicalMaterial({ color: 0x9a97a6, metalness: 1, roughness: 0.08, clearcoat: 1, clearcoatRoughness: 0.03, envMapIntensity: 3.2 }));
  chamfer.position.z = PH.d / 2 - 0.55; g.add(chamfer);
  // front glass (black), covering the whole face
  const glassGeo = new THREE.ShapeGeometry(roundedRect(PH.w - 0.9, PH.h - 0.9, PH.r - 0.45), 48);
  const glass = new THREE.Mesh(glassGeo, new THREE.MeshPhysicalMaterial({ color: 0x050507, metalness: 0, roughness: 0.06, clearcoat: 1, clearcoatRoughness: 0.03, reflectivity: 0.6 }));
  glass.position.z = PH.d / 2 + 0.02; g.add(glass);
  // the screen: self-lit canvas texture under the same glossy coat
  // the screen keeps the app's 393 x 852 aspect exactly (no stretch): side bezels come out a touch wider than top and bottom
  const sh = PH.h - 2 * PH.bez, sw = sh * screenW / screenH;
  const cvs = document.createElement('canvas'); cvs.width = screenW; cvs.height = screenH;
  const tex = new THREE.CanvasTexture(cvs); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; tex.generateMipmaps = true; tex.minFilter = THREE.LinearMipmapLinearFilter;
  const screenGeo = uv01(new THREE.ShapeGeometry(roundedRect(sw, sh, PH.r - PH.bez), 48), sw, sh);
  const screen = new THREE.Mesh(screenGeo, new THREE.MeshPhysicalMaterial({ color: 0x000000, emissive: 0xffffff, emissiveMap: tex, emissiveIntensity: 1.0, roughness: 0.12, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.02, toneMapped: false }));
  screen.position.z = PH.d / 2 + 0.06; g.add(screen);
  // glass sheen: a soft diagonal highlight that travels across the glass as the phone turns
  const sc = document.createElement('canvas'); sc.width = 1024; sc.height = 1024;
  const sx = sc.getContext('2d'), sg = sx.createLinearGradient(0, 0, 1024, 0);
  sg.addColorStop(0, 'rgba(255,255,255,0)'); sg.addColorStop(0.40, 'rgba(255,255,255,0)'); sg.addColorStop(0.47, 'rgba(255,255,255,0.10)');
  sg.addColorStop(0.5, 'rgba(255,255,255,0.22)'); sg.addColorStop(0.53, 'rgba(255,255,255,0.10)'); sg.addColorStop(0.62, 'rgba(255,255,255,0.03)'); sg.addColorStop(1, 'rgba(255,255,255,0)');
  sx.fillStyle = sg; sx.fillRect(0, 0, 1024, 1024);
  const st = new THREE.CanvasTexture(sc); st.wrapS = st.wrapT = THREE.ClampToEdgeWrapping; st.center.set(0.5, 0.5); st.rotation = -0.5;
  const sheenGeo = uv01(new THREE.ShapeGeometry(roundedRect(PH.w - 0.9, PH.h - 0.9, PH.r - 0.45), 48), PH.w - 0.9, PH.h - 0.9);
  const sheen = new THREE.Mesh(sheenGeo, new THREE.MeshBasicMaterial({ map: st, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, opacity: 1 }));
  sheen.position.z = PH.d / 2 + 0.1; g.add(sheen);
  // side buttons
  const btnMat = new THREE.MeshPhysicalMaterial({ color: 0x2b2a31, metalness: 1, roughness: 0.3 });
  const btn = (x, y, h) => { const m = new THREE.Mesh(new THREE.CapsuleGeometry(0.75, h, 6, 12), btnMat); m.position.set(x, y, 0); g.add(m); };
  btn(-PH.w / 2 - 0.2, 38, 5); btn(-PH.w / 2 - 0.2, 26, 9); btn(-PH.w / 2 - 0.2, 14, 9); btn(PH.w / 2 + 0.2, 24, 15);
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
