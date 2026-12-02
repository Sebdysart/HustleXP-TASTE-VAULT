"""Blind pool for the judge: fomo reference frames (letterbox cropped) + v3 and v2 key frames, all 440x248, random IDs.
The key stays here (judge-key.json); the judge only sees the pool folder."""
import glob, json, random, subprocess, os
from PIL import Image
POOL = '/tmp/judge-pool'; os.makedirs(POOL, exist_ok=True)
for f in glob.glob(POOL + '/*'): os.remove(f)
items = []
ref = '/home/claude/hustlexp-taste-vault/05-References/video'
for f in sorted(glob.glob(ref + '/*/*.jpg')):
    im = Image.open(f).convert('RGB'); w, h = im.size; ch = round(w * 9 / 16); top = (h - ch) // 2
    items.append(('ref', os.path.relpath(f, ref), im.crop((0, top, w, top + ch))))
def grab(src, t):
    out = f'/tmp/jg-{os.path.basename(src)}-{t}.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', src, '-frames:v', '1', out], check=True)
    return Image.open(out).convert('RGB')
V3 = {'A': [1.55], 'B': [4.0, 5.4, 8.6], 'Z': [10.25, 11.6], 'C': [13.2], 'D': [15.0, 16.1], 'N': [19.6, 20.9], 'E': [22.0], 'F': [26.4]}
for s, ts in V3.items():
    for t in ts: items.append(('v3', f'{s}@{t}', grab('out/hustlexp-launch-v3-a1e1.mp4', t)))
V2 = {'A': [1.3], 'B': [3.9], 'C': [10.2], 'D': [13.0], 'E': [15.9], 'F': [19.2]}
for s, ts in V2.items():
    for t in ts: items.append(('v2', f'{s}@{t}', grab('hustlexp-launch-v2.mp4', t)))
random.seed(20261203); random.shuffle(items)
key = {}
for i, (src, name, im) in enumerate(items):
    pid = f'{random.randrange(16**4):04x}{i:02d}'
    im.resize((440, 248), Image.LANCZOS).save(f'{POOL}/{pid}.png'); key[pid] = [src, name]
json.dump(key, open('judge-key.json', 'w'), indent=1); print(len(items), 'images in', POOL)
