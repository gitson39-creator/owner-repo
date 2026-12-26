# lektor -> vo.f32 + times.json/js + pod.ass (czasy z nagrania)
import json,subprocess,numpy as np,re
from tekst import S
Q='/tmp/claude-0/s/020109963714/scratchpad/en3/';O=Q+'vo/';sr=44100
TAKE={}
TGT={'h12':.075,'h9':.09,'h10':.092,'j6':.088,'j7':.09,'d6':.09,'d7':.088,'k6':.09,'a6':.095,'b6':.092,'h7':.15,'d5':.095,'k3':.098,'j16':.115}
def ld(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
A={};out=[];t=.3;out.append(np.zeros(int(t*sr)));L=[]
for i,x,g,r in S:
    k=i[0]+'_'+TAKE.get(i,'1')
    if k not in A:A[k]=(ld(O+k+'.mp3'),json.load(open(O+k+'.json')))
    y,d=A[k];a=d['a'];off=0
    for q in S:
        if q[0]==i:break
        if q[0][0]==i[0]:off+=len(q[1])+2
    cs,ce=a['character_start_times_seconds'],a['character_end_times_seconds'];s=cs[off];e=ce[off+len(x)-1]
    env=np.sqrt(np.convolve(y**2,np.ones(441)/441,'same'));E=lambda q:env[min(len(y)-1,max(0,int(q*sr)))]
    prev=ce[off-3] if off else 0;s0=s
    while s0>prev+.03 and s0>s-.25 and E(s0)>.0016:s0-=.01
    s0=max(0,s0-.03);lim=min(len(y)/sr,(cs[off+len(x)+2] if off+len(x)+2<len(d['txt']) else e+.5)-.03);e1=e
    while e1<lim and E(e1)>.0016:e1+=.01
    e1=min(e1+.04,max(lim,e))
    z=y[int(s0*sr):int(e1*sr)].copy();v=np.abs(z)>.01;rm=np.sqrt((z[v]**2).mean());z*=(TGT.get(i,.105)/rm)**.75
    n=int(.012*sr);z[:n]*=np.linspace(0,1,n);m=int(.03*sr);z[-m:]*=np.linspace(1,0,m);b=t-s0
    w=[[re.sub(r"[^\w']",'',q.group()).lower(),round(cs[off+q.start()]+b,3)] for q in re.finditer(r'\S+',x)]
    W2=[round(ce[off+q.end()-1]+b,3) for q in re.finditer(r'\S+',x)]
    ck,sv=r[3],r[4];sk=ck.startswith('s');c=None if ck=='-' else [float(q) for q in ck.lstrip('s').split('-')];vv=[int(q) for q in sv.split('-')]
    L.append(dict(id=i,en=x,pl=r[2],a=round(s+b,3),e=round(e+b,3),w=w,we=W2,ck=c and [c[0],c[-1]],sink=sk,sv=[vv[0],vv[-1]]))
    p=int((.22+g)*sr);out+= [z,np.zeros(p)];t+=(len(z)+p)/sr
L[0]['a']=0.0
y=np.concatenate(out).astype(np.float32);y.tofile(Q+'vo.f32');J=dict(dur=round(t+.3,2),L=L)
json.dump(J,open('times.json','w'),ensure_ascii=False);open('times.js','w').write('const TM='+json.dumps(J,ensure_ascii=False))
src=open('script.py').read();exec(src[src.index('def ts(x)'):src.index('print(len(L)')])
print(J['dur'],J['dur']/60,'szczyt',abs(y).max())
