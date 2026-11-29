# Round N, N3: the montage's second beat. Wide stills cut from the montage's own source clips, in tighter 16:9 crops on
# hands and tools, with the montage's warm grade (warm.cube) and webp. Round N2 (critic): the row runs wash, paint, fence;
# the rake (under its own poster frame, and the softest: 704 px upscaled) is retired.
#   wash:  pressure-wash-v1 at 4.2 s (montage 1.0-3.0 s, wide): the wand and the spray lifting moss off the concrete
#   paint: paint-v1 at 4.6 s (montage 1.0-3.0 s, full frame): the roller running along the blue tape, her hand on it
#   fence: fence-talk-v1, frame 58 (1.93 s; the critic's mock, critique-n/shots/beat/fence-mock.webp, matched to 0.99): a
#          1:1 crop on the new boards and his hand on them, the old fence beside; cropped clear of the homeowner's cup.
#          The montage shows this shot full frame; the still is its detail
# usage: python3 stills/make.py [out_dir]   (864 x 486 crops at 1:1, saved at 864 and 432 wide)
import subprocess, os, sys
from PIL import Image
A = '/home/claude/vault-new/assets/'
LUT = '/home/claude/north-star/work-full-n/warm.cube'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/north-star/work-full-n/stills/out/'
os.makedirs(OUT, exist_ok=True)
S = [  # name, source, matrix, t (seconds, or 'n<frame>'), crop (w:h:x:y)
    ('still-wash',  A + 'footer-montage/footer-m-clip-p-pressure-wash-v1-blurred.mp4', 'bt709', 4.20, '864:486:560:470'),
    ('still-paint', A + 'footer-montage/footer-m-clip-5-paint-v1.mp4', 'bt601', 4.60, '864:486:400:110'),
    ('still-fence', A + 'footer-montage/footer-m-clip-c-fence-talk-v1.mp4', 'bt709', 'n58', '864:486:900:250'),
]
for name, src, mtx, t, crop in S:
    vf = f'scale=in_color_matrix={mtx}:in_range=tv,format=gbrp,lut3d={LUT},crop={crop}'
    if isinstance(t, str):   # an exact frame number
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f"select=eq(n\\,{t[1:]})," + vf, '-frames:v', '1', '-fps_mode', 'passthrough', '/tmp/still.png']
    else:
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', src, '-frames:v', '1', '-vf', vf, '/tmp/still.png']
    subprocess.run(cmd, check=True)
    im = Image.open('/tmp/still.png').convert('RGB')
    assert im.size == (864, 486), im.size   # 1:1, never upscaled
    im.save(OUT + name + '.png')
    for w, q in ((864, 72), (432, 74)):
        o = im if w == im.width else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        fn = OUT + name + ('' if w == 864 else '-432') + '.webp'
        o.save(fn, quality=q, method=6)
        print(name, w, os.path.getsize(fn) // 1024, 'KB')
