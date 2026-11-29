# Round N: the icon contact sheet (icons-sheet.png): each icon at 20, 24 and 32 px on the canvas and on the card surface,
# at 1x, plus a 4x zoom of the 24 px drawing on its grid. usage: python3 icons/sheet.py [out.png]
import asyncio, sys, re
from playwright.async_api import async_playwright
SPR = open('/home/claude/north-star/work-full-n/icons/sprite.svg').read()
CSS = open('/home/claude/north-star/work-full-n/icons/icons.css').read()
NAMES = [('reviewed', 'Quote reviewed'), ('insured', 'Insured business'), ('price', 'See the price first'),
         ('local', 'Local to the Eastside'), ('neighbors', 'Recommended by neighbors'), ('rec', 'Source: Nextdoor')]
out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/north-star/work-full-n/icons-sheet.png'
def ic(n, s): return f'<svg class="hx-ic" width="{s}" height="{s}" aria-hidden="true"><use href="#hx-i-{n}"/></svg>'
rows = ''.join(f'''<tr><td class="nm">{t}<small>hx-i-{n}</small></td>
  <td class="cv">{ic(n,20)}{ic(n,24)}{ic(n,32)}</td><td class="cd">{ic(n,20)}{ic(n,24)}{ic(n,32)}</td>
  <td class="zm"><div class="grid">{ic(n,96)}</div></td></tr>''' for n, t in NAMES)
HTML = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: Manrope; src: url(file:///home/claude/vault-new/assets/fonts/manrope-variable.ttf); font-weight: 200 800; }}
{CSS}
body {{ margin: 0; padding: 28px 32px; background: #07060b; color: #f5f4f2; font: 500 14px/1.4 Manrope, system-ui; }}
h1 {{ margin: 0 0 4px; font-size: 20px; font-weight: 650; }} p {{ margin: 0 0 18px; color: #b5afbd; font-size: 13px; }}
table {{ border-collapse: collapse; }} td {{ padding: 10px 18px; border-top: 1px solid rgba(255,255,255,.08); vertical-align: middle; }}
th {{ text-align: left; padding: 0 18px 8px; font-size: 12px; font-weight: 600; color: #b5afbd; }}
.nm {{ width: 210px; font-weight: 600; }} .nm small {{ display: block; color: #8f899a; font-weight: 500; font-size: 12px; }}
.cv, .cd {{ white-space: nowrap; }} .cv svg, .cd svg {{ margin-right: 18px; vertical-align: middle; }}
.cd {{ background: linear-gradient(155deg, #211633 0%, #120f1b 42%, #0d0c12 100%); }}
.grid {{ width: 96px; height: 96px; background-image: linear-gradient(rgba(255,255,255,.06) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.06) 1px, transparent 1px); background-size: 4px 4px; outline: 1px solid rgba(255,255,255,.12); }}
</style></head><body>{SPR}<h1>HustleXP trust icons</h1><p>24 px grid, 1.75 px line in the mark's lavender (#E6B6FB), one violet face (#7D22F7) cut on the bolt's slant. Sizes 20, 24, 32 at 1x; the 4x column is the 24 px drawing on its grid. Used in the Nextdoor section (A and B).</p>
<table><tr><th>Icon</th><th>On the canvas #07060B</th><th>On a card surface</th><th>24 px drawing, 4x</th></tr>{rows}</table></body></html>'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--force-color-profile=srgb', '--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 900, 'height': 400}, device_scale_factor=1)
        await pg.set_content(HTML); await pg.wait_for_timeout(300)
        await pg.screenshot(path=out, full_page=True)
        await pg.set_viewport_size({'width': 900, 'height': 400})
        pg2 = await b.new_page(viewport={'width': 900, 'height': 400}, device_scale_factor=2)
        await pg2.set_content(HTML); await pg2.wait_for_timeout(300)
        await pg2.screenshot(path=out.replace('.png', '@2x.png'), full_page=True)
        await b.close()
asyncio.run(main()); print(out)
