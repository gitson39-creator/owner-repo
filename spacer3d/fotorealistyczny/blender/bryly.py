# domy z prawdziwą bryłą: z pudełek układu robi segmenty, uskoki, ryzality, oficyny, wykusze, a potem elementy 3D
# (balkony, gzymsy, lukarny, kominy, maszynownie). Wejście layout_v2.json, wyjście layout.json (B, SK, T, C, D)
import json,math,numpy as np
from collections import Counter
R='/tmp/claude-0/s/020109963714/scratchpad/sp2/';L=json.load(open(R+'layout_v2.json'));Y0=-25.6
ROADX=[36+104*k for k in range(-15,17)];ROADZ=[-34+98*k for k in range(-15,16)]
FAC=[(9.6,12.8,3.2),(10.8,11.2,2.8),(9,14.4,3.6),(8.4,14.4,3.6),(8,13.6,3.4),(8,14,3.5),(9.6,12.8,3.2)]
far=lambda b:math.hypot((b[0]+b[1])/2-11,(b[2]+b[3])/2-8)
NEAR=440;DET=330
def street(b):   # która ściana wychodzi na ulicę: 0 wsch, 1 zach, 2 płd, 3 płn
  c=[(min(abs(x-b[1]) for x in ROADX if x>b[1]),0),(min(abs(b[0]-x) for x in ROADX if x<b[0]),1),(min(abs(z-b[3]) for z in ROADZ if z>b[3]),2),(min(abs(b[2]-z) for z in ROADZ if z<b[2]),3)]
  return min(c)
B=[];extra=[]
for i,b in enumerate(L['B']):
  x0,x1,z0,z1,h,t,ti,rf=b;q=np.random.default_rng(1000+i);d=far(b)
  if d>NEAR or t in(4,5):B.append(b);continue
  w,l=x1-x0,z1-z0;ax=0 if w>=l else 1;L_=max(w,l);S_=min(w,l)
  if i==0:B.append(b);continue                       # wyższa część naszego budynku zostaje
  if t==1 and L_>24:                                 # blok: przesunięte segmenty różnej wysokości, jak na prawdziwych osiedlach
    n=max(2,round(L_/21.6));e=np.linspace(0,L_,n+1);of=[(1.5 if k%2 else 0)*(1 if q.random()<.85 else 0) for k in range(n)];up=[2.8*int(q.random()<.35) for k in range(n)]
    for k in range(n):
      a,c=e[k],e[k+1];s=of[k];B.append([round(v,2) for v in((x0+a,x0+c,z0+s,z1+s) if ax==0 else(x0+s,x1+s,z0+a,z0+c))]+[round(h+up[k],2),t,ti,0])
    continue
  if t in(0,6) and h>12.5 and q.random()<.72:        # nowy dom: ostatnie piętro cofnięte, z tarasem
    f=3.2;B.append([x0,x1,z0,z1,round(h-f,2),t,ti,0]);g=2.3;m=1.4;k=street(b)[1]
    i0=[x0+(g if k in(1,2,3) or ax==1 else m),x1-(g if k in(0,2,3) or ax==1 else m),z0+(g if k in(0,1,3) or ax==0 else m),z1-(g if k in(0,1,2) or ax==0 else m)]
    if L_>30 and q.random()<.5:                      # dwa cofnięte skrzydła z przerwą
      if ax==0:c=(i0[0]+i0[1])/2;B.append([*(round(v,2) for v in(i0[0],c-3,i0[2],i0[3])),h,t,ti,0]);B.append([*(round(v,2) for v in(c+3,i0[1],i0[2],i0[3])),h,t,ti,0])
      else:c=(i0[2]+i0[3])/2;B.append([*(round(v,2) for v in(i0[0],i0[1],i0[2],c-3)),h,t,ti,0]);B.append([*(round(v,2) for v in(i0[0],i0[1],c+3,i0[3])),h,t,ti,0])
    else:B.append([*(round(v,2) for v in i0),h,t,ti,0])
    continue
  B.append(b)
  if t in(2,3):
    ds,k=street(b);W=FAC[t][0]
    if k in(0,1) and ax==1 or k in(2,3) and ax==0:
      u0,u1=(x0,x1) if ax==0 else(z0,z1);o=1.1
      if L_>20 and q.random()<.6:                    # ryzalit: wysunięta środkowa część z własnym dachem
        c=(u0+u1)/2;hw=W/2 if L_<30 else W*2/3;hh=round(h+1.5,2);mid=S_*.62
        r={0:(x1-mid,x1+o,c-hw,c+hw),1:(x0-o,x0+mid,c-hw,c+hw),2:(c-hw,c+hw,z1-mid,z1+o),3:(c-hw,c+hw,z0-o,z0+mid)}[k];B.append([*(round(v,2) for v in r),hh,t,ti,1 if rf else 0])
      elif L_>13 and q.random()<.5:                  # wykusz na rogu
        s=u0 if q.random()<.5 else u1-W/3*1.0;ww=W/3
        r={0:(x1-2,x1+o,s,s+ww),1:(x0-o,x0+2,s,s+ww),2:(s,s+ww,z1-2,z1+o),3:(s,s+ww,z0-o,z0+2)}[k];B.append([*(round(v,2) for v in r),round(h+2.2,2),t,ti,1])
      if L_>17 and q.random()<.5:                    # oficyna w podwórku
        s=u0+1+q.random()*max(L_-11,0);ln=9+q.random()*5;ww=W;hh=round(h-3.6*(1+int(q.random()<.4)),2)
        r={0:(x0-ln,x0+1,s,s+ww),1:(x1-1,x1+ln,s,s+ww),2:(s,s+ww,z0-ln,z0+1),3:(s,s+ww,z1-1,z1+ln)}[k]
        if not any(r[0]<c[1] and r[1]>c[0] and r[2]<c[3] and r[3]>c[2] for c in L['B'] if c is not b and far(c)<NEAR+80) and s+ww<u1:B.append([*(round(v,2) for v in r),hh,t,ti,1 if q.random()<.4 else 0])
