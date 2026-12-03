// iOS chrome for the film's phones, drawn in points (393 x 852) on a context already scaled to the screen canvas:
// the status bar and home indicator, and the dark-mode keyboard (letters, numbers, decimal pad) with key pop-ups.
const W = 393, H = 852, FONT = 'Inter, "SF Pro Text", system-ui, sans-serif';
const KEY = '#6c6c70', SPECIAL = '#454548', BG = 'rgb(38,38,41)';

export function statusBar(c, { dark = true } = {}) {
  const ink = dark ? '#ffffff' : '#000000';
  c.save();
  c.fillStyle = ink; c.font = `600 17px ${FONT}`; c.textAlign = 'center'; c.textBaseline = 'alphabetic';
  c.fillText('9:41', 70, 35.6);
  // cellular: four bars
  let x = 289; const base = 35.2;
  [4.6, 6.9, 9.2, 11.5].forEach((h, i) => { c.beginPath(); c.roundRect(x + i * 4.7, base - h, 3.1, h, 1); c.fill(); });
  // Wi-Fi: three arcs and a dot fanning up from one point
  const wx = 316.5, wy = base - 0.6;
  c.strokeStyle = ink; c.lineCap = 'round';
  [[10.6, 2.3], [6.9, 2.3]].forEach(([r, lw]) => { c.lineWidth = lw; c.beginPath(); c.arc(wx, wy, r, -Math.PI * 0.75, -Math.PI * 0.25); c.stroke(); });
  c.beginPath(); c.moveTo(wx, wy); c.arc(wx, wy, 3.9, -Math.PI * 0.75, -Math.PI * 0.25); c.closePath(); c.fill();
  // battery
  c.globalAlpha = 0.4; c.lineWidth = 1; c.beginPath(); c.roundRect(331.5, 24.3, 24.4, 11.6, 3.7); c.stroke();
  c.beginPath(); c.roundRect(357, 28, 1.6, 4.2, 0.8); c.fill(); c.globalAlpha = 1;
  c.beginPath(); c.roundRect(333.5, 26.3, 20.4, 7.6, 2.2); c.fill();
  // Dynamic Island
  c.fillStyle = '#000'; c.beginPath(); c.roundRect(134.5, 11, 124, 36.6, 18.3); c.fill();
  c.restore();
}
export function homeIndicator(c, { dark = true } = {}) {
  c.save(); c.fillStyle = dark ? 'rgba(255,255,255,0.92)' : 'rgba(0,0,0,0.85)'; c.beginPath(); c.roundRect(W / 2 - 67, H - 13, 134, 5, 2.5); c.fill(); c.restore();
}

