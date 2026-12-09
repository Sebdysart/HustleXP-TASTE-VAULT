// ---- after the full lift: liquid distortion (WebGL), after Jakub Antalik's payment cards ----
const K = 1.5725, TW = 590, TH = 818;                       // sheet in device pixels
const tex = document.createElement('canvas'); tex.width = TW; tex.height = TH; const tc = tex.getContext('2d');
const gl = $('gl').getContext('webgl', { premultipliedAlpha: true, preserveDrawingBuffer: true, antialias: false });
const VS = 'attribute vec2 p; varying vec2 v; void main(){ v = p * 0.5 + 0.5; gl_Position = vec4(p, 0.0, 1.0); }';
const FS = `precision highp float;
varying vec2 v; uniform sampler2D T; uniform vec2 R;
uniform vec4 W[3];      // wave: centre x, centre y, radius, width (px)
uniform vec4 P[3];      // wave: amplitude (px), blur (px), rim strength, unused
uniform float G, E, H;  // global blur (px), edge rim strength, hue drift
vec3 irid(float h) {    // purple -> blue -> amber -> pink, cyclic
  h = fract(h);
  vec3 a = vec3(0.56, 0.36, 0.98), b = vec3(0.26, 0.55, 1.0), c = vec3(1.0, 0.68, 0.24), d = vec3(0.95, 0.38, 0.72);
  if (h < 0.25) return mix(a, b, h * 4.0); if (h < 0.5) return mix(b, c, (h - 0.25) * 4.0);
  if (h < 0.75) return mix(c, d, (h - 0.5) * 4.0); return mix(d, a, (h - 0.75) * 4.0);
}
float sdRound(vec2 q, vec2 b, float r) { vec2 d = abs(q) - b + r; return length(max(d, 0.0)) + min(max(d.x, d.y), 0.0) - r; }
void main() {
  vec2 px = vec2(v.x, 1.0 - v.y) * R;
  vec2 off = vec2(0.0); float blur = G; vec3 add = vec3(0.0); float addA = 0.0;
  for (int i = 0; i < 3; i++) {
    if (W[i].w <= 0.0) continue;
    vec2 dv = px - W[i].xy; float L = length(dv); float d = L - W[i].z; float w = W[i].w;
    float m = exp(-(d * d) / (w * w * 0.5));
    vec2 n = dv / max(L, 1.0);
    off += n * P[i].x * sin(d / w * 3.14159) * m + vec2(0.0, P[i].x * 0.6 * sin(px.x / 37.0 + d / w * 2.0) * m);
    blur += P[i].y * m;
    float rimBand = exp(-pow((d - w * 0.55) / (w * 0.22), 2.0)) + 0.6 * exp(-pow((d + w * 0.6) / (w * 0.3), 2.0));
    float r = rimBand * P[i].z;
    add += irid(atan(n.y, n.x) / 6.2832 + d / (w * 6.0) + H) * r; addA = max(addA, r * 0.9);
  }
  vec2 uv = (px + off) / R;
  vec4 c = vec4(0.0); float tot = 0.0;
  for (int i = 0; i < 16; i++) {                       // two rings of taps, golden-angle spiral
    float k = float(i); float a = k * 2.39996; float rr = sqrt((k + 0.5) / 16.0);
    vec2 o = vec2(cos(a), sin(a)) * rr * blur / R;
    float wt = 1.0 - rr * 0.5; c += texture2D(T, uv + o) * wt; tot += wt;
  }
  c /= tot;
  // iridescent rim along the sheet's edge (the success glow, and a faint one while processing)
  float sd = sdRound(px - R * 0.5, R * 0.5, 36.0 * ${K});
  float e = exp(sd / 11.0) * E + exp(sd / 34.0) * E * 0.3;
  float ang = atan(px.y - R.y * 0.5, px.x - R.x * 0.5) / 6.2832;
  vec3 ec = irid(ang + H * 0.5 + 0.15) * e;
  vec3 col = c.rgb + add * (1.0 - c.a * 0.35) + ec;
  float al = clamp(max(c.a, max(addA, e * 0.9)), 0.0, 1.0);
  gl_FragColor = vec4(col, al);
}`;
function sh(type, src) { const o = gl.createShader(type); gl.shaderSource(o, src); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); return o; }
const prog = gl.createProgram(); gl.attachShader(prog, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(prog); gl.useProgram(prog);
const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
const loc = gl.getAttribLocation(prog, 'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
const gtex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, gtex);
gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
[gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T].forEach(p => gl.texParameteri(gl.TEXTURE_2D, p, gl.CLAMP_TO_EDGE));
gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
const U = n => gl.getUniformLocation(prog, n);
gl.uniform2f(U('R'), TW, TH); gl.uniform1i(U('T'), 0);
gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);

