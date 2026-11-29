# Round E: one colour grade for every photo on the page (system.md -> Imagery).
# grade(): exposure normalised to one midtone, a soft S-curve, chroma normalised to one level,
# shadows pulled to the canvas hue (black point lifted to #141019), highlights warmed 4%.
# The same function and the same constants for every photo; nothing is mirrored.
import numpy as np, os, sys
from PIL import Image
A = '/home/claude/vault-new/assets/'
OUT = '/home/claude/vault-new/09-Prototypes/north-star-v2/e/'

MID = 0.33            # target median luminance
CHROMA = 0.24         # target 80th-percentile saturation
BLACK = np.array([0x14, 0x10, 0x19]) / 255.0   # the canvas, lifted
WARM = np.array([1.04, 1.00, 0.955])           # highlights, +4% warm

def lum(a): return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
def sm(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

def grade(a):
    # 1. exposure: one midtone for every photo (gamma on luminance, so highlights don't clip)
    med = np.median(lum(a))
    g = np.clip(np.log(MID) / np.log(max(med, 1e-3)), 0.75, 1.6)
    L = lum(a)[..., None]
    a = a * np.where(L > 1e-4, np.power(np.maximum(L, 1e-4), g) / np.maximum(L, 1e-4), 1)
    a = np.clip(a, 0, 1)
    # 2. soft S-curve on luminance
    L = lum(a)[..., None]
    Lc = L + 0.10 * np.sin((L - 0.5) * np.pi) * (1 - np.abs(2 * L - 1)) * 0.9
    a = np.clip(a * np.where(L > 1e-4, Lc / np.maximum(L, 1e-4), 1), 0, 1)
    # 3. chroma: one level for every photo
    L = lum(a)[..., None]
    mx, mn = a.max(-1), a.min(-1); s = (mx - mn) / np.maximum(mx, 1e-3)
    k = np.clip(CHROMA / max(np.percentile(s, 80), 1e-3), 0.7, 1.15)
    a = np.clip(L + (a - L) * k, 0, 1)
    # 4. highlights warmed
    L = lum(a)[..., None]
    a = a * (1 + sm(L, 0.5, 0.95) * (WARM - 1))
    # 5. shadows to the canvas hue: the black point becomes #141019, shadows lean violet
    L = lum(a)[..., None]
    w = 1 - sm(L, 0.0, 0.30)
    a = a * (1 - w * 0.10 * np.array([0.10, 0.08, -0.12]))
    a = BLACK + a * (1 - BLACK)
    return np.clip(a, 0, 1)

def load(p): return np.asarray(Image.open(p).convert('RGB')).astype(np.float32) / 255
def save(a, name, width=None, q=80):
    im = Image.fromarray((a * 255).round().astype(np.uint8))
    if width and im.width > width: im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    p = OUT + name; im.save(p, quality=q, method=6)
    kb = os.path.getsize(p) // 1024
    print(f'{name:18s} {im.width}x{im.height} {kb} KB  median {np.median(lum(a)):.2f}')
    assert kb <= 300, name

JOBS = {
    'hero':  ('generated/scene-homeowner-phone-v1-3x4.webp', 'hero-e.webp', 1200),
    'proof': ('../09-Prototypes/product-states-v3/proof-bookshelf.webp', 'proof-e.webp', 1000),
    'wash':  ('footer-montage/footer-m-clip-p-pressure-wash-v1-still.webp', 'ppl-wash.webp', 1280),
    'paint': ('footer-montage/footer-m-clip-5-paint-v1-still.webp', 'ppl-paint.webp', 1280),
    'biz':   ('round-4/C/r4-C-business-owner-phone-v2.webp', 'biz-e.webp', 1200),
}
if __name__ == '__main__':
    for k in sys.argv[1:] or JOBS:
        src, name, w = JOBS[k]
        a = load(A + src)
        print(f'{k}: source median {np.median(lum(a)):.2f}')
        save(grade(a), name, w)
