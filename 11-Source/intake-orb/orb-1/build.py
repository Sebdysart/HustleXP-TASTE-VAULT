import base64, pathlib, shutil
here = pathlib.Path(__file__).parent; V = pathlib.Path('/home/claude/hustlexp-taste-vault/assets')
b64 = lambda p, m: f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
page = (here / 'intake.src.html').read_text().replace('__FONT__', b64(V / 'fonts/manrope-variable.ttf', 'font/ttf')).replace('__MARK__', b64(V / 'hustlexp-mark-240.png', 'image/png'))
out = here / 'build'; out.mkdir(exist_ok=True); (out / 'index.html').write_text(page); shutil.copy(here / 'orb.js', out / 'orb.js')
print('built', len(page) // 1024, 'KB')
