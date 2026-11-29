# usage: python3 first.py TAG t1 t2 ... : first screen at 1440 and 390@2x at virtual demo times (seconds); 'final' for ?poster
import sys, asyncio
from playwright.async_api import async_playwright
from common import *
async def until(pg,t):
    for _ in range(2000):
        done=await pg.evaluate(f"!!(window.hxDemo && (hxDemo.time() >= {t*1000} || document.querySelector('[data-play]').dataset.mode === 'replay'))")
        if done: return
        await pg.wait_for_timeout(20)
async def main(tag, ts):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h,s in [(1440,900,1),(390,844,2)]:
            ctx,pg,errs=await page(b,w,h,s); 
            if ts==['final']:
                await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(800); await pg.screenshot(path=f'{OUT}{tag}-{w}-final.png')
            else:
                await pg.goto(BASE+PAGE)
                for t in ts:
                    await until(pg,float(t)); await pg.evaluate('hxDemo.pause()'); await pg.wait_for_timeout(450)
                    await pg.screenshot(path=f'{OUT}{tag}-{w}-t{t}.png'); await pg.evaluate('hxDemo.resume()')
            sw=await pg.evaluate('document.documentElement.scrollWidth')
            if sw>w: print('HSCROLL',w,sw)
            if errs: print('ERR',w,errs)
            await ctx.close()
        await b.close()
asyncio.run(main(sys.argv[1], sys.argv[2:]))
