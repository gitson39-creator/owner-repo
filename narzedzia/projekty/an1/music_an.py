# AN1 epic anime score (numpy synth): D minor strings + choir pad + taiko, major resolution with bells for the angels
# usage: python3 music_an.py out.wav   (section times follow lines.json)
import sys, json, wave, numpy as np
OUT = sys.argv[1]; LJ = json.load(open('lines.json')); LN = LJ['lines']; DUR = LJ['end'] + 0.4
SR = 44100; N = int(SR * (DUR + 3)); L = np.zeros(N); R = np.zeros(N); rng = np.random.default_rng(7)
def T(i, k=0): return LN[i]['t0'] if k == 0 else LN[i]['t1']
def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)
def put(sig, t0, pan=0.0, g=1.0):
    i = int(t0 * SR)
    if i >= N or i < 0: return
    n = min(len(sig), N - i); L[i:i + n] += g * sig[:n] * (1 - pan) ** 0.5; R[i:i + n] += g * sig[:n] * (1 + pan) ** 0.5
def strings(ms, dur, amp=0.08, att=0.6):
    t = np.arange(int(SR * dur)) / SR; env = np.minimum(1, t / att) * np.clip((dur - t) / 0.8, 0, 1); s = np.zeros_like(t)
    for m in ms:
        for det in (-0.1, 0.0, 0.11, 0.05):
            f = mtof(m) * 2 ** (det / 12); ph = rng.uniform(0, 6.28); vib = 0.003 * np.sin(2 * np.pi * (5 + det) * t)
            for h, a in ((1, 1), (2, 0.45), (3, 0.25), (4, 0.12), (5, 0.06)):
                s += a * np.sin(2 * np.pi * f * h * t * (1 + vib) + ph * h)
    return amp * env * s / (4 * len(ms))
def choir(ms, dur, amp=0.06):
    t = np.arange(int(SR * dur)) / SR; env = np.minimum(1, t / 1.0) * np.clip((dur - t) / 1.0, 0, 1); s = np.zeros_like(t)
    for m in ms:
        f0 = mtof(m)
        for det in (-0.08, 0.07):
            f = f0 * 2 ** (det / 12); ph = rng.uniform(0, 6.28); vib = 0.005 * np.sin(2 * np.pi * 5.5 * t + ph)
            for h in range(1, 12):     # "aah" formants ~700 Hz / 1200 Hz
                fh = f * h; w = np.exp(-((fh - 700) / 220) ** 2) + 0.5 * np.exp(-((fh - 1150) / 260) ** 2) + 0.15
                s += w / h ** 0.6 * np.sin(2 * np.pi * fh * t * (1 + vib) + ph * h)
    return amp * env * s / (2 * len(ms))
def taiko(amp=0.6, f0=62):
    t = np.arange(int(SR * 1.2)) / SR; f = f0 + 70 * np.exp(-t / 0.02)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.28)
    slap = rng.normal(0, 1, len(t)) * np.exp(-t / 0.012) * 0.35
    return amp * (body + slap)
def cymbal(amp=0.25, dur=3.0):
    t = np.arange(int(SR * dur)) / SR; n = rng.normal(0, 1, len(t)); n = np.diff(np.concatenate([[0], n]))
    return amp * n * np.minimum(1, t / 0.005) * np.exp(-t / 0.9)
def harp(m, amp=0.12):
    t = np.arange(int(SR * 1.6)) / SR; f = mtof(m)
    return amp * np.exp(-t / 0.5) * np.minimum(1, t / 0.002) * (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t) * np.exp(-t / 0.2))
def bell(m, amp=0.14):
    t = np.arange(int(SR * 3.5)) / SR; f = mtof(m); s = 0
    for r, a, d in ((1, 1, 1.4), (2.76, 0.5, 0.6), (5.4, 0.3, 0.3), (0.5, 0.35, 1.8)): s = s + a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / d)
    return amp * s * np.minimum(1, t / 0.002)
def lowdrone(dur, m=26, amp=0.12):
    t = np.arange(int(SR * dur)) / SR; env = np.minimum(1, t / 1.5) * np.clip((dur - t) / 1.0, 0, 1)
    return amp * env * (np.sin(2 * np.pi * mtof(m) * t) + 0.5 * np.sin(2 * np.pi * mtof(m + 12) * t + 1) + 0.2 * np.sin(2 * np.pi * mtof(m + 19) * t))
