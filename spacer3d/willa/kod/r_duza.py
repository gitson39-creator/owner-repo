from silnik import *
from pok1 import POK
B=POK['duza'][1];f1=foto('b26');f2=para_f('b26','b27');A=z_box(B);F=[f1,f2];rm='duza';kr=np.median(wczytT(rm,0)[0][wczytT(rm,0)[1]],0);PL=[];TX=[]
def d(p,T):PL.append(p);TX.append(T)
# podloga
t,m=teks(A[3],[f1]);lam=cv2.imread(W+'t/laminat.png').astype('f4')
r=prost(m,60);src=t[r[1]:r[3],r[0]:r[2]];print('podl',m.mean(),r);cv2.imwrite(W+'t/laminat_d.png',src)
L=wzor(t*0,m*False,cv2.rotate(lam,cv2.ROTATE_90_CLOCKWISE));L*=np.median(t[m],0)/np.median(L.reshape(-1,3),0);d(A[3],ao_podl(wklej(t,m,dop_kol(t,m,L))))
t,m=teks(A[2],F);d(A[2],wklej(t,m,rozlej(t,m)))
t,m=teks(A[0],F);d(A[0],lama(farba(t,m,kr),cv2.dilate(m.astype('u1'),np.ones((9,9)))>0) if m.mean()>.8 else wklej(t,m,farba(t,m,kr,(.05,(110,150,180)))))
t,m=teks(A[1],F);d(A[1],wklej(t,m,farba(t,m,np.median(t[m],0) if 0 else kr*1.05,(.05,(110,150,180)))))
for k in(4,5):t,m=teks(A[k],F);d(A[k],wklej(t,m,rozlej(t,m)))
# posciel: pas wzoru powtarzalny wzdluz lozka (okres zmierzony na wyprostowanej koldrze)
def pas(p,f,y0,per,x0,x1,wol=None):
    t,m=tekst_p(p,[f],.35,wolne=[(0,p[3],0,p[4])]);ry=np.arange(per)+y0;S=t[ry].copy();SM=m[ry]
    for k in(-1,1):
        g=~SM;r2=np.clip(ry+k*per,0,t.shape[0]-1);S=np.where(g[...,None],t[r2],S);SM=SM|m[r2]
    return S[:,x0:x1]
P27=pas(prostok((-.35,.262,1.75),'x','z',.95,1.0),f2,126,140,24,236)
P26=pas(prostok((-1.33,.262,-.6),'x','z',1.2,1.6),f1,350,132,28,398)
DR=np.array([22,36,62.]);np.savez(W+'t/pasy.npz',a=P27,b=P26)
def koldra(S,w,h,faza,odw=False,glowa=0,wzm=1.):
    """w,h [j.]; faza = wiersz pasa na y=0; glowa: 0 = y0, 1 = koniec"""
    W_,H_=int(w*G),int(h*G);s=W_/S.shape[1];R=cv2.resize(np.vstack([S]*3),None,fx=s,fy=1,interpolation=cv2.INTER_CUBIC);n=S.shape[0];y=(np.arange(H_)+faza)%n+n;K=R[y][:,:W_].astype('f4')*wzm
    yy,xx=np.mgrid[:H_,:W_]/G;zg=yy if glowa==0 else h-yy;r=np.hypot(np.maximum(np.abs(xx-w/2)-(w/2-.15),0),np.maximum(np.abs(zg-.21)-.07,0));po=np.clip((.075-r)/.02,0,1);sh=1-.24*np.exp(-np.abs(r-.09)/.025)*(1-po);PP=K[:, ::-1];lit=1.04-.16*np.clip(r/.075,0,1)**3
    K=(K*(1-po[...,None])+PP*lit[...,None]*po[...,None])*sh[...,None];e=np.minimum(np.minimum(xx,w-xx),np.where(glowa==0,h-yy,yy));K*=(.72+.28*np.clip(e/.05,0,1))[...,None];return np.clip(K,0,255)
def lozko(b,S,faza,glowa,wzm=1.,bok=(70,84,104)):
    x0,x1,z0,z1=b;yt=.262;p=prostok((x0,yt,z0),'x','z',x1-x0,z1-z0);d(p,koldra(S,x1-x0,z1-z0,faza,glowa=glowa,wzm=wzm))
    P=z_box((x0,x1,yt,.68,z0,z1));K=koldra(S,z1-z0,.3,0)
    for k in(0,1,4,5):
        T=np.zeros(zer(P[k])[0].shape,'f4');T[:]=DR*1.15;h=T.shape[0];a=int(.05*G);b_=int(.13*G);w=T.shape[1];kk=np.tile(cv2.rotate(S,cv2.ROTATE_90_CLOCKWISE),(1,8,1))[:a,:w];T[:a]=kk*np.linspace(.8,.55,a)[:,None,None]*wzm;T[a:b_]=np.array(bok)*np.linspace(.8,1,b_-a)[:,None,None];rn=np.random.default_rng(k);n=cv2.GaussianBlur(rn.normal(0,1,T.shape[:2]).astype('f4'),(0,0),sigmaX=30,sigmaY=.8);n/=n.std();T[b_:]*=(1+n[b_:]*.08)[...,None];T[b_:b_+3]*=1.4;T[b_:]*=np.linspace(1.05,.75,h-b_)[:,None,None];d(P[k],T)
z6=lambda z,y0,o:int(round((z-o)*G))-y0
lozko((-1.252,-.225,-.60,.97),P26,z6(-.60,350,-.6),0)
lozko((.15,.92,-.60,.95),P27[:,::-1],40,0,np.clip(np.median(P26.reshape(-1,3),0)/np.median(P27.reshape(-1,3),0),.85,1.2))
lozko((-.283,.306,1.90,3.33),P27,z6(1.90,126,1.75),1)
lozko((-1.1,-.42,1.6,3.33),P27[:,::-1],20,1)
if __name__=='__main__':
    os_ok=lambda y,p,Z,o:(p>-12)|(o>.5)
    for a in sys.argv[1:]:
        if a=='b26':sklej('b26',PL,TX,zostaw=os_ok)
        else:
            p=prostok((.72,B[2],1.35),'z','y',2.02,B[3]-B[2]);T=drzwi(farba(*zer(p),kr*1.05,(.05,(110,150,180))),.52,1.3);PL.append(p);TX.append(T);sklej('b27',do_ukl(PL,f2),TX,zostaw=lambda y,p,Z,o:((p>-12)|(o>.5))&((y>-19)|(y<-150)))
