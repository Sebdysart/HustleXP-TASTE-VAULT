import io, subprocess, os, time
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
from lib import setup, BASE
FPS, END = 60, 11.6
rng = np.random.default_rng(7)
import sys
NAME = sys.argv[1]
tmp, out = f'pay/{NAME}.part.mp4', f'pay/{NAME}-silent.mp4'
WIN = [(3.36, 3.66), (6.0, 6.95), (8.12, 8.9)]
K = lambda t: 5 if any(a <= t < b for a, b in WIN) else 1
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1080', '-framerate', str(FPS), '-i', '-',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', tmp], stdin=subprocess.PIPE)
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(viewport={'width': 1080, 'height': 1080}, device_scale_factor=1); setup(ctx)
    pg = ctx.new_page(); pg.on('pageerror', lambda e: print('pageerror', e))
    pg.goto(BASE + '/lv/pay/' + __import__('os').environ.get('PAGE','lift.html')); pg.evaluate('ready'); t0 = time.time()
    for i in range(round(END * FPS)):
        t = i / FPS; k = K(t); a = None
        for j in range(k):
            pg.evaluate('(t) => renderAt(t)', t + 0.5 / FPS * j / k)
            f = np.asarray(Image.open(io.BytesIO(pg.screenshot(type='jpeg', quality=95))).convert('RGB'), dtype=np.float32)
            a = f if a is None else a + f
        a = a / k
        a += rng.standard_normal((1080, 1080, 1)).astype(np.float32) * 1.1
        enc.stdin.write(np.clip(a + 0.5, 0, 255).astype(np.uint8).tobytes())
        if i % 120 == 0: print(i, f'{time.time() - t0:.0f}s', flush=True)
    b.close()
enc.stdin.close()
if enc.wait() == 0: os.replace(tmp, out); print('wrote', out)
