# How it works: frames of the once-on-view sequence (1440), plus the reduced-motion final state
import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image
from common import *
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        w = int(sys.argv[1]) if len(sys.argv) > 1 else 1440
        ctx, pg, errs = await page(b, w, 900 if w > 500 else 844, 1)
        await pg.goto(BASE + PAGE); await pg.wait_for_timeout(800)
        sel = sys.argv[2] if len(sys.argv) > 2 else '.how .steps'
        await pg.evaluate(f"(()=>{{const e=document.querySelector('{sel}'); scrollTo(0, e.getBoundingClientRect().top+scrollY-80)}})()")
        t0 = 0; ims = []
        for t in [150, 900, 1600, 2950, 4300]:
            await pg.wait_for_timeout(t - t0); t0 = t
            await pg.screenshot(path=f'/tmp/hiw-{t}.png'); ims.append(Image.open(f'/tmp/hiw-{t}.png').resize((w // 2, 450 if w > 500 else 422)))
        out = Image.new('RGB', (w // 2 * len(ims), ims[0].height))
        for i, im in enumerate(ims): out.paste(im, (i * (w // 2), 0))
        out.save(OUT + f'hiw-seq-{w}.png'); print('errs', errs)
        await ctx.close(); await b.close()
asyncio.run(main())