const ROWS = { letters: ['qwertyuiop', 'asdfghjkl', 'zxcvbnm'], numbers: ['1234567890', '-/:;()$&@"', ".,?!'"] };
function key(c, x, y, w, h, fill, lit) {
  c.fillStyle = 'rgba(0,0,0,0.42)'; c.beginPath(); c.roundRect(x, y + 1, w, h, 5.5); c.fill();
  c.fillStyle = lit ? '#8e8e93' : fill; c.beginPath(); c.roundRect(x, y, w, h, 5.5); c.fill();
}
function label(c, s, x, y, size, weight = 400) { c.fillStyle = '#fff'; c.font = `${weight} ${size}px ${FONT}`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(s, x, y); }
function shiftGlyph(c, cx, cy, on) {
  c.save(); c.translate(cx, cy); c.beginPath();
  c.moveTo(0, -9); c.lineTo(9, 1); c.lineTo(4.2, 1); c.lineTo(4.2, 8); c.lineTo(-4.2, 8); c.lineTo(-4.2, 1); c.lineTo(-9, 1); c.closePath();
  if (on) { c.fillStyle = '#000'; c.fill(); } else { c.strokeStyle = '#fff'; c.lineWidth = 1.6; c.lineJoin = 'round'; c.stroke(); }
  c.restore();
}
function deleteGlyph(c, cx, cy) {
  c.save(); c.translate(cx, cy); c.strokeStyle = '#fff'; c.lineWidth = 1.6; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(-11, 0); c.lineTo(-5, -8); c.lineTo(11, -8); c.lineTo(11, 8); c.lineTo(-5, 8); c.closePath(); c.stroke();
  c.beginPath(); c.moveTo(-0.5, -3.5); c.lineTo(6.5, 3.5); c.moveTo(6.5, -3.5); c.lineTo(-0.5, 3.5); c.stroke(); c.restore();
}
function emojiGlyph(c, cx, cy) {
  c.save(); c.strokeStyle = 'rgba(255,255,255,0.92)'; c.lineWidth = 1.7;
  c.beginPath(); c.arc(cx, cy, 11, 0, Math.PI * 2); c.stroke();
  c.beginPath(); c.arc(cx, cy + 1.5, 6, 0.15 * Math.PI, 0.85 * Math.PI); c.stroke();
  c.fillStyle = 'rgba(255,255,255,0.92)'; c.beginPath(); c.arc(cx - 3.6, cy - 3, 1.5, 0, Math.PI * 2); c.arc(cx + 3.6, cy - 3, 1.5, 0, Math.PI * 2); c.fill(); c.restore();
}
function micGlyph(c, cx, cy) {
  c.save(); c.strokeStyle = 'rgba(255,255,255,0.92)'; c.fillStyle = 'rgba(255,255,255,0.92)'; c.lineWidth = 1.7; c.lineCap = 'round';
  c.beginPath(); c.roundRect(cx - 4, cy - 11, 8, 14, 4); c.fill();
  c.beginPath(); c.arc(cx, cy - 2, 8, 0.05 * Math.PI, 0.95 * Math.PI); c.stroke();
  c.beginPath(); c.moveTo(cx, cy + 6); c.lineTo(cx, cy + 10); c.stroke(); c.restore();
}
function popup(c, x, y, w, h, ch) {
  // the key grows a bubble above it while it is held
  // edge keys (q, p, 1, 0) grow their bubble inward, as iOS does, so it never leaves the screen
  const bw = w + 20, by = y - 54, bh = 52; let bx = x - 10;
  if (bx < 3) bx = x; else if (bx + bw > 390) bx = x + w - bw;
  c.save(); c.shadowColor = 'rgba(0,0,0,0.45)'; c.shadowBlur = 6; c.shadowOffsetY = 1;
  c.fillStyle = KEY; c.beginPath(); c.roundRect(bx, by, bw, bh, 9); c.fill();
  c.beginPath(); c.moveTo(bx, by + bh - 9); c.quadraticCurveTo(bx + 1, by + bh + 4, x, y + 8); c.lineTo(x, y + h - 5.5); c.quadraticCurveTo(x, y + h, x + 5.5, y + h);
  c.lineTo(x + w - 5.5, y + h); c.quadraticCurveTo(x + w, y + h, x + w, y + h - 5.5); c.lineTo(x + w, y + 8); c.quadraticCurveTo(bx + bw - 1, by + bh + 4, bx + bw, by + bh - 9); c.closePath(); c.fill();
  c.restore();
  label(c, ch, bx + bw / 2, by + 26, 34);
}

