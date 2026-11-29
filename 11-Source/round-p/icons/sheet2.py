# Round N2: the icon contact sheet (icons-sheet.png, and @2x). Each icon's own drawings at 20, 24 and 32 px on the
# canvas and on a card surface at 1x, then the same 1x pixels magnified 4x (nearest neighbour, so the grid snapping can
# be judged), and the 2x rendering. Sizes the page uses are underlined. usage: python3 icons/sheet2.py [out.png]
import asyncio, base64, io, sys
from PIL import Image
from playwright.async_api import async_playwright
D = '/home/claude/north-star/work-full-n/icons/'
SPR = open(D + 'sprite.svg').read()
NAMES = [('reviewed', 'Quote reviewed', 24), ('insured', 'Insured business', 24), ('price', 'See the price first', 24),
         ('local', 'Local to the Eastside', None), ('neighbors', 'Recommended by neighbors', 32), ('rec', 'Source: Nextdoor', 20)]
out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/north-star/work-full-n/icons-sheet.png'
def ic(n, s): return f'<svg class="hx-ic" width="{s}" height="{s}" aria-hidden="true"><use href="#hx-i-{n}-{s}"/></svg>'
STRIP = '''<!doctype html><html><body style="margin:0;background:#07060b"><style>.hx-sprite{{position:absolute;width:0;height:0;overflow:hidden}} .hx-ic{{display:block;overflow:visible}}</style>{spr}<div style="display:flex">{cells}</div></body></html>'''
async def strips(b):
    """1x and 2x renders of each icon at 20/24/32, each in a 40 px cell on the canvas."""
    res = {}
    for dpr in (1, 2):
        pg = await b.new_page(viewport={'width': 120, 'height': 40}, device_scale_factor=dpr)
        for n, _, _ in NAMES:
            cells = ''.join(f'<div style="width:40px;height:40px;display:grid;place-items:center">{ic(n, s)}</div>' for s in (20, 24, 32))
            await pg.set_content(STRIP.format(spr=SPR, cells=cells)); await pg.wait_for_timeout(80)
            res[(n, dpr)] = base64.b64encode(await pg.screenshot()).decode()
        await pg.close()
    return res
def html(st):
    rows = ''.join(f'''<tr><td class="nm">{t}<small>hx-i-{n}-{{20,24,32}}{f" · page: {u} px" if u else " · not on the page yet"}</small></td>
      <td class="cv">{''.join(f'<span class="{"u" if s == u else ""}">{ic(n, s)}</span>' for s in (20, 24, 32))}</td>
      <td class="cd">{''.join(f'<span class="{"u" if s == u else ""}">{ic(n, s)}</span>' for s in (20, 24, 32))}</td>
      <td class="zm"><img src="data:image/png;base64,{st[(n, 1)]}" width="480" height="160"></td>
      <td class="z2"><img src="data:image/png;base64,{st[(n, 2)]}" width="240" height="80"></td></tr>''' for n, t, u in NAMES)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: Manrope; src: url(file:///home/claude/vault-new/assets/fonts/manrope-variable.ttf); font-weight: 200 800; }}
.hx-sprite {{ position: absolute; width: 0; height: 0; overflow: hidden; }} .hx-ic {{ display: inline-block; vertical-align: middle; overflow: visible; }}
body {{ margin: 0; padding: 28px 32px; background: #07060b; color: #f5f4f2; font: 500 14px/1.4 Manrope, system-ui; }}
h1 {{ margin: 0 0 4px; font-size: 20px; font-weight: 650; }} p {{ margin: 0 0 18px; max-width: 980px; color: #b5afbd; font-size: 13px; }}
table {{ border-collapse: collapse; }} td {{ padding: 10px 16px; border-top: 1px solid rgba(255,255,255,.08); vertical-align: middle; }}
th {{ text-align: left; padding: 0 16px 8px; font-size: 12px; font-weight: 600; color: #b5afbd; }}
.nm {{ min-width: 230px; white-space: nowrap; font-weight: 600; }} .nm small {{ display: block; color: #8f899a; font-weight: 500; font-size: 12px; }}
.cv, .cd {{ white-space: nowrap; }} .cv span, .cd span {{ display: inline-grid; place-items: center; width: 40px; height: 44px; margin-right: 6px; border-bottom: 2px solid transparent; }}
.cv span.u, .cd span.u {{ border-bottom-color: #8f899a; }}
.cd {{ background: linear-gradient(155deg, #211633 0%, #120f1b 42%, #0d0c12 100%); }}
.zm img {{ display: block; image-rendering: pixelated; }} .z2 img {{ display: block; }}
</style></head><body>{SPR}<h1>HustleXP trust icons, round N2</h1><p>One drawing per size (20, 24, 32), a 2 px line in the mark's lavender (#E6B6FB) on whole pixels, one violet face (#7D22F7) cut on the bolt's 62-degree slant; where a line crosses the face, the face steps back. Insured: the shield's own face is the plane, the bolt cut out of it. Neighbors: one object, a house that speaks. Underlined: the size the page uses.</p>
<table><tr><th>Icon</th><th>1x on the canvas #07060B</th><th>1x on a card surface</th><th>the 1x pixels, magnified 4x</th><th>2x screen</th></tr>{rows}</table></body></html>'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--force-color-profile=srgb', '--allow-file-access-from-files'])
        st = await strips(b)
        H = html(st)
        for dpr, fn in ((1, out), (2, out.replace('.png', '@2x.png'))):
            pg = await b.new_page(viewport={'width': 1300, 'height': 400}, device_scale_factor=dpr)
            await pg.set_content(H); await pg.wait_for_timeout(300)
            await pg.screenshot(path=fn, full_page=True); await pg.close()
        await b.close()
asyncio.run(main()); print(out)
