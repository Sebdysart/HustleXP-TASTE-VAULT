import asyncio, sys
from playwright.async_api import async_playwright
from common import *
JS='''()=>{const R=s=>{const e=document.querySelector(s);if(!e||!e.offsetParent&&getComputedStyle(e).position!=='fixed')return null;const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top+scrollY),Math.round(r.right),Math.round(r.bottom+scrollY)]};
const h1=document.querySelector('h1'); const rg=document.createRange(); rg.selectNodeContents(h1); const lines=new Set([...rg.getClientRects()].map(q=>Math.round(q.top))).size; let maxR=0; for(const q of rg.getClientRects()) maxR=Math.max(maxR,q.right);
const wrap=document.querySelector('.hero'); const cs=getComputedStyle(wrap); const edge=wrap.getBoundingClientRect().right-parseFloat(cs.paddingRight);
return {h1lines:lines,h1right:Math.round(maxR),panel:R('.panel'),sheet:R('.sheet'),field:R('.field'),photo:R('.photo'),edge:Math.round(edge),meta:R('.hero-meta'),chips:R('.choices'),stageBottom:R('.stage')}}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in [int(x) for x in sys.argv[1:]]:
            ctx,pg,errs=await page(b,w,900,1,rm='reduce'); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(600)
            print(w, await pg.evaluate(JS)); await ctx.close()
        await b.close()
asyncio.run(main())
