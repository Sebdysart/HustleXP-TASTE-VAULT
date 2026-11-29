# nav states with motion on: top of page, scrolled past the headline, phone menu open
import asyncio
from playwright.async_api import async_playwright
from PIL import Image
from common import *
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        for w, h in [(1440, 900), (1024, 800), (390, 844)]:
            ctx, pg, errs = await page(b, w, h, 2)
            await pg.goto(BASE + PAGE); await pg.wait_for_timeout(1500)
            await pg.screenshot(path=f'{OUT}nav-top-{w}.png', clip={'x': 0, 'y': 0, 'width': w, 'height': 120})
            for y in range(0, 420, 30): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(30)
            await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{OUT}nav-scrolled-{w}.png', clip={'x': 0, 'y': 0, 'width': w, 'height': 120})
            print(w, await pg.evaluate("document.querySelector('[data-nav]').className"), errs)
            if w < 960:
                await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(500)
                await pg.click('[data-menu-btn]'); await pg.wait_for_timeout(500)
                await pg.screenshot(path=f'{OUT}nav-menu-{w}.png')
                print('menu', await pg.evaluate("[document.querySelector('[data-menu-btn]').getAttribute('aria-label'), document.querySelector('[data-nav]').className]"))
            await ctx.close()
        await b.close()
asyncio.run(main())
