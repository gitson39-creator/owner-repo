# wspolne: polozenie aparatu w pokoju, rzut zdjecia na panorame
import numpy as np,cv2,sys
W='/tmp/claude-0/s/020109963714/scratchpad/willa/'
sys.path.insert(0,W+'kod')
L=[l.split()[0] for l in open(W+'kod/lista.txt')]
def plik(n):
    return W+(f'duze/{L[int(n[1:])-1]}.jpg' if n[0]=='b' else f'wo/{int(n[1:]):02d}.jpg' if n[0]=='w' else f'o/{int(n[1:]):02d}.jpg')
def wczyt(n):
    d=np.load(W+f'g/{n}.npz');P=d['p'].astype('f8');m=d['m']&np.isfinite(P).all(-1);P[~m]=0;return P,m,d['K'].astype('f8')
def normalne(P,m,k=4):
    a=np.zeros_like(P);b=np.zeros_like(P);a[:,k:-k]=P[:,2*k:]-P[:,:-2*k];b[k:-k]=P[2*k:]-P[:-2*k]
    n=np.cross(b,a);l=np.linalg.norm(n,axis=-1,keepdims=True);ok=m&(l[...,0]>1e-9);z=P[...,2]
    dz=np.abs(np.stack([a[...,2],b[...,2]])).max(0);ok&=dz<.08*np.maximum(z,1e-6);ok[:k]=ok[-k:]=0;ok[:,:k]=ok[:,-k:]=0
    return n/np.maximum(l,1e-9),ok
def rot(ax,a):
    r=np.zeros(3);r['xyz'.index(ax)]=a;return cv2.Rodrigues(r)[0]
def manhattan(P,m,wej=(0,0,0)):
    """R: aparat -> pokoj (os X w prawo, Y w dol, Z w glab), dopasowanie do scian/podlogi"""
    n,ok=normalne(P,m);N=n[ok][::37]
    best=None
    for y in np.radians(np.arange(-45,45,5)):
        R=rot('y',y+np.radians(wej[1]))@rot('x',np.radians(wej[0]))@rot('z',np.radians(wej[2]))
        for it in range(25):
            M=N@R.T;k=np.abs(M).argmax(1);T=np.zeros_like(M);i=np.arange(len(M));T[i,k]=np.sign(M[i,k]);w=np.abs(M[i,k])>(.85 if it<8 else .96)
            U,_,V=np.linalg.svd(T[w].T@N[w]);D=np.diag([1,1,np.linalg.det(U@V)]);R=U@D@V
        s=w.mean()
        # wybierz wersje bez obrotu "na bok": os Y pokoju blisko osi Y aparatu, Z najblizej osi Z
        if R[1,1]<.7:continue
        if best is None or s>best[0]:best=(s,R)
    s,R=best
    yaw=np.arctan2(R[0,2],R[2,2]);q=round(yaw/(np.pi/2));R=rot('y',-q*np.pi/2)@R
    return R,s
def katy(R):
    f=R@np.array([0,0,1.]);r=R@np.array([1.,0,0]);return np.degrees([np.arctan2(f[0],f[2]),np.arcsin(-f[1]),np.arcsin(r[1])])  # odchylenie, w gore, przechyl
def kier(w,h):
    """kierunki pikseli panoramy (srodek = +Z, w prawo +X, dol +Y)"""
    lo=((np.arange(w)+.5)/w-.5)*2*np.pi;la=((np.arange(h)+.5)/h-.5)*np.pi
    lo,la=np.meshgrid(lo,la);return np.stack([np.sin(lo)*np.cos(la),np.sin(la),np.cos(lo)*np.cos(la)],-1)
def na_pano(im,K,R,D,c=None):
    """zdjecie im widziane z miejsca aparatu; R aparat->pokoj; zwraca kolor, maske z miekkim brzegiem (0..1)"""
    d=D@R;h,w=im.shape[:2];z=d[...,2];ok=z>.05;zz=np.where(ok,z,1)
    u=(K[0,0]*d[...,0]/zz+K[0,2]);v=(K[1,1]*d[...,1]/zz+K[1,2])
    ok&=(u>0)&(u<1)&(v>0)&(v<1)
    o=cv2.remap(im,(u*w-.5).astype('f4'),(v*h-.5).astype('f4'),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    e=np.minimum(np.minimum(u,1-u)*w/h,np.minimum(v,1-v));return o,np.where(ok,e,0)
