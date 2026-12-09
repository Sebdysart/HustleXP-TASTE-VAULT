import base64, json, pathlib
here = pathlib.Path(__file__).parent
font = 'data:font/ttf;base64,' + base64.b64encode(open('/home/claude/hustlexp-taste-vault/assets/fonts/manrope-variable.ttf', 'rb').read()).decode()
mark = 'data:image/png;base64,' + base64.b64encode(open('/home/claude/hustlexp-taste-vault/assets/hustlexp-mark-240.png', 'rb').read()).decode()
prelude = '<script>try{if(parent!==window&&parent.__ltpCfg){window.LTP_CONFIG=parent.__ltpCfg;window.ReactNativeWebView={postMessage:function(m){parent.__onEngine(m)}};}}catch(e){}</script>'
engine = (here / 'engine.html').read_text().replace('__MANROPE_SRC__', font).replace('<head><meta charset="utf-8">', '<head><meta charset="utf-8">' + prelude, 1)
page = (here / 'proto2.src.html').read_text().replace('__FONT__', font).replace('__MARK__', mark)
(here / 'build2').mkdir(exist_ok=True); (here / 'build2' / 'index.html').write_text(page); (here / 'build2' / 'engine.html').write_text(engine)
print('built', len(page) // 1024, 'KB')
