# Bento + overlay collision check across widths: overlays never over prices, names, buttons or tile copy;
# overlays and text stay inside their tiles.  usage: python3 collide.py [w0 w1 step]
import sys, asyncio
from playwright.async_api import async_playwright
from common import *
JS = r'''() => {
 const R = e => { const r = e.getBoundingClientRect(); return {l:r.left, t:r.top+scrollY, r:r.right, b:r.bottom+scrollY, w:r.width, h:r.height}; };
 const inter = (a,b) => Math.max(0, Math.min(a.r,b.r)-Math.max(a.l,b.l)) * Math.max(0, Math.min(a.b,b.b)-Math.max(a.t,b.t));
 const name = e => (e.className && e.className.baseVal===undefined ? e.className : e.tagName) + ' "' + (e.textContent||'').trim().slice(0,24) + '"';
 const out = [];
 const vis = e => { const cs=getComputedStyle(e); return cs.display!=='none' && cs.visibility!=='hidden' && e.getBoundingClientRect().width>0; };
 const scopes = [...document.querySelectorAll('.tile, .ppl-frame, .biz, .stage, .svc, .foot-scene, .trust-in, .field-ui, .nd-in, .nav')];
 for (const sc of scopes) {
   const S = R(sc);
   const overlays = [...sc.querySelectorAll('.surface, .sheet, .panel, .foot-cta, .svc img, .proof, .svc-go')].filter(vis);
   const protectedEls = [...sc.querySelectorAll('.q-amount, .q-name, .q-meta, .q-scope, .btn-primary, .btn-sec, h1, h2, h3, h4, .t-line, .svc-d, .svc-go, .facts, .bubble, .say, .life, .q-act, .q-btn, .ready, .label, .lead, .area, .note, .stage-note, .offer, .rows, .promises, figcaption')].filter(vis);
   for (const o of overlays) {
     const O = R(o);
     for (const p of protectedEls) {
       if (o.contains(p) || p.contains(o)) continue;
       // the overlay is allowed over things in a *lower* layer only if they are not text
       const a = inter(O, R(p));
       if (a <= 4) continue;
       // round D: count it only if the overlay really sits on top of visible text (z-order and opacity respected)
       let hid = false; for (let e = p; e; e = e.parentElement) { const c = getComputedStyle(e); if (+c.opacity < 0.02 || c.visibility === 'hidden') { hid = true; break; } }
       if (hid) continue;
       const P = R(p); const cx = (Math.max(O.l,P.l)+Math.min(O.r,P.r))/2, cy = (Math.max(O.t,P.t)+Math.min(O.b,P.b))/2;
       p.scrollIntoView({block:'center'}); const top = document.elementFromPoint(cx - scrollX, cy - scrollY);
       if (top && (p.contains(top) || top.contains(p)) ) continue;
       out.push(['OVER', name(o), 'covers', name(p), Math.round(a)]);
     }
     if (sc.classList.contains('tile')) {
       if (O.l < S.l-1 || O.r > S.r+1 || O.t < S.t-1 || (O.b > S.b+1 && !o.classList.contains('shot'))) out.push(['OUT', name(o), 'leaves tile', name(sc), [O.l-S.l, S.r-O.r, O.t-S.t, S.b-O.b].map(Math.round)]);
     }
   }
   if (sc.classList.contains('tile')) {
     for (const t of [...sc.querySelectorAll('h3, .t-line')].filter(vis)) {
       const T = R(t);
       if (T.h>0 && (T.b > S.b+1 || T.r > S.r+1)) out.push(['CLIP', name(t), 'past', name(sc), Math.round(T.b-S.b)]);
     }
     for (const u of []) {
       const U = R(u);
       for (const t of [...u.querySelectorAll('p, h4, dd, li, .bubble')].filter(vis)) { const T=R(t); if (T.b > U.b+1) out.push(['SPILL', name(t), 'past its card', name(u), Math.round(T.b-U.b)]); }
     }
   }
 }
 return out;
}'''
async def main(ws):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in ws:
            ctx, pg, errs = await page(b, w, 900, 1, rm='reduce'); await pg.goto(BASE+PAGE+'?poster'); await pg.wait_for_timeout(500)
            H = await pg.evaluate('document.body.scrollHeight')
            for y in range(0, H, 700): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(15)
            await pg.wait_for_timeout(200)
            res = await pg.evaluate(JS)
            sw = await pg.evaluate('document.documentElement.scrollWidth')
            print(w, 'issues', len(res), '' if sw <= w else f'HSCROLL {sw}')
            for r in res: print('   ', r)
            await ctx.close()
        await b.close()
a = [int(x) for x in sys.argv[1:]]
ws = list(range(a[0], a[1]+1, a[2])) if len(a) == 3 else (a or list(range(1024, 1441, 40)))
asyncio.run(main(ws))
