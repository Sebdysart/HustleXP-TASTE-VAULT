import base64, pathlib, shutil
here = pathlib.Path(__file__).parent; V = pathlib.Path('/home/claude/hustlexp-taste-vault/assets')
b64 = lambda p, m: f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
s = (here / 'app17.src.html').read_text().replace('__FONT__', b64(V / 'fonts/manrope-variable.ttf', 'font/ttf')).replace('__MARK__', b64(V / 'hustlexp-mark-240.png', 'image/png')).replace('__MONO__', b64(here / 'GeistMono-Variable.woff2', 'font/woff2')).replace('__SPK__', b64(here / 'speckle.png', 'image/png'))
for n in ['proof1', 'proof2', 'proof3']: s = s.replace(f"'img/{n}.jpg'", "'" + b64(here / f'img/{n}.jpg', 'image/jpeg') + "'")
out = here / 'build17'; out.mkdir(exist_ok=True); (out / 'index.html').write_text(s)
A16 = here.parent / 'app16/build16'
shutil.copy(A16 / 'index.html', out / 'app16.html'); [shutil.copy(A16 / n, out / n) for n in ('app15.html', 'app14.html', 'app13.html', 'app12.html', 'app11.html', 'app10.html', 'app9.html', 'app8.html', 'app7.html', 'app6.html', 'app5.html', 'app4.html', 'app3.html', 'app2.html', 'app1.html')]
print('built', len(s) // 1024, 'KB')
