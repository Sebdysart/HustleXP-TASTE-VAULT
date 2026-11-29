import asyncio, sys
from playwright.async_api import async_playwright
from common import *
async def main(ws):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in ws:
            ctx,pg,errs=await page(b,w,900 if w>500 else 844,1,rm='reduce'); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(800)
            H=await pg.evaluate('document.body.scrollHeight')
            for y in range(0,H,500): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(30)
            await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}full-{w}.png', full_page=True); print(w,H,errs); await ctx.close()
        await b.close()
asyncio.run(main([int(x) for x in sys.argv[1:]]))
