"""Music and sound design for launch film v3 (synthesized here: no licensing). 100 BPM, F major, cues on the film's cuts.
Typing is marked with a few soft taps, not a tick per letter; effects land on changes only.
usage: music3.py OUT.wav [E variant 1|2]"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

from warp import film as FT, END
SR = 48000; T = END; N = int(T * SR)   # v6: cue times below are internal (scene) time, mapped to the film clock
EV = sys.argv[2] if len(sys.argv) > 2 else "1"
TYPING = (sys.argv[3] if len(sys.argv) > 3 else "0") == "1"   # S5 A/B: soft clicks while typing, or silence with only the Send
CUT = (sys.argv[4] if len(sys.argv) > 4 else "1") == "1"      # v5 A/B: hard cuts (9.6, 18.0) in place of the two whips
BEAT = 0.6; BAR = 2.4
M = np.zeros((2, N)); S = np.zeros((2, N))      # music bus, effects bus
rng = np.random.default_rng(11)
hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)
def put(bus, sig, t0, gl=1.0, gr=1.0, film=False):
    if not film: t0 = FT(t0)                     # a cue lands where its picture moment lands on the v6 clock (C's hold included)
    a = int(t0 * SR); b = min(N, a + len(sig))
    if b > a: bus[0, a:b] += sig[:b - a] * gl; bus[1, a:b] += sig[:b - a] * gr
lp = lambda x, f, o=2: sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
hp = lambda x, f, o=2: sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
bp = lambda x, lo, hi: sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
tt = lambda d: np.arange(int(d * SR)) / SR

CH = [[53, 57, 60, 64, 67], [50, 53, 57, 60, 64], [46, 50, 53, 57, 60], [48, 53, 55, 57, 62]]
ROOT = [41, 38, 46, 36]
def saw(f, n): t = np.arange(n) / SR; return 2 * ((f * t + rng.random()) % 1.0) - 1
def pad(chord, dur, amp, att=0.5, rel=1.0, cut=1500):
    n = int((dur + rel) * SR); t = np.arange(n) / SR
    env = np.minimum(1, t / att) * np.where(t < dur, 1, np.exp(-(t - dur) / (rel / 3)))
    l = np.zeros(n); r = np.zeros(n)
    for m in chord:
        f = hz(m + 12 * (m < 48))
        l += saw(f * 2 ** (-7 / 1200), n) + 0.6 * saw(f, n); r += saw(f * 2 ** (7 / 1200), n) + 0.6 * saw(f, n)
    return lp(l, cut) * env * amp, lp(r, cut) * env * amp
def pluck(m, amp, dec=4.5):
    t = tt(1.4); f = hz(m)
    return np.sin(2 * np.pi * f * t + 1.1 * np.exp(-t * 9) * np.sin(4 * np.pi * f * t)) * np.exp(-t * dec) * np.minimum(1, t / 0.003) * amp
def kick(amp):
    t = tt(0.42); f = 44 + 80 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7.5) * amp
def hat(amp):
    t = tt(0.06); return hp(rng.standard_normal(len(t)), 7000) * np.exp(-t * 70) * amp
def sub(m, dur, amp):
    t = tt(dur); return np.sin(2 * np.pi * hz(m) * t) * np.minimum(1, t / 0.01) * np.exp(-t * 2.2) * amp
def boom(amp):
    t = tt(2.2); f = 38 + 30 * np.exp(-t * 6); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.0) * amp
def chime(notes, amp, dec=2.2):
    t = tt(2.0); s = sum(np.sin(2 * np.pi * hz(m) * t) * (0.6 ** k) for k, m in enumerate(notes))
    return s * np.exp(-t * dec) * np.minimum(1, t / 0.004) * amp
def whoosh(dur, amp, peak=0.55):
    n = int(dur * SR); x = np.arange(n) / n; nz = rng.standard_normal(n); out = np.zeros(n); step = SR // 100
    for k in range(0, n, step):
        c = 300 * (20 ** (1 - abs(x[k] - peak) / max(peak, 1 - peak)))
        seg = bp(nz[max(0, k - 1024):k + step], c * 0.6, min(c * 1.6, 20000)); out[k:k + step] = seg[-len(out[k:k + step]):]
    env = np.where(x < peak, (x / peak) ** 2, ((1 - x) / (1 - peak)) ** 1.5)
    return out * env * amp
def tick(amp):
    t = tt(0.012); return hp(rng.standard_normal(len(t)), 3500) * np.exp(-t * 500) * amp
def pop(amp):
    t = tt(0.09); f = 950 * np.exp(-t * 9) + 420; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 45) * amp
def shimmer(dur, amp):
    t = tt(dur); s = sum(np.sin(2 * np.pi * hz(m) * t + 3 * np.sin(2 * np.pi * 5.2 * t)) for m in (84, 88, 91))
    return s * np.sin(np.pi * np.minimum(1, t / dur)) ** 2 * amp

K = np.zeros((2, N))   # typing texture bus, levelled against the music after the mix is built
def click(amp, pitch=1.0):
    """a soft key click: high-mid (1.6-3.2 kHz) texture, rounded 3 ms attack, about 28 ms long; no low thump, no hiss"""
    n = int(0.028 * SR); t = np.arange(n) / SR
    env = np.where(t < 0.003, 0.5 - 0.5 * np.cos(np.pi * t / 0.003), np.exp(-(t - 0.003) / 0.0075))
    body = bp(rng.standard_normal(n), 1600 * pitch, 3200 * pitch) * 0.8 + np.sin(2 * np.pi * 2350 * pitch * t) * 0.35
    return body * env * amp
def typing(t0, t1, pan, seed, step=0.15):
    """clicks on the 100 BPM sixteenth grid for the length of a typing run (not one per letter)"""
    g = np.random.default_rng(seed); k = 0
    while t0 + k * step < t1 - 1e-6:
        put(K, click(0.9 + 0.2 * g.random(), 0.94 + 0.12 * g.random()), t0 + k * step, 1 - pan, 1 + pan); k += 1
def tap(amp, pitch=1.0):
    """a single soft press (buttons): rounded mid body, darkened transient"""
    t = tt(0.06); f = 420 * pitch * (1 + 0.3 * np.exp(-t * 90))
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 60)
    clk = lp(hp(rng.standard_normal(len(t)), 1500), 4500) * np.exp(-t * 380) * 0.4
    return (body + clk) * np.minimum(1, t / 0.0015) * amp
def lift(dur, amp):
    """an airy rise for a card lifting off the glass"""
    n = int(dur * SR); x = np.arange(n) / n; nz = rng.standard_normal(n)
    s = bp(nz, 700, 5200) * (x ** 1.6) * np.exp(-np.maximum(0, x - 0.8) * 12)
    return s * amp + shimmer(dur, amp * 0.25)[:n]
def ding(amp):
    return chime([84, 91], amp, 3.4) + np.concatenate([np.zeros(int(0.09 * SR)), chime([88, 95], amp * 0.8, 3.6)])[:int(2.0 * SR)]
# --- groove helper (chord index given)
def groove(t0, t1, ci0=0, light=False, kick_on=True):
    t0, t1 = FT(t0), FT(t1)                      # sections are named in internal time; tempo stays 100 BPM in film time
    b = t0; ci = ci0
    while b < t1 - 1e-6:
        ch = CH[ci % 4]; d = min(BAR, t1 - b)
        l, r = pad(ch, d, 0.026 if not light else 0.022); put(M, l, b, 1, 0, True); put(M, r, b, 0, 1, True)
        if kick_on: put(M, sub(ROOT[ci % 4], BAR * 0.48, 0.13), b, film=True); put(M, sub(ROOT[ci % 4], BAR * 0.48, 0.09), b + BAR / 2, film=True)
        for k in range(4):
            tb = b + k * BEAT
            if tb >= t1 - 1e-6: break
            if kick_on and not light: put(M, kick(0.30 if k % 2 == 0 else 0.18), tb, film=True)
            put(M, hat(0.022), tb + BEAT / 2, film=True)
        pat = [0, 2, 4, 2, 3, 2, 4, 1]
        for k in range(8):
            tb = b + k * BEAT / 2
            if tb < t1 - 1e-6: put(M, pluck(ch[pat[k]] + 12, 0.034 if not light else 0.028), tb, 0.75 + 0.2 * (k % 2), 0.95 - 0.2 * (k % 2), True)
        b += BAR; ci += 1

# --- A: dark open (0 - 2.4), as v2, with a little air for the glints
l, r = pad(CH[0], 2.3, 0.03, att=0.9, rel=0.6); put(M, l, 0.0, 1, 0); put(M, r, 0.0, 0, 1)
for k, m in enumerate([65, 69, 72]): put(M, pluck(m, 0.05, 5), 0.18 + k * 0.11)
put(M, boom(0.30), 0.88); put(S, chime([84, 91], 0.07), 0.9); put(S, chime([96], 0.05, 3.5), 1.42)
put(S, shimmer(0.8, 0.008), 1.3)
put(S, whoosh(0.55, 0.16, peak=0.75), 1.9)
# --- B: the customer's intake (2.4 - 9.6)
put(M, boom(0.22), 2.4); groove(2.4, 9.6, 1)
typing(2.6, 4.08, 0.25, 3)                                       # the job, typed
put(S, pop(0.10), 4.62); put(S, chime([84, 89], 0.045, 3.2), 4.64)  # send
put(S, chime([88], 0.05, 3.0), 4.97)                             # the AI's question
typing(6.15, 7.0, 0.25, 5)                                       # the reply
put(S, pop(0.10), 7.29); put(S, chime([84, 89], 0.04, 3.2), 7.31)
put(S, chime([84, 88, 91], 0.06), 7.64); put(S, lift(0.45, 0.05), 7.92)
if CUT: put(M, boom(0.2), 9.6)                                     # the cut lands on the bar line
else: put(S, whoosh(0.5, 0.17), 9.2)
# --- business beat (9.6 - 12.6): request in, quote out
groove(9.6, 12.5, 0, light=True)
put(S, ding(0.06), 9.96)
for t0 in (10.91, 11.08, 11.25): put(K, click(1.0), t0, 1.2, 0.8)
put(S, pop(0.06), 11.46)
put(S, tap(0.07), 12.43, 1.2, 0.8); put(S, pop(0.10), 12.45); put(S, chime([88, 95], 0.06, 2.6), 12.47)
put(S, whoosh(0.5, 0.16), 12.45)
# --- C: dark statement (12.6 - 14.2), v2 + 3.0
l, r = pad(CH[1], 1.8, 0.03, att=0.05, rel=0.8); put(M, l, 12.6, 1, 0); put(M, r, 12.6, 0, 1)
put(M, sub(ROOT[1], 0.9, 0.12), 12.6)
put(M, boom(0.30), 13.62); put(M, pluck(72, 0.06, 3), 13.62); put(M, pluck(77, 0.05, 3), 13.68)
put(S, whoosh(0.5, 0.16), 14.0)
# --- D: the quote (14.2 - 17.95)
put(M, kick(0.3), 14.4); groove(14.4, 18.0, 2)
put(S, lift(0.38, 0.045), 14.55); put(S, tap(0.06, 0.9), 15.32, 1.2, 0.8)
put(S, tap(0.07), 17.03, 1.2, 0.8); put(S, pop(0.12), 17.05); put(S, chime([88, 95], 0.07, 2.6), 17.08)
if CUT: put(M, boom(0.2), 18.0)
else: put(S, whoosh(0.5, 0.16), 17.42)
# --- done (17.95 - 21.3): proof, then the code
groove(18.0, 21.3, 0, light=True)
put(S, tap(0.06), 18.38, 0.8, 1.2)
put(S, lift(0.32, 0.045), 19.3)
put(S, chime([84, 88, 91, 96], 0.055, 2.4), 20.6)
put(S, whoosh(0.45, 0.15), 21.08)
# --- E: trust on the color field (21.3 - 23.95)
groove(21.3, 23.95, 1, light=True)
if EV == '1':
    for k, (t0, m) in enumerate(zip([21.45, 22.4, 23.25], [72, 76, 79])):
        put(S, chime([m + 12], 0.045, 3.2), t0)
        if k: put(S, whoosh(0.22, 0.05, peak=0.5), t0 - 0.22)
else:
    for k, m in enumerate([72, 76, 79]): put(S, chime([m + 12], 0.045, 3.2), 21.66 + k * 0.32)
# --- F: end card (23.9 - 27.7), v2 + 7.2
put(M, boom(0.34), 24.05)
l, r = pad(CH[0] + [72], 3.0, 0.05, att=0.06, rel=1.4, cut=3000); put(M, l, 24.05, 1, 0); put(M, r, 24.05, 0, 1)
for k, m in enumerate([65, 69, 72, 76]): put(M, pluck(m, 0.05, 2.2), 24.05 + k * 0.14)
put(M, sub(41, 2.8, 0.16), 24.05); put(S, chime([96, 100], 0.05, 3.0), 25.2)

# level the typing texture about 6 dB under the music in the typing runs (50 ms window peak against the music's RMS)
def rms(x): return np.sqrt(np.mean(x ** 2) + 1e-12)
a, b = int(FT(2.6) * SR), int(FT(4.08) * SR); win = int(0.05 * SR)
kr = max(rms(K[:, i:i + win]) for i in range(a, b - win, win // 2)); mr = rms(M[:, a:b])
K *= 10 ** (-6 / 20) * mr / kr
if TYPING: S += K

# reverb on music, lighter on effects; mix; master
n = int(2.2 * SR); t = np.arange(n) / SR
ir = rng.standard_normal((2, n)) * np.exp(-t * 2.8); ir[:, :int(0.012 * SR)] = 0; ir = lp(ir, 6000) / np.sqrt(n) * 2.2
Mw = np.stack([fftconvolve(M[0], ir[0])[:N], fftconvolve(M[1], ir[1])[:N]])
Sw = np.stack([fftconvolve(S[0], ir[1])[:N], fftconvolve(S[1], ir[0])[:N]])
x = (M + 0.3 * Mw) + 1.25 * (S + 0.18 * Sw)
fade = np.ones(N); f0 = int((T - 1.0) * SR); fade[f0:] = np.linspace(1, 0, N - f0) ** 2
x = hp(x * fade, 28)
x = np.tanh(x * 1.25) / 1.25
x = x / np.max(np.abs(x)) * 0.89   # loudness is set afterwards by two-pass loudnorm (-14 LUFS, -1.5 dBTP)
wavfile.write(sys.argv[1], SR, (x.T * 32767).astype(np.int16))
print('wrote', sys.argv[1])
