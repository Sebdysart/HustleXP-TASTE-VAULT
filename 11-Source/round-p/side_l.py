# K.1 | L | its best reference, per section, each scaled to the same width (side/<section>.png)
import sys
from PIL import Image, ImageDraw
K1 = '/home/claude/north-star/tools/baseline/k1/'
L = '/home/claude/north-star/work-full-l/shots/secs/' + (sys.argv[1] if len(sys.argv) > 1 else 'c') + '/'
R = '/home/claude/vault-new/05-References/landing/'
LIVE = '/home/claude/north-star/research-l/live/'
PAIRS = {
    'header':   [LIVE + 'nav-home-1440-top.png', LIVE + 'nav-home-1440-scroll400.png'],
    'hero':     [R + 'ref-hero-uber-1440.webp', R + 'ref-hero-doordash-1440.webp'],
    'trust':    [R + 'ref-trust-mercury-1440.webp', R + 'ref-trust-wise-1440-1.webp'],
    'nd':       [R + 'ref-howitworks-mercury-1440-2.webp', R + 'ref-truststrip-wise-1440.webp'],
    'services': [R + 'ref-services-uber-1440.webp', R + 'ref-services-thumbtack-1440.webp'],
    'how':      [R + 'ref-howitworks-ramp-1440-1.webp', R + 'ref-howitworks-linear-1440-1.webp'],
    'ppl':      [R + 'ref-media-apple-1440.webp', R + 'ref-media-figma-1440.webp'],
    'business': [R + 'ref-business-doordash-1440.webp', R + 'ref-business-square-1440.webp'],
}
W = 900
def fit(p):
    im = Image.open(p).convert('RGB'); return im.resize((W, round(im.height * W / im.width)))
for sec, refs in PAIRS.items():
    cols = [('K.1', [fit(K1 + f'{sec}-1440.png')]), ('L', [fit(L + f'{sec}-1440.png')]), ('reference', [fit(r) for r in refs])]
    H = max(sum(i.height + 12 for i in ims) for _, ims in cols) + 36
    out = Image.new('RGB', (W * 3 + 48, H), (24, 24, 28)); d = ImageDraw.Draw(out)
    for c, (name, ims) in enumerate(cols):
        x = c * (W + 24); d.text((x + 6, 10), name, fill=(240, 240, 240)); y = 36
        for im in ims: out.paste(im, (x, y)); y += im.height + 12
    out.save(f'/home/claude/north-star/work-full-l/side/{sec}.png'); print(sec, out.size)
