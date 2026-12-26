# Muzyka (własna synteza), efekty (synteza + narzedzia/sfx) i miks z lektorem -> mix.wav + stemy
import numpy as np,json,subprocess,wave,sys
from numpy.fft import rfft,irfft,rfftfreq
S='/tmp/claude-0/s/020109963714/scratchpad/en1/';LIB='/home/user/owner-repo/narzedzia/sfx/s%d.mp3'
sr=44100;T=json.load(open('times.json'));N=int(T['dur']*sr);R=np.random.default_rng(7)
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
# melodie: (nuta,ile ćwierci), 0=pauza ; po 16 ćwierci
TH1=[(74,.5),(75,.5),(78,.5),(79,1),(78,.5),(75,.5),(74,.5),(69,.5),(74,.5),(75,.5),(78,1),(75,.5),(74,1),(0,.5),(79,.5),(81,.5),(82,.5),(81,1),(79,.5),(78,.5),(75,.5),(78,.5),(75,.5),(74,2),(0,1)]
TH2=[(69,1),(74,.5),(76,.5),(77,1),(76,.5),(74,.5),(71,1.5),(74,.5),(71,1),(0,1),(69,1),(74,.5),(76,.5),(77,.5),(79,.5),(77,.5),(76,.5),(73,1),(76,1),(69,1),(0,1)]
TAV=[(71,.5),(74,.5),(79,1),(74,.5),(79,.5),(76,.5),(79,.5),(84,1),(79,.5),(76,.5),(78,.5),(81,.5),(78,.5),(74,.5),(78,.5),(81,.5),(79,1),(83,.5),(79,.5),(79,1),(0,1),(0,1),(0,1.5)]
TRI=[(74,1),(78,.5),(81,1.5),(78,.5),(74,.5),(73,1),(76,.5),(81,1.5),(76,1),(74,1),(78,.5),(83,1.5),(81,.5),(78,.5),(79,1),(83,.5),(81,.5),(79,.5),(78,.5),(76,.5),(74,.5)]
SAD=[(74,1.5),(75,.5),(74,1),(70,1),(72,1.5),(74,.5),(75,2),(74,1),(72,.5),(70,.5),(69,1),(66,1),(67,3),(0,1)]
def mel(inst,seq,t0,t1,bt,g,p=0,tr=0,loop=16):
    t=t0
    while t<t1-.05:
        u=t
        for n,l in seq:
            if n and u+l*bt*.9<t1: add(M,u+J(),inst(n+tr,round(l*bt*.93,3)),g*(1+J(.06)),p)
            u+=l*bt
        t+=loop*bt
