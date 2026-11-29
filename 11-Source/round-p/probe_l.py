import asyncio, sys, json
from playwright.async_api import async_playwright
from common import *
JS = sys.argv[1]
WS = [int(x) for x in sys.argv[2:]] or [390, 768, 1024, 1280, 1440]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in WS:
            ctx, pg, errs = await page(b, w, 900 if w > 500 else 844, 1, rm='reduce'); await pg.goto(BASE + PAGE + '?poster'); await pg.wait_for_timeout(600)
            print(w, await pg.evaluate(JS), errs[:3]); await ctx.close()
        await b.close()
asyncio.run(main())
