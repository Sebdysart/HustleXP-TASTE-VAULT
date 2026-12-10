import base64, pathlib
here = pathlib.Path(__file__).parent; V = pathlib.Path('/home/claude/hustlexp-taste-vault/assets')
b64 = lambda p, m: f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
font, mark = b64(V / 'fonts/manrope-variable.ttf', 'font/ttf'), b64(V / 'hustlexp-mark-240.png', 'image/png')
out = here / 'build2'; out.mkdir(exist_ok=True)
for src, dst in [('ab2.src.html', 'index.html'), ('ab.src.html', 'app1.html')]:
    (out / dst).write_text((here / src).read_text().replace('__FONT__', font).replace('__MARK__', mark))
print('built')
