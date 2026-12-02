"""Test shot for the launch film: the real hero input and quote card from the round P page, staged as hero objects.
Virtual clock (timers, rAF, Web Animations), camera on <body>, 3D tilt on the objects, motion blur from sub-frames,
2x supersampling. usage: proof_cap.py render OUT.mp4 | shots T1,T2,..."""
import sys, os, subprocess, time, io
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
from lib import setup, BASE

FPS, DUR = 30, 5.6
PREROLL_MS = 6130          # demo time at tau = 0, so the quote stage starts at tau ~ 2.75 s
SHUTTER = 0.5 / FPS        # 180 degree shutter
GRAIN = np.random.default_rng(3)   # fine luma grain against banding in the gradients
src = open('demo_cap.py').read()
HOOK = src.split('HOOK = r"""')[1].split('"""')[0]
IO_STUB = r"""(() => {
  window.IntersectionObserver = class { constructor(cb) { this.cb = cb; } observe(t) { const cb = this.cb; queueMicrotask(() => cb([{ target: t, isIntersecting: true, intersectionRatio: 1, boundingClientRect: t.getBoundingClientRect() }], this)); } unobserve() {} disconnect() {} takeRecords() { return []; } };
})();"""
ADVANCE = r"""() => {
  window.__advance = () => {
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
      if (Number.isFinite(end) && ct >= end) { a.playbackRate = a.__rate; a.currentTime = end; } else a.currentTime = ct;
    }
    document.querySelectorAll('video').forEach(v => { if (!v.paused) v.pause(); });
  };
}"""
STAGE = open('proof_stage.js').read()


def blur_k(tau):
    if 0.95 <= tau < 1.45: return 6
    if 2.6 <= tau < 2.95: return 24
    if 2.5 <= tau < 3.15: return 10
    if 3.15 <= tau < 3.45: return 5
    return 1


def main():
    mode = sys.argv[1]
    shots = {round(float(x) * FPS) for x in sys.argv[2].split(',')} if mode == 'shots' else set()
    n = round(DUR * FPS) if mode == 'render' else max(shots) + 1
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={'width': 1920, 'height': 1080}, device_scale_factor=2)
        setup(ctx)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: print('pageerror', e))
        pg.on('console', lambda m: print('console', m.text) if m.type == 'error' else None)
        pg.clock.install()
        pg.add_init_script(IO_STUB); pg.add_init_script(HOOK)
        pg.goto(BASE + '/11-Source/round-p/prod/index.html')
        pg.wait_for_timeout(1500); pg.evaluate('document.fonts.ready')
        pg.mouse.move(2, 1078)
        pg.clock.pause_at(int(time.time() * 1000) + 3_600_000)
        pg.evaluate(ADVANCE)
        pg.evaluate("() => { hxDemo.play('gutters', { first: true }); }")
        last = 0
        def go(ms):
            nonlocal last
            while last < ms:
                d = min(17, ms - last)
                pg.clock.run_for(d); pg.evaluate('() => __advance()'); last += d
        go(PREROLL_MS)                                   # run the real demo up to just before the quote stage
        pg.evaluate(STAGE)
        enc = None
        if mode == 'render':
            out = sys.argv[2]; tmp = out[:-4] + '.part.mp4'
            enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-framerate', str(FPS), '-i', '-',
                                    '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16',
                                    '-pix_fmt', 'yuv420p', '-r', str(FPS), '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                                    '-color_range', 'tv', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
        t0 = time.time()
        for i in range(n):
            tau = i / FPS
            K = blur_k(tau) if enc else 1
            acc = None
            for k in range(K):
                sub = tau + SHUTTER * k / K
                go(PREROLL_MS + round(sub * 1000))
                pg.evaluate('(t) => __stage(t)', sub)
                if enc is None and i not in shots: continue
                img = Image.open(io.BytesIO(pg.screenshot(type='jpeg', quality=95))).convert('RGB')
                a = np.asarray(img, dtype=np.float32)
                acc = a if acc is None else acc + a
            if acc is None: continue
            frame = Image.fromarray(np.clip(acc / K + GRAIN.standard_normal(acc.shape[:2])[..., None] * 1.1 + 0.5, 0, 255).astype(np.uint8)).resize((1920, 1080), Image.LANCZOS)
            if i in shots: frame.save(f'look/p-{tau:.2f}.jpg', quality=90)
            if enc: enc.stdin.write(frame.tobytes())
            if enc and i % 30 == 0: print(f'frame {i} ({time.time() - t0:.0f}s)', flush=True)
        if enc:
            enc.stdin.close()
            if enc.wait() == 0: os.replace(tmp, out); print('wrote', out)
        b.close()


main()
