#!/usr/bin/env python3
"""Regression guard for the north-star landing builds (round K.1).

Captures every top-level section of a build (the body's landmarks and the children of <main>, named by id,
aria-labelledby, aria-label or a named section inside) at 1440 and 390, plus each nav menu opened, and diffs a new
build against a saved baseline section by section.

usage
  regress.py capture <round> <index.html>           saves baseline/<round>/<section>-<w>.png and manifest.json
  regress.py compare <baseline-round> <index.html>  captures the build into compare/<baseline>-vs-<label>/new/,
                                                    prints % changed pixels per section and writes a side-by-side
                                                    (baseline | new | changed pixels in red) for every section over
                                                    the limit; exit 1 if any section is over the limit
options
  --widths 1440,390   --tol 16 (per-channel difference, 0-255, below which a pixel counts as unchanged)
  --limit 0.5 (percent)   --label NAME (compare: name for the new build; default its folder's name)

How it renders: Chrome (/usr/bin/google-chrome) through Playwright; files are served from /home/claude/vault-new/
(so ../../../assets resolves) by a request handler; the page loads with ?poster and prefers-reduced-motion: reduce,
so motion is frozen and videos show their posters; lazy images are forced eager and decoded, fonts awaited, the page
scrolled through once (reveals settle) and back to the top; then one full-page screenshot is cut into full-width
strips at each section's top and bottom. Menus: each visible [data-menu-btn] is clicked from script (no hover), the
viewport from the top to the panel's foot is saved as menu-<panel id>-<w>.png, and the menu is closed again.
"""
import asyncio, io, json, mimetypes, os, sys, time, urllib.parse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from playwright.async_api import async_playwright

ROOT = '/home/claude/vault-new'
BASE = 'http://vault.local'
CHROME = '/usr/bin/google-chrome'
HERE = Path(__file__).resolve().parent
BASELINE = HERE / 'baseline'
COMPARE = HERE / 'compare'
HEIGHTS = {390: 844}          # viewport height per width; anything else 900
PAD = (255, 0, 255)           # fills the area one image has and the other lacks (always counts as changed)
for ext, typ in [('.webp', 'image/webp'), ('.ttf', 'font/ttf'), ('.woff2', 'font/woff2'), ('.webm', 'video/webm'),
                 ('.mp4', 'video/mp4'), ('.mjs', 'text/javascript')]:
    mimetypes.add_type(typ, ext)


async def serve(route):
    path = urllib.parse.unquote(urllib.parse.urlparse(route.request.url).path)
    fp = os.path.realpath(os.path.join(ROOT, path.lstrip('/')))
    if not fp.startswith(ROOT + os.sep) or not os.path.isfile(fp):
        await route.fulfill(status=404, body='not found'); return
    with open(fp, 'rb') as f:
        await route.fulfill(status=200, body=f.read(),
                            headers={'content-type': mimetypes.guess_type(fp)[0] or 'application/octet-stream'})


SECTIONS_JS = r'''() => {
  const SKIP = new Set(['SCRIPT', 'STYLE', 'LINK', 'TEMPLATE', 'NOSCRIPT', 'META']);
  const BOX = new Set(['HEADER', 'NAV', 'MAIN', 'SECTION', 'ARTICLE', 'ASIDE', 'FOOTER', 'DIV', 'FORM', 'FIGURE', 'UL', 'OL']);
  const slug = s => (s || '').toLowerCase().replace(/[’']/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 32);
  const label = id => id.replace(/[-_](h|head|heading|title)$/, '');
  const pick = [];
  const add = e => {
    if (SKIP.has(e.tagName) || !BOX.has(e.tagName)) return;
    const cs = getComputedStyle(e), r = e.getBoundingClientRect();
    if (cs.display === 'none' || cs.visibility === 'hidden' || e.classList.contains('sr-only')) return;
    if (r.width < 2 || r.height < 2 || r.bottom + scrollY <= 0 || r.right <= 0) return;
    pick.push(e);
  };
  for (const e of document.body.children) {
    if (e.tagName === 'MAIN') { for (const c of e.children) add(c); } else add(e);
  }
  const used = {};
  return pick.map((e, i) => {
    let n = e.id;
    if (!n && (e.tagName === 'HEADER' || e.tagName === 'FOOTER') && e.parentElement === document.body) n = e.tagName.toLowerCase();
    if (!n && e.getAttribute('aria-labelledby')) n = label(e.getAttribute('aria-labelledby').split(/\s+/)[0]);
    if (!n && e.getAttribute('aria-label')) n = slug(e.getAttribute('aria-label'));
    if (!n) { const s = e.querySelector('section[id], [role=region][id]'); if (s) n = s.id; }
    if (!n) { const s = e.querySelector('section[aria-labelledby]'); if (s) n = label(s.getAttribute('aria-labelledby').split(/\s+/)[0]); }
    if (!n) { const h = e.querySelector('h1, h2'); if (h) n = slug(h.textContent); }
    if (!n) n = [...e.classList].find(c => !['wrap', 'sec'].includes(c)) || (e.tagName.toLowerCase() + '-' + i);
    n = slug(n) || ('section-' + i);
    if (used[n]) { used[n] += 1; n = n + '-' + used[n]; } else used[n] = 1;
    const r = e.getBoundingClientRect();
    return { name: n, tag: e.tagName.toLowerCase(), top: Math.round(r.top + scrollY), bottom: Math.round(r.bottom + scrollY) };
  });
}'''

