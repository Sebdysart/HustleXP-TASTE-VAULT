import sys, asyncio
from playwright.async_api import async_playwright
from common import *
async def main(tag, widths):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in widths:
            h=844 if w<500 else 900
            ctx,pg,errs=await page(b,w,h,1,rm='reduce'); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(700)
            H=await pg.evaluate('document.body.scrollHeight')
            for y in range(0,H,500): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(25)
            await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'{OUT}{tag}-full-{w}.png', full_page=True)
            sw=await pg.evaluate('document.documentElement.scrollWidth')
            print(w,'height',H,'scrollW',sw, errs)
            await ctx.close()
        await b.close()
asyncio.run(main(sys.argv[1], [int(x) for x in sys.argv[2:]] or [1440,390]))
