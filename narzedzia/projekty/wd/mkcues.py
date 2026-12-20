# plan.txt (name|first words) + work/timing.json -> work/cues.json (start word index per shot), checks order
import json, os, re
R = os.path.dirname(os.path.abspath(__file__))
WD = json.load(open(os.path.join(R, 'work/timing.json')))['words']
nw = [re.sub(r"[^a-z0-9]", '', w['w'].lower()) for w in WD]
cues = []; names = []; pos = 0
for ln in open(os.path.join(R, 'plan.txt')):
    if not ln.strip(): continue
    nm, ph = ln.strip().split('|'); ph = ph.split()
    for i in range(pos, len(nw)):
        if nw[i:i + len(ph)] == ph: break
    else: raise SystemExit('cue not found: %s %s' % (nm, ph))
    cues.append(i); names.append(nm); pos = i + 1
cues[0] = 0
json.dump(cues, open(os.path.join(R, 'work/cues.json'), 'w'))
for k, (n, c) in enumerate(zip(names, cues)):
    t = WD[c]['t0']; t1 = WD[cues[k + 1]]['t0'] if k + 1 < len(cues) else None
    print('%2d %-13s %5.2f %s' % (k + 1, n, (t1 or 0) - t, ' '.join(w['w'] for w in WD[c:(cues[k + 1] if k + 1 < len(cues) else len(WD))])))
