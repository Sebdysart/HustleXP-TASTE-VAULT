// HustleXP intake orb: the violet sphere with white pill eyes, rendered as a glossy, squishy 3D character in one small
// WebGL shader (no dependency). States: idle, listen, think, ask, happy, done. Falls back to the CSS orb when WebGL is off.

const FRAG = `
precision highp float;
uniform vec2 uRes; uniform float uTime, uPx;
uniform vec2 uSq;          // squash: x and y scale
uniform float uWob;        // jelly wobble amount
uniform vec2 uLook;        // where the face points (-1..1)
uniform vec2 uEyeOff;      // eyes slide (reading, looking at the composer)
uniform float uFloor, uDark, uFace;
uniform float uBlink, uHappy, uSmile, uThink, uCheck, uIrid, uCurious, uGlow, uCodeMix, uCode, uTalk, uSleep;
varying vec2 vUv;

const float R = 0.62;
mat3 rotY(float a){ float c=cos(a), s=sin(a); return mat3(c,0.,-s, 0.,1.,0., s,0.,c); }
mat3 rotX(float a){ float c=cos(a), s=sin(a); return mat3(1.,0.,0., 0.,c,s, 0.,-s,c); }

float body(vec3 p){
  vec3 q = p / vec3(uSq.x, uSq.y, (uSq.x + uSq.y) * 0.5);
  float a = atan(q.y, q.x);
  float w = uWob * (sin(a * 3.0 + uTime * 9.0) * 0.6 + sin(a * 5.0 - uTime * 7.0) * 0.4) * 0.05;
  return (length(q) - R - w) * min(uSq.x, uSq.y);
}
vec3 nrm(vec3 p){ vec2 e = vec2(0.0015, 0.); return normalize(vec3(body(p+e.xyy)-body(p-e.xyy), body(p+e.yxy)-body(p-e.yxy), body(p+e.yyx)-body(p-e.yyx))); }
float sdCapsule(vec2 p, vec2 a, vec2 b, float r){ vec2 pa=p-a, ba=b-a; float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.); return length(pa-ba*h)-r; }
float sdArc(vec2 p, vec2 c, float r, float a0, float a1, float th){ vec2 d=p-c; float a=atan(d.y,d.x); float ac=clamp(a,a0,a1); vec2 q=c+vec2(cos(ac),sin(ac))*r; return length(p-q)-th; }
float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float noise(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(hash(i),hash(i+vec2(1,0)),f.x), mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x), f.y); }

// what the face shows, in face space (front of the sphere, radius-normalised): 1 = white mark
float face(vec2 f, float aa){
  vec2 e = f - uEyeOff;
  float eyesOpen = (1.0 - uHappy) * (1.0 - uSleep) * (1.0 - uCodeMix);
  float h = mix(0.19, 0.22, uCurious) * (1.0 - uBlink * 0.9);
  float dL = sdCapsule(e, vec2(-0.26, 0.04 - h*0.5), vec2(-0.26, 0.04 + h*0.5 + uCurious*0.05), 0.085);
  float dR = sdCapsule(e, vec2( 0.26, 0.04 - h*0.5), vec2( 0.26, 0.04 + h*0.5 - uCurious*0.03), 0.085);
  float eyes = (1.0 - smoothstep(-aa, aa, min(dL, dR))) * eyesOpen;
  // happy: the eyes become arcs
  float aL = sdArc(e, vec2(-0.25, 0.06), 0.11, 0.35, 2.8, 0.042), aR = sdArc(e, vec2(0.25, 0.06), 0.11, 0.35, 2.8, 0.042);
  float arcs = (1.0 - smoothstep(-aa, aa, min(aL, aR))) * uHappy * (1.0 - uCodeMix);
  // asleep (verifying): the arcs turn upside down
  float sL = sdArc(e, vec2(-0.25, 0.12), 0.1, -2.7, -0.45, 0.038), sR = sdArc(e, vec2(0.25, 0.12), 0.1, -2.7, -0.45, 0.038);
  float sleepy = (1.0 - smoothstep(-aa, aa, min(sL, sR))) * uSleep * (1.0 - uHappy);
  // the code: six slots that fill one per digit
  float code = 0.0;
  for (int i = 0; i < 6; i++) { float x = -0.57 + float(i) * 0.228; vec2 c = f - vec2(x, 0.03);
    float filled = clamp(uCode - float(i), 0.0, 1.0);
    float dot_ = length(c) - mix(0.04, 0.085, filled);
    float ring = abs(length(c) - 0.07) - 0.016;
    code = max(code, (1.0 - smoothstep(-aa, aa, mix(ring, dot_, filled)))); }
  code *= uCodeMix;
  // talking: a small open mouth
  vec2 mo = (e - vec2(0.0, -0.19)) / vec2(0.075, 0.018 + 0.05 * uTalk);
  float talk = (1.0 - smoothstep(1.0 - aa * 14.0, 1.0 + aa * 14.0, length(mo))) * step(0.01, uTalk) * (1.0 - uCodeMix);
  float m = sdArc(e, vec2(0.0, -0.06), 0.16 + uHappy*0.04, -2.55, -0.59, 0.035);
  float mouth = (1.0 - smoothstep(-aa, aa, m)) * uSmile * (1.0 - step(0.01, uTalk)) * (1.0 - uCodeMix);
  vec2 cf = (f - vec2(0.0, -0.2)) / 0.6;
  float ck = min(sdCapsule(cf, vec2(-0.27, -0.02), vec2(-0.07, -0.22), 0.075), sdCapsule(cf, vec2(-0.07, -0.22), vec2(0.3, 0.2), 0.075)) * 0.6;
  float chk = (1.0 - smoothstep(-aa, aa, ck)) * uCheck;
  return clamp(max(max(max(eyes, arcs), max(mouth * (1.0 - uCheck), talk)), max(sleepy, code)) + chk, 0., 1.);
}

void main(){
  vec2 uv = (vUv - 0.5) * vec2(uRes.x / uRes.y, 1.0) * 2.0;     // -1..1 tall
  vec3 ro = vec3(uv, 3.0), rd = vec3(0., 0., -1.);
  float t = 0., d = 1., minD = 9.;
  for (int i = 0; i < 64; i++) { vec3 p = ro + rd * t; d = body(p); minD = min(minD, d); if (d < 0.0008 || t > 6.0) break; t += d * 0.9; }
  float aa = uPx * 1.5;
  // soft violet halo outside the silhouette
  float halo = exp(-max(minD, 0.) * 9.0) * mix(0.28, 0.5, uDark) * uGlow;
  vec3 haloCol = mix(vec3(0.49, 0.23, 0.93), vec3(0.75, 0.6, 1.0), 0.3);
  // the floor: a soft contact shadow (light) or a violet pool of light (dark), shrinking as it hops
  vec2 fl = (uv - vec2(0.0, -R * uSq.y - 0.2)) / vec2(R * 1.05 * uSq.x, 0.09);
  float floorA = exp(-dot(fl, fl) * 1.6) * uFloor;
  vec4 under = mix(vec4(vec3(0.16, 0.08, 0.36) * 0.0, 0.32 * floorA), vec4(vec3(0.42, 0.24, 0.95) * 0.55 * floorA, 0.55 * floorA), uDark);
  if (d > 0.002) {
    float edge = 1.0 - smoothstep(0.0, uPx * 2.2, minD);          // anti-aliased silhouette
    vec3 rimEdge = mix(vec3(0.62, 0.48, 1.0), vec3(0.8, 0.7, 1.0), 0.5);
    vec4 c = vec4(haloCol * halo, halo) + under * (1.0 - halo);
    gl_FragColor = mix(c, vec4(rimEdge, 1.0), edge * 0.85); return; }
  vec3 p = ro + rd * t, n = nrm(p), v = -rd;
  // face space: the face turns toward where it looks
  vec3 fp = rotX(-uLook.y * 0.45) * rotY(-uLook.x * 0.6) * (p / vec3(uSq.x, uSq.y, 1.0));
  vec2 f = fp.xy / R;
  float frontness = smoothstep(0.05, 0.45, fp.z / R);
  float mark = face(f, aa * 1.6 / R) * frontness * uFace;

  // material: deep violet core, lilac skin, glossy coat
  vec3 L = normalize(vec3(-0.62, 0.86, 0.32));
  float ndl = dot(n, L), wrap = clamp((ndl + 0.45) / 1.45, 0., 1.);
  float fres = pow(1.0 - max(dot(n, v), 0.), 2.4);
  vec3 deep = vec3(0.23, 0.086, 0.53), mid = vec3(0.486, 0.227, 0.929), lite = vec3(0.86, 0.82, 1.0);
  vec3 col = mix(deep, mid, wrap);
  col = mix(col, lite, pow(wrap, 3.0) * 0.55);
  // subsurface: light glowing through the thin edges, warmer at the bottom
  float thin = pow(1.0 - max(dot(n, v), 0.), 1.4);
  col += vec3(0.55, 0.32, 1.0) * thin * 0.35 + vec3(0.9, 0.45, 0.95) * thin * smoothstep(0.2, -0.8, n.y) * 0.25;
  // thinking: a slow swirl of light inside
  vec2 q = f * 1.6; q += 0.35 * vec2(noise(q * 1.7 + uTime * 0.35), noise(q * 1.7 - uTime * 0.3 + 4.0));
  float band = 0.5 + 0.5 * sin((q.x * 1.3 + q.y * 0.9) * 3.1416 + uTime * 1.6);
  col += vec3(0.62, 0.48, 1.0) * smoothstep(0.35, 1.0, band) * 0.2 * uThink * (1.0 - fres * 0.8);
  // the win: thin-film iridescence along the rim
  vec3 film = 0.5 + 0.5 * cos(6.2831 * (fres * 1.3 + uTime * 0.12 + vec3(0.0, 0.33, 0.67)));
  col = mix(col, col * 0.7 + film * 0.6, uIrid * (0.12 + 0.88 * fres));
  // rim and environment reflection: a bright soft window above, dark floor below
  vec3 r = reflect(-v, n);
  float sky = smoothstep(-0.1, 0.8, r.y);
  float win = smoothstep(0.5, 0.82, r.y) * smoothstep(0.85, 0.15, abs(r.x + 0.3)) * smoothstep(-0.2, 0.4, r.z);
  // gummy depth: light gathers in the middle of the body, and bounces up from below onto the lower rim
  float facing = max(dot(n, v), 0.);
  col += vec3(0.62, 0.42, 1.0) * pow(facing, 2.2) * 0.22;
  col += vec3(0.85, 0.55, 1.0) * smoothstep(-0.2, -0.95, n.y) * pow(1.0 - facing, 1.5) * 0.45;
  col *= 1.0 - smoothstep(-0.55, -1.0, n.y) * 0.25 * facing;
  vec3 rimC = mix(vec3(0.72, 0.6, 1.0), film, uIrid);
  col += rimC * fres * 0.65 + vec3(1.0) * win * 0.35 * (0.4 + fres) + lite * sky * fres * 0.25;
  // speculars: one tight, one broad
  vec3 hv = normalize(L + v);
  float nh = max(dot(n, hv), 0.);
  float sp = pow(nh, 420.0) * 1.4 + pow(nh, 46.0) * 0.38 + pow(nh, 7.0) * 0.12;
  col += vec3(1.0) * sp;
  // cheeks: a warm blush, stronger when it is happy
  float ch = min(length((f - vec2(-0.44, -0.14)) / vec2(1.0, 0.6)), length((f - vec2(0.44, -0.14)) / vec2(1.0, 0.6)));
  col = mix(col, vec3(1.0, 0.55, 0.82), uFace * (1.0 - smoothstep(0.02, 0.13, ch)) * (0.18 + 0.32 * uHappy) * frontness * (1.0 - uCodeMix) * (1.0 - uSleep * 0.6));
  // the face: soft white marks that glow a little
  vec3 markC = mix(vec3(1.0), vec3(1.0, 0.98, 1.0), uCheck);
  col = mix(col, markC, mark * 0.97);
  { vec2 e2 = f - uEyeOff; float open = (1.0 - uHappy) * (1.0 - uSleep) * (1.0 - uCodeMix) * (1.0 - uCheck) * (1.0 - uBlink);
    float g = min(length(e2 - vec2(-0.235, 0.085)), length(e2 - vec2(0.285, 0.085))) - 0.028;
    col = mix(col, vec3(0.32, 0.18, 0.62), (1.0 - smoothstep(-aa * 1.6 / R, aa * 1.6 / R, g)) * open * frontness * 0.85 * uFace); }
  col += vec3(0.9, 0.85, 1.0) * face(f, aa * 6.0 / R) * frontness * 0.12 * uFace;
  gl_FragColor = vec4(col, 1.0);
}`;
const VERT = 'attribute vec2 a; varying vec2 vUv; void main(){ vUv = a * 0.5 + 0.5; gl_Position = vec4(a, 0., 1.); }';

