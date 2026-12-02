() => {
  const $ = s => document.querySelector(s);
  const panel = $('[data-panel]'), pill = $('.ask-pill'), input = $('#hx-ask'), btn = $('.ask-pill .btn-primary');
  /* isolate the two objects: hide every sibling along both ancestor paths */
  const keep = new Set();
  for (const el of [panel, pill]) { let e = el; while (e) { keep.add(e); e = e.parentElement; } }
  for (const a of keep) { if (a === panel || a === pill || a === document.documentElement) continue; for (const c of a.children) if (!keep.has(c)) c.style.visibility = 'hidden'; }
  const css = document.createElement('style');
  css.textContent = `html, body { background: transparent !important; } *{ cursor: none !important; caret-color: transparent !important; }
    .hero::before, .hero::after, main::before, main::after { display: none !important; }
    #fx-bg, #fx-front { position: fixed; inset: 0; pointer-events: none; }
    #fx-bg { z-index: -1; overflow: hidden; } #fx-front { z-index: 2147483647; overflow: hidden; }
    #fx-violet { position: absolute; inset: 0; background: radial-gradient(125% 110% at 50% 22%, #8048ff 0%, #5c22ee 42%, #3f12c8 76%, #2c0b93 100%); }
    #fx-violet i { position: absolute; border-radius: 50%; background: rgba(255,255,255,0.05); }
    #fx-dark { position: absolute; inset: 0; background: radial-gradient(110% 95% at 50% 30%, #4a1bd6 0%, #2f0fa3 45%, #1a0866 80%, #12054a 100%); opacity: 0; }
    #fx-dark i { position: absolute; border-radius: 50%; background: rgba(255,255,255,0.035); }
    #fx-words { position: absolute; left: 0; right: 0; top: 50%; transform: translateY(-58%); text-align: center; font-family: Geist, Manrope, system-ui, sans-serif; font-weight: 560; font-size: 108px; letter-spacing: -4px; line-height: 1; color: #fff; white-space: nowrap; }
    #fx-words span { display: inline-block; margin: 0 14px; will-change: transform, filter, opacity; }
    .fx-spark { position: absolute; left: 0; top: 0; width: 40px; height: 40px; margin: -20px 0 0 -20px; opacity: 0; }
    #fx-note { position: absolute; left: 64px; bottom: 44px; font: 500 22px/1.4 Manrope, system-ui, sans-serif; color: rgba(209,204,213,0.85); opacity: 0; }
    #fx-sweep { position: absolute; inset: 0; z-index: 60; pointer-events: none; overflow: hidden; border-radius: inherit; }
    #fx-sweep i { position: absolute; top: -20%; bottom: -20%; width: 70%; left: 0; background: linear-gradient(100deg, rgba(255,255,255,0) 0%, rgba(255,255,255,0.07) 38%, rgba(255,255,255,0.2) 50%, rgba(255,255,255,0.07) 62%, rgba(255,255,255,0) 100%); }`;
  document.head.appendChild(css);
  const bg = document.createElement('div'); bg.id = 'fx-bg';
  const RINGS = [[-18, 108, 1500], [-18, 108, 1150], [-18, 108, 820], [118, -14, 1300], [118, -14, 940], [118, -14, 600]];
  bg.innerHTML = `<div id="fx-violet">${RINGS.map(([x, y, d]) => `<i style="left:${x}%;top:${y}%;width:${d}px;height:${d}px;margin:${-d / 2}px 0 0 ${-d / 2}px"></i>`).join('')}</div><div id="fx-dark">${RINGS.map(([x, y, d]) => `<i style="left:${x}%;top:${y}%;width:${d}px;height:${d}px;margin:${-d / 2}px 0 0 ${-d / 2}px"></i>`).join('')}</div>`;
  document.documentElement.appendChild(bg);
  const front = document.createElement('div'); front.id = 'fx-front';
  const STAR = '<svg viewBox="0 0 40 40" width="40" height="40"><path d="M20 0C21.6 12.4 27.6 18.4 40 20 27.6 21.6 21.6 27.6 20 40 18.4 27.6 12.4 21.6 0 20 12.4 18.4 18.4 12.4 20 0Z" fill="#fbf6ff"/></svg>';
  front.innerHTML = `<div id="fx-words">${'Describe what needs doing.'.split(' ').map(w => `<span>${w}</span>`).join('')}</div>${Array.from({ length: 16 }, () => `<div class="fx-spark">${STAR}</div>`).join('')}<p id="fx-note">Businesses and prices are illustrative.</p>`;
  document.documentElement.appendChild(front);
  const sweep = document.createElement('div'); sweep.id = 'fx-sweep'; sweep.innerHTML = '<i></i>'; panel.appendChild(sweep);
  document.body.style.transformOrigin = '0 0';
  input.value = ''; input.placeholder = 'What needs doing?';

  /* curves */
  const cb = (x1, y1, x2, y2) => { const B = (a, b, u) => 3 * (1 - u) * (1 - u) * u * a + 3 * (1 - u) * u * u * b + u * u * u;
    return x => { if (x <= 0) return 0; if (x >= 1) return 1; let lo = 0, hi = 1; for (let k = 0; k < 28; k++) { const m = (lo + hi) / 2; if (B(x1, x2, m) < x) lo = m; else hi = m; } return B(y1, y2, (lo + hi) / 2); }; };
  const ease = cb(0.2, 0, 0, 1), whip = cb(0.7, 0, 0.18, 1), inout = cb(0.45, 0, 0.55, 1);
  const lin = (t, a, d) => Math.max(0, Math.min(1, (t - a) / d));
  const mix = (a, b, p) => a + (b - a) * p;
  /* camera: the pill shot, a whip, the card shot */
  const P = { s: 2.4, x: 548, y: 491, sx: 960, sy: 566 }, C = { s: 1.72, x: 1088, y: 579, sx: 960, sy: 542 };
  const shot = (o, s) => ({ s, tx: o.sx - o.x * s, ty: o.sy - o.y * s });
  const words = [...front.querySelectorAll('#fx-words span')], sparks = [...front.querySelectorAll('.fx-spark')];
  const BURSTS = [];   /* [t0, anchor fn, [[dx, dy, size, delay], ...]] */
  const rectC = el => { const r = el.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2, r]; };
  BURSTS.push([0.6, () => { const r = words[words.length - 1].getBoundingClientRect(); return [r.right + 6, r.top + 18]; }, [[0, 0, 1.0, 0], [34, -30, 0.55, 0.08], [-14, -46, 0.4, 0.15]]]);
  BURSTS.push([2.47, () => { const [x, y, r] = rectC(btn); return [r.right - 10, y]; }, [[30, -50, 0.9, 0], [64, 6, 0.6, 0.05], [22, 52, 0.75, 0.09], [-40, -64, 0.45, 0.12], [90, -36, 0.4, 0.16]]]);
  BURSTS.push([4.66, () => { const b = panel.querySelector('[data-qb] .q-btn'); const [x, y, r] = rectC(b); return [r.right - 30, r.top]; }, [[0, -16, 0.85, 0], [44, 10, 0.5, 0.06], [-150, -6, 0.55, 0.1], [26, -58, 0.4, 0.15]]]);
  let amountDone = false;

  window.__stage = t => {
    /* background: violet field, then the dark canvas from the whip on */
    const vd = lin(t, 2.62, 0.36);
    $('#fx-dark').style.opacity = inout(vd).toFixed(3);
    [...document.querySelectorAll('#fx-bg i')].forEach((r, k) => { r.style.transform = `scale(${(1 + 0.05 * t / 6 + 0.006 * k * t / 6).toFixed(4)})`; });
    /* kinetic type */
    words.forEach((w, k) => {
      const pin = ease(lin(t, 0.06 + k * 0.09, 0.46)), pout = ease(lin(t, 0.92 + k * 0.035, 0.3));
      const blur = (1 - pin) * 16 + pout * 12, y = (1 - pin) * 26 - pout * 54, s = 1 + (1 - pin) * 0.05;
      w.style.opacity = (pin * (1 - pout)).toFixed(3);
      w.style.filter = blur > 0.05 ? `blur(${blur.toFixed(2)}px)` : 'none';
      w.style.transform = `translateY(${y.toFixed(2)}px) scale(${s.toFixed(4)})`;
    });
    /* the input pill: rises in, types, the button is pressed */
    const pp = ease(lin(t, 1.04, 0.46));
    pill.style.opacity = t < 3.2 ? pp.toFixed(3) : 0;
    pill.style.transform = `perspective(1400px) translateY(${((1 - pp) * 110).toFixed(2)}px) rotateX(${((1 - pp) * 38).toFixed(2)}deg) rotateY(${mix(0, -5, lin(t, 1.3, 1.3)).toFixed(3)}deg)`;
    const text = 'Clean my gutters', nch = Math.max(0, Math.min(text.length, Math.floor((t - 1.42) / 0.046) + 1));
    input.value = t < 1.42 ? '' : text.slice(0, nch);
    const press = lin(t, 2.42, 0.14);
    btn.style.transform = `scale(${(1 - 0.05 * Math.sin(Math.PI * press)).toFixed(4)})`;
    /* camera */
    const a = shot(P, P.s * (1 + 0.025 * Math.min(t, 2.55) / 2.55)), c = shot(C, mix(C.s, C.s * 1.06, inout(lin(t, 3.0, 3.0))));
    const w = whip(lin(t, 2.55, 0.5));
    const s = mix(a.s, c.s, w), tx = mix(a.tx, c.tx, w), ty = mix(a.ty, c.ty, w);
    document.body.style.transform = `translate(${tx.toFixed(2)}px, ${ty.toFixed(2)}px) scale(${s.toFixed(4)})`;
    /* the quote card: arrives tilted, settles, drifts */
    panel.style.opacity = t < 2.6 ? 0 : 1;
    const arr = ease(lin(t, 2.7, 0.75)), dr = lin(t, 3.45, 2.55);
    const ry = mix(-26, -8, arr) + mix(0, 5, dr), rx = mix(12, 4, arr) - mix(0, 2.5, dr);
    panel.style.transformOrigin = '50% 50%';
    panel.style.transform = `perspective(1800px) rotateY(${ry.toFixed(3)}deg) rotateX(${rx.toFixed(3)}deg)`;
    /* the price counts up as the quote lands */
    const am = panel.querySelector('[data-qb] .q-amount');
    if (am && t >= 2.6 && t < 3.5) am.textContent = '$' + (193.5 * cb(0.1, 0.6, 0.2, 1)(lin(t, 2.7, 0.8))).toFixed(2);
    else if (am && t >= 3.5 && !amountDone) { am.textContent = '$193.50'; amountDone = true; }
    /* light sweep across the card */
    const sw = inout(lin(t, 3.75, 0.75));
    sweep.firstChild.style.transform = `translateX(${mix(-110, 180, sw).toFixed(2)}%)`;
    sweep.style.opacity = t > 3.7 && t < 4.55 ? 1 : 0;
    $('#fx-note').style.opacity = (ease(lin(t, 3.0, 0.5))).toFixed(3);
    /* sparkles */
    let used = 0;
    for (const [t0, anchor, list] of BURSTS) {
      for (const [dx, dy, size, delay] of list) {
        const p = lin(t, t0 + delay, 0.62);
        if (p <= 0 || p >= 1 || used >= sparks.length) continue;
        const [ax, ay] = anchor(), sp = sparks[used++], k = Math.sin(Math.PI * p);
        sp.style.opacity = k.toFixed(3);
        sp.style.transform = `translate(${(ax + dx).toFixed(1)}px, ${(ay + dy).toFixed(1)}px) rotate(${(70 * p).toFixed(2)}deg) scale(${(size * (0.2 + 0.8 * k)).toFixed(3)})`;
      }
    }
    for (let k = used; k < sparks.length; k++) sparks[k].style.opacity = 0;
    return true;
  };
}
