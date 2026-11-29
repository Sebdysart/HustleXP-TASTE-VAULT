# Round N2 (critic: "snap to whole pixels", brief N2 item 1): the HustleXP trust icons redrawn per size. One drawing
# for each size the page uses (20, 24, 32), every horizontal and vertical edge on a whole pixel with a 2 px line, so
# they are crisp on 1x screens; the violet face is cut on the bolt's 62-degree slant as before, and where a line
# crosses the face the face steps back by a gap (a mask), so the check, the hole and the words never merge into it.
#   reviewed   the faceted shield; the check cut through its face
#   insured    the shield's own face is the violet plane, the mark's bolt cut out of it (cover, not power)
#   price      the tag, square corner and hole up-left; its point is the face
#   local      a cut-stone pin, the hole on its axis
#   neighbors  one object: a house that speaks (the left wall runs on past the floor into a speech tail), half in violet
#   rec        the source line's mark: a speech box with two lines of words, its right part the face
# usage: python3 icons/gen2.py   -> icons/sprite.svg (every icon at 20, 24, 32) and icons/sprite-page.svg (the sizes the
#        page uses: neighbors 32; price, insured, reviewed 24; rec 20)
import sys
sys.path.insert(0, '/home/claude/north-star/work-full-n/icons')
from geo2 import *

def draw(name, S):
    k = S / 24
    if name == 'reviewed':
        fs = shield_facet(S); ck = check(S)
        return face(fs, slant_pt(S, 11, 12), knock=[(ck, 2 + 2 * gap(S))]) + line(path(fs)) + line(ck)
    if name == 'insured':
        sh = shield_round(S)
        b = [(14.2, 5.6), (8.4, 12.9), (11.5, 12.9), (9.8, 18.4), (15.6, 11.1), (12.5, 11.1)]
        b = [(S / 2 + (x - 12) * k, y * k) for x, y in b]
        return face(None, None, knock=[(path(b), 0)], clip=sh['d'], raw=f'M0 0H{S}V{S}H0Z') + line(sh['d'])
    if name == 'price':
        tg = tag(S); h = {20: (7, 7, 1.5), 24: (9, 9, 1.75), 32: (11, 11, 2)}[S]
        dot = f'<circle style="fill:var(--ic-line,#e6b6fb)" cx="{f(h[0])}" cy="{f(h[1])}" r="{f(h[2])}"/>' if S < 32 else line(circ(h))
        kn = [(circ((h[0], h[1], h[2] + gap(S))), 0)] if S < 32 else [(circ(h), 2 + 2 * gap(S))]   # a dot at 20 and 24, a ring at 32
        return face(tg, slant_pt(S, 13, 13), knock=kn) + line(path(tg)) + dot
    if name == 'local':
        pn = pin(S); h = {20: (10, 8, 2), 24: (12, 9, 2.5), 32: (16, 12, 3)}[S]
        return face(pn, slant_pt(S, 12.5, 12), knock=[(circ(h), 2 + 2 * gap(S))]) + line(path(pn)) + line(circ(h))
    if name == 'neighbors':
        hb = house_bubble(S)
        return face(hb, slant_pt(S, 13, 12)) + line(path(hb))
    if name == 'rec':
        bb = bubble(S); ln = {20: 'M6 7H12M6 10H9', 24: 'M7 8H15M7 12H11', 32: 'M9 11H20M9 16H15'}[S]
        return face(bb, slant_pt(S, 15, 11), knock=[(ln, 2 + 2 * gap(S))]) + line(path(bb)) + line(ln)

NAMES = ['reviewed', 'insured', 'price', 'local', 'neighbors', 'rec']
PAGE = [('neighbors', 32), ('price', 24), ('insured', 24), ('reviewed', 24), ('rec', 20)]
def symbol(n, S):
    i = f'hx-i-{n}-{S}'
    return f'  <symbol id="{i}" viewBox="0 0 {S} {S}">' + draw(n, S).replace('ID', i) + '</symbol>'
HEAD = ['<svg xmlns="http://www.w3.org/2000/svg" class="hx-sprite" width="0" height="0" aria-hidden="true" focusable="false">',
        '  <!-- HustleXP trust icons (round N2, icons/gen2.py): one drawing per size, 2 px line on whole pixels, the mark\'s',
        '       lavender line and one violet face cut on the bolt\'s 62-degree slant. Drawn for this page; no icon library. -->']
if __name__ == '__main__':
    D = '/home/claude/north-star/work-full-n/icons/'
    open(D + 'sprite.svg', 'w').write('\n'.join(HEAD + [symbol(n, S) for n in NAMES for S in (20, 24, 32)] + ['</svg>']) + '\n')
    open(D + 'sprite-page.svg', 'w').write('\n'.join(HEAD + [symbol(n, S) for n, S in PAGE] + ['</svg>']) + '\n')
    print(open(D + 'sprite-page.svg').read())
