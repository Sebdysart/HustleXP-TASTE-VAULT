"""Render film.html scenes: one encoded file per scene, JPEG frames piped to ffmpeg. usage: render_film.py scene:dur ..."""
import sys, subprocess, os, time
from playwright.sync_api import sync_playwright
from lib import setup, BASE
FPS = 30
ENC = ['-vf', 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p',
       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS),
       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-movflags', '+faststart']
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(viewport={'width': 1920, 'height': 1080}); setup(ctx)
    pg = ctx.new_page(); pg.on('pageerror', lambda e: print('pageerror', e))
    pg.goto(BASE + '/lv/film.html'); pg.evaluate('filmReady')
    for arg in sys.argv[1:]:
        sc, dur = arg.split(':'); n = round(float(dur) * FPS)
        out = f'scenes/{sc}.mp4'; tmp = f'scenes/{sc}.part.mp4'; t0 = time.time()
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-'] + ENC + [tmp], stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate('([s, t]) => renderAt(s, t)', [sc, i / FPS])
            enc.stdin.write(pg.screenshot(type='jpeg', quality=92))
        enc.stdin.close()
        if enc.wait() == 0: os.replace(tmp, out); print('wrote', out, n, f'{time.time() - t0:.0f}s', flush=True)
        else: print('ffmpeg failed', sc)
    b.close()
