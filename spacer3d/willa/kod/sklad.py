# skladanie panoramy punktu spaceru z kilku zdjec
from geo import *
import json
from glebia2 import kam,kier_foto
C=lambda:json.load(open(W+'kalib.json'))
def pkt_kier(c,pts):
    fx,fy,cy,R=kam(c);p=np.asarray(pts,'f8');d=np.stack([(p[:,0]-.5)/fx,(p[:,1]-cy)/fy,np.ones(len(p))],-1);return d@R.T
def Qf(n):return np.load(W+f'g/{n}_p.npz')['Q'].astype('f8')
def probka(Q,p):
    h,w=Q.shape[:2];x=int(p[0]*w);y=int(p[1]*h);r=Q[max(0,y-3):y+4,max(0,x-3):x+4].reshape(-1,3);r=r[np.isfinite(r[:,0])];return np.median(r,0)
def wyrownaj(a,b,q,par,wid=1000):
    """polozenie aparatu b w ukladzie pokoju a; q = obrot b wzgledem a w cwiartkach; par=[(xa,ya,xb,yb)] w px podgladu szer. wid"""
    k=C();ca,cb=k[a],k[b];par=np.asarray(par,'f8');ha=wid/ca['asp'];hb=wid/cb['asp'];pa=par[:,:2]/[wid,ha];pb=par[:,2:]/[wid,hb]
    da=pkt_kier(ca,pa);db=pkt_kier(cb,pb)@rot('y',q*np.pi/2).T;da/=np.linalg.norm(da,axis=1,keepdims=True);db/=np.linalg.norm(db,axis=1,keepdims=True)
    N=np.cross(da,db);N/=np.linalg.norm(N,axis=1,keepdims=True)
    Qa=Qf(a);Qb=Qf(b);ra=np.array([np.linalg.norm(probka(Qa,p)) for p in pa]);rb=np.array([np.linalg.norm(probka(Qb,p)) for p in pb])
    from scipy.optimize import least_squares
    def f(x):
        t=x[:3];s=x[3];A=da*ra[:,None];B=db*(rb*s)[:,None]+t
        return np.r_[(N@t)*6,((A-B)/ra[:,None]).ravel()*.7]
    best=min((least_squares(f,[tx,0,tz,1.],loss='soft_l1',f_scale=.1) for tx in(-2,0,2) for tz in(-2,0,2,4)),key=lambda r:r.cost)
    x=best.x;print(a,b,'t',x[:3].round(2),'skala %.2f'%x[3],'blad epi (st.)',np.degrees(np.abs(N@x[:3])/np.linalg.norm(x[:3])).round(2),'roznica 3D',np.linalg.norm(da*ra[:,None]-db*(rb*x[3])[:,None]-x[:3],axis=1).round(2))
    return x[:3],x[3]
def splat(im,Q,Rq,s,t,wp,hp,oko=(0,0,0),gr=.05,kat=.12,up=2):
    """zdjecie im z punktami Q (uklad pokoju zdjecia) widziane z oka -> panorama (kolor, odleglosc)"""
    h,w=Q.shape[:2];z=np.linalg.norm(Q,axis=-1);bad=~np.isfinite(z);z0=np.where(bad,0,z)
    dx=cv2.dilate(z0.astype('f4'),np.ones((3,3)));dn=cv2.erode(np.where(bad,1e9,z0).astype('f4'),np.ones((3,3)));bad|=(dx-dn)>gr*z0
    n,ok=normalne(np.where(np.isfinite(Q),Q,0),~np.isnan(z),2);ck=np.abs((n*Q/np.maximum(z0,1e-6)[...,None]).sum(-1));bad|=ok&(ck<kat)
    H,W2=h*up,w*up;Qu=cv2.resize(np.where(np.isfinite(Q),Q,0).astype('f4'),(W2,H),interpolation=cv2.INTER_LINEAR);bu=cv2.resize(bad.astype('f4'),(W2,H))>0.01
    cu=cv2.resize(im,(W2,H),interpolation=cv2.INTER_AREA)
    P=(Qu[~bu].astype('f8')*s)@Rq.T+t-np.asarray(oko);c=cu[~bu];r=np.linalg.norm(P,axis=1)
    x=((np.arctan2(P[:,0],P[:,2])/(2*np.pi)+.5)*wp).astype(int)%wp;y=np.clip(((np.arcsin(np.clip(P[:,1]/r,-1,1))/np.pi+.5)*hp).astype(int),0,hp-1)
    o=np.argsort(-r);k=(y*wp+x)[o];O=np.zeros((hp*wp,3),'u1');Z=np.full(hp*wp,np.inf);O[k]=c[o];Z[k]=r[o];O=O.reshape(hp,wp,3);Z=Z.reshape(hp,wp)
    # usun punkty tla przebijajace przez blizsza powierzchnie i zalep drobne dziury
    for it in range(3):
        v=np.isfinite(Z);mn=cv2.erode(np.where(v,Z,1e6).astype('f4'),np.ones((5,5)))
        if it==0:
            wn=cv2.boxFilter((np.where(v,Z,1e6)<mn*1.04).astype('f4'),-1,(5,5));Z[v&(Z>mn*1.12)&(wn>.25)]=np.inf;v=np.isfinite(Z)
        k3=np.ones((3,3));g=cv2.filter2D(v.astype('f4'),-1,k3);oc=cv2.filter2D((O*v[...,None]).astype('f4'),-1,k3)/np.maximum(g,1)[...,None];zc=cv2.filter2D(np.where(v,Z,0).astype('f4'),-1,k3)/np.maximum(g,1)
        f=~v&(g>=4);O[f]=oc[f].round();Z[f]=zc[f]
    return O,Z
