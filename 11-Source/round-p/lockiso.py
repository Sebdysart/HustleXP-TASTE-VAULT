# L2: the locked FAQ and footer, isolated. Both builds render with everything above the FAQ hidden (so the two sit on the
# same pixel offset) and the FAQ + footer are diffed pixel for pixel at each width. regress.py's 0.3-0.6% on these
# sections is anti-aliasing from the new sub-pixel offset of their top (the content above them changed height).
import asyncio, io, sys
import numpy as np
from PIL import Image
sys.path.insert(0, '/home/claude/north-star/work-full-l')
from playwright.async_api import async_playwright
from common import *
HIDE = 'header.nav, .skip, main > :not(.faq) { display: none !important; }'
async def shot(b, tag, w, h):
    ctx, pg, errs = await page(b, w, h, 1, rm='reduce'); await pg.goto(BASE + f'/09-Prototypes/north-star-v2/{tag}/index.html?poster')
    await pg.add_style_tag(content=HIDE)
    await pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')"); await pg.wait_for_timeout(900)
    await pg.evaluate('document.fonts.ready')
    top = await pg.evaluate("document.querySelector('.faq').getBoundingClientRect().top + scrollY")
    im = Image.open(io.BytesIO(await pg.screenshot(full_page=True, animations='disabled'))).convert('RGB')
    links = await pg.evaluate("[...document.querySelectorAll('.site-foot a, .faq a')].map(a=>a.getAttribute('href')).join(' ')")
    await ctx.close(); return im, top, links
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--hide-scrollbars', '--force-color-profile=srgb'])
        for w, h in [(1440, 900), (1280, 900), (1024, 900), (768, 900), (390, 844)]:
            a, ta, la = await shot(b, 'l-pre', w, h); c, tc, lc = await shot(b, 'l', w, h)
            A = np.asarray(a, int); C = np.asarray(c, int)
            same_size = A.shape == C.shape
            n = int((np.abs(A - C).max(axis=2) > 16).sum()) if same_size else -1
            print(f'{w}: faq top {ta:.2f} vs {tc:.2f}; size {a.size} vs {c.size}; changed pixels {n}; hrefs differ: {[x for x in zip(la.split(), lc.split()) if x[0] != x[1]]}')
        await b.close()
asyncio.run(main())
