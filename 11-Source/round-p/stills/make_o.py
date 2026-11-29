# Round O (founder unlock via the coordinator: "the montage stills cut off heads ... re-crop so no head is cut"): the
# second beat's stills re-cut from the same source frames as round N (stills/make.py), same 864 x 486 1:1 crops (never
# upscaled), same warm grade (warm.cube), same order (wash, paint, fence), webp at 864 and 432.
#   wash:  unchanged. Round N's crop already frames the wand, the spray and the boots with no head in it; its files are
#          copied byte for byte
#   paint: paint-v1 at 4.6 s, as round N, but the whole of her head in frame with about 90 px over it (round N's crop cut
#          the top of her bun at the frame edge): her head, her arm, the roller on the blue tape, the window's edge
#   fence: fence-talk-v1 frame 58, as round N, the crop moved up 80 px so his whole head is in frame with about 90 px
#          over it (round N's cut through his hair), his hand on the new boards, the old fence beside; still clear of the
#          homeowner's cup on the left
# authenticity: no text, numbers or logos in any crop (checked by eye at full size)
# usage: python3 stills/make_o.py
import subprocess, os, shutil
from PIL import Image
A = '/home/claude/vault-new/assets/'
LUT = '/home/claude/north-star/work-full-o/warm.cube'
N = '/home/claude/north-star/work-full-o/stills/out/'
OUT = '/home/claude/north-star/work-full-o/stills/out-o/'
os.makedirs(OUT, exist_ok=True)
for f in ('still-wash.webp', 'still-wash-432.webp', 'still-wash.png'): shutil.copyfile(N + f, OUT + f)
S = [  # name, source, matrix, t (seconds, or 'n<frame>'), crop (w:h:x:y)
    ('still-paint', A + 'footer-montage/footer-m-clip-5-paint-v1.mp4', 'bt601', 4.60, '864:486:330:20'),
    ('still-fence', A + 'footer-montage/footer-m-clip-c-fence-talk-v1.mp4', 'bt709', 'n58', '864:486:900:170'),
]
for name, src, mtx, t, crop in S:
    vf = f'scale=in_color_matrix={mtx}:in_range=tv,format=gbrp,lut3d={LUT},crop={crop}'
    if isinstance(t, str):
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f"select=eq(n\\,{t[1:]})," + vf, '-frames:v', '1', '-fps_mode', 'passthrough', '/tmp/still.png']
    else:
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', src, '-frames:v', '1', '-vf', vf, '/tmp/still.png']
    subprocess.run(cmd, check=True)
    im = Image.open('/tmp/still.png').convert('RGB')
    assert im.size == (864, 486), im.size
    im.save(OUT + name + '.png')
    for w, q in ((864, 72), (432, 74)):
        o = im if w == im.width else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        fn = OUT + name + ('' if w == 864 else '-432') + '.webp'
        o.save(fn, quality=q, method=6)
        print(name, w, os.path.getsize(fn) // 1024, 'KB')
