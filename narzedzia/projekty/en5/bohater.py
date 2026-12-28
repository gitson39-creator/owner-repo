# ile czasu bohater (niebieska skóra) jest na ekranie: python3 bohater.py seg_dir
import sys,glob,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor as P
def f(p):
    b=subprocess.run(['ffmpeg','-v','error','-threads','1','-i',p,'-vf','fps=1,scale=320:180','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,180,320,3).astype(int);r,g,b=a[...,0],a[...,1],a[...,2]
    return list(((b>190)&(r<75)&(g>100)&(g<175)).mean((1,2))*100)
F=sorted(glob.glob(sys.argv[1]+'/[0-9][0-9].mp4'));B=[]
with P(3) as e:
    for x in e.map(f,F):B+=x
B=np.array(B);print('sekund',len(B),'| bohater widoczny %.1f%%'%((B>.25).mean()*100))
k=[i for i in range(len(B)) if B[i]<=.25];g=[]
for i in k:
    if g and i==g[-1][1]+1:g[-1][1]=i
    else:g.append([i,i])
print('bez bohatera:',g)
