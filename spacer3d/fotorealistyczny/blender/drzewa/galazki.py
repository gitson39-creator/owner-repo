# atlas gałązek: 4 gatunki x 4 warianty, liście ze skanów (ambientCG, CC0). lisc.webp = kolor+przezroczystość, lisn.webp = normalna XY + numer liścia
import numpy as np,math;from PIL import Image;from scipy import ndimage as nd
R='/tmp/claude-0/s/020109963714/scratchpad/sp2/';C=1024;OUT=512
SP=[('lipa','LeafSet004',.19,(.058,.094,.022),40),('klon','LeafSet010',.27,(.062,.104,.022),24),('dab','LeafSet016',.21,(.056,.084,.022),38),('brzoza','LeafSet024',.115,(.072,.108,.030),85)]
def leaves(k):
  o=np.asarray(Image.open(R+f'ls/{k}/Opacity.jpg').convert('L')).astype(np.float32)/255;c=(np.asarray(Image.open(R+f'ls/{k}/Color.jpg').convert('RGB'))/255.).astype(np.float32)**2.2;n=np.asarray(Image.open(R+f'ls/{k}/NormalGL.jpg').convert('RGB')).astype(np.float32)/127.5-1
  l,m=nd.label(o>.5);s=nd.sum(o>.5,l,range(1,m+1));L=[]
  for i,b in enumerate(nd.find_objects(l)):
    if s[i]<50000:continue
    p=8;b=tuple(slice(max(q.start-p,0),q.stop+p) for q in b);a=o[b]*(nd.binary_dilation(l[b]==i+1,iterations=4))
    cc=c[b];w=a>.9;ix=nd.distance_transform_edt(~w,return_distances=False,return_indices=True);cc=cc[ix[0],ix[1]]   # kolor wylany poza brzeg
    # ogonek na dole: nasada = dolny kraniec
    ys,xs=np.nonzero(a>.5);yb=ys.max();xb=xs[ys>yb-6].mean();L.append((np.dstack([cc,a[...,None]]),n[b],(xb,yb),yb-ys.min()))
  return L
def curve(p,a,L,bend,n=24):
  P=[p];
  for i in range(n):p=(p[0]+math.cos(a)*L/n,p[1]+math.sin(a)*L/n);a+=bend/n;P.append(p)
  return np.array(P)
