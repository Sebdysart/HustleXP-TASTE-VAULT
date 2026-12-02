"""Music and sound design for launch film v2 (synthesized here: no licensing). 100 BPM, F major, cues on the film's cuts.
usage: music2.py OUT.wav"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 48000; T = 21.0; N = int(T * SR)
BEAT = 0.6; BAR = 2.4
M = np.zeros((2, N)); S = np.zeros((2, N))      # music bus, effects bus
rng = np.random.default_rng(11)
hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)
def put(bus, sig, t0, gl=1.0, gr=1.0):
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

# --- A: dark open (0 - 2.4)
l, r = pad(CH[0], 2.3, 0.03, att=0.9, rel=0.6); put(M, l, 0.0, 1, 0); put(M, r, 0.0, 0, 1)
for k, m in enumerate([65, 69, 72]): put(M, pluck(m, 0.05, 5), 0.18 + k * 0.11)
put(M, boom(0.30), 0.88); put(S, chime([84, 91], 0.07), 0.9); put(S, chime([96], 0.05, 3.5), 1.42)
put(S, whoosh(0.55, 0.16, peak=0.75), 1.9)
# --- groove helper
def groove(t0, t1, light=False, kick_on=True):
    b = t0
    while b < t1 - 1e-6:
        ci = int(round(b / BAR)) % 4; ch = CH[ci]
        l, r = pad(ch, BAR, 0.026 if not light else 0.022); put(M, l, b, 1, 0); put(M, r, b, 0, 1)
        if kick_on: put(M, sub(ROOT[ci], BAR * 0.48, 0.13), b); put(M, sub(ROOT[ci], BAR * 0.48, 0.09), b + BAR / 2)
        for k in range(4):
            tb = b + k * BEAT
            if tb >= t1 - 1e-6: break
            if kick_on and not light: put(M, kick(0.30 if k % 2 == 0 else 0.18), tb)
            put(M, hat(0.022), tb + BEAT / 2)
        pat = [0, 2, 4, 2, 3, 2, 4, 1]
        for k in range(8):
            tb = b + k * BEAT / 2
            if tb < t1 - 1e-6: put(M, pluck(ch[pat[k]] + 12, 0.034 if not light else 0.028), tb, 0.75 + 0.2 * (k % 2), 0.95 - 0.2 * (k % 2))
        b += BAR
# --- B: the app intake (2.4 - 9.6)
put(M, boom(0.22), 2.4); groove(2.4, 9.6)
for i in range(62): put(S, tick(0.05), 2.81 + i * 0.0224, 0.9, 1.0)
for i in range(0, 56, 2): put(S, tick(0.045), 6.62 + i * 0.01566, 1.0, 0.9)
put(S, pop(0.10), 4.41); put(S, pop(0.10), 7.62)
put(S, shimmer(0.75, 0.012), 4.5); put(S, shimmer(0.7, 0.012), 7.65)
put(S, chime([88], 0.05, 3.0), 5.27); put(S, chime([84, 88, 91], 0.06), 8.36)
put(S, whoosh(0.5, 0.17), 9.2)
# --- C: dark statement (9.6 - 11.4)
l, r = pad(CH[1], 1.8, 0.03, att=0.05, rel=0.8); put(M, l, 9.6, 1, 0); put(M, r, 9.6, 0, 1)
put(M, sub(ROOT[1], 0.9, 0.12), 9.6)
put(M, boom(0.30), 10.62); put(M, pluck(72, 0.06, 3), 10.62); put(M, pluck(77, 0.05, 3), 10.68)
put(S, whoosh(0.5, 0.16), 11.0)
# --- D: the quote (11.4 - 14.4)
put(M, kick(0.3), 11.4); groove(11.4, 14.4)
put(S, tick(0.08), 11.9); put(S, pop(0.12), 13.83); put(S, chime([88, 95], 0.07, 2.6), 13.86)
put(S, whoosh(0.5, 0.16), 14.02)
# --- E: trust (14.4 - 16.8)
groove(14.4, 16.8, light=True)
for k, m in enumerate([72, 76, 79]): put(S, chime([m + 12], 0.045, 3.2), 14.58 + k * 0.32)
# --- F: end card (16.8 - 21)
put(M, boom(0.34), 16.85)
l, r = pad(CH[0] + [72], 3.2, 0.05, att=0.06, rel=1.6, cut=3000); put(M, l, 16.85, 1, 0); put(M, r, 16.85, 0, 1)
for k, m in enumerate([65, 69, 72, 76]): put(M, pluck(m, 0.05, 2.2), 16.85 + k * 0.14)
put(M, sub(41, 3.0, 0.16), 16.85); put(S, chime([96, 100], 0.05, 3.0), 18.0)

# reverb on music, lighter on effects; mix; master
n = int(2.2 * SR); t = np.arange(n) / SR
ir = rng.standard_normal((2, n)) * np.exp(-t * 2.8); ir[:, :int(0.012 * SR)] = 0; ir = lp(ir, 6000) / np.sqrt(n) * 2.2
Mw = np.stack([fftconvolve(M[0], ir[0])[:N], fftconvolve(M[1], ir[1])[:N]])
Sw = np.stack([fftconvolve(S[0], ir[1])[:N], fftconvolve(S[1], ir[0])[:N]])
x = (M + 0.3 * Mw) + 1.25 * (S + 0.18 * Sw)
fade = np.ones(N); f0 = int((T - 1.0) * SR); fade[f0:] = np.linspace(1, 0, N - f0) ** 2
x = hp(x * fade, 28)
x = np.tanh(x * 1.25) / 1.25
x = x / np.max(np.abs(x)) * 0.89
wavfile.write(sys.argv[1], SR, (x.T * 32767).astype(np.int16))
print('wrote', sys.argv[1])
