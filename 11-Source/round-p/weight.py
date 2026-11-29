# page weight: bytes the browser fetches at load (first screen) and after scrolling the whole page (1440 and 390)
import asyncio, os
from playwright.async_api import async_playwright
from common import *
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        for w, h in [(1440, 900), (390, 844)]:
            ctx, pg, errs = await page(b, w, h, 1)
            seen = {}
            def on(r):
                u = urllib.parse.unquote(urllib.parse.urlparse(r.url).path)
                fp = os.path.realpath(os.path.join(ROOT, u.lstrip('/')))
                if os.path.isfile(fp): seen[u] = os.path.getsize(fp)
            pg.on('request', on)
            await pg.goto(BASE + PAGE); await pg.wait_for_timeout(2500)
            first = sum(seen.values())
            H = await pg.evaluate('document.body.scrollHeight')
            for y in range(0, H, 300): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(120)
            await pg.wait_for_timeout(1500)
            tot = sum(seen.values())
            print(w, f'first screen {first/1e6:.2f} MB, whole page {tot/1e6:.2f} MB, {len(seen)} files')
            for k, v in sorted(seen.items(), key=lambda x: -x[1])[:8]: print('   ', k.split('/')[-1], v // 1024, 'KB')
            await ctx.close()
        await b.close()
asyncio.run(main())
