# Round O: the demo card's proof photos (stage 4), one per job, 4:3 like the product's own (public/demo/proof-*.webp).
#   tv, faucet, cleaning: the product's demo proof photos (wt-footer/public/demo, 1200 x 900, generated, shipped in the
#     product's /demo), scaled to 728 wide (the card's photo is at most 364 css px wide: 2x)
#   gutters: the product has none (gutters is the landing's own job), so a still from the founder's gutter clip
#     (assets/montage/gutters-v1.mp4, 1286 x 1608, the hero clip's source): 2.7 s, the bucket full of the cleared leaves
#     on the ladder; cropped clear of his head and of the ladder's printed labels, kept at the source's own pixels
#     (472 x 354, never upscaled)
# usage: python3 proof/make.py
import subprocess
from PIL import Image
OUT = '/home/claude/north-star/work-full-o/proof/out/'
D = '/home/claude/wt-footer/public/demo/'
for k in ('tv', 'faucet', 'cleaning'):
    im = Image.open(D + f'proof-{k}.webp').convert('RGB')
    assert im.size == (1200, 900), im.size
    im.resize((728, 546), Image.LANCZOS).save(OUT + f'proof-{k}.webp', quality=74, method=6)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '2.7', '-i', '/home/claude/vault-new/assets/montage/gutters-v1.mp4', '-frames:v', '1', '/tmp/proof-g.png'], check=True)
im = Image.open('/tmp/proof-g.png').convert('RGB')
assert im.size == (1286, 1608), im.size
im.crop((478, 985, 950, 1339)).save(OUT + 'proof-gutters.webp', quality=78, method=6)
import os
for f in sorted(os.listdir(OUT)): print(f, Image.open(OUT + f).size, os.path.getsize(OUT + f) // 1024, 'KB')
