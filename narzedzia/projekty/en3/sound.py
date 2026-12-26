# Muzyka (własna synteza), efekty (synteza + narzedzia/sfx) i miks z lektorem -> mix.wav + stemy
def wczytaj():
    import json
    J=json.load(open('times.json'));return dict(dur=J['dur'],seg={l['id']:[l['a'],l['e']] for l in J['L']},words=[[w[0],w[1],e,l['id']] for l in J['L'] for w,e in zip(l['w'],l['we'])])
import numpy as np,json,subprocess,wave,sys
from numpy.fft import rfft,irfft,rfftfreq
S='/tmp/claude-0/s/020109963714/scratchpad/en3/';LIB='/home/user/owner-repo/narzedzia/sfx/s%d.mp3'
sr=44100;T=wczytaj();N=int(round(T['dur']*30)/30*sr);R=np.random.default_rng(7)
Sg=lambda i:T['seg'][i][0];Se=lambda i:T['seg'][i][1]
def W(i,w,n=0): return [q for q in T['words'] if q[3]==i and q[0].lower()==w.lower()][n][1]
V=np.fromfile(S+'vo.f32',np.float32).astype(float);V=np.pad(V,(0,max(0,N-len(V))))[:N]
M=np.zeros((2,N));F=np.zeros((2,N));B=np.zeros((2,N))
def add(D,t,x,g=1,p=0):
    i=int(t*sr)
    if i<0: x=x[-i:];i=0
    x=x[:max(0,N-i)]
    if len(x): D[0,i:i+len(x)]+=x*g*np.cos((p+1)*np.pi/4)*1.2;D[1,i:i+len(x)]+=x*g*np.sin((p+1)*np.pi/4)*1.2
hz=lambda n:440*2**((n-69)/12)
tt=lambda d:np.arange(int(d*sr))/sr
def filt(x,lo=0,hi=20000,o=4):
    X=rfft(x,len(x)+2048);f=rfftfreq(len(x)+2048,1/sr)+1e-9
    if lo: X/=np.sqrt(1+(lo/f)**(2*o))
    if hi<20000: X/=np.sqrt(1+(f/hi)**(2*o))
    return irfft(X)[:len(x)]
C={}
def memo(fn):
    def g(*a):
        k=(fn.__name__,)+a
        if k not in C: C[k]=fn(*a)
        return C[k]
    return g
@memo
def pz(n,d=.9,b=.5,dec=2.4):
    f=hz(n);p=int(sr/f);y=R.uniform(-1,1,p);y=(y+np.roll(y,1)+np.roll(y,2))/3;L=int(d*sr);o=np.empty(L)
    for i in range(0,L,p):
        k=min(p,L-i);o[i:i+k]=y[:k];y=.995*(b*y+(1-b)*np.roll(y,1))
    e=np.exp(-np.arange(L)/sr*dec);e[-400:]*=np.linspace(1,0,400);o*=e;o=o-o.mean();return o/abs(o).max()
@memo
def cl(n,d):
    t=tt(d);v=1+.005*np.sin(2*np.pi*5.1*t)*np.clip((t-.15)*4,0,1);ph=2*np.pi*np.cumsum(hz(n)*v)/sr
    return (np.sin(ph)+.36*np.sin(3*ph)+.17*np.sin(5*ph)+.05*np.sin(7*ph))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.07)*.7
@memo
def ney(n,d):
    t=tt(d);v=1+.007*np.sin(2*np.pi*4.7*t)*np.clip((t-.2)*3,0,1)-.02*np.exp(-t*18);ph=2*np.pi*np.cumsum(hz(n)*v)/sr
    br=filt(R.normal(0,1,len(t)),hz(n)*.8,hz(n)*3,2);br/=abs(br).max();return (np.sin(ph)+.28*np.sin(2*ph)+.1*np.sin(3*ph)+.16*br)*np.minimum(1,t/.06)*np.minimum(1,(d-t)/.1)*.75
@memo
def mar(n,d=.7):
    t=tt(d);f=hz(n);return (np.sin(2*np.pi*f*t)*np.exp(-t*6)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*18)+.1*np.sin(2*np.pi*f*9.5*t)*np.exp(-t*40))*np.minimum(1,(d-t)/.02)
@memo
def bell(n,d=2.2):
    t=tt(d);f=hz(n);return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in [(1,1,2),(2.01,.5,3),(3.02,.28,4.5),(4.9,.16,8)])*np.minimum(1,(d-t)/.05)*.6
@memo
def pad(n,d):
    t=tt(d);x=sum(np.sin(2*np.pi*hz(n)*k*(1+dt)*t+j)/k**1.7 for k in (1,2,3,4,5) for j,dt in enumerate((-.0022,.0003,.0026)));return x*np.minimum(1,t/min(1.2,d*.3))*np.minimum(1,(d-t)/min(1.2,d*.3))*.22
@memo
def brs(n,d):
    t=tt(d);f=hz(n);e=np.minimum(1,t/.05)*np.minimum(1,(d-t)/.09);br=.35+.65*np.minimum(1,t/.12);return sum(np.sin(2*np.pi*f*k*t*(1+.0008*np.sin(k)))/k**(1.9-.75*br.mean()) for k in range(1,9))*e*.45
@memo
def doum(): t=tt(.4);return np.sin(2*np.pi*np.cumsum(62+95*np.exp(-t*38))/sr)*np.exp(-t*10)
@memo
def tek(b=0): t=tt(.12);x=filt(R.normal(0,1,len(t)),1500+b*900,6500);return x/abs(x).max()*np.exp(-t*48)+.4*np.sin(2*np.pi*(780+b*160)*t)*np.exp(-t*60)
@memo
def shk(): t=tt(.07);x=filt(R.normal(0,1,len(t)),5000);return x/abs(x).max()*np.sin(np.pi*t/.07)
@memo
def bigd(): t=tt(1.4);return np.sin(2*np.pi*np.cumsum(46+70*np.exp(-t*24))/sr)*np.exp(-t*3.4)
def J(s=.005): return R.normal(0,s)
CH={'D':(38,[62,66,69]),'Eb':(39,[63,67,70]),'Gm':(43,[62,67,70]),'Cm':(36,[60,63,67]),'Dm':(38,[62,65,69]),'G':(43,[62,67,71]),'A':(45,[61,64,69]),'C':(36,[60,64,67]),'F':(41,[60,65,69]),'Bb':(46,[62,65,70]),'Bm':(47,[62,66,71]),'Am':(45,[60,64,69]),'Em':(40,[59,64,67])}
_sh=json.load(open(S+'shots2.json'))
_ln=[q[0] for q in json.load(open(S+'shotl.json'))]
def H(l,n=0): return [q[0] for q,k in zip(_sh,_ln) if k==l][n]
CH.update({'E7':(40,[59,62,68]),'A7':(45,[61,64,67]),'D7':(38,[60,66,69]),'G7':(43,[59,65,67]),'C7':(36,[58,64,67]),'Fm':(41,[60,65,68]),'B7':(47,[59,63,69]),'Bb':(46,[58,62,65]),'Gm':(43,[58,62,67]),'Dm':(38,[57,62,65]),'G':(43,[59,62,67]),'Em':(40,[59,64,67]),'C':(36,[60,64,67])})
@memo
def pno(n,d=.5,hk=1):
    L=d+.12;t=tt(L);f=hz(n);x=np.zeros(len(t))
    for dt in ((-.0011,.0014) if hk else (0,)):
        for k in range(1,11):
            fk=f*(1+dt)*k*np.sqrt(1+3.5e-4*k*k)
            if fk<9000: x+=np.sin(2*np.pi*fk*t+k*1.3)*np.exp(-k*.16)/k**.75*np.exp(-t*(1.0+.42*k)*(f/260)**.45)
    h=filt(R.normal(0,1,len(t)),900,4200,2);h/=abs(h).max();x=x/abs(x).max()+.12*h*np.exp(-t*90)
    return x*np.minimum(1,t/.003)*np.clip((L-t)/.12,0,1)
@memo
def vln(n,d,vb=.0055):
    t=tt(d);f=hz(n);v=1+vb*np.sin(2*np.pi*5.5*t)*np.clip((t-.16)*4,0,1);ph=2*np.pi*np.cumsum(f*v)/sr;x=np.zeros(len(t))
    for k in range(1,16):
        fk=f*k
        if fk<9000: x+=np.sin(k*ph+k*k*.4)/k**1.15*(.55+.9*np.exp(-((fk-480)/260)**2)+.8*np.exp(-((fk-1150)/420)**2)+.45*np.exp(-((fk-2900)/700)**2))
    b=filt(R.normal(0,1,len(t)),1500,6000,2);b/=abs(b).max();x=x/abs(x).max()+.018*b
    return x*np.minimum(1,t/min(.09,d*.3))*np.minimum(1,(d-t)/min(.12,d*.35))*.7
@memo
def ens(n,d):
    t=tt(d);x=np.zeros(len(t))
    for j,dt in enumerate((-.0035,-.0012,.0011,.0031)):
        v=1+dt+.003*np.sin(2*np.pi*(5+.4*j)*t+j);ph=2*np.pi*np.cumsum(hz(n)*v)/sr+j*2
        for k in range(1,11):
            if hz(n)*k<6000: x+=np.sin(k*ph)/k**1.35
    x/=abs(x).max();a=min(.5,d*.3);return x*np.minimum(1,t/a)*np.minimum(1,(d-t)/a)*.6
@memo
def stc(n,d=.17):
    t=tt(d);x=sum(np.sin(2*np.pi*hz(n)*k*(1+dt)*t+k)/k**1.1 for k in range(1,12) if hz(n)*k<7000 for dt in (-.002,.002));return x/abs(x).max()*np.minimum(1,t/.008)*np.exp(-t*13)*np.minimum(1,(d-t)/.02)
@memo
def trm(n,d):
    t=tt(d);return ens(n,d)*(.55+.45*np.sin(2*np.pi*11.5*t)**2)
@memo
def tba(n,d):
    t=tt(d);f=hz(n);x=sum(np.sin(2*np.pi*f*k*t)*a for k,a in ((1,1),(2,.6),(3,.35),(4,.16),(5,.07)));return x/2*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.06)*np.exp(-t*1.2)
