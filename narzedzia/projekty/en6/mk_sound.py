# skleja sound.py: instrumenty i miks z en1, instrumenty i pomocnicze efekty z en3, muzyka6/efekty6/tlo6 dla en6
s=open('../en1/sound.py').read()
m3=open('../en3/muzyka.py').read();e3=open('../en3/efekty.py').read()
MZ=m3[m3.index('CH.update'):m3.index('def music():')]+open('muzyka6.py').read();EF=e3[:e3.index('def sfx():')]+open('efekty6.py').read()
a=s[:s.index("# melodie: (nuta")];f=s[s.index("# ===== EFEKTY"):s.index("def sfx():")];m=s[s.index("# ===== MIKS"):s.index("DAY=(120")];z=s[s.index("y=AMB+v+m_"):]
a=a.replace("scratchpad/en1/","scratchpad/en6v/").replace("T=json.load(open('times.json'))","T=wczytaj()").replace("N=int(T['dur']*sr)","N=int(__import__('math').ceil(T['dur']*30-1e-6)/30*sr)")
h='''def wczytaj():
    import json
    J=json.load(open('times.json'));return dict(dur=J['dur'],seg={l['id']:[l['a'],l['e']] for l in J['L']},words=[[w[0],w[1],e,l['id']] for l in J['L'] for w,e in zip(l['w'],l['we'])])
'''
a=a.replace("import numpy as np",h+"import numpy as np",1)
m=m.replace("MD=float(sys.argv[1]) if len(sys.argv)>1 else .67","MD=.67");m=m.replace('m_*=.235;f_*=.42','m_*=.31;f_*=.56');z=z.replace('1-.42*sc','1-.62*sc').replace("y=lim(y,.86);sv('mix.wav',y)","sv('mix0.wav',y*.8)");open('sound.py','w').write(a+MZ+f+EF+"MODE=sys.argv[1] if len(sys.argv)>1 else ''\nif MODE=='m': music();np.save(S+'M.npy',M.astype(np.float32));sys.exit()\nif MODE=='f': sfx();np.save(S+'F.npy',F.astype(np.float32));sys.exit()\nM=np.load(S+'M.npy').astype(float);F=np.load(S+'F.npy').astype(float)\n"+m+open('tlo6.py').read()+z)

