import asyncio, sys
from playwright.async_api import async_playwright
from common import *
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in [int(x) for x in sys.argv[1:]] or [1440,390]:
            ctx,pg,errs=await page(b,w,900 if w>500 else 844,1,rm='reduce'); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(900)
            print(w, await pg.evaluate("""(()=>{const s=document.querySelector('[data-scroll]'); return {st:s.scrollTop, sh:s.scrollHeight, ch:s.clientHeight, items:[...document.querySelector('[data-log]').children].map(li=>[li.offsetTop, li.offsetHeight, !!li.offsetParent, li.offsetParent&&li.offsetParent.className])}})()"""))
            await ctx.close()
        await b.close()
asyncio.run(main())
