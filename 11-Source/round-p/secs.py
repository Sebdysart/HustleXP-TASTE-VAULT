# usage: python3 secs.py TAG [w...] -> shots/TAG-<name>-<w>.png for every section (reduced motion final state)
import sys, asyncio
from playwright.async_api import async_playwright
from common import *
SECS=[('hero','.hero'),('trust','.trust'),('svc','.services'),('how','.how'),('ppl','.people'),('biz','.biz'),('faq','.faq'),('foot','.site-foot')]
async def main(tag, ws):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in ws:
            s=2 if w<500 else 1
            ctx,pg,errs=await page(b,w,844 if w<500 else 900,s,rm='reduce'); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(600)
            H=await pg.evaluate('document.body.scrollHeight')
            for y in range(0,H,600): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(20)
            await pg.wait_for_timeout(300)
            for n,sel in SECS:
                el=await pg.query_selector(sel); await el.screenshot(path=f'{OUT}{tag}-{n}-{w}.png')
            if errs: print(errs)
            await ctx.close()
        await b.close()
asyncio.run(main(sys.argv[1], [int(x) for x in sys.argv[2:]] or [1440,390]))
