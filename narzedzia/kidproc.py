# kid voice post-processing: shorten pauses smoothly (no hard cuts), +3 semitones, faster.
# usage: python3 kidproc.py in.mp3 out.wav [tempo] [semis]
import sys, subprocess, numpy as np
SR = 44100
inp, out = sys.argv[1], sys.argv[2]; TEMPO = float(sys.argv[3]) if len(sys.argv) > 3 else 1.3; SEMI = float(sys.argv[4]) if len(sys.argv) > 4 else 3
a = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',inp,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
hop = int(0.005 * SR); n = len(a) // hop
db = 20 * np.log10(np.sqrt((a[:n*hop].reshape(n, hop) ** 2).mean(1)) + 1e-9); sil = db < -40
runs = []; i = 0
while i < n:
    if sil[i]:
        j = i
        while j < n and sil[j]: j += 1
        runs.append((i * hop, j * hop)); i = j
    else: i += 1
XF = int(0.03 * SR)      # each pause becomes ~0.15 s (before speed-up), smooth crossfade
outp = []; pos = 0
for s, e in runs:
    KEEP = int((0.15 if e - s > 0.4 * SR else 0.075) * SR)   # sentence end ~0.3 s, comma ~0.15 s (before speed-up)
    if s == 0 or e >= len(a) - hop or e - s <= 2 * KEEP: continue
    outp.append(a[pos:s + KEEP - XF])
    x1 = a[s + KEEP - XF:s + KEEP]; x2 = a[e - KEEP:e - KEEP + XF]; r = np.linspace(0, 1, XF)
    outp.append(x1 * (1 - r) + x2 * r); pos = e - KEEP + XF
outp.append(a[pos:]); b = np.concatenate(outp)
nz = np.where(np.abs(b) > 10 ** (-45 / 20))[0]; b = b[max(0, nz[0] - int(0.03 * SR)):nz[-1] + int(0.1 * SR)]
r = 2 ** (SEMI / 12)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',
                'asetrate=%d,aresample=%d,atempo=%.4f' % (int(SR * r), SR, TEMPO / r), out], input=b.astype(np.float32).tobytes())
print('%.2f s -> %.2f s' % (len(a) / SR, len(b) / SR / TEMPO))
