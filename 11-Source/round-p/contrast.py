import asyncio, io, sys
from PIL import Image
from playwright.async_api import async_playwright
sys.path.insert(0,'.')
from common import handler, BASE, PAGE
def lum(c):
    f=lambda v: v/12.92 if v<=0.03928 else ((v+0.055)/1.055)**2.4
    r,g,b=[x/255 for x in c[:3]]; return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def cr(a,b):
    la,lb=lum(a),lum(b); return (max(la,lb)+0.05)/(min(la,lb)+0.05)
JS='''() => { const out=[]; const w=document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
 while(w.nextNode()){ const t=w.currentNode; if(!t.textContent.trim()) continue; const el=t.parentElement;
  const cs=getComputedStyle(el); if(cs.visibility==='hidden'||el.closest('.sr-only')||el.closest('[hidden]')) continue; let a=el, hid=false; while(a){ const c=getComputedStyle(a); if(+c.opacity===0) {hid=true;break;} a=a.parentElement; } if(hid) continue; const sc=el.closest('.scroll'); if(sc){ const sr=sc.getBoundingClientRect(); const er=el.getBoundingClientRect(); if(er.bottom<sr.top+2||er.top>sr.bottom-2) continue; }
  const r=document.createRange(); r.selectNodeContents(t); const b=r.getBoundingClientRect(); if(b.width<2||b.height<2) continue;

  out.push({txt:t.textContent.trim().slice(0,40), color:cs.color, size:parseFloat(cs.fontSize), weight:+cs.fontWeight, x:b.left+scrollX, y:b.top+scrollY, w:b.width, h:b.height, op:+cs.opacity}); }
 return out; }'''
async def run(w,h,s):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1,reduced_motion='reduce')
        await ctx.route(BASE+'/**',handler); pg=await ctx.new_page(); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(1200)
        H=await pg.evaluate('document.body.scrollHeight')
        for y in range(0,H,500):
            await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(30)
        await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(300)
        items=await pg.evaluate(JS)
        await pg.add_style_tag(content='*{color:transparent !important; text-decoration-color: transparent !important} textarea::placeholder{color:transparent !important}')
        await pg.wait_for_timeout(200)
        img=Image.open(io.BytesIO(await pg.screenshot(full_page=True))).convert('RGB')
        bad=0
        for it in items:
            import re
            c=[float(x) for x in re.findall(r'[\d.]+', it['color'])]
            if len(c)==4 and c[3]==0: continue
            fg=c[:3]; alpha=c[3] if len(c)==4 else 1
            x0,y0=int(it['x']),int(it['y']); x1,y1=int(it['x']+it['w']),int(it['y']+it['h'])
            if x1>img.width or y1>img.height or x0<0 or y0<0: continue
            px=list(img.crop((x0,y0,x1,y1)).get_flattened_data())
            # worst-case background: the pixel giving lowest contrast (ignore top 3% extremes)
            fgc=[fg[i]*alpha for i in range(3)]
            ratios=sorted(cr([fgc[0]+(1-alpha)*p_[0],fgc[1]+(1-alpha)*p_[1],fgc[2]+(1-alpha)*p_[2]],p_) for p_ in px[::7])
            worst=ratios[max(0,int(len(ratios)*0.03))] if ratios else 99
            large= it['size']>=24 or (it['size']>=18.66 and it['weight']>=700)
            need=3 if large else 4.5
            if worst<need:
                bad+=1; print(f'{w} FAIL {worst:.2f} need {need} {it["size"]}px "{it["txt"]}" at {x0},{y0}')
        print(w,'checked',len(items),'fails',bad)
        await b.close()
import sys
for w in [int(x) for x in sys.argv[1:]] or [1440,390]: asyncio.run(run(w,900 if w>500 else 844,1))
