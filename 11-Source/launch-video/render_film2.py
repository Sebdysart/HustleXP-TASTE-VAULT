"""Render film2.html: 2x supersampled frames, motion blur from sub-frames in the whip windows, fine grain; one file per segment.
usage: render_film2.py NAME START END"""
import sys, os, io, subprocess, time
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
from lib import setup, BASE
FPS = 30; SHUTTER = 0.5 / FPS
name, t0s, t1s = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
WIN = [(2.2, 2.66), (9.42, 9.9), (11.2, 11.8), (14.22, 14.7)]
def K(t): return 16 if any(a <= t < b for a, b in WIN) else 1
rng = np.random.default_rng(int(t0s * 1000))
out = f'scenes/{name}.mp4'; tmp = f'scenes/{name}.part.mp4'
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-framerate', str(FPS), '-i', '-',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p',
    '-r', str(FPS), '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(viewport={'width': 1920, 'height': 1080}, device_scale_factor=2); setup(ctx)
    pg = ctx.new_page(); pg.on('pageerror', lambda e: print('pageerror', e))
    pg.goto(BASE + '/lv/film2.html'); pg.evaluate('filmReady')
    i0, i1 = round(t0s * FPS), round(t1s * FPS); t_start = time.time()
    for i in range(i0, i1):
        t = i / FPS; k = K(t); acc = None
        for j in range(k):
            pg.evaluate('(t) => renderAt(t)', t + SHUTTER * j / k)
            a = np.asarray(Image.open(io.BytesIO(pg.screenshot(type='jpeg', quality=95))).convert('RGB'), dtype=np.float32)
            acc = a if acc is None else acc + a
        fr = Image.fromarray(np.clip(acc / k + 0.5, 0, 255).astype(np.uint8)).resize((1920, 1080), Image.LANCZOS)
        a = np.asarray(fr, dtype=np.float32) + rng.standard_normal((1080, 1920, 1)).astype(np.float32) * 1.1
        enc.stdin.write(np.clip(a + 0.5, 0, 255).astype(np.uint8).tobytes())
        if (i - i0) % 60 == 0: print(name, i, f'{time.time() - t_start:.0f}s', flush=True)
    b.close()
enc.stdin.close()
if enc.wait() == 0: os.replace(tmp, out); print('wrote', out, i1 - i0)
