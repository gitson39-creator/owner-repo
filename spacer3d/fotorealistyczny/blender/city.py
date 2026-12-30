# układ okolicy (metry, układ strony: x na wschód, z na południe, ulica na y=-25.6) -> layout.json + maski terenu
import numpy as np,json,sys;from PIL import Image,ImageDraw
R='/tmp/claude-0/s/020109963714/scratchpad/sp2/';rng=np.random.default_rng(7);r=rng.random
ROADX=[36+104*k for k in range(-15,17)]   # ulice N-S (park i rzeka bez ulic)
ROADZ=[-34+98*k for k in range(-15,16)]
B=[];T=[];C=[];P=[]   # budynki [x0,x1,z0,z1,h,typ,odcień,dach], drzewa [x,z,h,gatunek,odcień], auta, ścieżki
def b(x0,x1,z0,z1,h,t,roof=None):B.append([round(float(v),2) for v in(x0,x1,z0,z1,h)]+[t,int(r()*6),roof if roof is not None else(1 if t in(2,3) and r()<.62 else 0)])
PATCH=[]
river=lambda x:800<x<1160
park=lambda x,z:(50<x<336 and -230<z<262)
def tree(x,z,h,s=None):T.append([round(float(x),2),round(float(z),2),round(float(h),2),int(rng.choice(3,p=(.45,.3,.25))) if s is None else s,round(float(r()),3)])
def inb(x,z,m=2.5):
  for q in NB:
    if q[0]-m<x<q[1]+m and q[2]-m<z<q[3]+m:return True
  return -1.5-m<x<27.5+m and -1.5-m<z<23+m
# ── najbliższe podwórko (nasz kwartał: x -68+8..28, z -26..56)
b(8.9,26,18,23,28.9,6,0);b(13.5,26,23,45,19.2,0,0);b(-12,13.5,33,45,16,0,0);b(-58,-45,-18,45,19.5,2);b(-45,-24,33,45,16.5,3)
own=(-68,36,-34,64)
# ── kwartały
for xi,x in enumerate(sorted(ROADX)[:-1]):
  X=sorted(ROADX);x1=X[xi+1]
  if x1-x>110:continue
  for z in ROADZ[:-1]:
    z1=z+98;cx,cz=(x+x1)/2,(z+z1)/2
    if (x,z)==(-68,-34) or river(cx) or park(cx,cz):continue
    a0,a1,c0,c1=x+10,x1-10,z+10,z1-10;u=x+30+r()*22;w=z+28+r()*22;PATCH.append((u,w,u+14+r()*10,w+14+r()*8,1 if r()<.55 else 3));PATCH.append((u+4,w,u+7,z1,2));PATCH.append((x,w+5,x1,w+7.5,2));d=np.hypot(cx,cz);k=r()
    if cz<-34 and cx<340 and cx>-400 and k<.75: # osiedle bloków w zieleni na północy
      if r()<.5:b(a0+4,a1-4-r()*14,c0+6,c0+18,[16.5,30,33][int(r()*3)],1);b(a0+10+r()*10,a1-4,c1-20,c1-8,[16.5,27,33][int(r()*3)],1)
      else:b(a0+6,a0+18,c0+4,c1-4-r()*14,[16.5,30][int(r()*2)],1);b(a1-20,a1-8,c0+4+r()*12,c1-4,[16.5,33][int(r()*2)],1)
      for _ in range(int(15 if d<700 else 7)):T.append([a0+r()*(a1-a0),c0+r()*(c1-c0),9+r()*9,-1,0])
    elif k<.1: # skwer
      for _ in range(26 if d<700 else 12):T.append([a0+r()*(a1-a0),c0+r()*(c1-c0),10+r()*9,-1,0])
    else: # zabudowa obrzeżna z podwórkiem
      ty=[2,3,0][int(rng.choice(3,p=(.42,.33,.25)))];w=12.5
      for side in range(4):
        L0,L1=(a0,a1) if side<2 else (c0+w,c1-w);u=L0
        while u<L1-6:
          e=min(L1,u+16+r()*22);e=L1 if L1-e<9 else e;h=(15.6+r()*8 if ty!=0 else 16+r()*10);t=ty if r()<.75 else [2,3,0][int(r()*3)]
          if r()>.07:
            if side==0:b(u,e,c0,c0+w,h,t)
            elif side==1:b(u,e,c1-w,c1,h,t)
            elif side==2:b(a0,a0+w,u,e,h,t)
            else:b(a1-w,a1,u,e,h,t)
          u=e
      for _ in range(7 if d<700 else 3):T.append([a0+20+r()*(a1-a0-40),c0+20+r()*(c1-c0-40),8+r()*7,-1,0])
