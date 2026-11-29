# section screenshots of the M build (After or Before). usage: python3 secshot.py <selector> <name> [before] w ...
import sys, asyncio
from playwright.async_api import async_playwright
from common import *
sel, name = sys.argv[1], sys.argv[2]; a = sys.argv[3:]
before = bool(a) and a[0] == 'before'
if before: a = a[1:]
ws = [int(x) for x in a] or [1440, 390]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in ws:
            ctx, pg, errs = await page(b, w, 900 if w > 500 else 844, 1, rm='reduce')
            await pg.goto(BASE + PAGE + '?poster' + ('&compare=before' if before else '')); await pg.wait_for_timeout(500)
            await pg.add_style_tag(content='.nav{position:relative !important} .cmp{visibility:hidden !important}')
            await pg.evaluate("document.fonts.ready")
            el = await pg.query_selector(sel); await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(300)
            await el.screenshot(path=f'{OUT}{name}-{w}{"-before" if before else ""}.png')
            print(w, 'saved', errs[:2]); await ctx.close()
        await b.close()
asyncio.run(main())
