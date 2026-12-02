/* Deterministic film scenes: renderAt(scene, t) sets every style from t (seconds) and resolves once images are drawn. */
(() => {
  const $ = s => document.querySelector(s);
  /* the page's one curve, cubic-bezier(0.2, 0, 0, 1) */
  const bz = (a, b, u) => 3 * (1 - u) * (1 - u) * u * a + 3 * (1 - u) * u * u * b + u * u * u;
  function ease(x) {
    if (x <= 0) return 0; if (x >= 1) return 1;
    let lo = 0, hi = 1;
    for (let k = 0; k < 30; k++) { const m = (lo + hi) / 2; if (bz(0.2, 0, m) < x) lo = m; else hi = m; }
    return bz(0, 1, (lo + hi) / 2);
  }
  const lin = (t, a, d) => Math.max(0, Math.min(1, (t - a) / d));
  const seg = (t, a, d) => ease(lin(t, a, d));
  const rise = (el, p, px, s0) => {
    el.style.opacity = p;
    el.style.transform = `translateY(${((1 - p) * px).toFixed(2)}px)` + (s0 ? ` scale(${(s0 + (1 - s0) * p).toFixed(4)})` : '');
  };
  const show = id => document.querySelectorAll('.scene').forEach(s => { s.style.display = s.id === id ? 'block' : 'none'; });

  /* ---------- open: montage, then the headline, which glides to its place on the page ---------- */
  const CLIPS = [['rake', 0], ['gut', 1.2], ['paint', 2.4], ['wash', 3.6], ['drill', 4.8]];
  const CUT = 6.0;
  let geo = null;
  function measure() {
    const h = $('#h1'); h.style.transform = 'none';
    const r0 = h.getBoundingClientRect();
    let right = 0;
    h.querySelectorAll('.w, .hd').forEach(e => { right = Math.max(right, e.getBoundingClientRect().right); });
    const w = right - r0.left, ht = 176, S = 1.42;
    geo = { S, dx: (1920 - w * S) / 2 - 288, dy: (1080 - ht * S) / 2 - 169 - 10 };
  }
  async function open(t) {
    show('s-open');
    if (!geo) measure();
    const clip = $('#clip');
    let wait = null;
    if (t < CUT) {
      let i = CLIPS.length - 1; while (i > 0 && t < CLIPS[i][1]) i--;
      const [name, st] = CLIPS[i];
      const n = Math.min(45, Math.floor((t - st) * 30 + 1e-6) + 1);
      const src = `/lv/frames/${name}/${String(n).padStart(3, '0')}.jpg`;
      if (clip.getAttribute('src') !== src) { clip.src = src; wait = clip.decode().catch(() => {}); }
      clip.style.display = 'block';
      clip.style.transform = `scale(${(1 + 0.04 * lin(t, st, 1.2)).toFixed(4)})`;
      $('#dim').style.opacity = t >= 4.8 ? (0.64 * seg(t, 4.8, 0.3)).toFixed(3) : 0;
    } else { clip.style.display = 'none'; $('#dim').style.opacity = 1; }
    $('#black').style.opacity = (1 - lin(t, 0, 0.4)).toFixed(3);
    document.querySelectorAll('#h1 .w').forEach((w, k) => rise(w, seg(t, 4.86 + k * 0.09, 0.42), 20));
    const p = seg(t, CUT + 0.02, 0.55), hd = $('#hd');
    hd.style.clipPath = `inset(-30% ${((1 - p) * 102).toFixed(2)}% -30% -4%)`;
    hd.style.transform = `translateY(${((1 - seg(t, CUT, 0.4)) * 8).toFixed(2)}px)`;
    const g = seg(t, 8.4, 0.9), S = geo.S + (1 - geo.S) * g;
    $('#h1').style.transform = g >= 1 ? 'none' : `translate(${(geo.dx * (1 - g)).toFixed(2)}px, ${(geo.dy * (1 - g)).toFixed(2)}px) scale(${S.toFixed(4)})`;
    if (wait) await wait;
  }

  /* ---------- trust: the three promises, with HustleXP's icons ---------- */
  function trust(t, D) {
    show('s-trust');
    rise($('#tr-h'), seg(t, 0.05, 0.55), 22);
    document.querySelectorAll('#tr-cols .col').forEach((c, k) => {
      const st = 0.75 + k * 0.45;
      rise(c.querySelector('svg'), seg(t, st, 0.45), 0, 0.9);
      const p = seg(t, st + 0.08, 0.5);
      rise(c.querySelector('h3'), p, 16); rise(c.querySelector('p'), seg(t, st + 0.14, 0.5), 16);
    });
    $('#s-trust').style.opacity = (1 - lin(t, D - 0.3, 0.3)).toFixed(3);
  }
  /* ---------- proof: the one verbatim Nextdoor recommendation the page carries ---------- */
  function proof(t, D) {
    show('s-proof');
    rise($('#pf-src'), seg(t, 0.05, 0.5), 14);
    document.querySelectorAll('#pf-q .ln').forEach((l, k) => rise(l, seg(t, 0.3 + k * 0.12, 0.6), 24));
    rise($('#pf-by'), seg(t, 0.95, 0.5), 12);
    $('#s-proof').style.opacity = (1 - lin(t, D - 0.3, 0.3)).toFixed(3);
  }
  /* ---------- end card ---------- */
  function end(t, D) {
    show('s-end');
    rise($('#lock img'), seg(t, 0.05, 0.7), 0, 0.92);
    rise($('#lock span'), seg(t, 0.18, 0.6), 14);
    rise($('#end-h'), seg(t, 0.6, 0.55), 18);
    rise($('#end-cta'), seg(t, 0.9, 0.55), 14);
    rise($('#end-area'), seg(t, 1.2, 0.55), 10);
    $('#end-black').style.opacity = lin(t, D - 0.8, 0.8).toFixed(3);
  }
  const D = { trust: 4.8, proof: 4.8, end: 6.0 };
  window.renderAt = async (scene, t) => {
    if (scene === 'open') await open(t);
    else if (scene === 'trust') trust(t, D.trust);
    else if (scene === 'proof') proof(t, D.proof);
    else if (scene === 'end') end(t, D.end);
    return true;
  };
  window.filmReady = (async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => {}))); return true; })();
})();
