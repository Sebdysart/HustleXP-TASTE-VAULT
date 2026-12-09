import base64, pathlib
here = pathlib.Path(__file__).parent; V = pathlib.Path('/home/claude/hustlexp-taste-vault/assets')
b64 = lambda p, m: f'data:{m};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
font = b64(V / 'fonts/manrope-variable.ttf', 'font/ttf'); mark = b64(V / 'hustlexp-mark-240.png', 'image/png')
night = b64(V / 'generated/night-sky-eastside-v2-9x16.webp', 'image/webp')
prelude = '<script>try{if(parent!==window&&parent.__ltpCfg){window.LTP_CONFIG=parent.__ltpCfg;window.ReactNativeWebView={postMessage:function(m){parent.__onEngine(m)}};}}catch(e){}</script>'
engine = (here / 'engine.html').read_text().replace('__MANROPE_SRC__', font).replace('<head><meta charset="utf-8">', '<head><meta charset="utf-8">' + prelude, 1)
page = (here / 'proto5.src.html').read_text().replace('__FONT__', font).replace('__MARK__', mark).replace('__NIGHT__', night)
for k, f in [] and [('ASSEMBLER', '05-assembler'), ('MOVER', '01-mover'), ('CLEANER', '03-cleaner'), ('LANDSCAPER', '04-landscaper'), ('PAINTER', '07-painter')]:
    page = page.replace(f'__C_{k}__', b64(V / f'characters/{f}.webp', 'image/webp'))
out = here / 'build5'; out.mkdir(exist_ok=True)
(out / 'index.html').write_text(page); (out / 'engine.html').write_text(engine)
(out / 'onb1.html').write_text((here / 'build' / 'index.html').read_text())
import shutil
for f in ['three.module.min.js','mascot.js','RoundedBoxGeometry.js','RoomEnvironment.js']: shutil.copy(here/'hero'/f, out/f)
print('built', len(page) // 1024, 'KB')
