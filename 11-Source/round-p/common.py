import os, mimetypes, urllib.parse
ROOT='/home/claude/vault-new'; BASE='http://vault.local'
PAGE=os.environ.get('PAGE','/09-Prototypes/north-star-v2/p/index.html')
OUT='/home/claude/north-star/work-full-p/shots/'
for e,t in [('.webp','image/webp'),('.ttf','font/ttf'),('.webm','video/webm'),('.mp4','video/mp4'),('.woff2','font/woff2')]: mimetypes.add_type(t,e)
async def handler(route):
    path=urllib.parse.unquote(urllib.parse.urlparse(route.request.url).path)
    fp=os.path.realpath(os.path.join(ROOT,path.lstrip('/')))
    if not fp.startswith(ROOT) or not os.path.isfile(fp):
        await route.fulfill(status=404, body='nf'); return
    await route.fulfill(status=200, body=open(fp,'rb').read(), headers={'content-type': mimetypes.guess_type(fp)[0] or 'application/octet-stream'})
async def page(b,w,h,s=1,rm='no-preference',js=True):
    ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=s,reduced_motion=rm,java_script_enabled=js)
    await ctx.route(BASE+'/**',handler); pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e: errs.append(str(e)))
    pg.on('console',lambda m: errs.append(m.text) if m.type=='error' and 'nf' not in m.text and '404' not in m.text else None)
    return ctx,pg,errs
