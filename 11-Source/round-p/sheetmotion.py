import asyncio
from playwright.async_api import async_playwright
from common import *
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx,pg,errs=await page(b,1440,900,1); await pg.goto(BASE+PAGE)
        rows=[]; 
        for i in range(500):
            r=await pg.evaluate("(()=>{const s=document.querySelector('.sheet').getBoundingClientRect(); return [Math.round(hxDemo.time()), Math.round(s.top), Math.round(s.height), getComputedStyle(document.querySelector('.sheet')).opacity, hxDemo.state(), hxDemo.mode()]})()")
            rows.append(r)
            if r[5]=='replay': break
            await pg.wait_for_timeout(25)
        prev=None; big=[]
        for r in rows:
            if prev and abs(r[1]-prev[1])>24: big.append((prev,r))
            prev=r
        print('samples',len(rows),'last',rows[-1]); print('jumps >24px between samples:',big[:10])
        print('errs',errs)
        await b.close()
asyncio.run(main())
