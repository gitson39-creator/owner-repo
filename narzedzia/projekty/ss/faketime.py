# placeholder word timings (~280 wpm) until the real voice exists: python3 faketime.py -> work/timing.json
import json, os, re
R = os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(R, 'work'), exist_ok=True)
ws = open(os.path.join(R, 'script.txt')).read().split(); t = 0.05; out = []
for w in ws:
    n = len(re.sub(r'[^A-Za-z0-9]', '', w)); d = 0.08 + 0.022 * n
    out.append({'w': w, 't0': round(t, 3), 't1': round(t + d, 3)}); t += d + 0.02
    if w[-1] in '.!?': t += 0.12
    elif w[-1] == ',': t += 0.05
json.dump({'words': out, 'end': round(t + 0.4, 3)}, open(os.path.join(R, 'work/timing.json'), 'w'), indent=0)
print(len(out), 'words', round(t, 2), 's', round(len(out) / t * 60), 'wpm')
