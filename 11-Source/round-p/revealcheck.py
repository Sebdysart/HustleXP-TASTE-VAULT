import asyncio
from playwright.async_api import async_playwright
from common import *
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        for w, h in [(1440, 900), (390, 844)]:
            ctx, pg, errs = await page(b, w, h, 1)
            req = []; pg.on('request', lambda r: req.append(r.url.split('/')[-1]) if '/video/' in r.url else None)
            await pg.goto(BASE + PAGE); await pg.wait_for_timeout(1000)
            hidden0 = await pg.evaluate("[...document.querySelectorAll('[style*=opacity]')].filter(e=>+getComputedStyle(e).opacity<0.99).length")
            H = await pg.evaluate('document.body.scrollHeight')
            for y in range(0, H, 250): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(90)
            await pg.wait_for_timeout(1500)
            left = await pg.evaluate("[...document.querySelectorAll('[style*=opacity]')].filter(e=>+getComputedStyle(e).opacity<0.99).map(e=>e.className)")
            print(w, 'held back at load', hidden0, 'still hidden after scrolling', left, 'errs', errs)
            await ctx.close()
        ctx, pg, errs = await page(b, 1440, 900, 1, rm='reduce')
        req = []; pg.on('request', lambda r: req.append(r.url.split('/')[-1]) if '/video/' in r.url else None)
        await pg.goto(BASE + PAGE); await pg.wait_for_timeout(1200)
        print('reduced video requests', req, errs)
        await b.close()
asyncio.run(main())
