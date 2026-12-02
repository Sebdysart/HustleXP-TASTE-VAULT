/* Launch film v2: every style is a function of t (seconds). renderAt(t) resolves once the phone's app frame is drawn. */
(() => {
  const $ = s => document.querySelector(s);
  const cb = (x1, y1, x2, y2) => { const B = (a, b, u) => 3 * (1 - u) * (1 - u) * u * a + 3 * (1 - u) * u * u * b + u * u * u;
    return x => { if (x <= 0) return 0; if (x >= 1) return 1; let lo = 0, hi = 1; for (let k = 0; k < 28; k++) { const m = (lo + hi) / 2; if (B(x1, x2, m) < x) lo = m; else hi = m; } return B(y1, y2, (lo + hi) / 2); }; };
  const ease = cb(0.2, 0, 0, 1), whip = cb(0.7, 0, 0.16, 1), inout = cb(0.45, 0, 0.55, 1), out = cb(0.3, 0, 0.8, 0.15);
  const lin = (t, a, d) => Math.max(0, Math.min(1, (t - a) / d));
  const mix = (a, b, p) => a + (b - a) * p;
  const f2 = v => v.toFixed(2), f4 = v => v.toFixed(4);

  /* backgrounds */
  const RINGS = [[-16, 110, 1500], [-16, 110, 1150], [-16, 110, 820], [116, -12, 1300], [116, -12, 940], [116, -12, 600]];
  $('#violet').innerHTML = RINGS.map(([x, y, d]) => `<i style="left:${x}%;top:${y}%;width:${d}px;height:${d}px;margin:${-d / 2}px 0 0 ${-d / 2}px"></i>`).join('');
  const rings = [...document.querySelectorAll('#violet i')];
  function violet(t) {
    let clip = 'inset(0 0 100% 0)';
    if (t >= 2.2 && t < 9.9) {
      const a = whip(lin(t, 2.22, 0.4)), b = whip(lin(t, 9.45, 0.38));
      clip = `inset(${f2((1 - a) * 100)}% ${f2(b * 100)}% 0 0)`;
    } else if (t >= 11.2 && t < 14.8) {
      const a = whip(lin(t, 11.22, 0.38)), b = whip(lin(t, 14.25, 0.38));
      clip = `inset(0 0 ${f2(b * 100)}% ${f2((1 - a) * 100)}%)`;
    }
    $('#violet').style.clipPath = clip;
    rings.forEach((r, k) => { r.style.transform = `scale(${f4(1 + 0.012 * t + 0.002 * k * t)})`; });
  }

  /* kinetic type: words blur in (staggered), then rise out */
  const kins = {};
  document.querySelectorAll('.kin').forEach(k => { kins[k.id] = [...k.querySelectorAll('span')]; });
  function kin(id, tin, tout, { stagger = 0.075, rise = 34, outRise = 70, blur = 18, scale0 = 1.04 } = {}) {
    const words = kins[id], el = $('#' + id);
    el.style.display = (t => true)() ? '' : 'none';
    return t => {
      if (t < tin - 0.05 || t > tout + 0.6) { el.style.visibility = 'hidden'; return; }
      el.style.visibility = 'visible';
      words.forEach((w, k) => {
        const pin = ease(lin(t, tin + k * stagger, 0.5)), po = out(lin(t, tout + k * 0.03, 0.32));
        const b = (1 - pin) * blur + po * 14, y = (1 - pin) * rise - po * outRise, s = 1 + (1 - pin) * (scale0 - 1);
        w.style.opacity = f4(pin * (1 - po));
        w.style.filter = b > 0.05 ? `blur(${f2(b)}px)` : 'none';
        w.style.transform = `translateY(${f2(y)}px) scale(${f4(s)})`;
      });
    };
  }
  const K = [kin('kA', 0.15, 2.2, { stagger: 0.11 }), kin('kB1', 2.85, 4.75), kin('kB2', 5.3, 7.6), kin('kB3', 8.3, 9.4),
    kin('kC1', 9.75, 10.5, { stagger: 0.06 }), kin('kC2', 10.62, 11.2, { stagger: 0.1, scale0: 1.08 }), kin('kD1', 11.95, 14.15)];

  /* the phone and its app frames (recorded from the real app on a virtual clock) */
  const phone = $('#phone'), app = $('#app');
  const REMAP = {
    intake: [[2.4, 2.65, 0.0, 0.25], [2.65, 4.49, 0.25, 2.55], [4.49, 5.26, 2.55, 3.7], [5.26, 6.41, 3.7, 4.85], [6.41, 7.62, 4.85, 6.55], [7.62, 8.35, 6.55, 7.65], [8.35, 10.0, 7.65, 9.3]],
    proposal: [[11.2, 11.95, -0.2, 0.55], [11.95, 14.8, 1.17, 4.02]],
  };
  const COUNT = { intake: 288, proposal: 126 };
  function appFrame(name, t) {
    const m = REMAP[name]; let s = m[0];
    for (const seg of m) if (t >= seg[0]) s = seg;
    const tau = mix(s[2], s[3], Math.min(1, (t - s[0]) / (s[1] - s[0])));
    const i = Math.max(1, Math.min(COUNT[name], Math.round(tau * 30) + 1));
    return `/lv/appframes/${name}/${String(i).padStart(4, '0')}.jpg`;
  }
  /* markers inside the screen, for sparkles anchored to app buttons */
  const screen = phone.querySelector('.screen');
  const marker = (x, y) => { const m = document.createElement('i'); m.style.cssText = `position:absolute;left:${x}px;top:${59 + y}px;width:1px;height:1px`; screen.appendChild(m); return m; };
  const mSend = marker(352, 284), mReady = marker(330, 302), mAccept = marker(300, 662);
  /* camera on the phone: scale and the phone point (fy, 0..884) held at the frame's centre line */
  const FOCUS = {
    intake: [[2.4, 1.08, 442], [3.0, 1.08, 442], [3.55, 1.34, 300], [4.5, 1.34, 300], [5.15, 1.08, 442], [5.55, 1.17, 400], [7.75, 1.17, 400], [8.3, 1.34, 330], [9.6, 1.36, 330]],
    proposal: [[11.2, 1.1, 442], [12.25, 1.1, 442], [12.75, 1.34, 360], [13.25, 1.34, 360], [13.65, 1.3, 640], [14.6, 1.3, 640]],
  };
  function focus(name, t) {
    const k = FOCUS[name]; if (t <= k[0][0]) return [k[0][1], k[0][2]];
    for (let i = 1; i < k.length; i++) if (t < k[i][0]) { const p = inout((t - k[i - 1][0]) / (k[i][0] - k[i - 1][0])); return [mix(k[i - 1][1], k[i][1], p), mix(k[i - 1][2], k[i][2], p)]; }
    const z = k[k.length - 1]; return [z[1], z[2]];
  }
  function phonePose(t) {
    if (t >= 2.3 && t < 9.95) {
      const e = ease(lin(t, 2.32, 0.85)), x = whip(lin(t, 9.45, 0.4)), [s, fy] = focus('intake', t);
      return { x: 1300 - x * 1600, y: 540 + (442 - fy) * s + (1 - e) * 900, s, rx: mix(42, 7, e) - 2.5 * lin(t, 3.2, 6), ry: mix(-26, -12, e) + 5 * lin(t, 3.2, 6) + x * 24, name: 'intake' };
    }
    if (t >= 11.2 && t < 14.8) {
      const e = ease(lin(t, 11.24, 0.8)), x = whip(lin(t, 14.25, 0.4)), [s0, fy] = focus('proposal', t);
      const s = s0 * (1 - Math.sin(Math.PI * lin(t, 13.83, 0.22)) * 0.012);
      return { x: 660 + (1 - e) * 1400, y: 540 + (442 - fy) * s + x * 1300, s, rx: mix(10, 6, e) - 2 * lin(t, 12, 2.6) + x * 30, ry: mix(34, 13, e) - 4 * lin(t, 12, 2.6), name: 'proposal' };
    }
    return null;
  }

  /* sparkles */
  const STAR = '<svg viewBox="0 0 40 40" width="40" height="40"><path d="M20 0C21.6 12.4 27.6 18.4 40 20 27.6 21.6 21.6 27.6 20 40 18.4 27.6 12.4 21.6 0 20 12.4 18.4 18.4 12.4 20 0Z" fill="#fbf6ff"/></svg>';
  $('#sparks').innerHTML = Array.from({ length: 18 }, () => `<div class="spark">${STAR}</div>`).join('');
  const sparks = [...document.querySelectorAll('.spark')];
  const at = el => { const r = el.getBoundingClientRect(); return [r.left, r.top]; };
  const BURSTS = [
    [1.42, () => { const r = kins.kA[3].getBoundingClientRect(); return [r.right - 4, r.top + 26]; }, [[6, 0, 1.1, 0], [44, -36, 0.6, 0.08], [-8, -60, 0.45, 0.15]]],
    [4.41, () => at(mSend), [[18, -34, 0.9, 0], [44, 8, 0.55, 0.05], [10, 40, 0.65, 0.09], [-30, -52, 0.4, 0.13]]],
    [8.42, () => at(mReady), [[0, 0, 0.8, 0], [36, -24, 0.5, 0.07], [-20, -38, 0.4, 0.13]]],
    [13.86, () => at(mAccept), [[40, -40, 0.95, 0], [86, 2, 0.6, 0.05], [30, 44, 0.7, 0.09], [-150, -30, 0.5, 0.12], [-110, 40, 0.45, 0.16]]],
    [18.0, () => { const r = $('#end-h .hd').getBoundingClientRect(); return [r.right - 6, r.top + 20]; }, [[0, 0, 1.0, 0], [40, -34, 0.55, 0.08], [-12, -56, 0.42, 0.14]]],
  ];

  /* trust row and end card */
  const trust = [...document.querySelectorAll('#trust .t')];
  function trustRow(t) {
    const show = t > 14.3 && t < 17.1;
    $('#trust').style.visibility = show ? 'visible' : 'hidden';
    if (!show) return;
    const o = 1 - ease(lin(t, 16.55, 0.35));
    trust.forEach((el, k) => {
      const p = ease(lin(t, 14.58 + k * 0.32, 0.55));
      const ic = el.querySelector('svg'), tx = el.querySelector('p');
      ic.style.opacity = f4(p * o); ic.style.transform = `translateY(${f2((1 - p) * 30)}px) scale(${f4(0.82 + 0.18 * p)})`;
      const q = ease(lin(t, 14.66 + k * 0.32, 0.55));
      tx.style.opacity = f4(q * o); tx.style.filter = q < 1 ? `blur(${f2((1 - q) * 12)}px)` : 'none'; tx.style.transform = `translateY(${f2((1 - q) * 24 - (1 - o) * 30)}px)`;
    });
  }
  const endWords = [...document.querySelectorAll('#end-h')];
  function endCard(t) {
    const show = t > 16.7;
    $('#end').style.visibility = show ? 'visible' : 'hidden';
    if (!show) return;
    const r = (el, p, y, s0) => { el.style.opacity = f4(p); el.style.transform = `translateY(${f2((1 - p) * y)}px)` + (s0 ? ` scale(${f4(s0 + (1 - s0) * p)})` : ''); el.style.filter = p < 1 ? `blur(${f2((1 - p) * 10)}px)` : 'none'; };
    r($('#lock img'), ease(lin(t, 16.85, 0.7)), 0, 0.85);
    r($('#lock span'), ease(lin(t, 16.98, 0.6)), 18);
    r($('#end-h'), ease(lin(t, 17.35, 0.6)), 26);
    r($('#end-cta'), ease(lin(t, 17.8, 0.55)), 16);
    r($('#end-area'), ease(lin(t, 18.15, 0.55)), 10);
  }

  window.renderAt = async t => {
    violet(t);
    K.forEach(k => k(t));
    const pose = phonePose(t);
    let wait = null;
    if (pose) {
      phone.style.visibility = 'visible';
      phone.style.transform = `translate(${f2(pose.x - 212.5)}px, ${f2(pose.y - 442)}px) perspective(2200px) rotateY(${f2(pose.ry)}deg) rotateX(${f2(pose.rx)}deg) scale(${f4(pose.s)})`;
      const src = appFrame(pose.name, t);
      if (app.getAttribute('src') !== src) { app.src = src; wait = app.decode().catch(() => {}); }
      const g = phone.querySelector('.glare'); const gp = lin(t, pose.name === 'intake' ? 2.5 : 11.4, 1.1);
      g.style.opacity = gp > 0 && gp < 1 ? f4(Math.sin(Math.PI * gp) * 0.9) : 0;
      g.style.backgroundPosition = '0 0';
      g.style.background = `linear-gradient(115deg, rgba(255,255,255,0) ${f2(gp * 120 - 30)}%, rgba(255,255,255,0.12) ${f2(gp * 120 - 20)}%, rgba(255,255,255,0) ${f2(gp * 120 - 10)}%)`;
    } else phone.style.visibility = 'hidden';
    trustRow(t);
    endCard(t);
    $('#note').style.opacity = f4(ease(lin(t, 11.6, 0.5)) * (1 - ease(lin(t, 14.2, 0.3))));
    if (wait) await wait;
    let used = 0;
    for (const [t0, anchor, list] of BURSTS) for (const [dx, dy, size, delay] of list) {
      const p = lin(t, t0 + delay, 0.62);
      if (p <= 0 || p >= 1 || used >= sparks.length) continue;
      const [ax, ay] = anchor(), sp = sparks[used++], k = Math.sin(Math.PI * p);
      sp.style.opacity = f4(k);
      sp.style.transform = `translate(${f2(ax + dx)}px, ${f2(ay + dy)}px) rotate(${f2(70 * p)}deg) scale(${f4(size * (0.2 + 0.8 * k))})`;
    }
    for (let k = used; k < sparks.length; k++) sparks[k].style.opacity = 0;
    $('#black').style.opacity = f4(lin(t, 20.4, 0.6));
    return true;
  };
  window.filmReady = (async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => {}))); return true; })();
})();
