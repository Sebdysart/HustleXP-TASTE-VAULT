import numpy as np, wave
SR, END = 48000, 11.0
n = int(SR * END); t = np.arange(n) / SR; L = np.zeros(n); R = np.zeros(n)
def add(x, start, gain=1.0, pan=0.0):
    i = int(start * SR); x = x[: n - i]; L[i:i + len(x)] += x * gain * (1 - pan) ; R[i:i + len(x)] += x * gain * (1 + pan)
def env(d, a=0.005, r=None):
    m = int(d * SR); e = np.ones(m); ai = max(1, int(a * SR)); e[:ai] = np.linspace(0, 1, ai)
    if r: e *= np.exp(-np.arange(m) / SR / r)
    return e
def tick(f=2400, d=0.05, r=0.012):
    k = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * f * k) * env(d, 0.001, r) + 0.3 * np.random.default_rng(1).standard_normal(len(k)) * env(d, 0.0005, 0.004)
# ambient pad: soft A2/E3/A3, slow fades
pad = sum(np.sin(2 * np.pi * f * t + p) * g for f, g, p in [(110, .5, 0), (164.8, .35, 1), (220, .25, 2), (329.6, .12, 3)])
pad *= (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t)) * np.clip(t / 1.2, 0, 1) * np.clip((END - t) / 1.5, 0, 1)
L += pad * 0.05; R += pad * 0.05
add(tick(1800), 1.40, 0.25)                                       # finger lands
d = 2.0; k = np.arange(int(d * SR)) / SR                          # rising tone under the lift (1.55 → 3.55)
f = 180 + 300 * (np.clip(k / 1.6, 0, 1) ** 1.6); ph = 2 * np.pi * np.cumsum(f) / SR
rise = (np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)) * np.clip(k / 0.5, 0, 1) * np.clip((d - k) / 0.08, 0, 1) * (0.4 + 0.6 * np.clip(k / 1.6, 0, 1))
add(rise, 1.55, 0.09)
add(tick(3200, 0.04, 0.008), 2.288, 0.3)                          # arm
d = 0.6; k = np.arange(int(d * SR)) / SR                          # release thump
fth = 90 * np.exp(-k / 0.08) + 48; thump = np.sin(2 * np.pi * np.cumsum(fth) / SR) * env(d, 0.002, 0.14)
add(thump, 3.55, 0.55)
d = 2.4; k = np.arange(int(d * SR)) / SR                          # confirm chime
ch = sum(np.sin(2 * np.pi * fr * k) * g * np.exp(-k / dec) for fr, g, dec in [(880, .6, .9), (1318.5, .45, .7), (1760, .2, .4), (2637, .08, .25)]) * env(d, 0.003)
add(ch, 4.95, 0.22, -0.1); add(ch, 4.97, 0.18, 0.1)
add(tick(2000), 8.35, 0.22)                                       # Done
d = 2.2; k = np.arange(int(d * SR)) / SR                          # end card: a low soft swell
sw = sum(np.sin(2 * np.pi * fr * k) * g for fr, g in [(220, .5), (277.2, .35), (329.6, .3), (440, .15)]) * np.sin(np.pi * np.clip(k / d, 0, 1)) ** 2
add(sw, 8.7, 0.08)
x = np.stack([L, R], 1); x /= np.abs(x).max() / 0.7
with wave.open('pay/sound.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
