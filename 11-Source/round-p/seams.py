# L2 (brief item 3): before/after frames of each hero loop seam, L-pre (round L: 0.5 s dissolve) vs L2, from the encoded
# files the page plays. Each row: the middle of the dissolve, the last two frames, then the first two (where the file
# loops back). Also the sharpness dip (variance of the Laplacian, as % of the clip's median) across the seam: a dissolve
# between different poses softens the frame, so the dip measures the ghosting.
import subprocess, numpy as np
from PIL import Image, ImageDraw
V = '/home/claude/vault-new/09-Prototypes/north-star-v2/'
XF = {'pre': {k: 0.5 for k in ('hero-gutters', 'hero-tv', 'hero-faucet', 'hero-cleaning')},
      'l2': {'hero-gutters': 0.17, 'hero-tv': 0.17, 'hero-faucet': 0.17, 'hero-cleaning': 0}}
def load(path, w=240):
    W, H = [int(x) for x in subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', path]).decode().split(',')]
    fps = eval(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', path]).decode())
    h = round(w * H / W); h -= h % 2
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-vf', f'scale={w}:{h}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3), fps
def sharp(f):
    g = f.mean(axis=2); lap = 4 * g[1:-1, 1:-1] - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:]
    return lap.var()
report = []
for clip in ('hero-gutters', 'hero-tv', 'hero-faucet', 'hero-cleaning'):
    rows = []
    for tag, d in (('pre', 'l-pre'), ('l2', 'l')):
        F, fps = load(f'{V}{d}/video/{clip}.mp4'); n = len(F); xf = XF[tag][clip]
        S = np.array([sharp(f) for f in F]); med = np.median(S)
        x = round(xf * fps)
        win = S[n - x:] if x else S[[n - 1, 0]]
        dip = 100 * (1 - win.min() / med)
        cells = []
        if x: cells.append((F[n - max(1, x // 2)], f'{tag} mid-dissolve'))
        cells += [(F[n - 2], f'{tag} last-1'), (F[n - 1], f'{tag} last'), (F[0], f'{tag} first (loops)'), (F[1], f'{tag} first+1')]
        rows.append(cells)
        soft = int((S < 0.85 * med).sum())   # frames more than 15% softer than the clip's median: the ghosted ones
        report.append(f'{clip:14s} {tag:3s} loop {n / fps:4.2f}s  ' + (f'dissolve {xf}s ({x} frames)' if x else 'hard cut   ') + f'  deepest seam dip {dip:4.1f}%  ghosted frames {soft:2d} of {n} ({100 * soft / n:4.1f}% of the loop, {soft / fps:.2f}s per cycle)')
    h, w = rows[0][0][0].shape[:2]
    cols = max(len(r) for r in rows)
    sheet = Image.new('RGB', (cols * (w + 8) + 8, len(rows) * (h + 24) + 8), (28, 28, 32)); dr = ImageDraw.Draw(sheet)
    for r, cells in enumerate(rows):
        for c, (im, lab) in enumerate(cells):
            x0 = 8 + c * (w + 8); y0 = 8 + r * (h + 24)
            sheet.paste(Image.fromarray(im), (x0, y0 + 18)); dr.text((x0, y0 + 2), lab, fill=(255, 220, 120))
    sheet.save(f'seams/{clip}.png')
open('seams/report.txt', 'w').write('\n'.join(report) + '\n'); print('\n'.join(report))
