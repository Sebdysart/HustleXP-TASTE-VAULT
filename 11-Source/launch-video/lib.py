import mimetypes, os
from urllib.parse import urlparse, unquote

ROOTS = {'/lv/': '/home/claude/launch-video/', '/': '/home/claude/hustlexp-taste-vault/'}
BASE = 'http://film.local'
mimetypes.add_type('video/webm', '.webm'); mimetypes.add_type('image/webp', '.webp'); mimetypes.add_type('font/woff2', '.woff2')


OVERRIDES = {'/11-Source/round-p/prod/video/hero-gutters.webm': '/lv/intra/hero-gutters.webm'}


def serve(route):
    p = unquote(urlparse(route.request.url).path)
    p = OVERRIDES.get(p, p)
    for pre, root in ROOTS.items():
        if p.startswith(pre):
            f = os.path.join(root, p[len(pre):])
            if f.endswith('/'):
                f += 'index.html'
            if os.path.isfile(f):
                data = open(f, 'rb').read()
                ct = mimetypes.guess_type(f)[0] or 'application/octet-stream'
                rng = route.request.headers.get('range')
                if rng and rng.startswith('bytes='):
                    a, b = rng[6:].split('-')
                    a = int(a); b = int(b) if b else len(data) - 1
                    return route.fulfill(status=206, body=data[a:b + 1], headers={
                        'content-type': ct, 'accept-ranges': 'bytes',
                        'content-range': f'bytes {a}-{b}/{len(data)}'})
                return route.fulfill(status=200, body=data, headers={'content-type': ct, 'accept-ranges': 'bytes'})
            return route.fulfill(status=404, body=b'')
    route.fulfill(status=404, body=b'')


def setup(ctx):
    ctx.route('http://film.local/**', serve)
