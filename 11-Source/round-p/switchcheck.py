# Round M P1: does the preview's Before/After switch cover page content? At each width, on the first screen and on the last
# screen (the two places a page rests), every 4 px inside the switch is probed with elementsFromPoint: the first thing
# under the switch counts as content if it is text (the point inside a text node's line box), an image or video, or a
# control. A "sweep" through the whole page is reported too (informational: any fixed control passes over content while
# the page scrolls). usage: python3 switchcheck.py [w ...]
import sys, asyncio
from playwright.async_api import async_playwright
from common import *
JS = r'''() => {
  const sw = document.querySelector('[data-cmp]'); if (!sw) return null;
  const R = sw.getBoundingClientRect(); const hits = {};
  const textAt = (e, x, y) => { for (const n of e.childNodes) { if (n.nodeType !== 3 || !n.textContent.trim()) continue;
      const g = document.createRange(); g.selectNodeContents(n);
      for (const r of g.getClientRects()) if (x >= r.left && x <= r.right && y >= r.top && y <= r.bottom) return true; } return false; };
  for (let y = R.top + 2; y < R.bottom - 1; y += 4) for (let x = R.left + 2; x < R.right - 1; x += 4) {
    const under = document.elementsFromPoint(x, y).filter(e => !sw.contains(e) && e !== document.documentElement && e !== document.body);
    if (!under.length) continue;
    const e = under[0]; let kind = null;
    if (e.matches('img, video, picture, canvas, svg, svg *')) kind = 'image';
    else if (e.closest('a, button, input, textarea, select, label')) kind = 'control';
    else if (textAt(e, x, y)) kind = 'text';
    if (kind) { const k = kind + ' ' + (e.closest('[class]') ? e.closest('[class]').className.toString().split(' ')[0] : e.tagName) + ' "' + (e.textContent || e.alt || '').trim().slice(0, 24) + '"'; hits[k] = (hits[k] || 0) + 1; }
  }
  return { rect: [Math.round(R.left), Math.round(R.top), Math.round(R.right), Math.round(R.bottom)], hits };
}'''
async def main(ws):
    bad = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in ws:
            h = 844 if w < 500 else 900
            ctx, pg, errs = await page(b, w, h, 1, rm='reduce'); await pg.goto(BASE + PAGE + '?poster'); await pg.wait_for_timeout(600)
            first = await pg.evaluate(JS)
            H = await pg.evaluate('document.documentElement.scrollHeight')
            swept = covered = 0
            for y in range(0, H, 120):
                await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(15)
                r = await pg.evaluate(JS); swept += 1; covered += bool(r['hits'])
            await pg.evaluate(f'scrollTo(0,{H})'); await pg.wait_for_timeout(200)
            last = await pg.evaluate(JS)
            n = len(first['hits']) + len(last['hits']); bad += n
            print(f"{w}: switch at {first['rect']}  first screen {first['hits'] or 'clear'}  last screen {last['hits'] or 'clear'}  "
                  f"sweep: over content at {covered}/{swept} scroll positions  console {errs}")
            await ctx.close()
        await b.close()
    print('TOTAL first/last-screen overlaps', bad)
asyncio.run(main([int(x) for x in sys.argv[1:]] or [390, 768, 1024, 1280, 1440]))
