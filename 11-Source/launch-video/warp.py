"""The v6 film clock: internal (scene) time <-> film time. Phone scenes are slowed; A, C (with its 0.3 s hold), E1 and F run at 1x."""
import json, os
W = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'warp.json')))
SEGS, END = W['segs'], W['end']
def film(t):
    """film time of internal time t (a hold maps to its end, so cues after it move with the picture)"""
    F = 0.0
    for s in SEGS:
        if s[0] == 'hold':
            if t >= s[1]: F += s[2]
            continue
        a, b, k = s
        if t <= a: break
        F += (min(t, b) - a) * k
    return F
def internal(T):
    F = 0.0
    for s in SEGS:
        if s[0] == 'hold':
            if T < F + s[2]: return s[1]
            F += s[2]; continue
        a, b, k = s; d = (b - a) * k
        if T < F + d: return a + (T - F) / k
        F += d
    return SEGS[-1][1]
