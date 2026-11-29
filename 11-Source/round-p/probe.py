# usage: python3 probe.py WIDTH "js expression"
import sys, asyncio, json
from playwright.async_api import async_playwright
from common import *
async def main(w, expr, q):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx,pg,errs=await page(b,w,844 if w<500 else 900,1,rm='reduce'); await pg.goto(BASE+PAGE+q); await pg.wait_for_timeout(700)
        print(json.dumps(await pg.evaluate(expr), indent=0)[:6000])
        if errs: print('ERR', errs)
        await b.close()
asyncio.run(main(int(sys.argv[1]), sys.argv[2], sys.argv[3] if len(sys.argv)>3 else '?poster'))
