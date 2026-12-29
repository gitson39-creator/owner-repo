# Muzyka (własna synteza), efekty (synteza + narzedzia/sfx) i miks z lektorem -> mix.wav + stemy
def wczytaj():
    import json
    J=json.load(open('times.json'));return dict(dur=J['dur'],seg={l['id']:[l['a'],l['e']] for l in J['L']},words=[[w[0],w[1],e,l['id']] for l in J['L'] for w,e in zip(l['w'],l['we'])])
import numpy as np,json,subprocess,wave,sys
from numpy.fft import rfft,irfft,rfftfreq
S='/tmp/claude-0/s/020109963714/scratchpad/en6v/';LIB='/home/user/owner-repo/narzedzia/sfx/s%d.mp3'
sr=44100;T=wczytaj();N=int(__import__('math').ceil(T['dur']*30-1e-6)/30*sr);R=np.random.default_rng(7)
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
# ===== MUZYKA en6: instrumenty z ../en3/muzyka.py + style epok; motyw CZAPKI (akcje Philip Morris) i kołysanka ŁÓŻKA =====
_sh=json.load(open(S+'shots.json'));_ix={q[1]:i for i,q in enumerate(_sh)}
def H(i): return _sh[_ix[i]][0]
def Ko(i): k=_ix[i]+1;return _sh[k][0] if k<len(_sh) else T['dur']
CZ=[('C',[(79,.5),(76,.5),(79,1),(84,1),(83,1)]),('Am',[(81,.5),(79,.5),(76,1),(72,2)]),('F',[(77,.5),(76,.5),(77,1),(81,1),(79,1)]),('G7',[(79,1),(77,.5),(74,.5),(71,2)]),('C',[(79,.5),(76,.5),(79,1),(84,1),(86,1)]),('Am',[(88,1.5),(86,.5),(84,2)]),('G7',[(83,1),(86,.5),(83,.5),(81,1),(79,1)]),('C',[(84,4)])]
LO=[('C',[(67,1.5),(64,.5),(67,2)]),('F',[(69,1.5),(65,.5),(69,2)]),('C',[(72,1),(71,.5),(69,.5),(67,2)]),('G7',[(65,1),(64,.5),(62,.5),(67,2)]),('C',[(67,1.5),(64,.5),(72,2)]),('Am',[(76,1.5),(74,.5),(72,2)]),('G7',[(71,1),(69,.5),(67,.5),(65,1),(62,1)]),('C',[(60,4)])]
_nora=nora
def mot(seq,*a,**k):
    global NO
    o=NO;NO=seq;_nora(*a,**k);NO=o
