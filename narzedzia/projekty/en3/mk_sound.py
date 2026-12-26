# skleja sound.py: instrumenty i miks z en1 + muzyka.py + efekty.py
s=open('../en1/sound.py').read()
a=s[:s.index("# melodie: (nuta")];f=s[s.index("# ===== EFEKTY"):s.index("def sfx():")];m=s[s.index("# ===== MIKS"):s.index("DAY=(120")];z=s[s.index("y=AMB+v+m_"):]
a=a.replace("scratchpad/en1/","scratchpad/en3/").replace("T=json.load(open('times.json'))","T=wczytaj()").replace("N=int(T['dur']*sr)","N=int(round(T['dur']*30)/30*sr)")
h='''def wczytaj():
    import json
    J=json.load(open('times.json'));return dict(dur=J['dur'],seg={l['id']:[l['a'],l['e']] for l in J['L']},words=[[w[0],w[1],e,l['id']] for l in J['L'] for w,e in zip(l['w'],l['we'])])
'''
a=a.replace("import numpy as np",h+"import numpy as np",1)
m=m.replace("MD=float(sys.argv[1]) if len(sys.argv)>1 else .67","MD=.67");m=m.replace('m_*=.235;f_*=.42','m_*=.31;f_*=.42');z=z.replace('1-.42*sc','1-.62*sc').replace("y=lim(y,.86);sv('mix.wav',y)","sv('mix0.wav',y*.8)");open('sound.py','w').write(a+open('muzyka.py').read()+f+open('efekty.py').read()+"MODE=sys.argv[1] if len(sys.argv)>1 else ''\nif MODE=='m': music();np.save(S+'M.npy',M.astype(np.float32));sys.exit()\nif MODE=='f': sfx();np.save(S+'F.npy',F.astype(np.float32));sys.exit()\nM=np.load(S+'M.npy').astype(float);F=np.load(S+'F.npy').astype(float)\n"+m+open('tlo.py').read()+z)

