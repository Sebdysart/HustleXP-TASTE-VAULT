import sys, asyncio
from playwright.async_api import async_playwright
from common import *
SECS=['.nav','.hero','.trust','.services','.how','.people','.biz-wrap','.faq','.site-foot']
async def main(ws):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in ws:
            ctx,pg,errs=await page(b,w,844 if w<500 else 900,1,rm='reduce'); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(600)
            r=await pg.evaluate("(S)=>[document.documentElement.scrollHeight, ...S.map(s=>{const e=document.querySelector(s); const r=e.getBoundingClientRect(); return s+' '+Math.round(r.top+scrollY)+' h'+Math.round(r.height)})]", SECS)
            print(w, r)
            await ctx.close()
        await b.close()
asyncio.run(main([int(x) for x in sys.argv[1:]] or [1440,390]))
