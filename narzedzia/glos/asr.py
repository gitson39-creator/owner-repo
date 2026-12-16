# asr.py audio script.txt out.json [fmt=timing|king]  -> script words with ASR times (difflib alignment, gaps interpolated)
import sys, json, re, difflib
from faster_whisper import WhisperModel
import numpy as np, subprocess
au, sf, out = sys.argv[1:4]; fmt = sys.argv[4] if len(sys.argv) > 4 else 'timing'
m = WhisperModel('small.en', device='cpu', compute_type='int8')
pcm = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',au,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout, np.float32)
segs, info = m.transcribe(pcm, word_timestamps=True, language='en', beam_size=5)
A = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
S = open(sf).read().split()
n = lambda x: re.sub(r"[^a-z0-9]", '', x.lower())
sm = difflib.SequenceMatcher(None, [n(x) for x in S], [n(a[0]) for a in A], autojunk=False)
T = [None] * len(S); hit = 0
for a, b, k in sm.get_matching_blocks():
    for j in range(k): T[a + j] = (A[b + j][1], A[b + j][2]); hit += 1
end = A[-1][2] if A else 0
for i in range(len(S)):   # interpolate unmatched
    if T[i] is None:
        p = next((T[j][1] for j in range(i - 1, -1, -1) if T[j]), 0.0); q = next((T[j][0] for j in range(i + 1, len(S)) if T[j]), end)
        T[i] = (p + 0.02, max(p + 0.05, q - 0.02))
asr = ' '.join(a[0] for a in A)
print(f'match {hit}/{len(S)} = {hit/len(S):.3f}  asr_words {len(A)}  end {end:.2f}', file=sys.stderr)
if fmt == 'king': json.dump([[w, round(t0, 3), round(t1, 3)] for w, (t0, t1) in zip(S, T)], open(out, 'w'))
else: json.dump({'words': [{'w': w, 't0': round(t0, 3), 't1': round(t1, 3)} for w, (t0, t1) in zip(S, T)], 'end': round(end + 0.3, 3)}, open(out, 'w'), indent=0)
open(out + '.asr.txt', 'w').write(asr)