print('budynki',len(L['B']),'->',len(B),'blisko',Counter(b[5] for b in B if far(b)<DET))
NB=[b for b in B if far(b)<NEAR+60];NA=np.array([b[:5] for b in NB])
def T_ok(t):
  if math.hypot(t[0]-11,t[1]-8)>NEAR+60:return True
  return not ((NA[:,0]-1.8<t[0])&(t[0]<NA[:,1]+1.8)&(NA[:,2]-1.8<t[1])&(t[1]<NA[:,3]+1.8)).any()
n0=len(L['T']);L['T']=[t for t in L['T'] if T_ok(t)];print('drzewa',n0,len(L['T']))
# ── elementy 3D: [x0,x1,z0,z1,y0,y1,kolor,rodzaj] (rodzaj 0 pełne, 1 szkło balustrady, 2 kraty)
D=[];PL=[(.68,.66,.61),(.50,.47,.42),(.74,.72,.67),(.82,.82,.80),(.05,.05,.055),(.35,.36,.37),(.35,.17,.11),(.62,.44,.24),(.40,.41,.42),(.10,.13,.15),(.30,.13,.09),(.19,.20,.21),(.80,.88,.88),(.42,.20,.12)]
C=dict(pl=0,pl2=1,trim=2,white=3,anth=4,metal=5,kom=6,panel=7,jed=8,okno=9,dach=10,grafit=11,szklo=12,dachowka=13)
def hidden(x,z,y,me):  # czy punkt siedzi w innym domu
  return any((NA[j,0]<x<NA[j,1] and NA[j,2]<z<NA[j,3] and y<Y0+NA[j,4]) for j in me)
