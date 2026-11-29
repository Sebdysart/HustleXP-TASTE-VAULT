import asyncio
from playwright.async_api import async_playwright
from common import *
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in [1024,1280,1440]:
            ctx,pg,errs=await page(b,w,900,1,rm='reduce'); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(500)
            r=await pg.evaluate("['.nd','.nd-side','.nd-biz','.nd-src','.nd-feed'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return [s,Math.round(r.top+scrollY),Math.round(r.bottom+scrollY)]})")
            print(w,r); await ctx.close()
        await b.close()
asyncio.run(main())
