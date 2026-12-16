# placeholder word timings (KING pace) until the real voice exists -> words.json [[w, t0, t1], ...]
import json, os
D = os.path.dirname(os.path.abspath(__file__))
ws = open(os.path.join(D, 'script.txt')).read().split(); t = 0.25; out = []
for w in ws:
    n = sum(c.isalnum() for c in w); d = 0.10 + 0.034 * n
    out.append([w, round(t, 3), round(t + d, 3)]); t += d + 0.03
    if w[-1] in '.!?': t += 0.32
    elif w[-1] in ',;:': t += 0.12
json.dump(out, open(os.path.join(D, 'words.json'), 'w')); print(len(out), round(t, 2), 'wpm', round(len(out) / t * 60))
