import numpy as np, wave
SR, END = 48000, 10.75
n = int(SR * END); t = np.arange(n) / SR; L = np.zeros(n); R = np.zeros(n)
def add(x, start, gain=1.0, pan=0.0):
    i = int(start * SR); x = x[: max(0, n - i)]; L[i:i + len(x)] += x * gain * (1 - pan); R[i:i + len(x)] += x * gain * (1 + pan)
def ex(d, r): k = np.arange(int(d * SR)) / SR; return k, np.exp(-k / r) * np.clip(k / 0.002, 0, 1)
def tick(f, g=1.0):
    k, e = ex(0.06, 0.012); return (np.sin(2 * np.pi * f * k) + 0.25 * np.random.default_rng(int(f)).standard_normal(len(k)) * np.exp(-k / 0.004)) * e * g
def swell(d, f0, f1, top=0.85):   # airy rising tone: detuned partials + filtered noise
    k = np.arange(int(d * SR)) / SR; u = np.clip(k / (d * top), 0, 1); f = f0 + (f1 - f0) * u ** 1.4; ph = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sin(ph) + 0.5 * np.sin(ph * 1.005 + 1) + 0.25 * np.sin(2 * ph); nz = np.convolve(np.random.default_rng(3).standard_normal(len(k)), np.ones(40) / 40, 'same')
    return (tone * 0.8 + nz * 1.5) * (0.15 + 0.85 * u) * np.clip((d - k) / 0.06, 0, 1)
pad = sum(np.sin(2 * np.pi * f * t + p) * g for f, g, p in [(98, .5, 0), (146.8, .35, 1), (196, .25, 2), (293.7, .1, 3)])
pad *= (0.7 + 0.3 * np.sin(2 * np.pi * 0.09 * t)) * np.clip(t / 1.0, 0, 1) * np.clip((END - t) / 1.2, 0, 1)
L += pad * 0.045; R += pad * 0.045
add(tick(1900), 2.05, 0.22); add(swell(0.83, 160, 300), 2.55, 0.07)            # first, short lift…
k, e = ex(0.25, 0.08); add(np.sin(2 * np.pi * (300 - 500 * k) .clip(90) * k) * e, 3.38, 0.12)   # …falls back
add(tick(1900), 4.65, 0.22); add(swell(0.9, 160, 520), 5.15, 0.10)              # full lift
add(tick(3100), 5.57, 0.22)                                                       # armed
k, e = ex(0.7, 0.16); add(np.sin(2 * np.pi * np.cumsum(95 * np.exp(-k / 0.07) + 46) / SR) * e, 6.05, 0.6)   # release thump
k = np.arange(int(1.3 * SR)) / SR; sh = sum(np.sin(2 * np.pi * f * k + i) for i, f in enumerate([1760, 2217, 2637, 3520])) * np.sin(np.pi * np.clip(k / 1.3, 0, 1)) ** 2
add(sh, 7.0, 0.03, 0.15)                                                          # edge glow shimmer
k, e = ex(2.4, 0.8); ch = sum(np.sin(2 * np.pi * f * k) * g * np.exp(-k / d) for f, g, d in [(880, .6, .9), (1318.5, .45, .7), (1760, .2, .4)])
add(ch, 7.95, 0.2, -0.1); add(ch, 7.97, 0.16, 0.1)                               # check chime
x = np.stack([L, R], 1); x /= np.abs(x).max() / 0.7
with wave.open('pay/sound2.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