A=np.zeros((4*OUT,4*OUT,4),np.float32);N=np.zeros((4*OUT,4*OUT,3),np.float32)
for si,(nm,k,LL,alb,cnt) in enumerate(SP):
  S=leaves(k);mean=np.mean([x[0][...,:3][x[0][...,3]>.9].mean(0) for x in S],0);gain=np.array(alb)/mean
  for v in range(4):
    rng=np.random.default_rng(si*10+v+1);u=rng.uniform;im=np.zeros((C,C,4),np.float32);nr=np.zeros((C,C,3),np.float32);nr[...,2]=.5
    # szkielet w jednostkach komórki: nasada (0.5,0.02), do góry
    main=curve((.5+u(-.12,.12),.02),math.pi/2+u(-.28,.28),u(.6,.74),u(-.6,.6));ax=[(main,1.)]
    ns=[4,4,4,6][si]
    for i in range(ns):
      t=min(.9,.1+.7*i/(ns-1)+u(-.08,.08));j=int(t*24);d=math.atan2(*(main[j+1]-main[j])[::-1]);sd=1 if i%2 else -1;L=(.46-.22*t)*u(.55,1.25);ax.append((curve(main[j],d+sd*u(.75,1.1),L,-sd*u(.2,.6)),.55))
    att=[]
    tot=sum(np.linalg.norm(np.diff(a,axis=0),axis=1).sum() for a,_ in ax)
    for a,th in ax:
      L=np.linalg.norm(np.diff(a,axis=0),axis=1).sum();m=max(3,round(cnt*L/tot))
      for i in range(m):
        t=min(1,(i+.6)/m*1.0) if a is not main else .12+.88*(i+1)/m;q=t*24;j=min(int(q),23);f=q-j;p=a[j]*(1-f)+a[j+1]*f;d=math.atan2(*(a[j+1]-a[j])[::-1]);sd=1 if i%2 else -1
        att.append((p,d+(sd*u(.5,1.25) if i<m-1 else u(-.2,.2)),LL*u(.72,1.12),u()))
    # gałązki
    yy,xx=np.mgrid[0:C,0:C];X=(xx+.5)/C;Y=1-(yy+.5)/C
    for a,th in ax:
      for i in range(24):
        p,q=a[i],a[i+1];w=(.0075*(1-i/30))*th;x0,x1=int((min(p[0],q[0])-.02)*C),int((max(p[0],q[0])+.02)*C);y0,y1=int((1-max(p[1],q[1])-.02)*C),int((1-min(p[1],q[1])+.02)*C);x0,y0=max(x0,0),max(y0,0);s=(slice(y0,y1),slice(x0,x1));d=q-p;t=np.clip(((X[s]-p[0])*d[0]+(Y[s]-p[1])*d[1])/(d@d),0,1);D=np.hypot(X[s]-p[0]-t*d[0],Y[s]-p[1]-t*d[1]);al=np.clip((w-D)*C+.5,0,1)[...,None]
        col=np.array([.075,.055,.032]) if nm!='brzoza' else np.array([.05,.03,.022]);im[s][...,:3]=im[s][...,:3]*(1-al)+col*al;im[s][...,3:]=np.maximum(im[s][...,3:],al);nr[s]=nr[s]*(1-al)+np.array([0,0,.5])*al
    order=rng.permutation(len(att))
    for r,ii in enumerate(order):
      p,ang,sz,idr=att[ii];lf,ln,(bx,by),h=S[int(rng.integers(len(S)))];sc=h/(sz*C)   # piksele źródła na piksel celu
      fx=u(.62,1.);tilt=(rng.normal(0,.33),rng.normal(0,.33));rot=ang-math.pi/2+rng.normal(0,.12);ca,sa=math.cos(rot),math.sin(rot);cx,cy=p[0]*C,(1-p[1])*C;e=int(sz*C*1.15)+3
      x0,x1,y0,y1=int(max(cx-e,0)),int(min(cx+e,C)),int(max(cy-e,0)),int(min(cy+e,C))
      if x1<=x0 or y1<=y0:continue
      gy,gx=np.mgrid[y0:y1,x0:x1];dx,dy=gx-cx,-(gy-cy);lx=(ca*dx+sa*dy)/fx;ly=-sa*dx+ca*dy
      sm=np.array([by-ly*sc,bx+lx*sc]);g=lambda a:nd.map_coordinates(a,sm,order=1,mode='constant')
      src=lf;
      if sc>1.6:src=np.dstack([nd.uniform_filter(lf[...,q],int(sc)) for q in range(4)])
      al=np.clip((g(src[...,3])-.5)*2+.5,0,1)[...,None];co=np.stack([nd.map_coordinates(src[...,q],sm,order=1,mode='nearest') for q in range(3)],-1)*gain*u(.78,1.2)*np.array([1+rng.normal(0,.10),1,1+rng.normal(0,.12)])
      # miękki cień liścia na tym, co pod spodem
      s=(slice(y0,y1),slice(x0,x1));sh=nd.gaussian_filter(al[...,0],C*.006)[...,None]*.38;im[s][...,:3]*=1-sh*(1-al)
      nn=np.dstack([np.full(al.shape[:2],tilt[0]*ca-tilt[1]*sa)+.35*lx/(sz*C),np.full(al.shape[:2],tilt[0]*sa+tilt[1]*ca)-.3*(ly/(sz*C)-.5)]);nn=np.clip(nn,-.85,.85)
      im[s][...,:3]=im[s][...,:3]*(1-al)+co*al;im[s][...,3:]=np.maximum(im[s][...,3:],al);nr[s]=nr[s]*(1-al)+np.dstack([nn,np.full(al.shape[:2],idr)])*al
    # zmniejszenie z wagą alfa, kolor wylany pod brzegi
    al=im[...,3:];ds=lambda a:a.reshape(OUT,2,OUT,2,-1).mean((1,3));a2=ds(al);c2=ds(im[...,:3]*al)/np.maximum(a2,1e-4);n2=ds(nr*al)/np.maximum(a2,1e-4)
    ix=nd.distance_transform_edt(a2[...,0]<.25,return_distances=False,return_indices=True);c2=c2[ix[0],ix[1]];n2=n2[ix[0],ix[1]];a2[:2]=a2[-2:]=0;a2[:,:2]=a2[:,-2:]=0
    A[si*OUT:(si+1)*OUT,v*OUT:(v+1)*OUT]=np.dstack([c2,a2]);N[si*OUT:(si+1)*OUT,v*OUT:(v+1)*OUT]=n2
    print(nm,v,'pokrycie',round(float((a2>.5).mean()),3),'barwa',c2[a2[...,0]>.5].mean(0).round(3),flush=True)
np.savez_compressed(R+'dz/atlas.npz',A=A.astype(np.float16),N=N.astype(np.float16))
q=np.dstack([np.clip(np.sqrt(np.clip(A[...,:3]/.35,0,1)),0,1),A[...,3]]);Image.fromarray((q*255+.5).astype(np.uint8)).save(R+'site/assets/city/lisc.webp',quality=90,exact=True,method=4)
Image.fromarray((np.clip(np.dstack([N[...,:2]*.5+.5,N[...,2]]),0,1)*255+.5).astype(np.uint8)).save(R+'site/assets/city/lisn.webp',quality=90,method=4)
b=np.array([.8,.85,.95]);v=A[...,:3]*A[...,3:]*2.2+b*(1-A[...,3:]);Image.fromarray((np.clip(v,0,1)**(1/2.2)*255).astype(np.uint8)).save(R+'dz/atlas.png')
