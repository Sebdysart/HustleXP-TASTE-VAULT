# L2 hygiene at 390/768/1024/1280/1440: horizontal scroll, interactive targets under 44 px, console errors (normal motion,
# scrolled through so the montage arms and the reveals run), and reduced motion (no video requests, no Motion styles left).
import asyncio
from playwright.async_api import async_playwright
from common import *
SMALL = """[...document.querySelectorAll('a,button,input,textarea,[tabindex]')].filter(e=>{const r=e.getBoundingClientRect(); const cs=getComputedStyle(e);
  if(!(r.width>0&&r.height>0) || e.closest('[hidden]') || cs.visibility==='hidden' || e.classList.contains('sr-only')) return false;
  if(e.matches('.vctl') ) return false;
  // a 40 px face inside a 44 px hit area (nav button) counts by its hit area
  return (r.height<44||r.width<44) && !(e.matches('.ask-pill input'))}).map(e=>[e.tagName,e.className.split(' ')[0],(e.getAttribute('aria-label')||e.textContent||e.placeholder||'').trim().slice(0,24),Math.round(e.getBoundingClientRect().width),Math.round(e.getBoundingClientRect().height)])"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        for w, h in [(390, 844), (768, 900), (1024, 900), (1280, 900), (1440, 900)]:
            ctx, pg, errs = await page(b, w, h, 1)
            await pg.goto(BASE + PAGE); await pg.wait_for_timeout(1200)
            H = await pg.evaluate('document.documentElement.scrollHeight')
            for y in range(0, H, 400): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(60)
            await pg.wait_for_timeout(1200)
            sw = await pg.evaluate('[document.documentElement.scrollWidth, document.body.scrollWidth, innerWidth]')
            small = await pg.evaluate(SMALL)
            print(f'{w}: scrollWidth {sw}  small targets {small}  console {errs}')
            await ctx.close()
        ctx, pg, errs = await page(b, 1440, 900, 1, rm='reduce')
        req = []; pg.on('request', lambda r: req.append(r.url.split('/')[-1]) if '/video/' in r.url else None)
        await pg.goto(BASE + PAGE); await pg.wait_for_timeout(1000)
        H = await pg.evaluate('document.documentElement.scrollHeight')
        for y in range(0, H, 500): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(50)
        await pg.wait_for_timeout(800)
        st = await pg.evaluate("""({motionStyles: document.querySelectorAll('main [style*="opacity"], main [style*="transform"]').length,
           state: document.getElementById('stage').dataset.state, hidden: [...document.querySelectorAll('main *')].filter(e=>+getComputedStyle(e).opacity===0 && !e.closest('[hidden]') && !e.matches('.vctl, .scroll, .hiw-think, .hiw-think *, .q-sel, .q-sel *, .ask-ex, .ask-ex *')).map(e=>e.className).slice(0,8),
           ctl: getComputedStyle(document.querySelector('[data-vctl]')).display})""")
        print('reduced motion:', 'video files requested', [r for r in req if r.endswith(('.mp4', '.webm'))], st, 'console', errs)
        await ctx.close(); await b.close()
asyncio.run(main())