SETTLE_JS = r'''async () => {
  document.querySelectorAll('img[loading="lazy"]').forEach(i => { i.loading = 'eager'; });
  const posters = [...document.querySelectorAll('video[poster]')].map(v => v.poster).filter(Boolean);
  await Promise.all(posters.map(src => new Promise(res => { const im = new Image(); im.onload = im.onerror = res; im.src = src; })));
  await Promise.all([...document.images].map(i => i.complete ? (i.decode ? i.decode().catch(() => {}) : 0)
    : new Promise(res => { i.onload = i.onerror = res; })));
  await document.fonts.ready;
  return document.images.length;
}'''


def page_url(index_html):
    fp = os.path.realpath(index_html)
    if not fp.startswith(ROOT + os.sep):
        sys.exit(f'{index_html}: must live under {ROOT} (it is served from there)')
    return BASE + '/' + urllib.parse.quote(os.path.relpath(fp, ROOT)) + '?poster'


async def capture(index_html, out_dir, widths):
    """Render the build at each width; write <section>-<w>.png into out_dir; return the manifest."""
    out_dir.mkdir(parents=True, exist_ok=True)
    url = page_url(index_html)
    man = {'page': os.path.realpath(index_html), 'url': url, 'captured': time.strftime('%Y-%m-%d %H:%M:%S'),
           'tool': 'regress.py', 'widths': {}}
    written = set()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=['--hide-scrollbars', '--force-color-profile=srgb'])
        for w in widths:
            h = HEIGHTS.get(w, 900)
            ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1, reduced_motion='reduce')
            await ctx.route(BASE + '/**', serve)
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            await pg.goto(url, wait_until='load'); await pg.wait_for_timeout(400)
            H = await pg.evaluate('document.documentElement.scrollHeight')
            for y in range(0, H, int(h * 0.8)):
                await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(40)
            await pg.evaluate(SETTLE_JS)
            await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(400)
            await pg.evaluate(SETTLE_JS)
            secs = await pg.evaluate(SECTIONS_JS)
            full = Image.open(io.BytesIO(await pg.screenshot(full_page=True, animations='disabled'))).convert('RGB')
            for s in secs:
                top, bot = max(0, s['top']), min(full.height, s['bottom'])
                if bot - top < 2: continue
                fn = f"{s['name']}-{w}.png"
                full.crop((0, top, full.width, bot)).save(out_dir / fn); written.add(fn)
            # menus: open each visible one from script, save the top of the viewport down to the panel's foot
            menus = await pg.evaluate(r'''() => [...document.querySelectorAll('[data-menu-btn]')].map((btn, i) => {
                const r = btn.getBoundingClientRect(), cs = getComputedStyle(btn);
                return { i, id: btn.getAttribute('aria-controls') || ('menu-' + i), vis: r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' };
              }).filter(m => m.vis)''')
            for m in menus:
                await pg.evaluate('scrollTo(0,0)')
                await pg.evaluate(f"document.querySelectorAll('[data-menu-btn]')[{m['i']}].click()")
                await pg.wait_for_timeout(350)
                await pg.evaluate(SETTLE_JS)
                foot = await pg.evaluate(f'''(() => {{ const p = document.getElementById({json.dumps(m['id'])});
                    if (!p || p.hidden) return 0; const r = p.getBoundingClientRect(); return Math.ceil(r.bottom); }})()''')
                if foot > 0:
                    clip = {'x': 0, 'y': 0, 'width': w, 'height': min(h, foot + 24)}
                    im = Image.open(io.BytesIO(await pg.screenshot(clip=clip, animations='disabled'))).convert('RGB')
                    fn = f"menu-{m['id']}-{w}.png"; im.save(out_dir / fn); written.add(fn)
                    secs.append({'name': f"menu-{m['id']}", 'tag': 'menu', 'top': 0, 'bottom': clip['height']})
                await pg.evaluate(f"document.querySelectorAll('[data-menu-btn]')[{m['i']}].click()")
                await pg.wait_for_timeout(250)
            man['widths'][str(w)] = {'page_height': full.height, 'sections': secs, 'console_errors': errs}
            print(f'  {w}: {len(secs)} captures, page {full.height}px' + (f', console: {errs}' if errs else ''))
            await ctx.close()
        await b.close()
    for f in out_dir.glob('*.png'):          # drop captures of sections this build no longer has
        if f.name not in written: f.unlink()
    (out_dir / 'manifest.json').write_text(json.dumps(man, indent=1))
    return man


