"""phone test stills: ptshot.py OUT.jpg 'query' [dpr]"""
import sys
from playwright.sync_api import sync_playwright
from lib import setup, BASE
out, q = sys.argv[1], sys.argv[2]; dpr = float(sys.argv[3]) if len(sys.argv) > 3 else 1
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    ctx = b.new_context(viewport={'width': 1000, 'height': 1000}, device_scale_factor=dpr); setup(ctx)
    pg = ctx.new_page(); pg.on('pageerror', lambda e: print('pageerror', e)); pg.on('console', lambda m: print('console', m.text[:200]) if m.type == 'error' else None)
    pg.goto(BASE + '/lv/phonetest.html?' + q); pg.wait_for_function('window.done', timeout=60000)
    pg.screenshot(path=out, type='jpeg', quality=92); b.close()
