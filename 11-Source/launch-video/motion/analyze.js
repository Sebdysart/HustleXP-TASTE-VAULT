// Summarise measured frame pairs: cuts, how much of the time the picture moves and how fast, how moves start and stop, holds.
// Same function runs in Node and in the browser. rows: [t, diff, tx, ty, k, r, n, used]; tx/ty in px of a 160-px-wide frame.
function ANALYZE(rows, fps, ranges) {
  const N = rows.length, med = a => { const s = [...a].sort((x, y) => x - y); return s.length ? s[s.length >> 1] : 0; };
  const pct = (a, p) => { const s = [...a].sort((x, y) => x - y); return s.length ? s[Math.min(s.length - 1, Math.floor(p * s.length))] : 0; };
  const diff = rows.map(r => r[1]);
  // cuts: a one-frame spike far above its neighbourhood
  const cut = rows.map((r, i) => { const w = diff.slice(Math.max(0, i - 6), i).concat(diff.slice(i + 1, i + 7)); return r[1] > 15 && r[1] > 4 * med(w); });
  const valid = rows.map((r, i) => r[7] >= 6 && !cut[i]);
  const raw = rows.map(r => ({ sp: Math.hypot(r[2], r[3]) / 160 * 100 * fps, z: r[4] * 100 * fps, rot: r[5] * 180 / Math.PI * fps }));
  // 5-frame median per component (tracker glitches are single frames)
  const sm = raw.map((_, i) => {
    const w = []; for (let j = i - 2; j <= i + 2; j++) if (j >= 0 && j < N && valid[j]) w.push(raw[j]);
    if (!valid[i] || w.length < 3) return null;
    return { sp: med(w.map(o => o.sp)), z: med(w.map(o => o.z)), rot: med(w.map(o => o.rot)) };
  });
  // motion level per frame: the larger of translation (%W/s), zoom (%/s) and rotation (deg/s)
  const lvl = sm.map(o => o ? Math.max(o.sp, Math.abs(o.z), Math.abs(o.rot)) : null);
  const cls = lvl.map((l, i) => l === null ? (cut[i] ? 'cut' : 'untracked') : l >= 15 ? 'fast' : l >= 3 ? 'move' : l >= 0.5 ? 'drift' : 'still');
  function summarise(i0, i1) {
    const c = { fast: 0, move: 0, drift: 0, still: 0, untracked: 0, cut: 0 }; let n = 0;
    for (let i = i0; i < i1; i++) { c[cls[i]]++; n++; }
    const share = {}; for (const k in c) share[k] = +(100 * c[k] / Math.max(1, n)).toFixed(0);
    // moves: runs of fast/move frames (gaps of 1 frame bridged)
    const moves = []; let s = -1;
    for (let i = i0; i <= i1; i++) {
      const m = i < i1 && (cls[i] === 'fast' || cls[i] === 'move' || (s >= 0 && i + 1 < i1 && (cls[i + 1] === 'fast' || cls[i + 1] === 'move') && cls[i] !== 'cut'));
      if (m && s < 0) s = i; else if (!m && s >= 0) { moves.push([s, i]); s = -1; }
    }
    const mv = moves.filter(([a, b]) => b - a >= 3).map(([a, b]) => {
      const L = lvl.slice(a, b).map(x => x || 0); const pk = Math.max(...L), ip = L.indexOf(pk);
      return { t: +rows[a][0].toFixed(2), dur: +((b - a) / fps).toFixed(2), peak: +pk.toFixed(0), rise: +(ip / fps).toFixed(2), fall: +((b - a - 1 - ip) / fps).toFixed(2) };
    });
    // holds: runs of still/drift frames, broken by moves or cuts
    const holds = []; s = -1;
    for (let i = i0; i <= i1; i++) {
      const h = i < i1 && (cls[i] === 'still' || cls[i] === 'drift');
      if (h && s < 0) s = i; else if (!h && s >= 0) { if (i - s >= 6) holds.push(+((i - s) / fps).toFixed(2)); s = -1; }
    }
    const cuts = []; for (let i = i0; i < i1; i++) if (cut[i]) cuts.push(+rows[i][0].toFixed(2));
    const dz = []; for (let i = i0; i < i1; i++) if (cls[i] === 'drift' && sm[i]) dz.push(Math.abs(sm[i].z));
    const ds = []; for (let i = i0; i < i1; i++) if (cls[i] === 'drift' && sm[i]) ds.push(sm[i].sp);
    // in-place change: pixels change while the frame is not moving (typing, ticking numbers, fades)
    let inplace = 0, still = 0; for (let i = i0; i < i1; i++) if (cls[i] === 'still' || cls[i] === 'drift') { still++; if (rows[i][1] > 0.6) inplace++; }
    return {
      secs: +((i1 - i0) / fps).toFixed(1), cuts: cuts.length, cutTimes: cuts, share,
      movesPer10s: +(10 * mv.length / ((i1 - i0) / fps)).toFixed(1),
      movePeakMedian: med(mv.map(m => m.peak)), movePeakP90: pct(mv.map(m => m.peak), 0.9),
      moveDurMedian: med(mv.map(m => m.dur)), riseMedian: med(mv.map(m => m.rise)), fallMedian: med(mv.map(m => m.fall)),
      holdMedian: med(holds), holdP90: pct(holds, 0.9), holdMax: holds.length ? Math.max(...holds) : 0, holds: holds.length,
      driftZoomMedian: +med(dz).toFixed(1), driftSpeedMedian: +med(ds).toFixed(1),
      inPlaceChangeShareOfHolds: +(100 * inplace / Math.max(1, still)).toFixed(0), moves: mv,
    };
  }
  const out = { all: summarise(0, N) };
  if (ranges) for (const [name, a, b] of ranges) out[name] = summarise(Math.max(0, Math.round(a * fps) - 1), Math.min(N, Math.round(b * fps) - 1));
  return out;
}
if (typeof module !== 'undefined') module.exports = ANALYZE;
