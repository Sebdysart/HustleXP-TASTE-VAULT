# SUPERSEDED in round N2 by icons/gen2.py (per-size drawings, 2 px line on whole pixels). Running this overwrites icons/sprite.svg with the round N set.
# Round N: builds icons/sprite.svg, the HustleXP trust icons. 24 grid, 1.75 line. Each icon is one outline in the mark's
# lavender and ONE violet face: the part of the outline's shape that lies right of a "facet line", the bolt's own slant
# (62 degrees, rising to the right, the angle "handled." uses), so every icon is split the way the mark's faces are.
# The insured shield's face is the bolt itself; the neighbours' face is the speech facet.
import math
ANG = math.radians(62)
D = (math.cos(ANG), -math.sin(ANG))          # direction up the facet line (screen y down)
def right_of(p, a):                            # is p right of the line through a along D (the deep face side)
    return (p[0] - a[0]) * (-D[1]) - (p[1] - a[1]) * (-D[0]) < 0 if False else ((p[0]-a[0])*D[1] - (p[1]-a[1])*D[0]) < 0
def clip(poly, a):
    """Sutherland-Hodgman: keep the part of poly right of the facet line through a."""
    out = []
    n = len(poly)
    def side(p): return (p[0] - a[0]) * (-D[1]) + (p[1] - a[1]) * (D[0])   # >0: right of the line
    for i in range(n):
        P, Q = poly[i], poly[(i + 1) % n]; sp, sq = side(P), side(Q)
        if sp >= 0: out.append(P)
        if (sp >= 0) != (sq >= 0):
            t = sp / (sp - sq); out.append((P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])))
    return out
f = lambda v: ('%.2f' % v).rstrip('0').rstrip('.')
def path(poly, close=True): return 'M' + ' '.join(f'{f(x)} {f(y)}' for x, y in poly) + ('Z' if close else '')
LN = 'fill:none;stroke:var(--ic-line,#e6b6fb);stroke-width:1.75;stroke-linejoin:miter;stroke-miterlimit:4;stroke-linecap:round'
PL = 'fill:var(--ic-plane,#7d22f7)'
def ln(d): return f'<path style="{LN}" d="{d}"/>'
def pl(d): return f'<path style="{PL}" d="{d}"/>'
ICONS = {}
# quote reviewed: a faceted shield (straight facets), the check inside
shield = [(12, 2.9), (19.1, 5.4), (19.1, 11.4), (12, 20.9), (4.9, 11.4), (4.9, 5.4)]
ICONS['reviewed'] = pl(path(clip(shield, (12.6, 11)))) + ln(path(shield)) + ln('M8.7 11.4l2.3 2.3 4.4-4.9')
# insured business: the rounded shield, the bolt cut through it as its one face
bolt = [(14.2, 5.6), (8.4, 12.9), (11.5, 12.9), (9.8, 18.4), (15.6, 11.1), (12.5, 11.1)]
ICONS['insured'] = ln('M12 2.9 19.1 5.6V11c0 4.6-2.9 8.3-7.1 10.1C7.8 19.3 4.9 15.6 4.9 11V5.6Z') + pl(path(bolt))
# see the price first: the tag, square corner and hole up-left, its flat foot down-right; the face is its far half
tag = [(3.6, 3.6), (11.6, 3.6), (20.6, 12.6), (12.6, 20.6), (3.6, 11.6)]
ICONS['price'] = pl(path(clip(tag, (12.4, 12.4)))) + ln(path(tag)) + f'<circle style="{LN}" cx="8.1" cy="8.1" r="1.6"/>'
# local to the Eastside: a faceted pin (a cut stone), the hole on its axis
pin = [(12, 2.9), (17.4, 5.3), (19.2, 10.2), (12, 21.1), (4.8, 10.2), (6.6, 5.3)]
ICONS['local'] = pl(path(clip(pin, (12.3, 11)))) + ln(path(pin)) + f'<circle style="{LN}" cx="12" cy="9.8" r="2.3"/>'
# recommended by neighbours: a house, and a speech facet over its roof (the one face)
bub = [(13.2, 2.9), (21.1, 2.9), (19.8, 10.1), (17.1, 10.1), (14.4, 12.7), (14.8, 10.1), (11.9, 10.1)]
ICONS['neighbors'] = ln('M2.9 21.1V14.1L8 9.8 13.1 14.1V21.1Z') + ln('M6.4 21.1V17.4H9.6V21.1') + pl(path(bub)) + ln(path(bub))
# the source line's small mark (a recommendation): a speech facet with two lines of words, its right face filled
rb = [(5.9, 4.1), (20.9, 4.1), (18.8, 15.3), (11.6, 15.3), (6.9, 19.9), (7.6, 15.3), (3.8, 15.3)]
ICONS['rec'] = pl(path(clip(rb, (13.6, 9.6)))) + ln(path(rb)) + ln('M8.2 8.3H15.9M7.6 11.2H12.6')
svg = ['<svg xmlns="http://www.w3.org/2000/svg" class="hx-sprite" width="0" height="0" aria-hidden="true" focusable="false">',
       '  <!-- HustleXP trust icons (round N, icons/gen.py). 24 grid, 1.75 line. The mark\'s lavender line and one violet face,',
       '       each face cut on the bolt\'s 62-degree slant. Drawn for this page; no icon library. -->']
for k, v in ICONS.items(): svg.append(f'  <symbol id="hx-i-{k}" viewBox="0 0 24 24">{v}</symbol>')
svg.append('</svg>')
open('/home/claude/north-star/work-full-n/icons/sprite.svg', 'w').write('\n'.join(svg) + '\n')
print('\n'.join(svg))