export function createOrb(canvas, opts = {}) {
  const reduced = !!opts.reduced;
  const gl = canvas.getContext('webgl', { premultipliedAlpha: true, alpha: true, antialias: false });
  if (!gl) return null;
  const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
  const prog = gl.createProgram(); gl.attachShader(prog, sh(gl.VERTEX_SHADER, VERT)); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, FRAG)); gl.linkProgram(prog); gl.useProgram(prog);
  const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
  const loc = gl.getAttribLocation(prog, 'a'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  const U = {}; for (const n of ['uFloor', 'uDark', 'uFace', 'uRes', 'uTime', 'uPx', 'uSq', 'uWob', 'uLook', 'uEyeOff', 'uBlink', 'uHappy', 'uSmile', 'uThink', 'uCheck', 'uIrid', 'uCurious', 'uGlow', 'uCodeMix', 'uCode', 'uTalk', 'uSleep']) U[n] = gl.getUniformLocation(prog, n);
  gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);

  // springs and state
  const S = { face: 1, faceV: 1, sx: 1, vsx: 0, sy: 1, vsy: 0, wob: 0, lx: 0, ly: 0, tlx: 0, tly: 0, ex: 0, ey: 0, tex: 0, tey: 0,
    blink: 0, nextBlink: 1.2, happy: 0, thappy: 0, smile: 0, tsmile: 0.0, think: 0, tthink: 0, check: 0, tcheck: 0, irid: 0, tirid: 0, cur: 0, tcur: 0,
    hop: 0, vhop: 0, state: 'idle', stateT: 0, pointer: null, glow: 1, codeMix: 0, tcodeMix: 0, code: 0, tcode: 0, talk: 0, talking: false, sleep: 0, tsleep: 0, gaze: null };
  let W = 0, H = 0, dpr = 1, raf = 0, alive = true, last = performance.now() / 1000;
  function resize() { dpr = Math.min(2.5, window.devicePixelRatio || 1); const r = canvas.getBoundingClientRect(); W = Math.max(2, Math.round(r.width * dpr)); H = Math.max(2, Math.round(r.height * dpr)); canvas.width = W; canvas.height = H; gl.viewport(0, 0, W, H); }
  const ro = new ResizeObserver(resize); ro.observe(canvas); resize();

  const impulse = (k = 1) => { if (reduced) return; S.vsy += 4.5 * k; S.vsx -= 3.5 * k; S.wob = Math.min(1, S.wob + 0.7 * k); };
  const hop = (k = 1) => { if (reduced) return; S.vhop += 3.2 * k; impulse(k * 0.8); };
  function set(state) {
    if (state === S.state) return; S.state = state; S.stateT = performance.now() / 1000;
    S.thappy = state === 'happy' ? 1 : 0; S.tsmile = state === 'happy' || state === 'done' ? 1 : 0;
    S.thappy = state === 'happy' || state === 'done' ? 1 : 0; S.tthink = state === 'think' || state === 'verify' ? 1 : 0; S.tcheck = state === 'done' ? 1 : 0; S.tirid = state === 'done' ? 1 : 0; S.tcur = state === 'ask' ? 1 : 0;
    S.tcodeMix = state === 'code' ? 1 : 0; S.tsleep = state === 'verify' ? 1 : 0; if (state !== 'code') S.tcode = 0;
    if (!reduced) { S.vsy -= 2.6; S.vsx += 2.0; setTimeout(() => { if (state === 'happy' || state === 'done') hop(1.0); else { S.vsy += 4.2; S.vsx -= 3.0; S.wob = Math.min(1, S.wob + 0.35); } }, 110); }
  }
  window.addEventListener('pointermove', e => { const r = canvas.getBoundingClientRect(); S.pointer = { x: (e.clientX - (r.left + r.width / 2)) / 260, y: (e.clientY - (r.top + r.height / 2)) / 260, t: performance.now() / 1000 }; });
  canvas.addEventListener('pointerdown', () => { impulse(1.4); setTimeout(() => { if (S.state === 'idle') { S.thappy = 1; S.tsmile = 1; setTimeout(() => { if (S.state === 'idle') { S.thappy = 0; S.tsmile = 0; } }, 900); } }, 160); });

  function frame() {
    if (!alive) return;
    const now = performance.now() / 1000, dt = Math.min(0.033, now - last); last = now;
    const sp = (p, v, t, k, d) => { S[v] += ((t - S[p]) * k - S[v] * d) * dt; S[p] += S[v] * dt; };
    const breath = reduced ? 0 : Math.sin(now * 2.1) * 0.018;
    sp('sx', 'vsx', 1 + breath, 210, 9); sp('sy', 'vsy', 1 - breath, 210, 9);
    S.sx = Math.max(0.8, Math.min(1.22, S.sx)); S.sy = Math.max(0.8, Math.min(1.22, S.sy)); sp('hop', 'vhop', 0, 90, 10);
    S.wob = Math.max(0, S.wob - dt * 1.6);
    // gaze: follow the pointer if it moved recently; read side to side when thinking; look down at the composer when listening
    const st = S.state, age = now - S.stateT;
    let tx = 0, ty = 0, ex = 0, ey = 0;
    if (S.gaze) { tx = S.gaze.x; ty = S.gaze.y; }
    else if (st === 'think') { ex = Math.sin(now * 2.6) * 0.07; ey = -0.02; tx = Math.sin(now * 1.3) * 0.15; }
    else if (st === 'listen') { tx = 0; ty = 0.55; ey = -0.04; }
    else if (st === 'ask') { tx = 0.25; ty = -0.2; }
    else if (S.pointer && now - S.pointer.t < 2.5) { tx = Math.max(-1, Math.min(1, S.pointer.x)); ty = Math.max(-1, Math.min(1, S.pointer.y)); }
    else if (!reduced) { const k = Math.floor(now / 2.7); const r1 = Math.sin(k * 12.9898) * 43758.5453; tx = ((r1 - Math.floor(r1)) - 0.5) * 0.9; ty = ((r1 * 7.1 - Math.floor(r1 * 7.1)) - 0.5) * 0.5; }
    S.tlx = tx; S.tly = ty; S.lx += (S.tlx - S.lx) * Math.min(1, dt * 7); S.ly += (S.tly - S.ly) * Math.min(1, dt * 7);
    S.ex += (ex - S.ex) * Math.min(1, dt * 12); S.ey += (ey - S.ey) * Math.min(1, dt * 12);
    if (now > S.nextBlink) { S.blink = 1; S.nextBlink = now + (st === 'think' ? 1.6 : 2.4) + Math.random() * 2.4; }
    S.blink = Math.max(0, S.blink - dt * 8);
    S.talk = S.talking && !reduced ? 0.35 + 0.65 * Math.abs(Math.sin(now * 13) * Math.sin(now * 5.3)) : Math.max(0, S.talk - dt * 8);
    S.code += (S.tcode - S.code) * Math.min(1, dt * 14);
    for (const [k, tk, r] of [['codeMix', 'tcodeMix', 9], ['sleep', 'tsleep', 7], ['happy', 'thappy', 10], ['smile', 'tsmile', 8], ['think', 'tthink', 4], ['check', 'tcheck', 9], ['irid', 'tirid', 2.5], ['cur', 'tcur', 8]]) S[k] += (S[tk] - S[k]) * Math.min(1, dt * r);
    const bl = Math.sin(Math.min(1, S.blink) * Math.PI);
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    // the canvas is taller than the orb so hops and the halo have room; shift the orb with the hop
    gl.uniform2f(U.uRes, W, H); gl.uniform1f(U.uTime, now); gl.uniform1f(U.uPx, 2 / H);
    gl.uniform2f(U.uSq, S.sx, S.sy); gl.uniform1f(U.uWob, S.wob);
    gl.uniform2f(U.uLook, S.lx, S.ly); gl.uniform2f(U.uEyeOff, S.ex, S.ey);
    gl.uniform1f(U.uBlink, S.check > 0.5 ? 0 : bl); gl.uniform1f(U.uHappy, S.happy); gl.uniform1f(U.uSmile, S.smile); gl.uniform1f(U.uThink, S.think);
    S.faceV += (S.face - S.faceV) * 0.12; gl.uniform1f(U.uFace, S.faceV); gl.uniform1f(U.uFloor, opts.floor === false ? 0 : 1); gl.uniform1f(U.uDark, S.dark ? 1 : 0);
    gl.uniform1f(U.uCodeMix, S.codeMix); gl.uniform1f(U.uCode, S.code); gl.uniform1f(U.uTalk, S.talk); gl.uniform1f(U.uSleep, S.sleep);
    gl.uniform1f(U.uCheck, S.check); gl.uniform1f(U.uIrid, S.irid); gl.uniform1f(U.uCurious, S.cur); gl.uniform1f(U.uGlow, S.glow);
    S.tilt = (S.tilt || 0) + (((st === 'ask') ? -9 : st === 'think' ? Math.sin(now * 1.3) * 3 : 0) - (S.tilt || 0)) * Math.min(1, dt * 6);
    canvas.style.transform = `translateY(${-S.hop * 14}%) rotate(${S.tilt}deg)`;
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    raf = requestAnimationFrame(frame);
  }
  raf = requestAnimationFrame(frame);
  return {
    talk(on) { S.talking = on; }, face(on) { S.face = on ? 1 : 0; }, dark(on) { S.dark = !!on; }, look(x, y) { S.gaze = x === null ? null : { x, y }; },
    code(n) { if (n > S.tcode) { S.vsy -= 1.2; S.vsx += 0.9; } S.tcode = n; },
    cheer() { const prev = S.state; S.thappy = 1; S.tsmile = 1; hop(0.9); setTimeout(() => { if (S.state === prev) { S.thappy = prev === 'happy' ? 1 : 0; S.tsmile = prev === 'happy' || prev === 'done' ? 1 : 0; } }, 1000); },
    set, hop, nod: () => { if (!reduced && Math.abs(S.vsy) < 0.8 && Math.abs(S.sy - 1) < 0.04) { S.vsy -= 1.1; S.vsx += 0.8; } }, get state() { return S.state; },
    destroy() { alive = false; cancelAnimationFrame(raf); ro.disconnect(); },
  };
}
