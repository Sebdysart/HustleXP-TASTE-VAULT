import asyncio
from playwright.async_api import async_playwright
from PIL import Image
from common import *
G='/home/claude/vault-new/09-Prototypes/north-star-v2/l/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        for w,h,s in [(1440,900,1),(390,844,2)]:
            ctx,pg,errs=await page(b,w,h,s); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(2600)
            await pg.screenshot(path=f'{OUT}first-{w}.png'); print('first',w,errs); await ctx.close()
            ctx,pg,errs=await page(b,w,h,1,rm='reduce'); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(800)
            H=await pg.evaluate('document.body.scrollHeight')
            for y in range(0,H,400): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(50)
            await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{OUT}full-{w}.png', full_page=True); print('full',w,H,errs); await ctx.close()
        await b.close()
    for n in ['first-1440','first-390','full-1440','full-390']:
        Image.open(f'{OUT}{n}.png').convert('RGB').save(G+n+'.webp', quality=82, method=6)
asyncio.run(main())
