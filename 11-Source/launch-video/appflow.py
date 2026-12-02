import sys, json
from playwright.sync_api import sync_playwright
from appfake import setup
from applib import APP
import importlib, os; fixtures = importlib.import_module(os.environ.get('FIXTURES', 'fixtures'))
steps = sys.argv[1]   # semicolon list: type:TEXT | click:TEXT | wait:MS | shot:NAME | key:KEY | goto:PATH
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': 393, 'height': 852}, device_scale_factor=2, is_mobile=True, has_touch=True)
    api = setup(ctx, fixtures.FIX)
    pg = ctx.new_page()
    pg.on('console', lambda m: print('console', m.type, m.text[:240]) if m.type == 'error' and 'Hydration' not in m.text and 'WebSocket' not in m.text and 'Failed to load' not in m.text else None)
    pg.on('pageerror', lambda e: print('pageerror', str(e)[:200]) if 'Hydration' not in str(e) else None)
    pg.goto(APP + '/'); pg.add_style_tag(content='#error-overlay, #error-toast { display: none !important; }'); pg.wait_for_timeout(4000)
    for st in steps.split(';;'):
        kind, _, arg = st.partition(':')
        if kind == 'type': pg.keyboard.type(arg, delay=20)
        elif kind == 'fill': sel, _, val = arg.partition('=>'); pg.locator(sel).first.fill(val)
        elif kind == 'click': pg.get_by_text(arg, exact=False).first.click(timeout=5000)
        elif kind == 'tapt':
            bb = pg.get_by_text(arg, exact=False).last.bounding_box(); print('TAP', arg, bb)
            pg.mouse.click(bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2)
        elif kind == 'jsclick':
            print('JSCLICK', pg.evaluate('''(t) => { const all = [...document.querySelectorAll('body *')].filter(e => e.textContent.trim() === t); const e = all[all.length - 1]; if (!e) return null;
              let p = e; while (p && !(p.getAttribute && (p.getAttribute('role') === 'button' || p.getAttribute('tabindex') === '0'))) p = p.parentElement; (p || e).click(); return (p || e).outerHTML.slice(0, 120); }''', arg))
        elif kind == 'clicksel': pg.locator(arg).first.click(timeout=5000, force=True)
        elif kind == 'tap': x, y = map(float, arg.split(',')); pg.mouse.click(x, y)
        elif kind == 'key': pg.keyboard.press(arg)
        elif kind == 'scroll':
            print('SCROLL', pg.evaluate('''(dy) => { let e = document.elementFromPoint(196, 420);
                while (e && !(e.scrollHeight > e.clientHeight + 20 && /(auto|scroll)/.test(getComputedStyle(e).overflowY))) e = e.parentElement;
                if (!e) return 'none'; e.scrollTop += dy; return e.scrollTop + '/' + e.scrollHeight; }''', float(arg)))
        elif kind == 'wait': pg.wait_for_timeout(int(arg))
        elif kind == 'goto': pg.evaluate("(p) => { window.history.pushState({}, '', p); window.dispatchEvent(new PopStateEvent('popstate', { state: {} })); }", arg)
        elif kind == 'shot':
            pg.screenshot(path=f'look/{arg}.png'); print('SHOT', arg, pg.url)
            print('TEXT', pg.evaluate("() => document.body.innerText.slice(0, 500)").replace('\n', ' | '))
    b.close()
