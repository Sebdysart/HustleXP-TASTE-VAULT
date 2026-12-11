import base64, pathlib, shutil
here = pathlib.Path(__file__).parent; V = pathlib.Path('/home/claude/hustlexp-taste-vault/assets')
b64 = lambda p, m: f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
s = (here / 'app9.src.html').read_text().replace('__FONT__', b64(V / 'fonts/manrope-variable.ttf', 'font/ttf')).replace('__MARK__', b64(V / 'hustlexp-mark-240.png', 'image/png'))
for n in ['proof1', 'proof2', 'proof3']: s = s.replace(f"'img/{n}.jpg'", "'" + b64(here / f'img/{n}.jpg', 'image/jpeg') + "'")
out = here / 'build9'; out.mkdir(exist_ok=True); (out / 'index.html').write_text(s)
A8 = here.parent / 'app8/build8'
shutil.copy(A8 / 'index.html', out / 'app8.html'); [shutil.copy(A8 / n, out / n) for n in ('app7.html', 'app6.html', 'app5.html', 'app4.html', 'app3.html', 'app2.html', 'app1.html')]
print('built', len(s) // 1024, 'KB')
