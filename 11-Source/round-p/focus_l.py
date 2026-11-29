# keyboard: every tab stop, its visible ring (outline on itself, its face span, or its focus-within wrapper)
import asyncio
from playwright.async_api import async_playwright
from common import *
JS = r'''(()=>{const e=document.activeElement; const r=e.getBoundingClientRect();
 const ring = el => { if(!el) return null; const c=getComputedStyle(el); return c.outlineStyle!=='none' && parseFloat(c.outlineWidth)>=2 ? c.outlineWidth+' '+c.outlineColor : null; };
 const r1 = ring(e) || ring(e.querySelector(':scope > span')) || ring(e.closest('.ask-pill, .composer'));
 return [e.tagName, (e.getAttribute('aria-label')||e.textContent||e.placeholder||'').trim().replace(/\s+/g,' ').slice(0,28), r1, Math.round(r.width), Math.round(r.height)]})()'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w, h in [(1440, 900), (390, 844)]:
            ctx, pg, errs = await page(b, w, h, 1); await pg.goto(BASE + PAGE); await pg.wait_for_timeout(900)
            seen = []; bad = []
            for i in range(160):
                await pg.keyboard.press('Tab'); await pg.wait_for_timeout(25)
                d = await pg.evaluate(JS)
                if d[0] == 'BODY': break
                seen.append(d)
                if not d[2]: bad.append(d)
            print(w, 'tab stops', len(seen), 'without a 2px ring:', bad, 'errors', errs)
            for s in seen[-5:]: print("    ", s)
            await ctx.close()
        await b.close()
asyncio.run(main())
