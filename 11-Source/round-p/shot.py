# usage: python3 shot.py TAG w1 w2 ... [--h H] [--q query] [--wait ms] [--full] [--scale s] [--rm reduce]
import sys, asyncio
from playwright.async_api import async_playwright
from common import *
args=sys.argv[1:]; tag=args.pop(0)
def opt(k,d):
    if k in args: i=args.index(k); v=args[i+1]; del args[i:i+2]; return v
    return d
H=int(opt('--h','900')); Q=opt('--q','?poster'); WAIT=int(opt('--wait','1200')); SC=float(opt('--scale','1')); RM=opt('--rm','no-preference')
FULL='--full' in args; args=[a for a in args if a!='--full']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        for w in [int(x) for x in args]:
            ctx,pg,errs=await page(b,w,H if w>=500 else 844,SC,rm=RM); await pg.goto(BASE+PAGE+Q); await pg.wait_for_timeout(WAIT)
            if FULL:
                Hh=await pg.evaluate('document.body.scrollHeight')
                for y in range(0,Hh,400): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(60)
                await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{OUT}{tag}-{w}.png', full_page=FULL)
            sw=await pg.evaluate('document.documentElement.scrollWidth')
            print(w, 'scrollW', sw, 'H', await pg.evaluate('document.body.scrollHeight'), errs)
            await ctx.close()
        await b.close()
asyncio.run(main())
