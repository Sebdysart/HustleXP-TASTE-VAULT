# Round N2 icon prototypes: variants for insured, neighbors and reviewed on whole-pixel grids (stroke 2 at 20/24/32),
# rendered by Chrome at 1x and 2x and zoomed, so the variants can be judged by eye. usage: python3 icons/proto2.py out.png
import asyncio, io, math, sys
from PIL import Image, ImageDraw
from playwright.async_api import async_playwright
sys.path.insert(0, '/home/claude/north-star/work-full-n/icons')
from geo2 import *

def sym(name, S, body):
    return f'<symbol id="{name}-{S}" viewBox="0 0 {S} {S}">{body}</symbol>'

def variants():
    V = {}
    for S in (20, 24, 32):
        k = S / 24
        # ---- insured
        sh = shield_round(S)
        bolt = bolt_line(S)
        V.setdefault('ins-a bolt line + slant face', {})[S] = face(sh['poly'], slant_pt(S, 12.2, 12), knock=[(bolt, 2 + 2 * gap(S))], clip=sh['d']) + line(sh['d']) + line(bolt, cap='square')
        V.setdefault('ins-b bolt seam', {})[S] = seam_face(S, sh) + line(sh['d']) + line(bolt, cap='square')
        V.setdefault('ins-c full face, bolt cut', {})[S] = full_cut(S, sh) + line(sh['d'])
        # ---- neighbors
        hb = house_bubble(S)
        V.setdefault('nb-a house bubble', {})[S] = face(hb, slant_pt(S, 13, 12)) + line(path(hb))
        dr = door(S)
        V.setdefault('nb-b house bubble + door', {})[S] = face(hb, slant_pt(S, 13, 12), knock=[(dr, 2 + 2 * gap(S))]) + line(path(hb)) + line(dr)
        hb2 = house_bubble2(S)
        V.setdefault('nb-c house, tail right', {})[S] = face(hb2, slant_pt(S, 12.5, 12)) + line(path(hb2))
        # ---- reviewed
        fs = shield_facet(S)
        ck = check(S)
        for nm, pt in (('rev knock 12.6,11.5', (12.6, 11.5)), ('rev knock 11,12', (11, 12)), ('rev knock 14,15', (14, 15))):
            V.setdefault(nm, {})[S] = face(fs, slant_pt(S, *pt), knock=[(ck, 2 + 2 * gap(S))]) + line(path(fs)) + line(ck)
        # insured c2: nearly the whole face, a sliver left of the slant, the bolt cut
        b = [(14.2, 5.6), (8.4, 12.9), (11.5, 12.9), (9.8, 18.4), (15.6, 11.1), (12.5, 11.1)]
        b = [(S / 2 + (x - 12) * k, y * k) for x, y in b]
        V.setdefault('ins-c2 slant sliver, bolt cut', {})[S] = face(sh['poly'], slant_pt(S, 8.6, 14), knock=[(path(b), 0)], clip=sh['d']) + line(sh['d'])
        tg = tag(S)
        V.setdefault('price', {})[S] = face(tg, slant_pt(S, 13, 13), knock=[(circ(tag_hole(S)), 2 + 2 * gap(S))]) + line(path(tg)) + line(circ(tag_hole(S)))
        pn = pin(S)
        V.setdefault('local', {})[S] = face(pn, slant_pt(S, 12.5, 12), knock=[(circ(pin_hole(S)), 2 + 2 * gap(S))]) + line(path(pn)) + line(circ(pin_hole(S)))
        bb = bubble(S)
        V.setdefault('rec', {})[S] = face(bb, slant_pt(S, 15, 11), knock=[(bubble_lines(S), 2 + 2 * gap(S))]) + line(path(bb)) + line(bubble_lines(S))
    return V

async def main(out):
    V = variants()
    syms, rows = [], ''
    for i, (name, by) in enumerate(V.items()):
        for S, body in by.items(): syms.append(sym(f'v{i}', S, body.replace('ID', f'v{i}-{S}')))
        rows += '<div class="r">' + ''.join(f'<div class="c"><svg width="{S}" height="{S}"><use href="#v{i}-{S}"/></svg></div>' for S in (20, 24, 32)) + '</div>'
    sprite = '<svg width="0" height="0" style="position:absolute">' + ''.join(syms) + '</svg>'
    html = f'''<html><body style="margin:0;background:#07060B">{sprite}<style>.r{{display:flex}}.c{{width:48px;height:48px;display:grid;place-items:center}} svg{{display:block;overflow:visible;--l:#e6b6fb;--p:#7d22f7}}</style>{rows}</body></html>'''
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--force-color-profile=srgb'])
        ims = []
        for dpr in (1, 2):
            pg = await br.new_page(viewport={'width': 144, 'height': 48 * len(V)}, device_scale_factor=dpr)
            await pg.set_content(html); await pg.wait_for_timeout(200)
            ims.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB'))
        await br.close()
    z1 = ims[0].resize((ims[0].width * 5, ims[0].height * 5), Image.NEAREST)
    z2 = ims[1].resize((int(ims[1].width * 2.5), int(ims[1].height * 2.5)), Image.NEAREST)
    a1 = ims[0]; a2 = ims[1].resize(a1.size, Image.LANCZOS)
    W = z1.width + z2.width + a1.width * 2 + 260 + 40
    o = Image.new('RGB', (W, z1.height + 30), (28, 27, 33)); d = ImageDraw.Draw(o)
    o.paste(z1, (260, 30)); o.paste(z2, (260 + z1.width + 10, 30)); o.paste(a1, (260 + z1.width + z2.width + 20, 30)); o.paste(a2, (260 + z1.width + z2.width + 30 + a1.width, 30))
    for i, name in enumerate(V): d.text((8, 30 + i * 240 + 110), name, fill=(235, 233, 240))
    d.text((260, 8), '1x zoom 5 (20/24/32)', fill=(255, 205, 120)); d.text((270 + z1.width, 8), '2x zoom 2.5', fill=(255, 205, 120))
    o.save(out); print(out, o.size)
asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/north-star/work-full-n/icons/proto2.png'))
