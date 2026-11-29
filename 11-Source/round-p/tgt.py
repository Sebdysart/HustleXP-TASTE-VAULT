import asyncio
from playwright.async_api import async_playwright
from common import *
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in [390,768,1024,1280,1440]:
            ctx,pg,errs=await page(b,w,900,1); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(700)
            small=await pg.evaluate("[...document.querySelectorAll('a,button,input,textarea')].filter(e=>{const r=e.getBoundingClientRect(); const cs=getComputedStyle(e); return r.width>0 && r.height>0 && (r.height<44||r.width<44) && !e.closest('[hidden]') && cs.visibility!=='hidden'}).map(e=>[e.tagName,(e.textContent||e.placeholder||'').trim().slice(0,25),Math.round(e.getBoundingClientRect().width),Math.round(e.getBoundingClientRect().height)])")
            sw=await pg.evaluate('document.documentElement.scrollWidth')
            print(w,'small',small,'hscroll' if sw>w else 'no hscroll','errs',errs); await ctx.close()
        await b.close()
asyncio.run(main())
