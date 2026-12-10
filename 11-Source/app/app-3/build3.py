import base64, pathlib, re
here = pathlib.Path(__file__).parent; V = pathlib.Path('/home/claude/hustlexp-taste-vault/assets')
b64 = lambda p, m: f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
src = (here / 'app3.src.html').read_text()
src = src.replace('__GEIST__', b64(here / 'Geist-Variable.woff2', 'font/woff2')).replace('__FONT__', b64(V / 'fonts/manrope-variable.ttf', 'font/ttf')).replace('__MARK__', b64(V / 'hustlexp-mark-240.png', 'image/png'))
for n in ['proof1', 'proof2', 'proof3']:
    src = src.replace(f"'img/{n}.jpg'", "'" + b64(here / f'img/{n}.jpg', 'image/jpeg') + "'")
out = here / 'build3'; out.mkdir(exist_ok=True)
(out / 'index.html').write_text(src)
import shutil; shutil.copy('../app-ab/build2/index.html', out / 'app2.html'); shutil.copy('../app-ab/build2/app1.html', out / 'app1.html')
print('built', len(src) // 1024, 'KB')
