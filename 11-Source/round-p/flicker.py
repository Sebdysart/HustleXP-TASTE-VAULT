# Round M item 1: hover and press a smoked button and record every frame (CDP screencast); report the button area's mean
# brightness over time. Round L's sweep shows as a travelling bump; a flicker as a one-frame spike.
# usage: python3 flicker.py <selector> [before]
import sys, asyncio, base64, io
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
from common import *
sel = sys.argv[1]; before = len(sys.argv) > 2 and sys.argv[2] == 'before'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx, pg, errs = await page(b, 1440, 900, 1)
        await pg.goto(BASE + PAGE + ('?compare=before' if before else '')); await pg.wait_for_timeout(1500)
        await pg.add_style_tag(content='.cmp{visibility:hidden}'); await pg.evaluate("document.addEventListener('click', e => { if (e.target.closest('a')) e.preventDefault(); }, true)")
        el = await pg.query_selector(sel); await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(600)
        bb = await el.bounding_box()
        await pg.mouse.move(5, 5); await pg.wait_for_timeout(300)
        cdp = await ctx.new_cdp_session(pg); frames = []
        cdp.on('Page.screencastFrame', lambda f: (frames.append((f['metadata']['timestamp'], f['data'])), asyncio.ensure_future(cdp.send('Page.screencastFrameAck', {'sessionId': f['sessionId']}))))
        await cdp.send('Page.startScreencast', {'format': 'png', 'everyNthFrame': 1})
        await pg.wait_for_timeout(200)
        await pg.mouse.move(bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2, steps=2); await pg.wait_for_timeout(1100)
        await pg.mouse.down(); await pg.wait_for_timeout(250); await pg.mouse.up(); await pg.wait_for_timeout(600)
        await cdp.send('Page.stopScreencast')
        t0 = frames[0][0]; vals = []
        for ts, d in frames:
            im = Image.open(io.BytesIO(base64.b64decode(d))).convert('L')
            sx = im.width / 1440
            c = np.asarray(im.crop((int((bb['x'] - 4) * sx), int((bb['y'] - 4) * sx), int((bb['x'] + bb['width'] + 4) * sx), int((bb['y'] + bb['height'] + 4) * sx))), dtype=float)
            vals.append((round((ts - t0) * 1000), round(c.mean(), 2), round(float(np.percentile(c, 99)), 1)))
        print(('before' if before else 'after '), sel, 'frames', len(vals))
        print('  ms / mean / p99:', ' '.join(f'{t}:{m}/{p}' for t, m, p in vals))
        ms = [m for _, m, _ in vals]; print('  mean range %.2f..%.2f, largest frame-to-frame jump %.2f' % (min(ms), max(ms), max(abs(a - b) for a, b in zip(ms, ms[1:]))))
        await ctx.close(); await b.close()
asyncio.run(main())
