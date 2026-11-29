import asyncio
from playwright.async_api import async_playwright
from common import *
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx,pg,errs=await page(b,1440,900,1)
        await pg.goto(BASE+PAGE)
        await pg.wait_for_function("hxDemo.state()==='quote'", timeout=20000, polling=16)
        for i,t in enumerate([60,140,140]):
            await pg.wait_for_timeout(t)
            el=await pg.query_selector('.panel'); await el.screenshot(path=f'{OUT}tr-{i}.png')
        await ctx.close(); await b.close()
asyncio.run(main())