for bi,b in enumerate(NB):
  dd=far(b)
  if dd>DET or b[5] in(4,5):continue
  x0,x1,z0,z1,h,t,ti,rf=b;y1=Y0+h;W,H,F=FAC[t];q=np.random.default_rng(5000+bi)
  me=[j for j in range(len(NB)) if j!=bi and NA[j,0]<x1+3 and NA[j,1]>x0-3 and NA[j,2]<z1+3 and NA[j,3]>z0-3]
  S0=lambda *a:D.append(list(a)+[t*6+ti%6+1 if a[6] in(0,1,2) else 0])
  floor=min([Y0]+[0]) # podstawa
  # dla cofniętego piętra: elementy tylko powyżej dachu niższej części
  base=max([Y0]+[Y0+NA[j,4] for j in me if NA[j,0]-.1<=x0 and NA[j,1]+.1>=x1 and NA[j,2]-.1<=z0 and NA[j,3]+.1>=z1 and NA[j,4]<h])
  for f,(ox,oz,dx,dz,nx,nz) in enumerate(((x1,z1,0,-1,1,0),(x0,z0,0,1,-1,0),(x0,z1,1,0,0,1),(x1,z0,-1,0,0,-1))):
    ln=abs(x1-x0) if dz==0 else abs(z1-z0);nu=max(1,round(ln/W*3)/3);sc=ln/(nu*W)
    def bx(s0,s1,a,c,d0,d1,col,kind=0,chk=None):
      ms=(s0+s1)/2*sc
      if a<base+.3 and base>Y0+1:return False
      if hidden(ox+dx*ms+nx*(d1*.6+.05),oz+dz*ms+nz*(d1*.6+.05),(a+c)/2,me):return False
      xs=sorted((ox+dx*s0*sc+nx*d0,ox+dx*s1*sc+nx*d1));zs=sorted((oz+dz*s0*sc+nz*d0,oz+dz*s1*sc+nz*d1));S0(*xs,*zs,a,c,C[col],kind);return True
    nt=int(math.ceil(nu-1e-6));rows=int(math.ceil((y1-base)/H))
    for k in range(nt):
      u=k*W
      for r in range(rows):
        yb=y1-(r+1)*H
        for fl in range(4):
          y=yb+fl*F
          if y<Y0+2.2 or y<base-.1:continue
          if t in(0,6) and u+6.4<=nu*W+.05:
            if bx(u+3.3,u+6.4,y-.2,y+.02,0,1.45,'white' if t==0 else 'trim'):
              gl=t==6 or fl%2;kd=1 if gl else 2;cl='szklo' if gl else 'anth'
              bx(u+3.32,u+6.38,y+.06,y+1.02,1.40,1.43,cl,kd);bx(u+3.32,u+3.35,y+.06,y+1.02,.02,1.4,cl,kd);bx(u+6.35,u+6.38,y+.06,y+1.02,.02,1.4,cl,kd)
              if dd<170:bx(u+3.3,u+6.4,y+1.02,y+1.08,1.39,1.45,'metal' if gl else 'anth')
          if t==1 and u+8.05<=nu*W+.05:
            c=['panel','white','trim','pl2'][(ti+(fl%2)*(ti%2))%4]
            if bx(u+5.15,u+8.05,y-.16,y+.03,0,.62,'pl2'):bx(u+5.15,u+8.05,y+.03,y+1.05,.50,.60,c);bx(u+5.15,u+5.21,y+.03,y+1.05,0,.52,'white');bx(u+7.99,u+8.05,y+.03,y+1.05,0,.52,'white')
          if t==2 and fl%2==0 and u+5.55<=nu*W+.05 and bx(u+3.45,u+5.55,y-.12,y+.06,0,1.05,'trim'):
            bx(u+3.47,u+5.53,y+.08,y+1.05,1.0,1.03,'anth',2);bx(u+3.47,u+3.50,y+.08,y+1.05,.02,1.0,'anth',2);bx(u+5.50,u+5.53,y+.08,y+1.05,.02,1.0,'anth',2)
          if t in(2,3) and dd<150:
            p=W/3;hw=.6 if t==2 else .62
            for i in range(3):
              c=u+p*(i+.5)
              if c+hw>nu*W:continue
              bx(c-hw-.28,c+hw+.28,y+3.25,y+3.37,0,.24,'trim')
              if not((t==2 and i==1 and fl%2==0) or (t==3 and i==0 and fl%2)):bx(c-hw-.2,c+hw+.2,y+.75,y+.85,0,.17,'trim')
    if t in(2,3):
      for r in range(rows):
        for fl in range(4):
          y=y1-(r+1)*H+fl*F
          if y>Y0+2.5:bx(0,nu*W,y-.1,y+.1,0,.14 if fl%2 else .21,'trim')
      bx(-.3/sc,nu*W+.3/sc,y1-.30,y1+.02,0,.52,'trim');bx(-.1,nu*W+.1,y1-.75,y1-.30,0,.24,'trim')
      bx(0,nu*W,Y0,Y0+1.1,0,.10,'pl2')
    elif base>Y0+1 or True:
      bx(-.08/sc,nu*W+.08/sc,y1-.12,y1+.03,-.42,.08,'metal' if t!=1 else 'jed')
    if t==1:
      # klatka schodowa: wysunięty pion ze szkłem, daszek nad wejściem
      if ln>15 and f==[2,0][0 if x1-x0>=z1-z0 else 1]:
        c=nu*W*.5
        for s in([c] if ln<32 else[nu*W*.27,nu*W*.73]):
          k=round(s/W)*W;
          if 1.4<k<nu*W-1.4:bx(k-1.35,k+.45,Y0,y1+1.6,0,1.25,'pl2');[bx(k-.95,k+.05,yy,yy+1.7,1.2,1.29,'okno') for yy in np.arange(Y0+3.2,y1-1,2.8)];bx(k-1.7,k+.8,Y0+2.6,Y0+2.8,1.2,2.6,'pl2')
  w,l=x1-x0,z1-z0
  if rf==1:
    HH=min(w,l)*.3;P=lambda x,z:y1+min(HH,max(0,min(x-x0,x1-x,z-z0,z1-z))/(min(w,l)*.45+.01)*HH)
    # kominy: przy kalenicy, z czapą
    for _ in range(max(1,int(w*l/110))):
      x=x0+w*(.25+.5*q.random());z=z0+l*(.25+.5*q.random())
      if hidden(x,z,y1+2,me):continue
      a=.75 if w>=l else .32;c=.32 if w>=l else .75;ct=P(x,z)+1.5
      S0(x-a,x+a,z-c,z+c,y1+.2,ct,C['kom' if ti%2 else 'trim'],0);S0(x-a-.1,x+a+.1,z-c-.1,z+c+.1,ct,ct+.12,C['grafit'],0)
    # lukarny na połaciach wzdłuż dłuższych ścian
    if min(w,l)>9 and max(w,l)>14 and q.random()<.8:
      n=int((max(w,l)-7)/4.5)
      for sd in(-1,1):
        for k in range(n):
          s=3.5+((max(w,l)-7)-(n-1)*4.5)/2+k*4.5;yb=y1+.35
          if w>=l:
            x=x0+s;zf=z0+1.0 if sd<0 else z1-1.0;zi=zf-sd*3.2
            if hidden(x,zf,y1+1,me):continue
            S0(x-.75,x+.75,*sorted((zf,zi)),yb,yb+1.75,C['trim'],0);S0(x-.5,x+.5,*sorted((zf,zf+sd*.04)),yb+.35,yb+1.55,C['okno'],0);S0(x-.95,x+.95,*sorted((zf+sd*.18,zi)),yb+1.75,yb+1.9,C['grafit'],0)
          else:
            z=z0+s;xf=x0+1.0 if sd<0 else x1-1.0;xi=xf-sd*3.2
            if hidden(xf,z,y1+1,me):continue
            S0(*sorted((xf,xi)),z-.75,z+.75,yb,yb+1.75,C['trim'],0);S0(*sorted((xf,xf+sd*.04)),z-.5,z+.5,yb+.35,yb+1.55,C['okno'],0);S0(*sorted((xf+sd*.18,xi)),z-.95,z+.95,yb+1.75,yb+1.9,C['grafit'],0)
  else:
    n=int(w*l/70)+1
    for _ in range(n):
      k=q.random();x=x0+1.8+q.random()*max(w-3.6,.1);z=z0+1.8+q.random()*max(l-3.6,.1)
      if hidden(x,z,y1+.3,me):continue
      if k<.3 and min(w,l)>9:S0(x-1.5,x+1.5,z-1.3,z+1.3,y1-.3,y1+2.3,C['pl2' if t!=1 else 'metal'],0);S0(x-1.65,x+1.65,z-1.45,z+1.45,y1+2.3,y1+2.42,C['jed'],0)
      elif k<.55:S0(x-.6,x+.6,z-.4,z+.4,y1,y1+.85,C['jed'],0)
      elif k<.8:S0(x-.22,x+.22,z-.22,z+.22,y1,y1+1.1,C['metal'],0)
      else:S0(x-.03,x+.03,z-.03,z+.03,y1,y1+3.4,C['metal'],0);S0(x-.5,x+.5,z-.02,z+.02,y1+2.9,y1+2.96,C['metal'],0)
D.sort(key=lambda a:math.hypot((a[0]+a[1])/2-11,(a[2]+a[3])/2-8))
L['B']=B;L['D']=[[round(v,2) for v in a[:6]]+a[6:] for a in D];L['PAL']=PL;json.dump(L,open(R+'layout.json','w'))
r=[math.hypot((a[0]+a[1])/2-11,(a[2]+a[3])/2-8) for a in D];print('elementy',len(D),{k:int(np.searchsorted(r,k)) for k in(60,100,150,220,330)})
