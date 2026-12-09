import time, base64, os, json
from playwright.sync_api import sync_playwright
K=4; OUT='/tmp/mcliprec'; os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT,f))
SLOW=open('/tmp/onb4-rec.py').read().split('SLOW="""')[1].split('""" % K')[0] % K
frames=[]
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    ctx = b.new_context(viewport={'width':540,'height':540}, device_scale_factor=2); ctx.add_init_script(SLOW); pg = ctx.new_page()
    cdp = ctx.new_cdp_session(pg)
    def on_frame(e):
        n=len(frames); open(f'{OUT}/{n:05d}.jpg','wb').write(base64.b64decode(e['data'])); frames.append(e['metadata']['timestamp']); cdp.send('Page.screencastFrameAck',{'sessionId':e['sessionId']})
    cdp.on('Page.screencastFrame', on_frame)
    pg.goto('http://127.0.0.1:8790/mclip.html'); time.sleep(2)
    cdp.send('Page.startScreencast',{'format':'jpeg','quality':92,'everyNthFrame':1})
    W=lambda t: pg.wait_for_timeout(int(t*1000*K))
    W(1.6)
    for x,y in [(470,120),(80,140),(120,470),(450,430),(270,300)]: pg.mouse.move(x,y,steps=12); W(0.45)
    pg.mouse.move(270,250); pg.mouse.down(); W(0.15)
    for k in range(1,10): pg.mouse.move(270+k*9,250+k*3); W(0.02)
    W(0.2); pg.mouse.up(); W(1.4)
    pg.evaluate("H.typing(true)"); W(1.8); pg.evaluate("H.typing(false)"); W(0.8)
    for k in range(0,7): pg.evaluate(f"H.lockProgress({k}/6)"); W(0.28)
    pg.evaluate("H.seal()"); W(2.6)
    cdp.send('Page.stopScreencast'); pg.wait_for_timeout(300); b.close()
json.dump(frames, open(f'{OUT}/ts.json','w')); print(len(frames),'frames over', round((frames[-1]-frames[0])/K,1),'s')
