# Round P build (from round O's): inline the CSS (with the Geist subset as base64), the Motion bundle and the page script.
#   python3 build.py               the founder's preview, with the round P switch (Before / After). Before is round O
#                                  exactly (Nextdoor Merged): the round-p class off, and round O's own demo controller
#   python3 build.py --no-compare  the build Martin gets: the switch's markup, style and script are cut out, and so are
#                                  round O's replaced markup and code (<!--before-->, /*before*/: the status line, round
#                                  O's demo controller, its card motion and its clip swap); the html element keeps its
#                                  static "round-m round-n round-o round-p" classes
#   --out DIR                      write somewhere else (default north-star-v2/p/)
#   --file NAME                    the page's file name (default index.html)
# Round P retired Nextdoor B-refined (founder: Merged is final): no variant markers are left.
import base64, os, re, shutil, sys
P = '/home/claude/north-star/work-full-p/'
args = sys.argv[1:]
compare = '--no-compare' not in args
OUT = args[args.index('--out') + 1] if '--out' in args else '/home/claude/vault-new/09-Prototypes/north-star-v2/p/'
if not OUT.endswith('/'): OUT += '/'
NAME = args[args.index('--file') + 1] if '--file' in args else 'index.html'
src = open(P + 'src.html').read(); css = open(P + 'style.css').read(); js = open(P + 'demo.js').read()
motion = open('/home/claude/vault-new/assets/vendor/motion/motion.js').read().strip()
geist = base64.b64encode(open(P + 'fonts/geist-display.woff2', 'rb').read()).decode()
assert '/*CSS*/' in src and '/*DEMO*/' in src and '/*MOTION*/' in src and '/*GEIST*/' in css
def pair(s, a, b):
    assert s.count(a) == s.count(b) and s.count(a) > 0, (a, s.count(a), s.count(b))
for s, a, b in [(src, '<!--compare-->', '<!--/compare-->'), (css, '/*compare*/', '/*/compare*/'), (js, '/*compare*/', '/*/compare*/'),
                (src, '<!--before-->', '<!--/before-->'), (js, '/*before*/', '/*/before*/')]:
    pair(s, a, b)
for k in ('var-b', 'ndsec', 'ndo-', 'ndr-', 'ndn', 'ndb-', 'data-cmp-v', 'nd-h'):
    assert k not in src and k not in css and k not in js, (k, 'Nextdoor B-refined is retired (brief P)')
assert 'class="round-m round-n round-o round-p"' in src
assert src.count('<li><a class="foot-link" href="#business">How it works</a></li>') == 1, 'round N footer link (O2)'
def cut(s, a, b, on):
    if not on: return s.replace(a, '').replace(b, '')
    return re.sub(re.escape(a) + r'.*?' + re.escape(b) + r'\n?', '', s, flags=re.S)
prod = not compare
src = cut(src, '<!--compare-->', '<!--/compare-->', prod); css = cut(css, '/*compare*/', '/*/compare*/', prod); js = cut(js, '/*compare*/', '/*/compare*/', prod)
src = cut(src, '<!--before-->', '<!--/before-->', prod); js = cut(js, '/*before*/', '/*/before*/', prod)
css = css.replace('/*GEIST*/', geist)
out = src.replace('/*CSS*/', css).replace('/*MOTION*/', motion).replace('/*DEMO*/', js)
if prod:
    assert 'data-cmp' not in out and 'cmp-' not in out, 'switch left in the production build'
    for k in ('class="ph-b"', 'data-status', 'heroClipO', "round O's demo controller", '<!--before', '/*before'):
        assert k not in out, (k, 'left in the production build')
os.makedirs(OUT, exist_ok=True)
open(OUT + NAME, 'w').write(out)
os.makedirs(OUT + 'fonts', exist_ok=True)
shutil.copy(P + 'fonts/OFL-geist.txt', OUT + 'fonts/OFL-geist.txt')
shutil.copy('/home/claude/vault-new/assets/vendor/motion/LICENSE.md', OUT + 'MOTION-LICENSE.md')
N = '/home/claude/vault-new/09-Prototypes/north-star-v2/n/'
for f in ('mark.png', 'trust-g.webp', 'biz-g.webp', 'footer-scene.webp'):   # round N's own images, unchanged
    shutil.copy(N + f, OUT + f)
os.makedirs(OUT + 'video', exist_ok=True)
for f in os.listdir(N + 'video'): shutil.copy(N + 'video/' + f, OUT + 'video/' + f)
for k in ('wash', 'paint', 'fence'):   # round O's montage stills (locked)
    shutil.copy(P + f'stills/out-o/still-{k}.webp', OUT + f'beat-{k}-o.webp'); shutil.copy(P + f'stills/out-o/still-{k}-432.webp', OUT + f'beat-{k}-o-432.webp')
for f in os.listdir(P + 'proof/out'):   # the demo's proof photos (proof/make.py), one per scenario
    if f.endswith('.webp'): shutil.copy(P + 'proof/out/' + f, OUT + f)
print('built', 'with the compare switch' if compare else 'without the compare switch (--no-compare)', OUT + NAME, len(out))
