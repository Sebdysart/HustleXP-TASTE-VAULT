# Round N2 icon geometry helpers: whole-pixel drawings at each size used (20, 24, 32), 2 px line, one violet face cut
# on the bolt's 62-degree slant. Faces sit under the line; where a line crosses a face, the face is knocked back by a
# gap (a mask), so the line never merges into the face on a 1x screen.
import math
ANG = math.radians(62)
D = (math.cos(ANG), -math.sin(ANG))      # up the facet line (screen y down)
LW = 2                                   # the line, every size: whole pixels, so horizontal and vertical edges land on the grid
LINE = 'fill:none;stroke:var(--ic-line,#e6b6fb);stroke-width:2;stroke-linejoin:miter;stroke-miterlimit:2'
PLANE = 'fill:var(--ic-plane,#7d22f7)'

def f(v): return ('%.2f' % v).rstrip('0').rstrip('.')
def path(poly, close=True): return 'M' + ' '.join(f'{f(x)} {f(y)}' for x, y in poly) + ('Z' if close else '')
def gap(S): return {20: 1, 24: 1, 32: 1.5}[S]
def slant_pt(S, x, y): k = S / 24; return (x * k, y * k)

def clip(poly, a):
    """Sutherland-Hodgman: keep the part of poly right of the facet line through a."""
    out = []; n = len(poly)
    def side(p): return (p[0] - a[0]) * (-D[1]) + (p[1] - a[1]) * (D[0])
    for i in range(n):
        P, Q = poly[i], poly[(i + 1) % n]; sp, sq = side(P), side(Q)
        if sp >= 0: out.append(P)
        if (sp >= 0) != (sq >= 0):
            t = sp / (sp - sq); out.append((P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])))
    return out

def cubic(p0, p1, p2, p3, n=10):
    return [tuple((1 - t) ** 3 * p0[i] + 3 * (1 - t) ** 2 * t * p1[i] + 3 * (1 - t) * t ** 2 * p2[i] + t ** 3 * p3[i] for i in (0, 1)) for t in [j / n for j in range(1, n + 1)]]

def line(d, cap='round'):
    return f'<path style="{LINE};stroke-linecap:{cap}" d="{d}"/>'

def face(poly, a, knock=(), clip_d=None, clip=None, raw=None):
    """The violet face: poly right of the facet line through a (or raw, a ready path), knocked back around each
    (path, width) in knock, optionally clipped to a path. 'ID' is replaced per symbol."""
    clip_d = clip_d or clip
    d = raw if raw else path(globals()['clip'](poly, a))
    defs, attrs = '', ''
    if knock:
        ks = ''.join(f'<path d="{k}" fill="none" stroke="#000" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round"/>' if w else f'<path d="{k}" fill="#000"/>' for k, w in knock)
        defs += f'<mask id="ID-k" maskUnits="userSpaceOnUse" x="-4" y="-4" width="64" height="64"><rect x="-4" y="-4" width="64" height="64" fill="#fff"/>{ks}</mask>'
        attrs += ' mask="url(#ID-k)"'
    if clip_d:
        defs += f'<clipPath id="ID-c"><path d="{clip_d}"/></clipPath>'
        attrs += ' clip-path="url(#ID-c)"'
    return (f'<defs>{defs}</defs>' if defs else '') + f'<path style="{PLANE}"{attrs} d="{d}"/>'

# ---------------- shapes, per size ----------------
def shield_round(S):
    T = {20: ((10, 2), (16, 5), 9.5, ((16, 13.3), (13.5, 16.3), (10, 18))),
         24: ((12, 3), (19, 6), 11.5, ((19, 16), (16.2, 19.4), (12, 21))),
         32: ((16, 4), (25, 8), 15, ((25, 21), (21.4, 25.6), (16, 28)))}[S]
    top, sh, yv, (c1, c2, bot) = T
    L = S - sh[0]
    d = (f'M{f(top[0])} {f(top[1])} L{f(sh[0])} {f(sh[1])} V{f(yv)} C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(bot[0])} {f(bot[1])} '
         f'C{f(S - c2[0])} {f(c2[1])} {f(S - c1[0])} {f(c1[1])} {f(L)} {f(yv)} V{f(sh[1])} Z')
    poly = [top, sh, (sh[0], yv)] + cubic((sh[0], yv), c1, c2, bot) + cubic(bot, (S - c2[0], c2[1]), (S - c1[0], c1[1]), (L, yv)) + [(L, sh[1])]
    return {'d': d, 'poly': poly}

def bolt_line(S):
    k = S / 24; c = S / 2
    y = round(12 * k)
    pts = [(c + 1.5 * k, 6.5 * k), (c - 2 * k, y), (c + 2 * k, y), (c - 1.5 * k, 17.5 * k)]
    return path(pts, False)