@memo
def brush(): t=tt(.13);x=filt(R.normal(0,1,len(t)),1800,8000,2);return x/abs(x).max()*np.exp(-t*30)*np.minimum(1,t/.004)
@memo
def anv(): t=tt(.6);return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in ((1210,.6,9),(1873,.5,11),(2990,.4,14),(4410,.25,20)))*np.minimum(1,t/.001)
# ----- ragtime: komórki synkopowane, 8 szesnastek na takt
RA=[('C',(76,79,76,84,79)),('C',(76,79,76,72)),('G7',(74,77,74,83,79)),('G7',(74,77,74,71)),('C',(72,76,79,84,82)),('C7',(82,79,76,70)),('F',(77,81,77,84,81)),('Fm',(80,77,80,84)),('C',(79,84,79,76,79)),('A7',(81,79,76,73)),('D7',(78,81,78,84,81)),('G7',(83,81,79,77)),('C',(76,79,76,84,79)),('A7',(85,81,79,76)),('D7',(74,78,81,83,79)),('C',(84,72))]
RB=[('F',(81,84,81,77,72)),('D7',(78,81,78,74)),('G7',(79,83,79,77,74)),('C7',(76,79,82,79)),('F',(77,81,84,81,77)),('D7',(78,81,84,81)),('G7',(79,77,74,82,76)),('F',(77,65))]
CE={5:((0,1),(1,2),(3,1),(4,2),(6,2)),4:((0,1),(1,2),(3,1),(4,4)),2:((0,3),(4,4))}
def rag(t0,t1,bpm,g=1,tr=0,seq=None,lead=1,soft=0):
    seq=seq or RA+RA[:8]+RA[12:]+RB+RB;s=60/bpm/4;t=t0;k=0
    while t<t1-.15:
        c,m=seq[k%len(seq)];r,tri=CH[c]
        for j in range(4):
            u=t+j*2*s
            if u>t1-.1: break
            if j%2==0:
                n=r if j==0 else (r+7 if r<41 else r-5);add(M,u+J(.002),pno(n+tr,.3),.34*g,-.35);add(M,u+J(.002),pno(n+12+tr,.25),.2*g,-.3)
                if not soft: add(M,u,tba(n+tr,round(s*2.2,3)),.3*g)
            else:
                for n in tri: add(M,u+J(.002),pno(n+tr,.16),.15*g,-.15)
                if not soft: add(M,u,brush(),.1*g,.35)
        if lead:
            for (p,l),n in zip(CE[len(m)],m):
                u=t+p*s
                if u<t1-.05: add(M,u+J(.002),pno(n+tr,round(l*s*.95+.05,3)),.34*g*(1.12 if p in(3,1) else 1),.3);p in(1,4) and add(M,u,pno(n+12+tr,round(l*s,3)),.13*g,.4)
        t+=8*s;k+=1
def cad(t,c='C',g=1,tr=0): # zakończenie: G7-C
    for i,(ch,l) in enumerate((('G7',.17),(c,.5))):
        r,tri=CH[ch]
        for n in [r,r+12]+tri+[tri[-1]+12]: add(M,t+i*.2,pno(n+tr,l),.24*g)
SN=[('Am',[(69,.5),(71,.5),(72,1),(71,.5),(69,.5),(0,1)]),('Am',[(76,.5),(75,.5),(76,1),(72,1),(0,1)]),('E7',[(68,.5),(69,.5),(71,1),(68,.5),(64,.5),(0,1)]),('Am',[(69,1),(72,.5),(71,.5),(69,1),(0,1)]),('Dm',[(74,.5),(76,.5),(77,1),(74,1),(0,1)]),('Am',[(72,.5),(71,.5),(72,1),(69,1),(0,1)]),('B7',[(71,.5),(75,.5),(78,1),(75,.5),(71,.5),(0,1)]),('E7',[(76,1),(74,.5),(71,.5),(68,1),(0,1)])]
def sneak(t0,t1,bpm,g=1,lead=1,k0=0):
    b=60/bpm;t=t0;k=k0
    while t<t1-.2:
        c,m=SN[k%8];r,tri=CH[c]
        for q in range(4):
            u=t+q*b
            if u<t1-.1:
                add(M,u+J(),pz([r,tri[0]-12,r+7 if r<44 else r-5,tri[0]-12][q],.6),.6*g,-.2)
                if q%2: [add(M,u+J(),pz(n,.25,.5,8),.17*g,.3) for n in tri];add(M,u,brush(),.07*g,.4)
                if u+b/2<t1-.1: add(M,u+b/2,tek(1),.06*g,.4)
        u=t
        if lead and (k-k0)>=lead-1:
            for n,l in m:
                if n and u+l*b*.7<t1: add(M,u+J(),cl(n-12,round(l*b*.72,3)),.24*g,.15);add(M,u+J(),pz(n,.3,.5,8),.12*g,.3)
                u+=l*b
        t+=4*b;k+=1
WZ=[('G',[(83,2),(79,1)]),('D7',[(81,1.5),(78,.5),(74,1)]),('D7',[(78,1),(81,1),(84,1)]),('G',[(83,3)]),('C',[(84,2),(79,1)]),('G',[(83,2),(79,1)]),('D7',[(81,1),(78,1),(76,1)]),('G',[(79,2),(0,1)])]
def waltz(t0,t1,bpm,g=1,tr=0,k0=0):
    b=60/bpm;t=t0;k=k0
    while t<t1-.2:
        c,m=WZ[k%8];r,tri=CH[c];add(M,t+J(),pz(r+tr,.8),.55*g,-.3);add(M,t,ens(r+tr,round(b*1.1,3)),.2*g,-.3)
        for q in (1,2):
            if t+q*b<t1-.1: [add(M,t+q*b+J(),vln(n+tr,round(b*.5,3)),.085*g,(-.4,0,.4)[j]) for j,n in enumerate(tri)]
        u=t
        for n,l in m:
            if n and u<t1-.15: d=round(min(l*b*1.02,t1-u),3);add(M,u,vln(n+tr,d),.27*g,.2);add(M,u,vln(n-12+tr,d),.1*g,-.2)
            u+=l*b
        t+=3*b;k+=1
