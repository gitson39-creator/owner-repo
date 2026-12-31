# pokoj = pudelko (x0,x1,ysuf,ypod,z0,z1) w ukladzie zdjecia glownego; tekstury plaszczyzn ze zdjec
from pano import *
G=360  # px na jednostke
def foto(n,q=0,t=(0,0,0)):return dict(n=n,q=q,t=np.array(t,'f8'),R=rot('y',q*np.pi/2))
def para_f(a,b):d=json.load(open(W+f'g/{a}_{b}.json'));return foto(b,d['q'],d['t'])
def plaszcz(box,k):
    """k: 0 x-,1 x+,2 sufit,3 podloga,4 z-,5 z+ -> siatka punktow (h,w,3); poziomo, pionowo"""
    x0,x1,y0,y1,z0,z1=box;ax=k//2;v=box[k]
    r=lambda a,b:(np.arange(int((b-a)*G))+.5)/G+a
    if ax==0:u,w=np.meshgrid(r(z0,z1),r(y0,y1));return np.stack([np.full_like(u,v),w,u],-1)
    if ax==1:u,w=np.meshgrid(r(x0,x1),r(z0,z1));return np.stack([u,np.full_like(u,v),w],-1)
    u,w=np.meshgrid(r(x0,x1),r(y0,y1));return np.stack([u,w,np.full_like(u,v)],-1)
def rzut(P,f):
    """punkty pokoju -> uv zdjecia + odleglosc"""
    d=(P-f['t'])@f['R'];c=C()[f['n']];fx,fy,cy,R=kam(c);e=d@R;z=e[...,2];ok=z>.02;zz=np.where(ok,z,1);u=e[...,0]/zz*fx+.5;v=e[...,1]/zz*fy+cy;ok&=(u>.002)&(u<.998)&(v>.002)&(v<.998);return u,v,np.linalg.norm(d,axis=-1),ok
def sampl(im,u,v,i=cv2.INTER_LINEAR):h,w=im.shape[:2];return cv2.remap(im,(u*w-.5).astype('f4'),(v*h-.5).astype('f4'),i,borderMode=cv2.BORDER_REPLICATE)
def przyklej(f,box,tol=.16,kat=.93):
    """dociagnij glebie zdjecia do plaszczyzn pokoju (tylko piksele lezace na scianach)"""
    Q=np.load((W+f"g1/{f['n']}_p.npz") if os.path.exists(W+f"g1/{f['n']}_p.npz") else W+f"g/{f['n']}_p.npz")['Q'].astype('f8');os.makedirs(W+'g1',exist_ok=True)
    if not os.path.exists(W+f"g1/{f['n']}_p.npz"):np.savez_compressed(W+f"g1/{f['n']}_p.npz",Q=Q.astype('f4'))
    ok=np.isfinite(Q[...,0]);n,o=normalne(np.where(ok[...,None],Q,0),ok,3);P=Q@f['R'].T;nP=n@f['R'].T;S=np.zeros(Q.shape[:2],'i1')-1;r=np.linalg.norm(Q,axis=-1)
    for k in range(6):
        ax=k//2;v=box[k]-f['t'][ax];sk=v/np.where(np.abs(P[...,ax])<1e-6,1e-6,P[...,ax]);m=o&(np.abs(nP[...,ax])>kat)&(sk>1-tol)&(sk<1+tol*1.3);m=cv2.morphologyEx(m.astype('u1'),cv2.MORPH_OPEN,np.ones((7,7)));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)))>0
        m&=(sk>1-tol*1.2)&(sk<1+tol*1.5)&ok;Q[m]*=sk[m][:,None];S[m]=k
    np.savez_compressed(W+f"g/{f['n']}_p.npz",Q=Q.astype('f4'));f['S']=S;p=W+f"g/{f['n']}_s.npz";os.path.exists(p) and os.remove(p);print(f['n'],'na plaszczyznach',[round(float((S==k).mean()),3) for k in range(6)]);return S
def tekst(rm,box,F,k,okno=None):
    P=plaszcz(box,k);T=np.zeros(P.shape,'f4');w=np.zeros(P.shape[:2],'f4')
    for f in F:
        u,v,r,ok=rzut(P,f);im=cv2.imread(plik(f['n']));S=(f['S']==k).astype('f4');S=cv2.erode(S,np.ones((9,9)));s=sampl(S,u,v)*ok
        c=np.abs((P-f['t'])[...,k//2])/r;q=np.where(s>.9,(c/r**1.0)**2,0).astype('f4');cc=sampl(im,u,v).astype('f4')
        if f is not F[0] and (w>0).any() and ((w>0)&(q>0)).sum()>400:
            m=(w>0)&(q>0);g=np.median(T[m],0)/np.maximum(np.median(cc[m],0),1);cc=np.clip(cc*g,0,255)
        n=q>w;T[n]=cc[n];w[n]=q[n]
    cv2.imwrite(W+f't/{rm}_{k}.png',np.dstack([T.round().clip(0,255).astype('u1'),((w>0)*255).astype('u1')]));return T,w>0
