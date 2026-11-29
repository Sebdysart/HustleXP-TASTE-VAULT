# usage: python3 probe_k.py W "js expression"
import sys, asyncio, json
from playwright.async_api import async_playwright
from common import *
async def main(w, js):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx,pg,errs=await page(b,w,900 if w>500 else 844,1,rm='reduce'); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(700)
        H=await pg.evaluate('document.body.scrollHeight')
        for y in range(0,H,700): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(15)
        print(json.dumps(await pg.evaluate(js)))
        if errs: print('ERRS', errs)
        await b.close()
for w in sys.argv[1].split(','): asyncio.run(main(int(w), sys.argv[2]))
