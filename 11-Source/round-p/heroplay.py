import asyncio
from playwright.async_api import async_playwright
from PIL import Image
from common import *
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        ctx, pg, errs = await page(b, 1440, 900, 1)
        await pg.goto(BASE + PAGE); ims = []
        for t in [800, 3500, 6500, 8200, 9000, 9600, 11500, 13500]:
            await pg.wait_for_timeout(t - (sum([0]) if not ims else 0) if not ims else 0)
            break
        last = 0
        for t in [800, 3500, 6500, 8100, 8600, 9300, 11000, 13500]:
            await pg.wait_for_timeout(t - last); last = t
            ims.append(Image.open(__import__('io').BytesIO(await pg.screenshot(clip={'x': 640, 'y': 260, 'width': 420, 'height': 620}))).convert('RGB'))
        print(errs, await pg.evaluate("window.hxDemo.state()+' '+window.hxDemo.mode()"))
        out = Image.new('RGB', (420 * 4, 620 * 2))
        for i, im in enumerate(ims): out.paste(im, ((i % 4) * 420, (i // 4) * 620))
        out.save(OUT + 'heroplay.png')
        await b.close()
asyncio.run(main())
