"""Stills from film3.html: f3shot.py "t1,t2,..." [query] [dpr]"""
import sys, time
from playwright.sync_api import sync_playwright
from lib import setup, BASE
ts = [float(x) for x in sys.argv[1].split(',')]
q = sys.argv[2] if len(sys.argv) > 2 else ''
dpr = float(sys.argv[3]) if len(sys.argv) > 3 else 1
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    ctx = b.new_context(viewport={'width': 1920, 'height': 1080}, device_scale_factor=dpr); setup(ctx)
    pg = ctx.new_page(); pg.on('console', lambda m: print('console', m.type, m.text[:300]) if m.type in ('error', 'warning') else None)
    pg.on('pageerror', lambda e: print('pageerror', e))
    pg.goto(BASE + '/lv/film3.html' + q); pg.wait_for_function('window.filmReady', timeout=60000); pg.evaluate('filmReady')
    for t in ts:
        t0 = time.time(); pg.evaluate('(t) => renderAt(t)', t); t1 = time.time()
        pg.screenshot(path=f'look/f3-{t:05.2f}.jpg', type='jpeg', quality=88); print(t, f'render {t1 - t0:.2f}s shot {time.time() - t1:.2f}s', flush=True)
    b.close()
