"""Regression guard: locked scenes A and C must be pixel-identical between v2 (film2.html) and v3 (film3.html, C shifted +3.0 s).
Renders both pages without grain or encoding and reports the share of differing pixels per sample."""
import io
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
from lib import setup, BASE
A = [0.2, 0.5, 0.8, 1.0]                     # before the sparkle starts (A1 glints begin at 1.02 s, A2 at 1.08 s)
C = [9.9, 10.1, 10.3, 10.5, 10.7, 10.9, 11.1]  # v2 times; v3 = +3.0, and +0.3 more after the hold at 13.5 s
from warp import film
def c3(t): return film(t + 3.0)   # v2 → internal (+3.0) → v6 film clock (includes C's 0.3 s hold)
def run():
    """both films in one browser, fonts loaded before the first frame (separate cold browsers can race the web font)"""
    out = {}
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        def page(url):
            ctx = b.new_context(viewport={'width': 1920, 'height': 1080}, device_scale_factor=1); setup(ctx)
            pg = ctx.new_page(); pg.goto(BASE + '/lv/' + url); pg.wait_for_function('window.filmReady'); pg.evaluate('filmReady')
            pg.evaluate("() => Promise.all([document.fonts.load('560 132px Geist'), document.fonts.load('600 17px Manrope')])"); return pg
        # same render history for every page (raster scale of animating type depends on what was drawn before)
        jobs = [('v2', page('film2.html'), A + C), ('?a=1', page('film3.html?a=1'), A + [c3(t) for t in C]), ('?a=2', page('film3.html?a=2'), A + [c3(t) for t in C])]
        for key, _, _ in jobs: out[key] = []
        for i in range(len(A + C)):
            for key, pg, ts in jobs:
                pg.evaluate('(t) => renderAt(t)', ts[i]); out[key].append(np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert('RGB')).astype(int))
        b.close()
    return out
R = run(); v2 = R['v2']
rows = []
for q in ('?a=1', '?a=2'):
    v3 = R[q]
    for t, x, y in zip(A + C, v2, v3):
        d = np.abs(x - y).max(axis=2); rows.append((q, ('A' if t < 2.4 else 'C'), t, 100 * (d > 2).mean(), int(d.max())))
for r in rows: print(f'{r[0]} {r[1]} v2 t={r[2]:5.2f}  changed {r[3]:.4f}%  max {r[4]}')
print('ALL IDENTICAL' if all(r[3] == 0 for r in rows) else 'DIFFERENCES FOUND')
