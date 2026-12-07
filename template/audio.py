"""Original sound for the e-souk motion videos, synthesised in code (no samples, no licence needed).

- Music bed: warm Afro-pop groove at 104 BPM (kick, clap, shaker, log-drum bass, marimba chords and a short motif).
- Sound effects synced to the animation: a soft whoosh when each element enters, a pop when the lime pills appear.

make_track(duration_s, entries_s, pops_s, path) writes a 44.1 kHz stereo WAV.
"""
import wave
import numpy as np

SR = 44100
BPM = 104
BEAT = 60 / BPM
RNG = np.random.default_rng(7)

# A minor -> F -> C -> G  (i - VI - III - VII), one chord per bar
CHORDS = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
BASS = [45, 41, 48, 43]
MOTIF = [(0, 76), (0.75, 74), (1.5, 72), (2.5, 69), (3.0, 72)]  # (beat in bar, midi)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def env(n, a=0.004, d=0.25):
    t = np.arange(n) / SR
    e = np.exp(-t / d)
    na = max(1, int(a * SR))
    e[:na] *= np.linspace(0, 1, na)
    return e


def add(buf, start_s, sig, gain=1.0):
    i = int(start_s * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[: j - i] * gain


def kick():
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = 50 + 90 * np.exp(-t / 0.035)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.12)


def clap():
    n = int(0.22 * SR)
    s = RNG.standard_normal(n) * env(n, 0.001, 0.05)
    return np.convolve(s, np.ones(8) / 8, mode="same") * 0.8


def shaker():
    n = int(0.06 * SR)
    s = RNG.standard_normal(n)
    s = s - np.convolve(s, np.ones(4) / 4, mode="same")  # crude high-pass
    return s * env(n, 0.002, 0.018)


def logdrum(m):
    n = int(0.5 * SR); t = np.arange(n) / SR
    f = hz(m) * (1 + 0.5 * np.exp(-t / 0.02))
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) + 0.25 * np.sin(2 * ph)) * env(n, 0.003, 0.18)


def marimba(m, dur=0.45):
    n = int(dur * SR); t = np.arange(n) / SR
    f = hz(m)
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t / 0.03)
    return s * env(n, 0.002, 0.16)


def whoosh(dur=0.42):
    n = int(dur * SR)
    s = RNG.standard_normal(n)
    out = np.zeros(n); y = 0.0
    a = np.linspace(0.01, 0.12, n)  # one-pole low-pass opening up
    for i in range(n):
        y += a[i] * (s[i] - y); out[i] = y
    shape = np.sin(np.linspace(0, np.pi, n)) ** 2
    return out * shape * 1.6


def pop():
    n = int(0.12 * SR); t = np.arange(n) / SR
    f = 900 * np.exp(-t / 0.03) + 500
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.035)


def music(duration):
    n = int(duration * SR)
    L = np.zeros(n); R = np.zeros(n)
    bars = int(np.ceil(duration / (4 * BEAT))) + 1
    K, C, SH = kick(), clap(), shaker()
    for b in range(bars):
        t0 = b * 4 * BEAT
        ch, bs = CHORDS[b % 4], BASS[b % 4]
        for beat in (0, 2.5, 2.0 if b % 2 else 3.5):
            for buf in (L, R): add(buf, t0 + beat * BEAT, K, 0.9)
        for beat in (1, 3):
            add(L, t0 + beat * BEAT, C, 0.35); add(R, t0 + beat * BEAT + 0.004, C, 0.35)
        for s16 in range(16):
            g = 0.16 if s16 % 4 == 2 else 0.08
            add(L if s16 % 2 else R, t0 + s16 * BEAT / 4, SH, g)
        for beat in (0, 1.5, 3):
            sig = logdrum(bs + (12 if beat == 1.5 else 0))
            for buf in (L, R): add(buf, t0 + beat * BEAT, sig, 0.55)
        for beat in (0.5, 1.75, 2.5, 3.75):
            for k, m in enumerate(ch):
                sig = marimba(m + 12)
                add(L if k % 2 else R, t0 + beat * BEAT + 0.006 * k, sig, 0.13)
                add(R if k % 2 else L, t0 + beat * BEAT + 0.006 * k, sig, 0.06)
        if b % 2 == 1:
            for beat, m in MOTIF:
                sig = marimba(m, 0.5)
                add(L, t0 + beat * BEAT, sig, 0.17); add(R, t0 + beat * BEAT, sig, 0.17)
    return L, R


def make_track(duration, entries, pops, path):
    L, R = music(duration)
    W, P = whoosh(), pop()
    kept, last = [], -9.0
    for t in sorted(entries):  # one whoosh at most every 0.35 s
        if t - last >= 0.35:
            kept.append(t); last = t
    for k, t in enumerate(kept):
        pan = 0.35 + 0.3 * (k % 2)
        add(L, max(0, t - 0.08), W, 0.16 * (1 - pan) * 2)
        add(R, max(0, t - 0.08), W, 0.16 * pan * 2)
    for t in pops:
        for buf in (L, R): add(buf, t, P, 0.28)
    # fades in / out and level
    n = len(L); fi = int(0.25 * SR); fo = int(0.9 * SR)
    ramp = np.ones(n); ramp[:fi] = np.linspace(0, 1, fi); ramp[-fo:] = np.linspace(1, 0, fo)
    st = np.stack([L * ramp, R * ramp], axis=1)
    st = np.tanh(st * 1.2)  # gentle glue
    st = st / (np.max(np.abs(st)) + 1e-9) * 0.84
    data = (st * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(data.tobytes())
