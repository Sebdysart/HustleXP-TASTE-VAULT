"""Film the real round P hero demo on a virtual clock.
Every timer, rAF and Web Animation follows the clock, and the hero clip is seeked per frame, so each frame is exact.
usage: demo_cap.py probe | shots T1,T2,... | render OUT.mp4 [HOLD_S]"""
import sys, subprocess, time
from playwright.sync_api import sync_playwright
from lib import setup, BASE

FPS = 30
MODE = sys.argv[1]
import os
DEBUG = os.environ.get('DBG')
HOOK = r"""(() => {
  const orig = Element.prototype.animate;
  Element.prototype.animate = function (k, o) {
    const a = orig.call(this, k, o);
    try { a.__rate = 1; a.playbackRate = 0; a.__last = performance.now(); } catch (e) {}
    return a;
  };
  HTMLMediaElement.prototype.play = function () { this.__want = true; return Promise.resolve(); };
})();"""
PREP = r"""() => {
  const css = document.createElement('style');
  css.textContent = `.fine .offer{display:none!important} [data-play]{visibility:hidden!important} *{cursor:none!important; caret-color: transparent !important}`;
  document.head.appendChild(css);
  const fo = document.createElement('div');
  fo.id = 'fo';
  fo.style.cssText = 'position:fixed;inset:0;pointer-events:none;z-index:2147483647';
  const CAP = [
    ['Tell us what needs doing', 'Describe it the way you’d text a neighbor.'],
    ['Approve the quote', 'A local business sends its quote. You choose.'],
    ['Follow it to done', 'See the appointment, progress and proof photos, then confirm the work is complete.']];
  fo.innerHTML = `<div id="fo-scrim" style="position:absolute;left:0;top:0;bottom:0;width:780px;background:linear-gradient(90deg,#07060B 0,#07060B 640px,rgba(7,6,11,0) 750px);opacity:0"></div>
    <div id="fo-caps" style="position:absolute;left:104px;top:0;bottom:0;width:640px">${CAP.map(([h, p], k) => `<div class="fo-cap" style="position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);opacity:0"><p style="font-family:Manrope,system-ui,sans-serif;font-weight:600;font-size:22px;color:#B69CFF;margin:0 0 18px">${k + 1} of 3</p><h2 style="font-family:Geist,Manrope,system-ui,sans-serif;font-weight:560;font-size:56px;letter-spacing:-1.8px;line-height:1.08;color:#F5F4F2;margin:0">${h}</h2><p style="font-family:Manrope,system-ui,sans-serif;font-weight:500;font-size:25px;line-height:1.5;color:rgb(209,204,213);margin:22px 0 0;max-width:520px">${p}</p></div>`).join('')}</div>
    <div id="fo-fade" style="position:absolute;inset:0;background:#07060B;opacity:0"></div>`;
  document.documentElement.appendChild(fo);
  document.body.style.transformOrigin = '0 0';
  const bz = (a, b, u) => 3 * (1 - u) * (1 - u) * u * a + 3 * (1 - u) * u * u * b + u * u * u;
  const ease = x => { if (x <= 0) return 0; if (x >= 1) return 1; let lo = 0, hi = 1; for (let k = 0; k < 30; k++) { const m = (lo + hi) / 2; if (bz(0.2, 0, m) < x) lo = m; else hi = m; } return bz(0, 1, (lo + hi) / 2); };
  const seg = (t, a, d) => ease(Math.max(0, Math.min(1, (t - a) / d)));
  const IDX = { chat: 0, quote: 1, sched: 2, done: 2 };
  const fadeIns = ['.nav', '.hero .lead', '.hero .ask', '.hero .examples', '.hero .fine', '#demo'].map(s => document.querySelector(s)).concat([...document.querySelectorAll('main > *:not(.hero), footer')]);
  const caps = [...fo.querySelectorAll('.fo-cap')];
  const h1 = document.querySelector('#hero-h');
  const leftCol = ['.hero .lead', '.hero .ask', '.hero .examples', '.hero .fine'].map(s => document.querySelector(s));
  const cam = { start: 1.7, dur: 1.3, s: 0.5, tx: -572, ty: -215.5 };
  let cur = -1, since = 0, prev = -1, prevAt = 0;
  window.__film = {
    /* advance every running Web Animation to the virtual clock */
    advance() {
      const now = performance.now();
      for (const a of document.getAnimations()) {
        const ps = a.playState;
        if (ps === 'paused') { a.__last = now; continue; }
        if (ps === 'idle' || ps === 'finished') continue;
        if (a.__last === undefined) { a.__rate = a.playbackRate || 1; a.playbackRate = 0; a.currentTime = 0; a.__last = now - 8; }
        if (a.playbackRate !== 0) { a.__rate = a.playbackRate; a.playbackRate = 0; }
        const ct = (a.currentTime || 0) + (now - a.__last) * a.__rate;
        a.__last = now;
        const end = a.effect ? a.effect.getComputedTiming().endTime : Infinity;
        if (Number.isFinite(end) && ct >= end) { a.playbackRate = a.__rate; a.currentTime = end; }
        else a.currentTime = ct;
      }
      document.querySelectorAll('video').forEach(v => { if (!v.paused) v.pause(); });
    },
    /* the camera, the scrim, the step captions and the hero's fade-in, for scene time tau (s) */
    overlay(tau, endAt) {
      const o = seg(tau, 0.15, 0.6);
      const g = seg(tau, cam.start, cam.dur);
      fadeIns.forEach(e => { if (e) e.style.opacity = o.toFixed(3); });
      leftCol.forEach(e => { if (e) e.style.opacity = (o * (1 - g)).toFixed(3); });
      h1.style.opacity = (1 - g).toFixed(3);
      document.body.style.transform = g > 0 ? `translate(${(cam.tx * g).toFixed(2)}px, ${(cam.ty * g).toFixed(2)}px) scale(${(1 + cam.s * g).toFixed(4)})` : '';
      fo.querySelector('#fo-scrim').style.opacity = g.toFixed(3);
      const st = window.hxDemo ? hxDemo.state() : 'chat';
      const want = IDX[st] ?? 0;
      if (want !== cur) { prev = cur; prevAt = tau; cur = want; since = Math.max(tau, cam.start + cam.dur * 0.6); }
      caps.forEach((c, k) => {
        let op = 0, y = 0;
        if (k === cur) { const p = seg(tau, since + (prev >= 0 ? 0.12 : 0), 0.5); op = p; y = (1 - p) * 18; }
        else if (k === prev) { const p = seg(tau, prevAt, 0.22); op = 1 - p; y = -10 * p; }
        if (k === prev && prevAt < cam.start + cam.dur * 0.6) op = 0;
        c.style.opacity = op.toFixed(3); c.style.transform = `translateY(calc(-50% + ${y.toFixed(2)}px))`;
      });
      fo.querySelector('#fo-fade').style.opacity = endAt ? seg(tau, endAt, 0.45).toFixed(3) : 0;
      return st;
    },
    async seek(tau) {
      const vs = [...document.querySelectorAll('video')].filter(v => v.readyState >= 1 && v.duration);
      await Promise.all(vs.map(v => new Promise(r => {
        const x = (tau % v.duration);
        if (Math.abs(v.currentTime - x) < 0.001) return r();
        v.addEventListener('seeked', r, { once: true }); v.currentTime = x;
      })));
      await new Promise(r => { const c = new MessageChannel(); c.port1.onmessage = () => r(); c.port2.postMessage(0); });
    }
  };
}"""


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = b.new_context(viewport={'width': 1920, 'height': 1080}, device_scale_factor=1)
        setup(ctx)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: print('pageerror', e))
        pg.clock.install()
        pg.add_init_script(HOOK)
        if DEBUG: print('step', 'pg.goto(BASE', flush=True)
        pg.goto(BASE + '/11-Source/round-p/prod/index.html')
        if DEBUG: print('step', 'pg.wait_for_timeout(1500)', flush=True)
        pg.wait_for_timeout(1500)
        if DEBUG: print('step', "pg.evaluate('document.fon", flush=True)
        pg.evaluate('document.fonts.ready')
        if DEBUG: print('step', 'pg.wait_for_function(', flush=True)
        pg.wait_for_function("() => [...document.querySelectorAll('.stage video')].every(v => v.readyState >= 2)", timeout=20000)
        pg.mouse.move(5, 1075)
        if DEBUG: print('step', 'pg.clock.pause_at(', flush=True)
        pg.clock.pause_at(int(time.time() * 1000) + 3_600_000)   # stop the clock (an hour ahead, so it's after "now")
        if DEBUG: print('step', 'pg.evaluate(PREP)', flush=True)
        pg.evaluate(PREP)
        pg.evaluate("() => { hxDemo.play('gutters', { first: true }); }")
        if DEBUG: print('step', "st = pg.evaluate('() => _", flush=True)
        st = pg.evaluate('() => __film.overlay(0, 0)')
        pg.evaluate('() => __film.advance()')

        shots = set(); out = None; total = None; enc = None
        if MODE == 'shots':
            shots = {round(float(x) * FPS) for x in sys.argv[2].split(',')}
            total = float(sys.argv[3]) if len(sys.argv) > 3 else None
        if MODE == 'render':
            out = sys.argv[2]; total = float(sys.argv[3])
            tmp = out[:-4] + '.part.mp4'
            enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                    '-vf', 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p',
                                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS),
                                    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
                                    '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
        last_ms = 0; i = 0; done_at = None; last_st = st; t0 = time.time()
        end_at = total - 0.45 if total else None
        limit = max(shots) + 1 if shots else (round(total * FPS) if total else 60 * FPS)
        while i < limit:
            tau = i / FPS
            target = round(i * 1000 / FPS)
            d = target - last_ms
            if d > 0:
                h = d // 2
                pg.clock.run_for(h); pg.evaluate('() => __film.advance()')
                pg.clock.run_for(d - h); pg.evaluate('() => __film.advance()')
                last_ms = target
            st = pg.evaluate('([t, e]) => __film.overlay(t, e)', [tau, end_at or 0])
            if st != last_st:
                print(f'{tau:6.2f}s state {st}'); last_st = st
            if done_at is None and pg.evaluate("() => hxDemo.mode() === 'replay'"):
                done_at = tau; print(f'{tau:6.2f}s demo done')
                if end_at is None: end_at = done_at + 1.3
            if MODE != 'probe':
                if DEBUG: print('seek', i, flush=True)
                pg.evaluate('(t) => __film.seek(t)', tau)
                if DEBUG: print('seeked', i, flush=True)
            if i in shots:
                pg.screenshot(path=f'look/d-{tau:.2f}.jpg', type='jpeg', quality=88)
            if enc:
                enc.stdin.write(pg.screenshot(type='jpeg', quality=92))
                if i % 60 == 0: print(f'frame {i} ({time.time() - t0:.0f}s)', flush=True)
            i += 1
            if not total and end_at is not None and tau >= end_at + 0.45 - 1e-6:
                break
        print(f'frames {i}  duration {i / FPS:.3f}s')
        if enc:
            enc.stdin.close(); rc = enc.wait()
            if rc == 0:
                import os; os.replace(tmp, out); print('wrote', out)
            else: print('ffmpeg failed', rc)
        b.close()


main()
