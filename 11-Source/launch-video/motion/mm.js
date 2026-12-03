// Motion measurement: one frame pair at a time, on 320x180 grayscale.
// Same code runs in the browser (reference films) and in Node (our builds).
// Per pair: mean abs difference, and a similarity fit (translation, zoom, rotation) to block-matched motion vectors.
function MM() {
  const W = 320, H = 180;
  function blur(a) {
    const o = new Float32Array(W * H);
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      let s = 0, n = 0;
      for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) {
        const xx = x + i, yy = y + j; if (xx < 0 || yy < 0 || xx >= W || yy >= H) continue; s += a[yy * W + xx]; n++;
      }
      o[y * W + x] = s / n;
    }
    return o;
  }
  function down(a, w, h) {
    const w2 = w >> 1, h2 = h >> 1, o = new Float32Array(w2 * h2);
    for (let y = 0; y < h2; y++) for (let x = 0; x < w2; x++)
      o[y * w2 + x] = (a[2 * y * w + 2 * x] + a[2 * y * w + 2 * x + 1] + a[(2 * y + 1) * w + 2 * x] + a[(2 * y + 1) * w + 2 * x + 1]) / 4;
    return o;
  }
  function prep(gray) { const b = blur(gray), l1 = down(b, W, H), l2 = down(l1, W / 2, H / 2); return { b, l1, l2 }; }
  function sad(A, B, w, h, bx, by, bs, dx, dy) {
    let s = 0;
    for (let y = 0; y < bs; y++) {
      const ya = by + y, yb = ya + dy; if (yb < 0 || yb >= h) return Infinity;
      for (let x = 0; x < bs; x++) {
        const xa = bx + x, xb = xa + dx; if (xb < 0 || xb >= w) return Infinity;
        s += Math.abs(A[ya * w + xa] - B[yb * w + xb]);
      }
    }
    return s;
  }
  // returns {diff, tx, ty (level-1 px per frame, 160 px = frame width), k (zoom per frame), r (rad per frame), n, used}
  function pair(P, C) {
    let d = 0; for (let i = 0; i < W * H; i++) d += Math.abs(P.b[i] - C.b[i]); d /= W * H;
    const w1 = W / 2, h1 = H / 2, w2 = W / 4, h2 = H / 4, BS = 12, R2 = 8;
    const vec = [];
    for (let by = 6; by + BS <= h1 - 6; by += 10) for (let bx = 6; bx + BS <= w1 - 6; bx += 10) {
      let m = 0, q = 0; for (let y = 0; y < BS; y++) for (let x = 0; x < BS; x++) { const v = P.l1[(by + y) * w1 + bx + x]; m += v; q += v * v; }
      m /= BS * BS; const sd = Math.sqrt(Math.max(0, q / (BS * BS) - m * m)); if (sd < 3) continue;
      // coarse at level 2
      let best = Infinity, cx = 0, cy = 0, tot = 0, cnt = 0;
      const bx2 = bx >> 1, by2 = by >> 1, bs2 = BS >> 1;
      for (let dy = -R2; dy <= R2; dy++) for (let dx = -R2; dx <= R2; dx++) {
        const s = sad(P.l2, C.l2, w2, h2, bx2, by2, bs2, dx, dy); if (s === Infinity) continue;
        tot += s; cnt++; if (s < best) { best = s; cx = dx; cy = dy; }
      }
      if (!cnt) continue;
      // refine at level 1
      let b1 = Infinity, fx = 0, fy = 0; const S = {};
      for (let dy = 2 * cy - 2; dy <= 2 * cy + 2; dy++) for (let dx = 2 * cx - 2; dx <= 2 * cx + 2; dx++) {
        const s = sad(P.l1, C.l1, w1, h1, bx, by, BS, dx, dy); S[dx + ',' + dy] = s; if (s < b1) { b1 = s; fx = dx; fy = dy; }
      }
      if (b1 === Infinity) continue;
      if (best / (tot / cnt) > 0.6) continue;              // ambiguous match (flat or repeating)
      // refine again at full 320x180 (blurred), then sub-pixel by parabola
      let b0 = Infinity, gx = 0, gy = 0; const T = {};
      for (let dy = 2 * fy - 2; dy <= 2 * fy + 2; dy++) for (let dx = 2 * fx - 2; dx <= 2 * fx + 2; dx++) {
        const s = sad(P.b, C.b, W, H, 2 * bx, 2 * by, 2 * BS, dx, dy); T[dx + ',' + dy] = s; if (s < b0) { b0 = s; gx = dx; gy = dy; }
      }
      if (b0 === Infinity) continue;
      const sub = (a, b, c) => { if (!isFinite(a) || !isFinite(c)) return 0; const den = Math.max(a, c) - b; return den > 0 ? 0.5 * (a - c) / den : 0; };   // equiangular fit (SAD is V-shaped)
      const ux = (gx + sub(T[(gx - 1) + ',' + gy], b0, T[(gx + 1) + ',' + gy])) / 2;
      const uy = (gy + sub(T[gx + ',' + (gy - 1)], b0, T[gx + ',' + (gy + 1)])) / 2;
      vec.push([bx + BS / 2 - w1 / 2, by + BS / 2 - h1 / 2, ux, uy]);
    }
    const out = { diff: d, tx: 0, ty: 0, k: 0, r: 0, n: vec.length, used: 0 };
    if (vec.length < 6) return out;
    let use = vec;
    for (let it = 0; it < 3; it++) {
      // least squares: u = tx + k x - r y ; v = ty + k y + r x
      let n = use.length, sx = 0, sy = 0, su = 0, sv = 0, sxx = 0, sxu = 0, syv = 0, sxv = 0, syu = 0;
      for (const [x, y, u, v] of use) { sx += x; sy += y; su += u; sv += v; sxx += x * x + y * y; sxu += x * u; syv += y * v; sxv += x * v; syu += y * u; }
      const mx = sx / n, my = sy / n, var_ = sxx / n - mx * mx - my * my;
      const k = var_ > 1e-6 ? ((sxu + syv) / n - mx * su / n - my * sv / n) / var_ : 0;
      const r = var_ > 1e-6 ? ((sxv - syu) / n - mx * sv / n + my * su / n) / var_ : 0;
      const tx = su / n - k * mx + r * my, ty = sv / n - k * my - r * mx;
      Object.assign(out, { tx, ty, k, r, used: n });
      const res = vec.map(([x, y, u, v]) => Math.hypot(u - (tx + k * x - r * y), v - (ty + k * y + r * x)));
      const keep = vec.filter((_, i) => res[i] < 1.2);
      if (keep.length < 6 || keep.length === use.length) break;
      use = keep;
    }
    return out;
  }
  return { W, H, prep, pair };
}
if (typeof module !== 'undefined') module.exports = MM;
