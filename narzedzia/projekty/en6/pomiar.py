# pomiar ruchu bez pełnego renderu: python3 pomiar.py od:do [od:do ...]  (10 kl./s, ta sama miara co ruch.py)
import sys,subprocess,glob,tempfile,shutil,numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as P
def ld(f):
    i=Image.open(f);i.draft('L',(480,270));return np.asarray(i.convert('L').resize((320,180),Image.BILINEAR)).astype(np.int16)
for r in sys.argv[1:]:
    d=tempfile.mkdtemp();o=subprocess.run(['node','render.js',d,r+':10','4'],capture_output=True,text=True).stdout
    if o:print(o)
    with P(4) as e:V=list(e.map(ld,sorted(glob.glob(d+'/*.jpg'))))
    shutil.rmtree(d);A=[];G=[];a0=float(r.split(':')[0]);M=[]
    for i in range(1,len(V)):
        q=np.abs(V[i]-V[i-1])
        if q.mean()>28:continue
        k=q>18;A.append(k.mean());g=(k.reshape(9,20,16,20).mean((1,3))>.04).sum();G.append(g/144);M.append((int(a0+i/10),g<8))
    s={}
    for t,m in M:s.setdefault(t,[]).append(m)
    print(r,'piksele %.1f%% pola sr %.0f%% med %.0f%% martwe %.0f%%'%(np.mean(A)*100,np.mean(G)*100,np.median(G)*100,np.mean([m for _,m in M])*100),'| sekundy martwe:',[t for t,m in s.items() if np.mean(m)>.5])
