# Round M item 5: contrast of the gradient word "handled." on rendered pixels. Three captures of the headline: as built,
# with the word in solid white (its glyph coverage) and with the word hidden (what is behind it). Every pixel the glyphs
# fully cover (coverage >= 0.95) is measured against the pixel behind it; large text needs 3:1.
# usage: python3 gradcheck.py [w ...]   (device scale 1 and 2)
import sys, asyncio, io
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
from common import *
def lum(a):
    a = a / 255.0; a = np.where(a <= 0.03928, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
async def shot(pg, clip, css=None):
    if css: h = await pg.add_style_tag(content=css)
    await pg.wait_for_timeout(80)
    im = Image.open(io.BytesIO(await pg.screenshot(clip=clip, animations='disabled'))).convert('RGB')
    if css: await h.evaluate('e => e.remove()')
    return np.asarray(im, dtype=float)
async def main(ws):
    worst = 99
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for s in (1, 2):
            for w in ws:
                ctx, pg, errs = await page(b, w, 844 if w < 500 else 900, s, rm='reduce')
                await pg.goto(BASE + PAGE + '?poster'); await pg.wait_for_timeout(400)
                await pg.evaluate('document.fonts.ready')
                bb = await (await pg.query_selector('.hd')).bounding_box()
                clip = {'x': bb['x'] - 4, 'y': bb['y'] - 4, 'width': bb['width'] + 8, 'height': bb['height'] + 8}
                built = await shot(pg, clip)
                white = await shot(pg, clip, '.round-m .hd{background:none !important;color:#fff !important;-webkit-text-fill-color:#fff !important}')
                behind = await shot(pg, clip, '.round-m .hd{visibility:hidden !important}')
                cov = (white - behind).max(axis=2) / np.maximum(1, (255 - behind).max(axis=2))
                m = cov >= 0.95
                Lf, Lb = lum(built[m]), lum(behind[m])
                cr = (np.maximum(Lf, Lb) + 0.05) / (np.minimum(Lf, Lb) + 0.05)
                # contrast by facet: split the word's interior pixels into fifths along its width
                xs = np.nonzero(m)[1]; fifths = [round(float(cr[(xs >= np.percentile(xs, q)) & (xs <= np.percentile(xs, q + 20))].min()), 2) for q in range(0, 100, 20)]
                worst = min(worst, float(cr.min()))
                solid = await pg.evaluate("getComputedStyle(document.querySelector('.hd')).webkitBackgroundClip || getComputedStyle(document.querySelector('.hd')).backgroundClip")
                print(f'{w} @{s}x: {m.sum()} interior pixels, min {cr.min():.2f}:1, 1st pct {np.percentile(cr, 1):.2f}:1, by fifth {fifths}, clip {solid}, console {errs}')
                await ctx.close()
        await b.close()
    print('worst', round(worst, 2), 'PASS' if worst >= 3 else 'FAIL')
asyncio.run(main([int(x) for x in sys.argv[1:]] or [390, 768, 1024, 1280, 1440]))
