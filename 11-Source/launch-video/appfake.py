"""Run the real HustleXP mobile web build with a placeholder signed-in session and illustrative backend responses.
Nothing leaves this machine: Firebase and API requests are answered here; all other outside requests are blocked."""
import json, base64, time, re
from urllib.parse import urlparse, unquote, parse_qs
from applib import serve_app, APP

API_KEY = 'film-placeholder'
UID = 'film-user-0001'
EMAIL = 'riley@example.com'

def _b64(d): return base64.urlsafe_b64encode(json.dumps(d).encode()).decode().rstrip('=')
def fake_jwt():
    now = int(time.time())
    return _b64({'alg': 'RS256', 'typ': 'JWT'}) + '.' + _b64({'iss': 'https://securetoken.google.com/film-placeholder', 'aud': 'film-placeholder',
        'auth_time': now, 'user_id': UID, 'sub': UID, 'iat': now, 'exp': now + 360000, 'email': EMAIL, 'email_verified': True,
        'firebase': {'identities': {'email': [EMAIL]}, 'sign_in_provider': 'password'}}) + '.c2ln'

def persisted_user():
    t = fake_jwt()
    return {'uid': UID, 'email': EMAIL, 'emailVerified': True, 'isAnonymous': False,
            'providerData': [{'providerId': 'password', 'uid': EMAIL, 'displayName': None, 'email': EMAIL, 'phoneNumber': None, 'photoURL': None}],
            'stsTokenManager': {'refreshToken': 'film-refresh', 'accessToken': t, 'expirationTime': int(time.time() * 1000) + 3600_000 * 90},
            'createdAt': '1700000000000', 'lastLoginAt': '1700000000000', 'apiKey': API_KEY, 'appName': '[DEFAULT]'}

INIT = "try { localStorage.setItem(%s, %s); } catch (e) {}" % (json.dumps(f'firebase:authUser:{API_KEY}:[DEFAULT]'), json.dumps(json.dumps(persisted_user())))

def firebase(route):
    u = route.request.url
    if 'accounts:lookup' in u:
        body = {'kind': 'identitytoolkit#GetAccountInfoResponse', 'users': [{'localId': UID, 'email': EMAIL, 'emailVerified': True,
                'providerUserInfo': [{'providerId': 'password', 'email': EMAIL, 'rawId': EMAIL, 'federatedId': EMAIL}],
                'passwordHash': 'x', 'lastLoginAt': '1700000000000', 'createdAt': '1700000000000', 'lastRefreshAt': '2026-12-01T00:00:00Z'}]}
    elif 'securetoken' in u:
        t = fake_jwt()
        body = {'access_token': t, 'expires_in': '360000', 'token_type': 'Bearer', 'refresh_token': 'film-refresh', 'id_token': t, 'user_id': UID, 'project_id': '0'}
    else:
        body = {}
    route.fulfill(status=200, body=json.dumps(body), headers={'content-type': 'application/json', 'access-control-allow-origin': '*'})

class Api:
    def __init__(self, fixtures, log=True):
        self.fixtures = fixtures; self.log = log; self.seen = []
    def __call__(self, route):
        req = route.request
        if req.method == 'OPTIONS':
            return route.fulfill(status=204, headers={'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*'})
        proc = unquote(urlparse(req.url).path.split('/trpc/')[-1])
        inp = None
        try:
            if req.method == 'GET': inp = json.loads(parse_qs(urlparse(req.url).query).get('input', ['null'])[0])
            elif req.post_data: inp = json.loads(req.post_data)
        except Exception: pass
        self.seen.append((proc, inp))
        known = proc in self.fixtures
        fx = self.fixtures.get(proc)
        if callable(fx): fx = fx(inp)
        if self.log: print('API', proc, json.dumps(inp)[:200], '->', 'fixture' if known else 'MISSING', flush=True)
        if not known:
            return route.fulfill(status=404, body=json.dumps({'error': {'message': 'not in film fixtures', 'data': {'code': 'NOT_FOUND'}}}), headers={'content-type': 'application/json', 'access-control-allow-origin': '*'})
        route.fulfill(status=200, body=json.dumps({'result': {'data': fx}}), headers={'content-type': 'application/json', 'access-control-allow-origin': '*'})

def setup(ctx, fixtures, log=True):
    api = Api(fixtures, log)
    ctx.add_init_script(INIT)
    ctx.route(APP + '/**', serve_app)
    ctx.route(re.compile(r'^https://(identitytoolkit|securetoken)\.googleapis\.com/.*'), firebase)
    ctx.route(re.compile(r'^https://api\.example\.invalid/.*'), api)
    ctx.route(re.compile(r'^https?://(?!app\.local|film\.local|api\.example\.invalid|identitytoolkit\.googleapis\.com|securetoken\.googleapis\.com).*'), lambda r: r.abort())
    return api
