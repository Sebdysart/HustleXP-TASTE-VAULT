import mimetypes, os, re
from urllib.parse import urlparse, unquote
APP_ROOT = os.environ.get('APP_ROOT', '/home/claude/mobile-web')
APP = 'https://app.local'
mimetypes.add_type('application/javascript', '.js'); mimetypes.add_type('font/ttf', '.ttf')

def _match(d, parts):
    if not parts: return None
    head, rest = parts[0], parts[1:]
    if not rest:
        for name in [head + '.html'] + sorted(n for n in os.listdir(d) if n.startswith('[') and n.endswith('].html')):
            f = os.path.join(d, name)
            if os.path.isfile(f): return f
        sub = os.path.join(d, head, 'index.html')
        return sub if os.path.isfile(sub) else None
    for name in [head] + sorted(n for n in os.listdir(d) if n.startswith('[') and n.endswith(']') and os.path.isdir(os.path.join(d, n))):
        sub = os.path.join(d, name)
        if os.path.isdir(sub):
            r = _match(sub, rest)
            if r: return r
    return None

def _resolve(p):
    f = os.path.join(APP_ROOT, p.lstrip('/'))
    if os.path.isfile(f): return f
    parts = [x for x in p.strip('/').split('/') if x]
    return (_match(APP_ROOT, parts) if parts else None) or os.path.join(APP_ROOT, 'index.html')

def serve_app(route):
    p = unquote(urlparse(route.request.url).path)
    f = ('/home/claude/launch-video/film-assets/' + p[len('/film/'):]) if p.startswith('/film/') else _resolve(p)
    route.fulfill(status=200, body=open(f, 'rb').read(), headers={'content-type': mimetypes.guess_type(f)[0] or 'application/octet-stream'})

def setup_app(ctx):
    ctx.route(APP + '/**', serve_app)
    ctx.route(re.compile(r'^https?://(?!app\.local|film\.local).*'), lambda r: r.abort())   # no outside requests
