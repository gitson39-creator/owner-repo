# KING-style storytelling bed (analysis: A major I-IV-V, ~117.5 BPM, held string/pad chords 300-900 Hz,
# plucked marimba/pizzicato melody up to ~2.5 kHz, soft bass <150 Hz carrying ~half the energy, no drums).
# usage: python3 music.py out.wav duration [tension_from_s] [seed]
#   after tension_from the progression turns minor (F#m-D-Bm-C#) with a low pulse on every beat.
import sys, wave, numpy as np
OUT = sys.argv[1]; DUR = float(sys.argv[2]); TEN = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9; SEED = int(sys.argv[4]) if len(sys.argv) > 4 else 1
SR = 44100; BPM = 117.5; BEAT = 60.0 / BPM; BAR = 4 * BEAT
rng = np.random.default_rng(SEED); N = int(SR * (DUR + 2)); L = np.zeros(N); R = np.zeros(N)
def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)
def put(sig, t0, pan=0.0):
    i = int(t0 * SR)
    if i >= N: return
    n = min(len(sig), N - i); L[i:i + n] += sig[:n] * (1 - pan) ** 0.5; R[i:i + n] += sig[:n] * (1 + pan) ** 0.5
def pad(freqs, dur, amp=0.05):
    t = np.arange(int(SR * dur)) / SR; env = np.minimum(1, t / 0.35) * np.minimum(1, (dur - t) / 0.4).clip(0, 1)
    s = np.zeros_like(t)
    for f in freqs:
        for det in (-0.12, 0.0, 0.13):   # slightly detuned saw-ish strings, softened by few harmonics
            ff = f * 2 ** (det / 12); ph = rng.uniform(0, 6.28)
            s += np.sin(2 * np.pi * ff * t + ph) + 0.35 * np.sin(4 * np.pi * ff * t + ph) + 0.12 * np.sin(6 * np.pi * ff * t + ph)
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t)
    return amp * env * s * vib / (3 * len(freqs))
def marimba(f, amp=0.22):
    t = np.arange(int(SR * 0.7)) / SR; env = np.minimum(1, t / 0.002) * np.exp(-t / 0.16)
    return amp * env * (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t / 0.03))
def pizz(f, amp=0.12):
    t = np.arange(int(SR * 0.4)) / SR; env = np.minimum(1, t / 0.003) * np.exp(-t / 0.09)
    return amp * env * (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.2 * np.sin(6 * np.pi * f * t))
def bass(f, dur, amp=0.28):
    t = np.arange(int(SR * dur)) / SR; env = np.minimum(1, t / 0.02) * np.exp(-t / (dur * 0.9))
    return amp * env * (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t))
def pulse(amp=0.25):
    t = np.arange(int(SR * 0.22)) / SR; f = 55 + 30 * np.exp(-t / 0.03); return amp * np.exp(-t / 0.07) * np.sin(2 * np.pi * np.cumsum(f) / SR)
MAJ = [(57, [64, 69, 73]), (62, [66, 69, 74]), (64, [68, 71, 76]), (57, [64, 69, 73])]      # A  D  E  A   (root, chord)
MIN = [(54, [61, 66, 69]), (50, [62, 66, 69]), (59, [62, 66, 71]), (61, [65, 68, 73])]      # F#m D Bm C#
SCALE_MAJ = [69, 71, 73, 74, 76, 78, 80, 81]; SCALE_MIN = [66, 68, 69, 71, 73, 74, 76, 78]
t = 0.0; bar = 0
while t < DUR + BAR:
    ten = t >= TEN; prog = MIN if ten else MAJ; root, ch = prog[bar % 4]; sc = SCALE_MIN if ten else SCALE_MAJ
    put(pad([mtof(m) for m in ch], BAR + 0.3, 0.10), t, 0.0)
    for b in range(4):
        put(bass(mtof(root - 12), BEAT * (2 if b % 2 == 0 else 1) * 0.95, 0.17 if b in (0, 2) else 0.0), t + b * BEAT)
        if ten: put(pulse(0.22), t + b * BEAT)
    # melody: 8th-note marimba phrase built on chord tones, rests on beat 4 of every 2nd bar
    for e in range(8):
        if bar % 2 == 1 and e >= 6: continue
        if rng.random() < 0.18: continue
        m = (ch[e % 3] + 12) if e % 4 == 0 else sc[(e * 3 + bar * 2 + rng.integers(0, 3)) % len(sc)] + 12
        put(marimba(mtof(m), 0.10 + 0.04 * (e % 4 == 0)), t + e * BEAT / 2, 0.25 if e % 2 else -0.2)
    for b in (1, 3):
        put(pizz(mtof(ch[(bar + b) % 3])), t + b * BEAT + BEAT / 2, -0.3)
    t += BAR; bar += 1
x = np.stack([L, R], 1)[:int(SR * DUR)]
fade = int(SR * 1.5); x[-fade:] *= np.linspace(1, 0, fade)[:, None]; x[:int(SR * 0.05)] *= np.linspace(0, 1, int(SR * 0.05))[:, None]
x = x / (np.abs(x).max() + 1e-9) * 0.7
w = wave.open(OUT, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes()); w.close()
print('music', OUT, DUR)
