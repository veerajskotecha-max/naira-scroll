# An original percussion bed made for Naira (no samples, no songs): kick, clap, hats and a sub pulse synthesised
# with numpy, with an accent on every cut and a short riser into the end card.
# Usage: python3 -I beat.py out.wav <seconds> <bpm> <end_card_at> [cut times ...]
import sys, wave
import numpy as np

out, dur, bpm, endc = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
cuts = [float(x) for x in sys.argv[5:]]
SR = 48000
n = int(dur * SR)
t = np.arange(n) / SR
mix = np.zeros(n)
rng = np.random.default_rng(7)


def add(sig, at, gain=1.0):
    i = int(at * SR)
    if i >= n or i < 0:
        return
    m = min(len(sig), n - i)
    mix[i:i + m] += sig[:m] * gain


def kick(length=0.32):
    x = np.arange(int(length * SR)) / SR
    f = 46 + 95 * np.exp(-x * 38)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-x * 11) + 0.25 * np.sin(2 * np.pi * 1800 * x) * np.exp(-x * 240)


def noise(length):
    return rng.standard_normal(int(length * SR))


def hp(sig, k=0.92):  # one-pole high-pass
    y = np.zeros_like(sig); prev_x = 0.0; prev_y = 0.0
    for i, v in enumerate(sig):
        prev_y = k * (prev_y + v - prev_x); prev_x = v; y[i] = prev_y
    return y


def clap(length=0.2):
    x = np.arange(int(length * SR)) / SR
    env = sum(np.exp(-np.maximum(x - d, 0) * 60) * (x >= d) for d in (0.0, 0.011, 0.023)) / 3
    return hp(noise(length), 0.86) * env


def hat(length=0.05):
    x = np.arange(int(length * SR)) / SR
    return hp(hp(noise(length), 0.6), 0.6) * np.exp(-x * 120)


def sub(freq, length):
    x = np.arange(int(length * SR)) / SR
    return np.sin(2 * np.pi * freq * x) * np.minimum(1, x * 60) * np.exp(-x * 5)


def rim(length=0.06):
    x = np.arange(int(length * SR)) / SR
    return (np.sin(2 * np.pi * 1700 * x) + 0.5 * np.sin(2 * np.pi * 2600 * x)) * np.exp(-x * 90)


beat = 60.0 / bpm
K, C, H, R = kick(), clap(), hat(), rim()
b = 0
while b * beat < dur:
    at = b * beat
    pos = b % 4
    if at < endc - 0.01:
        if pos in (0, 2):
            add(K, at, 0.95)
        if pos in (1, 3):
            add(C, at, 0.5)
        add(H, at, 0.16); add(H, at + beat / 2, 0.22)
        if pos == 3:
            add(H, at + beat * 0.75, 0.14)
        if pos == 0:
            add(sub(55, beat * 1.6), at, 0.42)
        if pos == 2:
            add(sub(65.4, beat * 0.9), at + beat / 2, 0.3)
    else:  # end card: half-time, lighter
        if pos == 0:
            add(K, at, 0.8); add(sub(55, beat * 3), at, 0.4)
        if pos == 2:
            add(C, at, 0.32)
        add(H, at + beat / 2, 0.12)
    b += 1
for c in cuts:  # an accent on each picture cut
    add(R, c, 0.35)
# riser into the end card
rl = min(0.9, endc)
x = np.arange(int(rl * SR)) / SR
ris = hp(noise(rl), 0.7) * (x / rl) ** 2.2 * 0.35
add(ris, endc - rl)
add(kick(0.5), endc, 1.1)

mix = np.tanh(mix * 1.15)
fade = np.minimum(1, (dur - t) / 0.6)
mix *= np.clip(fade, 0, 1)
mix = mix / max(1e-6, np.abs(mix).max()) * 0.82
st = np.stack([mix, mix], 1)
w = wave.open(out, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st * 32767).astype(np.int16).tobytes()); w.close()
print(out, dur, "s", bpm, "bpm")
