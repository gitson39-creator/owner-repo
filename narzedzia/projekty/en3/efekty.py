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
