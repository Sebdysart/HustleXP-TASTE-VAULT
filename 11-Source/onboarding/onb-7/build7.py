import base64, pathlib, shutil
here = pathlib.Path(__file__).parent; V = pathlib.Path('/home/claude/hustlexp-taste-vault/assets')
b64 = lambda p, m: f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
font = b64(V / 'fonts/manrope-variable.ttf', 'font/ttf'); mark = b64(V / 'hustlexp-mark-240.png', 'image/png')
out = here / 'build7'; out.mkdir(exist_ok=True)
(out / 'index.html').write_text((here / 'proto7.src.html').read_text().replace('__FONT__', font).replace('__MARK__', mark))
shutil.copy(here / 'build6' / 'engine.html', out / 'engine.html'); shutil.copy(here / 'build' / 'index.html', out / 'onb1.html'); shutil.copy(here / 'hero' / 'orb.js', out / 'orb.js')
print('built')
