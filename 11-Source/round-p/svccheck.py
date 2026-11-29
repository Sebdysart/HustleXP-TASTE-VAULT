# Round M item 2: are the service characters whole? For every tile at every width, the figure's own pixels (the art's
# alpha, scaled to the rendered box) are tested against the tile's clip (its padding box, rounded corners included) and
# against the tile's text and arrow. Reports pixels clipped per side, the figure's margins, and overlaps.
# usage: python3 svccheck.py [w0 w1 step | w ...]      env PAGE=/09-Prototypes/north-star-v2/l/index.html to test round L
#        add "before" as the first argument to load ?compare=before
import sys, asyncio, os
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
from common import *
ART = '/home/claude/vault-new/assets/characters/'
CUT = {'08-renovator'}          # art with a hard crop at its foot: a cut on the tile's bottom edge is by design
JS = r'''() => [...document.querySelectorAll('.svc')].map(t => {
  const r = t.getBoundingClientRect(), cs = getComputedStyle(t), im = t.querySelector('img'), ir = im.getBoundingClientRect();
  const rects = sel => [...t.querySelectorAll(sel)].filter(e => getComputedStyle(e).display !== 'none').flatMap(e => {
    if (e.matches('.svc-go')) { const b = e.getBoundingClientRect(); return b.width ? [[b.left, b.top, b.right, b.bottom]] : []; }
    const g = document.createRange(); g.selectNodeContents(e); return [...g.getClientRects()].map(b => [b.left, b.top, b.right, b.bottom]); });
  return { name: t.querySelector('h3').textContent, art: im.getAttribute('src').split('/').pop().replace('.webp', ''),
    tile: [r.left, r.top, r.right, r.bottom], bw: parseFloat(cs.borderTopWidth), rad: parseFloat(cs.borderTopLeftRadius),
    img: [ir.left, ir.top, ir.width, ir.height], text: rects('h3, .svc-d, .svc-go') };
})'''
masks = {}
def mask(art, w, h):
    k = (art, round(w), round(h))
    if k not in masks:
        a = Image.open(ART + art + '.webp').convert('RGBA').getchannel('A').resize((max(1, round(w)), max(1, round(h))), Image.BILINEAR)
        masks[k] = np.asarray(a) > 40
    return masks[k]
def check(t):
    m = mask(t['art'], t['img'][2], t['img'][3]); ys, xs = np.nonzero(m)
    X = xs + t['img'][0]; Y = ys + t['img'][1]
    l, tp, r, b = t['tile']; bw = t['bw']; L, T, R, B = l + bw, tp + bw, r - bw, b - bw; rad = max(0, t['rad'] - bw)
    out = {'top': int((Y < T).sum()), 'left': int((X < L).sum()), 'right': int((X >= R).sum()), 'bottom': int((Y >= B).sum())}
    inside = (X >= L) & (X < R) & (Y >= T) & (Y < B)
    corner = 0
    for cx, cy, sx, sy in [(L + rad, T + rad, -1, -1), (R - rad, T + rad, 1, -1), (L + rad, B - rad, -1, 1), (R - rad, B - rad, 1, 1)]:
        sel = inside & ((X - cx) * sx > 0) & ((Y - cy) * sy > 0)
        corner += int((((X[sel] - cx) ** 2 + (Y[sel] - cy) ** 2) > rad ** 2).sum())
    out['corner'] = corner
    over = 0; gap = 999
    for x0, y0, x1, y1 in t['text']:
        over += int(((X >= x0) & (X < x1) & (Y >= y0) & (Y < y1)).sum())
        rows = (Y >= y0 - 4) & (Y < y1 + 4)      # the text's line box, 4 px of air above and below
        if rows.any():
            dx = np.where(X[rows] >= x1, X[rows] - x1, np.where(X[rows] < x0, x0 - X[rows], 0))
            gap = min(gap, float(dx.min()))
    marg_gap = gap
    marg = dict(top=round(Y.min() - T, 1), bottom=round(B - 1 - Y.max(), 1), left=round(X.min() - L, 1), right=round(R - 1 - X.max(), 1), text=round(marg_gap, 1))
    return out, over, marg
async def main(ws, before):
    bad = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx, pg, errs = await page(b, ws[0], 900, 1, rm='reduce')
        for w in ws:
            await pg.set_viewport_size({'width': w, 'height': 900})
            await pg.goto(BASE + PAGE + '?poster' + ('&compare=before' if before else '')); await pg.wait_for_timeout(250)
            tiles = await pg.evaluate(JS)
            line = []
            for t in tiles:
                out, over, marg = check(t)
                cut = {k: v for k, v in out.items() if v and not (k == 'bottom' and t['art'] in CUT)}
                if cut or over:
                    bad += 1; line.append(f"  {t['name']}: clipped {cut} text-overlap {over}px margins {marg}")
            mins = {}
            for t in tiles:
                _, _, marg = check(t)
                for k, v in marg.items():
                    if t['art'] in CUT and k == 'bottom': continue
                    mins[k] = min(mins.get(k, 99), v)
            print(w, 'tiles', len(tiles), 'problems', len(line), 'smallest margins', mins)
            for x in line: print(x)
        await ctx.close(); await b.close()
    print('TOTAL problems', bad)
a = sys.argv[1:]
before = bool(a) and a[0] == 'before'
if before: a = a[1:]
a = [int(x) for x in a]
ws = list(range(a[0], a[1] + 1, a[2])) if len(a) == 3 else (a or [390, 768, 1024, 1280, 1440])
asyncio.run(main(ws, before))
