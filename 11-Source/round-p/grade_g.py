# Round G (founder: "the images look weird, they looked better before"; brief: warm, natural, not desaturated).
# Compared side by side (tmp/cmp-grade.png: original | E grade | F grade), the originals read best; E's grade still
# cut chroma to x0.70 and darkened. So round G uses the ORIGINAL approved assets with one light warm grade, warm():
# mids and highlights +3.5% red / -4.5% blue, saturation untouched, the black point lifted to the canvas hue (#0B0910).
# warm() is a fixed per-pixel function, so the same grade is baked into a 3D LUT for the videos (ffmpeg lut3d).
import numpy as np, os, sys
from PIL import Image
import grade_e as E
A = '/home/claude/vault-new/assets/'
OUT = '/home/claude/vault-new/09-Prototypes/north-star-v2/l/'
E.OUT = OUT

WARM = np.array([1.035, 1.0, 0.955])
BLACK = np.array([0x0b, 0x09, 0x10]) / 255.0
def warm(a):
    L = E.lum(a)[..., None]
    a = a * (1 + E.sm(L, 0.12, 0.85) * (WARM - 1))
    a = BLACK + a * (1 - BLACK)
    return np.clip(a, 0, 1)

def cube(path, n=33):
    r = np.linspace(0, 1, n)
    B, G, R = np.meshgrid(r, r, r, indexing='ij')          # .cube order: red fastest
    grid = np.stack([R, G, B], -1).reshape(-1, 1, 3)
    out = warm(grid).reshape(-1, 3)
    with open(path, 'w') as f:
        f.write(f'LUT_3D_SIZE {n}\n')
        for v in out: f.write(f'{v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n')

PHOTOS = {
    'trust': ('generated/scene-driveway-handoff-v1-16x9.webp', 'trust-g.webp', 1800),
    'proof': ('../09-Prototypes/product-states-v3/proof-bookshelf.webp', 'proof-g.webp', 1000),
    'biz':   ('round-4/C/r4-C-business-owner-phone-v2.webp', 'biz-g.webp', 1200),
}
if __name__ == '__main__':
    for key in sys.argv[1:] or PHOTOS:
        src, name, w = PHOTOS[key]
        a = E.load(A + src)
        E.save(warm(a), name, w)
    cube('/home/claude/north-star/work-full-l/warm.cube')
