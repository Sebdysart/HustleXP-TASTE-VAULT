# Variant census, the same method on round D and round E (1440 and 390, ?poster, reduced motion).
import asyncio, json, sys, os, mimetypes, urllib.parse
from playwright.async_api import async_playwright
ROOT='/home/claude/vault-new'
for e,t in [('.webp','image/webp'),('.ttf','font/ttf')]: mimetypes.add_type(t,e)
async def handler(route):
    path=urllib.parse.unquote(urllib.parse.urlparse(route.request.url).path)
    fp=os.path.realpath(os.path.join(ROOT,path.lstrip('/')))
    if not fp.startswith(ROOT) or not os.path.isfile(fp): await route.fulfill(status=404, body='nf'); return
    await route.fulfill(status=200, body=open(fp,'rb').read(), headers={'content-type': mimetypes.guess_type(fp)[0] or 'application/octet-stream'})
JS=r'''() => {
 const vis = e => { if (!e.getClientRects().length) return false; const cs=getComputedStyle(e); if (cs.visibility==='hidden') return false; for (let a=e;a;a=a.parentElement){ if (+getComputedStyle(a).opacity===0) return false; if (a.classList && a.classList.contains('sr-only')) return false;} return true; };
 const all=[...document.querySelectorAll('body *')].filter(vis);
 const px = v => Math.round(parseFloat(v)||0);
 const radius=new Set(), fs={}, fw={}, w800=[];
 for (const e of all) {
   const cs=getComputedStyle(e);
   for (const k of ['borderTopLeftRadius','borderTopRightRadius','borderBottomRightRadius','borderBottomLeftRadius']) { const r=cs[k]; if (r && r!=='0px') { const v=r.includes('%')? 'circle' : (px(r)>=499?'pill':px(r)); const h=e.getBoundingClientRect().height; radius.add((v!=='pill' && v!=='circle' && v*2>=h-1 && h<=48) ? 'pill' : v); } }
   if ([...e.childNodes].some(n=>n.nodeType===3 && n.textContent.trim())) { fs[cs.fontSize]=(fs[cs.fontSize]||0)+1; fw[cs.fontWeight]=(fw[cs.fontWeight]||0)+1; if (cs.fontWeight==='800') w800.push(e.tagName+':'+e.textContent.trim().slice(0,30)+':'+cs.fontSize); }
 }
 // buttons: things drawn as buttons (filled or outlined, 32-64 tall, rounded, with text or an icon)
 const btn={};
 for (const e of all) {
   const cs=getComputedStyle(e); const r=e.getBoundingClientRect();
   const isAct = e.matches('a,button,[class*="btn"],[class*="go"],.q-sel,.send,.ctl,.faq-chev,.svc-chip,.chip') ;
   if (!isAct) continue;
   if (e.matches('.chip, .svc .go ~ img')) {}
   const filled = cs.backgroundColor!=='rgba(0, 0, 0, 0)'; const bordered = parseFloat(cs.borderTopWidth)>0;
   if (!(filled||bordered)) continue;
   if (r.height<32 || r.height>64 || r.width>620) continue;
   if (e.closest('.ask-pill') && e.tagName==='DIV') continue;
   const rad = parseFloat(cs.borderTopLeftRadius)*2>=r.height-1 ? 'pill' : px(cs.borderTopLeftRadius);
   const sig=[rad, Math.round(r.height), cs.backgroundColor, bordered? cs.borderTopColor:'-', cs.fontSize, cs.fontWeight].join(' | ');
   (btn[sig]=btn[sig]||[]).push((e.textContent.trim()||e.getAttribute('aria-label')||'').slice(0,24));
 }
 // chips/tags/status pills: short (<=30) rounded labels
 const chip={};
 for (const e of all) { const cs=getComputedStyle(e); const r=e.getBoundingClientRect();
   if (r.height<16||r.height>32||r.width>260) continue; if (!e.textContent.trim()) continue; if (parseFloat(cs.borderTopLeftRadius)<4) continue;
   const filled = cs.backgroundColor!=='rgba(0, 0, 0, 0)'; const bordered = parseFloat(cs.borderTopWidth)>0; if (!(filled||bordered)) continue;
   if (e.matches('.prog i, .bar i, .track i')) continue;
   const sig=[Math.round(r.height), cs.borderTopLeftRadius, cs.backgroundColor, bordered?cs.borderTopColor:'-', cs.fontSize, cs.fontWeight].join(' | ');
   (chip[sig]=chip[sig]||[]).push(e.textContent.trim().slice(0,20)); }
 // check marks: every svg drawing the check path, by its container's look
 const chk={};
 for (const p of document.querySelectorAll('svg path[d^="M3.5 8.5"], svg path[d^="M7.5 12.5"], svg path[d^="M9 12l2"], svg path[d^="M8 12.5"]')) { const s=p.closest('svg'); if (!vis(s)) continue; let c=s.parentElement; const cs=getComputedStyle(c); const r=c.getBoundingClientRect(); const own = cs.backgroundColor!=='rgba(0, 0, 0, 0)' && r.width<=30;
   const sig = own ? `circle ${Math.round(r.width)} ${cs.backgroundColor} ${getComputedStyle(s).color}` : (p.closest('.p-ic')? 'icon (promise)' : (s.parentElement.querySelector('circle')? 'outline-circle' : `bare ${s.getAttribute('width')||Math.round(s.getBoundingClientRect().width)} ${getComputedStyle(s).color}`));
   if (sig.startsWith('icon')) continue;
   chk[sig]=(chk[sig]||0)+1; }
 for (const d of document.querySelectorAll('.dotmk')) if (vis(d)) chk['grey dot']=(chk['grey dot']||0)+1;
 // progress: containers of >=4 sibling segments, each <=8 tall
 const prog={};
 for (const e of all) { const k=[...e.children].filter(c=>{const r=c.getBoundingClientRect(); return r.height>0 && r.height<=8 && r.width>8 && c.tagName!=='svg';});
   let segs=k; if (segs.length<4) { segs=[...e.children].map(c=>c.querySelector(':scope > i')).filter(Boolean).filter(c=>c.getBoundingClientRect().height<=8); if (segs.length<4) { const pseudo=[...e.children].filter(c=>c.tagName==='LI'&&getComputedStyle(c,'::before').height!=='auto'&&parseFloat(getComputedStyle(c,'::before').height)<=8&&parseFloat(getComputedStyle(c,'::before').height)>0); if (pseudo.length>=4) { const cs=getComputedStyle(pseudo[0],'::before'); const sig=`segments ${cs.height} r${cs.borderTopLeftRadius} labels ${getComputedStyle(pseudo[0]).fontSize}/${getComputedStyle(pseudo[0]).fontWeight}`; prog[sig]=(prog[sig]||0)+1; } continue; } }
   const cs=getComputedStyle(segs[0]); const lab=e.parentElement.querySelector('b, .prog-cap, .st-count, .s-count'); const sig=`segments ${cs.height} r${cs.borderTopLeftRadius} gap ${getComputedStyle(e).columnGap} ${lab? 'caption '+getComputedStyle(lab).fontSize+'/'+getComputedStyle(lab).fontWeight : ''}`; prog[sig]=(prog[sig]||0)+1; }
 // floating cards: everything carrying the elevation shadow, by padding
 const flo={};
 for (const e of all) { const cs=getComputedStyle(e); if (!cs.boxShadow.includes('24px 48px')) continue; const sig=[cs.paddingTop,cs.paddingRight,cs.paddingBottom,cs.paddingLeft].join(' '); (flo[sig]=flo[sig]||[]).push(e.className.split(' ')[0]); }
 // in-flow cards: card fill
 const cards={};
 for (const e of all) { const cs=getComputedStyle(e); if (cs.backgroundColor!=='rgb(21, 18, 27)') continue; const r=e.getBoundingClientRect(); if (r.height<80) continue; const sig=[cs.borderTopLeftRadius, cs.borderTopColor, cs.paddingTop+' '+cs.paddingLeft].join(' | '); (cards[sig]=cards[sig]||[]).push(e.className.split(' ')[0]); }
 // money totals
 const totals={};
 for (const e of all) { const t=e.textContent.trim(); if (!/^\$\d+\.\d\d$/.test(t)) continue; const cs=getComputedStyle(e); if (parseFloat(cs.fontSize)<22) continue; totals[cs.fontSize]=(totals[cs.fontSize]||[]).concat([t+' '+cs.fontVariantNumeric]); }
 const quoteCards=all.filter(e=>e.childElementCount===0 && /^Quote before tax$/.test(e.textContent.trim()) && !e.closest('.rows, dl')).length;
 const txt=document.body.innerText; const c=s=>txt.split(s).length-1;
 const reps={'Describe your task':c('Describe your task'),'Example (word)':(txt.match(/\bExample\b/g)||[]).length,'made up':c('made up'),'Demo ... Co.':(txt.match(/Demo \w+ Co\./g)||[]).length,'reviews every/each quote before you see it':c('reviews every quote before you see it')+c('reviews each quote before you see it'),'HustleXP reviewed the quote':c('HustleXP reviewed the quote'),'Full town list':c('Redmond, Bellevue, Kirkland'),'Eastside':c('Eastside'),'Try the demo':c('Try the demo'),'Quote before tax':c('Quote before tax'),'Proof ready':c('Proof ready'),'Task completed / completed the agreed':c('Task completed')+c('completed the agreed'),'Payment complete':c('Payment complete')};
 const dates=[...txt.matchAll(/(Mon|Tue|Wed|Thu|Fri|Sat|Sun), Dec \d+/g)].map(m=>m[0]);
 return {docH:document.documentElement.scrollHeight, radius:[...radius].map(String).sort((a,b)=>(parseFloat(a)||999)-(parseFloat(b)||999)), fs:Object.keys(fs).sort((a,b)=>parseFloat(b)-parseFloat(a)), fsCounts:fs, fw, w800, btn, chip, chk, prog, flo, cards, totals, quoteCards, reps, dates};
}'''
async def main():
    res={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for r in ['e','f']:
            for w,h in [(1440,900),(390,844)]:
                ctx=await b.new_context(viewport={'width':w,'height':h}, reduced_motion='reduce'); await ctx.route('http://vault.local/**',handler)
                pg=await ctx.new_page(); await pg.goto(f'http://vault.local/09-Prototypes/north-star-v2/{r}/index.html?poster')
                await pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')"); await pg.wait_for_timeout(1200)
                res[f'{r}-{w}']=await pg.evaluate(JS); await ctx.close()
        await b.close()
    json.dump(res, open('/home/claude/north-star/work-full-l/measure-ef.json','w'), indent=1)
    for k,v in res.items():
        print(f"\n===== {k}  height {v['docH']}")
        print(' radii', len(v['radius']), v['radius'])
        print(' font sizes', len(v['fs']), v['fs'])
        print(' weights', v['fw'], '| 800 on:', len(v['w800']))
        print(' buttons', len(v['btn'])); [print('    ',s,'x',len(n),n[:3]) for s,n in v['btn'].items()]
        print(' chips', len(v['chip'])); [print('    ',s,'x',len(n),n[:3]) for s,n in v['chip'].items()]
        print(' checks', len(v['chk']), v['chk'])
        print(' progress', len(v['prog']), v['prog'])
        print(' floating padding', len(v['flo']), {s:len(n) for s,n in v['flo'].items()})
        print(' in-flow cards', len(v['cards']), {s:len(n) for s,n in v['cards'].items()})
        print(' totals', {s:len(n) for s,n in v['totals'].items()}, list(v['totals'].values())[:2])
        print(' quote cards', v['quoteCards'])
        print(' repeats', v['reps']); print(' dates', v['dates'])
asyncio.run(main())
