"""Original background music, generated from scratch for each Reel (no samples, no copyrighted audio).

  python -m newsbot.music out.wav SECONDS [SEED] [MOOD]

MOOD: "drive" (synthwave beat, default), "tense" (darker, for breaking news and rumors), "chill" (softer).
The same seed gives the same track; a different seed gives a different key, progression and pattern.
"""
import sys
import wave

import numpy as np
from scipy.signal import butter, lfilter

SR = 44100
PROGRESSIONS = {
    "drive": [[0, 3, 7], [-4, 0, 3], [-9, -5, -2], [-2, 2, 5]],      # i - VI - III - VII
    "tense": [[0, 3, 7], [-2, 1, 5], [-4, 0, 3], [-5, -1, 2]],       # i - VII - VI - V
    "chill": [[0, 4, 7, 11], [-3, 0, 4, 7], [5, 9, 12, 16], [2, 5, 9, 12]],
}


def hz(semi, base):
    return base * 2 ** (semi / 12)


def lp(x, cut, order=2):
    b, a = butter(order, min(cut, SR / 2 - 100) / (SR / 2), "low")
    return lfilter(b, a, x)


def hp(x, cut):
    b, a = butter(2, cut / (SR / 2), "high")
    return lfilter(b, a, x)


def saw(f, n, detune=0.0):
    t = np.arange(n) / SR
    return 2 * ((t * f * (1 + detune)) % 1) - 1


def env(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na:
        e[:na] = np.linspace(0, 1, na)
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def make(seconds, seed=1, mood="drive"):
    rng = np.random.default_rng(seed)
    bpm = {"drive": 104, "tense": 96, "chill": 86}[mood] + int(rng.integers(-4, 5))
    beat = 60 / bpm
    base = 110 * 2 ** (int(rng.integers(-3, 4)) / 12)   # key around A
    prog = PROGRESSIONS[mood][:]
    shift = int(rng.integers(0, len(prog)))
    prog = prog[shift:] + prog[:shift]
    n = int(seconds * SR)
    L = np.zeros(n)
    R = np.zeros(n)
    bar = 4 * beat
    kick_env = np.zeros(n)

    def add(sig, start, gain, pan=0.0):
        s = int(start * SR)
        if s >= n:
            return
        sig = sig[: n - s] * gain
        L[s:s + len(sig)] += sig * (1 - max(0, pan))
        R[s:s + len(sig)] += sig * (1 + min(0, pan))

    t0 = 0.0
    bar_i = 0
    while t0 < seconds:
        chord = prog[bar_i % len(prog)]
        nb = int(bar * SR)
        # pad: detuned saws, filtered, slow attack
        pad = sum(saw(hz(c + 12, base), nb, d) for c in chord for d in (-0.004, 0.004))
        pad = lp(pad / (2 * len(chord)), 1400 if mood != "tense" else 900) * env(nb, 0.25, 0.3)
        add(pad, t0, 0.20, -0.2)
        add(pad, t0, 0.20, 0.2)
        # bass: root on eighth notes (chill: quarter notes)
        step = beat / 2 if mood != "chill" else beat
        for k in range(int(round(bar / step))):
            ln = int(step * 0.9 * SR)
            b = lp(saw(hz(chord[0] - 12, base), ln), 380) * env(ln, 0.005, 0.06)
            add(b, t0 + k * step, 0.42)
        # arpeggio pluck: sixteenth notes over chord tones
        if mood != "tense" or bar_i % 2:
            pattern = rng.permutation([0, 1, 2, 1, 0, 2, 1, 2])
            for k in range(16):
                ln = int(beat / 4 * SR)
                tone = chord[pattern[k % len(pattern)] % len(chord)] + 24
                t = np.arange(ln) / SR
                pl = (np.sin(2 * np.pi * hz(tone, base) * t) + 0.3 * np.sin(4 * np.pi * hz(tone, base) * t)) * np.exp(-t * 18)
                add(pl, t0 + k * beat / 4, 0.10 if mood == "chill" else 0.13, 0.35 if k % 2 else -0.35)
        # drums
        for k in range(4):
            bt = t0 + k * beat
            ln = int(0.35 * SR)
            t = np.arange(ln) / SR
            kick = np.sin(2 * np.pi * (45 * t + 90 * (1 - np.exp(-t * 30)) / 30)) * np.exp(-t * 9)
            if mood != "chill" or k in (0, 2):
                add(kick, bt, 0.85)
                s = int(bt * SR)
                kick_env[s:s + int(0.25 * SR)] = np.maximum(kick_env[s:s + int(0.25 * SR)], np.linspace(1, 0, min(int(0.25 * SR), n - s)) if s < n else 0)
            if k in (1, 3):
                sn_len = int(0.22 * SR)
                ts = np.arange(sn_len) / SR
                sn = hp(rng.standard_normal(sn_len), 1500) * np.exp(-ts * 22) * 0.6 + np.sin(2 * np.pi * 190 * ts) * np.exp(-ts * 30) * 0.5
                add(lp(sn, 9000), bt, 0.22 if mood != "chill" else 0.14)
            for h in (0, 0.5):
                hl = int(0.05 * SR)
                hat = hp(rng.standard_normal(hl), 7000) * np.exp(-np.arange(hl) / SR * 80)
                add(lp(hat, 12000), bt + h * beat, 0.06 if h else 0.035, 0.25)
        t0 += bar
        bar_i += 1
    # duck everything except the kick a little on each kick (pumping feel)
    duck = 1 - 0.35 * kick_env
    L *= duck
    R *= duck
    mix = np.stack([L, R], 1)
    mix = np.tanh(mix * 1.2)                       # soft clip
    fade = np.ones(n)
    fi, fo = int(0.4 * SR), int(1.2 * SR)
    fade[:fi] = np.linspace(0, 1, fi)
    fade[-fo:] = np.linspace(1, 0, fo)
    mix *= fade[:, None]
    mix *= 0.89 / max(1e-9, np.abs(mix).max())      # peak about -1 dB
    return mix


def write_wav(path, mix):
    data = (np.clip(mix, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())


def main():
    out, seconds = sys.argv[1], float(sys.argv[2])
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    mood = sys.argv[4] if len(sys.argv) > 4 else "drive"
    write_wav(out, make(seconds, seed, mood))
    print(out)


if __name__ == "__main__":
    main()