# ── wieżowce i PKiN
SK=[]
pk=(-1500,-560)
for w,h0,h1 in[(110,0,30),(70,30,90),(48,90,150),(36,150,175),(27,175,196),(18,196,205)]:SK.append([pk[0]-w/2,pk[0]+w/2,pk[1]-w/2,pk[1]+w/2,h0,h1,5])
for x,z,w,h in[(-1350,-790,30,310),(-1630,-410,26,192),(-1500,-1010,34,220),(-1250,-910,28,160),(-1500,-700,24,170),(-1170,-470,30,130),(-1500,-250,28,150),(-1330,-600,32,140),(-1420,-880,30,180)]:SK.append([x-w/2,x+w/2,z-w/2,z+w/2,0,h,4])
B=[q for q in B if not any(s[0]-6<q[1] and s[1]+6>q[0] and s[2]-6<q[3] and s[3]+6>q[2] for s in SK)]
NB=[q for q in B if abs(q[0])<420 and abs(q[2])<420]
T0=T;T=[]
def far_ok(x,z):
  return not any(q[0]-3<x<q[1]+3 and q[2]-3<z<q[3]+3 for q in(NB if abs(x)<400 and abs(z)<400 else B))
for x,z,h,_,_ in T0:
  if far_ok(x,z):tree(x,z,h)
# drzewa uliczne w odległości do 650 m
for X in ROADX:
  if abs(X)>700:continue
  for z in np.arange(-640,640,9.5):
    if min(abs(z-q) for q in ROADZ)<11 or (50<X<336 and -232<z<262):continue
    for s in(-7.4,7.4):
      if r()<(.8 if abs(X)<150 else .5):tree(X+s+r()*.6,z+r()*2,10+r()*6,0 if r()<.7 else None)
for Z in ROADZ:
  if abs(Z)>700:continue
  for x in np.arange(-640,640,9.5):
    if min(abs(x-q) for q in ROADX)<11 or (50<x<336 and -200<Z<240):continue
    for s in(-7.4,7.4):
      if r()<(.72 if abs(Z)<150 else .45) and not(-3<x<27 and s>0 and Z==-34 and r()<.35):tree(x+r()*2,Z+s+r()*.6,10+r()*5,0 if r()<.7 else None)
# nasze podwórko
for x,z,h in[(-8,-14,13),(-20,-8,15),(-30,4,14),(-14,10,12),(-34,20,15),(-20,24,13),(-8,27,10),(3,27,9),(-36,-16,14),(-27,-20,13),(9,29,8)]:tree(x+r()*2,z+r()*2,h)
# park: staw (150,-40) 48x24, polany, aleje
pond=lambda x,z:((x-150)/(48*(1+.1*np.sin(3*np.arctan2(z+40,x-150)))))**2+((z+40)/(24*(1+.16*np.cos(2*np.arctan2(z+40,x-150)+1))))**2
glade=[(105,60,34,24),(230,40,40,28),(210,-150,36,24),(95,-150,26,20),(260,170,38,30),(120,180,30,28)]
paths=[[(50,-20),(85,-8),(125,2),(170,-2),(215,-20),(260,-60),(336,-80)],[(50,-90),(90,-85),(130,-84),(180,-90),(240,-120),(336,-150)],[(92,-8),(84,40),(98,100),(90,160),(110,262)],[(215,-20),(235,85),(215,140),(230,262)],[(98,100),(160,92),(235,85),(336,95)],[(92,-8),(88,-50),(90,-85),(70,-150),(80,-230)],[(260,-60),(262,-160),(250,-230)]]
def spl(p,n=24):
  p=np.array(p,float);q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]);o=[]
  for i in range(1,len(q)-2):
    t=np.linspace(0,1,n,endpoint=False)[:,None];a,b_,c,d=q[i-1:i+3];o.append(.5*(2*b_+(c-a)*t+(2*a-5*b_+4*c-d)*t*t+(3*b_-a-3*c+d)*t**3))
  return np.vstack(o+[p[-1:]])
PP=[spl(p) for p in paths];allp=np.vstack(PP)
n=0
while n<900:
  x,z=52+r()*284,-228+r()*488
  if pond(x,z)<1.12 or np.min(np.hypot(allp[:,0]-x,allp[:,1]-z))<2.6 or any(((x-g[0])/g[2])**2+((z-g[1])/g[3])**2<1 and r()<.93 for g in glade):continue
  tree(x,z,11+r()*11);n+=1
# brzeg rzeki
for z in np.arange(-900,900,11):
  for x in(792+r()*5,1168+r()*6):
    if r()<.6:tree(x,z+r()*6,9+r()*9)