const POP = t => t < 0.5 ? mix(0.6, 1.1, UI(t / 0.5)) : mix(1.1, 1.0, UI((t - 0.5) / 0.5));   // 0.6 → 1.1 → 1
const fmt = v => { const [i, c] = v.toFixed(2).split('.'); return ['$' + Number(i).toLocaleString('en-US'), '.' + c]; };
function txt(str, x, y, size, weight, color, align = 'center') { tc.font = `${weight} ${size}px Manrope`; tc.fillStyle = color; tc.textAlign = align; tc.fillText(str, x, y); }
function runs(parts, cx, y, size) {           // centred line of [text, weight, colour] runs
  let w = 0; parts.forEach(([s, wt]) => { tc.font = `${wt} ${size}px Manrope`; w += tc.measureText(s).width; });
  let x = cx - w / 2; tc.textAlign = 'left';
  parts.forEach(([s, wt, col]) => { tc.font = `${wt} ${size}px Manrope`; tc.fillStyle = col; tc.fillText(s, x, y); x += tc.measureText(s).width; });
}
function amount(v, cx, y, size) {
  const [a, b] = fmt(v); tc.font = `500 ${size}px Manrope`; tc.letterSpacing = `${-0.04 * size}px`;
  const wa = tc.measureText(a).width, wb = tc.measureText(b).width, x = cx - (wa + wb) / 2; tc.textAlign = 'left';
  tc.fillStyle = '#F5F4F2'; tc.fillText(a, x, y); tc.fillStyle = '#77727E'; tc.fillText(b, x + wa, y); tc.letterSpacing = '0px';
}
function drawPost(t) {                       // the sheet's content after release, in points
  tc.setTransform(1, 0, 0, 1, 0, 0); tc.clearRect(0, 0, TW, TH); tc.setTransform(K, 0, 0, K, 0, 0);
  const lift = 64, rise = OUT(lin(t, B.release + 0.08, 0.6)), py = mix(KNOB_Y - lift, 66, rise);
  // the light point: crisp white core, tight lavender halo (S3)
  const pOn = UI(lin(t, B.release + 0.1, 0.12)) * (1 - UI(lin(t, B.success + 0.2, 0.15)));
  if (pOn > 0) {
    const br = 1 + 0.05 * Math.sin((t - B.release) * 5.5);
    let g = tc.createRadialGradient(187.5, py, 0, 187.5, py, 46 * br);
    g.addColorStop(0, `rgba(190,170,255,${0.45 * pOn})`); g.addColorStop(0.35, `rgba(150,120,255,${0.16 * pOn})`); g.addColorStop(1, 'rgba(124,58,237,0)');
    tc.fillStyle = g; tc.beginPath(); tc.arc(187.5, py, 46 * br, 0, 7); tc.fill();
    g = tc.createRadialGradient(187.5, py, 0, 187.5, py, 9); g.addColorStop(0, `rgba(255,255,255,${pOn})`); g.addColorStop(0.45, `rgba(255,255,255,${pOn})`); g.addColorStop(1, 'rgba(235,228,255,0)');
    tc.fillStyle = g; tc.beginPath(); tc.arc(187.5, py, 9, 0, 7); tc.fill();
  }
  // the disc: grows out of the point, pops 0.6 → 1.1 → 1 with the check (S3: bigger, pearl)
  const dOn = UI(lin(t, B.success + 0.2, 0.12));
  if (dOn > 0) {
    const s = POP(lin(t, B.success + 0.32, 0.36)) * mix(0.3, 1, OUT(lin(t, B.success + 0.2, 0.14))), r = 30 * s;
    tc.save(); tc.globalAlpha = dOn; tc.shadowColor = 'rgba(0,0,0,0.5)'; tc.shadowBlur = 14; tc.shadowOffsetY = 4;
    const g = tc.createRadialGradient(187.5, 66 - r * 0.35, r * 0.1, 187.5, 66, r); g.addColorStop(0, '#FFFFFF'); g.addColorStop(0.65, '#F2F0F6'); g.addColorStop(1, '#D9D5E2');
    tc.fillStyle = g; tc.beginPath(); tc.arc(187.5, 66, r, 0, 7); tc.fill(); tc.restore();
    const ck = UI(lin(t, B.success + 0.4, 0.22));
    if (ck > 0) { tc.save(); tc.translate(187.5, 66); tc.scale(s, s); tc.strokeStyle = '#15121B'; tc.lineWidth = 3; tc.lineCap = tc.lineJoin = 'round';
      tc.setLineDash([24, 24]); tc.lineDashOffset = 24 * (1 - ck); tc.beginPath(); tc.moveTo(-8, 0.5); tc.lineTo(-2.5, 6); tc.lineTo(9, -6); tc.stroke(); tc.restore(); }
  }
  // processing copy: revealed left to right out of a blur, gone under the success wave
  const rv = UI(lin(t, B.text, 0.5)), out = UI(lin(t, B.success + 0.18, 0.12));
  if (rv > 0 && out < 1) {
    tc.save(); tc.globalAlpha = 1 - out; tc.beginPath(); tc.rect(0, 0, 375 * Math.min(1, rv * 1.25), 520); tc.clip(); tc.filter = `blur(${2.5 * (1 - rv)}px)`;
    runs([['Paying $193.50 to ', 600, '#F5F4F2'], ['Redmond gutter business', 600, '#C3B2FF']], 187.5, 140, 15); tc.restore();
    tc.save(); tc.globalAlpha = UI(lin(t, B.text + 0.3, 0.3)) * (1 - out); txt('Gutter cleaning · Dec 5, morning', 187.5, 160, 12.5, 500, '#8D8894'); tc.restore();
  }
  // receipt: the amount counts up, then the lines
  const am = UI(lin(t, B.success + 0.36, 0.12));
  if (am > 0) {
    tc.save(); tc.globalAlpha = am; amount(mix(0, 193.5, OUT(lin(t, B.success + 0.36, 0.7))), 187.5, 156, 56); tc.restore();
    [[0.55, () => runs([['Paid to ', 500, '#8D8894'], ['Redmond gutter business', 600, '#F5F4F2']], 187.5, 190, 13)],
     [0.68, () => txt('Dec 8, 2026 · 7:12 PM', 187.5, 210, 12, 500, '#6F6A76')]].forEach(([d, f]) => {
      const k = UI(lin(t, B.success + d, 0.3)); if (k > 0) { tc.save(); tc.globalAlpha = k; tc.translate(0, 4 * (1 - k)); f(); tc.restore(); } });
  }
}
function ripple(t, t0, dur, cx, cy, r0, r1, w, amp, bl, rim) {   // one travelling ring, in points → px
  const u = lin(t, t0, dur); if (u <= 0 || u >= 1) return [0, 0, 0, 0, 0, 0, 0, 0];
  const env = Math.sin(Math.PI * u) ** 0.6;
  return [cx * K, cy * K, mix(r0, r1, OUT(u)) * K, w * K, amp * K * env, bl * env, rim * env, 0];
}
function drawGL(t) {
  drawPost(t);
  gl.bindTexture(gl.TEXTURE_2D, gtex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, tex);
  // processing: two radial ripples from the release point (amplitude 6, width 30% of the card)
  const ry = KNOB_Y - 64;
  const a = ripple(t, B.ripA, 1.0, 187.5, ry, 0, 560, 112, 6, 5, 0.8);
  const b = ripple(t, B.ripB, 1.0, 187.5, ry, 0, 560, 112, 6, 5, 0.8);
  // success: one brighter ring that rises through the card from below, then settles
  const c = ripple(t, B.success, 0.62, 187.5, 520 + 260, 220, 260 + 640, 150, 10, 14, 1.35);
  gl.uniform4fv(U('W'), [...a.slice(0, 4), ...b.slice(0, 4), ...c.slice(0, 4)]);
  gl.uniform4fv(U('P'), [...a.slice(4), ...b.slice(4), ...c.slice(4)]);
  const resolve = Math.sin(Math.PI * lin(t, B.success + 0.12, 0.5)) * 7;          // the card is soft, then sharpens
  gl.uniform1f(U('G'), resolve);
  const proc = 0.22 * UI(lin(t, B.ripA, 0.4)) * (1 - UI(lin(t, B.success, 0.2)));   // faint rim while processing
  const win = UI(lin(t, B.success + 0.2, 0.22)) * (1 - UI(lin(t, B.success + 0.85, 0.95)));   // S2: bright, held, then decays
  gl.uniform1f(U('E'), proc + 0.95 * win);
  gl.uniform1f(U('H'), t * 0.12);
  gl.viewport(0, 0, TW, TH); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
}

