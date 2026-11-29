# the first screen (and one mid-page and the last screen) with the switch showing. usage: python3 firstshot.py w ...
import sys, asyncio
from playwright.async_api import async_playwright
from common import *
async def main(ws):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in ws:
            h = 844 if w < 500 else 900
            ctx, pg, errs = await page(b, w, h, 1, rm='reduce')
            await pg.goto(BASE + PAGE + '?poster'); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{OUT}first-{w}.png')
            H = await pg.evaluate('document.documentElement.scrollHeight')
            await pg.evaluate(f'scrollTo(0,{H})'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}last-{w}.png')
            print(w, 'H', H, errs); await ctx.close()
        await b.close()
asyncio.run(main([int(x) for x in sys.argv[1:]] or [390, 1440]))