/* st: { type: 'letters' | 'numbers' | 'decimal', slide: 0..1 (eased), pressed: character or null, shift: bool, suggestions: [a, b, c] } */
export function keyboard(c, st) {
  if (!st || st.slide <= 0.001) return;
  const kh = st.type === 'decimal' ? 258 : 336, top = H - kh * st.slide;
  c.save();
  c.fillStyle = BG; c.fillRect(0, top, W, kh + 1);
  c.fillStyle = 'rgba(255,255,255,0.07)'; c.fillRect(0, top, W, 0.5);
  if (st.type === 'decimal') {
    const kw = (W - 6 * 2 - 6 * 2) / 3, sub = ['', 'ABC', 'DEF', 'GHI', 'JKL', 'MNO', 'PQRS', 'TUV', 'WXYZ', '', '', ''];
    const keys = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '.', '0', 'del'];
    keys.forEach((k, i) => {
      const x = 6 + (i % 3) * (kw + 6), y = top + 6 + Math.floor(i / 3) * 52, h = 46, lit = st.pressed === k;
      if (k !== '.' && k !== 'del') key(c, x, y, kw, h, KEY, lit);
      if (k === 'del') deleteGlyph(c, x + kw / 2, y + h / 2);
      else if (k === '.') label(c, '.', x + kw / 2, y + h / 2 - 4, 28);
      else { label(c, k, x + kw / 2, y + h / 2 - (sub[i] ? 6 : 0), 26); if (sub[i]) { c.save(); c.font = `600 10px ${FONT}`; c.fillStyle = '#fff'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(sub[i].split('').join(' '), x + kw / 2, y + h / 2 + 13); c.restore(); } }
    });
    c.restore(); return;
  }
  // predictive bar
  const sug = st.suggestions || ['', '', ''];
  c.fillStyle = 'rgba(255,255,255,0.18)'; c.fillRect(131, top + 13, 0.7, 19); c.fillRect(262, top + 13, 0.7, 19);
  sug.forEach((s, i) => { if (s) label(c, s, 65.5 + i * 131, top + 23, 16.5); });
  const kw = (W - 6 - 54) / 10, rows = ROWS[st.type === 'numbers' ? 'numbers' : 'letters'], rowY = [52, 106, 160, 214].map(v => top + v), kh2 = 42;
  let held = null;
  const place = [];
  rows[0].split('').forEach((k, i) => place.push([k, 3 + i * (kw + 6), rowY[0], kw]));
  if (st.type === 'numbers') rows[1].split('').forEach((k, i) => place.push([k, 3 + i * (kw + 6), rowY[1], kw]));
  else rows[1].split('').forEach((k, i) => place.push([k, 3 + (kw + 6) / 2 + i * (kw + 6), rowY[1], kw]));
  if (st.type === 'numbers') { const w5 = 47, x0 = 45 + (303 - (5 * w5 + 24)) / 2; rows[2].split('').forEach((k, i) => place.push([k, x0 + i * (w5 + 6), rowY[2], w5])); }
  else { const x0 = 45 + (303 - (7 * kw + 36)) / 2; rows[2].split('').forEach((k, i) => place.push([k, x0 + i * (kw + 6), rowY[2], kw])); }
  for (const [k, x, y, w] of place) {
    const lit = st.pressed === k || st.pressed === k.toUpperCase();
    key(c, x, y, w, kh2, KEY, false);
    if (lit) held = [k, x, y, w];
    else label(c, st.type === 'letters' && st.shift ? k.toUpperCase() : k, x + w / 2, y + kh2 / 2 - 1, 23);
  }
  // shift / #+=, delete, 123 / ABC, space, return
  if (st.type === 'numbers') { key(c, 3, rowY[2], 42, kh2, SPECIAL); label(c, '#+=', 24, rowY[2] + 21, 15.5); }
  else { key(c, 3, rowY[2], 42, kh2, st.shift ? '#ffffff' : SPECIAL); shiftGlyph(c, 24, rowY[2] + 21, st.shift); }
  key(c, 348, rowY[2], 42, kh2, SPECIAL); deleteGlyph(c, 369, rowY[2] + 21);
  key(c, 3, rowY[3], 89, kh2, SPECIAL); label(c, st.type === 'numbers' ? 'ABC' : '123', 47.5, rowY[3] + 21, 16);
  key(c, 98, rowY[3], 192, kh2, KEY, st.pressed === ' '); label(c, 'space', 194, rowY[3] + 21, 16);
  key(c, 296, rowY[3], 94, kh2, SPECIAL); label(c, 'return', 343, rowY[3] + 21, 16);
  emojiGlyph(c, 30, top + 293); micGlyph(c, 363, top + 293);
  if (held) { const [k, x, y, w] = held; popup(c, x, y, w, kh2, st.type === 'letters' && /[A-Z]/.test(st.pressed) ? k.toUpperCase() : k); }
  c.restore();
}

// what the keyboard shows while `text` is being typed one character every `step` seconds from t0 (app time tau)
export function typingState(text, t0, step, tau) {
  const i = Math.floor((tau - t0) / step + 1e-6);          // index of the last character pressed
  const typed = Math.max(0, Math.min(text.length, i + 1));
  const age = tau - (t0 + i * step), ch = i >= 0 && i < text.length && age < 0.075 ? text[i] : null;
  const next = text[typed] || '', last = typed ? text[typed - 1] : '';
  const isNum = s => /[0-9\-.]/.test(s);
  const numbers = (ch && isNum(ch)) || isNum(next) || (isNum(last) && next !== '' && !/[\sA-Za-z]/.test(next));
  const shift = typed === 0;
  const done = text.slice(0, typed), m = done.match(/([A-Za-z0-9\-]*)$/), part = m ? m[1] : '';
  const words = text.split(/(\s+)/).filter(w => w.trim()), wi = done.split(/\s+/).filter(Boolean).length - (part ? 1 : 0);
  const target = (words[wi] || '').replace(/[.,]$/, '');
  let suggestions;
  if (!part) suggestions = ['I', 'the', 'and'];
  else {
    // the second guess is a near neighbour, as the iOS bar offers (not an invented plural)
    const NEAR = { Clean: 'Cleaning', the: 'they', gutters: 'gutter', on: 'of', my: 'me', '2-story': 'two-story', house: 'home', About: 'Above', '140': '1400', feet: 'feel' };
    let alt = NEAR[target] || 'and'; if (alt === part) alt = 'and';
    suggestions = [`“${part}”`, target, alt];
  }
  return { type: numbers ? 'numbers' : 'letters', pressed: ch, shift, suggestions };
}
