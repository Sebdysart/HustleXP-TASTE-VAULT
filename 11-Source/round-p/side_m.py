# Round M side-by-sides: round L | round M for each changed section, at 1440 and 390, from the regression baselines
# (tools/baseline/l2 and tools/baseline/m: ?poster, reduced motion, the After state). Plus 2x close-ups of the small S1
# states and the hover frames of a smoked chip (round L's sweep mid-pass against round M at the same moment).
# Output: work-full-m/side/<section>-<w>.png, side/s1-closeups.png, side/hover-chip.png
import asyncio, io, sys
from PIL import Image, ImageDraw
from playwright.async_api import async_playwright
sys.path.insert(0, '/home/claude/north-star/work-full-m')
from common import *
B = '/home/claude/north-star/tools/baseline/'
OUTD = '/home/claude/north-star/work-full-m/side/'
BG, INK, HEAD = (24, 24, 28), (235, 235, 235), 40
def pair(a, b, title, path, names=('Round L', 'Round M')):
    gap = 24
    out = Image.new('RGB', (a.width + b.width + gap, max(a.height, b.height) + HEAD), BG); d = ImageDraw.Draw(out)
    out.paste(a, (0, HEAD)); out.paste(b, (a.width + gap, HEAD))
    d.text((8, 12), f'{names[0]}  ({a.width}x{a.height})', fill=INK); d.text((a.width + gap + 8, 12), f'{names[1]}  ({b.width}x{b.height})', fill=INK)
    d.text((out.width - 8 - 7 * len(title), 12), title, fill=(255, 200, 80))
    out.save(path)
for sec, note in [('hero', '"handled." in the mark\'s facets; Quote chosen and the Quote reviewed check in the mark\'s colors'),
                  ('services', 'the characters whole'), ('how', 'stage bars, the Quote reviewed check and the active step in the mark\'s colors'),
                  ('faq', 'head at the section size; Contact support smoked'), ('footer', 'head at the section size; the faceted primary'),
                  ('header', 'unchanged page; the preview switch in the nav row\'s empty middle')]:
    for w in (1440, 390):
        a = Image.open(f'{B}l2/{sec}-{w}.png').convert('RGB'); b = Image.open(f'{B}m/{sec}-{w}.png').convert('RGB')
        pair(a, b, f'{sec} @ {w}: {note}', f'{OUTD}{sec}-{w}.png'); print('side', sec, w)
async def closeups():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--force-color-profile=srgb'])
        shots = {}
        for mode, q in (('L', '&compare=before'), ('M', '')):
            ctx, pg, errs = await page(br, 1440, 900, 2, rm='reduce'); await pg.goto(BASE + PAGE + '?poster' + q); await pg.wait_for_timeout(600)
            await pg.add_style_tag(content='.cmp{visibility:hidden !important} .nav{position:relative !important}')
            row = []
            for sel in ['#hero-h', '.stage .q-tags', '.stage .q-act', '.t-ask .t-text', '.how .proof.pq', '.proof-body .life']:
                el = await pg.query_selector(sel); await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(150)
                bb = await el.bounding_box(); pad = 40 if sel == '.t-ask .t-text' else 8
                clip = {'x': bb['x'] - pad, 'y': bb['y'] - 8, 'width': bb['width'] + pad + 8, 'height': bb['height'] + 16}
                row.append(Image.open(io.BytesIO(await pg.screenshot(clip=clip))).convert('RGB'))
            shots[mode] = row; await ctx.close()
        await br.close()
    W = max(sum(i.width for i in r) for r in shots.values()); rows = []
    for k in ('L', 'M'):
        r = shots[k]; im = Image.new('RGB', (sum(i.width for i in r[1:]) + 16 * len(r), max(i.height for i in r[1:])), BG); x = 0
        for i in r[1:]: im.paste(i, (x, 0)); x += i.width + 16
        rows.append((k, r[0], im))
    H = sum(h.height + s.height + HEAD + 24 for _, h, s in rows)
    out = Image.new('RGB', (max(max(h.width, s.width) for _, h, s in rows), H), BG); d = ImageDraw.Draw(out); y = 0
    for k, h, s in rows:
        d.text((8, y + 12), 'Round ' + k + ' (2x): the headline; the hero card\'s tags and action; step 1\'s stage bar; step 2\'s proof chip; step 3\'s tracker', fill=INK)
        out.paste(h, (0, y + HEAD)); out.paste(s, (0, y + HEAD + h.height + 8)); y += HEAD + h.height + s.height + 24
    out.save(OUTD + 's1-closeups.png'); print('side s1-closeups')
async def hover():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        frames = []
        for mode, q in (('L', '?compare=before'), ('M', '')):
            ctx, pg, errs = await page(br, 1440, 900, 2); await pg.goto(BASE + PAGE + q); await pg.wait_for_timeout(1500)
            await pg.add_style_tag(content='.cmp{visibility:hidden !important}')
            el = await pg.query_selector('.svc-more li:nth-child(3) .btn-sec'); await el.scroll_into_view_if_needed(); await pg.mouse.move(2, 2); await pg.wait_for_timeout(1600)
            bb = await el.bounding_box(); clip = {'x': bb['x'] - 12, 'y': bb['y'] - 12, 'width': bb['width'] + 24, 'height': bb['height'] + 24}
            row = [Image.open(io.BytesIO(await pg.screenshot(clip=clip))).convert('RGB')]
            await pg.mouse.move(bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2)
            for t in (180, 200, 200):
                await pg.wait_for_timeout(t); row.append(Image.open(io.BytesIO(await pg.screenshot(clip=clip))).convert('RGB'))
            frames.append((mode, row)); await ctx.close()
        await br.close()
    w, h = frames[0][1][0].width, frames[0][1][0].height
    out = Image.new('RGB', (4 * (w + 16), 2 * (h + HEAD)), BG); d = ImageDraw.Draw(out)
    for r, (mode, row) in enumerate(frames):
        d.text((8, r * (h + HEAD) + 12), f'Round {mode}: at rest, then hovered at about 180, 380 and 580 ms (2x)', fill=INK)
        for c, im in enumerate(row): out.paste(im, (c * (w + 16), r * (h + HEAD) + HEAD))
    out.save(OUTD + 'hover-chip.png'); print('side hover-chip')
if "--hover" not in sys.argv: asyncio.run(closeups())
asyncio.run(hover())
