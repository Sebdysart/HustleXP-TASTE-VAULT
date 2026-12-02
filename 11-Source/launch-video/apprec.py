"""Record the real HustleXP mobile web build, frame by frame on a virtual clock, as JPEG frames for the film's phone.
usage: apprec.py SCENE OUTDIR    (SCENE: intake | proposal)"""
import sys, os, json, time, datetime
from playwright.sync_api import sync_playwright
import appfake
from applib import APP
import fixtures

FPS = 30
SCENE, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
VIEW = {'width': 393, 'height': 759}       # the screen inside the safe area (status bar and home indicator are drawn by the film)
ADVANCE = open('proof_cap.py').read().split('ADVANCE = r"""')[1].split('"""')[0]
HOOK = open('demo_cap.py').read().split('HOOK = r"""')[1].split('"""')[0].replace(
    "HTMLMediaElement.prototype.play = function () { this.__want = true; return Promise.resolve(); };", "")

state = {'tau': 0.0}
held = []   # [route, release_tau, body]


class HeldApi(appfake.Api):
    def __init__(self, fx, holds):
        super().__init__(fx, log=False); self.holds = holds
    def __call__(self, route):
        from urllib.parse import urlparse, unquote
        proc = unquote(urlparse(route.request.url).path.split('/trpc/')[-1])
        if proc in self.holds and route.request.method != 'OPTIONS':
            fx = self.fixtures.get(proc)
            held.append([route, state['tau'] + self.holds[proc], json.dumps({'result': {'data': fx}})])
            print(f'hold {proc} at {state["tau"]:.2f}', flush=True); return
        return super().__call__(route)


def release():
    for h in list(held):
        if state['tau'] >= h[1]:
            h[0].fulfill(status=200, body=h[2], headers={'content-type': 'application/json', 'access-control-allow-origin': '*'})
            held.remove(h); print(f'release at {state["tau"]:.2f}', flush=True)


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport=VIEW, device_scale_factor=2, is_mobile=True, has_touch=False)
        holds = {'webPostTask.classifyIntake': 1.25, 'webPostTask.consolidateIntake': 1.1} if SCENE == 'intake' else {}
        api = HeldApi(fixtures.FIX, holds)
        ctx.add_init_script(appfake.INIT)
        ctx.route(APP + '/**', appfake.serve_app)
        import re
        ctx.route(re.compile(r'^https://(identitytoolkit|securetoken)\.googleapis\.com/.*'), appfake.firebase)
        ctx.route(re.compile(r'^https://api\.example\.invalid/.*'), api)
        ctx.route(re.compile(r'^https?://(?!app\.local|api\.example\.invalid|identitytoolkit\.googleapis\.com|securetoken\.googleapis\.com).*'), lambda r: r.abort())
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: None)
        pg.clock.install()
        pg.add_init_script(HOOK)
        pg.goto(APP + '/')
        pg.add_style_tag(content='#error-overlay, #error-toast { display: none !important; } * { caret-color: #9b7bff; } textarea, input, textarea:focus, input:focus, [tabindex]:focus, :focus-visible { outline: none !important; box-shadow: none; } ::-webkit-scrollbar { display: none; }')
        pg.wait_for_timeout(4500)
        def textpos(text):
            r = pg.evaluate('''(t) => { const all = [...document.querySelectorAll('body *')].filter(e => e.textContent.trim() === t);
              const e = all[all.length - 1]; if (!e) return null; const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }''', text)
            print('textpos', text, r); return r
        tap = lambda text: (lambda bb: pg.mouse.click(bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2))(pg.get_by_text(text, exact=False).last.bounding_box())
        if SCENE == 'proposal':
            pg.locator("[aria-label*='Requests']").first.click(); pg.wait_for_timeout(2500)
            tap('Home Services · Started'); pg.wait_for_timeout(3000)
            pg.screenshot(path='look/prop-pre.png'); print('CAND', pg.evaluate("() => [...document.querySelectorAll('body *')].filter(e => e.textContent.includes('Review proposal') && e.childElementCount < 3).map(e => e.tagName + '|' + JSON.stringify(e.textContent.slice(0,40)) + '|' + Math.round(e.getBoundingClientRect().y)).slice(-6)")); print('pre URL', pg.url, pg.evaluate("() => document.body.innerText.slice(0,300)").replace('\n',' | '))
        pass
        pg.clock.pause_at(datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(milliseconds=800))
        pg.evaluate(ADVANCE)
        print('NOW', pg.evaluate('() => new Date().toISOString()'), time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime()))

        # the script: (tau, action)
        acts = []
        def typing(t0, text, per):
            for i, ch in enumerate(text): acts.append((t0 + i * per, ('char', ch)))
        if SCENE == 'intake':
            acts.append((0.25, ('click', "[aria-label='Describe the task']")))
            typing(0.45, fixtures.D1, 0.028)
            acts.append((2.45, ('press', "[aria-label='Find the right questions']")))
            acts.append((5.0, ('click', "[aria-label='Your reply']")))
            typing(5.15, fixtures.R1, 0.022)
            acts.append((6.55, ('press', "[aria-label='Send reply']")))
            end = 9.6
        else:
            acts.append((0.6, ('presstext', 'Review proposal')))
            acts.append((3.0, ('down', 'Accept this proposal')))
            end = 4.2
        acts.sort(key=lambda a: a[0])
        last = 0; n = round(end * FPS); t0 = time.time()
        for i in range(n):
            tau = i / FPS; state['tau'] = tau
            while acts and acts[0][0] <= tau + 1e-6:
                _, (kind, arg) = acts.pop(0)
                if kind == 'char': pg.keyboard.type(arg)
                elif kind == 'click': pg.locator(arg).first.click()
                elif kind == 'press':
                    bb = pg.locator(arg).first.bounding_box(); x, y = bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2
                    pg.mouse.move(x, y); pg.mouse.down(); pg.clock.run_for(110); pg.evaluate('() => __advance()'); pg.mouse.up(); last += 110
                elif kind == 'presstext':
                    x, y = textpos(arg)
                    pg.mouse.move(x, y); pg.mouse.down(); pg.clock.run_for(110); pg.evaluate('() => __advance()'); pg.mouse.up(); last += 110
                elif kind == 'down':
                    x, y = textpos(arg); pg.mouse.move(x, y); pg.mouse.down()
            target = round(tau * 1000)
            while last < target:
                d = min(17, target - last); pg.clock.run_for(d); pg.evaluate('() => __advance()'); last += d
            release()
            pg.wait_for_timeout(15)          # let fetch completions and React commits land
            pg.screenshot(path=f'{OUT}/{i + 1:04d}.jpg', type='jpeg', quality=93)
            if i % 60 == 0: print(f'frame {i} ({time.time() - t0:.0f}s)', flush=True)
        print('frames', n)
        b.close()


main()
