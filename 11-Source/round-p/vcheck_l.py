# video behaviour (round L): every hero clip loops (never ends), the montage arms only near the view and picks 4:5 on
# phones, the control is keyboard-only, reduced motion = posters and no video requests
import asyncio
from playwright.async_api import async_playwright
from common import *
ST = "[...document.querySelectorAll('.vid')].map(v=>({c:v.currentSrc.split('/').pop(), t:+v.currentTime.toFixed(2), d:+(v.duration||0).toFixed(2), loop:v.loop, ended:v.ended, p:v.paused}))"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        for w, h in [(1440, 900), (390, 844)]:
            ctx, pg, errs = await page(b, w, h, 1)
            req = []; pg.on('request', lambda r: req.append(r.url.split('/')[-1]) if '/video/' in r.url else None)
            await pg.goto(BASE + PAGE); await pg.wait_for_timeout(1500)
            print(w, 'load', await pg.evaluate(ST), 'requests', req)
            await pg.wait_for_timeout(5000)
            print(w, 'after 6.5 s (the gutter loop is 2.77 s)', await pg.evaluate(ST))
            if w > 1000:
                for k in ['cleaning', 'faucet', 'tv']:
                    await pg.click(f'[data-chips] [data-key={k}]'); await pg.wait_for_timeout(7000)
                    print('  chip', k, 'after 7 s', await pg.evaluate("[...document.querySelectorAll('[data-hero-media] .vid')].map(v=>[v.currentSrc.split('/').pop(), v.loop, v.ended, v.paused, +v.currentTime.toFixed(2), +v.duration.toFixed(2)])"))
            top = await pg.evaluate("document.querySelector('[data-ppl]').getBoundingClientRect().top + scrollY")
            await pg.evaluate(f'scrollTo(0,{top - h - 900})'); await pg.wait_for_timeout(600)
            print(w, 'band 900 px below the view: montage requested?', [r for r in req if 'montage' in r and r.endswith(('webm','mp4'))])
            await pg.evaluate(f'scrollTo(0,{top - h - 300})'); await pg.wait_for_timeout(800)
            print(w, 'band 300 px below the view: montage requested?', [r for r in req if 'montage' in r and r.endswith(('webm','mp4'))])
            await pg.evaluate(f'scrollTo(0,{top - 100})'); await pg.wait_for_timeout(19000)
            print(w, 'montage on screen 19 s (16 s loop)', await pg.evaluate("(()=>{const v=document.querySelector('[data-ppl] .vid'); return [v.currentSrc.split('/').pop(), v.loop, v.ended, v.paused, +v.currentTime.toFixed(2), +v.duration.toFixed(2), v.poster.split('/').pop(), getComputedStyle(v).transform]})()"), 'errs', errs)
            await ctx.close()
        ctx, pg, errs = await page(b, 1440, 900, 1, rm='reduce')
        req = []; pg.on('request', lambda r: req.append(r.url.split('/')[-1]) if '/video/' in r.url else None)
        await pg.goto(BASE + PAGE); await pg.wait_for_timeout(1200)
        await pg.evaluate("document.querySelector('.people').scrollIntoView()"); await pg.wait_for_timeout(1200)
        print('reduced', await pg.evaluate(ST), 'requests', req, 'ctl', await pg.evaluate("getComputedStyle(document.querySelector('[data-vctl]')).display"),
              'inline styles from Motion:', await pg.evaluate("document.querySelectorAll('[style*=\"opacity\"], [style*=\"transform\"]').length"), errs)
        await ctx.close(); await b.close()
asyncio.run(main())
