# sfx_plan.json (anchored to words, n-th occurrence via "n") + words.json -> sfx.json [{id, t, db, len, fade}]
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(D, 'words.json'))); norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
out = []
for e in json.load(open(os.path.join(D, 'sfx_plan.json'))):
    hits = [w for w in W if norm(w[0]) == norm(e['word'])]; n = e.get('n', 1)
    if len(hits) < n: raise SystemExit('word not found: %s' % e['word'])
    f = {k: v for k, v in e.items() if k not in ('word', 'n', 'dt')}; f['t'] = round(hits[n - 1][1] + e.get('dt', 0.0), 3); out.append(f)
json.dump(out, open(os.path.join(D, 'sfx.json'), 'w'), indent=0); print(len(out), 'sfx')
