"""Small original music bed (synthesised here, so there are no rights to clear).
bed(duration, seed) returns mono float samples: soft plucked arpeggio over a warm pad, loopable."""
import numpy as np
SR = 44100
PROGS = [[(48, 52, 55, 59), (45, 48, 52, 55), (41, 45, 48, 52), (43, 47, 50, 53)],
         [(50, 53, 57, 60), (43, 47, 50, 53), (48, 52, 55, 59), (45, 48, 52, 55)],
         [(45, 48, 52, 57), (41, 45, 48, 53), (48, 52, 55, 60), (43, 47, 50, 55)]]

def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)

def bed(duration, seed=0, bpm=96):
    n = int(SR * duration)
    out = np.zeros(n + SR * 2)
    step = 60 / bpm / 2
    prog = PROGS[seed % len(PROGS)]
    order = [[0, 2, 1, 3, 2, 3, 1, 2], [0, 1, 2, 3, 2, 1, 3, 2], [3, 1, 2, 0, 2, 1, 3, 1]][seed % 3]
    k = 0
    while k * step < duration:
        chord = prog[(k // 8) % len(prog)]
        t = np.arange(int(SR * 0.9)) / SR
        f = hz(chord[order[k % 8]] + 12)
        note = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t)) * np.exp(-t / 0.22) * np.minimum(1, t / 0.004)
        i = int(SR * k * step)
        out[i:i + len(note)] += 0.16 * note[:len(out) - i]
        if k % 8 == 0:
            tp = np.arange(int(SR * step * 8.5)) / SR
            env = np.minimum(1, tp / 0.25) * np.minimum(1, (tp[-1] - tp) / 0.4)
            pad = sum(np.sin(2 * np.pi * hz(m) * tp) for m in chord) / 4 * env
            out[i:i + len(pad)] += 0.13 * pad[:len(out) - i]
        k += 1
    out = out[:n]
    fade = np.minimum(1, np.minimum(np.arange(n) / (SR * 0.08), (n - np.arange(n)) / (SR * 0.35)))
    return out * fade
