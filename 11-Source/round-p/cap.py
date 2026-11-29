# round I captures: first screens, sections (the critic's selectors), full pages. usage: python3 cap.py [w ...]
import sys, asyncio, json
from playwright.async_api import async_playwright
from common import *
SECS=[('nav','.nav'),('hero','.hero'),('trust','.trust'),('nd','.nd'),('svc','.services'),('how','.how'),('ppl','.people'),('biz','.biz'),('faq','.faq'),('foot','.site-foot')]
async def main(ws):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in ws:
            ctx,pg,errs=await page(b,w,900 if w>500 else 844,1,rm='reduce'); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(900)
            H=await pg.evaluate('document.body.scrollHeight')
            for y in range(0,H,500): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(30)
            await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'{OUT}first-{w}.png')
            await pg.add_style_tag(content='.nav{position:relative !important}')
            info={}
            for n,sel in SECS:
                el=await pg.query_selector(sel)
                await el.screenshot(path=f'{OUT}{n}-{w}.png'); bb=await el.bounding_box(); info[n]=[round(bb['y']),round(bb['height'])]
            print(w,'H',H,info,'errs',errs)
            await ctx.close()
        await b.close()
asyncio.run(main([int(x) for x in sys.argv[1:]] or [1440,390]))
