# video behaviour: plays on screen only, pause control, lazy people-band sources, reduced motion = poster only, chip switch
import asyncio
from playwright.async_api import async_playwright
from common import *
ST = "[...document.querySelectorAll('.vid')].map(v=>({c:v.currentSrc.split('/').pop(), t:+v.currentTime.toFixed(2), p:v.paused, rs:v.readyState, lbl:v.getAttribute('aria-label').slice(0,24)}))"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        ctx, pg, errs = await page(b, 1440, 900, 1)
        req = []; pg.on('request', lambda r: req.append(r.url.split('/')[-1]) if '/video/' in r.url else None)
        await pg.goto(BASE + PAGE); await pg.wait_for_timeout(2500)
        print('load', await pg.evaluate(ST)); print('requests at load', req)
        op = "(()=>{const b=document.querySelector('[data-hero-media] [data-vctl]'); return [getComputedStyle(b).opacity, getComputedStyle(b).pointerEvents, b.matches(':focus-visible')]})()"
        print('control at rest', await pg.evaluate(op))
        await pg.hover('[data-hero-media]'); await pg.wait_for_timeout(200); print('control on hover', await pg.evaluate(op))
        for _ in range(20):
            await pg.keyboard.press('Tab')
            if await pg.evaluate("document.activeElement.matches('[data-hero-media] [data-vctl]')"): break
        await pg.wait_for_timeout(250); print('control on keyboard focus', await pg.evaluate(op))
        r = await pg.evaluate("(()=>{const b=document.querySelector('[data-hero-media]').getBoundingClientRect(); return [b.left,b.top,b.width]})()")
        await pg.screenshot(path=OUT+'vctl-focus.png', clip={'x': r[0] + r[2] - 120, 'y': r[1], 'width': 120, 'height': 90})
        await pg.keyboard.press('Enter'); await pg.wait_for_timeout(600)
        print('after pause', await pg.evaluate(ST), await pg.get_attribute('[data-hero-media] [data-vctl]', 'aria-label'))
        await pg.keyboard.press('Enter'); await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('.people').scrollIntoView()"); await pg.wait_for_timeout(2500)
        print('people on screen', await pg.evaluate(ST)); print('requests', req)
        await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(500)
        await pg.click('[data-chips] [data-key=cleaning]'); await pg.wait_for_timeout(2500)
        print('after chip', await pg.evaluate(ST))
        await pg.wait_for_timeout(5500)
        print('cleaning after 8 s (plays once, holds)', await pg.evaluate("[...document.querySelectorAll('[data-hero-media] .vid')].map(v=>[v.currentSrc.split('/').pop(), v.loop, v.ended, +v.currentTime.toFixed(2), +v.duration.toFixed(2), v.poster.split('/').pop()])"))
        await pg.evaluate("scrollTo(0,1600)"); await pg.wait_for_timeout(400); await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(800)
        print('after scrolling away and back (still holding)', await pg.evaluate("[...document.querySelectorAll('[data-hero-media] .vid')].map(v=>[v.ended, v.paused, +v.currentTime.toFixed(2)])"))
        await pg.click('[data-chips] [data-key=gutters]'); await pg.wait_for_timeout(7000)
        print('back to gutters after 7 s (plays once, holds)', await pg.evaluate("[...document.querySelectorAll('[data-hero-media] .vid')].map(v=>[v.currentSrc.split('/').pop(), v.loop, v.ended, +v.currentTime.toFixed(2), +v.duration.toFixed(2), v.poster.split('/').pop()])"), 'errs', errs)
        await ctx.close()
        ctx, pg, errs = await page(b, 1440, 900, 1, rm='reduce')
        req = []; pg.on('request', lambda r: req.append(r.url.split('/')[-1]) if '/video/' in r.url else None)
        await pg.goto(BASE + PAGE); await pg.wait_for_timeout(1500)
        await pg.evaluate("document.querySelector('.people').scrollIntoView()"); await pg.wait_for_timeout(1000)
        print('reduced', await pg.evaluate(ST), 'requests', req, 'ctl visible', await pg.evaluate("getComputedStyle(document.querySelector('[data-vctl]')).display"))
        await ctx.close(); await b.close()
asyncio.run(main())
