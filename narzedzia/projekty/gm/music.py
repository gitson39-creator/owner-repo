# music for THE SKIP REMOTE, synthesised from the RAINBOW measurements (analysis s33/s34)
# U1: 92 BPM pluck arpeggios F#m/D/Bm/F# in octave 5, 16ths, tau 0.06 s, bell on quarters, no bass/drums
# U2 (hard switch at ~28%): 107.7 BPM Cm/Eb/Ab/Fm, kick on 1 & 3 (+ light "and" after 2), hat 8ths -18 dB, saw bass C2 8ths LP 400 Hz, pluck arps, quiet pad
import sys, numpy as np, wave
SR = 44100; DUR = float(sys.argv[2]); SW = float(sys.argv[3]); OUT = sys.argv[1]
N = int(SR * DUR); L = np.zeros(N); Rr = np.zeros(N)
def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)
def add(buf, t0, sig):
    i = int(t0 * SR)
    if i >= len(buf) or i < 0: return
    n = min(len(sig), len(buf) - i); buf[i:i + n] += sig[:n]
def pluck(f, dur=0.35, tau=0.06, amp=0.3):
    t = np.arange(int(SR * dur)) / SR; env = np.minimum(1, t / 0.003) * np.exp(-t / tau)
    return amp * env * (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t) + 0.15 * np.sin(6 * np.pi * f * t))
def bell(f, amp=0.08):
    t = np.arange(int(SR * 0.6)) / SR; env = np.minimum(1, t / 0.002) * np.exp(-t / 0.18)
    return amp * env * (np.sin(2 * np.pi * f * 4 * t) + 0.3 * np.sin(2 * np.pi * f * 5.4 * t))
def kick(amp=0.9):
    t = np.arange(int(SR * 0.16)) / SR; f = 40 + 15 * np.exp(-t / 0.03); ph = 2 * np.pi * np.cumsum(f) / SR
    return amp * np.sin(ph) * np.exp(-t / 0.07)
rng = np.random.default_rng(3)
def hat(amp=0.12):
    n = int(SR * 0.03); x = rng.standard_normal(n); x = np.diff(np.concatenate([[0], x]))   # crude HP
    x = np.diff(np.concatenate([[0], x])); return amp * x / np.max(np.abs(x)) * np.exp(-np.arange(n) / SR / 0.012)
def saw_bass(f, dur, amp=0.22):
    t = np.arange(int(SR * dur)) / SR; ph = (f * t) % 1.0; s = 2 * ph - 1
    a = np.exp(-2 * np.pi * 400 / SR); y = np.zeros_like(s); acc = 0.0
    for i in range(len(s)): acc = a * acc + (1 - a) * s[i]; y[i] = acc
    env = np.minimum(1, t / 0.005) * np.minimum(1, (dur - t) / 0.02); return amp * y * env
def pad(fs, dur, amp=0.035):
    t = np.arange(int(SR * dur)) / SR; env = np.minimum(1, t / 0.3) * np.minimum(1, (dur - t) / 0.3)
    return amp * env * sum(np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2.003 * f * t) for f in fs) / len(fs)
# ---- U1
b1 = 60 / 92.0; s16 = b1 / 4
CH1 = [[66, 69, 73, 78], [62, 66, 69, 74], [59, 62, 66, 71], [66, 70, 73, 78]]   # F#m D Bm F# (octave 4-5)
pat = [0, 1, 2, 3, 2, 1, 2, 3, 0, 2, 1, 3, 2, 3, 1, 2]
t = 0.0; bar = 0
while t < SW:
    ch = CH1[bar % 4]
    for k in range(16):
        tt = t + k * s16
        if tt >= SW: break
        n = ch[pat[k]] + (12 if k in (3, 7, 13) else 0); a = 0.28 if k % 4 == 0 else 0.2
        s = pluck(mtof(n), amp=a); add(L, tt, s * 0.9); add(Rr, tt, s * 1.0)
        if k % 4 == 0: b = bell(mtof(ch[0])); add(L, tt, b); add(Rr, tt, b * 0.8)
    t += 16 * s16; bar += 1
# ---- U2
b2 = 60 / 107.7; s8 = b2 / 2
CH2 = [[48, 60, 63, 67], [51, 63, 67, 70], [44, 60, 63, 68], [41, 60, 65, 68]]   # Cm Eb Ab Fm (bass root octave 2-3)
t = SW; bar = 0
pat2 = [1, 2, 3, 2, 1, 3, 2, 3]
while t < DUR:
    ch = CH2[bar % 4]
    for beat in range(4):
        tb = t + beat * b2
        if beat in (0, 2): add(L, tb, kick()); add(Rr, tb, kick())
        if beat == 1: add(L, tb + s8, kick(0.45)); add(Rr, tb + s8, kick(0.45))
    for e in range(8):
        te = t + e * s8; h = hat(); add(L, te, h * 0.8); add(Rr, te, h)
        bs = saw_bass(mtof(ch[0] - 12 if ch[0] > 45 else ch[0]), s8 * 0.9); add(L, te, bs); add(Rr, te, bs)
        n = ch[pat2[e]] + 12; s = pluck(mtof(n), amp=0.16, tau=0.07); add(L, te, s); add(Rr, te + 0.004, s)
    p = pad([mtof(x + 12) for x in ch[1:]], 4 * b2); add(L, t, p); add(Rr, t, p)
    t += 4 * b2; bar += 1
x = np.stack([L, Rr], 1); x = x / (np.max(np.abs(x)) + 1e-9) * 0.9
fade = int(SR * 0.6); x[-fade:] *= np.linspace(1, 0, fade)[:, None]
w = wave.open(OUT, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()
print('music ok', DUR, SW)