czapka=lambda *a,**k:mot(CZ,*a,**k);lozko=lambda *a,**k:mot(LO,*a,**k)
@memo
def snr(): t=tt(.22);x=filt(R.normal(0,1,len(t)),900,9000,2);return x/abs(x).max()*np.exp(-t*20)*.8+.5*np.sin(2*np.pi*190*t)*np.exp(-t*26)
@memo
def gsn(): t=tt(.3);x=filt(R.normal(0,1,len(t)),500,8000,2);return x/abs(x).max()*np.minimum(1,(.3-t)/.03)*(.35+.65*np.exp(-t*14))
@memo
def hh(o=0): t=tt(.22 if o else .06);x=filt(R.normal(0,1,len(t)),6500,14000,2);return x/abs(x).max()*np.exp(-t*(14 if o else 55))
@memo
def bas(n,d): t=tt(d);f=hz(n);x=np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-t*4)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*9);return x/1.5*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.04)*np.exp(-t*1.5)
@memo
def saw(n,d,fc=2200): t=tt(d);x=sum(((hz(n)*(1+q)*t)%1)*2-1 for q in (-.004,0,.0045));x=filt(x,40,fc,2);return x/abs(x).max()*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.05)*np.exp(-t*.8)*.6
@memo
def rho(n,d): t=tt(d);f=hz(n);return (np.sin(2*np.pi*f*t+.9*np.sin(2*np.pi*f*t)*np.exp(-t*3))+.18*np.sin(2*np.pi*f*7*t)*np.exp(-t*16))*np.exp(-t*1.3)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.08)*(1+.12*np.sin(2*np.pi*4.6*t))*.6
@memo
def gtr(n,d,mu=0): t=tt(d);x=sum(np.sin(2*np.pi*hz(n)*k*t+k)/k**.9 for k in range(1,14) if hz(n)*k<7000)*np.exp(-t*(22 if mu else 3.5));x=np.tanh(x*1.3);return x/abs(x).max()*np.minimum(1,t/.002)*np.minimum(1,(d-t)/.02)*(1 if mu else 1+.15*np.sin(2*np.pi*6*t))
B12=['C','C','C','C','F','F','C','C','G7','F','C','G7']
def roll(t0,t1,bpm,g=1,lead=1,k0=0): # rock and roll 1961
    b=60/bpm;t=t0;k=k0;LD=[(76,79,81,79),(84,82,79,76),(79,79,81,84),(81,79,76,72)]
    while t<t1-.15:
        r,tri=CH[B12[k%12]]
        for q in range(8):
            u=t+q*b/2
            if u>t1-.08: break
            add(M,u+J(.002),bas(r+(0,0,4,4,7,7,9,7)[q]-(12 if r>42 else 0)+0,round(b*.46,3)),.55*g,-.05)
            add(M,u+J(.002),gtr(r+12+(7 if q%4<2 else 9),.16,1),.13*g,-.45);add(M,u,hh(),.10*g,.4)
            if q%2==0: [add(M,u+J(.002),pno(n+12,.14),.09*g,.35) for n in tri]
            if q in(0,4,5): add(M,u,doum(),.5*g)
            if q in(2,6): add(M,u,snr(),.24*g,.1)
            if lead and k%2 and q%2==0 and u<t1-.2: add(M,u+J(.003),gtr(LD[k%4][q//2]+(5 if B12[k%12]=='F' else 0),round(b*.8,3)),.17*g,.2)
        t+=4*b;k+=1
def funk(t0,t1,bpm,g=1,lead=1,k0=0): # 1972
    s=60/bpm/4;t=t0;k=k0;BL=[(0,0),(3,0),(6,10),(7,12),(10,7),(12,0),(14,3)]
    while t<t1-.15:
        c=['Am','Am','Dm','Am','F','Em','Am','Am'][k%8];r,tri=CH[c];r=r-12 if r>43 else r
        for q in range(16):
            u=t+q*s
            if u>t1-.08: break
            add(M,u,hh(q in(2,10)),(.10 if q%2==0 else .055)*g,.4)
            if q in(0,7,10): add(M,u,doum(),.5*g)
            if q in(4,12): add(M,u,snr(),.25*g,.05)
            if q in(2,3,6,9,11,14): [add(M,u+J(.002),gtr(n+12,.09,1),.055*g,-.5) for n in tri]
            if lead and k%4==3 and q in(0,3,6,8): add(M,u,brs(tri[(q//3)%3]+12,round(s*2.2,3)),.18*g,.3)
        for p,n in BL:
            if t+p*s<t1-.1: add(M,t+p*s,bas(r+({3:4,10:9}.get(n,n) if c=='F' else n),round(s*1.7,3)),.55*g)
        if k%2==0: [add(M,t,rho(n,round(min(16*s,t1-t+.2),3)),.08*g,.25) for n in tri]
        t+=16*s;k+=1
def syn(t0,t1,bpm,g=1,dr=1,k0=0,lead=1): # 1987
    s=60/bpm/4;t=t0;k=k0;SQ=['Am','F','C','G'];ML={1:(72,77,81,77,72),3:(74,79,83,79,74)};MR=((0,3),(3,3),(6,4),(10,2),(12,4))
    while t<t1-.15:
        c=SQ[k%4];r,tri=CH[c];r=r-12 if r>43 else r;L=min(16*s,t1-t)
        [add(M,t,saw(n,round(L,3),1100),.075*g,(-.6,0,.6)[j]) for j,n in enumerate(tri)]
        for q in range(16):
            u=t+q*s
            if u>t1-.06: break
            if q%2==0: add(M,u,saw(r+(12 if q%4==2 else 0),round(s*1.6,3),900),.3*g)
            add(M,u,saw(tri[(q*2)%3]+12+(12 if q%8>4 else 0),round(s*.9,3),3200),.055*g,.5-(q%2))
            if dr:
                add(M,u,hh(),.05*g,.3)
                if q%8==0: add(M,u,doum(),.6*g)
                if q%8==4: add(M,u,gsn(),.26*g)
        if lead and k%2: [add(M,t+p*s,saw(n,round(l*s,3),2600),.11*g,.1) for n,(p,l) in zip(ML[k%4],MR) if t+p*s<t1-.2]
        t+=16*s;k+=1
def lofi(t0,t1,bpm,g=1,dr=1,k0=0,mel=1): # 2026
    b=60/bpm;t=t0;k=k0;SQ=[('F',76),('Em',74),('Dm',72),('G',71)];ML=[(72,.5),(76,1),(79,2.5),(74,3.5)]
    while t<t1-.2:
        c,x=SQ[k%4];r,tri=CH[c];r=r-12 if r>43 else r
        for u,d in ((0,1.6),(1.5,2.4)):
            if t+u*b<t1-.2: [add(M,t+u*b+J(.006),rho(n,round(min(d*b,t1-t-u*b+.1),3)),.13*g,(-.4,-.1,.2,.4)[j]) for j,n in enumerate(tri+[x])]
        for u,n in ((0,r),(1.75,r),(2.5,r+7)):
            if t+u*b<t1-.15: add(M,t+u*b,bas(n,round(b*.9,3)),.42*g)
        if dr:
            for q in range(8):
                u=t+q*b/2+(.05*b if q%2 else 0)
                if u>t1-.08: break
                add(M,u,hh(),.05*g,.35)
                if q in(0,5): add(M,u,doum(),.45*g)
                if q in(2,6): add(M,u,snr(),.13*g)
        if mel and k%2: [add(M,t+p*b,rho(n+12,round(b*.8,3)),.09*g,.3) for n,p in ML if t+p*b<t1-.3]
        t+=4*b;k+=1
def blues(t0,t1,bpm,g=1,k0=0): # 1933, samotne pianino
    b=60/bpm;t=t0;k=k0;SQ=['Am','Dm','Am','E7'];ML=[[(76,0),(75,1),(74,1.5),(72,2.5)],[(77,0),(74,1.5),(72,2),(69,3)],[(72,.5),(74,1),(75,1.5),(76,2)],[(71,0),(68,1),(64,2)]]
    while t<t1-.3:
        r,tri=CH[SQ[k%4]]
        for q in range(4):
            u=t+q*b
            if u<t1-.15: add(M,u+J(),pno((r,tri[1],r+7 if r<43 else r-5,tri[2])[q]-(12 if q%2==0 and r>43 else 0),round(b*1.1,3)),.22*g,-.3);q%2 and [add(M,u+J(),pno(n,round(b*.7,3)),.09*g,-.1) for n in tri]
        [add(M,t+p*b+J(),pno(n,round(b*1.2,3),0),.24*g,.25) for n,p in ML[k%4] if t+p*b<t1-.2]
        t+=4*b;k+=1
def akord(t,ns,d=2.5,g=1): add(M,t,bigd(),.7*g);[(add(M,t,ens(n,d),.13*g,(-.6,.6,-.2,.2,0)[j%5]),add(M,t,brs(n,round(d*.8,3)),.12*g)) for j,n in enumerate(ns)]
def music():
    # A: 1925, otwarcie
    lozko(.05,1.2,150,'box',.8,acc='');cad(1.72,'C',1.05);rag(2.35,H('a2')-.05,112,1);rag(H('a2'),H('a3')-.25,112,1.02,seq=RA[12:]+RA)
    [add(M,H('a3')-.1+i*.3,tba(n,.34),.5,.1) for i,n in enumerate((43,42,41,36))];sneak(H('a3')+1.3,H('a4')-.1,108,.7,lead=9);sneak(H('a4'),H('a4:hundred')-.05,112,.8,lead=1);tense(H('a4:hundred'),H('a5')-.1,140,.5,1,rise=5,hi=.7)
    sneak(H('a5'),H('a5:there\'s')-.05,96,.75,lead=9);hit(H('a5:there\'s')+.02,.5);[add(M,H('a6')+.02+i*.4,pz(n,.8),.4,.1) for i,n in enumerate((60,64,67,71))]
    # B: Dottie
    sneak(H('b1'),H('b2')-.05,116,.85,lead=1);waltz(H('b2'),H('b3')-.05,150,.8);cad(H('b3')+.02,'C',.8);rag(H('b3')+.6,H('b3:sleep')-.03,112,.9,seq=RB);lozko(H('b3:sleep')+.25,H('b4')-.15,120,'box',.8,acc='')
    waltz(H('b4')+.1,H('b5')-.1,138,.62,k0=4);rag(H('b5'),H('b6')-.05,106,.85,seq=RB+RA);sneak(H('b6'),H('b6:pays')-.03,108,.7,lead=9);czapka(H('b6:pays')+.1,H('b7')-.1,108,'pno',.8,strg=.5)
    sneak(H('b7'),H('b7:never')-.05,100,.75,lead=1);hit(H('b7:never')+.35,.5);czapka(H('b8')+.05,H('b9')-.15,116,'box',1,strg=.4)
    rag(H('b9'),H('b9:about')-.05,116,.95);tense(H('b9:about'),H('b10')-.2,132,.35,.8,rise=6,hi=.5);lozko(H('b10'),H('b10:puts')-.05,120,'box',.7,acc='');sting(H('b10:puts')+.02,g=.75,d=2.6)
    # C: wynalazki, ciastka
    sneak(H('c1'),H('c1:invent')-.05,112,.8,lead=1);cad(H('c1:invent')+.02,'C',.9);rag(H('c1:invent')+.55,H('c2:that\'s')-.05,108,.9);drone(H('c2:that\'s'),H('c2:idea')+.2,38,.4);[add(M,H('c2:idea')+.3+i*.35,tba(n,.36),.42) for i,n in enumerate((45,44,43,42))]
    rag(H('c3'),H('c3:turns')+1.62,120,.95,seq=RB);hit(H('c3:turns')+1.72,.8);akord(H('c4:one')+.02,(48,60,64,67,72),1.6,.7)
    waltz(H('c5')+.1,H('c5:kitchen')-.05,144,.7);rag(H('c5:kitchen'),H('c6:second')-.02,118,.95,seq=RB+RA);tense(H('c6:second'),H('c6:benny')-.03,150,.6,.9,hi=.4);sneak(H('c6:benny'),H('c7')-.1,120,.85,lead=1)
    work(H('c7'),H('c7:smell')-.03,116,.6);waltz(H('c7:smell'),H('c8')-.03,150,1);rag(H('c8'),H('c8:whole')-.05,126,.9);[add(M,H('c8:whole')+.35+i*.42,brs(n,.5),.26) for i,n in enumerate((58,57,56,52))]
    rag(H('c9'),H('c10')-.15,124,1.05,seq=RA[12:]+RA+RB);sneak(H('c10'),H('c10:cents')-.05,116,.8,lead=1);tense(H('c10:cents'),H('c11')-.05,120,.5,.8,hi=.5)
    drone(H('c11'),H('c11:anything'),38,.4);tense(H('c11:anything'),H('c11:every')-.05,132,.35,.85,rise=5,hi=.4);sneak(H('c11:every'),H('c11:chocolate')-.05,108,.7,lead=9);cad(H('c11:chocolate')+.05,'C',1)
    sneak(H('c12'),H('c13')-.1,120,.9,lead=1);waltz(H('c13'),H('c13:ask')-.05,144,.65);hit(H('c13:ask')+.45,.6);tense(H('c13:ask')+.5,H('c14')-.1,112,.4,.7,hi=.5)
    # c14: śmiech bez muzyki
    akord(H('c14:take')+.15,(43,59,62,65,71),1.15,.5);cad(H('c14:end')+.02,'C',1.2);rag(H('c14:end')+.5,H('d1')-.05,132,.9,seq=RB)
    # D: Wall Street
    rag(H('d1'),H('d1:know')-.05,126,1,seq=RA[12:]+RA);sneak(H('d1:know'),H('d1:ends')-.05,108,.8,lead=1);add(M,H('d1:ends')+.05,bell(50,2.6),.5);drone(H('d1:ends'),H('d2')-.05,36,.6,1)
    rag(H('d2'),H('d2:seen')-.05,130,.95,seq=RB+RA);drone(H('d2:seen'),H('d3')-.1,38,.5,.8);chase(H('d3'),H('d3:four')-.03,144,.8,('C','C','F','G'));chase(H('d3:four'),H('d4')-.1,160,.95,('F','G','C','C'))
    tense(H('d4'),H('d4:remember')-.03,120,.5,.9);sneak(H('d4:remember'),H('d4:history')-.03,92,.6,lead=9);tense(H('d4:history'),H('d4:september')-.05,108,.4,.9,rise=2);sting(W('d4','october')-.1,g=.55,d=1.6);cad(H('d4:september')+.33,'C',1.15);rag(H('d4:september')+.9,H('d5:weeks')-.03,124,1,seq=RA[12:]+RA)
    chase(H('d5:weeks'),H('d5:comes')+1.05,168,.9);hit(H('d5:comes')+1.12,1.1);drone(H('d5:comes')+1.1,H('d6')-.05,33,.7,1.2)
    cad(H('d6')+.05,'C',1.1);rag(H('d6')+.6,H('e1')-.15,120,1.05,seq=RB)
    # E: bank
    waltz(H('e1'),H('e2:safe')-.05,140,.85);sneak(H('e2:safe'),H('e2:dottie')-.03,104,.65,lead=9);waltz(H('e2:dottie'),H('e3')-.15,132,.75,k0=4)
    drone(H('e3'),H('e4')-.05,38,.55,.7);[add(M,q,bigd(),g) for q,g in ((H('e3:take')+.6,.5),(H('e3:line')+.05,.5),(H('e3:front')+.33,.9))];tense(H('e3:locked'),H('e4')-.1,116,.6,1,hi=1)
    sneak(H('e4'),H('e4:nobody')-.05,96,.55,lead=9);drone(H('e4:nobody'),H('e5')-.1,33,.7,1.2);add(M,H('e4:nobody')+1.3,bell(45,2.6),.45)
    blues(H('e5')+.1,H('e6')-.1,84,.85);lozko(H('e6:dottie')+.1,H('f1')-.1,80,'vln',.8,strg=.9)
    # F: kryzys i plansza
    blues(H('f1'),H('f2')-.1,88,.95,k0=1);sneak(H('f2'),H('f2:streets')-.05,112,.85,lead=1);rag(H('f2:streets'),H('f3')-.03,104,.9);hit(H('f3')+.6,.35);rag(H('f3:earl'),H('f3:nobody')-.03,116,.95,seq=RB);waltz(H('f3:nobody'),H('f4')-.05,150,.75)
    akord(H('f4')+.27,(48,60,64,67,72),1.1,.6);waltz(H('f4:real'),H('f4:five')-.05,144,.7);[add(M,H('f4:five')+.2+i*.5,tba(n,.5),.42) for i,n in enumerate((45,44,43,38))]
    czapka(H('f5'),H('f6')-.1,120,'vln',.7,strg=.8);sneak(H('f6'),H('f6')+1.65,104,.7,lead=9);hit(H('f6')+1.8,.7);work(H('f6:make'),H('f6:window')-.05,132,.85,up=50);rag(H('f6:window'),H('f7')-.05,132,1.05,seq=RA[12:]+RA)
    sneak(H('f7'),H('f7:always')-.05,116,.75,lead=1);waltz(H('f7:always'),H('f8')-.05,156,.95);riser(H('f8')+.6,H('f8:one')-.02,.45);cad(H('f8:one')+.02,'C',1.2);rag(H('f8:one')+.55,H('g1')-.1,132,1.1,seq=RB)
    # G: Empire State, podatek
    akord(H('g1')+.1,(36,48,55,64,72),3.6,.8);[add(M,H('g1')+.3+i*.42,brs(n,.42),.22) for i,n in enumerate((60,64,67,72,76,79,84))];[add(M,H('g1:million')+.35+i*.22,tba(n,.24),.45) for i,n in enumerate((60,55,52,48,43))];sneak(H('g1:million')+1.7,H('g2')-.1,108,.65,lead=9)
    tense(H('g2'),H('g2:top')-.03,104,.5,.95,rt=36);sting(H('g2:top')+.1,g=.6,d=2.2);tense(H('g2:top')+1,H('g2:ankle')-.03,126,.6,.9,rt=36,hi=.5);[add(M,H('g2:ankle')+.3+i*.26,tba(n,.28),.45) for i,n in enumerate((43,41,40,36))]
    sneak(H('g3'),H('g3:small')-.05,100,.8,lead=1);nora(H('g3:small'),H('g3:never')-.02,126,'vln',.7,strg=.8);hit(H('g3:never')+.05,.5);sneak(H('g3:never')+.3,H('g4:see')-.05,104,.7,lead=9);czapka(H('g4:see')+.1,H('h1')-.05,96,'box',.95,acc='',strg=.35)
    # H: 1942
    sneak(H('h1'),H('h1:floor')-.05,100,.8,lead=1);drone(H('h1:floor'),H('h2')-.05,43,.5);waltz(H('h2'),H('h2:twentyfive')-.03,150,.8);tense(H('h2:twentyfive'),H('h2:two')-.05,116,.5,.8,rise=-4);blues(H('h2:two'),H('h2:three')-.05,92,.75);sting(H('h2:three')+.05,g=.5,d=1.6)
    sneak(H('h3'),H('h3:i')-.03,116,.8,lead=1);rag(H('h3:buy'),H('h4')-.1,132,1,seq=RB);sneak(H('h4'),H('h4')+2.6,84,.5,lead=9)
    # h4:nothing: cisza; h5: lata lecą
    czapka(H('h5')+.05,H('h6')-.1,150,'box',.9,strg=.6);akord(H('h6')+.05,(48,55,64,67,72),2,.6);[add(M,H('h6')+.5+i*.21,brs(n,.24),.2) for i,n in enumerate((60,64,67,72))];waltz(H('h6')+1.9,H('h6:empire')-.03,150,.7);riser(H('h6:empire'),H('h6:finally')+1.1,.35);cad(H('h6:finally')+1.2,'C',1.1)
    # I: 1961 i 1972
    blues(H('i1'),H('i1:drive')-.05,96,.75,k0=2);roll(H('i1:drive'),H('i2:doesn\'t')-.05,164,.78);tense(H('i2:doesn\'t'),H('i2:sell')-.03,120,.5,.8,hi=.4);roll(H('i2:sell'),H('i3')-.05,164,.7,k0=4);sneak(H('i3'),H('i3:nothing')-.05,116,.7,lead=9);roll(H('i3:but'),H('i4:arches')-.03,168,.82);roll(H('i4:arches'),H('i4:across')-.05,176,.85,k0=8)
    funk(H('i4:across'),H('i5')-.05,106,1);blues(H('i5'),H('i6')-.05,80,.8);waltz(H('i6'),H('i6:says')-.03,138,.9);nora(H('i6:says'),H('i6:late')-.03,112,'vln',.6,strg=.7);tense(H('i6:late'),H('i7')-.05,132,.5,1,rise=4,hi=.6);funk(H('i7'),H('i7:1986')-.03,108,.95);syn(H('i7:1986'),H('j1')-.05,118,.85,k0=0)
    # J: 1987
    syn(H('j1'),H('j1')+1.6,118,.5,dr=0);drone(H('j1')+1.6,H('j1:one')-.05,45,.5,.4);akord(H('j1:one')+.05,(45,57,64,72,76),2,.7);syn(H('j1:one')+.1,H('j2')-.05,122,1.1,k0=1);syn(H('j2'),H('j2:so')-.05,112,.6,k0=0,lead=0);[add(M,H('j2:so')+.1+i*.4,rho(n,1),.25,.2) for i,n in enumerate((76,72,69,65))]
    lozko(H('j3'),H('j3:looking')-.1,132,'box',.8,strg=.4);drone(H('j3:looking'),H('j4')-.05,38,.5,1);sting(H('j4')+.9,(38,45,57,61,63),.9,1.6);sneak(H('j4:nobody'),H('j5')-.1,96,.6,lead=9)
    chase(H('j5'),H('j5:mouse')-.03,156,.95);tense(H('j5:mouse'),H('j5:they\'d')-.03,150,.7,1,hi=.8);tense(H('j5:they\'d'),H('j5:cake')-.03,168,.9,1.2,rise=-5,hi=1.2);hit(H('j5:cake')+.02,.9);[add(M,H('j5:cake')+1+i*.95,pno(n,2.2,0),.3) for i,n in enumerate((72,69,65,64))]
    blues(H('j6'),H('j7')-.2,72,.6);lozko(H('j7:pulls')-.2,H('k1')-.2,76,'vln',.85,strg=1)
    # K: 2026
    lofi(H('k1')+.5,H('k2:wall')-.1,86,1);drone(H('k2:wall'),H('k3')-.02,45,.45);[add(M,H('k2:wall')+.5+i*.7,bell(n,2),.14,(-1)**i*.4) for i,n in enumerate((72,76,79,83,84,79))]
    czapka(H('k3')+.05,H('k4')-.1,96,'box',1.05,strg=1);lofi(H('k4'),H('k5')-.1,90,1)
    tense(H('k5'),H('k5:wasn\'t')-.03,120,.35,.8,rise=5,hi=.4);sneak(H('k5:wasn\'t'),H('k5:cigarette')-.05,104,.75,lead=9);sting(H('k5:cigarette')+.05,(36,48,55,58,64),.8,2.2)
    czapka(H('k6'),H('k6:dividend')-.05,112,'pno',.8,strg=.7);tense(H('k6:dividend'),H('k6:worth')-.05,126,.4,1.1,rise=9,hi=.7);riser(H('k6:dividend')+1.6,H('k6:worth')-.05,.5);akord(H('k6:worth')+.02,(36,48,60,64,67),3.6,1.1);czapka(H('k6:worth')+.25,H('k7')-.1,126,'brs',1,strg=1.1)
    drone(H('k7'),H('k7:hat')-.05,40,.5,.6);czapka(H('k7:hat')-.02,H('k8')-.1,108,'pno',.9,strg=.8)
    chase(H('k8'),H('k8:waited')-.03,138,.65,('C','F','Dm','G'),0);lozko(H('k8:waited'),H('k8:you\'d')-.05,110,'pno',.7,strg=.5);hit(H('k8:you\'d')+.6,.6);drone(H('k8:you\'d')+.1,H('k9')-.05,40,.5,.8)
    lofi(H('k9'),H('k10')-.05,82,.7,dr=0);rag(H('k10'),H('k10:technically')-.03,112,.85);cad(H('k10:technically')+.42,'C',1);rag(H('k10:need'),H('k10:ever')-.03,112,.8,seq=RB);drone(H('k10:ever'),H('k11')-.1,38,.5,.9)
    czapka(H('k11'),H('k12:really')-.03,100,'vln',.95,strg=1.1);czapka(H('k12:really'),H('k13')-.1,100,'box',.9,k0=7,strg=.9)
    sneak(H('k13'),H('k13:buy')-.05,116,.85,lead=1);t=H('k13:buy')+.85;rag(t,T['dur']-1.15,118,1.15,seq=RA[12:]+RA);cad(T['dur']-1.1,'C',1.2)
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
# ===== EFEKTY en6 (pomocnicze z en1 i en3) =====
def kasa(t,g=.35): fx(t,nz(.05,1500,8000),g*.5);[fx(t+.05+q,sum(a*np.sin(2*np.pi*f*tt(.7))*np.exp(-tt(.7)*k) for f,a,k in ((2093,.6,6),(3140,.5,8),(4190,.3,11))),g*.8) for q in (0,.09)];fx(t+.18,lib(187,.05,.3,.15),g*.4)
def proj(a,b,g=.05): [fx(q,nz(.018,900,5000),g*(1 if i%2 else .7),.3) for i,q in enumerate(np.arange(a,b,1/17))];fx(a,pop(500,900,.08),g*3)
def flip(t,g=.2): fx(t,nz(.09,1400,8000),g);Tap(t+.08,g*.5)
def kreda(t,d,g=.16):
    for q in np.arange(t,t+d,.115): fx(q,nz(.08,2200,7500),g*R.uniform(.5,1))
def ring(t,n=2,g=.16,f=(1318,1568)):
    for j in range(n):
        u=tt(.62);fx(t+j*.8,sum(np.sin(2*np.pi*x*u) for x in f)*(.5+.5*np.sign(np.sin(2*np.pi*21*u)))*np.minimum(1,(.62-u)/.05)/2,g)
def ringE(t,n=2,g=.14):
    for j in range(n):
        u=tt(.55);fx(t+j*.75,np.sin(2*np.pi*np.where(np.sin(2*np.pi*13*u)>0,1050,1400)*u)*np.minimum(1,(.55-u)/.04),g)
def ahooga(t,g=.12,p=0): u=tt(.55);f=np.where(u<.2,260+900*u,440-420*(u-.2));ph=2*np.pi*np.cumsum(f)/sr;fx(t,sum(np.sin(k*ph)/k for k in range(1,9))*np.minimum(1,u/.03)*np.minimum(1,(.55-u)/.08)/2,g,p)
def tut(t,g=.12,f=392,p=0): u=tt(.3);fx(t,sum(np.sin(2*np.pi*f*r*k*u)/k for r in (1,1.26) for k in range(1,8))/3*np.minimum(1,u/.02)*np.minimum(1,(.3-u)/.05),g,p)
def woof(t,g=.3): [fx(t+q,filt(sum(np.sin(2*np.pi*np.cumsum(330*np.exp(-tt(.13)*6)+120)/sr*k)/k for k in range(1,8))+.5*R.normal(0,1,len(tt(.13))),200,2600)/3*np.exp(-tt(.13)*16),g) for q in (0,.22)]
def neigh(t,g=.22): u=tt(.95);f=(900-480*u)*(1+.09*np.sin(2*np.pi*11*u));ph=2*np.pi*np.cumsum(f)/sr;fx(t,filt(sum(np.sin(k*ph)/k**.8 for k in range(1,7))+.4*R.normal(0,1,len(u)),350,4500)/3*np.sin(np.pi*u/.95)**.6,g)
def pisk(t,g=.15): u=tt(.14);f=2300+900*np.sin(np.pi*u/.14);fx(t,np.sin(2*np.pi*np.cumsum(f)/sr)*np.sin(np.pi*u/.14),g);fx(t+.17,np.sin(2*np.pi*np.cumsum(f*1.1)/sr)*np.sin(np.pi*u/.14),g*.8)
def chrup(t,g=.2): fx(t,nz(.09,700,6000,.5),g);fx(t+.05,nz(.06,1500,8000,.5),g*.6)
def moneta(t,g=.12,p=0): u=tt(.4);f=R.uniform(2300,3100);fx(t,(np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*1.52*u))*np.exp(-u*14),g,p)
def monety(a,b,r=.12,g=.1): [moneta(q,g*R.uniform(.5,1),R.uniform(-.6,.6)) for q in np.arange(a,b,r)]
def zegar(a,b,r=.5,g=.16): [fx(q,pop(1500 if i%2 else 1900,1100,.03),g) for i,q in enumerate(np.arange(a,b,r))]
def skwiercz(a,b,g=.08): sea(a,b,g*.5,3000,9000);cracks(a,b-a,g)
def wiatr(a,b,g=.05): sea(a,b,g,180,900)
def ding3(t,g=.2,n=84): [fx(t+i*.09,bell(n+q,1.3),g*(1-.15*i)) for i,q in enumerate((0,4,7))]
def drr(t,d,g=.12,f0=9,f1=30): # przyspieszające stukanie licznika
    q=0
    while q<d: Tap(t+q,g*R.uniform(.7,1));q+=1/(f0+(f1-f0)*q/d)
def kolko(t,g=.22): fx(t,nz(.3,1200,5000,.4),g);fx(t+.28,bell(88,1),g*.5)
def migawka(t,g=.22): shutter(t,g);fx(t+.02,pop(2600,5200,.25,3),g*.12)
def bach(t,g=.7): Th(t,g);fx(t,lib(3141,0,.7,.3),g*.35)
def stopa(a,b,r=.3,g=.13): steps(a,b,r,g)
def puls(a,b,r=.8,g=.45): heart(a,b,r,g)
def brawo(t,d=1.8,g=.15): cheer(t,d,g)
def sfx():
    K=Ko
    # przejścia między rozdziałami
    for i,k in (('b1','w'),('b4','w'),('b5','w'),('c5','w'),('c7','w'),('c12','w'),('d1','i'),('d2','w'),('e1','w'),('e3','w'),('f1','i'),('f4','w'),('f5','w'),('g1','w'),('g3','w'),('h1','w'),('h5','i'),('i1:drive','w'),('i4:across','w'),('j3','w'),('k4','i')): tr(H(i),k)
    # A
    t=0.0;crowd(2.4,.16,0,300,1700,2);snore(.12,.16);Tap(.55,.22);Tap(.72,.22);Boing(1.25,.32);gasp(1.3,.3);t=H('a1:new');Wh(t,.35);Th(t+.05,.6);brawo(t+.05,3.2,.20);crowd(5.8,.16,t,seed=3)
    t=H('a1:it\'s');papers(t,t+.35,.25,.08);Th(t+.25,.45);ahooga(t+1.5,.07,-.6);t=H('a1:three');Wh(t+.05,.35,.5);[Tap(t+.35+i*.13,.16) for i in range(4)];t=H('a1:watching');[migawka(t+q,.24) for q in (.02,.24,.43,.63,.87,1.06,1.25,1.5)];Boing(t+.05,.2)
    t=H('a2');[Pop(t+.08+i*.22,.35,420+i*90) for i in range(3)];t=H('a2:everything');Wh(t,.25);[Pop(t+.02+i*.17,.36,360+i*70,(-1)**(i+1)*.4) for i in range(4)];t=H('a2:next');[flip(t+q,.22) for q in np.arange(0,1.95,.27)]
    t=H('a2:becoming');stopa(t,t+1,.13,.16);[fx(t+.1+i*.24,bell(96+(i%2)*3,.5),.06) for i in range(12)];drr(t+.25,1.3,.1,4,6);t=H('a2:week');Pop(t+.1,.4,560);ha(t+.15,.09);brawo(t+.1,1.5,.10)
    t=H('a3');fx(t,nz(.12,400,3500),.25);papers(t+.4,t+.9,.14,.16);zegar(t+.9,t+2.3,.7,.12);t=H('a3:nvidia');Wh(t+.05,.2);Pop(t+.15,.4,260);Buzz(t+.9,.25);t=H('a3:thirtyseven');[Pop(t+1.3*(i/37)**.8,.10,300+i*16) for i in range(37)];Ding(t+1.35,.16)
    t=H('a4');slide(t+.6,1,.5,.18);Pop(t+.9,.35);Buzz(t+1.7,.18);t=H('a4:wait');Pop(t+.3,.3);zegar(t+.1,t+1.5,.14,.12);slide(t+.4,0,1.1,.12);t=H('a4:hundred');[fx(t+i*.03,nz(.05,1500,7000),.07) for i in range(30)];fire(t+.4,K('a4:hundred'),.22);Wh(t+.5,.35,.8);gasp(t+1.0,.22)
    t=H('a5');fx(t,nz(.15,300,2500),.2);slurp(t+1.2,.25);Pop(t+1.3,.2,240);t=H('a5:shoes');Boing(t+.15,.28);t=H('a5:there\'s');Wh(t,.25);tink(t+.12,.28);Pop(t+.05,.35);t=H('a5:toe');crowd(1.9,.13,t,seed=5);gasp(t+.15,.18);t=H('a6');Pop(t+.5,.38,520);tink(t+1.2,.08)
    # B
    t=H('b1');stopa(t,t+.75,.17,.25);fx(t,nz(.4,400,3000),.18);gasp(t+.75,.22);[Tap(t+1.6+i*.22,.14) for i in range(6)];Pop(H('b1:name')+.1,.4,520);t=H('b1:best');Pop(t+.05,.36);creak(t+.3,.5,.16,80)
    t=H('b2');crowd(2.1,.16,t,seed=6);brawo(t+.7,1.3,.10);t=H('b2:first');wiatr(t,K('b2:first'),.10);woof(t+1.1,.2);t=H('b2:everybody');stopa(t,t+1,.09,.16);crowd(2.9,.2,t,seed=7);brawo(t+1,1.8,.14);tut(t+1.9,.06,392,.5)
    t=H('b3');papers(t+.1,t+.3,.2,.08);kasa(t+.95,.2);t=H('b3:sleep');Th(t+.03,.8);Boing(t+.05,.22);brawo(t+.1,1.2,.12);snore(t+.9,.15)
    proj(H('b4'),H('b5')-.05);t=H('b4:hypnotist');zegar(t,t+1,.33,.18);slide(t+1,0,.45,.16);t=H('b4:window');snore(t+.3,.12);snore(t+1.4,.12);crowd(2.3,.08,t,seed=8);t=H('b4:police');fx(t+.1,lib(615,0,.8,.2),.2);crowd(2.8,.22,t,seed=9);[Th(t+.9+i*.5,.22) for i in range(4)]
    t=H('b5');[moneta(t+.4+i*.12,.2,-.6+i*.17) for i in range(8)];Pop(t+1.2,.36);crowd(3.6,.09,t,seed=10);t=H('b5:man');stopa(t,t+.85,.16,.26);Pop(t+1,.4,480);t=H('b5:cigarettes');Pop(t+.1,.3,260);fx(t+.5,nz(.35,2500,9000,.3),.16);ha(t+.9,.04)
    t=H('b5:sign');[Tap(t+.25+i*.28,.5) for i in range(4)];Th(t+1.27,.7);creak(t+1.3,.8,.32,60);Boing(t+1.4,.2);t=H('b6');slurp(t+.3,.25);slurp(t+.45,.2);moneta(t+1,.14);t=H('b6:pays');papers(t+.4,t+.8,.2,.1);Wh(t+.75,.2);t=H('b6:small');Wh(t,.25);ELF(t+.15,.16);papers(t+.05,t+.2,.2,.08)
    t=H('b7');Pop(t+1.9,.3);t=H('b7:cigarettes');Th(t+.03,.9);fx(t+.05,bell(43,2),.3);steam(t+.3,1.2,.10);t=H('b7:give');Wh(t+.75,.3);papers(t+.9,t+1.2,.18,.09);t=H('b7:never');Buzz(t+.42,.35);[Tap(t+1.0+i*.25,.15) for i in range(3)]
    t=H('b8');Pop(t+.15,.4,560);t=H('b8:he');papers(t,t+.75,.3,.09);Pop(t+.82,.4,520);t=H('b8:hat');ELF(t+.02,.26);brawo(t+.1,1.8,.16);[Tap(t+i*.314,.12) for i in range(5)]
    t=H('b9');[(flip(t+.05+i*.7,.2),moneta(t+.25+i*.7,.16)) for i in range(5)];snore(t+.4,.07);t=H('b9:rate');kreda(t+.1,1.1,.12);t=H('b9:about');drr(t,3.4,.16,7,26);slide(t+.3,1,3,.08);wiatr(t+1.8,K('b9:about'),.12)
    t=H('b10');snore(t+.02,.12);gasp(t+.6,.24);stopa(t+.6,t+1.5,.1,.14);t=H('b10:puts');Th(t+.05,.85);brawo(t+.1,1.5,.22);t=H('b10:window');stopa(t,t+1.2,.075,.2);slide(t+.1,0,.9,.14);Boing(t+1.05,.2)
    # C
    t=H('c1');Pop(t+.9,.4,520);t=H('c1:copy');Th(t+.02,.8);neigh(t+.2,.3);brawo(t+.6,1.2,.12);t=H('c1:future');[Pop(t+.05+i*.22,.24,340+i*50,-.5+i*.2) for i in range(6)];t=H('c1:invent');ding3(t+.05,.25);Pop(t+.02,.3)
    t=H('c2');[fx(t+.1+i*.21,nz(.16,1500,6000),.16) for i in range(8)];t=H('c2:asks');[Tap(t+.1+i*.16,.25) for i in range(2)];Pop(t+.22,.38,500);t=H('c2:that\'s');[Pop(t+.3+i*.3,.32,560-i*60) for i in range(4)];t=H('c2:idea');zegar(t+.2,t+2,.5,.16);meow(t+1.4,.05)
    t=H('c3');[Tap(q,.13) for q in np.arange(t,K('c3'),.19)];sea(t,K('c3'),.05,80,400);[Pop(t+.3+i*.5,.22,320+i*60) for i in range(5)];t=H('c3:turns');[fx(t+i*.11,nz(.06,500,4500),.16+.012*i) for i in range(15)];[Boing(t+.3+i*.5,.10+.05*i) for i in range(3)];crunch(t+1.7,.85,.9);[tink(t+2.1+i*.27,.13) for i in range(3)];steam(t+1.9,1.2,.16)
    t=H('c4');tink(t+.42,.12);t=H('c4:one');Pop(t+.03,.45,360);ding3(t+.06,.28,79)
    proj(H('c5'),H('c5:1938')-.05);papers(H('c5')+.6,H('c5')+.9,.14,.1);t=H('c5:1938');flip(t+.05,.28);flip(t+.4,.28);Pop(t+.45,.36);Ding(t+.5,.14);t=H('c5:kitchen');stopa(t,t+.8,.15,.18);[fx(t+.8+i*.17,nz(.12,900,4000),.16) for i in range(9)];[tink(t+.9+i*.34,.05) for i in range(4)]
    t=H('c6');creak(t+.05,.4,.2,70);steam(t+.2,1.6,.18);Pop(t+.1,.3);Buzz(t+.7,.3);t=H('c6:second');fire(t,K('c6:second'),.45);Pop(t+.05,.3);Wh(t+.03,.4);Buzz(t+.55,.32);t=H('c6:benny');[(chrup(t+.12+i*.235,.26),Pop(t+.12+i*.235,.1,300+i*30)) for i in range(11)]
    t=H('c7');fx(t,lib(400,0,2.2,.4),.22);creak(t+.1,2.1,.24,55);stopa(t,t+2.5,.36,.24);t=H('c7:open');clang(t+.32,.32);creak(t+.35,.4,.2,95);steam(t+.6,1,.18);t=H('c7:smell');Wh(t+.3,.25,1.1);skwiercz(t,K('c7:smell'),.08);crowd(1.3,.18,t+.8,seed=11);slurp(t+1.4,.2)
    t=H('c8');stopa(t,t+1.0,.06,.24);t=H('c8:whole');fx(t+.05,lib(473,0,2.4,.5),.22);wiatr(t+.5,K('c8:whole'),.05)
    t=H('c9');[fx(t+.05+i*.12,bell(91,.6),.10) for i in range(2)];kasa(t+.7,.25);crowd(1.4,.16,t,seed=12);t=H('c9:week');drr(t,1.5,.14,30,60);Ding(t+1.55,.18);t=H('c9:half');Pop(t+.03,.3);Wh(t+.42,.35);tink(t+.5,.35);t=H('c9:winter');kasa(t+.1,.4);monety(t+.2,t+3,.13,.12);brawo(t+.1,2.2,.12)
    t=H('c10');papers(t+1.1,t+1.6,.13,.12);[Tap(t+2.0+i*.2,.10) for i in range(6)];t=H('c10:every');[Pop(t+1+i*.1,.24,320+i*45,-.7+i*.17) for i in range(9)];crowd(2.2,.16,t,seed=13);t=H('c10:cents');creak(t+.1,.4,.18,70);flip(t+.57,.35);Th(t+.62,.8);Buzz(t+.8,.25)
    t=H('c11');Pop(t+.3,.25);t=H('c11:anything');[Pop(t+.02+i*.455+j*.035,.30-.02*j,300+i*60+j*25,(-1)**j*.4) for i in range(6) for j in range(min(2**i,7))];t=H('c11:every');chrup(t+.36,.5);Wh(t+.4,.3);ELF(t+.55,.22);t=H('c11:chocolate');Ding(t+.08,.24);Pop(t+.02,.3)
    t=H('c12');sea(t,H('c13'),.05,80,500);[fx(q,pop(R.integers(160,300),R.integers(350,600),.13,2),.10,R.uniform(-.6,.6)) for q in np.arange(t+.1,H('c13')-.2,.31)];stopa(t,t+1.6,.3,.2);t=H('c12:offer');papers(t+.05,t+.35,.24,.09);t=H('c12:print');Wh(t+.75,.35);[Th(t+.8+i*.35,.3) for i in range(3)]
    proj(H('c13'),H('c13:one')-.05);t=H('c13:one');moneta(t+.05,.4);moneta(t+.4,.2);Pop(t+.02,.3);t=H('c13:ask');Pop(t+.42,.45,300);Th(t+.45,.7);gasp(t+1.3,.12)
    t=H('c14');[ha(t+.05+i*.62,.13) for i in range(4)];brawo(t+.1,2.3,.05);t=H('c14:take');tink(t+.14,.3);clang(t+.14,.12);Wh(t+.25,.3);steam(t+.3,1,.12);ELF(t+.35,.26);slurp(t+.95,.22);t=H('c14:end');Th(t+.02,.8);kasa(t+.05,.5);brawo(t+.05,1.5,.24);monety(t+.2,t+1.5,.09,.14);[chrup(t+.3+i*.3,.14) for i in range(4)]
    # D
    t=H('d1');brawo(t,2.2,.13);papers(t+.2,t+2.6,.10,.17);t=H('d1:know');crowd(3.4,.18,t,seed=14);fx(t+.2,bell(79,1.2),.12);t=H('d1:ends');Th(t+.05,1);flip(t+.03,.3)
    t=H('d2');papers(t+.05,t+1,.26,.08);kasa(t+.75,.3);t=H('d2:radio');spk(t+.05,.7,.2);slide(t+.2,1,.5,.12);Th(t+.05,.5);[fx(t+.8+i*.36,bell(84+(0,4,7,12,7,4,0)[i],.5),.05) for i in range(7)];t=H('d2:everybody');[Pop(t+.02+i*.12,.3,320+i*60,-.6+i*.3) for i in range(5)];crowd(2,.2,t,seed=15);t=H('d2:seen');Pop(t+.05,.3);slide(t+.6,0,.8,.2);Th(t+1.42,.8);fx(t+1.43,nz(.3,2500,9000,.3),.2)
    t=H('d3');slide(t+.1,1,3.2,.13);drr(t+.1,3.2,.12,8,24);wiatr(t,K('d3'),.10);t=H('d3:four');slide(t,1,2,.16);drr(t,1.9,.13,22,40);Ding(t+2.02,.28);brawo(t+1.2,1.3,.12)
    t=H('d4');[Pop(t+.05+i*.2,.24,300+i*40,-.6+i*.24) for i in range(6)];crowd(1.9,.3,t,seed=16);t=H('d4:remember');kreda(t+.1,1.0,.10);snore(t+.5,.18);snore(t+1.6,.16);t=H('d4:history');gasp(t+.02,.3);kreda(W('d4','october')-.15,.75,.26);fx(W('d4','october')-.1,bell(50,2.4),.25)
    t=H('d4:september');Wh(t+.15,.3);Th(t+.32,1);papers(t+.33,t+.55,.2,.07);Pop(t+.5,.4);kasa(t+.75,.45);t=H('d5');stopa(t,t+3,.26,.22);Pop(t+.3,.36);ha(t+1.2,.09);ha(t+2.0,.07);t=H('d5:weeks');crowd(1.8,.4,t,seed=17);stopa(t,t+1.6,.08,.24);papers(t,t+1.6,.16,.09);ringE(t+.2,1,.05)
    t=H('d5:comes');slide(t,0,1.1,.28);fx(t+.2,lib(400,0,1.2,.3),.25);crunch(t+1.1,1.1);t=H('d6');brawo(t+.05,2.2,.24);t=H('d6:planned');[Ding(t+.1+i*.18,.2,82+2*i) for i in range(3)];Pop(t+.9,.3,240)
    # E
    t=H('e1');stopa(t,t+2.9,.33,.2);creak(t+2.2,.7,.2,55);t=H('e1:bank');papers(t+.1,t+1.1,.18,.1);lock(t+1.2,.6);fx(t+1.3,lib(195,0,.7,.3),.2);t=H('e2');Ding(t+.1,.18);brawo(t+.1,1.6,.08);t=H('e2:safe');Pop(t+.1,.36);Boing(t+.3,.12);t=H('e2:dottie');[moneta(t+.4+i*.45,.24) for i in range(6)];papers(t+1,t+1.4,.12,.1);t=H('e2:adorable');Pop(t+.2,.2);[Tap(t+.35+i*.2,.14) for i in range(3)]
    a=H('e3');wiatr(a,H('e4'),.16);stopa(a,a+2.6,.4,.2);t=H('e3:take');gasp(t+.6,.26);t=H('e3:line');crowd(1.6,.22,t,seed=18);Wh(t+.1,.25,1);t=H('e3:front');[lock(t+.02+i*.16,.3) for i in range(2)];Th(t+.32,1.1);t=H('e3:locked');puls(t+.05,t+1.8,.5,.55);crowd(1.8,.2,t,seed=19)
    t=H('e4');kreda(t+.1,.8,.12);Tap(t+1.1,.3);Tap(t+1.3,.3);t=H('e4:nobody');papers(t,t+.25,.25,.08);Wh(t+.6,.25,1.1);Th(t+1.35,.7);slide(W('e4','nobody')+.2,0,1.4,.2)
    a=H('e5');wiatr(a,H('f1'),.13);crowd(3.6,.3,a,seed=20);Pop(a+.32,.36);t=H('e5:years');[flip(t+i*.25,.22) for i in range(7)];zegar(t+1.7,t+3.4,.42,.12);t=H('e5:today');slurp(t+.7,.2);Pop(t+1.1,.38,300);moneta(t+1.6,.10)
    t=H('e6');stopa(t,t+1.8,.42,.15);t=H('e6:pulls');fx(t+.4,nz(.55,350,2600,.6),.34);creak(t+1.7,.6,.10,60)
    # F
    t=H('f1');[(Pop(t+.0+max(0,i*.75-.12),.3,460-i*50),Th(t+.03+max(0,i*.75-.12),.25)) for i in range(5)];t=H('f1:anything');wiatr(t,K('f1:anything'),.2);t=H('f1:warm');cracks(t,4.6,.2);crowd(4.6,.08,t,200,900,21);[snore(t+q,.09) for q in (.8,2.6,3.7)];t=H('f1:bored');[Tap(t+.05+i*.11,.2) for i in range(4)];[Tap(t+.85+i*.11,.2) for i in range(4)]
    t=H('f2');Wh(t+.2,.4,.6);fx(t+.1,nz(.6,300,2600),.3);t=H('f2:draw');[fx(t+.02+i*.2,nz(.17,1500,6000),.2) for i in range(7)];t=H('f2:streets');Pop(t+.0,.38);Pop(W('f2','rent')-.08,.38,520);kasa(W('f2','rent')+.02,.16);[Pop(W('f2','little')-.1+i*.07,.28,420+i*70) for i in range(4)];clang(W('f2','jail')-.05,.55)
    t=H('f3');Wh(t+.55,.2);Th(t+.72,.5);creak(t+.05,.3,.2,90);t=H('f3:earl');papers(t+.05,t+1.2,.18,.1);brawo(t+.1,1.4,.12);t=H('f3:dottie\'s');clang(t+.03,.6);lock(t+.3,.3);t=H('f3:nobody');zegar(t,t+1.8,.45,.2);crowd(1.9,.18,t,seed=22)
    t=H('f4');Th(t+.27,.8);Ding(t+.3,.25);proj(H('f4:real'),H('f5')-.1);t=H('f4:real');kasa(t+1.4,.25);monety(t+1.5,t+3.2,.16,.09);t=H('f4:woman');papers(t+.7,t+1,.16,.09);Th(t+1.6,.4);t=H('f4:five');moneta(t+.2,.3);Buzz(t+.8,.24)
    t=H('f5');stopa(t,t+1.4,.17,.2);[fx(t+.3+i*.55,pop(2600+300*(i%2),3400,.08,1.5),.05,.5) for i in range(4)];[fx(t+1.5+i*.24,lib(2182,0,.28,.1),.5) for i in range(5)];t=H('f5:split');fx(t+.42,nz(.4,1200,8000,.5),.35);ding3(t+.95,.16)
    t=H('f6');papers(t+.2,t+.7,.14,.1);Wh(t+1.65,.3);Th(t+1.78,1);Buzz(t+1.9,.3);t=H('f6:make');q=t;i=0
    while q<K('f6:make')-.1: Tap(q,.26);fx(q+.05,nz(.06,900,5000),.14,(-1)**i*.5);q+=max(.075,.3-.014*i);i+=1
    t=H('f6:window');[fx(t+i*.2,bell(96+(i%2)*3,.4),.05) for i in range(16)];crowd(3.2,.26,t,seed=23);stopa(t,t+1.2,.07,.2);[Pop(t+1.1+i*.045,.16,600-i*12) for i in range(26)];Th(t+2.2,.8);Ding(t+2.25,.25);brawo(t+1.1,2,.18)
    t=H('f7');ring(t+.05,2,.2);lock(t+1.5,.12);Pop(t+1.62,.38,520);t=H('f7:always');[Pop(t+.1+i*.19,.2,420+i*50,(-1)**i*.5) for i in range(9)];ELF(t+.2,.24);t=H('f8');brawo(t+.1,2.2,.16);monety(t+.2,t+2.2,.14,.1);t=H('f8:one');Th(t+.03,1);kasa(t+.08,.6);brawo(t+.1,2.4,.3);monety(t+.3,t+2.5,.08,.15)
    # G
    t=H('g1');slide(t+.2,1,3.0,.12);wiatr(t+.6,K('g1'),.14);tut(t+.4,.07,392,-.5);tut(t+.75,.06,440,.5);t=H('g1:million');slide(t+.45,0,.75,.25);Boing(t+1.25,.3);Pop(t+1.4,.36);t=H('g2');stopa(t,t+1,.3,.32);Pop(t+1,.4,260);Th(t+1.02,.6);t=H('g2:top');Th(t+.1,1);Wh(t+.8,.45,1);slurp(t+.7,.35);[papers(t+.6,t+1.7,.2,.07)];kasa(t+1.7,.2);t=H('g2:ankle');slide(t+.25,0,.4,.25);Boing(t+.65,.25)
    t=H('g3');Pop(t+.9,.3);kreda(t+1.6,.7,.10);t=H('g3:somebody')
    for i in range(4):
        u=t+i/1.05
        if u<K('g3:somebody')-.2: Wh(u+.2,.35);Th(u+.42,.55);slurp(u+.5,.28)
    t=H('g3:small');Pop(t+.05,.3,600);slide(t+.9,1,1.1,.2);ding3(t+1.95,.2);t=H('g3:never');lock(t+.1,.7);Th(t+.25,.5);t=H('g4');Pop(t+.3,.38,300);spk(t+.6,1,.08);t=H('g4:and');Tap(t+.15,.15);t=H('g4:see');creak(t+.3,1.5,.2,45);Wh(t+.8,.15,1.4)
    # H
    t=H('h1');[flip(t+.02+i*3.6/6.4,.26) for i in range(6)];a=H('h1:find');stopa(a,a+1.1,.2,.16);papers(a,a+1,.16,.12);t=H('h1:floor');papers(t,t+.25,.3,.06);Pop(t+.1,.35,300);Boing(t+.9,.12);t=H('h2');Ding(t+.12,.22);pisk(t+1.0,.18);Pop(t+.03,.3);t=H('h2:twentyfive');slide(t+.05,0,1.7,.24);pisk(t+.3,.14);pisk(t+1.1,.12);Th(t+1.7,.4)
    t=H('h2:war');sea(t,K('h2:war'),.16);horn(t+.05,.8,.2,110);Th(t+.82,1.0);t=H('h2:two');fx(t,nz(2.6,2500,6000,.2),.03);proj(t,t+2.6,.03);[snore(t+.3+i*1.15,.13) for i in range(2)];t=H('h2:three');Pop(t+.04,.4,280);creak(t+.2,.5,.2,75);pisk(t+.9,.12)
    t=H('h3');pisk(t+.4,.16);pisk(t+1.9,.14);Tap(t+1.2,.15);Pop(H('h3:i')+.06,.36,360);t=H('h3:buy');q=t
    while q<K('h3:buy')-.2: fx(q,nz(.09,1200,8000),.26,R.uniform(-.6,.6));q+=.085
    kasa(t+.5,.3);kasa(t+1.6,.25);Th(t+2.6,.5);t=H('h4');[Tap(t+.8+i*.2,.10) for i in range(6)];t=H('h4:nothing');zegar(t+.35,K('h4:nothing'),.8,.26);u=tt(1.1);fx(t+1.1,np.sin(2*np.pi*np.cumsum(190+25*np.sin(2*np.pi*3*u))/sr)*np.sin(np.pi*u/1.1)*.6+.3*np.sin(2*np.pi*np.cumsum(380+50*np.sin(2*np.pi*3*u))/sr)*np.sin(np.pi*u/1.1),.10,.3)
    t=H('h5');[flip(t+i*4.8/20,.2) for i in range(20)];zegar(t,K('h5'),.12,.13);t=H('h6');pisk(t+.1,.25);Boing(t+.05,.25);Pop(t+.5,.4);kasa(t+.55,.45);brawo(t+.6,2,.12);t=H('h6:empire');slide(t+.35,1,.8,.22);Pop(t+.55,.3);t=H('h6:finally');Ding(t+1.2,.3);Pop(t+1.2,.35);brawo(t+1.2,1.9,.25)
    # I
    t=H('i1');Pop(t+.4,.38,300);creak(t+1.4,.8,.22,50);snore(t+3.0,.06);t=H('i1:drive');sea(t,K('i1:drive'),.18,60,500);[fx(q,pop(70,55,.07,2),.24) for q in np.arange(t,K('i1:drive'),.085)];tut(t+.6,.18);Wh(t+1.0,.3,.7,.5);t=H('i1:hamburger');stopa(t,t+1,.17,.2);skwiercz(t,K('i1:hamburger'),.13);t=H('i1:you\'d');ELF(t+.05,.34);brawo(t+.1,1.9,.16)
    t=H('i2');Pop(t+.4,.4,520);skwiercz(t,K('i2'),.08);t=H('i2:two');Pop(t+.02,.36);Th(t+.5,.6);Pop(t+.5,.4,300);t=H('i2:doesn\'t');slurp(t+.2,.28);slurp(t+.4,.24);moneta(t+.9,.2);t=H('i2:sell');[fx(t+.08+i*.12,nz(.11,900,4500),.24) for i in range(7)];pisk(t+.85,.2);Th(t+1.0,.7);t=H('i2:window');Wh(t+.4,.25);Th(t+.75,.9);kasa(t+.85,.4);monety(t+.8,t+1.7,.08,.14)
    t=H('i3');skwiercz(t,H('i3:nothing'),.14);Wh(t+.2,.15);t=H('i3:nothing');fx(t+.5,pop(900,900,.03),.1);t=H('i3:but');Pop(t+.05,.4,260);ding3(t+.4,.2);skwiercz(t,K('i3:but'),.12)
    t=H('i4');pisk(t+.2,.2);slide(t+.4,1,1.8,.2);[Th(t+1.6+i*.4,.4) for i in range(3)];t=H('i4:arches');[Pop(t+.05+i*.045,.2,300+i*22,R.uniform(-.7,.7)) for i in range(34)];Ding(t+1.7,.18);t=H('i4:across');Th(t+.05,.7);Pop(t+.1,.35);brawo(t+.3,2.4,.17);crowd(3.8,.2,t,seed=24);tut(t+2.4,.07,349,.5)
    t=H('i5');wiatr(t,K('i5'),.09);crowd(3.3,.07,t,300,1500,25);t=H('i5:fault');chrup(t+.3,.3);Boing(t+1.0,.16);chrup(t+1.5,.16);t=H('i6');Wh(t+.3,.4,.5);ELF(t+.6,.3);Th(t+.7,.5);t=H('i6:says');Tap(t+.5,.12);t=H('i6:late');zegar(t,K('i6:late'),.16,.3);fx(t+1.9,bell(60,1.6),.25)
    t=H('i7');[fx(t+i*.05,nz(.04,1500,7000),.09) for i in range(7)];brawo(t+.1,1.4,.12);k=W('i7','you',1);Th(k,.7);Wh(k,.3);creak(k+.4,.7,.25,50);t=H('i7:1986');slide(t,1,1.6,.18);[Ding(t+.35+i*.3,.12,79+2*i) for i in range(4)];Pop(t+1,.36);kasa(t+1.05,.45);wiatr(t,K('i7:1986'),.12)
    # J
    t=H('j1');ringE(t+.05,2,.2);lock(t+1.6,.16);gasp(t+2.5,.22);puls(t+2.9,t+4.7,.55,.5);t=H('j1:one');Th(t+.03,1.2);kasa(t+.05,.7);kasa(t+.5,.4);brawo(t+.1,3.4,.32);monety(t+.3,t+3.5,.07,.15)
    t=H('j2');stopa(t,t+1.3,.12,.2);snore(t+.4,.10);snore(t+1.5,.10);t=H('j2:birthday');kolko(t+.02,.3);Pop(t+.42,.36);t=H('j2:would');fx(t+.05,nz(.3,1500,8000),.25);ELF(t+.35,.26);t=H('j2:so');zegar(t+.2,t+2,.5,.13)
    t=H('j3');stopa(t,t+2.6,.3,.17);[fx(t+i*.4,bell(91+(i%3)*4,.4),.05) for i in range(7)];crowd(2.8,.12,H('j3:looking'),seed=26);u=tt(2.8);fx(H('j3:looking'),filt(R.normal(0,1,len(u)),1500,5000)/4,.08)
    t=H('j4');spk(t,.9,.25);slide(t+.2,0,.7,.18);crunch(t+.92,1.0);t=H('j4:nobody');Tap(t+.5,.35);Tap(t+.7,.35);Buzz(t+1.5,.28);t=H('j5');crowd(3,.42,t,seed=27);[ringE(t+q,1,.07) for q in (.1,1.1,2.0)];Pop(t+.4,.38,240);Th(t+.42,.8);papers(t,t+3,.12,.12)
    for i in ('j5:mouse','j5:hamburgers'): t=H(i);slide(t+.02,0,.7,.28);Th(t+.75,1);Pop(t+.95,.36,280)
    pisk(H('j5:mouse')+.1,.22);t=H('j5:they\'d');slide(t,0,2.1,.3);gasp(t+.2,.24);Th(t+2.1,1);t=H('j5:cake');fx(t+.1,nz(.2,200,1500),.3);Th(t+.08,.6);Pop(t+.62,.4,220);puls(t+1.4,t+5,1.05,.42)
    Pop(H('j6:asks')+.32,.34,480);Pop(H('j6:you')+.52,.34,280);wiatr(H('j6'),H('k1'),.05);t=H('j7:pulls');fx(t+.4,nz(.55,350,2600,.6),.34);creak(t+1.8,.6,.10,60);snore(t+3.1,.07)
    # K
    t=H('k1');crowd(1.6,.12,t,300,1700,28);Wh(t+.3,.2,.8);gasp(t+.72,.24);t=H('k1:crowd');Boing(t+.05,.2);crowd(3,.22,t,seed=29);brawo(t+.1,2,.14);t=H('k1:holding');[migawka(t+.1+q,.2) for q in (0,.3,.52,.8,1.15,1.5,1.7,2.05)];[fx(t+.5+i*.7,bell(88+(i%2)*5,.6),.10) for i in range(3)]
    t=H('k2');Pop(t+.1,.4);Th(t+.12,.5);Ding(t+1.6,.28);Pop(t+1.6,.36);t=H('k2:wall');Wh(t+.3,.18,1.2);ELF(t+1.6,.16);t=H('k2:very');Pop(t+.3,.36,300);t=H('k3');tink(t+.15,.16);t=H('k3:somebody');papers(t+.1,t+.7,.3,.08);ELF(t+.65,.3);Pop(t+.7,.4,520)
    t=H('k4');stopa(t,t+.7,.17,.18);Pop(t+.8,.4);t=H('k4:one');[Pop(t+.1+i*.13,.26,360+i*40,-.6+i*.15) for i in range(9)];t=H('k4:most');[Pop(t+.05+r*.25+i*.05,.2,320+r*90+i*25,R.uniform(-.7,.7)) for r in range(3) for i in range(9)];Th(t+1.0,.5)
    t=H('k5');Pop(t+.02,.36);slide(t+.2,1,2.4,.12);drr(t+.2,2.3,.1,8,26);t=H('k5:wasn\'t');Pop(t+.05,.3);Buzz(W('k5','nvidia')+.1,.32);Buzz(W('k5','apple')+.05,.32);t=H('k5:cigarette');Th(t+.05,1.1);Th(t+.2,.6);brawo(t+.2,2.2,.16);fx(t+.4,nz(.5,2500,9000,.3),.14)
    t=H('k6');Pop(t+.05,.36);flip(t+.3,.25);papers(t+.05,t+.3,.18,.08);t=H('k6:dividend');q=t+.1;i=0
    while q<K('k6:dividend')-.1: moneta(q,.10+.0022*i,R.uniform(-.6,.6));q+=max(.035,.26-.006*i);i+=1
    slide(t+1.5,1,3.2,.14);t=H('k6:worth');Th(t+.03,1.3);kasa(t+.05,.8);kasa(t+.5,.45);brawo(t+.1,4.2,.34);monety(t+.3,t+4.4,.08,.14)
    t=H('k7');gasp(t+.3,.22);puls(t+.2,t+2.2,.65,.45);[(Wh(H(i),.22),kolko(H(i)+q,.36)) for i,q in (('k7:hat',.35),('k7:under',.4),('k7:taped',.5))]
    t=H('k8');skwiercz(t,K('k8'),.2);Wh(t,.2);t=H('k8:beat');Wh(t,.25);crowd(1.2,.3,t,seed=30);t=H('k8:made');Wh(t,.25);[Tap(t+.05+i*.09,.2) for i in range(24)];t=H('k8:waited');zegar(t,K('k8:waited'),.4,.26);t=H('k8:you\'d');Pop(t+.6,.4);Th(t+.62,.8);kolko(t+1,.32)
    t=H('k9');Tap(t+.6,.12);t=H('k9:cigarettes');steam(t+.05,.6,.14);Buzz(t+.42,.35);t=H('k9:knew');creak(t+1.2,.6,.1,60);t=H('k10');Pop(t+.3,.25);crowd(3,.08,t,seed=31);t=H('k10:technically');Pop(t+.42,.4,520);Ding(t+.45,.25);t=H('k10:need');Pop(t+.05,.3);[(Pop(W('k10',w)-.08,.34,360+70*i),Ding(W('k10',w)+.1,.2,82+2*i)) for i,w in enumerate(('four','about','never'))]
    t=H('k10:ever');puls(t+.05,t+2.5,.5,.5);t=H('k11');[(Pop(t+i*3.2/6.2,.34,360+60*i),Wh(t+i*3.2/6.2,.14,.2)) for i in range(5)];t=H('k11:got');[fx(t+i*.03,nz(.05,1500,7000),.06) for i in range(24)];brawo(t+.15,3.8,.28);ding3(t+.2,.24);tut(t+.5,.10,523,.4);tut(t+.8,.10,659,-.4)
    t=H('k12');ELF(t+.4,.18);t=H('k12:really');Ding(t+.3,.12);t=H('k13');snore(t+.1,.08);stopa(t+.1,t+1.1,.17,.2);t=H('k13:tag');tink(t+.1,.3);papers(t+.05,t+.3,.2,.08);t=H('k13:asks');Pop(t+.42,.38,480);t=H('k13:buy');Boing(t+.8,.3);tink(t+1.7,.14)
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
m_*=.31;f_*=.56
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
# ciche tło otoczenia, żeby cisza nie była martwa
UL=(110,900,.0040);WN=(60,420,.0030);ZI=(90,600,.0050);CI=(60,320,.0024);MI=(80,1200,.0036)
_t=[('a1',UL),('a2:everything',CI),('a5',UL),('b4',CI),('b5',UL),('c1',WN),('c5',CI),('c8',UL),('c12',MI),('d1',WN),('d2',CI),('d5',UL),('d6',WN),('e1',UL),('e2:safe',WN),('e3',ZI),('e4',CI),('e5',ZI),('f1',WN),('f4',CI),('f6',WN),('g1',UL),('g3',WN),('h1',CI),('h4',WN),('h6',UL),('i1',WN),('i1:drive',MI),('i4',UL),('j1',WN),('j5',MI),('j6',WN),('k1',MI),('k5',CI),('k7',WN),('k9',MI),('k11',CI),('k12',MI)]
_s=[0]+[H(i) for i,_ in _t[1:]]+[T['dur']]
for (i,k),a,b in zip(_t,_s,_s[1:]): bed(max(0,a-.2),min(b+.2,N/sr),*k)
y=AMB+v+m_*(1-MD*sc)+f_*(1-.62*sc)
if __name__=='__main__':
    np.savez(S+'stems.npz',v=v.astype(np.float32),m=(m_*(1-MD*sc)).astype(np.float32),f=(f_*(1-.62*sc)).astype(np.float32))
    def sv(n,x): x=np.clip(x,-1,1);w=wave.open(S+n,'w');w.setparams((2,2,sr,0,'NONE',''));w.writeframes((x.T*32700).astype('<i2').tobytes())
    sv('mix0.wav',y*.8)
