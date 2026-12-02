"""A synthesized music bed for the launch film (made here from sine/saw/noise, so no licensing).
100 BPM, F major; sections follow the film's cut points. usage: music.py OUT.wav DEMO_START DEMO_LEN TRUST_LEN PROOF_LEN END_LEN"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 48000
out = sys.argv[1]
demo0, demoL, trustL, proofL, endL = map(float, sys.argv[2:7])
T = demo0 + demoL + trustL + proofL + endL
N = int(T * SR) + 1
BEAT = 0.6
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(7)

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def put(sig, t0, gl=1.0, gr=1.0):
    a = int(t0 * SR); b = min(N, a + len(sig))
    if b <= a: return
    L[a:b] += sig[:b - a] * gl; R[a:b] += sig[:b - a] * gr
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)

# chords (MIDI): Fmaj9, Dm9, Bbmaj9, Csus/6
CH = [[53, 57, 60, 64, 67], [50, 53, 57, 60, 64], [46, 50, 53, 57, 60], [48, 53, 55, 57, 62]]
ROOT = [41, 38, 46, 36]

def saw(f, n, ph=0.0):
    t = np.arange(n) / SR
    return 2 * ((f * t + ph) % 1.0) - 1

def pad(chord, dur, amp=0.05, att=0.6, rel=0.9, cutoff=1400):
    n = int((dur + rel) * SR); t = np.arange(n) / SR
    env = np.minimum(1, t / att) * np.where(t < dur, 1, np.exp(-(t - dur) / (rel / 3)))
    l = np.zeros(n); r = np.zeros(n)
    for m in chord:
        f = hz(m + 12 * (m < 48))
        for c, g in ((-7, 0), (0, 1), (7, 2)):
            ff = f * 2 ** (c / 1200)
            s = saw(ff, n, rng.random())
            if g == 0: l += s
            elif g == 2: r += s
            else: l += 0.6 * s; r += 0.6 * s
    return lp(l, cutoff) * env * amp, lp(r, cutoff) * env * amp

def pluck(m, amp=0.09, dec=4.5):
    n = int(1.6 * SR); t = np.arange(n) / SR; f = hz(m)
    s = np.sin(2 * np.pi * f * t + 1.1 * np.exp(-t * 9) * np.sin(2 * np.pi * 2 * f * t))
    return s * np.exp(-t * dec) * np.minimum(1, t / 0.003) * amp

def kick(amp=0.5):
    n = int(0.45 * SR); t = np.arange(n) / SR
    f = 44 + 80 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7.5) * amp

def hat(amp=0.035):
    n = int(0.06 * SR); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 7000) * np.exp(-t * 70) * amp

def sub(m, dur, amp=0.16):
    n = int(dur * SR); t = np.arange(n) / SR
    env = np.minimum(1, t / 0.01) * np.exp(-t * 2.2)
    return np.sin(2 * np.pi * hz(m) * t) * env * amp

def riser(dur, amp=0.12):
    n = int(dur * SR); t = np.arange(n) / SR; x = t / dur
    nz = rng.standard_normal(n)
    out = np.zeros(n); step = SR // 50
    for k in range(0, n, step):   # sweep a band upward
        c = 400 * (16 ** x[k]); seg = bp(nz[max(0, k - 2048):k + step], c * 0.7, min(c * 1.4, 20000))
        out[k:k + step] = seg[-len(out[k:k + step]):]
    return out * (x ** 2) * amp

def boom(amp=0.5):
    n = int(2.5 * SR); t = np.arange(n) / SR
    f = 38 + 30 * np.exp(-t * 6)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.8) * amp

bar = BEAT * 4
def chord_at(t): return int((t // bar) % 4)

# 1) open montage 0 - 4.8: plucks on 8ths, soft kick, sub; 4.8 - 6.0: riser, kick stops
for k in range(int(4.8 / (BEAT / 2))):
    t = k * BEAT / 2; ci = chord_at(t); ch = CH[ci]
    put(pluck(ch[[0, 2, 4, 3, 1, 2, 4, 3][k % 8]] + 12, 0.075), t, 0.9 if k % 2 else 0.7, 0.7 if k % 2 else 0.9)
for k in range(8):
    put(kick(0.38), k * BEAT)
    put(hat(0.03), k * BEAT + BEAT / 2)
for b in range(2):
    put(sub(ROOT[b], bar * 0.95), b * bar)
    l, r = pad(CH[b], bar, 0.028); put(l, b * bar, 1, 0); put(r, b * bar, 0, 1)
put(riser(1.2, 0.10), 4.8)
for k in range(4): put(pluck(CH[0][k % 5] + 24, 0.04, 6), 4.8 + k * BEAT / 2)

# 2) "handled." at 6.0: boom + chord, held pad to the demo
put(boom(0.42), 6.0)
l, r = pad(CH[0], 3.4, 0.05, att=0.05, rel=1.2, cutoff=2600); put(l, 6.0, 1, 0); put(r, 6.0, 0, 1)
for m in CH[0][1:]: put(pluck(m + 12, 0.06, 2.5), 6.0)

# 3) demo + trust + proof: the groove, chord per bar
g0, g1 = demo0, demo0 + demoL + trustL + proofL
nb = int(round((g1 - g0) / bar))
for b in range(nb):
    t = g0 + b * bar; ci = b % 4; ch = CH[ci]
    light = t >= demo0 + demoL   # trust and proof: lighter
    l, r = pad(ch, bar, 0.034 if not light else 0.03); put(l, t, 1, 0); put(r, t, 0, 1)
    put(sub(ROOT[ci], bar * 0.48, 0.15), t); put(sub(ROOT[ci], bar * 0.48, 0.11), t + bar / 2)
    for k in range(4):
        if not (b == 0 and k == 0): put(kick(0.36 if k % 2 == 0 else 0.22), t + k * BEAT)
        put(hat(0.028), t + k * BEAT + BEAT / 2)
        if not light and k % 2 == 1: put(hat(0.018), t + k * BEAT + BEAT * 0.75)
    pat = [0, 2, 4, 2, 3, 2, 4, 1] if not light else [0, 4, 2, 4, 3, 4, 2, 4]
    for k in range(8):
        put(pluck(ch[pat[k]] + 12, 0.055 if not light else 0.045), t + k * BEAT / 2, 0.75 + 0.2 * (k % 2), 0.95 - 0.2 * (k % 2))
put(riser(1.2, 0.07), g0 - 1.2)

# 4) end card: resolve on F, long tail
e0 = g1
put(boom(0.30), e0)
l, r = pad(CH[0] + [72], endL - 0.8, 0.055, att=0.08, rel=1.8, cutoff=3000); put(l, e0, 1, 0); put(r, e0, 0, 1)
for k, m in enumerate([65, 69, 72, 76]): put(pluck(m, 0.06, 2.0), e0 + k * 0.15)
put(sub(41, 3.5, 0.18), e0)

# reverb, master
n = int(2.4 * SR); t = np.arange(n) / SR
ir = rng.standard_normal((2, n)) * np.exp(-t * 2.6); ir[:, :int(0.012 * SR)] = 0
ir = lp(ir, 6000) / np.sqrt(n) * 2.2
wl = fftconvolve(L, ir[0])[:N]; wr = fftconvolve(R, ir[1])[:N]
L2 = L + 0.32 * wl; R2 = R + 0.32 * wr
fade = np.ones(N); f0 = int((T - 0.9) * SR); fade[f0:] = np.linspace(1, 0, N - f0) ** 2
x = np.stack([L2, R2], 1) * fade[:, None]
x = hp(x.T, 28).T
x = np.tanh(x * 1.3) / 1.3
x = x / np.max(np.abs(x)) * 0.89
wavfile.write(out, SR, (x * 32767).astype(np.int16))
print('wrote', out, f'{T:.2f}s')
