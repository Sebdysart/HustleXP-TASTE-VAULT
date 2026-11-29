# round J: the hero card mid-play. usage: python3 playj.py W t1 t2 ... (ms after load)
import sys, asyncio
from playwright.async_api import async_playwright
from common import *
async def main(w, ts):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        ctx,pg,errs=await page(b,w,900 if w>500 else 844,1)
        await pg.goto(BASE+PAGE); last=0
        if w<1200:
            await pg.evaluate("document.querySelector('#stage').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(300)
            await pg.click('[data-play]')
        for t in ts:
            await pg.wait_for_timeout(t-last); last=t
            el=await pg.query_selector('.stage'); await el.screenshot(path=f'{OUT}play-{w}-{t}.png')
            print(t, await pg.evaluate('hxDemo.state()'), await pg.evaluate('hxDemo.mode()'))
        print(errs); await ctx.close(); await b.close()
asyncio.run(main(int(sys.argv[1]), [int(x) for x in sys.argv[2:]]))
