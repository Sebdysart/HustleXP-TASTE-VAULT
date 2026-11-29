# Round L (founder: every hero clip loops, never stops on its last frame; the people band is one montage).
# Round L fix pass (brief L2 item 3, "loops without ghosting"): each hero clip now loops the longest window whose seam
# leaves the subject's body in place (loopfind2.py; seam frames in tmp/loop2/), with either a 0.17 s dissolve built into
# the loop point (the last 0.17 s of [s, e) dissolves into the 0.17 s before s, so the file ends on the frame it starts
# on) or, for the cleaning dolly-in, a hard cut (xf 0): a dissolve across a moving camera doubles the whole scene.
# Round L's 0.5 s dissolve over 2.5-2.8 s loops doubled heads for half of every second cycle.
# 1) Hero clips: same warm grade (warm.cube), crops and codecs as round K.1.
# 2) People montage: eight shots, 2 s each, hard cuts on motion, starting with the founder's raking clip; wide / close
#    alternating. One warm grade, 24 fps, no audio. 16:9 (1280x720) for desktop and 4:5 (720x900) for phones, each a
#    two-pass encode sized to stay under 2.5 MB. The loop point is the cut from the last shot back to the rake.
#    L2: the 4:5 crops of the rake, arrive and walk-up shots re-centred on their subject (the 4:5 file fills a 4:5
#    frame, so object-position alone cannot move it).
import subprocess, os, sys
from PIL import Image
A = '/home/claude/vault-new/assets/'
FM = A + 'footer-montage/'
OUT = '/home/claude/vault-new/09-Prototypes/north-star-v2/l/video/'
LUT = '/home/claude/north-star/work-full-l/warm.cube'
TAG = ['-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']
def run(a): subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
def pre(mtx, crop, size): w, h = size.split(':'); return f'scale=in_color_matrix={mtx}:in_range=tv,format=gbrp,lut3d={LUT},crop={crop},scale={w}:{h}:flags=lanczos'
def poster(src, t, vf, out, cap=118):
    run(['ffmpeg', '-y', '-ss', f'{t:.3f}', '-i', src, '-frames:v', '1', '-vf', vf, '/tmp/poster.png'])
    q = 80
    while True:
        Image.open('/tmp/poster.png').convert('RGB').save(out, quality=q, method=6)
        if os.path.getsize(out) <= cap * 1024 or q <= 40: break
        q -= 6
    return q

