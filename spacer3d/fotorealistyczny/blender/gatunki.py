# gatunki, szerokości koron i krzewy: layout_stary.json -> layout.json
import json,numpy as np
R='/tmp/claude-0/s/020109963714/scratchpad/sp2/';L=json.load(open(R+'layout_stary.json'));g=np.random.default_rng(3);B=np.array([b[:4] for b in L['B']]+[[-.2,26,-.15,18]],float);T=[]
dist=lambda x,z:np.hypot(np.maximum(np.maximum(B[:,0]-x,x-B[:,1]),0),np.maximum(np.maximum(B[:,2]-z,z-B[:,3]),0)).min()
for x,z,h,s,ti in L['T']:
  u=g.random();fam=(3 if u<.12 else 0) if s==0 else (2 if u<.8 else 0) if s==1 else (1 if u<.62 else 3)
  d=dist(x,z);h2=h*(1+.12*g.random()) if fam!=3 else h*1.08;sq=float(np.clip((d+.8)/({0:.30,1:.33,2:.38,3:.22}[fam]*h2),.45,1.))
  T.append([x,z,round(h2,2),int(fam*2+(g.random()<.5)),ti,round(sq,2)])
# krzewy: wzdłuż ścian w pobliżu, w parku w grupach
n=0
def krzew(x,z,h,sq=1.5):
  T.append([round(float(x),2),round(float(z),2),round(float(h),2),int(g.integers(0,4)),round(float(g.random()),3),round(float(sq),2)])
for b in L['B']:
  if np.hypot((b[0]+b[1])/2-11,(b[2]+b[3])/2-8)>190:continue
  for (ax,az,bx,bz,nx,nz) in((b[0],b[2],b[1],b[2],0,-1),(b[0],b[3],b[1],b[3],0,1),(b[0],b[2],b[0],b[3],-1,0),(b[1],b[2],b[1],b[3],1,0)):
    ln=np.hypot(bx-ax,bz-az);u=g.random()*4
    while u<ln-1:
      if g.random()<.5:
        for _ in range(int(g.integers(2,6))):
          x,z=ax+(bx-ax)*u/ln+nx*(1.5+g.random()*.5),az+(bz-az)*u/ln+nz*(1.5+g.random()*.5)
          rx=(x-36+5200)%104;rz=(z+34+4900)%98
          if u<ln-1 and dist(x,z)>1.1 and min(rx,104-rx)>9.4 and min(rz,98-rz)>9.4:krzew(x,z,.9+g.random()*1.0,1.5)
          u+=1.1+g.random()*.5
      u+=3+g.random()*7
for _ in range(150):
  x,z=52+g.random()*150,-150+g.random()*300
  if ((x-150)/54)**2+((z+40)/30)**2<1:continue
  for _ in range(int(g.integers(2,7))):krzew(x+g.normal(0,2.2),z+g.normal(0,2.2),1.3+g.random()*2.2,1.35)
for x,z in[(-10,-9),(-11,-4),(-9,5),(-12,16),(-4,26.5),(12,28.5),(-22,-14),(-30,10),(15,-13),(20,-15),(4,-14)]:
  for _ in range(5):krzew(x+g.normal(0,1.1),z+g.normal(0,1.1),1.1+g.random()*1.2,1.4)
L['T']=T;json.dump(L,open(R+'layout.json','w'));print(len(T),np.bincount([t[3] for t in T]))
