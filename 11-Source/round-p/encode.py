# Round I: + the founder's gutter clip (hero-gutters, 4:5, plays once, holds; poster = its first frame so the load has no jump).
# Round G: the approved montage clips as web video. One light warm grade (warm.cube = grade_g.warm(), the same
# function as the photos), a crop to the frame each slot needs, a 0.6 s crossfade of the end into the start so the
# loop has no jump, H.264 (yuv420p, +faststart, no audio) and VP9 WebM, plus a WebP poster (the loop's first frame).
import subprocess, os, sys, json
from PIL import Image
SRC = '/home/claude/vault-new/assets/footer-montage/'
OUT = '/home/claude/vault-new/09-Prototypes/north-star-v2/l/video/'
LUT = '/home/claude/north-star/work-full-l/warm.cube'
XF = 0.6
# name: (source, input matrix, crop w:h:x:y in source px, output w:h, h264 crf, vp9 crf)
CLIPS = {
    'hero-tv':       ('footer-m-clip-d-drill-v1-blurred.mp4',         'bt709',  '1440:1080:200:0', '1280:960', 23, 34),
    'hero-faucet':   ('footer-m-clip-1-arrive-v1.mp4',                'bt601',  '960:720:200:0',   '960:720',  26, 37),
    'hero-cleaning': ('footer-m-clip-2-walkup-v1.mp4',                'bt601',  '960:720:100:0',   '960:720',  26, 37),
    'hero-gutters':  ('/home/claude/north-star/newvid/v1.mp4',          'bt709',  '1286:1608:0:0',   '720:900',  26, 37),
    'ppl-wash':      ('footer-m-clip-p-pressure-wash-v1-blurred.mp4', 'bt709',  '1920:1080:0:0',   '1440:810', 28, 39),
    'ppl-paint':     ('footer-m-clip-5-paint-v1.mp4',                 'bt601',  '1920:1080:0:0',   '1280:720', 27, 38),
}
PINGPONG = {'hero-tv': (0.2, 3.0),
            # round H: the people-band crossfades ghosted (two figures at the seam). Both clips are a back-and-forth
            # motion (the wand sweeps, the roller goes up), so a forward-then-back segment reads as one take.
            'ppl-wash': (0.1, 1.6), 'ppl-paint': (0.3, 2.2)}
# round H: the faucet and cleaning clips walk somewhere, so no loop point or ping-pong reads naturally; they play once
# and hold on their last frame, which is also their poster (no dissolve, no jump).
ONCE = {'hero-faucet', 'hero-cleaning', 'hero-gutters'}
FIRST_POSTER = {'hero-gutters'}   # the default hero clip: its poster is the frame it starts on (load, reduced motion)
def fps(p):
    n, d = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', p]).decode().strip().split('/')
    return int(n) / int(d)
def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
def run(a): subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
for name in sys.argv[1:] or CLIPS:
    src, mtx, crop, size, crf, vcrf = CLIPS[name]
    p = src if src.startswith('/') else SRC + src; D = dur(p)
    w, h = size.split(':')
    pre = f'scale=in_color_matrix={mtx}:in_range=tv,format=gbrp,lut3d={LUT},crop={crop},scale={w}:{h}:flags=lanczos'
    if name in PINGPONG:   # the drill: he stands up and turns at 3.1 s, so a dissolve would ghost him; the steady
        a0, a1 = PINGPONG[name]   # drilling stretch plays forward, then back (the pose barely moves, so it reads as one take)
        fc = (f'[0:v]{pre},trim={a0}:{a1},setpts=PTS-STARTPTS,split[f][r0];[r0]reverse,trim=start_frame=1,setpts=PTS-STARTPTS[r];'
              f'[f][r]concat=n=2:v=1:a=0,trim=end_frame={round((a1 - a0) * fps(p) * 2) - 2},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]')
        D = 2 * (a1 - a0) + XF
    elif name in ONCE:
        fc = f'[0:v]{pre},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]'; D = D + XF
    else: fc = (f'[0:v]{pre},split[s1][s2];[s1]trim={XF}:{D},setpts=PTS-STARTPTS[a];[s2]trim=0:{XF},setpts=PTS-STARTPTS[b];'
          f'[a][b]xfade=transition=fade:duration={XF}:offset={D - 2 * XF:.3f},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]')
    tag = ['-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']
    run(['ffmpeg', '-y', '-i', p, '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', str(crf),
         '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', *tag, OUT + name + '.mp4'])
    run(['ffmpeg', '-y', '-i', p, '-filter_complex', fc, '-map', '[v]', '-an', '-c:v', 'libvpx-vp9', '-crf', str(vcrf), '-b:v', '0',
         '-row-mt', '1', '-deadline', 'good', '-cpu-used', '2', *tag, OUT + name + '.webm'])
    # poster: the loop's first frame, graded the same way
    if name in FIRST_POSTER:
        run(['ffmpeg', '-y', '-i', p, '-frames:v', '1', '-vf', pre, '/tmp/poster.png'])
    elif name in ONCE:   # the hold frame: the clip's last frame
        run(['ffmpeg', '-y', '-sseof', '-0.1', '-i', p, '-update', '1', '-vf', pre, '/tmp/poster.png'])
    else: run(['ffmpeg', '-y', '-ss', str(PINGPONG[name][0] if name in PINGPONG else XF), '-i', p, '-frames:v', '1', '-vf', pre, '/tmp/poster.png'])
    q = 78
    while True:
        Image.open('/tmp/poster.png').convert('RGB').save(OUT + name + '.webp', quality=q, method=6)
        if os.path.getsize(OUT + name + '.webp') <= 118 * 1024 or q <= 40: break
        q -= 6
    sz = {e: os.path.getsize(OUT + name + e) // 1024 for e in ('.mp4', '.webm', '.webp')}
    print(name, size, f'{D - XF:.2f}s', sz, 'poster q', q, flush=True)
