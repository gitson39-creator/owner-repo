# trims each line, applies per-speaker FX, lays them on a timeline with dramatic gaps -> vo.wav, lines.json
import json, subprocess, glob, numpy as np, wave
SR = 44100
S = json.load(open('script.json'))
GAP = [1.2, 1.4, 0.6, 1.8, 0.6, 0.55, 1.8, 0.65, 0.65, 2.0]   # after line i
LEAD, TAIL = 0.3, 2.9
FX = {'N': 'acompressor=threshold=-18dB:ratio=2.5:attack=5:release=80',
      'J': 'aecho=0.8:0.6:60|120:0.18|0.10,acompressor=threshold=-18dB:ratio=2.5',
      'S': 'asetrate=44100*0.92,aresample=44100,atempo=1.0869,aecho=0.8:0.7:45|95:0.25|0.14,acompressor=threshold=-18dB:ratio=3'}
def load(f, fx):
    d = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,' + fx,
                        '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(d, np.float32).copy()
clips = [load(f, FX[S[i][0]]) for i, f in enumerate(sorted(glob.glob('vo/l*.mp3')))]
t = LEAD; L = []
for i, c in enumerate(clips):
    L.append({'i': i, 'who': S[i][0], 'text': S[i][1], 't0': round(t, 3), 't1': round(t + len(c) / SR, 3)})
    t += len(c) / SR + (GAP[i] if i < len(GAP) else 0)
tot = L[-1]['t1'] + TAIL; out = np.zeros(int(tot * SR), np.float32)
for l, c in zip(L, clips):
    rms = np.sqrt(np.mean(c ** 2)) + 1e-9; c = c * (0.1 / rms)       # equal loudness between speakers
    a = int(l['t0'] * SR); out[a:a + len(c)] += c
out = out / max(1e-9, np.abs(out).max()) * 0.89
w = wave.open('vo.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype('<i2').tobytes()); w.close()
json.dump({'lines': L, 'end': round(tot, 3)}, open('lines.json', 'w'), indent=1)
print('vo.wav', round(tot, 2), 's'); [print(l['i'], l['who'], l['t0'], l['t1']) for l in L]
