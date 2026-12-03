// v6: the phone rebuilt against Apple's iPhone 18 Pro product images (apple.com, viewed 2026-12-02) and published specs:
// 71.9 x 150.0 x 8.75 mm, aluminum unibody, 2622 x 1206 px display at 460 ppi (66.6 x 144.8 mm of pixels).
// What makes it read as a real phone: a satin (bead-blasted) aluminum band with contoured front and back edges that catch
// broad, soft gradients; a thin rim of metal around the face; a black border about 2 mm wide; a 2.5D glass edge;
// raised pill buttons; soft studio light (large sources, no thin neon strips).
import * as THREE from 'three';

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

// the phone's own soft studio: a large key softbox above-left, a broad fill right, a dim lavender wrap behind, a gentle floor bounce.
// Large, soft sources are what make satin metal show long smooth gradients (the Apple product-shot look).
function phoneStudio() {
  const env = new THREE.Scene();
  // a gradient dome: mid-grey above, darker toward the floor, so no part of the band reflects pure black
  const dome = new THREE.Mesh(new THREE.SphereGeometry(40, 48, 24), new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false,
    vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
    fragmentShader: 'varying vec3 vP; void main(){ float y = vP.y; vec3 top = vec3(0.42,0.41,0.46); vec3 mid = vec3(0.16,0.15,0.19); vec3 bot = vec3(0.05,0.045,0.07);' +
      ' vec3 c = y > 0.0 ? mix(mid, top, smoothstep(0.0, 0.9, y)) : mix(mid, bot, smoothstep(0.0, 0.6, -y)); gl_FragColor = vec4(c, 1.0); }',
  }));
  env.add(dome);
  const soft = (w, h, x, y, z, color, k) => {
    const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d');
    const gr = g.createRadialGradient(64, 64, 8, 64, 64, 64); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.6, 'rgba(255,255,255,0.85)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), color: new THREE.Color(color).multiplyScalar(k), transparent: true, side: THREE.DoubleSide, depthWrite: false }));
    m.position.set(x, y, z); m.lookAt(0, 0, 0); env.add(m);
  };
  soft(16, 9, -6, 9, 8, 0xffffff, 2.6);      // key: large, above left, in front
  soft(7, 16, 11, 1, 5, 0xffffff, 1.5);      // fill: tall, right
  soft(12, 12, -10, 2, -9, 0xd8ccff, 0.6);   // faint lavender wrap behind left (the backdrop's colour)
  soft(18, 5, 0, -10, 4, 0x7a5cff, 0.25);    // faint violet floor bounce
  soft(8, 8, 6, 9, -8, 0xffffff, 0.8);       // back top kick
  return env;
}

export function createStage(canvas, W, H, dpr, antialias = true) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias, alpha: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(dpr); renderer.setSize(W, H, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(studio(), 0.02).texture;          // v5's, unchanged (locked scenes use it)
  const phoneEnv = pmrem.fromScene(phoneStudio(), 0.0).texture;        // v6: the phone's soft studio
  const camera = new THREE.PerspectiveCamera(30, W / H, 1, 5000);
  const key = new THREE.DirectionalLight(0xffffff, 1.2); key.position.set(-300, 400, 600); scene.add(key);
  const rim = new THREE.DirectionalLight(0xd9c4ff, 1.6); rim.position.set(500, 200, -300); scene.add(rim);
  const kicker = new THREE.DirectionalLight(0xb89cff, 0); kicker.position.set(-600, 300, -500); scene.add(kicker);   // lavender edge light for dark scenes
  return { renderer, scene, camera, kicker, phoneEnv };
}

