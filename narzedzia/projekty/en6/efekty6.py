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