# name: (source, matrix, crop, out size, h264 crf, vp9 crf, loop start, loop end, dissolve; 0 = hard cut)
# loops from loopfind2.py (L2). gutters: the whole clip, he stays on the ladder. tv and faucet: the steady phase only
# (after about 3.2 s he steps back from the wall / walks off with the bag, so a longer loop jumps his body at the
# seam). cleaning: the dolly-in, hard-cut from her stop at the door back to a passing stride on the path.
HERO = {
    'hero-gutters':  ('/home/claude/north-star/newvid/v1.mp4', 'bt709', '1286:1608:0:0', '720:900', 26, 37, 0.17, 5.00, 0.17),
    'hero-tv':       (FM + 'footer-m-clip-d-drill-v1-blurred.mp4', 'bt709', '1440:1080:200:0', '1280:960', 24, 35, 0.23, 3.13, 0.17),
    'hero-faucet':   (FM + 'footer-m-clip-1-arrive-v1.mp4', 'bt601', '960:720:200:0', '960:720', 25, 36, 0.46, 3.25, 0.17),
    'hero-cleaning': (FM + 'footer-m-clip-2-walkup-v1.mp4', 'bt601', '960:720:100:0', '960:720', 28, 39, 0.333, 6.00, 0),
}
def hero(name):
    src, mtx, crop, size, crf, vcrf, s, e, xf = HERO[name]
    p = pre(mtx, crop, size)
    if xf:
        fc = (f'[0:v]{p},split[s1][s2];[s1]trim={s}:{e},setpts=PTS-STARTPTS[a];[s2]trim={s - xf}:{s},setpts=PTS-STARTPTS[b];'
              f'[a][b]xfade=transition=fade:duration={xf}:offset={e - s - xf:.3f},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]')
    else:   # hard cut: the file is [s, e) and the loop jumps from its last frame straight back to s
        fc = f'[0:v]{p},trim={s}:{e},setpts=PTS-STARTPTS,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]'
    run(['ffmpeg', '-y', '-i', src, '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', str(crf),
         '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', *TAG, OUT + name + '.mp4'])
    run(['ffmpeg', '-y', '-i', src, '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'libvpx-vp9', '-crf', str(vcrf), '-b:v', '0',
         '-row-mt', '1', '-deadline', 'good', '-cpu-used', '2', *TAG, OUT + name + '.webm'])
    q = poster(src, s, p, OUT + name + '.webp')   # the loop's first frame: the load and reduced motion show where it starts
    print(name, f'loop {s}-{e} ({e - s:.2f}s, ' + (f'{xf}s dissolve)' if xf else 'hard cut)'), {x: os.path.getsize(OUT + name + x) // 1024 for x in ('.mp4', '.webm', '.webp')}, 'poster q', q, flush=True)

# the montage: (key, source, matrix, in, 16:9 crop, 4:5 crop)   2.0 s each; W = wide, C = close
SHOTS = [
    ('rake',    A + 'montage/rake-leaves-v1.mp4',                 'bt601', 0.50, '1920:1080:0:0',   '864:1080:360:0'),    # W (L2: the man and his leaf pile centred)
    ('gutters', A + 'montage/gutters-v1.mp4',                     'bt709', 1.00, '1286:723:0:330',  '1286:1607:0:0'),     # C
    ('arrive',  FM + 'footer-m-clip-1-arrive-v1.mp4',             'bt601', 3.90, '1280:720:0:0',    '576:720:412:0'),     # W (L2: centred)
    ('drill',   FM + 'footer-m-clip-d-drill-v1-blurred.mp4',      'bt709', 0.40, '1920:1080:0:0',   '864:1080:368:0'),    # C
    ('wash',    FM + 'footer-m-clip-p-pressure-wash-v1-blurred.mp4', 'bt709', 1.00, '1680:945:0:60', '864:1080:668:0'),   # W (the washer cropped out)
    ('fence',   FM + 'footer-m-clip-c-fence-talk-v1.mp4',         'bt709', 0.80, '1920:1080:0:0',   '864:1080:568:0'),    # C
    ('paint',   FM + 'footer-m-clip-5-paint-v1.mp4',              'bt601', 1.00, '1920:1080:0:0',   '864:1080:208:0'),    # W
    ('walkup',  FM + 'footer-m-clip-2-walkup-v1.mp4',             'bt601', 1.50, '1280:720:0:0',    '576:720:304:0'),     # C (L2: centred)
]
LEN = 2.0
def montage(fmt):
    size, col, kbps_h, kbps_v = {'16x9': ('1280:720', 4, 1120, 1000), '4x5': ('720:900', 5, 1000, 900)}[fmt]
    ins, parts = [], []
    for i, (k, src, mtx, t0, c169, c45) in enumerate(SHOTS):
        ins += ['-ss', f'{t0:.3f}', '-t', f'{LEN + 0.2:.2f}', '-i', src]
        crop = c169 if fmt == '16x9' else c45
        parts.append(f'[{i}:v]{pre(mtx, crop, size)},fps=24,trim=end_frame={round(LEN * 24)},setpts=PTS-STARTPTS,setsar=1[p{i}]')
    fc = ';'.join(parts) + ';' + ''.join(f'[p{i}]' for i in range(len(SHOTS))) + f'concat=n={len(SHOTS)}:v=1:a=0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]'
    name = OUT + 'ppl-montage-' + fmt
    run(['ffmpeg', '-y', *ins, '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'ffv1', '/tmp/montage-' + fmt + '.mkv'])
    m = '/tmp/montage-' + fmt + '.mkv'
    for ps in (1, 2):
        run(['ffmpeg', '-y', '-i', m, '-c:v', 'libx264', '-preset', 'slow', '-b:v', f'{kbps_h}k', '-maxrate', f'{kbps_h * 2}k', '-bufsize', f'{kbps_h * 2}k',
             '-pass', str(ps), '-passlogfile', '/tmp/x264-' + fmt, '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-g', '48', '-movflags', '+faststart', '-an', *TAG,
             '-f', 'mp4', '/dev/null' if ps == 1 else name + '.mp4'])
    for ps in (1, 2):
        run(['ffmpeg', '-y', '-i', m, '-c:v', 'libvpx-vp9', '-b:v', f'{kbps_v}k', '-pass', str(ps), '-passlogfile', '/tmp/vp9-' + fmt,
             '-row-mt', '1', '-deadline', 'good', '-cpu-used', '2' if ps == 2 else '4', '-g', '48', '-an', *TAG, '-f', 'webm', '/dev/null' if ps == 1 else name + '.webm'])
    q = poster(m, 0, 'null', name + '.webp', cap=110)
    print('ppl-montage-' + fmt, f'{len(SHOTS)} shots, {len(SHOTS) * LEN:.0f}s', {x: os.path.getsize(name + x) // 1024 for x in ('.mp4', '.webm', '.webp')}, 'poster q', q, flush=True)

if __name__ == '__main__':
    args = sys.argv[1:] or [*HERO, 'montage-16x9', 'montage-4x5']
    for a in args:
        if a in HERO: hero(a)
        else: montage(a.split('-', 1)[1])
