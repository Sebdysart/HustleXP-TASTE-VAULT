import sys, time
from playwright.sync_api import sync_playwright
from lib import setup, BASE
poses = [tuple(map(float, p.split(':'))) for p in sys.argv[1].split(',')]
dpr = float(sys.argv[2]) if len(sys.argv) > 2 else 1
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    ctx = b.new_context(viewport={'width': 1920, 'height': 1080}, device_scale_factor=dpr); setup(ctx)
    pg = ctx.new_page(); pg.on('console', lambda m: print('console', m.type, m.text[:200]) if m.type in ('error', 'warning') else None)
    pg.on('pageerror', lambda e: print('pageerror', e))
    pg.goto(BASE + '/lv/p3test.html'); pg.wait_for_function('window.ready === true', timeout=60000)
    for i, ps in enumerate(poses):
        ms = pg.evaluate('(a) => pose(...a)', list(ps)); t0 = time.time()
        pg.screenshot(path=f'look/p3-{i}.jpg', type='jpeg', quality=90); print(i, ps, f'render {ms:.0f}ms shot {time.time() - t0:.2f}s')
    b.close()
