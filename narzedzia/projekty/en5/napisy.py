# czy napisy mieszczą się na pasku: python3 napisy.py (klatka co 1,5 s, czarne tło)
import subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor as P
W,H=960,640
def f(k):
    p=subprocess.Popen(['ffmpeg','-v','error','-threads','1','-f','lavfi','-i','color=black:s=%dx%d:r=2/3:d=906'%(W,H),'-vf',"select='eq(mod(n,3),%d)',ass=pod.ass"%k,'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE);R=[]
    while 1:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3:return R
        v=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(int);on=v.max(2)>110;r=on.any(1);xs=np.where(on.any(0))[0];z=np.where(r)[0]
        # przerwa między blokiem EN (góra paska) a PL (dół): najdłuższy pusty odcinek wewnątrz
        R.append((bool(on[:541].any()),int(np.diff(z).max()-1)*2 if len(z)>1 else None,int(xs[-1]-xs[0])*2 if len(xs) else 0,int(z[-1])*2 if len(z) else 0))
with P(3) as e:R=sum(e.map(f,range(3)),[])
g=[r[1] for r in R if r[1] is not None];print('klatek',len(R),'| na obrazie',sum(r[0] for r in R),'| min odstęp EN-PL',min(g),'px | bez napisu',len(R)-len(g),'| max szerokość',max(r[2] for r in R),'| najniżej',max(r[3] for r in R),'z 1280')
