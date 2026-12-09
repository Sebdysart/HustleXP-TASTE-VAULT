import io, subprocess, os, time
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
from lib import setup, BASE
FPS, END = 60, 10.75
rng = np.random.default_rng(7)
tmp, out = 'pay/lift2.part.mp4', 'pay/lift2-silent.mp4'
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1080', '-framerate', str(FPS), '-i', '-',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', tmp], stdin=subprocess.PIPE)
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(viewport={'width': 1080, 'height': 1080}, device_scale_factor=1); setup(ctx)
    pg = ctx.new_page(); pg.on('pageerror', lambda e: print('pageerror', e))
    pg.goto(BASE + '/lv/pay/' + __import__('os').environ.get('PAGE','lift.html')); pg.evaluate('ready'); t0 = time.time()
    for i in range(round(END * FPS)):
        pg.evaluate('(t) => renderAt(t)', i / FPS)
        a = np.asarray(Image.open(io.BytesIO(pg.screenshot(type='jpeg', quality=95))).convert('RGB'), dtype=np.float32)
        a += rng.standard_normal((1080, 1080, 1)).astype(np.float32) * 1.1
        enc.stdin.write(np.clip(a + 0.5, 0, 255).astype(np.uint8).tobytes())
        if i % 120 == 0: print(i, f'{time.time() - t0:.0f}s', flush=True)
    b.close()
enc.stdin.close()
if enc.wait() == 0: os.replace(tmp, out); print('wrote', out)
