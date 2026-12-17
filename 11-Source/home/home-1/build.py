# /get-help revamp gh-1 build: the landing (round P) stylesheet with its Geist subset inlined, the page's own CSS and JS,
# the landing's trust-icon sprite, and the assets beside it.
#   python3 build.py              preview with the Live today / Revamp switch
#   python3 build.py --no-compare  the build without the switch
import base64, os, re, shutil, sys
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)) + '/'
P = '/home/claude/north-star/work-full-p/'
V = '/home/claude/hustlexp-taste-vault/'
args = sys.argv[1:]; compare = '--no-compare' not in args
OUT = args[args.index('--out') + 1] if '--out' in args else H + 'out/'
if not OUT.endswith('/'): OUT += '/'
src = open(H + 'src.html').read(); css = open(P + 'style.css').read(); gcss = open(H + 'gh.css').read(); js = open(H + 'gh.js').read()
land = open(P + 'src.html').read()
sprite = re.search(r'<svg xmlns="http://www.w3.org/2000/svg" class="hx-sprite"[^>]*>(.*?)</svg>\s*<a class="skip"', land, re.S).group(1)
sprite = re.sub(r'<!--.*?-->', '', sprite, flags=re.S).strip()
geist = base64.b64encode(open(H + 'geist-480-800.woff2', 'rb').read()).decode()
assert css.count('/*GEIST*/') == 1 and css.count('../../../assets/fonts/manrope-variable.ttf') >= 1
css = css.replace('/*GEIST*/', geist)
assert css.count('font-weight: 480 640;') == 1
css = css.replace('font-weight: 480 640;', 'font-weight: 480 800;').replace('../../../assets/fonts/manrope-variable.ttf', 'fonts/manrope-variable.ttf')
if not compare:
    src = re.sub(r'<!--compare-->.*?<!--/compare-->\n?', '', src, flags=re.S)
else:
    src = src.replace('<!--compare-->', '').replace('<!--/compare-->', '')
for k in ('/*CSS*/', '/*GHCSS*/', '/*GHJS*/', '/*SPRITE*/'): assert src.count(k) == 1, k
out = src.replace('/*SPRITE*/', sprite).replace('/*CSS*/', css).replace('/*GHCSS*/', gcss).replace('/*GHJS*/', js)
os.makedirs(OUT + 'fonts', exist_ok=True); os.makedirs(OUT + 'before', exist_ok=True)
open(OUT + 'index.html', 'w').write(out)
shutil.copy(V + '09-Prototypes/north-star-v2/p/mark.png', OUT + 'mark.png')
shutil.copy(V + '09-Prototypes/north-star-v2/p/footer-scene.webp', OUT + 'footer-scene.webp')
shutil.copy(V + '09-Prototypes/north-star-v2/p/proof-gutters.webp', OUT + 'proof-gutters.webp')
shutil.copy(V + 'assets/fonts/manrope-variable.ttf', OUT + 'fonts/manrope-variable.ttf')
shutil.copy(V + 'assets/fonts/Manrope-OFL.txt', OUT + 'fonts/Manrope-OFL.txt')
shutil.copy(P + 'fonts/OFL-geist.txt', OUT + 'fonts/OFL-geist.txt')
os.makedirs(OUT + 'img', exist_ok=True); os.makedirs(OUT + 'video', exist_ok=True)
for f in ('hero-gutters.webm', 'hero-gutters.mp4', 'hero-gutters.webp'): shutil.copy(V + '09-Prototypes/north-star-v2/p/video/' + f, OUT + 'video/' + f)
for f in os.listdir(H + 'img'): shutil.copy(H + 'img/' + f, OUT + 'img/' + f)
if compare:
    for n, s, w in (('desk', '/tmp/gh/home-desk-full.png', 1440), ('phone', '/tmp/gh/home-phone-full.png', 780)):
        im = Image.open(s).convert('RGB'); im.save(OUT + 'before/' + n + '.webp', quality=82)
print('built', OUT + 'index.html', len(out), 'compare' if compare else 'no-compare')