window.renderAt = function (t) {
  const lift = liftAt(t), g = glowAt(t);
  aurora(t, g);
  const out = UI(lin(t, B.release, 0.25));
  S($('pre'), { opacity: 1 - out, filter: `blur(${6 * out}px)` });
  const rest = 1 - Math.min(1, lift / 16);
  [0, 1, 2].forEach(i => { const ph = ((t * 0.9 - (2 - i) * 0.22) % 1 + 1) % 1; $('ch' + i).style.opacity = rest * (0.22 + 0.55 * Math.max(0, Math.sin(Math.PI * ph))); });
  const armed = t >= B.press2 ? UI(lin(t, B.lift2 + 0.42, 0.18)) : 0;
  $('cap1').style.opacity = 1 - armed; $('cap2').style.opacity = armed;
  $('cap1').style.transform = $('cap2').style.transform = `translateY(${-0.35 * lift}px)`;
  // knob: press squash, arrow → bolt, lift; on release it shrinks toward the light point
  const press = (t >= B.press1 && t < B.drop1 + 0.3) || (t >= B.press2 && t < B.release);
  const p0 = t < B.press2 ? B.press1 : B.press2;
  const squash = press ? 1 - 0.05 * UI(lin(t, p0, 0.12)) + 0.05 * UI(lin(t, p0 + 0.14, 0.2)) : 1;
  const morph = press ? UI(lin(t, p0, 0.22)) : (t >= B.drop1 + 0.3 && t < B.press2 ? 1 - UI(lin(t, B.drop1 + 0.3, 0.2)) : 0);
  $('arrow').style.opacity = 1 - morph; $('bolt').style.opacity = morph;
  $('arrow').style.transform = `scale(${1 - 0.3 * morph}) rotate(${-20 * morph}deg)`; $('bolt').style.transform = `scale(${0.7 + 0.3 * morph})`;
  const shrink = UI(lin(t, B.release, 0.22)), size = mix(56, 12, shrink), ky = KNOB_Y - lift;
  S($('knob'), { left: (KX - size / 2) + 'px', top: (ky - size / 2) + 'px', width: size + 'px', height: size + 'px', borderRadius: size / 2 + 'px',
    opacity: 1 - UI(lin(t, B.release + 0.1, 0.1)), transform: `scale(${squash})`, overflow: 'hidden' });
  [$('arrow'), $('bolt')].forEach(el => { el.style.left = (size / 2 - 12) + 'px'; el.style.top = (size / 2 - 12) + 'px'; });
  $('check').style.display = 'none';
  if (t >= B.release) drawGL(t); else { gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); }
  const dn = OUT(lin(t, B.done, 0.35)); S($('done'), { opacity: dn, transform: `scale(${0.94 + 0.06 * dn})` });
};
