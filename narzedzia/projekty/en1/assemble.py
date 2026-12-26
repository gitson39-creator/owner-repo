import json,subprocess,numpy as np,wave,re
from script import S
O='/tmp/claude-0/s/020109963714/scratchpad/en1/vo/';sr=44100
TAKE={'e4':'2','c7':'2'}
def ld(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
A={};out=[];t=.45;seg={};words=[];out.append(np.zeros(int(t*sr)))
for i,x,g in S:
    k=i[0]+'_'+TAKE.get(i,'1')
    if k not in A:A[k]=(ld(O+k+'.mp3'),json.load(open(O+k+'.json')))
    y,d=A[k];a=d['a'];ids=[q for q in S if q[0][0]==i[0]];off=0
    for q in ids:
        if q[0]==i:break
        off+=len(q[1])+2
    s=a['character_start_times_seconds'][off];e=a['character_end_times_seconds'][off+len(x)-1]
    # granice w ciszy: szukaj najcichszego miejsca wokół
    env=np.sqrt(np.convolve(y**2,np.ones(441)/441,'same'))
    s0=max(0,s-.06)
    lim=min(len(y)/sr,(a['character_start_times_seconds'][off+len(x)+2] if off+len(x)+2<len(d['txt']) else e+.5)-.03)
    e1=e
    while e1<lim and env[min(len(y)-1,int(e1*sr))]>.0016:e1+=.01
    e1=min(e1+.04,max(lim,e))
    z=y[int(s0*sr):int(e1*sr)].copy();v=np.abs(z)>.01;r=np.sqrt((z[v]**2).mean()) if v.any() else .05
    tgt={'f6':.075,'j8':.085,'d9':.09,'d10':.09}.get(i,.105);z*=(tgt/r)**.75
    n=int(.012*sr);z[:n]*=np.linspace(0,1,n);m=int(.03*sr);z[-m:]*=np.linspace(1,0,m)
    b=t-s0
    for w in re.finditer(r"\S+",x):words.append([re.sub(r"[^\w'%-]",'',w.group()),round(a['character_start_times_seconds'][off+w.start()]+b,3),round(a['character_end_times_seconds'][off+w.end()-1]+b,3),i])
    seg[i]=[round(t+s-s0,3),round(t+(e-s0),3)]
    out.append(z);out.append(np.zeros(int(g*sr)));t+=len(z)/sr+int(g*sr)/sr
y=np.concatenate(out);y.astype(np.float32).tofile('/tmp/claude-0/s/020109963714/scratchpad/en1/vo.f32')
json.dump({'dur':round(t,3),'seg':seg,'words':words},open('times.json','w'))
open('times.js','w').write('const TM='+json.dumps({'dur':round(t,3),'seg':seg,'words':words}))
print(t,t/60)
for i in seg:print(i,seg[i][0],end='  ')
