# Round L: find the loop window for each hero clip. For a loop [s, e) with a crossfade of XF built into its end, the
# frames blended are source (e - XF + k) and (s - XF + k), k in [0, XF). Cost = how different those frame pairs look
# (pose) + how differently they move (frame-to-frame motion), on the crop the page shows. Lowest cost wins.
import subprocess, sys, json, numpy as np
A = '/home/claude/vault-new/assets/'
CLIPS = {  # name: (source, crop w:h:x:y)
    'hero-gutters':  ('/home/claude/north-star/newvid/v1.mp4', '1286:1608:0:0'),
    'hero-tv':       (A + 'footer-montage/footer-m-clip-d-drill-v1-blurred.mp4', '1440:1080:200:0'),
    'hero-faucet':   (A + 'footer-montage/footer-m-clip-1-arrive-v1.mp4', '960:720:200:0'),
    'hero-cleaning': (A + 'footer-montage/footer-m-clip-2-walkup-v1.mp4', '960:720:100:0'),
}
def frames(src, crop, w=96):
    fps = eval(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=r_frame_rate','-of','csv=p=0',src]).decode().strip())
    cw, ch = [int(x) for x in crop.split(':')[:2]]; h = round(w * ch / cw)
    raw = subprocess.check_output(['ffmpeg','-v','error','-i',src,'-vf',f'crop={crop},scale={w}:{h},format=gray','-f','rawvideo','-'])
    a = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
    return a, fps
def best(name, XF=0.5, Lmin=3.0):
    src, crop = CLIPS[name]
    F, fps = frames(src, crop); n = len(F); x = round(XF * fps)
    V = np.abs(np.diff(F, axis=0))          # motion energy per frame
    res = []
    for s in range(x, n):
        for e in range(s + round(Lmin * fps), n + 1):
            a = F[e - x:e]; b = F[s - x:s]
            pose = np.abs(a - b).mean()
            ia = np.arange(e - x, e - 1); ib = np.arange(s - x, s - 1)
            mot = np.abs(V[ia] - V[ib]).mean() if len(ia) else 0
            res.append((pose + 0.5 * mot, s / fps, e / fps, pose, mot))
    res.sort()
    return fps, n / fps, res[:8]
if __name__ == '__main__':
    out = {}
    for k in sys.argv[1:] or CLIPS:
        fps, D, top = best(k)
        print(k, f'fps {fps} dur {D:.2f}')
        for c, s, e, p, m in top: print(f'   cost {c:6.2f}  s {s:5.2f}  e {e:5.2f}  len {e-s:4.2f}  pose {p:5.2f} motion {m:5.2f}')
        out[k] = top[0][1:3]
    json.dump(out, open('/home/claude/north-star/work-full-l/tmp/loop/best.json', 'w'), indent=1)
