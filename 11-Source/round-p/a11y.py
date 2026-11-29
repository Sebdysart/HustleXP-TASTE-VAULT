import asyncio
from playwright.async_api import async_playwright
from common import *
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx,pg,errs=await page(b,1440,900,1); await pg.goto(BASE+PAGE); await pg.wait_for_timeout(800)
        seq=[]
        for i in range(70):
            await pg.keyboard.press('Tab'); await pg.wait_for_timeout(30)
            d=await pg.evaluate("(()=>{const e=document.activeElement; const r=e.getBoundingClientRect(); const cs=getComputedStyle(e); const fw=e.closest('.ask-pill')?getComputedStyle(e.closest('.ask-pill')):cs; return [e.tagName, (e.textContent||e.placeholder||'').trim().slice(0,26), cs.outlineStyle+' '+cs.outlineColor+' '+cs.outlineWidth, Math.round(r.width), Math.round(r.height)]})()")
            seq.append(d)
            if d[0]=='BODY': break
        for s in seq: print(s)
        small=await pg.evaluate("[...document.querySelectorAll('a,button,input,textarea')].filter(e=>{const r=e.getBoundingClientRect(); const cs=getComputedStyle(e); return r.width>0 && r.height>0 && (r.height<44||r.width<44) && !e.closest('[hidden]') && cs.visibility!=='hidden'}).map(e=>[e.tagName,(e.textContent||e.placeholder||'').trim().slice(0,25),Math.round(e.getBoundingClientRect().width),Math.round(e.getBoundingClientRect().height)])")
        print('small targets', small)
        # timing bug check: at the first customer send, before any reply, only 'Describe the work' may be done
        log=[]
        for _ in range(400):
            st=await pg.evaluate("(()=>{const c=document.querySelector('.sheet .prog-cap'); const n=document.querySelectorAll('[data-log] li[data-role=assistant] .say').length; const th=!!document.querySelector('[data-log] .thinking'); return [c?c.textContent:'', n, th, (document.querySelector('.sh-title')||{}).textContent]})()")
            log.append(tuple(st))
            if st[1]>=2: break
            await pg.wait_for_timeout(50)
        seen=[]
        for s in log:
            if s not in seen: seen.append(s)
        print('progress vs replies:'); [print('  ',s) for s in seen]
        # hand-off: type in the hero pill, Enter
        await pg.click('#hx-ask'); await pg.keyboard.type('Hang three shelves in my office'); await pg.wait_for_timeout(200)
        await pg.screenshot(path=OUT+'handoff-typing-1440.png')
        mirror=await pg.evaluate("document.querySelector('#hx-composer').value")
        nav=[]
        pg.on('framenavigated', lambda f: nav.append(f.url))
        await pg.keyboard.press('Enter'); await pg.wait_for_timeout(150)
        await pg.screenshot(path=OUT+'handoff-sent-1440.png')
        await pg.wait_for_timeout(900)
        draft=await pg.evaluate("sessionStorage.getItem('hx-intake-draft')")
        print('mirror:', mirror, '| draft:', draft, '| nav:', nav)
        print('errs', errs); await ctx.close()
        ctx,pg,errs=await page(b,390,844,2); await pg.goto(BASE+PAGE); await pg.wait_for_timeout(600)
        await pg.fill('#hx-ask-foot','Rake the leaves in my yard'); nav=[]
        pg.on('framenavigated', lambda f: nav.append(f.url))
        await pg.press('#hx-ask-foot','Enter'); await pg.wait_for_timeout(700)
        print('footer pill nav', nav)
        small=await pg.evaluate("[...document.querySelectorAll('a,button,input,textarea')].filter(e=>{const r=e.getBoundingClientRect(); const cs=getComputedStyle(e); return r.width>0 && r.height>0 && (r.height<44||r.width<44) && !e.closest('[hidden]') && cs.visibility!=='hidden'}).map(e=>[e.tagName,(e.textContent||e.placeholder||'').trim().slice(0,25),Math.round(e.getBoundingClientRect().width),Math.round(e.getBoundingClientRect().height)])")
        print('small 390', small); await ctx.close()
        # reduced motion + no-js
        for js,name,rm in [(False,'nojs','no-preference'),(True,'reduced','reduce')]:
            for w,h,s_ in [(1440,900,1),(390,844,2)]:
                ctx,pg,errs=await page(b,w,h,s_,rm=rm,js=js); await pg.goto(BASE+PAGE); await pg.wait_for_timeout(900)
                await pg.screenshot(path=f'{OUT}{name}-{w}.png'); await ctx.close()
        await b.close()
asyncio.run(main())
