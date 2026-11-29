import asyncio
from playwright.async_api import async_playwright
from PIL import Image
from common import *
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        ctx,pg,errs=await page(b,1440,900,1); await pg.goto(BASE+PAGE); 
        t0=0; ims=[]
        for t in [1200,3500,6000,9000,12500,17000]:
            await pg.wait_for_timeout(t-t0); t0=t
            await pg.screenshot(path=f'/tmp/pl-{t}.png', clip={'x':580,'y':90,'width':830,'height':800}); ims.append(Image.open(f'/tmp/pl-{t}.png').resize((415,400)))
        c=Image.new('RGB',(415*3,800)); [c.paste(im,((i%3)*415,(i//3)*400)) for i,im in enumerate(ims)]; c.save(OUT+'play-1440.png')
        print(errs, await pg.evaluate("hxDemo.mode()"))
        await ctx.close(); await b.close()
asyncio.run(main())
