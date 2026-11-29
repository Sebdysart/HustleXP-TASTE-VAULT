# L2 (brief L2, "check and deliver"): each section as L-pre | L2 | its best reference, each scaled to the same width
# (side-l2/<section>.png). L-pre = the round L baseline capture (tools/baseline/l), L2 = shots/secs/<tag>.
import sys
from PIL import Image, ImageDraw
PRE = '/home/claude/north-star/tools/baseline/l/'
L2 = (('/home/claude/north-star/work-full-l/shots/secs/' + sys.argv[1]) if len(sys.argv) > 1 else '/home/claude/north-star/tools/baseline/l2') + '/'
R = '/home/claude/vault-new/05-References/landing/'
RS = '/home/claude/north-star/research-l/'
PS = '/home/claude/vault-new/05-References/product-states/'
PAIRS = {
    'hero':     [R + 'ref-hero-uber-1440.webp', PS + 'ps-customer-intake-conversation-crop.png'],
    'trust':    [R + 'ref-trust-mercury-1440.webp', RS + 'dash/crop-dash-pipeline.png'],
    'nd':       [R + 'ref-howitworks-mercury-1440-2.webp', R + 'ref-truststrip-wise-1440.webp'],
    'services': [R + 'ref-services-uber-1440.webp', RS + 'dash/crop-dash-tile.png'],
    'how':      [RS + 'dash/crop-task-exec.png', R + 'ref-howitworks-ramp-1440-1.webp'],
    'ppl':      [R + 'ref-media-square-1440.webp', R + 'ref-media-apple-1440.webp'],
    'business': [RS + 'live/signin-1440.png', R + 'ref-business-square-1440.webp'],
}
W = 900
def fit(p):
    im = Image.open(p).convert('RGB'); return im.resize((W, round(im.height * W / im.width)))
import os; os.makedirs('/home/claude/north-star/work-full-l/side-l2', exist_ok=True)
for sec, refs in PAIRS.items():
    for w in (1440, 390):
        if w == 390:
            cols = [('L-pre 390', [Image.open(PRE + f'{sec}-390.png').convert('RGB')]), ('L2 390', [Image.open(L2 + f'{sec}-390.png').convert('RGB')])]
            cw = 390
        else:
            cols = [('L-pre', [fit(PRE + f'{sec}-1440.png')]), ('L2', [fit(L2 + f'{sec}-1440.png')]), ('reference', [fit(r) for r in refs])]
            cw = W
        H = max(sum(i.height + 12 for i in ims) for _, ims in cols) + 36
        out = Image.new('RGB', (cw * len(cols) + 24 * (len(cols) - 1), H), (24, 24, 28)); d = ImageDraw.Draw(out)
        for c, (name, ims) in enumerate(cols):
            x = c * (cw + 24); d.text((x + 6, 10), name, fill=(240, 240, 240)); y = 36
            for im in ims: out.paste(im, (x, y)); y += im.height + 12
        out.save(f'/home/claude/north-star/work-full-l/side-l2/{sec}-{w}.png'); print(sec, w, out.size)
