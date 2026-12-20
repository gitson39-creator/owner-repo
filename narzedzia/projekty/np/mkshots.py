# plan.txt + work/cues.json + timing -> work/_shots.json (same timing rule as g_run.py: cut 0.04 s before the cue word)
import json, os
R = os.path.dirname(os.path.abspath(__file__)); TM = json.load(open(os.path.join(R, 'work/timing.json'))); WD = TM['words']; END = TM['end']
C = json.load(open(os.path.join(R, 'work/cues.json'))); names = [l.split('|')[0] for l in open(os.path.join(R, 'plan.txt')) if l.strip()]
T = [0.0] + [max(0, WD[c]['t0'] - 0.04) for c in C[1:]]
S = [{'i': i + 1, 'name': n, 't': T[i], 'end': T[i + 1] if i + 1 < len(T) else END, 'ui': n.startswith('ui_')} for i, n in enumerate(names)]
for s in S: s['dur'] = s['end'] - s['t']
json.dump(S, open(os.path.join(R, 'work/_shots.json'), 'w')); print(len(S), 'shots')
