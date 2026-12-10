import base64, pathlib, shutil
here = pathlib.Path(__file__).parent; V = pathlib.Path('/home/claude/hustlexp-taste-vault/assets')
b64 = lambda p, m: f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
s = (here / 'app4.src.html').read_text().replace('__FONT__', b64(V / 'fonts/manrope-variable.ttf', 'font/ttf')).replace('__MARK__', b64(V / 'hustlexp-mark-240.png', 'image/png'))
for n in ['proof1', 'proof2', 'proof3']: s = s.replace(f"'img/{n}.jpg'", "'" + b64(here / f'img/{n}.jpg', 'image/jpeg') + "'")
out = here / 'build4'; out.mkdir(exist_ok=True); (out / 'index.html').write_text(s)
A3 = here.parent / 'app3/build3'
shutil.copy(A3 / 'index.html', out / 'app3.html'); shutil.copy(A3 / 'app2.html', out / 'app2.html'); shutil.copy(A3 / 'app1.html', out / 'app1.html')
print('built', len(s) // 1024, 'KB')
