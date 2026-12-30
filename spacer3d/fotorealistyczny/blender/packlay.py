# cienie między domami + zapis układu dla strony
import numpy as np,json,math
R='/tmp/claude-0/s/020109963714/scratchpad/sp2/';L=json.load(open(R+'layout.json'));L['B']+=[[-.2,22.9,-.15,9.3,25.3,6,0,2],[-.2,8.9,9.3,18,25.3,6,0,2],[8.9,26,9.3,18,29.0,6,0,0]];B=np.array([[*b[:5]] for b in L['B']],np.float64)
OWN=np.array([[-.2,22.9,-.15,9.3,28.8],[-.2,8.9,9.3,16.65,28.8],[8.9,26,9.3,18,28.9]]);A=np.vstack([B,OWN])
p,t=math.radians(62),math.radians(145);sx,sy,sz=math.sin(p)*math.sin(t),math.cos(p),math.sin(p)*math.cos(t);hh=math.hypot(sx,sz);dx,dz,sl=sx/hh,sz/hh,sy/hh;print('słońce',dx,dz,sl)
def shadow(px,pz):  # do jakiej wysokości punkt jest w cieniu
  o=np.zeros(len(px))
  for a in range(0,len(px),2000):
    x=px[a:a+2000,None];z=pz[a:a+2000,None];t0=np.maximum((np.where(dx>0,A[:,0],A[:,1])-x)/dx,(np.where(dz>0,A[:,2],A[:,3])-z)/dz);t1=np.minimum((np.where(dx>0,A[:,1],A[:,0])-x)/dx,(np.where(dz>0,A[:,3],A[:,2])-z)/dz)
    h=np.where((t1>t0)&(t1>.6),A[:,4]-np.maximum(t0,0)*sl,0);o[a:a+2000]=np.maximum(h.max(1),0)
  return o
x0,x1,z0,z1,H=B.T;e=.4
# wschodnia ściana: końce z0,z1; północna: końce x0,x1
E0=shadow(x1+.05,z0+e);E1=shadow(x1+.05,z1-e);N0=shadow(x0+e,z0-.05);N1=shadow(x1-e,z0-.05)
out=[]
for i,b in enumerate(L['B']):out+=[*b[:5],b[5],b[6],b[7],*(round(float(min(v[i],99)),1) for v in(E0,E1,N0,N1))]
T=np.array([t[:3] for t in L['T']]);sh=shadow(T[:,0],T[:,1])/T[:,2]   # część wysokości w cieniu
tr=[]
for i in np.argsort(np.hypot(T[:,0]-11,T[:,1]-8)):
  t=L['T'][i];tr+=[round(t[0],1),round(t[1],1),round(t[2],1),t[3],round(t[4],2),round(float(min(sh[i],1.5)),2),t[5]]
# auta: słońce zasłaniają domy albo korony drzew
C=[];cx=np.array([[c[0],c[1]] for c in L['C']],float);cs=shadow(cx[:,0],cx[:,1]);TT=np.array([[t[0],t[1],t[2],t[5]] for t in L['T'] if abs(t[0])<330 and abs(t[1])<400 and t[2]>6])
for c,s0 in zip(L['C'],cs):
  v=TT[:,:2]-[c[0],c[1]];al=v@np.array([dx,dz]);pr=np.abs(v@np.array([-dz,dx]));y=al*sl;sun=1. if s0<1 else 0.
  k=(al>0)&(pr<TT[:,2]*.26*TT[:,3])&(np.abs(y-TT[:,2]*.58)<TT[:,2]*.36);sun*=.18 if k.any() else 1.
  C.append([*c,sun])
L['C']=C
json.dump(dict(B=out,SK=[q for s in L['SK'] for q in s],T=tr,C=[q for c in L['C'] for q in c]),open(R+'site/assets/city/layout.json','w'),separators=(',',':'));print(len(out)//12,len(tr)//7,'w cieniu',(sh>.5).mean())

D=L['D'];P=np.array([d[:6] for d in D]);m=np.c_[(P[:,0]+P[:,1])/2,(P[:,2]+P[:,3])/2];sd=shadow(m[:,0],m[:,1])
r=np.zeros(len(D),dtype=[('p','<i2',6),('k','u1',4)]);r['p']=np.round((P-[0,0,0,0,-25.6,-25.6])/.02).astype(np.int16);r['k'][:,0]=[d[6] for d in D];r['k'][:,1]=[d[7] for d in D];r['k'][:,2]=np.clip(sd/.2,0,255).astype(np.uint8);r['k'][:,3]=[d[8] for d in D]
r.tofile(R+'site/assets/city/domy.bin');print('elementy',len(D),r.nbytes)
