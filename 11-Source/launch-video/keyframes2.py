import sys, json
from playwright.sync_api import sync_playwright
from lib import setup, BASE
ts = [float(x) for x in sys.argv[1].split(',')]
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(viewport={'width':1920,'height':1080}); setup(ctx)
    pg = ctx.new_page(); pg.on('pageerror', lambda e: print('pageerror', e)); pg.on('console', lambda m: print('console', m.text) if m.type == 'error' else None)
    pg.goto(BASE + '/lv/film2.html'); pg.evaluate('filmReady')
    for t in ts:
        pg.evaluate('(t) => renderAt(t)', t)
        pg.screenshot(path=f'look/k2-{t:05.2f}.jpg', type='jpeg', quality=85)
    b.close()
