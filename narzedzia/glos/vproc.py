# pause trim + atempo (+optional EQ), no pitch change. usage: vproc.py in out MAXP SHORT_TO ATEMPO [eq]
#   pauses longer than MAXP s become SHORT_TO s; ATEMPO 'auto:WPM:WORDS' picks the tempo for a target words/min
import sys, numpy as np, subprocess
src, dst, MAXP, SHORT, AT = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]; EQ = len(sys.argv) > 6 and sys.argv[6] == 'eq'
SR = 44100
a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
win = int(0.01 * SR); n = len(a) // win; env = np.abs(a[:n * win]).reshape(n, win).max(1); q = env < 0.012
out = []; prev = 0; i = 0
while i < n:
    if q[i]:
        j = i
        while j < n and q[j]: j += 1
        if (j - i) * 0.01 > MAXP:
            keep = SHORT if 0 < i and j < n else 0.03
            c0 = i * win + int(keep / 2 * SR); c1 = j * win - int(keep / 2 * SR)
            seg = a[prev:c0].copy(); f = int(0.004 * SR)
            if len(seg) > 2 * f: seg[-f:] *= np.linspace(1, 0, f)
            out.append(seg); prev = c1
        i = j
    else: i += 1
out.append(a[prev:]); b = np.concatenate(out); d0 = len(b) / SR
if AT.startswith('auto'):
    _, wpm, nw = AT.split(':'); at = d0 / (float(nw) / float(wpm) * 60)
else: at = float(AT)
af = f'atempo={at:.4f}' + (',highpass=f=70,equalizer=f=3000:t=q:w=1:g=1.5,equalizer=f=200:t=q:w=1:g=1.5' if EQ else '')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', af, '-ar', '44100', dst], input=b.astype(np.float32).tobytes(), check=True)
print(f'{src}: trimmed {len(a)/SR:.2f}->{d0:.2f} s, atempo {at:.3f} -> {d0/at:.2f} s')
