# L2 review captures: the hero mid-chat (one material, the bubbles) at 1440 and 390, and full pages at 768/1024/1280
import asyncio, sys
from playwright.async_api import async_playwright
from common import *
OUTD = '/home/claude/north-star/work-full-l/shots/l2/'
async def main(which):
    import os; os.makedirs(OUTD, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        if 'chat' in which:
            for w, h in [(1440, 900), (390, 844)]:
                ctx, pg, errs = await page(b, w, h, 1)
                await pg.goto(BASE + PAGE); await pg.wait_for_timeout(600)
                if w < 1200:
                    await pg.evaluate("document.getElementById('stage').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(300)
                    await pg.evaluate("window.hxDemo.play('gutters')")
                for t in (2600, 4200):
                    await pg.wait_for_timeout(t if t == 2600 else 1600)
                    if w < 1200:
                        await pg.locator('#stage').screenshot(path=OUTD + f'chat-{w}-{t}.png')
                    else:
                        await pg.screenshot(path=OUTD + f'chat-{w}-{t}.png')
                print(w, 'errors', errs); await ctx.close()
        if 'full' in which:
            for w in [768, 1024, 1280]:
                ctx, pg, errs = await page(b, w, 900, 1, rm='reduce')
                await pg.goto(BASE + PAGE + '?poster'); await pg.wait_for_timeout(700)
                H = await pg.evaluate('document.documentElement.scrollHeight')
                for y in range(0, H, 600): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(40)
                await pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')"); await pg.wait_for_timeout(800)
                await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(300)
                await pg.screenshot(path=OUTD + f'full-{w}.png', full_page=True)
                print(w, 'page', H, 'errors', errs); await ctx.close()
        await b.close()
asyncio.run(main(sys.argv[1:] or ['chat', 'full']))