def comp(ch,t0,t1,bt,style,g=1):
    k=0;t=t0
    while t<t1-.1:
        r,tri=CH[ch[(k//4)%len(ch)]];q=k%4
        if style=='pizz':
            add(M,t+J(),pz(r if q%2==0 else (r+7 if q==1 else r-5 if r>40 else r+7),.9),.62*g,-.1)
            for n in tri: add(M,t+bt/2+J(),pz(n,.4,.5,6),.15*g,.3)
        if style=='mar':
            add(M,t+J(),pz(r if q in(0,2) else r+7,.8),.5*g,-.15)
            for j,n in enumerate([tri[0],tri[2],tri[1],tri[2]][q:q+1]+[tri[(q+1)%3]+12]): add(M,t+j*bt/2+J(),mar(n),.3*g,.35-.7*(j%2))
        if style=='tav':
            add(M,t+J(),pz(r if q%2==0 else r+7,.7),.7*g,-.1)
            for n in tri: add(M,t+bt/2+J(),pz(n,.3,.5,8),.24*g,.35);
            add(M,t+bt/2,tek(0),.16*g,.2)
        if style=='slow':
            if q==0: add(M,t,pz(r,1.6,.5,1.5),.6*g)
            add(M,t+J(),pz(tri[q%3],1.2,.5,2),.3*g,.3)
        if style=='drv':
            for j in range(2): add(M,t+j*bt/2+J(),pz(r+(12 if j else 0),.35,.5,6),.55*g,-.1)
            for j,n in enumerate(tri[:2]): add(M,t+bt/2*j+J(),mar(n+12,.3),.2*g,.4-.8*j)
        if style=='tri':
            add(M,t+J(),pz(r,.9),.6*g)
            if q%2==0:
                for n in tri: add(M,t,brs(n,round(bt*1.7,3)),.12*g,.3)
        t+=bt;k+=1
def perc(t0,t1,bt,pat,g=1):
    k=0;t=t0;e=bt/2
    while t<t1-.05:
        c=pat[k%len(pat)]
        if c=='D': add(M,t+J(.003),doum(),.62*g)
        if c=='T': add(M,t+J(.003),tek(0),.3*g,.25)
        if c=='k': add(M,t+J(.003),tek(1),.16*g,-.25)
        if c=='B': add(M,t,bigd(),.8*g)
        if c!='.': add(M,t+J(.003),shk(),.07*g,.45)
        t+=e;k+=1
def fadeM(t0,t1): # wycisz muzykę po t0
    a,b=int(t0*sr),int(t1*sr);M[:,a:b]*=np.linspace(1,0,b-a)
def pads(ch,t0,t1,bar,g,tr=0):
    t=t0;k=0
    while t<t1-.3:
        r,tri=CH[ch[k%len(ch)]];d=round(min(bar*1.12,t1-t+.4),3)
        for j,n in enumerate([r+12]+tri): add(M,t,pad(n+tr,d),g*(.8 if j else 1),(-.5,.5,-.2,.3)[j])
        t+=bar;k+=1
def ending(t,ch='D',g=1):
    r,tri=CH[ch]
    for n in [r]+tri+[tri[0]+12]: add(M,t,pz(n,1.4),.4*g)
MQ='D.TkD.T.';MS='DkTkDDTk'
def music():
    b=60/112;t=.15 # HOOK
    comp(['D','D','Cm','D','Gm','D','Eb','D'],t,16.5,b,'pizz');mel(cl,TH1,t+b*4,13.0,b,.2,-.2);perc(t+b*8,16.5,b,MQ,.55);mel(cl,TH1[13:],13.1,16.6,b,.2,-.2)
    b=60/104;t=Sg('s1')-.1 # STAWKA
    comp(['Dm','G','Dm','A'],t,W('s3','zero')-.2,b,'mar');mel(cl,TH2,t+b*8,W('s3','zero')-.4,b,.15,-.2)
    t=Sg('s4')-.05;comp(['D','Eb','D','Cm'],t,Sg('a1')-.3,b,'pizz',.9);perc(t,Sg('a1')-.3,b,MQ,.7);mel(ney,TH1,t+b*4,Sg('a1')-.4,b,.15,.2)
    b=60/100;t=Sg('a1')-.05;e=W('a5','you',2)-.2 # CUD 1
    comp(['D','Gm','D','Eb'],t,e,b,'pizz',.95);perc(t+b*4,e,b,MQ,.8);mel(cl,TH1,t+b*8,e,b,.15,-.2,-12 if 0 else 0)
    # napięcie: tremolo
    x=W('a5','flashlight')+.5;u=e
    while u<x: k=(u-e)/(x-e);[add(M,u,pz(n+int(k*3),.25,.5,7),.1+.3*k,.2) for n in (50,57,62)];u+=.11
    add(M,e,pad(38,round(x-e,3)),.5)
    t=W('a7','almost')+.75
    for i,(n,l) in enumerate([(74,.5),(78,.5),(81,.9)]): add(M,t+i*.33,cl(n,l*.6+.1),.2)
    b=60/108;t=Sg('b1')-.05;e=W('b2','but')-.15 # BRYGADA
    comp(['Dm','A','Dm','G'],t,Sg('b2')-.2,b,'slow',1);perc(t,Sg('b2')-.2,b,'D...D.T.',.7);comp(['Gm','D'],Sg('b2')-.1,e,b,'slow',1);perc(Sg('b2')-.1,e,b,'B...B...',.6)
    b=60/126;t=W('b2','but');e=W('b4','but')-.1;comp(['G','C','D','G'],t,e,b,'tav');mel(cl,TAV,t+b*8,e,b,.2,-.25);mel(ney,TAV,t+b*40,e,b,.1,.3,12);perc(t,e,b,'D.T.D.T.',.55)
    t=Sg('c1')-.1;pads(['Dm','Bb','Gm','A'],t,W('c1','show')-.4,4.2,.42);mel(ney,[(74,2),(76,1),(77,3),(76,1),(74,1),(73,2),(69,4),(0,2)],t+1,W('c1','show')-.6,.62,.13,.2)
    b=60/92;t=Sg('c3');e=W('c3','carving')-.15;comp(['Dm','Am','Bb','A'],t,e,b,'slow',.85);pads(['Dm','Am','Bb','A'],t,e,b*4,.3)
    b=60/132;t=W('c3','carving');comp(['D','Eb'],t,Sg('c4')-.15,b,'drv',.8);perc(t,Sg('c4')-.15,b,MS,.6)
    b=60/118;t=Sg('c5')+.6;e=TF-1.5;comp(['D','Gm','D','Eb','D','Gm','Cm','D'],t,e,b,'drv',.85);perc(t,e,b,MQ,.8);mel(cl,TH1,t+b*4,e,b,.16,-.2)
    b=60/118;t=Sg('c8');comp(['D','A','Bm','G'],t,Sg('d1')-.3,b,'tri');perc(t,Sg('d1')-.3,b,MS,.9);mel(brs,TRI,t,Sg('d1')-.4,b,.18)
    b=60/104;t=Sg('d1');e=W('d2','taken')-.35;comp(['Dm','G','Dm','A'],t,e,b,'mar',.9)
    b=60/80;t=Sg('d3')-.05;e=Sg('d4')-.2;perc(t,e,b,'B...B.D.',.8);pads(['Dm','Eb','Dm','Cm'],t,e,b*4,.4);mel(brs,[(62,2),(63,1),(62,1),(66,2),(63,1),(62,1),(57,2),(62,2),(0,4)],t+b*4,e,b,.24)
    b=60/100;t=Sg('d5')-.05;e=W('d5','cut')-.35;comp(['Gm','D','Cm','D'],t,e,b,'pizz',.85)
    t=W('d5','fine')+.3;b=60/96;comp(['Dm','A','Dm','A'],Sg('d7')-.05,W('d7','nobody')-.3,b,'mar',.85)
    t=Sg('d8')-.05;x=W('d8','button')+.5;u=t;pads(['Dm','Eb'],t,x,4,.35)
    while u<x: k=(u-t)/(x-t);[add(M,u,pz(n+int(k*4),.22,.5,8),.06+.26*k,.2) for n in (50,57,62)];u+=.12
    add(M,Sg('d8')+1,bigd(),.6);add(M,Sg('d8')+2.6,bigd(),.6)
    b=60/104;t=Sg('e2')-.05;comp(['Dm','G','Dm','A'],t,W('e3','nothing')-.3,b,'mar');mel(cl,TH2,t+b*16,W('e3','nothing')-.4,b,.13,-.2)
    b=60/132;t=Sg('e4')+1.2;e=W('e6','phone')+.55;comp(['D','D','Gm','Gm','Eb','Eb','D','D'],t,e,b,'drv');perc(t,e,b,MS,.95);mel(cl,TH1,t+b*8,e,b,.18,-.25);mel(ney,TH1,W('e5','and'),e,b,.12,.25,12)
    b=60/66;t=Sg('f1')-.05;comp(['Gm','Cm','D','Gm'],t,Sg('f4')-.6,b,'slow',.85);mel(cl,SAD,t+b*4,Sg('f4')-.7,b,.17,-.15,-12 if 0 else 0)
    pads(['Gm','Eb'],Sg('f4'),Sg('f5')-.2,4.6,.3)
    t=Sg('f7');u=tt(TS-t);add(M,t,np.sin(2*np.pi*36.7*u)*(u/u[-1])**2*.8+.5*np.sin(2*np.pi*55*u)*(u/u[-1])**2,.6) # narastanie
    for q,ch in enumerate(['D','Bb','Gm','D']): # zaćmienie
        r,tri=CH[ch]
        for j,n in enumerate([r,r+12]+tri+[x+12 for x in tri]): add(M,TS+.9+q*2.15,pad(n,2.6),.42,(-.6,.6,-.3,.3,0,.5,-.5,.2)[j])
    for i,n in enumerate([74,78,81,86,85,81,78,74]): add(M,TS+2.2+i*.8,bell(n),.12,(-1)**i*.5)
    pads(['Dm','Bb','F','C'],Sg('g1')-.05,W('g3','you',1)-.3,4.4,.42)
    for i in range(24):
        t=Sg('g1')+.6+i*.92
        if t<W('g3','you',1)-1: add(M,t,bell([74,77,81,84,82,77,74,72][i%8],1.8),.075,(-1)**i*.6)
    pads(['Dm','Bb','Gm','A'],W('g3','you',1),Sg('g4')-.2,2.5,.45)
    pads(['Dm','A'],Sg('g4')+1.2,Sg('g5')-.2,2.6,.25)
    b=.5;t=Sg('g5');k=0
    while t<TB-.7: add(M,t,pz(38 if k%4<2 else 39,.3,.5,6),.45);add(M,t+b/2,pz(50,.2,.5,9),.18,.3);t+=b;k+=1
    b=60/118;t=TB+.9;e=Sg('i1')-.2;comp(['D','A','Bm','G'],t,e,b,'tri',1.05);perc(t,e,b,MS,.95);mel(brs,TRI,t,e,b,.2);mel(ney,TRI,t,e,b,.1,.3,12)
    b=60/108;t=Sg('i1')-.05;e=W('i2','but')-.15;comp(['G','C','D','G'],t,e,b,'pizz',.95);perc(t,e,b,MQ,.7);mel(ney,TAV,t+b*4,e,b,.15,.2)
    b=60/92;t=W('i2','but');comp(['Dm','A','Bb','A'],t,W('i3','hoodie')-.4,b,'mar',.9)
    b=60/118;t=W('j1','yes')-.02;comp(['D','A','Bm','G'],t,Sg('j2')-.1,b,'tri',1.05);perc(t,Sg('j2')-.1,b,MS,.9);mel(brs,TRI,t,Sg('j2')-.1,b,.2)
    t=Sg('j3')+.1;b=.72;seq=[74,77,81,77,73,76,81,76,70,74,77,74,69,73,76,73] # pozytywka
    k=0
    while t+k*b<Sg('j4')-.3: add(M,t+k*b,bell(seq[k%16]+12,1.6),.13,.3*(-1)**k);(k%4==0) and add(M,t+k*b,pz([38,45,46,45][(k//4)%4],1.6,.5,1.4),.45);k+=1
    pads(['Dm','A'],Sg('j6')-.1,Sg('j7')-.2,3.4,.3)
    b=.62;t=Sg('j7')+.2;comp(['G','C','G','D'],t,Sg('j8')-.1,b,'slow',.8);mel(cl,[(74,1),(79,2),(76,1),(74,2),(71,2)],t,Sg('j8')-.1,b,.13)
    b=60/104;t=Se('j9')+1.35;e=T['dur']-1.6;comp(['D','Gm','Eb','D'],t,e,b,'pizz',1);mel(cl,TH1,t+b*2,e,b,.2,-.2);perc(t+b*4,e,b,MQ,.6);ending(t+b*20 if t+b*20<T['dur']-.8 else e)
TC=W('a7','almost')+1.0;TF=Sg('c7')+2.05;TU=Sg('d10')-.15;TS=Sg('f8')+.55;TB=Sg('g7')+1.0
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
def sfx():
    for s,k in [('s1','w'),('a1','w'),('b1','i'),('c1','i'),('c5','w'),('d1','w'),('e1','w'),('f1','i'),('g1','i'),('i1','w'),('j1','i'),('j3','w')]: tr(Sg(s)-.1,k)
    slurp(.18);slurp(.5);Pop(1.02,.45,260);fx(1.02,lib(3141,0,.7),.18);Wh(1.6,.25,.9);Pop(W('h1','phone')-.15,.4);Buzz(W('h1','phone')+.35,.22)
    t=Sg('h2');Wh(t-.1);fx(t+.72,lib(403,0,2.0,.8),.35);Th(t+.75,.9);t=W('h2','you',1)-.1;Wh(t,.35);[fx(t+.35+i*.21,pop(320+i*90,700+i*60,.07),.2,(-1)**i*.5) for i in range(5)];Wh(W('h2','and')-.05);Tap(W('h2','flashlight'),.4);shutter(W('h2','camera')+.02,.35);[fx(W('h2','song')+i*.09,mar(74+i*4),.22) for i in range(3)]
    ELF(Sg('h3')-.1,.35);fx(Sg('h3'),lib(462,0,3.3,.7),.14);Pop(Sg('h4')-.12,.5,700);drop(Sg('h4')+.3,.2);donk(Sg('h4')+.75,.3)
    t=Sg('h5');Wh(t);[fx(t+.35+i*.36,pop(1320,1320,.07,1),.1) for i in range(3)];Buzz(W('h5','no')-.02,.4);[Tap(q,.12) for q in np.arange(W('h5','four')-.05,W('h5','four')+.9,.07)];Ding(W('h5','four')+1.05,.18);Wh(Se('h5')+.35,.2);donk(Se('h5')+1.1,.22)
    Tap(W('s1','maps')-.4);Pop(W('s1','maps')+.05,.25);Tap(W('s1','search')-.15);[Tap(W('s1','search')+i*.045,.1) for i in range(14)];Buzz(W('s1','search')+.55,.2);Tap(W('s1','nobody')-.1);[Pop(W('s1','nobody')+.12+i*.2,.28,380+i*80) for i in range(3)]
    Th(W('s2','2471')+.12,.8);fx(W('s2','2471')+.1,lib(400,0,.8,.4),.2);Pop(W('s2','brown')-.25,.35);Buzz(W('s2','brown')+.1,.18);[Ding(W('s2','polished')-.1+i*.18,.12,88+i*2) for i in range(3)];slide(W('s2','hurts')-.3,1,.3,.15)
    Th(W('s3','zero')-.02,1.0);Boing(W('s3','zero')+.25,.22);fx(W('s3','zero')+.8,nz(1.8,300,1100),.09)
    for w in ('beetle','hippo','jackal'): Wh(W('s4',w)-.75,.16,.6)
    [fx(W('s4','beetle')+i*.09,pop(1500,1200,.03),.18) for i in range(4)];fx(W('s4','hippo'),pop(120,80,.4,1.5),.4);fx(W('s4','jackal'),pop(300,420,.25,1.5),.2);steps(W('s4','room')-1.2,W('s4','room')-.1,.16,.14);slide(W('s4','room')-.1,1,.35,.2);Th(W('s4','room')+.4,.5);Pop(W('s4','hoodie')-.1,.4);ELF(W('s4','hoodie')+.05,.25)
    Pop(W('s5','three')-.1);Wh(W('s5','three',1)-.1,.35);[fx(W('s5','three',1)+.08+i*.1,bell(81+i*4,1),.2) for i in range(3)]
    donk(Sg('a1')+.8,.15);steps(Sg('a2')+.3,Sg('a2')+2.4,.17,.1);slide(W('a2','climb'),1,.4,.15);Pop(W('a2','god')-.5,.45);steps(W('a3','wrote')-.2,W('a3','wrote')+.4,.12,.2)
    [fx(Sg('a3')+.4+i*.12,nz(.06,800,4000),.14) for i in range(12)];[(drop(W('a3','vowels')-.15+i*.13,.13),fx(W('a3','vowels')+.62+i*.13,lib(2182,0,.3,.1),.25)) for i in range(4)]
    Pop(W('a4','onion')-.1,.4);fx(W('a4','onion')+.55,lib(2814,0,.5,.1),.16);Wh(W('a5','you',1)-.1,.2);Wh(W('a5','up')-.1,.25);t=W('a5','flashlight')+.55;fx(t,pop(2400,1800,.03),.5);ELF(t+.04,.3)
    t=Sg('a6')-.1;fx(t,lib(473,0,2.3),.0);fx(t,pop(70,52,2.4,1.2),.5);fx(t+.3,pad(50,2.2),.25);cr=[(t+2.5+i*.27) for i in range(5)];[fx(q,pop(2600,2300,.05,6),.12,.4) for q in cr]
    Buzz(W('a7','gone')-.08,.45);steps(W('a7','well')-.2,W('a7','well')+2.6,.15,.09);meow(TC+.12,.22);Ding(TC,.22);Pop(TC+.02,.3,500)
    for i in range(2): fx(Sg('b1')+1.0+i*1.1,filt(nz(.6,70,420)*(.6+.4*np.sin(2*np.pi*11*tt(.6))),60,500),.5)
    steps(Sg('b1'),Sg('b2')-.2,.27,.1);fx(Sg('b2')-.1,nz(3.1,2500,6000,.1),.035);[ (fx(q,nz(.05,1500,8000),.4),fx(q-.12,nz(.14,900,3000),.16)) for q in (W('b2','whips')+.05,W('b2','whips')+.62)]
    t=W('b2','but')-.1;fx(t,nz(.45,1200,7000,.4),.5);[ (Pop(W('b2',w)-.06,.4,f),Th(W('b2',w)+.02,.3)) for w,f in (('bread',300),('beer',420),('beef',240))]
    Wh(W('b3','drunkards')-.25,.3);fx(W('b3','drunkards')+.05,lib(3157,0,.6,.2),.18);fx(W('b3','of',1)+.9,lib(477,0,2.6,.8),.10);steps(W('b3','your')-.9,W('b3','your'),.18,.14)
    steps(Sg('b4'),W('b4','pay')-.3,.25,.12);[fx(q,bell(93,.7),.16) for q in (W('b4','beer')+.05,W('b4','beer')+.6)];crowd(3.2,.10,W('b4','pay')-.1)
    cracks(Sg('c1'),Sg('c2')-Sg('c1')-.1);fx(Sg('c1'),lib(1209,0,5,.8),.0);shutter(W('c1','take')+.55,.7);Wh(W('c1','show')-.2,.22);fx(W('c1','him',1 if len([q for q in T['words'] if q[3]=='c1' and q[0].lower()=='him'])>1 else 0)+.35,lib(967),.25)
    [fx(Sg('c2')+.5+i*1.05,lib(498,0,.9,.4),.3) for i in range(4)];
    Pop(W('c3','picture')-.3,.3);Th(W('c3','statue')-.1,.7);fx(W('c3','spirit')-.35,lib(2350,0,1.7,.6),.16);Pop(W('c3','live')-.15,.35);t0=W('c3','carving');[fx(q,lib(1485,0,.12,.06),.12) for q in np.arange(t0,Sg('c4')-.2,.286)];Ding(W('c3','rich')-.2,.2)
    shutter(Sg('c4')+.05,.35);Ding(W('c4','second')-.05,.28);crowd(3.0,.22,Sg('c5')+.3,seed=4);[Wh(q,.22,.3) for q in (Sg('c6'),W('c6','bakers')-.4,W('c6','brewers')-.3,W('c6','somebody')-.1)];crowd(1.3,.2,Sg('c6'),seed=5);bleat(W('c6','goat')+.05,.3);steps(W('c6','squeeze'),W('c6','squeeze')+1.2,.08,.12);fx(W('c6','squeeze')+.6,lib(2814,0,.6,.1),.14)
    ticks(Sg('c7')+.9,TF-Sg('c7')-1.0,.33,.0);shutter(TF,.75);bleat(TF+.75,.2);[Tap(q,.1) for q in np.arange(Sg('c8')+.1,Sg('c8')+1.4,.07)];fx(Sg('c8')+.75,lib(462,1,3.4,1.0),.2)
    [fx(Sg('d1')+.45+i*.11,pop(500+R.integers(0,500),900,.05),.09,R.uniform(-.6,.6)) for i in range(38)];Ding(W('d1','million')-.1,.22);Th(W('d2','taken'),1.0);fx(W('d2','taken'),nz(.12,300,2500),.4)
    [add(F,W('d3','king')-.7+i*.22,brs(n,l),.28) for i,(n,l) in enumerate([(62,.2),(62,.2),(69,.7)])];ELF(W('d3','sun')-.4,.18);[Pop(W('d3','owns')+i*.17,.26,300+i*35,R.uniform(-.5,.5)) for i in range(9)];Th(W('d3','shepseskaf')-.1,.8);fx(Sg('d4')+.1,pop(82,70,2.6,1),.35)
    Wh(W('d5','and')-.1,.25);t=W('d5','cut');fx(t,nz(.2,2500,9000),.35);Pop(W('d5','off')-.05,.5,500);fx(W('d5','off')+.05,lib(967),.2);[honk(W('d5','off')+.35+i*.33,.1) for i in range(1)];fx(W('d5','back')+.05,lib(871),.3);Pop(W('d5','back'),.4);honk(W('d5','fine')-.1,.42);honk(W('d5','fine')+.75,.3)
    fx(W('d6','flashlight')+.28,pop(2400,1800,.03),.4);[fx(W('d7','song')-.35+i*.08,mar(74+i*4),.2) for i in range(3)];Wh(W('d7','bass')-.1,.25);t=W('d7','drop');Th(t,1.3);fx(t,bigd(),1.1);fx(t+.05,lib(403,0,1.0,.5),.2)
    steps(Sg('d8')+.05,Sg('d8')+2,.39,.2);t=W('d8','button')+.4;Tap(t,.55)
    t=Sg('d9')-.1;[fx(t+i*.16,mar(n,1.0),.3) for i,n in enumerate([79,83,86])];[fx(q,pop(1250,1250,.05,1),.05) for q in np.arange(Sg('d9')+1.2,TU-.4,.8)]
    fx(TU,pop(700,60,.6,1.6),.5);[Tap(q,.12) for q in np.arange(TU+1,TU+2.0,.08)];steps(TU+2.4,Sg('e1')-.2,.2,.12);
    fx(W('e1','morning')-.2,bell(74,1.6),.22);Ding(W('e2','electricity')-.05,.3);[fx(W('e2','put')+.35+i*.1,lib(1485,0,.2,.1),.16) for i in range(2)];fx(W('e2','sour')-.2,lib(1209,0,1.4,.5),.18);spk(W('e2','battery'),2.4,.16);[Pop(W('e2',w)-.08,.32,f) for w,f in (('copper',360),('lead',300),('beer',440))]
    Boing(W('e3','nothing')-.05,.18);[Pop(W('e3','make')+i*.07,.1,300+i*18,R.uniform(-.7,.7)) for i in range(32)];Th(W('e3','thousand')-.2,.9)
    fx(W('e4','drunkards')-.2,lib(462,1,2.4,.9),.2);steps(Sg('e5')-.1,W('e5','copper')-.1,.18,.12)
    for w,n in (('copper',0),('lead',0),('beer',0),('copper',1),('lead',1),('beer',1)): t=W('e5',w,n)-.05;Wh(t,.2,.25);(fx(t+.12,lib(1485),.22) if w!='beer' else fx(t+.05,filt(nz(.55,300,2600)*(.7+.3*np.sin(2*np.pi*14*tt(.55))),200,2600),.32))
    spk(W('e5','and'),Sg('e6')-W('e5','and')-.1,.14);fx(W('e5','and'),sum(np.sin(2*np.pi*50*k*tt(4))/k for k in (1,2,3,5))*np.sin(np.linspace(0,np.pi,4*sr))**.5*.3,.18);ELF(W('e5','most')-.1,.2)
    t=W('e6','phone')+.55;fx(t,nz(.08,300,2500),.4);[fx(q,nz(.09,300,1400),.22,(-1)**i*.3) for i,q in enumerate(np.arange(t+.5,Sg('e7')-.3,.36))]
    fx(Sg('e7')-.1,filt(nz(4.2,60,420,.2),50,420),.10);ticks(Sg('e7')+.1,W('e7','floor')-Sg('e7')-.1,.5,.09);Pop(W('e7','floor')+.5,.35)
    for i in range(3):
        t=Sg('e8')+1.25+i*1.25
        if t<Sg('f1')-.5: fx(t,pop(300,760,.09,1.2),.3);fx(t+.08,nz(.05,300,1200),.12)
    fx(Sg('e8')+.3,lib(2182,0,.2,.1),.12)
    fx(W('f1','worse')-.02,bigd(),.5);Wh(W('f1','not'),.2,.5);steps(Sg('f2'),W('f2','north')-.3,.21,.17);[Tap(q,.1) for q in np.arange(W('f2','north')-.1,W('f2','buto')-.1,.13)];Pop(W('f2','buto')-.1,.35);Pop(W('f2','which')+.4,.25)
    Boing(W('f3','zero')+.05,.0);donk(W('f3','donkey')+.1,.3);donk(W('f3','like')+.02,.4);Th(W('f3','like')+.45,.7)
    slide(W('f4','climb')-.1,1,.5,.12);steps(W('f4','few'),W('f4','few')+2.2,.17,.1);[ [fx(W('f4','laugh')+q*.95+i*.17,filt(sum(np.sin(2*np.pi*f*k*tt(.12))/k for k in range(1,8))*np.sin(np.pi*tt(.12)/.12),300,1800),.10,(-1)**q*.5) for i in range(4)] for q,f in enumerate((190,240,165))]
    Wh(W('f5','up'),.2,.5);Tap(W('f5','button')+.15,.45);[fx(W('f6','nothing')+.5+i*.5 if 0 else Sg('f6')+.9+i*.33,pop(2600,2300,.05,6),.09,.4) for i in range(4)];Tap(W('f7','press')+.22,.45)
    # zaćmienie
    add(F,TS,bigd(),1.5);fx(TS,pop(90,30,1.6,1.6),1.0);fx(TS+.02,lib(2903,0,2.6,1),.22);fx(TS+.9,lib(967),.28);crowd(5.0,.16,TS+1.4,seed=9);fx(TS+3.0,lib(462,2,4.2,1.8),.10);fx(TS+.3,filt(nz(7.4,90,700,.3),80,700),.12)
    fx(Sg('g1')+.2,nz(.1,300,2000),.3);Pop(W('g1','before')-.05,.35);Wh(W('g1','slid')-.2,.2,1.2);fx(W('g1','front'),bell(62,2),.25);fx(W('g1','shadow')-.2,nz(1.6,150,700),.2);Pop(W('g1','north')-.25,.3)
    fx(Sg('g2')+.2,nz(2.4,150,700),.2);Pop(W('g2','real')-.1,.35);Pop(W('g2','buto')-.12,.4);fx(W('g3','moon'),lib(967),.13);Wh(W('g3','you',1)-.1,.25)
    Pop(W('g4','turn')-.15,.4)
    for t in np.arange(W('g5','press')+.0,W('g5','wait')-.25,2*np.pi/5): Tap(t+.3,.4)
    for t in np.arange(W('g5','press',1)-.2+.12,Sg('g6')-.2,2*np.pi/13): Tap(t,.4)
    fx(W('g5','wait')-.1,np.concatenate([pop(2600,2300,.05,6)]),.12);ticks(Sg('g6')+.3,W('g6','longest')-Sg('g6'),.5,.16)
    for i,n in enumerate([79,81,83,79,76]): add(F,W('g6','longest')+.35+i*.2,ney(n+5,.2),.0)
    u=tt(1.0);fx(TB-1.0,nz(1.0,400,5000)[::1]*np.linspace(0,1,sr)**2,.35);fx(TB,lib(871),.4);fx(TB,bell(86,2.2),.3);add(F,TB,bigd(),.9);fx(TB+1.1,lib(462,0,5.2,1.6),.26);fx(Sg('g8')+.2,lib(462,3,4.5,1.2),.2)
    fx(Sg('i1'),filt(nz(4.6,150,900,.2),120,900),.10);[Pop(q,.35,f) for q,f in ((Sg('i1')+.25,300),(W('i1','and')+.05,360),(W('i1','every')+.05,430))]
    [ (Th(W('i2','for')+.08+i*.5,.45)) for i in range(5)];Th(W('i2','flat')-.15,.8);fx(W('i2','flat')-.1,lib(2182),.3);Boing(W('i2','box')+.1,.2);Pop(W('i2','nobody')+.05,.35)
    [fx(q,nz(.07,2500,7500),.16) for q in (W('i3','eclipse')-.35,W('i3','eclipse')-.15,W('i3','eclipse')+.05,W('i3','others')+.65,W('i3','others')+.8,W('i3','hoodie')-.45,W('i3','hoodie')-.25)];Pop(W('i3','hoodie')+.1,.3)
    [Tap(q,.1) for q in np.arange(W('j1','yes'),W('j1','yes')+2.2,.07)];fx(W('j1','yes')+.05,lib(462,0,4.6,.35),.24);Ding(W('j1','million')+1.4,.0)
    fx(W('j2','god')-.05,pop(420,150,.6,1.4),.22);steps(Sg('j3')+.3,W('j3','stone')-.2,.55,.16);fx(W('j3','dark')-.5,lib(189,0,1.2,.4),.3);Th(W('j3','dark')-.12,.7)
    steps(W('j3','every')-.05,W('j3','opens')-.4,.4,.15);fx(W('j3','opens')-.2,lib(195,0,1.0,.4),.28);fx(W('j3','washes')-.05,lib(1209,0,.9,.3),.32);fx(W('j3','dresses')-.1,nz(.3,900,4000),.2);Ding(W('j3','dresses')+.35,.16);fx(W('j3','puts')+.0,lib(2182,0,.3,.1),.18);fx(W('j3','closes')-.15,lib(189,0,1.0,.3),.3);Th(W('j3','closes')+.33,.6);[fx(q,nz(.28,1800,7000),.15) for q in np.arange(W('j3','sweeps')-.05,Sg('j4')-.25,.35)]
    q=Sg('j4');r=.5
    while q<Sg('j5')-.45: Th(q,.32);r=max(.09,r*.86);q+=r
    [fx(W('j5','let')-.3+i*.17,lib(2182,0,.3,.1),.32) for i in range(6)];[drop(W('j5','vowels')-.1+i*.05,.08) for i in range(4)]
    fx(W('j6','date')-.02,bell(62,2.2),.3);fx(W('j6','date'),bigd(),.4);[fx(W('j7','food')+.5+i*.26,nz(.07,700,4500),.22) for i in range(3)];meow(W('j7','cat')+.3,.2);purr(W('j7','cat')+.8,Sg('j8')-W('j7','cat')-1.0,.22)
    Buzz(W('j9','no')-.05,.4);fx(Se('j9')+1.3,filt(nz(7.5,2600,5200,.2)*(.5+.5*np.sign(np.sin(2*np.pi*3.1*tt(7.5)))),2500,5200),.02);Pop(Se('j9')+2.25,.35);purr(Se('j9')+2.6,2.5,.1)
music();sfx()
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
m_*=.235;f_*=.42
def lim(x,c): e=np.abs(x).max(0);e=np.maximum.reduceat(e,np.arange(0,N,441));e=np.interp(np.arange(N),np.arange(len(e))*441,np.maximum(np.maximum(e,np.roll(e,1)),np.roll(e,-1)));return x*np.minimum(1,c/np.maximum(e,1e-6))**.8
f_=lim(f_,.42);m_=lim(m_,.30)
MD=float(sys.argv[1]) if len(sys.argv)>1 else .67
# tło otoczenia: wiatr w dzień, świerszcze w nocy, pogłos sali/świątyni; żeby cisza nie była cyfrowo martwa
AMB=np.zeros((2,N))
def bed(a,b,lo,hi,g,cr=0):
    n=int((b-a)*sr);u=np.arange(n)/sr
    for c in (0,1):
        x=filt(R.normal(0,1,n),lo,hi,2);x/=x.std();x*=.75+.25*np.sin(2*np.pi*.09*u+c+a)
        if cr: x=x*.6+cr*np.sin(2*np.pi*(4150+c*130)*u)*(np.sin(2*np.pi*31*u)>0)*(np.sin(2*np.pi*.8*u+c)>.2)
        x*=np.minimum(1,u/.4)*np.minimum(1,(b-a-u)/.4);AMB[c,int(a*sr):int(a*sr)+n]+=x[:N-int(a*sr)]*g
DAY=(120,700,.0022);NI=(120,500,.0018,.5);RM=(60,320,.0024)
for a,b,k in [(0,Sg('c1'),DAY),(Sg('c1'),Sg('c3'),NI),(Sg('c3'),Sg('d3'),DAY),(Sg('d3'),Sg('e2'),RM),(Sg('e2'),W('e5','and'),NI),(W('e5','and'),Sg('f1'),DAY),(Sg('f1'),Sg('f2'),RM),(Sg('f2'),TS,DAY),(TS,TB,NI),(TB,Sg('j1'),DAY),(Sg('j1'),Se('j9')+1.3,RM),(Se('j9')+1.3,T['dur'],NI)]: bed(a,b,*k)
y=AMB+v+m_*(1-MD*sc)+f_*(1-.42*sc)
if __name__=='__main__':
    np.savez(S+'stems.npz',v=v.astype(np.float32),m=(m_*(1-MD*sc)).astype(np.float32),f=(f_*(1-.42*sc)).astype(np.float32))
    def sv(n,x): x=np.clip(x,-1,1);w=wave.open(S+n,'w');w.setparams((2,2,sr,0,'NONE',''));w.writeframes((x.T*32700).astype('<i2').tobytes())
    y=lim(y,.86);sv('mix.wav',y)