def diff(a_path, b_path, tol):
    """Percent of changed pixels over the union canvas (area only one image covers counts as changed)."""
    a = Image.open(a_path).convert('RGB'); b = Image.open(b_path).convert('RGB')
    W, H = max(a.width, b.width), max(a.height, b.height)
    ca = Image.new('RGB', (W, H), PAD); ca.paste(a, (0, 0))
    cb = Image.new('RGB', (W, H), PAD); cb.paste(b, (0, 0))
    A = np.asarray(ca, dtype=np.int16); B = np.asarray(cb, dtype=np.int16)
    mask = np.abs(A - B).max(axis=2) > tol
    cover = np.zeros((H, W), bool); cover[:min(a.height, b.height), :min(a.width, b.width)] = True
    mask |= ~cover
    return 100.0 * mask.sum() / mask.size, a, b, mask


def side_by_side(a, b, mask, path, title):
    W, H = mask.shape[1], mask.shape[0]
    base = Image.new('RGB', (W, H), PAD); base.paste(b, (0, 0))
    dim = (np.asarray(base, dtype=np.float32) * 0.3).astype(np.uint8)
    dim[mask] = (255, 48, 48)
    panels = [a, b, Image.fromarray(dim)]
    names = ['baseline', 'new', 'changed pixels']
    gap, head = 16, 34
    out = Image.new('RGB', (sum(p.width for p in panels) + gap * 2, max(p.height for p in panels) + head), (24, 24, 28))
    d = ImageDraw.Draw(out); x = 0
    for p, n in zip(panels, names):
        out.paste(p, (x, head)); d.text((x + 8, 10), f'{n}  ({p.width}x{p.height})', fill=(235, 235, 235)); x += p.width + gap
    d.text((out.width - 8 - 7 * len(title), 10), title, fill=(255, 200, 80))
    out.save(path)


def main():
    args = sys.argv[1:]
    def opt(k, d):
        if k in args: i = args.index(k); v = args[i + 1]; del args[i:i + 2]; return v
        return d
    widths = [int(x) for x in opt('--widths', '1440,390').split(',')]
    tol = int(opt('--tol', '16')); limit = float(opt('--limit', '0.5')); label = opt('--label', None)
    if len(args) != 3 or args[0] not in ('capture', 'compare'):
        print(__doc__); sys.exit(2)
    mode, rnd, index_html = args
    if mode == 'capture':
        out = BASELINE / rnd
        print(f'capture {index_html} -> {out}')
        man = asyncio.run(capture(index_html, out, widths))
        for w, d in man['widths'].items():
            print(f'  {w}: ' + ', '.join(s['name'] for s in d['sections']))
        return
    base = BASELINE / rnd
    if not (base / 'manifest.json').exists():
        sys.exit(f'no baseline {base}: run  regress.py capture {rnd} <index.html>  first')
    label = label or Path(os.path.realpath(index_html)).parent.name
    run = COMPARE / f'{rnd}-vs-{label}'; new = run / 'new'
    print(f'compare {index_html} ({label}) against baseline {rnd}')
    man_new = asyncio.run(capture(index_html, new, widths))
    man_old = json.loads((base / 'manifest.json').read_text())
    for f in run.glob('*.png'): f.unlink()      # side-by-sides from an earlier run of this pair
    rows, over = [], 0
    for w in widths:
        old_names = [s['name'] for s in man_old['widths'].get(str(w), {}).get('sections', [])]
        new_names = [s['name'] for s in man_new['widths'][str(w)]['sections']]
        for n in old_names + [n for n in new_names if n not in old_names]:
            a, b = base / f'{n}-{w}.png', new / f'{n}-{w}.png'
            if not a.exists() or not b.exists():
                rows.append((n, w, '', '', 100.0, 'removed' if a.exists() else 'added')); over += 1; continue
            pct, ia, ib, mask = diff(a, b, tol)
            verdict = 'same' if pct == 0 else ('CHANGED' if pct > limit else 'ok')
            if pct > limit:
                over += 1
                side_by_side(ia, ib, mask, run / f'{n}-{w}.png', f'{n} @ {w}: {pct:.2f}% changed')
            rows.append((n, w, f'{ia.width}x{ia.height}', f'{ib.width}x{ib.height}', pct, verdict))
    print(f"\n{'section':<22}{'width':>6}  {'baseline':>11}  {'new':>11}  {'changed':>8}  verdict")
    for n, w, sa, sb, pct, v in rows:
        print(f'{n:<22}{w:>6}  {sa:>11}  {sb:>11}  {pct:>7.2f}%  {v}')
    (run / 'report.tsv').write_text('section\twidth\tbaseline\tnew\tchanged_pct\tverdict\n' +
                                    ''.join(f'{n}\t{w}\t{sa}\t{sb}\t{pct:.3f}\t{v}\n' for n, w, sa, sb, pct, v in rows))
    print(f'\n{over} section capture(s) over {limit}% (tolerance {tol}/255). Side-by-sides and report.tsv: {run}')
    sys.exit(1 if over else 0)


if __name__ == '__main__':
    main()
