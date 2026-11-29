# Round M P1: Before = round L at every width. Full-page captures (?poster, reduced motion, the regress tool's settle
# steps) of round L and of round M switched to Before, by URL and by clicking the switch; pixel diff at tolerance 16.
# usage: python3 beforecheck.py [w ...]
import sys, asyncio, io
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
from common import *
SETTLE = open('/home/claude/north-star/tools/regress.py').read().split("SETTLE_JS = r'''")[1].split("'''")[0]
async def grab(b, w, path, click=False):
    ctx, pg, errs = await page(b, w, 844 if w < 500 else 900, 1, rm='reduce')
    await pg.goto(BASE + path); await pg.wait_for_timeout(400)
    if click: await pg.click('[data-cmp-before]'); await pg.wait_for_timeout(200)
    H = await pg.evaluate('document.documentElement.scrollHeight')
    for y in range(0, H, 600): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(30)
    await pg.evaluate(SETTLE); await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(300); await pg.evaluate(SETTLE)
    await pg.evaluate("document.querySelectorAll('[data-cmp]').forEach(e => e.style.visibility = 'hidden'); document.activeElement && document.activeElement.blur()")
    im = Image.open(io.BytesIO(await pg.screenshot(full_page=True, animations='disabled'))).convert('RGB')
    st = await pg.evaluate("[document.documentElement.className, document.querySelector('[data-cmp-before]') && document.querySelector('[data-cmp-before]').getAttribute('aria-pressed')]")
    await ctx.close(); return np.asarray(im, dtype=int), st, errs
def pct(a, b):
    if a.shape != b.shape: return f'size {a.shape[:2]} vs {b.shape[:2]}'
    return f'{100 * (np.abs(a - b).max(axis=2) > 16).mean():.3f}%'
async def main(ws):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--hide-scrollbars', '--force-color-profile=srgb'])
        for w in ws:
            L, _, e1 = await grab(b, w, '/09-Prototypes/north-star-v2/l/index.html?poster')
            U, s1, e2 = await grab(b, w, PAGE + '?poster&compare=before')
            C, s2, e3 = await grab(b, w, PAGE + '?poster', click=True)
            print(f'{w}: L vs M-before (URL) {pct(L, U)} {s1}; L vs M-before (clicked) {pct(L, C)} {s2}; console {e1 + e2 + e3}')
        await b.close()
if __name__ == "__main__": asyncio.run(main([int(x) for x in sys.argv[1:]] or [390, 768, 1024, 1280, 1440]))
