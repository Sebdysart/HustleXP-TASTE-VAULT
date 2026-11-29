import asyncio, io
from playwright.async_api import async_playwright
from PIL import Image
from common import *
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx, pg, errs = await page(b, 1440, 900, 2); await pg.goto(BASE + PAGE + '?poster'); await pg.wait_for_timeout(800)
        shots = []
        async def crop(sel, pad=16):
            r = await pg.evaluate(f"(()=>{{const r=document.querySelector('{sel}').getBoundingClientRect(); return [r.left,r.top,r.width,r.height]}})()")
            return Image.open(io.BytesIO(await pg.screenshot(clip={'x': r[0]-pad, 'y': r[1]-pad, 'width': r[2]+2*pad, 'height': r[3]+2*pad}))).convert('RGB')
        await pg.evaluate("document.querySelector('.services').scrollIntoView()"); await pg.wait_for_timeout(1200)
        shots.append(await crop('.svc-grid > li:nth-child(2) .svc'))
        await pg.hover('.svc-grid > li:nth-child(2) .svc'); await pg.wait_for_timeout(450)
        shots.append(await crop('.svc-grid > li:nth-child(2) .svc'))
        await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(600)
        shots.append(await crop('[data-chips]', 8))
        await pg.hover('[data-key=tv]'); await pg.wait_for_timeout(450)
        shots.append(await crop('[data-chips]', 8))
        await pg.keyboard.press('Tab'); await pg.keyboard.press('Tab')
        W = max(s.width for s in shots); H = sum(s.height for s in shots)
        out = Image.new('RGB', (W, H), (30, 30, 30)); y = 0
        for s in shots: out.paste(s, (0, y)); y += s.height
        out.save(OUT + 'hover.png'); print(out.size, errs)
        await b.close()
asyncio.run(main())
