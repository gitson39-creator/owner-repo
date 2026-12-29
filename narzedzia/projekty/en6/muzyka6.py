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
