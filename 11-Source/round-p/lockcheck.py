# Locked-section check (FAQ, footer). The k1 baseline was captured at 22:55, before K.1's last edit (22:56) put "gutter
# cleaning" into the first FAQ answer, so the reference here is the shipped K.1 build rendered now. The L build is also
# rendered with its FAQ snapped to a whole-pixel y (the same fractional offset K.1 has), which removes the sub-pixel
# anti-aliasing speckle that the different page height above causes; what remains is the type swap.
import asyncio, sys, io, json
from pathlib import Path
from PIL import Image
sys.path.insert(0, '/home/claude/north-star/tools')
import regress
from playwright.async_api import async_playwright
OUT = Path('/home/claude/north-star/work-full-l/shots/lock')
async def grab(path, w, snap_to=None):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=regress.CHROME, args=['--hide-scrollbars', '--force-color-profile=srgb'])
        h = regress.HEIGHTS.get(w, 900)
        ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1, reduced_motion='reduce')
        await ctx.route(regress.BASE + '/**', regress.serve)
        pg = await ctx.new_page(); await pg.goto(regress.page_url(path), wait_until='load'); await pg.wait_for_timeout(400)
        H = await pg.evaluate('document.documentElement.scrollHeight')
        for y in range(0, H, int(h * 0.8)): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(40)
        await pg.evaluate(regress.SETTLE_JS); await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(300)
        top = await pg.evaluate("document.querySelector('.faq').getBoundingClientRect().top + scrollY")
        if snap_to is not None:
            d = (snap_to - top) % 1
            await pg.add_style_tag(content=f'.biz-wrap {{ padding-bottom: {d:.4f}px; }}'); await pg.wait_for_timeout(200)
            top = await pg.evaluate("document.querySelector('.faq').getBoundingClientRect().top + scrollY")
        secs = {k: await pg.evaluate(f"(()=>{{const r=document.querySelector('{sel}').getBoundingClientRect(); return [Math.round(r.top+scrollY), Math.round(r.bottom+scrollY)]}})()") for k, sel in [('faq', '.faq'), ('footer', '.site-foot')]}
        full = Image.open(io.BytesIO(await pg.screenshot(full_page=True, animations='disabled'))).convert('RGB')
        await b.close()
        return top, {k: full.crop((0, a, full.width, z)) for k, (a, z) in secs.items()}
async def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for w in [1440, 1280, 1024, 768, 390]:
        t0, ref = await grab('/home/claude/vault-new/09-Prototypes/north-star-v2/k1/index.html', w)
        t1, new = await grab('/home/claude/vault-new/09-Prototypes/north-star-v2/l/index.html', w, snap_to=t0)
        for k in ref:
            ref[k].save(OUT / f'{k}-{w}-k1.png'); new[k].save(OUT / f'{k}-{w}-l.png')
            pct, a, b, mask = regress.diff(OUT / f'{k}-{w}-k1.png', OUT / f'{k}-{w}-l.png', 16)
            regress.side_by_side(a, b, mask, OUT / f'{k}-{w}-side.png', f'{k} @ {w}: {pct:.2f}%')
            print(f'{k:7} {w:5}  k1 top frac {t0 % 1:.3f}  l top frac {t1 % 1:.3f}  changed {pct:5.2f}%  sizes {a.size} {b.size}')
asyncio.run(main())
