import time, base64, os, json
from playwright.sync_api import sync_playwright
K=5
import sys
VV=sys.argv[1]
OUT=f'/tmp/onb4rec-{VV}'; os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT,f))
SLOW="""(() => { const K=%d; const pn=performance.now.bind(performance); const t0=pn(); const DN=Date.now; const d0=DN();
 performance.now=()=>t0+(pn()-t0)/K; Date.now=()=>d0+(DN()-d0)/K;
 const raf=window.requestAnimationFrame.bind(window); window.requestAnimationFrame=cb=>raf(ts=>cb(t0+(ts-t0)/K));
 const st=window.setTimeout.bind(window); window.setTimeout=(f,ms,...a)=>st(f,(ms||0)*K,...a);
 const si=window.setInterval.bind(window); window.setInterval=(f,ms,...a)=>si(f,(ms||0)*K,...a);
 const slow=()=>{ try{ for(const a of document.getAnimations()) if(a.playbackRate===1) a.playbackRate=1/K; }catch(e){} raf(slow); }; raf(slow);
})();""" % K
frames=[]
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    ctx = b.new_context(viewport={'width':1080,'height':1920}, device_scale_factor=1)
    ctx.add_init_script(SLOW); pg = ctx.new_page(); errs=[]
    pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    cdp = pg.context.new_cdp_session(pg)
    def on_frame(e):
        n=len(frames); open(f'{OUT}/{n:05d}.jpg','wb').write(base64.b64decode(e['data']))
        frames.append(e['metadata']['timestamp']); cdp.send('Page.screencastFrameAck',{'sessionId':e['sessionId']})
    cdp.on('Page.screencastFrame', on_frame)
    pg.goto(f'http://127.0.0.1:8768/index.html?video&poster&v={VV}'); time.sleep(2)
    cdp.send('Page.startScreencast',{'format':'jpeg','quality':92,'everyNthFrame':1})
    W=lambda t: pg.wait_for_timeout(int(t*1000*K))
    def tap(sel):
        W(0.15); pg.locator(sel).first.dispatch_event('click')
    W(4.2)
    # spin the toolbox by dragging it
    hb=pg.evaluate("(()=>{const r=document.getElementById('hero3d').getBoundingClientRect(),k=r.width/393,st=window.__hero.state;return [r.left+st.x*k, r.top+st.y*k]})()")
    x0,y0=hb; pg.mouse.move(x0-60,y0); W(0.2); pg.mouse.down()
    for k in range(1,16): pg.mouse.move(x0-60+k*16, y0+k*0.5); W(0.02)
    pg.mouse.up(); W(2.6)
    tap('.ex >> nth=0'); W(2.2)
    tap('#taskGo'); W(1.8)
    tap('#whenChips .chip >> nth=1'); W(1.8)
    tap('#photoEx'); W(1.4); tap('#pill'); W(1.6)
    tap('#addrEx'); W(1.4); tap('#sug'); W(1.8)
    tap('#acctBody .row >> nth=0'); W(1.0); tap('#phoneEx'); W(1.4)
    tap('#pill'); W(1.0); tap('#codeEx'); W(1.6)
    tap('#pill'); W(3.4)
    fr = pg.frame_locator('#engine'); kb = fr.locator('#knob').bounding_box()
    x, y = kb['x']+kb['width']/2, kb['y']+kb['height']/2
    pg.mouse.move(x,y); W(0.3); pg.mouse.down()
    for k in range(1, 30): pg.mouse.move(x, y - k*2.8*(kb['height']/50)); W(0.03)
    W(0.7); pg.mouse.up(); W(5.6)
    cdp.send('Page.stopScreencast'); pg.wait_for_timeout(300)
    b.close()
json.dump(frames, open(f'{OUT}/ts.json','w'))
t=frames; t0=t[0]
import collections; c=collections.Counter(int((x-t0)/K) for x in t)
print(len(t),'frames; per output second:', sorted(c.items()), 'errors', errs)