def work(t0,t1,bpm,g=1,up=0): # kotłownia: marsz z kowadłem
    m=[(50,1),(53,.5),(55,.5),(57,1),(55,1),(53,1),(50,.5),(48,.5),(50,2),(50,1),(53,.5),(55,.5),(57,1),(60,1),(57,.5),(55,.5),(53,.5),(52,.5),(50,2)];t=t0;q=0;i=0;nx=t0
    while t<t1-.1:
        b=60/(bpm+up*(t-t0)/(t1-t0));rt=38 if (q//8)%2==0 else 41
        add(M,t,tba(rt,round(b*.8,3)),.6*g,-.1);add(M,t,doum(),.45*g);t+b/2<t1 and add(M,t+b/2,stc(rt+12),.24*g,.1)
        if q%2: add(M,t,anv(),.13*g,.4);add(M,t,brush(),.2*g,.2)
        if t>=nx-.01:
            n,l=m[i%len(m)];d=round(l*b*.92,3);add(M,t,brs(n+12,d),.3*g,.15);add(M,t,brs(n,d),.2*g,-.2)
            if l==.5 and t+b/2<t1: n2=m[(i+1)%len(m)][0];add(M,t+b/2,brs(n2+12,round(b*.45,3)),.3*g,.15);i+=1;l=1
            nx=t+l*b;i+=1
        t+=b;q+=1
def tense(t0,t1,bpm,g0=.5,g1=1,rt=38,rise=0,hi=1,beat=1):
    t=t0;q=0;P=[0,0,12,0,0,1,0,12]
    while t<t1-.05:
        p=(t-t0)/(t1-t0);g=g0+(g1-g0)*p;b=60/bpm/2;n=rt+int(rise*p)+P[q%8]
        add(M,t+J(.002),stc(n+12),.42*g,-.15);add(M,t+J(.002),pz(n,.3,.5,7),.4*g,.1)
        if beat and q%8 in(0,5): add(M,t,bigd(),.42*g)
        if q%4==2: add(M,t,tek(1),.1*g,.4)
        t+=b;q+=1
    if hi:
        t=t0;k=0
        while t<t1-.4: d=round(min(3.2,t1-t+.1),3);[add(M,t,trm(rt+n+int(rise*(t-t0)/(t1-t0)),d),(.09+.09*(t-t0)/(t1-t0))*hi,(-.5,.5)[j]) for j,n in enumerate(((24,31),(25,31))[k%2])];t+=2.9;k+=1
def drone(t0,t1,n=38,g=.5,dis=0):
    d=round(t1-t0,3);add(M,t0,pad(n,d),.9*g);add(M,t0,pad(n+7,d),.45*g,.4);dis and add(M,t0,trm(n+25,d),.1*g*dis,-.4)
def chase(t0,t1,bpm,g=1,ch=('Dm','Dm','Bb','A7'),mel_=1):
    b=60/bpm;t=t0;q=0
    while t<t1-.05:
        c=ch[(q//4)%len(ch)];r,tri=CH[c]
        for j,n in enumerate((tri[0],tri[1],tri[2],tri[1])):
            if t+j*b/4<t1: add(M,t+j*b/4+J(.002),stc(n+12,.13),.21*g,.35-.7*(j%2));add(M,t+j*b/4,stc(n,.13),.15*g,-.2)
        add(M,t,tba(r,round(b*.45,3)),.5*g);t+b/2<t1 and add(M,t+b/2,tba(r+(7 if r<41 else -5),round(b*.4,3)),.34*g);add(M,t,doum(),.5*g)
        if q%2: add(M,t,brush(),.3*g,.2)
        if q%4==3 and t+b/2<t1: add(M,t+b/2,doum(),.4*g);add(M,t+b*.75,doum(),.4*g)
        if mel_ and q%8 in (0,3,4,6): add(M,t,brs(tri[{0:2,3:1,4:2,6:0}[q%8]]+(12 if q%16>7 else 0),round(b*(1.3 if q%8 in(0,4) else .8),3)),.24*g,.1)
        t+=b;q+=1
# ----- motyw Nory
NO=[('G',[(74,1),(79,1.5),(78,.5),(79,1)]),('Em',[(83,1.5),(81,.5),(79,2)]),('C',[(76,1),(81,1),(79,2)]),('D7',[(78,1),(76,.5),(78,.5),(74,2)]),('G',[(74,1),(79,1.5),(81,.5),(83,1)]),('Em',[(86,1.5),(83,.5),(79,2)]),('C',[(84,1),(83,.5),(81,.5),(78,1),(81,1)]),('G',[(79,4)])]
def nora(t0,t1,bpm,inst,g=1,tr=0,acc='arp',k0=0,strg=0):
    b=60/bpm;t=t0;k=k0
    while t<t1-.3:
        c,m=NO[k%8];r,tri=CH[c]
        if acc=='arp':
            for j,n in enumerate([r+12,tri[0],tri[1],tri[2],tri[1]+12,tri[2],tri[1],tri[0]]):
                u=t+j*b/2;u<t1-.15 and add(M,u+J(),pno(n+tr,.9,0),.15*g,-.35+.08*j)
        if strg: d=round(min(b*4.2,t1-t+.3),3);[add(M,t,ens(n+tr,d),.11*strg,(-.5,-.15,.2,.5)[j]) for j,n in enumerate([r+12]+tri)]
        u=t
        for n,l in m:
            if u<t1-.15:
                d=round(min(l*b*1.02,t1-u+.1),3)
                if inst=='box': add(M,u,bell(n+12+tr,1.8),.2*g,.15)
                elif inst=='pno': add(M,u,pno(n+tr,round(d+.3,3),0),.34*g,.1)
                elif inst=='vln': add(M,u,vln(n+tr,d),.27*g,.1);add(M,u,vln(n-12+tr,d),.13*g,-.2)
                else: add(M,u,brs(n-12+tr,d),.24*g);add(M,u,vln(n+tr,d),.2*g,.2)
            u+=l*b
        t+=4*b;k+=1
def hymn(t0,t1,b=.62,g=1):
    Q=[('G',[(83,2),(81,1),(79,1)]),('C',[(84,2),(79,2)]),('G',[(83,1.5),(81,.5),(79,1),(74,1)]),('D7',[(78,3),(76,1)]),('G',[(74,2),(79,2)])];t=t0
    for c,m in Q:
        r,tri=CH[c]
        if t>=t1-.2: break
        d=round(min(4*b*1.03,t1-t),3);[add(M,t+J(),vln(n,d),.13*g,(-.6,-.2,.5)[j]) for j,n in enumerate([r+12,tri[1],tri[2]])];u=t
        for n,l in m:
            if u<t1-.1: add(M,u,vln(n,round(min(l*b*1.03,t1-u),3)),.3*g,.1)
            u+=l*b
        t+=4*b
def sting(t,ns=(38,50,57,61,63),g=1,d=1.4):
    add(M,t,bigd(),.9*g);[add(M,t,trm(n,d),.2*g,(-.6,.6,-.2,.3,0)[j%5]) for j,n in enumerate(ns)];[add(M,t,brs(n,round(d*.6,3)),.12*g) for n in ns[1:4]]
def riser(t0,t1,g=.4,n=50,up=7):
    u=t0
    while u<t1: k=(u-t0)/(t1-t0);[add(M,u,stc(x+int(k*up)),g*(.15+.85*k)*.5,.3) for x in (n,n+7,n+12)];u+=.125-.045*k
def hit(t,g=.6): add(M,t,bigd(),g);[add(M,t,pz(n,.5,.5,5),.3*g) for n in (38,50,57)]
def music():
    E_=lambda l:Se(l)
    # A
    sneak(.15,Sg('a3')-.1,116,.8,lead=1)
    rag(Sg('a3')-.05,H('a4',1)-.05,100,.95);sting(H('a4',1)+.55,g=.75,d=2.6)
    tense(Sg('a5')-.1,Sg('a6')-.2,120,.45,.9);drone(Sg('a6')-.1,H('a7')-.1,38,.55,1)
    cad(H('a7')+.1,g=1.1);rag(H('a7')+.55,H('a8')-.15,104,1.05,seq=RA[12:]+RA)
    sneak(H('a8'),W('a8','seven',1)-.1 if 0 else H('a8',1)+1.7,104,.7,lead=9);drone(H('a8',1)+1.8,H('a8',2)-.1,36,.6,1);hit(H('a8',2)+.2,.8)
    # B plan 1
    rag(Sg('b1')-.02,H('b3')-.05,102,.9);tense(H('b3'),H('b3',1)-.05,132,.4,.9,rise=4);hit(H('b3',1)+.9,.7)
    sneak(H('b4')+.1,H('b4',2)-.1,120,.75,lead=1);riser(H('b4',1)+1.5,H('b4',2)+.6,.3)
    rag(H('b5'),H('b6')-.1,108,1.05,seq=RB+RA);hit(H('b6')+.02,.5);sneak(H('b7'),H('b7')+5.3,104,.6,lead=1,k0=2);sting(H('b7')+5.5,g=.7,d=1.4)
    drone(Sg('b8')-.1,H('b8',1),38,.4);hit(H('b8',1)+.02,.5);cad(H('b8',1)+1.72,'C',.8,-12)
    # C plan 2
    sneak(Sg('c1')-.05,H('c3')-.1,108,.85,lead=1);hit(H('c3')+.05,.4)
    waltz(H('c3',1)+.1,H('c4',3)-.1,150,1);sneak(H('c4',3)+.1,H('c5')-.1,96,.6,lead=9,k0=4)
    waltz(H('c5'),H('c5',2)-.1,144,.8,k0=4);tense(H('c5',2),H('c5',2)+2.05,132,.35,.8);sting(H('c5',2)+2.1,g=.6,d=1.8);[add(M,H('c6')+.1+i*.33,bell(n,2),.17,(-1)**i*.4) for i,n in enumerate((74,78,81,86))];drone(H('c6'),H('c7')-.1,38,.35)
    waltz(H('c7')-.0,H('c7',2)-.05,144,.9);tense(H('c7',2),H('c8')-.1,116,.4,.8,hi=1.2)
    waltz(H('c8'),H('c9')+.3,132,.55,k0=2)
    sneak(H('c10')-.0,H('c10',2)-.05,112,.75,lead=1);drone(H('c10',2),H('c11')-.05,38,.7,1);hit(H('c10',2)+.02,.8)
    sneak(H('c11'),H('c12')-.1,112,.6,lead=9,k0=4);waltz(H('c12'),H('c12')+2.2,144,.8);tense(H('c13'),H('d1')-.1,96,.6,.9,hi=.7)
    # D ziemniaki, Nora
    sneak(H('d1'),H('d2')-.1,126,.85,lead=1);[add(M,H('d2')+.15+i*.42,pz(n,.8),.4) for i,n in enumerate((45,44,43))]
    nora(H('d3')-.05,H('d4',1)-.1,104,'pno',.85,strg=.5);drone(H('d4',1),H('d5')-.1,43,.4);[add(M,H('d4',1)+.3+i*1.25,pno(n,2,0),.2,.2) for i,n in enumerate((74,79,78))]
    drone(H('d5'),H('d6')-.3,40,.6,.6);[add(M,H('d5')+3.4+i*.5,bigd(),.45) for i in range(2)]
    nora(H('d6')-.05,H('d7')-.1,92,'vln',.7,acc='arp',strg=.7);drone(H('d7'),H('e1')-.2,38,.5);hit(Sg('d7'),.35)
    # E kotłownia
    sneak(H('e1'),H('e2')-.05,112,.8,lead=1);work(H('e2')-.02,H('e3',1)+1.9,112,.85);drone(H('e4'),H('e4',1),38,.5);sting(H('e4',1)+.05,g=.7,d=2.4)
    sneak(H('e5'),H('e6')-.1,104,.7,lead=1);work(H('e6'),H('e7',1)-.05,120,.85,up=50);cad(H('e7',1)+.2,'C',.9);rag(H('e7',1)+.65,H('f1')-.35,132,.9,seq=RB)
    # F lornetka
    sneak(H('f1'),H('f3')-.05,108,.8,lead=1);waltz(H('f3'),H('f3',1)-.05,150,.85);chase(H('f3',1),H('f4')-.1,126,.6,mel_=0)
    nora(H('f4'),H('f4',2)-.05,112,'vln',.7,acc='',strg=.8);cad(H('f4',2)+.25,'C',.9);waltz(H('f5'),H('f6')-.3,156,.9)
    drone(H('f6')-.1,H('f7')-.1,36,.7,1.2);[add(M,q,bigd(),.6) for q in (W('f6','black')-.05,W('f6','black',1)-.05,W('f6','black',2)-.05)];drone(H('f7'),H('g1')-.2,38,.4)
    # G niedziela, radio
    sting(H('g1')+.1,g=.8,d=2.1);tense(H('g2'),H('g3')-.05,112,.45,.95,rise=3);sneak(H('g3'),H('g4')-.1,100,.6,lead=9)
    rag(H('g4'),H('g5')-.05,112,.7,seq=RB+RA);sneak(H('g5'),H('g6')-.1,92,.7,lead=1);tense(H('g6'),H('g7')-.05,108,.4,.85);hit(H('g7')+.1,.9);hit(H('g7')+1.8,.7);drone(H('g7')+1.9,H('g9')-.1,38,.45,.7)
    chase(H('g9'),W('g9','realize')-.1,132,.75);drone(H('g11'),H('g12')-.2,43,.0)
    drone(H('g12')-.05,H('h1')-.1,36,.65,1);[add(M,H('g12')+.4+i*1.2,pno(n,2.2,0),.24,.1) for i,n in enumerate((69,68,64,57))]
    # H zderzenie
    tense(H('h1')-.02,H('h2')-.05,126,.5,.8);tense(H('h2'),H('h3')-.05,112,.35,.6,hi=.7);tense(H('h3'),H('h3')+.9,140,.5,.9);nora(H('h3',0)+1.6,H('h4')-.1,120,'brs',.45,acc='',strg=.8)
    sting(H('h4')+1.0,g=.75,d=2.4);hit(H('h5')+.05,.6);drone(H('h5'),H('h5',1)-.05,38,.6,.8);sting(H('h5',1),g=.7,d=1.7)
    chase(H('h6')-.02,H('h7')-.0,152,.9);sting(H('h7')+.08,(36,48,55,60,61),1.1,2.5)
    tense(H('h8'),H('h9')-.05,160,.8,1.15,rise=5,hi=1.8);drone(H('h9'),H('h11')-.1,38,.55,.8);nora(H('h10')-.02,H('h11')-.3,84,'vln',.55,acc='',k0=0,strg=.5)
    drone(H('h11'),H('h12')+2.6,36,.7,1.6);riser(H('h12')+.6,H('h12')+2.55,.5,45,9)
    # I szalupy
    waltz(H('i1')+.1,H('i1',1)+1.2,120,.55);tense(H('i2'),H('i3')-.05,104,.4,.9,rise=2);drone(H('i3'),H('i4')-.1,38,.5);hit(H('i3',1)+.65,.6)
    sneak(H('i4'),H('i4',1)-.05,96,.55,lead=9);drone(H('i4',1),H('i5')-.1,40,.65,.8);chase(H('i5'),H('i6')-.1,116,.6,('Dm','C','Bb','A7'),0)
    waltz(H('i6',1),H('i6',2)-.05,150,.95);drone(H('i6',2),H('i7')-.1,36,.6,1);tense(H('i7'),H('i8')-.05,116,.4,.8)
    rag(H('i8'),H('i9')-.05,104,.9);cad(H('i9')+.02,'C',1.1);rag(H('i9')+.55,H('i11')-.05,112,1,seq=RB+RA);sting(H('i11')+.8,g=.7,d=1.4);sneak(H('i11',1)-.0,H('i12')-.1,100,.7,lead=1)
    drone(H('i12'),H('i12',1)-.05,38,.5,.6);nora(H('i12',1)+.0,H('j1')-.2,120,'brs',.5,acc='',strg=.9)
    # J Nora
    chase(H('j1'),H('j1',1)-.05,120,.65,('Dm','C','Bb','A7'),0);sting(H('j2')+.03,g=.8,d=2.2)
    tense(H('j3'),H('j4')-.05,112,.45,.95,rise=3);chase(H('j4'),H('j5')-.05,144,.85);tense(H('j5'),H('j5',3)-.02,140,.6,1.1,rise=5,hi=1.4);hit(H('j5',3)+.1,1)
    drone(H('j6'),H('j7')+.3,36,.4,.5)
    nora(H('j8')+.15,H('j9',2)-.05,96,'vln',.85,acc='arp',strg=1);nora(H('j9',2),H('j10')-.05,96,'box',.8,acc='arp',k0=6,strg=.6)
    chase(H('j10')-.02,H('j11')-.05,144,.95,('G','D','Em','C'));nora(H('j11'),H('j12')-.05,132,'brs',.8,acc='',strg=1.2);[add(M,H('j11')+i*60/132,doum(),.4) for i in range(int((H('j12')-H('j11'))/(60/132)))]
    drone(H('j12'),H('j13')-.1,40,.55,.7);nora(H('j13'),H('j14')-.2,80,'pno',.8,strg=.6);drone(H('j14'),H('j15')-.1,40,.5);[add(M,H('j14')+.5+i*1.5,pno(n,2.4,0),.24,.1) for i,n in enumerate((71,74,76,79))]
    nora(H('j15'),H('k1')-.35,80,'vln',.9,acc='arp',k0=4,strg=1.1)
    hymn(H('k1')+.05,H('k2')+2.35,.62,1.05)
    # K
    d=round(H('k4',1)-H('k3')+.4,3)
    for ch,a,b_ in (('Em',0,.25),('C',.25,.5),('G',.5,.75),('D7',.75,1)):
        r,tri=CH[ch];[add(M,H('k3')+a*d,ens(n,round(d*.27,3)),.17,(-.6,-.2,.2,.6)[j]) for j,n in enumerate([r+12]+tri)]
    [add(M,H('k3')+.5+i*1.35,pno(n,2.4,0),.2,.1) for i,n in enumerate((71,79,78,72,76,74,69))]
    nora(H('k5')+.1,H('l1')-.4,88,'box',.95,acc='arp',strg=.5)
    # L
    nora(H('l1'),H('l1',1)-.05,96,'pno',.7,strg=.6);sneak(H('l1',1),H('l2')-.1,104,.65,lead=1);nora(H('l2'),H('l3')-.1,108,'vln',.75,strg=.8)
    nora(H('l3')+.05,H('l4')-.7,84,'box',.7,acc='arp');sneak(H('l4')+.9,H('l5')-.05,116,.8,lead=1);tense(H('l5'),H('l6')-.05,120,.5,1,rise=4);hit(H('l6')+.02,.7)
    t=Se('l6')+.12;e=T['dur']-.95;rag(t,e,112,1.15,seq=RA[12:]+RA);cad(e+.02,'C',1.15)
# ===== EFEKTY =====
def pop(f0,f1,d,k=3.5): t=tt(d);return np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**(t/d))/sr)*np.exp(-t/d*k)*np.minimum(1,(d-t)/.004)
def nz(d,lo,hi,s=.7): x=filt(R.normal(0,1,int(d*sr)),lo,hi,2);x*=np.sin(np.linspace(0,np.pi,len(x)))**s;return x/abs(x).max()
Lc={}
def lib(i,a=0,d=9,fo=.15):
    if i not in Lc:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',LIB%i,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float);x=x/abs(x).max();s=np.argmax(abs(x)>.03);Lc[i]=x[s:]
    x=Lc[i][int(a*sr):int((a+d)*sr)].copy();k=min(len(x),int(fo*sr));x[-k:]*=np.linspace(1,0,k);return x
fx=lambda t,x,g=1,p=0:add(F,t,x,g,p)
Pop=lambda t,g=.4,f=420,p=0:fx(t,pop(f,f*2.3,.09),g,p)
Wh=lambda t,g=.3,d=.35,p=0:fx(t-d*.5,nz(d,500,3200),g,p)
Th=lambda t,g=.6:(fx(t,pop(150,46,.3),g),fx(t,nz(.07,300,2200),g*.35))
Ding=lambda t,g=.25,n=86:(fx(t,bell(n,1.4),g),fx(t+.09,bell(n+5,1.4),g*.8))
Buzz=lambda t,g=.4:(fx(t,pop(196,188,.16,1),g),fx(t+.2,pop(147,139,.34,1.5),g))
Boing=lambda t,g=.3:fx(t,(lambda u:np.sin(2*np.pi*np.cumsum(210+130*np.sin(2*np.pi*9*u)*np.exp(-u*5))/sr)*np.exp(-u*6))(tt(.6)),g)
Tap=lambda t,g=.3:fx(t,pop(900,520,.05),g)
Step=lambda t,g=.12,p=0:fx(t,nz(.08,200,1500),g,p)
def steps(a,b,r=.32,g=.12): [Step(t,g,(-1)**i*.2) for i,t in enumerate(np.arange(a,b,r))]
def slide(t,up=1,d=.5,g=.25): u=tt(d);k=u/d;f=500*(2.4**(k if up else -k));fx(t,np.sin(2*np.pi*np.cumsum(f*(1+.01*np.sin(40*u)))/sr)*np.sin(np.pi*k)**.5,g)
def crowd(d,g,t,lo=250,hi=1400,seed=1): # szmer głosów
    u=tt(d);x=np.zeros(len(u));r=np.random.default_rng(seed)
    for i in range(14):
        f=r.uniform(105,260);v=np.cumsum(f*(1+.06*np.sin(2*np.pi*r.uniform(.5,2)*u+r.uniform(0,6))))/sr;am=np.clip(np.sin(2*np.pi*r.uniform(2,4.5)*u+r.uniform(0,6))*.6+np.sin(2*np.pi*r.uniform(.2,.7)*u+r.uniform(0,6)),0,1);x+=am*sum(np.sin(2*np.pi*v*k)*np.exp(-((f*k-r.uniform(450,900))/420)**2) for k in range(1,12))
    x=filt(x,lo,hi);x/=abs(x).max();x*=np.minimum(1,u/.4)*np.minimum(1,(d-u)/.5);fx(t,x,g)
def donk(t,g=.35): # ośle prychnięcie
    u=tt(.5);x=nz(.5,150,900)*(.5+.5*np.sign(np.sin(2*np.pi*26*u)));fx(t,filt(x,80,1600),g)
def meow(t,g=.22): u=tt(.45);f=620+260*np.sin(np.pi*u/.45);ph=2*np.pi*np.cumsum(f)/sr;fx(t,(np.sin(ph)+.6*np.sin(2*ph)+.3*np.sin(3*ph))*np.sin(np.pi*u/.45),g)
def purr(t,d,g=.2): u=tt(d);fx(t,filt(nz(d,60,500)*(.5+.5*np.sin(2*np.pi*24*u)),40,500),g)
def honk(t,g=.35): u=tt(.32);f=330+40*np.exp(-u*20);ph=2*np.pi*np.cumsum(f)/sr;fx(t,sum(np.sin(k*ph)/(1+abs(k-3)*.5) for k in range(1,12))*np.minimum(1,u/.02)*np.minimum(1,(.32-u)/.08)*.25,g)
def bleat(t,g=.3): u=tt(.7);f=430*(1+.05*np.sin(2*np.pi*9*u));ph=2*np.pi*np.cumsum(f)/sr;fx(t,sum(np.sin(k*ph)/(1+abs(k-2)) for k in range(1,9))*(.6+.4*np.sin(2*np.pi*9*u))*np.sin(np.pi*u/.7)**.5*.4,g)
def shutter(t,g=.5): fx(t,nz(.03,1500,8000),g);fx(t+.07,nz(.04,1200,7000),g*.8);fx(t+.01,nz(.35,3000,9000,.3)*np.exp(-tt(.35)*9),g*.3)
def spk(t,d,g=.25):
    for q in np.arange(t,t+d,.07): (R.random()>.35) and fx(q,nz(.02,2500,9000),g*R.uniform(.3,1),R.uniform(-.7,.7))
def slurp(t,g=.3): fx(t,filt(nz(.3,300,1600)*(.6+.4*np.sin(2*np.pi*28*tt(.3))),200,2000),g)
def cracks(t,d,g=.25):
    for q in np.arange(t,t+d,.06): (R.random()>.5) and fx(q,nz(.012,900,5000),g*R.uniform(.2,1),R.uniform(-.3,.3))
def drop(t,g=.25): slide(t,0,.45,g)
ELF=lambda t,g=.3:(fx(t,lib(871),g))
def tr(t,k): (Wh(t,.4,.6),fx(t-.28,nz(.55,300,1500),.2)) if k=='w' else (fx(t-.45,pop(620,140,.42,1.2),.16),fx(t+.05,pop(160,640,.38,1.2),.16))
def ticks(t,d,r=.5,g=.2): [fx(q,pop(1900 if i%2 else 2300,1500,.025),g) for i,q in enumerate(np.arange(t,t+d,r))]
def horn(t,d=1.6,g=.3,f=98):
    u=tt(d);x=sum(np.sin(2*np.pi*f*r*k*u*(1+.002*j))/k**1.1 for j,r in enumerate((1,1.26,1.5)) for k in range(1,9));fx(t,x/abs(x).max()*np.minimum(1,u/.12)*np.minimum(1,(d-u)/.3)+.05*nz(d,300,3000)[:len(u)],g)
def sea(a,b,g=.05,lo=200,hi=1800):
    n=int((b-a)*sr);u=np.arange(n)/sr
    for c in (0,1): x=filt(R.normal(0,1,n),lo,hi,1);x/=x.std()*3;x*=.35+.65*np.sin(2*np.pi*.17*u+c*.9)**2;x*=np.minimum(1,u/.25)*np.minimum(1,(b-a-u)/.25);i=int(a*sr);F[c,i:i+n]+=x[:max(0,N-i)]*g*2
def gul(t,g=.07,p=0):
    for i in range(R.integers(2,4)): u=tt(.28);f=1500-520*u/.28+260*np.sin(np.pi*u/.28);ph=2*np.pi*np.cumsum(f)/sr;fx(t+i*.33,(np.sin(ph)+.5*np.sin(2*ph)+.25*np.sin(3*ph))*np.sin(np.pi*u/.28)**.7,g*(1-.2*i),p)
def creak(t,d=.8,g=.2,f=70):
    u=tt(d);x=np.zeros(len(u));q=0
    while q<d-.02: i=int(q*sr);k=min(len(x)-i,200);x[i:i+k]+=np.exp(-np.arange(k)/22)*R.uniform(.5,1);q+=1/(f*(1+.9*np.sin(np.pi*q/d))*R.uniform(.85,1.15))
    x=filt(x,250,2600,2);fx(t,x/abs(x).max()*np.sin(np.pi*u/d)**.5,g)
def splash(t,g=.3,d=.9): u=tt(d);x=filt(R.normal(0,1,len(u)),350,5200,1);fx(t,x/abs(x).max()*np.minimum(1,u/.015)*np.exp(-u*5),g);[fx(t+.12+i*.07,pop(500+R.integers(0,500),1300,.05),g*.25,R.uniform(-.5,.5)) for i in range(5)]
def clang(t,g=.4): u=tt(1.5);fx(t,sum(a*np.sin(2*np.pi*f*u)*np.exp(-u*k) for f,a,k in ((187,.8,4),(341,.7,5),(522,.6,5),(803,.5,7),(1337,.4,9),(2210,.3,13)))/2,g);fx(t,nz(.05,500,5000),g*.6)
def crunch(t,g=.8,d=1.3): fx(t,bigd(),g*1.1);fx(t,lib(3141,0,1,.4),g*.55);u=tt(d);x=filt(R.normal(0,1,len(u)),90,2600,1);fx(t,x/abs(x).max()*np.exp(-u*3.2)*(.6+.4*(np.sin(2*np.pi*19*u)>0)),g*.55);clang(t+.04,g*.35)
def morse(t,s,g=.09,f=740,un=.07):
    for c in s:
        if c==' ': t+=un*3;continue
        d=un*(3 if c=='-' else 1);u=tt(d);fx(t,(np.sin(2*np.pi*f*u)+.25*np.sin(2*np.pi*2*f*u))*np.minimum(1,u/.005)*np.minimum(1,(d-u)/.005),g);t+=d+un
    return t
def tink(t,g=.3): u=tt(.7);fx(t,sum(a*np.sin(2*np.pi*f*u)*np.exp(-u*k) for f,a,k in ((2480,.7,10),(3920,.5,13),(6150,.35,18))),g);fx(t,nz(.01,2000,9000),g*.4)
def lock(t,g=.45): fx(t,lib(187,0,.9,.3),g*.6);fx(t+.08,pop(1700,900,.03),g);fx(t+.16,nz(.03,1200,7000),g*.7)
def shovel(t,g=.2,p=0): u=tt(.3);fx(t,filt(nz(.3,900,6000,.6),900,6000)*np.exp(-u*6),g,p);fx(t+.24,lib(400,0,.4,.2),g*.7,p)
def papers(a,b,g=.09,r=.13):
    for q in np.arange(a,b,r): fx(q+R.uniform(0,.05),nz(.1,1800,8000),g*R.uniform(.5,1),R.uniform(-.6,.6))
def fire(a,b,g=.18): cracks(a,b-a,g);sea(a,b,g*.35,60,500)
def wat(a,b,g=.09): # chlupot w korytarzu
    sea(a,b,g*.7,150,900)
    for q in np.arange(a+.2,b-.3,.42): fx(q,pop(R.integers(260,520),R.integers(600,900),.09,2),g*R.uniform(.4,1.2),R.uniform(-.7,.7))
def heart(a,b,r=.85,g=.5): [fx(q,lib(498,0,.8,.3),g) for q in np.arange(a,b,r)]
def snore(t,g=.12): u=tt(.9);fx(t,filt(nz(.9,90,700)*(.5+.5*np.sin(2*np.pi*27*u)),90,800),g)
def gasp(t,g=.25): fx(t,lib(967),g)
def cheer(t,d=2.5,g=.2,a=0): fx(t,lib(462,a,d,.9),g)
def groan(t,d=2.5,g=.3): u=tt(d);f=58+14*np.sin(2*np.pi*.5*u+1)+5*np.sin(2*np.pi*1.7*u);ph=2*np.pi*np.cumsum(f)/sr;x=sum(np.sin(k*ph+np.sin(ph*.5))/k for k in range(1,9));fx(t,filt(x,50,900)/3*np.sin(np.pi*u/d),g);creak(t+.3,d*.6,g*.45,45)
def steam(t,d=.8,g=.15): u=tt(d);fx(t,nz(d,1800,9000,.4)*np.exp(-u*2),g)
def ha(t,g=.09):
    for q,f in enumerate((190,240,165,215)): [fx(t+q*.13+i*.17,filt(sum(np.sin(2*np.pi*f*k*tt(.12))/k for k in range(1,8))*np.sin(np.pi*tt(.12)/.12),300,1800),g,(-1)**q*.5) for i in range(7)]
def sfx():
    for l,k in [('a3','w'),('a5','w'),('a7','i'),('b1','w'),('c1','w'),('c7','w'),('d1','w'),('d3','i'),('e1','w'),('f1','w'),('g4','w'),('h1','w'),('i4','i'),('i8','i'),('j3','w'),('l1','i')]: tr(H(l),k)
    # HOOK
    snore(.15,.13);Boing(1.25,.3);fx(1.3,lib(2814,0,.4,.1),.10);gasp(H('a1',1)+.12,.3);Wh(H('a1',1),.35,.3);snore(H('a1',1)+1.3,.08)
    t=H('a2');Tap(t+.05,.3);Buzz(W('a2','no')-.02,.35);t=H('a2',1);Wh(t+.05,.3);Pop(t+.8,.35,520);Ding(W('a2','seven')+.1,.12);t=H('a2',2);slurp(W('a2','eating'),.3);[fx(W('a2','eating')+.05+i*.24,nz(.07,700,4500),.22) for i in range(5)]
    t=H('a3');horn(t+.1,1.7,.3);sea(t,H('a3',1),.08);gul(t+.5,.06,-.5);gul(t+1.5,.05,.5);crowd(1.9,.14,H('a3',1),seed=2);[fx(H('a3',1)+.4+i*.45,bell(98,.5),.05) for i in range(3)];crowd(2.7,.12,H('a3',2),seed=3);cheer(H('a3',2)+.2,2.4,.09)
    t=H('a4');steps(t,t+1,.3,.12);drop(H('a4',1)+.0,.14);Pop(H('a4',1)+.6,.3,300);gasp(H('a4',1)+1.65,.35)
    t=H('a5');[(Pop(t+.18+i*.12,.35,300+i*60),Tap(t+.2+i*.12,.2)) for i in range(4)];t=H('a5',1);ticks(t+.2,3.6,.4,.12);[Pop(W('a5',w)-.05,.35,f) for w,f in (('four',340),('eleven',400),('forty',460))];crunch(t+4.2,.75)
    slide(H('a6')+.4,0,1.6,.1);heart(H('a6')+.5,H('a6')+3.4,.95,.4);t=H('a7');Th(t+.15,.8);Th(t+.7,1);horn(t+.9,1.9,.3);sea(t,H('a8'),.06)
    t=H('a8');[Pop(t+.1+i*.045,.07,300+i*14,R.uniform(-.7,.7)) for i in range(26)];ticks(t+1,1.5,.07,.08);crowd(4.2,.1,t+.2,seed=4);t=H('a8',1);fx(t+1.8,pop(300,70,1.3,1.4),.45);Th(t+1.85,.7);gasp(t+2.0,.18);t=H('a8',2);Th(t+.2,.9);Ding(t+.35,.2);cheer(t+.3,1.5,.09)
    # B
    t=H('b1');horn(t+.05,1.2,.15);crowd(3,.12,t,seed=6);gul(t+1.2,.05);t=H('b1',1);Tap(t+.8,.3);Buzz(t+.95,.2);t=H('b2');ticks(t,1.2,.25,.18);steps(t+.2,H('b2',1),.17,.18);t=H('b2',1);Wh(t+.3,.3);creak(t+.5,.9,.25,60);t=H('b2',2);creak(t+.4,1.4,.25,50);sea(t,H('b3'),.06);[Pop(t+.8+i*.5,.35,360+i*80) for i in range(2)];Th(t+2.1,.5)
    t=H('b3');horn(t+.05,1.4,.25);sea(t,H('b4'),.08);creak(W('b3','rope'),1.9,.38,85);t=H('b3',1);creak(t+.1,1.4,.3,35);splash(t+.7,.25);Pop(t+1,.4,280);horn(t+2.1,1.3,.2,150)
    t=H('b4');papers(t,t+.35,.22,.08);Wh(t+.05,.35);Th(t+.8,.6);fx(t+.85,lib(2182,0,.3,.1),.2);t=H('b4',1);slurp(t+.5,.45);slurp(t+.9,.35);sea(t,H('b5'),.09);creak(t+1.6,1.2,.22,40);horn(t+2.2,1.2,.16,150);t=H('b4',2);Wh(t+.7,.4,1.1);gasp(t+1.1,.2);gul(t+1.7,.05)
    t=H('b5');crowd(3.2,.14,t,seed=7);ticks(t+.2,1,.12,.13);Th(t+1.2,.8);t=H('b5',1);cheer(t+.1,2.5,.24);[Pop(t+.2+i*.2,.2,500+i*60,(-1)**i*.5) for i in range(6)]
    t=H('b6');fx(t,lib(2903,0,.0+.4,.3),.0);[fx(t+.15+i*.11,nz(.06,1500,6000),.16) for i in range(14)];[Tap(t+.15+i*.45,.25) for i in range(4)];slide(t+1.6,0,.7,.16)
    t=H('b7');ticks(t+.4,4.7,.5,.1);sea(t,t+6,.04);crunch(t+5.5,.8);t=H('b8',1);papers(t,t+.2,.2,.07);fx(t+.45,nz(.5,2500,8000),.10);fx(t+1.7,lib(2182,0,.35,.1),.45);Th(t+1.7,.6)
    # C
    t=H('c1');steps(t,t+3.2,.36,.13);t=H('c2');slide(t+1.9,0,1,.2);Pop(W('c2','dinner')-.05,.3);t=H('c2',1);clang(t+.05,.35);lock(t+.9,.25);donk(t+1.6,.0)
    t=H('c3');ELF(t+.02,.35);fx(t+.1,bell(91,1.4),.2);t=H('c3',1);steps(t,t+3.4,.34,.13);[fx(t+.3+i*.34,bell(96+(i%3),.35),.045) for i in range(9)];Pop(t+1,.3)
    t=H('c4');crowd(2,.16,t,300,1600,8);t=H('c4',1);splash(t+.1,.35);wat(t,H('c4',2),.2);t=H('c4',2);[creak(t+.1+i*.46,.3,.22,90) for i in range(4)];Pop(t+.8,.35);bleat(t+1.15,.2);Boing(t+1.5,.15);t=H('c4',3);[fx(t+.2+i*.23,pop(400+R.integers(0,500),1100,.06),.13,R.uniform(-.5,.5)) for i in range(17)];Th(t+1.5,.6);crowd(2.8,.12,t+1.6,seed=9)
    t=H('c5');steps(t,t+1.8,.34,.12);Pop(t+.8,.35,600);t=H('c5',1);Wh(t+.05,.3);Pop(W('c5','violet')-.02,.4);Pop(W('c5','stewardess')-.05,.3,520);t=H('c5',2);sea(t,H('c6'),.08);horn(t+.1,1.3,.2);crunch(t+2.1,1);t=H('c6');ELF(t+.75,.35);Th(t+.8,.45)
    t=H('c7');crowd(4,.13,t,300,1600,10);steps(t+.2,t+2.2,.36,.1);t=H('c7',2);Wh(t,.3);Th(t+.4,.6);sea(t,H('c8'),.06);crowd(3,.10,H('c8'),300,1600,11);t=H('c9');Pop(t+.5,.35,560);t=H('c9',1);ha(t+.05,.10);ha(t+.9,.09);cheer(t+.1,2.2,.05,3)
    t=H('c10');Wh(t+.3,.3);fx(t+.7,lib(2182,0,.25,.1),.2);t=H('c10',1);papers(t,t+.25,.25,.07);[Pop(W('c10',w)-.05,.3,f) for w,f in (('biggest',320),('iceberg',380),('april',440),('lifeboats',500))];t=H('c10',2);Th(t+.05,1);fx(t+.1,bell(50,2.4),.4);t=H('c11');Th(t+.05,.4);Th(W('c11','fourteen')-.1,.6);meow(t+3.5,.12)
    t=H('c12');crowd(4.5,.11,t,300,1600,12);papers(t+.3,t+1.6,.14,.3);Pop(t+2.3,.35);ha(t+3.1,.06);t=H('c13');[fx(t+.35+i*.62,bigd(),.45) for i in range(3)];steps(t+.35,t+2.0,.62,.3);Pop(t+2,.45,220)
    # D
    t=H('d1');slide(t+.1,1,.4,.15);steps(t,t+1.7,.2,.16);t=H('d1',1);fx(t+.12,lib(189,0,.9,.3),.3);Th(t+.45,.9);lock(t+.6,.4);[Th(t+1.12+i*.09,.13+.1*R.random()) for i in range(16)];fx(t+1.15,lib(400,0,1.6,.6),.3);Th(t+1.55,.6)
    t=H('d2');ticks(t+.1,1.3,.25,.16);t=H('d2',1);tink(t+.2,.12);tink(t+.42,.12);lock(t+.7,.75);t=H('d2',2);fx(t,lib(195,0,1.4,.4),.4)
    t=H('d3');Pop(t+.3,.4);Pop(t+1.3,.3,480);Pop(t+2.2,.3,540);[Boing(t+.9+i*.8,.05) for i in range(3)];t=H('d3',1);[(tink(t+.18+i*.75,.13),lock(t+.3+i*.75,.3),fx(t+.36+i*.75,lib(195,.1,.4,.2),.15)) for i in range(4)]
    crowd(2.7,.06,H('d4'),seed=13);t=H('d4',1);Wh(t+2.05,.2);creak(t+2.2,2.0,.12,40);t=H('d5');[fx(t+3.4+i*.5,pop(160,50,.6,2),.5) for i in range(2)];[fx(t+3.4+i*.5,nz(.4,300,2500),.10) for i in range(2)];heart(t+4.6,t+6.8,1.0,.35)
    t=H('d6');ELF(t+2.0,.16);t=H('d7');drop(t+.4,.14);gasp(t+.7,.12)
    # E
    t=H('e1');sea(t,H('e2'),.09);horn(t+.1,1.1,.14);Pop(t+1.2,.35);slide(t+1.6,0,1.5,.14)
    a,b=H('e2'),H('e4',1);fire(a,b,.10);[shovel(q,.2,(-1)**i*.5) for i,q in enumerate(np.arange(a+.3,b-.4,.54))];[steam(q,.8,.11) for q in np.arange(a+1.6,b-.5,3.1)];Th(a+1.2,.6);t=H('e2',1);ticks(t+.8,1.3,.07,.10);Th(t+2.2,.4);Pop(H('e3')+.6,.4);Pop(H('e3',1)+.7,.35,560);cheer(H('e3',1)+1.6,1.7,.13)
    t=H('e4',1);fire(t,H('e5'),.42);Wh(t+.05,.45,.6);Th(t+1.6,.8);t=H('e5');sea(t,H('e6'),.08);fire(t,H('e6'),.14);[Pop(t+.8+i*.6,.28,330+i*50) for i in range(4)];fx(t+3.1,lib(2182,0,.3,.1),.25)
    a,b=H('e6'),H('e7',1);fire(a,b,.18);Pop(a+1.4,.35);q=H('e6',1);i=0
    while q<b-.2: shovel(q,.24,(-1)**i*.5);q+=max(.17,.5-.045*i);i+=1
    t=H('e7',1);horn(t+.1,1,.25,120);Th(t+.3,.9);steam(t+.2,1.6,.2);sea(t,H('f1'),.13);slide(t+.5,1,1.8,.12)
    # F
    a=H('f1');fx(a,nz(3.9,200,900,.2),.08);Pop(a+.6,.0);t=H('f2');crowd(2.5,.12,t,seed=14);steps(t+.2,t+2.5,.4,.12);Pop(t+1.2,.35);t=H('f2',1);Wh(t+1.1,.2);tink(t+1.25,.2);tink(t+1.4,.15);meow(t+2.1,.14);gul(t+.3,.05)
    t=H('f3');crowd(3,.11,t,300,1600,15);Wh(t+.9,.35,.3);Pop(t+1.1,.35,600);gasp(t+1.6,.22);t=H('f3',1);fx(t,nz(3.5,250,1100,.3),.14);[creak(t+.1+i*.3,.18,.18,80) for i in range(11)];Pop(t+1.4,.4,260)
    t=H('f4');fx(t,nz(H('f5')-t,200,900,.2),.10);ELF(t+.9,.3);t=H('f4',1);Wh(W('f4','left')-.15,.3);Wh(W('f4','right')-.15,.3);Pop(H('f4',2)+.3,.4,560);t=H('f5');crowd(3.2,.14,t,300,1600,16);Tap(t+.05,.3);fx(t+1.2,pop(1320,1320,.07,1),.14);fx(t+1.32,pop(1760,1760,.09,1),.14);[slurp(t+1.8+i*.5,.12) for i in range(2)]
    t=H('f6');[(Pop(W('f6',w)-.1,.3,f),Buzz(W('f6',w)+.05,.07)) for w,f in (('moon',420),('wind',380),('waves',340))];t=H('f6',1);fx(t,filt(nz(4.7,50,260,.3),50,260),.3);t=H('f7');fx(t,nz(3.3,200,900,.3),.09);[creak(t+.4+i*.5,.12,.12,120) for i in range(3)]
    # G
    t=H('g1');Th(t+.1,1);fx(t+.1,bell(50,2.6),.4);fx(t+1.1,bell(50,2),.25);sea(t,H('g2'),.08)
    t=H('g2');sea(t,H('g3'),.05);morse(t+.2,'.. -.-. .  .. -.-. .',.06,.0+620,.055);[(Pop(W('g2','ice',i)-.05,.4,420+i*70),morse(W('g2','ice',i)+.35,'.. -.-. .',.07,700+i*60,.045)) for i in range(3)];[Pop(W('g2','seven')-.5+i*.13,.2,380+i*40) for i in range(7)];Th(W('g2','warnings'),.6)
    t=H('g3');papers(t+.1,t+.4,.12,.1);Pop(t+.6,.35);t=H('g3',1);horn(t+.05,1.2,.22);sea(t,H('g4'),.1);Pop(t+.5,.35);Wh(t+1.5,.25,1)
    t=H('g4');morse(t+.2,'-.-. --.- -..   -- --. -.-- ... --- ... '.replace('... --- ...','.-.. ...'),.065,680,.06);morse(t+2.6,'-- .- .-. -.-. --- -. ..',.05,820,.05);t=H('g4',1);[(Pop(t+.2+i*.6,.35,360+i*70),papers(t+.2+i*.6,t+.4+i*.6,.14,.07)) for i in range(3)]
    t=H('g5');steam(t+.2,.9,.16);spk(t+.2,1.1,.2);t=H('g5',1);papers(t+.2,t+3.4,.14,.1);ticks(t+.8,3,.09,.06);snore(t+3.3,.14);snore(t+4.3,.12)
    t=H('g6');fx(t,nz(3.9,200,800,.3),.08);morse(t+.6,'-- --. -.--  -- .-- .-..',.10,560,.07);Pop(t+1.6,.35);t=H('g6',1);morse(t+.05,'... .- -.--  --- .-.. -..  -- .- -.',.07,560,.055);Pop(t+.6,.3)
    t=H('g7');Th(t+.1,1.1);Buzz(t+.2,.4);Th(t+1.8,.9);papers(t+.1,t+.7,.2,.07);t=H('g8');papers(t,t+.2,.2,.07);fx(t+.5,lib(2182,0,.35,.1),.5);meow(t+1.9,.12)
    t=H('g9');[Pop(W('g9',w)-.08,.38,f) for w,f in (('button',340),('ship',420),('everybody',500))];t=H('g9',1);Wh(t+.1,.55,.8);papers(t,t+2.3,.24,.07);Th(t+1.6,.6);slide(t+.2,1,.8,.18);t=H('g9',2);Tap(t+.3,.45);fx(t+1.6,pop(500,120,.8,1.5),.3);t=H('g10');[fx(t+1.8+i*.35,pop(1250,1250,.05,1),.08) for i in range(3)];[Pop(t+.2+i*.25,.16,300+i*50) for i in range(3)];fx(t+1.75,lib(473,0,1.4,.5),.0)
    t=H('g11');morse(t+.02,'.--. ---',.12,560,.045);Pop(t+.5,.5,240);Boing(W('g11','potato')+.1,.3);[Th(t+1.1+i*.13,.14) for i in range(9)]
    t=H('g12');ticks(t+.2,4.6,.5,.12);snore(t+1.4,.05);fx(t+3.1,nz(.12,400,3000),.2);fx(t+3.45,lib(2182,0,.25,.1),.22);steps(t+3.9,t+4.9,.4,.14);t=H('g12',1);fx(t+.8,pop(1800,700,.05),.6);fx(t+.84,pop(120,50,.7,2),.4);snore(t+1.3,.14)
    # H
    t=H('h1');ticks(t,4,.25,.15);steps(t+.1,t+4,.17,.16);Ding(t+2,.25);t=H('h2');crowd(2.6,.12,t,seed=17);[fx(t+.35+i*.24,lib(2182,0,.25,.1),.32) for i in range(3)];Pop(t+3,.3);sea(t+3,H('h3'),.03)
    t=H('h3');Wh(t+.8,.35,.8);crunch(t+.9,1.15);groan(t+1.4,1.4,.2);Ding(t+3,.28);cheer(t+3,1.1,.10);t=H('h4');creak(t+.3,1.2,.3,45);Th(t+1,.9);[fx(t+1.4+i*.18,nz(.09,600,5000),.35) for i in range(6)]
    t=H('h5');Pop(t+1,.35);Ding(t+1.6,.14);[Tap(t+1.75+i*.15,.16) for i in range(4)];Buzz(t+2.5,.25);t=H('h5',1);Th(t+.05,1.2);creak(t+.3,1,.2,50)
    t=H('h6');steps(t,H('h6',2),.16,.2);Wh(t+.7,.4);Pop(t+.9,.3,220);Wh(H('h6',1)+.7,.4);t=H('h6',2);[ (fx(t+.9+i*.6,bell(79,2.4),.6),fx(t+.9+i*.6,bell(86,1.6),.25)) for i in range(3)]
    t=H('h7');Th(t+.1,1.2);fx(t,filt(nz(2.6,40,240,.3),40,240),.5);fx(t+1.0,pop(80,42,1.6,1.4),.6)
    t=H('h8');creak(t+.2,2.0,.32,60);sea(t,H('h9'),.10,120,900);creak(t+3,2.6,.34,70);[Th(t+2.6+i*.55,.35) for i in range(5)];steps(t+2.4,t+4.6,.18,.15);heart(H('h9'),H('h11'),.8,.55);[snore(H('h9',1)+.1+i*1.2,.13) for i in range(2)];shutter(H('h10')+.05,.6);fx(H('h10')+.6,filt(nz(3.6,100,700,.3),100,700),.06)
    t=H('h11');fx(t+.7,nz(.15,400,2500),.2);[creak(t+.95+i*.22,.2,.3,90+i*12) for i in range(8)];heart(t+.2,t+3,.6,.6);t=H('h12');sea(t,H('i1'),.13);creak(t+.2,2.3,.28,40);T0=t+2.6;fx(T0,bigd(),1.3);groan(T0,1.5,.9);u=tt(1.5);x=filt(R.normal(0,1,len(u)),200,5200,1);fx(T0,x/abs(x).max()*(.55+.45*np.sin(2*np.pi*13*u))*np.sin(np.pi*u/1.5)**.4,.6);[Th(T0+.2+i*.17,.4) for i in range(6)];splash(T0+.5,.35)
    # I
    t=H('i1');crowd(3,.10,t,300,1600,18);fx(t+.3,pop(60,45,1,1.5),.4);t=H('i1',1);u=tt(1.8);fx(t,np.sin(2*np.pi*1960*u)*(.5+.5*np.sin(2*np.pi*9*u))*np.exp(-u*1.6)*.5+np.sin(2*np.pi*3110*u)*np.exp(-u*3)*.2,.13);[tink(t+.1+i*.12,.06) for i in range(6)];Pop(t+1.5,.3,300)
    t=H('i2');wat(t,H('i2',1),.28);sea(t,H('i2',1),.16,150,1800);[splash(t+.35+i*.36,.24) for i in range(6)];Buzz(t+.85,.25);Th(t+2.6,.7);groan(t+2.8,2.2,.3);t=H('i2',1);ticks(t+.1,4,.25,.22);Th(t+1.7,.9);fx(t+1.7,bell(50,2.4),.35)
    t=H('i3',1);Wh(t+.55,.35);fx(t+.65,nz(.25,1500,7000),.3);fx(t+.85,nz(.25,1500,7000),.25);Pop(W('i3','ship',1) if 0 else t+1.4,.3);t=H('i4');[Pop(t+.1+i*.07,.13,300+i*20,R.uniform(-.7,.7)) for i in range(20)];Pop(t+1.4,.3);ticks(t+2,1.3,.07,.08);sea(t,H('i5'),.08);t=H('i4',1);Th(t+1.8,.9)
    t=H('i5');crowd(3.6,.14,t,seed=19);Ding(W('i5','fill'),.2);t=H('i6');Pop(t+.8,.35);crowd(1.6,.13,t,300,1600,20);t=H('i6',1);crowd(3.5,.09,t,300,1600,21);t=H('i6',2);fx(t,nz(4.2,150,900,.3),.18);creak(t+.3,2.6,.26,55);Th(t+.8,.7);Buzz(t+.85,.25)
    t=H('i7');crowd(5,.14,t,seed=22);ticks(t+.8,2.4,.1,.10);creak(t+3.2,1.4,.2,50);t=H('i8');Wh(t+.2,.3);[tink(t+.35+i*.18,.10) for i in range(2)];Pop(t+1.2,.4);Pop(t+2.8,.35,560);crowd(3.3,.22,H('i8',1)+.2,seed=23);[Pop(H('i8',1)+1.1+i*.16,.18,330+i*45,R.uniform(-.5,.5)) for i in range(12)]
    t=H('i9');Th(t+.02,.9);Ding(t+.05,.32);cheer(t+.1,2.2,.22);t=H('i10');crowd(4.6,.15,t,seed=24);[Tap(q,.10) for q in np.arange(t+1,t+4.2,.085)];Ding(t+4.3,.24);t=H('i10',1);Th(t+.1,.8);sea(t,H('i11'),.1);cheer(t+.1,1.8,.13)
    t=H('i11');Th(t+.85,1);gasp(t+1.0,.3);t=H('i11',1);[Pop(t+1.3+i*.4,.3,300+i*50) for i in range(4)];t=H('i12');groan(t+1.4,2.6,.45);[fx(t+2.2+i*.2,lib(3157,0,.3,.1),.10) for i in range(4)];Pop(H('i12',1)+.1,.4,220);crowd(2,.08,H('i12',1),seed=25)
    # J
    t=H('j1');crowd(3.4,.18,t,seed=26);steps(t,t+3.3,.2,.12);Pop(t+.9,.3);t=H('j1',1);fx(t+.8,pop(420,140,1,1.4),.25);t=H('j2');Th(t+.05,1.1);heart(t+.5,t+2.2,.75,.6)
    t=H('j3');slide(t+.5,0,2.8,.12);wat(t+1.5,H('j3',1),.2);t=H('j3',1);[Pop(t+.1+i*.35,.25,420-i*30) for i in range(4)];crowd(3.2,.13,H('j3',2),seed=27);[Pop(H('j3',2)+.4+i*.4,.2,380+i*40) for i in range(3)]
    t=H('j4');crowd(2.3,.3,t,seed=28);steps(t,t+2.2,.11,.2);t=H('j4',1);crowd(2.4,.2,t,seed=29);steps(t,t+2.4,.16,.24);Wh(t+.5,.4);Wh(t+1.4,.4)
    t=H('j5');steps(t,t+1.1,.17,.22);splash(t+1.25,.32);wat(t,H('j6'),.22);sea(t,H('j6'),.12,150,1600);t=H('j5',1);fx(t+.1,bell(98,1.4),.18);[fx(t+.3+i*.12,pop(2300+i*180,2200+i*180,.05,2),.06) for i in range(6)];t=H('j5',2);splash(t+.1,.3);splash(W('j5','right')-.1,.3);Wh(W('j5','right')-.1,.3);t=H('j5',3);clang(Se('j5')+.02,1);clang(Se('j5')+.5,.5)
    t=H('j6');wat(t,H('j8',2),.16);[spk(t+.4+i*.93,.12,.35) for i in range(5)];fx(t,sum(np.sin(2*np.pi*60*k*tt(4.8))/k for k in (1,2,3,5))*np.sin(np.linspace(0,np.pi,len(tt(4.8))))**.4*.4,.12);groan(t+2.6,2.2,.3)
    t=H('j7');[tink(t+.62*(i+1),.10 if t+.62*(i+1)<Se('j7')+.05 else .34) for i in range(7)];t=H('j8');tink(t-.35,.25);lock(t+.05,.8);fx(t+.2,lib(195,0,1.3,.4),.45);clang(t+.75,.2);t=H('j8',1);crowd(4.6,.17,t,seed=30);t=H('j8',2);[(lock(t+.12+i*.3,.35),Tap(t+.2+i*.3,.3)) for i in range(7)];wat(H('j9'),H('j9',1),.12);Pop(H('j9')+.5,.25);Ding(H('j9',1)+.1,.28);shutter(H('j9',2)+.05,.4);[fx(H('j9',2)+.5+i*.4,bell(96,.4),.05) for i in range(6)]
    a=H('j10');steps(a,H('j11'),.1,.2);crowd(H('j11')-a,.26,a,seed=31);[clang(a+.15+i*.2,.13) for i in range(4)];splash(H('j10',1)+.15,.45);bleat(H('j10',2)+.15,.35);creak(H('j10',2)+.3,.5,.25,90);cheer(H('j10',3)+.1,2.6,.22)
    t=H('j11');creak(t+.1,1.6,.22,60);splash(t+1.3,.4);sea(t,H('j12'),.1);[(Th(W('j11',w,n)-.05,.8),Ding(W('j11',w,n),.2,84+2*i)) for i,(w,n) in enumerate((('nine',0),('thousand',0),('eleven',0)))];t=H('j12');creak(t+.1,1.3,.2,50);Pop(t+.5,.35);t=H('j12',1);Th(t+.8,.7);Ding(t+.85,.18)
    sea(H('j12'),H('k1'),.06);Pop(H('j13',1)+2.1,.25,560);groan(H('j14')+.3,2.2,.25);steps(H('j14')+.4,H('j14')+1.3,.4,.12);t=H('j15');Th(t+.1,.6);Ding(t+.15,.25);creak(t+2.4,2.2,.22,50);t=H('j16');Pop(t+.3,.3,640);creak(t+.1,1.6,.18,50);Pop(H('j16',1)+.6,.22,400)
    # K
    sea(H('k1'),H('k3'),.06);groan(H('k1')+1.6,2.4,.22);t=H('k2');groan(t+.2,2.1,.45);T1=t+2.35;fx(T1,pop(300,34,1.6,1.3),.8);fx(T1,nz(.12,300,3000),.4);spk(T1-.35,.35,.4);fx(T1+.5,filt(nz(3.0,40,300,.3),40,300),.55);groan(T1+.6,2.7,.55)
    sea(H('k3'),H('k4'),.10);gul(H('k3')+1.5,.03,.5);Pop(H('k3')+.45,.2);t=H('k4');fx(t+.6,pop(300,90,.9,1.2),.14);gasp(H('k4',1)+.15,.3);ticks(H('k4',1)+.8,2.2,.5,.10);t=H('k5');Tap(t+.2,.3);[Tap(W('k5','search')+i*.11,.16) for i in range(5)];Ding(W('k5','there'),.16);meow(t+3.3,.08);Pop(W('k5','hundred')-.02,.35);Ding(W('k5','hundred')+.05,.2);tink(H('k6')+.35,.3);ELF(H('k6')+.4,.25)
    # L
    t=H('l1');sea(t,H('l1',1),.07);horn(t+.05,1.4,.18);fx(t+2.2,lib(2182,0,.35,.1),.5);t=H('l1',1);Th(W('l1','time')-.05,.8);Th(W('l1','seats')-.05,1);crowd(4.4,.08,t,seed=32);t=H('l2');[Pop(t+.1+i*.07,.13,320+i*25,R.uniform(-.6,.6)) for i in range(14)];Ding(t+1.2,.22);t=H('l2',1);morse(t+.2,'... --- ...',.09,680,.075);Pop(t+1.25,.35)
    t=H('l3');Tap(t+1.5,.3);Wh(t+1.7,.15);snore(t+2.3,.14);snore(t+3.4,.13);purr(t+1.9,2.4,.10);t=H('l4');Boing(t+1.05,.35);gasp(t+2.05,.3);t=H('l5');Th(t+.1,1);horn(t+.3,1.7,.32);sea(t,H('l5',1),.09);Pop(t+1.6,.35);gul(t+2.3,.05);t=H('l5',1);fx(t+.4,nz(.35,900,5000),.16);fx(t+1.1,nz(.3,900,5000),.14);t=H('l6');gasp(t+.5,.18);Pop(t+1.9,.35,560);Boing(t+3.0,.18);fx(Se('l6')+.0,lib(2182,0,.3,.1),.2)
MODE=sys.argv[1] if len(sys.argv)>1 else ''
if MODE=='m': music();np.save(S+'M.npy',M.astype(np.float32));sys.exit()
if MODE=='f': sfx();np.save(S+'F.npy',F.astype(np.float32));sys.exit()
M=np.load(S+'M.npy').astype(float);F=np.load(S+'F.npy').astype(float)
# ===== MIKS =====
ir=R.normal(0,1,(2,int(1.3*sr)))*np.exp(-np.arange(int(1.3*sr))/sr*5.2);ir=np.stack([filt(q,250,5200) for q in ir]);ir/=np.sqrt((ir**2).sum(1))[:,None]
def rev(x,w): 
    n=1<<int(np.ceil(np.log2(N+ir.shape[1])));return x+w*np.stack([irfft(rfft(x[c],n)*rfft(ir[c],n),n)[:N] for c in (0,1)])
def rms(x): a=x[np.abs(x)>1e-3];return np.sqrt((a**2).mean())
v=filt(V,75);v*=.13/rms(v[np.abs(v)>.02] if 1 else v)
w=int(.05*sr);env=np.sqrt(np.convolve(v**2,np.ones(w)/w,'same'));sp=np.clip(env/.045,0,1)
# płynny ducking: szybki atak, wolny powrót
k=int(.01*sr);s=sp[::k];o=np.zeros(len(s));g=0
for i,q in enumerate(s): g=q if q>g else g+(q-g)*.035;o[i]=g
la=int(.08*sr);sc=np.interp(np.arange(N)+la,np.arange(len(s))*k,o)
m_=rev(M,.16);m_=np.stack([filt(q,45,11000) for q in m_]);f_=rev(F,.10);f_=np.stack([filt(q,38) for q in f_])
m_*=.31;f_*=.42
def lim(x,c): e=np.abs(x).max(0);e=np.maximum.reduceat(e,np.arange(0,N,441));e=np.interp(np.arange(N),np.arange(len(e))*441,np.maximum(np.maximum(e,np.roll(e,1)),np.roll(e,-1)));return x*np.minimum(1,c/np.maximum(e,1e-6))**.8
f_=lim(f_,.42);m_=lim(m_,.30)
MD=.67
# tło otoczenia: wiatr w dzień, świerszcze w nocy, pogłos sali/świątyni; żeby cisza nie była cyfrowo martwa
AMB=np.zeros((2,N))
def bed(a,b,lo,hi,g,cr=0):
    n=int((b-a)*sr);u=np.arange(n)/sr
    for c in (0,1):
        x=filt(R.normal(0,1,n),lo,hi,2);x/=x.std();x*=.75+.25*np.sin(2*np.pi*.09*u+c+a)
        if cr: x=x*.6+cr*np.sin(2*np.pi*(4150+c*130)*u)*(np.sin(2*np.pi*31*u)>0)*(np.sin(2*np.pi*.8*u+c)>.2)
        x*=np.minimum(1,u/.4)*np.minimum(1,(b-a-u)/.4);AMB[c,int(a*sr):int(a*sr)+n]+=x[:N-int(a*sr)]*g
SEA=(120,900,.0030);IN=(60,340,.0026);NI=(100,520,.0022);BO=(45,240,.0055)
_bd={'a':IN,'b':SEA,'c':IN,'d':IN,'e':BO,'f':NI,'g':IN,'h':NI,'i':NI,'j':NI,'k':NI,'l':IN};_k=[c for c in 'abcdefghijkl'];_s=[H(c+'1') for c in _k]+[T['dur']]
for c,a,b in zip(_k,_s,_s[1:]): bed(max(0,a-.2),min(b+.2,N/sr),*_bd[c])
y=AMB+v+m_*(1-MD*sc)+f_*(1-.62*sc)
if __name__=='__main__':
    np.savez(S+'stems.npz',v=v.astype(np.float32),m=(m_*(1-MD*sc)).astype(np.float32),f=(f_*(1-.62*sc)).astype(np.float32))
    def sv(n,x): x=np.clip(x,-1,1);w=wave.open(S+n,'w');w.setparams((2,2,sr,0,'NONE',''));w.writeframes((x.T*32700).astype('<i2').tobytes())
    sv('mix0.wav',y*.8)
