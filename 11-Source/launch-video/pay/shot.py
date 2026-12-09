import sys
from playwright.sync_api import sync_playwright
from lib import setup, BASE
ts = [float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(viewport={'width': 1080, 'height': 1080}, device_scale_factor=1); setup(ctx)
    pg = ctx.new_page(); pg.on('pageerror', lambda e: print('pageerror', e)); pg.on('console', lambda m: print('console', m.text))
    pg.goto(BASE + '/lv/pay/' + __import__('os').environ.get('PAGE','lift.html')); pg.evaluate('ready'); print(pg.evaluate('BEATS'))
    for t in ts:
        pg.evaluate('(t) => renderAt(t)', t); pg.screenshot(path=f'pay/look/t{t:05.2f}.png')
    b.close()
