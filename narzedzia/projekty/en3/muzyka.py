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