// continuous-curvature corners (superellipse quadrants), the way iPhone bodies and displays are drawn
export function squircle(w, h, r, n = 5, N = 24) {
  const s = new THREE.Shape(), x0 = -w / 2, y0 = -h / 2, R = Math.min(r * 1.28, w / 2, h / 2), pts = [];
  const corner = (cx, cy, a0) => { for (let i = 0; i <= N; i++) { const th = a0 + (Math.PI / 2) * i / N, c = Math.cos(th), sn = Math.sin(th);
    pts.push([cx + R * Math.sign(c) * Math.pow(Math.abs(c), 2 / n), cy + R * Math.sign(sn) * Math.pow(Math.abs(sn), 2 / n)]); } };
  corner(x0 + w - R, y0 + R, -Math.PI / 2); corner(x0 + w - R, y0 + h - R, 0); corner(x0 + R, y0 + h - R, Math.PI / 2); corner(x0 + R, y0 + R, Math.PI);
  s.moveTo(pts[0][0], pts[0][1]); for (let k = 1; k < pts.length; k++) s.lineTo(pts[k][0], pts[k][1]); s.closePath();
  return s;
}

// iPhone 18 Pro, in millimetres
export const PH = { w: 71.9, h: 150.0, d: 8.75, r: 11.7, bez: 2.6 };
export const FINISH = { black: 0x3b3b40, silver: 0xd9d9dc, glacier: 0xbdcbd6, burgundy: 0x6a2c3a };
export function createPhone(screenW, screenH, finish = 'black', envMap = null) {
  const g = new THREE.Group();
  const col = FINISH[finish] ?? FINISH.black;
  // satin aluminum: fully metallic, mid roughness (bead-blasted), so the light reads as broad soft gradients
  const alu = new THREE.MeshPhysicalMaterial({ color: col, metalness: 1, roughness: 0.36, envMapIntensity: 1.25, specularIntensity: 1 });
  // the band: flat sides with contoured front and back edges (1.6 mm radius), continuous-curvature corners
  const B = 1.6, BT = 1.75;
  const body = new THREE.Mesh(new THREE.ExtrudeGeometry(squircle(PH.w - 2 * B, PH.h - 2 * B, PH.r - B), { depth: PH.d - 2 * BT, bevelEnabled: true, bevelThickness: BT, bevelSize: B, bevelSegments: 14, curveSegments: 10 }), alu);
  body.position.z = -PH.d / 2 + BT; g.add(body);
  // antenna breaks: thin bands of matte polymer across the band
  const poly = new THREE.MeshPhysicalMaterial({ color: new THREE.Color(col).multiplyScalar(0.72), metalness: 0.1, roughness: 0.55 });
  const gap = (x, y, horizontal) => { const m = new THREE.Mesh(new THREE.BoxGeometry(horizontal ? 0.7 : 0.4, horizontal ? 0.4 : 0.7, PH.d - 3.0), poly); m.position.set(x, y, 0); g.add(m); };
  for (const sx of [-1, 1]) { gap(sx * (PH.w / 2 - 0.05), PH.h / 2 - 13.5, false); gap(sx * (PH.w / 2 - 0.05), -PH.h / 2 + 15, false); }
  gap(-PH.w / 2 + 17, PH.h / 2 - 0.05, true); gap(PH.w / 2 - 17, -PH.h / 2 + 0.05, true);
  // the front glass: a slab with a 2.5D rounded edge, sitting just proud of the band's front contour
  const GW = PH.w - 1.0, GH = PH.h - 1.0, GR = PH.r - 0.5, GB = 0.32;
  const glassMat = new THREE.MeshPhysicalMaterial({ color: 0x020203, metalness: 0, roughness: 0.04, clearcoat: 1, clearcoatRoughness: 0.03, ior: 1.6, specularIntensity: 1, envMapIntensity: 0.22 });
  const glass = new THREE.Mesh(new THREE.ExtrudeGeometry(squircle(GW - 2 * GB, GH - 2 * GB, GR - GB), { depth: 0.3, bevelEnabled: true, bevelThickness: 0.28, bevelSize: GB, bevelSegments: 8, curveSegments: 10 }), glassMat);
  glass.position.z = PH.d / 2 - 0.3; g.add(glass);
  const FRONT = PH.d / 2 - 0.3 + 0.3 + 0.28;   // top of the glass: 0.28 mm proud of the band's front
  // the display: 66.7 mm wide (Apple's 1206 px at 460 ppi), the app's 393 x 852 aspect, about 2 mm of black border
  const sw = 66.7, sh = sw * screenH / screenW;
  const cvs = document.createElement('canvas'); cvs.width = screenW; cvs.height = screenH;
  const tex = new THREE.CanvasTexture(cvs); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; tex.generateMipmaps = true; tex.minFilter = THREE.LinearMipmapLinearFilter;
  const screenGeo = uv01(new THREE.ShapeGeometry(squircle(sw, sh, sw * 55 / 393), 24), sw, sh);
  // self-lit pixels, true app colours: true blacks stay black (the glass reflection is the sheen layer above)
  const screen = new THREE.Mesh(screenGeo, new THREE.MeshBasicMaterial({ map: tex, toneMapped: false }));
  screen.position.z = FRONT + 0.01; g.add(screen);
  // glass sheen: a faint, broad reflection that drifts as the phone turns
  const sc = document.createElement('canvas'); sc.width = 1024; sc.height = 1024;
  const sx = sc.getContext('2d'), sg = sx.createLinearGradient(0, 0, 1024, 0);
  sg.addColorStop(0, 'rgba(255,255,255,0)'); sg.addColorStop(0.36, 'rgba(255,255,255,0)'); sg.addColorStop(0.46, 'rgba(255,255,255,0.035)');
  sg.addColorStop(0.5, 'rgba(255,255,255,0.07)'); sg.addColorStop(0.56, 'rgba(255,255,255,0.03)'); sg.addColorStop(0.7, 'rgba(255,255,255,0.01)'); sg.addColorStop(1, 'rgba(255,255,255,0)');
  sx.fillStyle = sg; sx.fillRect(0, 0, 1024, 1024);
  const st = new THREE.CanvasTexture(sc); st.wrapS = st.wrapT = THREE.ClampToEdgeWrapping; st.center.set(0.5, 0.5); st.rotation = -0.5;
  const sheenGeo = uv01(new THREE.ShapeGeometry(squircle(GW - 0.4, GH - 0.4, GR - 0.2), 24), GW - 0.4, GH - 0.4);
  const sheen = new THREE.Mesh(sheenGeo, new THREE.MeshBasicMaterial({ map: st, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, opacity: 1 }));
  sheen.position.z = FRONT + 0.05; g.add(sheen);
  // buttons: raised pills with flat faces, in the band's metal. Left: Action, volume up, volume down. Right: side button, Camera Control (sapphire, nearly flush)
  const pill = (len, h = 1.9, depth = 0.55) => new THREE.ExtrudeGeometry(roundedRect(len, h, h / 2 - 0.05), { depth, bevelEnabled: true, bevelThickness: 0.18, bevelSize: 0.18, bevelSegments: 4, curveSegments: 10 });
  const btn = (side, yTop, len, mat = alu, depth = 0.55) => {
    const m = new THREE.Mesh(pill(len, 1.9, depth), mat); m.rotation.set(0, side * Math.PI / 2, Math.PI / 2);
    m.position.set(side * (PH.w / 2 - 0.2), PH.h / 2 - yTop - len / 2, 0); g.add(m);
  };
  btn(-1, 26, 7); btn(-1, 39, 10.5); btn(-1, 53, 10.5);
  btn(1, 40, 17);
  const sapphire = new THREE.MeshPhysicalMaterial({ color: 0x1c1c20, metalness: 0.2, roughness: 0.06, clearcoat: 1, clearcoatRoughness: 0.02 });
  btn(1, 92, 12, sapphire, 0.22);
  if (envMap) g.traverse(o => { if (o.material && o.material.isMeshStandardMaterial) { o.material.envMap = envMap; o.material.needsUpdate = true; } });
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