# auta: parkujące wzdłuż ulic w pobliżu + kilka w ruchu
for X in ROADX:
  if abs(X)>260:continue
  for z in np.arange(-330,330,5.6):
    if min(abs(z-q) for q in ROADZ)<13 or (50<X<336 and -232<z<262):continue
    for s in(-1,1):
      if r()<.52:C.append([round(X+s*4.55,2),round(float(z+r()*.5),2),0 if r()<.5 else 180,int(r()*9),int(r()*2)])
    if r()<.05:C.append([round(X+(1.6 if r()<.5 else -1.6),2),round(float(z),2),0,int(r()*9),int(r()*2)])
for Z in ROADZ:
  if abs(Z)>260:continue
  for x in np.arange(-330,330,5.6):
    if min(abs(x-q) for q in ROADX)<13 or 50<x<336:continue
    for s in(-1,1):
      if r()<.5:C.append([round(float(x+r()*.5),2),round(Z+s*4.55,2),90 if r()<.5 else 270,int(r()*9),int(r()*2)])
json.dump(dict(B=B,SK=SK,T=T,C=C),open(R+'layout_nowy.json','w'));print('budynki',len(B),'drzewa',len(T),'auta',len(C),'blisko<120m',sum(np.hypot(t[0]-11,t[1]-8)<120 for t in T))
# ── maski: R=typ (0 trawa,1 asfalt,2 chodnik,3 ścieżka,4 woda,5 podwórko, 6 znaki)
def mask(cx,cz,size,N,fn):
  k=N/size;im=Image.new('L',(N,N),0);d=ImageDraw.Draw(im);q=lambda x,z:((x-cx+size/2)*k,(z-cz+size/2)*k);rc=lambda x0,z0,x1,z1,c:d.rectangle([*q(x0,z0),*q(x1,z1)],fill=c)
  XR=ROADX;big=3000
  gap=lambda X,z0,z1:None
  for x0,x1 in[(a,a+104) for a in sorted(ROADX)]:pass
  for X in XR:rc(X-9.2,-big,X+9.2,big,2)
  for Z in ROADZ:
    rc(-big,Z-9.2,big,Z+9.2,2)
  for a in PATCH:rc(*a[:4],a[4])
  for q0 in B:rc(q0[0]-2.6,q0[2]-2.6,q0[1]+2.6,q0[3]+2.6,2)
  # pas zieleni przy drzewach
  for X in XR:
    for s in(-1,1):rc(X+s*7.4-.75,-big,X+s*7.4+.75,big,7)
  for Z in ROADZ:
    for s in(-1,1):rc(-big,Z+s*7.4-.75,big,Z+s*7.4+.75,7)
  for X in XR:
    for Z in ROADZ:rc(X-9.2,Z-9.2,X+9.2,Z+9.2,2)
  for X in XR:rc(X-5.92,-big,X+5.92,big,8)
  for Z in ROADZ:rc(-big,Z-5.92,big,Z+5.92,8)
  for X in XR:rc(X-5.7,-big,X+5.7,big,1)
  for Z in ROADZ:rc(-big,Z-5.7,big,Z+5.7,1)
  if size<1300:
    for X in XR:
      for z in np.arange(-700,700,8):
        if min(abs(z-g) for g in ROADZ)>14:rc(X-.07,z,X+.07,z+4,6)
      for Z in ROADZ:
        for s in(-1,1):
          for u in np.arange(-5.2,5.2,1.0):rc(X+u,Z+s*11-1.8,X+u+.5,Z+s*11+1.8,6);rc(X+s*11-1.8,Z+u,X+s*11+1.8,Z+u+.5,6)
    for Z in ROADZ:
      for x in np.arange(-700,700,8):
        if min(abs(x-g) for g in ROADX)>14:rc(x,Z-.07,x+4,Z+.07,6)
  # park przykrywa ulice
  rc(47.2,-229,337,258,0)
  for p in PP:
    w=1.7*k;d.line([q(*a) for a in p],fill=3,width=max(1,int(2*w)))
    for a in p:u=q(*a);d.ellipse([u[0]-w,u[1]-w,u[0]+w,u[1]+w],fill=3)
  t=np.linspace(0,2*np.pi,240);rr=[1/np.sqrt(pond(150+np.cos(a),-40+np.sin(a))) for a in t];d.polygon([q(150+np.cos(a)*v,-40+np.sin(a)*v) for a,v in zip(t,rr)],fill=4)
  rc(800,-3500,1160,3500,4)
  # podwórko: trawa, chodnik przy budynkach, alejka
  rc(-3.2,-24.8,26,-.2,0);rc(-6,-3,-.2,24,2);rc(-6,-3,26,-.15,2);rc(8,-24.8,14,-3,2);rc(-44,28,13,32.8,2);rc(-10,-24.8,-6,32,0);rc(-44.8,-2,-6,1,2);rc(-26,1,-23,28,2)
  im.save(R+fn)
if len(sys.argv)<2:
  mask(11,8,160,8192,'m_near.png');mask(60,0,800,8192,'m_mid.png');mask(-200,0,5000,8192,'m_far.png')