def shield_facet(S):
    return {20: [(10, 2), (16, 5), (16, 10), (10, 18), (4, 10), (4, 5)],
            24: [(12, 3), (19, 6), (19, 12), (12, 21), (5, 12), (5, 6)],
            32: [(16, 4), (25, 8), (25, 16), (16, 28), (7, 16), (7, 8)]}[S]

def check(S):
    return {20: 'M7 10 9 12 13 8', 24: 'M8 12 11 15 16 10', 32: 'M11 16 15 20 21 14'}[S]

def house_bubble(S):   # the tail at the left foot: the left wall runs on past the floor and turns back at 45 degrees
    return {20: [(10, 2), (17, 9), (17, 15), (7, 15), (3, 19), (3, 9)],
            24: [(12, 3), (20, 11), (20, 18), (8, 18), (4, 22), (4, 11)],
            32: [(16, 4), (27, 15), (27, 24), (11, 24), (5, 30), (5, 15)]}[S]

def house_bubble2(S):  # the tail at the right foot
    return {20: [(10, 2), (17, 9), (17, 19), (13, 15), (3, 15), (3, 9)],
            24: [(12, 3), (20, 11), (20, 22), (16, 18), (4, 18), (4, 11)],
            32: [(16, 4), (27, 15), (27, 30), (21, 24), (5, 24), (5, 15)]}[S]

def door(S):
    return {20: 'M9 15V12H12V15', 24: 'M11 18V14H15V18', 32: 'M14 24V18H19V24'}[S]

def seam_face(S, sh):
    k = S / 24; c = S / 2; y = round(12 * k)
    p = [(c + 1.5 * k, 6.5 * k), (c - 2 * k, y), (c + 2 * k, y), (c - 1.5 * k, 17.5 * k)]
    def ext(a, b, t): return (a[0] + (a[0] - b[0]) * t, a[1] + (a[1] - b[1]) * t)
    poly = [ext(p[0], p[1], 2), p[0], p[1], p[2], p[3], ext(p[3], p[2], 2), (S + 4, S + 4), (S + 4, -4)]
    return face(None, None, knock=[(path(p, False), 2 + 2 * gap(S))], clip=sh['d'], raw=path(poly))

def full_cut(S, sh):
    k = S / 24; c = S / 2
    b = [(14.2, 5.6), (8.4, 12.9), (11.5, 12.9), (9.8, 18.4), (15.6, 11.1), (12.5, 11.1)]
    b = [(c + (x - 12) * k, y * k) for x, y in b]
    return face(None, None, knock=[(path(b), 0)], clip=sh['d'], raw=f'M0 0H{S}V{S}H0Z')

def tag(S):            # the price tag: square corner up-left, its point down-right; 45-degree edges
    return {20: [(3, 3), (10, 3), (17, 10), (10, 17), (3, 10)],
            24: [(4, 4), (12, 4), (20, 12), (12, 20), (4, 12)],
            32: [(5, 5), (16, 5), (27, 16), (16, 27), (5, 16)]}[S]
def tag_hole(S):       # (cx, cy, r): a ring
    return {20: (7, 7, 1.25), 24: (8.5, 8.5, 1.5), 32: (11, 11, 2)}[S]
def pin(S):            # a cut-stone pin: flat top, 45-degree shoulders, short upright sides, a point
    return {20: [(7, 2), (13, 2), (16, 5), (16, 8), (10, 18), (4, 8), (4, 5)],
            24: [(9, 3), (15, 3), (19, 7), (19, 10), (12, 21), (5, 10), (5, 7)],
            32: [(12, 4), (20, 4), (25, 9), (25, 13), (16, 28), (7, 13), (7, 9)]}[S]
def pin_hole(S):
    return {20: (10, 7.5, 2), 24: (12, 9, 2.5), 32: (16, 12, 3)}[S]
def bubble(S):         # the source: a speech box, its tail at the left foot
    return {20: [(2, 3), (18, 3), (18, 14), (9, 14), (5, 18), (5, 14), (2, 14)],
            24: [(3, 4), (21, 4), (21, 17), (11, 17), (6, 21), (6, 17), (3, 17)],
            32: [(4, 5), (28, 5), (28, 22), (14, 22), (8, 28), (8, 22), (4, 22)]}[S]
def bubble_lines(S):
    return {20: 'M6 7H12M6 10H9', 24: 'M7 8.5H15M7 12.5H11', 32: 'M9 11H20M9 16H15'}[S]
def circ(c): x, y, r = c; return f'M{f(x - r)} {f(y)}a{f(r)} {f(r)} 0 1 0 {f(2 * r)} 0a{f(r)} {f(r)} 0 1 0 {f(-2 * r)} 0Z'
