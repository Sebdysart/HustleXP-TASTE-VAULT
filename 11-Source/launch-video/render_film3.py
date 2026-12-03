"""Render film3.html: 2x supersampled frames (1x for motion-blurred whip frames), sub-frame motion blur in the whip windows,
fine grain; one file per segment.  usage: render_film3.py NAME START END [query]"""
import sys, os, io, subprocess, time
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
from lib import setup, BASE
FPS = int(os.environ.get('FPS', '30')); SHUTTER = 0.5 / FPS   # v7 renders at 60
name, t0s, t1s = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); q = sys.argv[4] if len(sys.argv) > 4 else ''
from warp import film as _film
# motion-blur windows: the whips that remain (A→B, Z→C, C→D, N→E), in internal time, mapped to the v6 film clock
WIN = [(_film(a), _film(b)) for a, b in [(2.2, 2.66), (12.48, 12.95), (14.2, 14.8), (21.18, 21.65)]]
def K(t): return (24 if FPS == 30 else 12) if any(a <= t < b for a, b in WIN) else 1
rng = np.random.default_rng(int(t0s * 1000))
os.makedirs('scenes', exist_ok=True)
out = f'scenes/{name}.mp4'; tmp = f'scenes/{name}.part.mp4'
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-framerate', str(FPS), '-i', '-',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p',
    '-r', str(FPS), '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
ARGS = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']
with sync_playwright() as p:
    b = p.chromium.launch(args=ARGS)
    pages = {}
    for dpr in (2, 1):
        ctx = b.new_context(viewport={'width': 1920, 'height': 1080}, device_scale_factor=dpr); setup(ctx)
        pg = ctx.new_page(); pg.on('pageerror', lambda e: print('pageerror', e))
        pg.goto(BASE + '/lv/film3.html' + q); pg.wait_for_function('window.filmReady'); pg.evaluate('filmReady'); pages[dpr] = pg
    i0, i1 = round(t0s * FPS), round(t1s * FPS); t_start = time.time()
    for i in range(i0, i1):
        t = i / FPS; k = K(t); acc = None; pg = pages[1 if k > 1 else 2]
        for j in range(k):
            pg.evaluate('(t) => renderAt(t)', t + SHUTTER * j / k)
            a = np.asarray(Image.open(io.BytesIO(pg.screenshot(type='jpeg', quality=95))).convert('RGB'), dtype=np.float32)
            acc = a if acc is None else acc + a
        fr = Image.fromarray(np.clip(acc / k + 0.5, 0, 255).astype(np.uint8))
        if fr.size != (1920, 1080): fr = fr.resize((1920, 1080), Image.LANCZOS)
        a = np.asarray(fr, dtype=np.float32) + rng.standard_normal((1080, 1920, 1)).astype(np.float32) * 1.1
        enc.stdin.write(np.clip(a + 0.5, 0, 255).astype(np.uint8).tobytes())
        if (i - i0) % 30 == 0: print(name, i, f'{time.time() - t_start:.0f}s', flush=True)
    b.close()
enc.stdin.close()
if enc.wait() == 0: os.replace(tmp, out); print('wrote', out, i1 - i0)
