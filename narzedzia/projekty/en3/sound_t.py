def wczytaj():
    import json
    J=json.load(open('times.json'));return dict(dur=J['dur'],seg={l['id']:[l['a'],l['e']] for l in J['L']},words=[[w[0],w[1],e,l['id']] for l in J['L'] for w,e in zip(l['w'],l['we'])])
