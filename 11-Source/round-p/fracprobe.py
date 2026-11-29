import asyncio, sys
from playwright.async_api import async_playwright
from common import *
JS = "(()=>[...document.querySelectorAll('body > header, main > *, body > footer')].map(e=>[e.className.split(' ').slice(0,2).join('.'), +(e.getBoundingClientRect().top+scrollY).toFixed(3), +e.getBoundingClientRect().height.toFixed(3)]))()"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for pagepath in ['/09-Prototypes/north-star-v2/k1/index.html', PAGE]:
            for w in [1440, 390]:
                ctx, pg, errs = await page(b, w, 900 if w > 500 else 844, 1, rm='reduce'); await pg.goto(BASE + pagepath + '?poster'); await pg.wait_for_timeout(600)
                print(pagepath.split('/')[-2], w, await pg.evaluate(JS)); await ctx.close()
        await b.close()
asyncio.run(main())
