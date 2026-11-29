import asyncio, mimetypes, pathlib
from playwright.async_api import async_playwright
ROOT = pathlib.Path('/home/claude/vault-new')
OUT = pathlib.Path('/home/claude/north-star/work-full-l/judge')
SECTIONS = [('hero','section.hero'),('services','#services'),('howitworks','#how'),('media','section.people'),
            ('trust','section.trust'),('nextdoor','section.nd'),('business','#business'),('faq','section.faq'),('footer','footer.site-foot')]
async def handle(route):
    url = route.request.url
    if url.startswith('http://site.local/'):
        p = url.split('http://site.local/',1)[1].split('?')[0].split('#')[0] or 'x'
        f = ROOT / p
        if f.is_file():
            ct = mimetypes.guess_type(str(f))[0] or 'application/octet-stream'
            if f.suffix == '.woff2': ct='font/woff2'
            if f.suffix == '.webp': ct='image/webp'
            return await route.fulfill(status=200, body=f.read_bytes(), headers={'content-type': ct})
        print('404',p); return await route.fulfill(status=404, body='')
    print('ext',url[:80]); return await route.abort()
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        for w in (1440, 390):
            ctx = await b.new_context(viewport={'width': w, 'height': 900}, device_scale_factor=1)
            pg = await ctx.new_page()
            await pg.route('**/*', handle)
            await pg.goto('http://site.local/09-Prototypes/north-star-v2/l/index.html?poster', wait_until='load')
            # scroll through to trigger lazy loads
            h = await pg.evaluate('document.documentElement.scrollHeight')
            for y in range(0, h, 600):
                await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(120)
            await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(1500)
            await pg.evaluate('document.fonts.ready')
            for name, sel in SECTIONS:
                el = pg.locator(sel).first
                box = await pg.evaluate('''(s)=>{const e=document.querySelector(s);const r=e.getBoundingClientRect();return {x:r.left+scrollX,y:r.top+scrollY,w:r.width,h:r.height}}''', sel)
                y0 = 0 if name=='hero' else box['y']
                hh = box['y']+box['h']-y0
                await pg.screenshot(path=str(OUT/f'hx-{name}-{w}.png'), full_page=True,
                                    clip={'x':0,'y':y0,'width':w,'height':min(hh, 6000)})
                print(name, w, round(y0), round(hh))
            await ctx.close()
        await b.close()
asyncio.run(main())
