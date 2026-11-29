# Round L fix pass (brief L2 item 3): loops without ghosting. For each hero clip, search the longest loop [s, e) the
# source allows (at least LMIN s) for the best seam, two ways, on the crop the page shows:
#   hard cut: the file plays s..e-1 and jumps back to s. Seamless when frame s looks like the frame that would follow
#             e-1 (frame e). Cost = mean |F[s] - F[e]| (e < n) against the clip's median frame step (1.0 = as smooth
#             as an ordinary frame). Accepted when cost <= HARD_TOL.
#   crossfade: the last x frames of [s, e) dissolve into the x frames before s (x = 0.15-0.25 s). Cost = how different
#             the blended pairs look (pose) and move (motion), again in median-step units: 1.0 means the two frames
#             mixed in the dissolve differ by one ordinary frame step, so there is nothing to double.
# Prints the best candidates per clip and writes tmp/loop2/best.json (the pick: mode, s, e, xf).
import subprocess, sys, json, os, numpy as np
A = '/home/claude/vault-new/assets/'
CLIPS = {  # name: (source, crop w:h:x:y)  -- the same crops encode_l.py shows
    'hero-gutters':  ('/home/claude/north-star/newvid/v1.mp4', '1286:1608:0:0'),
    'hero-tv':       (A + 'footer-montage/footer-m-clip-d-drill-v1-blurred.mp4', '1440:1080:200:0'),
    'hero-faucet':   (A + 'footer-montage/footer-m-clip-1-arrive-v1.mp4', '960:720:200:0'),
    'hero-cleaning': (A + 'footer-montage/footer-m-clip-2-walkup-v1.mp4', '960:720:100:0'),
}
LMIN = 4.5
HARD_TOL = 1.6
XFS = (0.15, 0.17, 0.20, 0.25)
OUT = '/home/claude/north-star/work-full-l/tmp/loop2/'

def frames(src, crop, w=128):
    fps = eval(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', src]).decode().strip())
    cw, ch = [int(x) for x in crop.split(':')[:2]]; h = round(w * ch / cw)
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'crop={crop},scale={w}:{h}:flags=area,format=gray', '-f', 'rawvideo', '-'])
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32), fps

def search(name):
    src, crop = CLIPS[name]
    F, fps = frames(src, crop); n = len(F)
    step = np.abs(np.diff(F, axis=0)).mean(axis=(1, 2))         # ordinary frame-to-frame change
    med = float(np.median(step))
    V = np.abs(np.diff(F, axis=0))
    lmin = round(LMIN * fps)
    hard, fade = [], []
    for s in range(0, n):
        for e in range(s + lmin, n):                               # hard cut needs frame e to exist
            c = np.abs(F[s] - F[e]).mean() / med
            hard.append((c, s, e))
    for xf in XFS:
        x = round(xf * fps)
        for s in range(x, n):
            for e in range(s + lmin, n + 1):
                a = F[e - x:e]; b = F[s - x:s]
                pose = np.abs(a - b).mean() / med
                ia = np.arange(e - x, e - 1); ib = np.arange(s - x, s - 1)
                mot = (np.abs(V[ia] - V[ib]).mean() / med) if len(ia) else 0
                fade.append((pose + 0.5 * mot, s, e, xf, pose, mot))
    hard.sort(); fade.sort()
    return fps, n, med, hard, fade

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    out = {}
    for k in sys.argv[1:] or CLIPS:
        fps, n, med, hard, fade = search(k)
        print(f'{k}: fps {fps} frames {n} ({n / fps:.2f}s), median step {med:.2f}')
        # the longest windows first: among loops within 0.5 s of the longest possible, the best of each kind
        def longest(cands, key_len):
            best = {}
            for c in cands:
                L = key_len(c)
                best.setdefault(L, c)
            return best
        print('  hard cuts (cost in median steps; <= %.1f passes):' % HARD_TOL)
        for c, s, e in hard[:6]: print(f'    cost {c:5.2f}  s {s / fps:5.2f}  e {e / fps:5.2f}  len {(e - s) / fps:4.2f}')
        print('  crossfades:')
        for c, s, e, xf, p, m in fade[:6]: print(f'    cost {c:5.2f}  s {s / fps:5.2f}  e {e / fps:5.2f}  len {(e - s) / fps:4.2f}  xf {xf}  pose {p:5.2f} motion {m:5.2f}')
        # long-loop view: best hard cut and best crossfade with len >= 5.0 s where the source allows it
        for lab, cands, L in (('hard', hard, lambda c: c[2] - c[1]), ('fade', fade, lambda c: c[2] - c[1])):
            for want in (5.5, 5.0, 4.75):
                sel = [c for c in cands if L(c) >= round(want * fps)]
                if sel:
                    c = sel[0]
                    print(f'  best {lab} with len >= {want}s: cost {c[0]:5.2f} s {c[1] / fps:5.2f} e {c[2] / fps:5.2f} len {L(c) / fps:4.2f}' + (f' xf {c[3]}' if lab == 'fade' else ''))
        h = hard[0]; f = fade[0]
        out[k] = {'fps': fps, 'median_step': med,
                  'hard': {'cost': float(h[0]), 's': h[1] / fps, 'e': h[2] / fps},
                  'fade': {'cost': float(f[0]), 's': f[1] / fps, 'e': f[2] / fps, 'xf': f[3]}}
    json.dump(out, open(OUT + 'search.json', 'w'), indent=1)