Dm = [50, 57, 62, 65]; Bb = [46, 58, 62, 65]; F = [41, 57, 60, 65]; C = [48, 55, 60, 64]; Gm = [43, 58, 62, 67]; A = [45, 57, 61, 64]; DM = [50, 57, 62, 66]; G = [43, 59, 62, 67]
def prog(t0, t1, chords, bar, amp=0.08, ch=0.0, perc=0, arp=False):
    t = t0; k = 0
    while t < t1 - 0.2:
        c = chords[k % len(chords)]; d = min(bar, t1 - t) + 0.6
        put(strings(c, d, amp), t, 0.0)
        put(strings([c[0] - 12], d, amp * 1.4), t, 0.0)
        if ch: put(choir([m + 12 for m in c[1:]], d, ch), t, 0.15)
        if perc:
            put(taiko(0.55 * perc), t, -0.1)
            if perc > 1: put(taiko(0.3 * perc, 75), t + bar / 2, 0.1); put(taiko(0.22 * perc, 80), t + bar * 0.75, 0.1)
        if arp:
            for j in range(8):
                put(harp(c[1 + j % 3] + 12 * (j // 3 % 2)), t + j * bar / 8, 0.3 * (1 if j % 2 else -1))
        t += bar; k += 1
# --- hook
put(lowdrone(4.6), 0.0); put(strings([62, 65, 69], 2.8, 0.05, 1.2), 0.0, -0.1)
put(taiko(0.9, 52), T(0) + 2.25); put(cymbal(0.12, 2.5), T(0) + 2.25); put(strings([50, 56, 62], 2.2, 0.07, 0.05), T(0) + 2.25)   # devil: tritone stab
# --- Mt 4:1-2 wilderness (gentle, harp)
prog(T(1) - 0.05, T(2) - 0.05, [Dm, Bb, F, C], 2.0, 0.06, arp=True)
# --- first temptation: tension
put(lowdrone(T(4) - T(2) + 0.5, 26, 0.10), T(2) - 0.05)
prog(T(2) - 0.05, T(3) - 0.2, [Dm, [50, 56, 62, 65]], 1.85, 0.07, perc=1)
prog(T(3) - 0.2, T(4) - 0.05, [Bb, F, Gm, A], 1.6, 0.07, ch=0.03)
put(taiko(0.8), T(4) - 0.05); put(cymbal(0.14), T(4) - 0.05)
# --- temple: choir builds
prog(T(4) - 0.05, T(6) - 0.2, [Dm, Bb, Gm, A], 2.4, 0.07, ch=0.04, perc=1)
prog(T(6) - 0.2, T(7) - 0.05, [F, C, Dm, A], 1.6, 0.075, ch=0.05, perc=1)
put(taiko(0.8), T(7) - 0.05); put(cymbal(0.16), T(7) - 0.05)
# --- mountain: epic
prog(T(7) - 0.05, T(9) - 0.08, [Dm, Bb, Gm, A], 1.6, 0.085, ch=0.06, perc=2)
# --- "Away from me, Satan!"
put(taiko(1.2, 48), T(9) - 0.08); put(taiko(0.9, 58), T(9) + 0.05); put(cymbal(0.3, 4), T(9) - 0.08)
prog(T(9) - 0.08, T(10) - 0.05, [Bb, C, Dm, A], 2.2, 0.09, ch=0.07, perc=1)
# --- angels: D major resolution with bells
prog(T(10) - 0.05, DUR + 1, [DM, G, DM], 2.6, 0.07, ch=0.07)
for j, m in enumerate([86, 81, 78, 74, 81, 86, 90]): put(bell(m), T(10) + 0.5 + j * 0.55, 0.3 * (1 if j % 2 else -1))
x = np.stack([L, R], 1)[:int(SR * DUR)]
# simple stereo reverb (comb-ish) for space
for d, g in ((0.031, 0.35), (0.047, 0.28), (0.071, 0.22), (0.113, 0.16)):
    k = int(d * SR); x[k:, 0] += g * x[:-k, 1]; x[k:, 1] += g * x[:-k, 0]
fade = int(SR * 2.0); x[-fade:] *= np.linspace(1, 0, fade)[:, None]
x = np.tanh(x / (np.abs(x).max() + 1e-9) * 1.3) * 0.75
w = wave.open(OUT, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes()); w.close()
print('music', OUT, DUR)
