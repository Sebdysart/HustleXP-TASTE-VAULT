import time, base64, os, json, sys
from playwright.sync_api import sync_playwright
K=4; MODE=sys.argv[1]; OUT=f'/tmp/orbrec-{MODE}'; os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT,f))
SLOW=open('/tmp/onb4-rec.py').read().split('SLOW="""')[1].split('""" % K')[0] % K
frames=[]
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    vp = {'width':540,'height':540} if MODE=='close' else {'width':390,'height':693}
    ctx = b.new_context(viewport=vp, device_scale_factor=2 if MODE=='close' else 2.77); ctx.add_init_script(SLOW); pg = ctx.new_page()
    cdp = ctx.new_cdp_session(pg)
    def on_frame(e):
        n=len(frames); open(f'{OUT}/{n:05d}.jpg','wb').write(base64.b64decode(e['data'])); frames.append(e['metadata']['timestamp']); cdp.send('Page.screencastFrameAck',{'sessionId':e['sessionId']})
    cdp.on('Page.screencastFrame', on_frame)
    pg.goto('http://127.0.0.1:8792/closeup.html' if MODE=='close' else 'http://127.0.0.1:8792/index.html?poster'); time.sleep(2)
    cdp.send('Page.startScreencast',{'format':'jpeg','quality':92,'everyNthFrame':1})
    W=lambda t: pg.wait_for_timeout(int(t*1000*K))
    if MODE=='close':
        pg.evaluate("L('Idle: it looks around and blinks')"); W(2.4)
        pg.evaluate("L('It follows your finger')")
        for x,y in [(480,90),(60,120),(90,480),(470,460),(270,300)]: pg.mouse.move(x,y,steps=10); W(0.5)
        pg.evaluate("L('Tap it')"); pg.mouse.click(270,255); W(1.6)
        pg.evaluate("O.set('listen'); L('Listening while you type')"); W(0.5)
        for k in range(14): pg.evaluate("O.nod()"); W(0.11)
        W(0.6); pg.evaluate("O.set('think'); L('Reading your message')"); W(3.0)
        pg.evaluate("O.set('ask'); L('Asking a question')"); W(1.8)
        pg.evaluate("O.set('happy'); L('Your request card is ready')"); W(2.0)
        pg.evaluate("O.set('done'); L('Request sent')"); W(2.8)
    else:
        W(2.2); pg.evaluate("__play()"); W(17.5)
    cdp.send('Page.stopScreencast'); pg.wait_for_timeout(300); b.close()
json.dump(frames, open(f'{OUT}/ts.json','w')); print(MODE, len(frames),'frames over', round((frames[-1]-frames[0])/K,1),'s')
