# Hero stage at every width 960-1440 in 20 px steps (?poster = the resting state). Geometry + one contact sheet.
import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image
from common import *
WS = list(range(960, 1441, 20))
async def main(tag):
    rows = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx, pg, errs = await page(b, 1440, 900, 1)
        await pg.goto(BASE + PAGE + '?poster'); await pg.wait_for_timeout(900)
        for w in WS:
            await pg.set_viewport_size({'width': w, 'height': 900}); await pg.wait_for_timeout(350)
            g = await pg.evaluate('''(()=>{const r=s=>{const e=document.querySelector(s); if(!e) return null; const b=e.getBoundingClientRect(); return [Math.round(b.left),Math.round(b.top+scrollY),Math.round(b.right),Math.round(b.bottom+scrollY)]};
              const sc=document.querySelector('[data-scroll]');
              return {stage:r('#stage'),field:r('.field'),photo:r('.photo'),panel:r('.panel'),sheet:r('.sheet'),note:r('.stage-note'),h1:r('#hero-h'),area:r('.hero .area'),
                over: sc.scrollHeight-sc.clientHeight, sw: document.documentElement.scrollWidth}})()''')
            st = g['stage']
            await pg.screenshot(path=f'/tmp/sw-{w}.png', clip={'x': 0, 'y': 0, 'width': w, 'height': st[3] + 40}, full_page=True)
            rows.append((w, g))
            p_, s_, f_ = g['panel'], g['sheet'], g['field']
            print(w, 'stage', st, 'field', f_, 'photo', g['photo'], 'panel', p_, 'sheet', s_, 'chat-overflow', g['over'], 'sw', g['sw'],
                  'panel-sheet overlap' if (p_[2] > s_[0] and p_[3] > s_[1]) else '')
        await b.close()
    # contact sheet: 5 columns, each scaled to 360 wide
    ims = [Image.open(f'/tmp/sw-{w}.png') for w, _ in rows]
    cw = 360; ims = [im.resize((cw, round(im.height * cw / im.width))) for im in ims]
    H = max(im.height for im in ims); cols = 5
    out = Image.new('RGB', (cw * cols, H * ((len(ims) + cols - 1) // cols)), (40, 40, 40))
    for i, im in enumerate(ims): out.paste(im, ((i % cols) * cw, (i // cols) * H))
    out.save(f'{OUT}{tag}-sweep.png')
asyncio.run(main(sys.argv[1]))
