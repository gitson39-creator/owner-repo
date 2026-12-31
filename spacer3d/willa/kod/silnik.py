from pudlo import *
from zloz_wn import tr
import onnxruntime as ort
_L=None
def lama(T,m,skala=1.):
    """uzupelnia male braki tekstury (m = znane) siecia LaMa; kafle 512 na wysokosc tekstury"""
    global _L
    if _L is None:_L=ort.InferenceSession(W+'mod/lama.onnx',providers=['CPUExecutionProvider'])
    h,w=m.shape;s=512/h*1.0;S=cv2.resize(T.astype('f4'),(max(int(w*s),512),512),interpolation=cv2.INTER_AREA);M=cv2.resize((~m).astype('f4'),(S.shape[1],512))>.01;M=cv2.dilate(M.astype('u1'),np.ones((5,5)))>0;O=np.zeros(S.shape,'f4');ww=np.zeros(S.shape[:2],'f4');x=0;xs=list(range(0,max(S.shape[1]-512,0)+1,256));xs+=[S.shape[1]-512] if xs[-1]!=S.shape[1]-512 else []
    ok=np.clip(1-np.abs(np.arange(512)-255.5)/256,.02,1)[None]*np.ones((512,1),'f4')
    for x in xs:
        a=S[:,x:x+512,::-1]/255;b=M[:,x:x+512].astype('f4');o=_L.run(None,{'image':np.ascontiguousarray(a.transpose(2,0,1)[None]).astype('f4'),'mask':b[None,None]})[0][0].transpose(1,2,0)[...,::-1];o=o*(255 if o.max()<2 else 1);O[:,x:x+512]+=o*ok[...,None];ww[:,x:x+512]+=ok
    O=cv2.resize(O/ww[...,None],(w,h),interpolation=cv2.INTER_CUBIC);q=cv2.GaussianBlur(cv2.erode(m.astype('u1'),np.ones((9,9))).astype('f4'),(0,0),3)[...,None]*m[...,None];return np.clip(T*q+O*(1-q),0,255).astype('f4')
def teks(p,F,tol=.12,wolne={}):
    """tekstura plaszczyzny p: zdjecia w kolejnosci F, kolejne dopasowane kolorem do poprzednich"""
    T=None
    for f in F:
        t,m=tekst_p(p,[f],tol,wolne.get(f['n'],()))
        if T is None:T,M=t,m;continue
        o=M&m
        if o.sum()>400:d=np.clip(rozlej((T-t+128),cv2.erode(o.astype('u1'),np.ones((5,5)))>0)-128,-90,90);t=np.clip(t+d,0,255)
        g=m&~M;q=cv2.GaussianBlur(cv2.erode(M.astype('u1'),np.ones((13,13))).astype('f4'),(0,0),4)[...,None]*M[...,None];b=o&(q[...,0]<1);T[b]=(T*q+t*(1-q))[b];T[g]=t[g];M=M|m
    return T,M
def kafle(p,lat,ox,oy,nx=1,ny=1,obrot=True,seed=1,ao=True):
    """powtarzanie plytek: lat = wycinek z nx*ny calych plytek, (ox,oy) polozenie fugi [px]"""
    h,w=int(p[4]*G),int(p[3]*G);lh,lw=lat.shape[:2];tw,th=lw/nx,lh/ny;rn=np.random.default_rng(seed);T=np.zeros((h,w,3),'f4');yy,xx=np.mgrid[:h,:w];a=(xx-ox)/tw;b=(yy-oy)/th;i=np.floor(a).astype(int);j=np.floor(b).astype(int);fa=a-i;fb=b-j;I=i-i.min();J=j-j.min();fx=rn.random((J.max()+1,I.max()+1))<.5;fy=rn.random(fx.shape)<.5
    if obrot:fa=np.where(fx[J,I],1-fa,fa);fb=np.where(fy[J,I],1-fb,fb)
    si=rn.integers(0,nx,fx.shape)[J,I];sj=rn.integers(0,ny,fx.shape)[J,I];T=cv2.remap(lat.astype('f4'),((fa+si)*tw-.5).astype('f4'),((fb+sj)*th-.5).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);T*=rn.normal(1,.02,fx.shape)[J,I][...,None];return ao_podl(T,.16) if ao else T
def z_foto(n,Q,w,h):
    im=cv2.imread(plik(n)).astype('f4');H,WW=im.shape[:2];M=cv2.getPerspectiveTransform((np.array(Q)*[WW,H]).astype('f4'),np.array([[0,0],[w,0],[w,h],[0,h]],'f4'));k=max(1,np.linalg.norm((np.array(Q[1])-Q[0])*[WW,H])/w)
    if k>1.5:im=cv2.GaussianBlur(im,(0,0),k*.4)
    return cv2.warpPerspective(im,M,(int(w),int(h)),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def rozmiar(p):return int(p[3]*G),int(p[4]*G)
def lustro(T,m,os=1):
    """przedluz znane kolumny (os=1) / wiersze (os=0) odbiciem lustrzanym"""
    if os==0:return lustro(T.transpose(1,0,2),m.T,1).transpose(1,0,2)
    e=cv2.erode(m.astype('u1'),np.ones((5,5)))>0;c=np.nonzero(e.mean(0)>.6*e.mean(0).max())[0];a,b=c[0],c[-1];n=b-a+1;x=np.arange(m.shape[1])-a;y=x%(2*n);ix=a+np.where(y<n,y,2*n-1-y);L=T[:,ix].copy();Lm=e[:,ix]
    if (~Lm).any():L=np.where(Lm[...,None],L,rozlej(L,Lm))
    q=cv2.GaussianBlur(e.astype('f4'),(0,0),2)[...,None]*m[...,None];return T*q+L*(1-q)
def wklej(T,m,L,r=5):q=cv2.GaussianBlur(cv2.erode(m.astype('u1'),np.ones((2*r+1,2*r+1))).astype('f4'),(0,0),r)[...,None]*m[...,None];return T*q+L*(1-q)
def dop_kol(T,m,L):
    """L (wzor) dopasowany kolorem do znanych T"""
    if m.sum()<500:return L
    e=cv2.erode(m.astype('u1'),np.ones((9,9)))>0;d=np.clip(rozlej(T-cv2.GaussianBlur(L,(0,0),12)+128,e)-128,-60,60);return np.clip(L+d,0,255)
def prostok(o,U,V,a,b):e=np.eye(3)*1.;ax=lambda s:e['xyz'.index(s[-1])]*(-1 if s[0]=='-' else 1);return (np.array(o,'f8'),ax(U),ax(V),float(a),float(b))
def bryla(b):
    """pudelko mebla: sciany z zewnatrz (te same osie co z_box)"""
    return z_box(b)
def zer(p):w,h=rozmiar(p);return np.zeros((h,w,3),'f4'),np.zeros((h,w),bool)
def pusty(n=None):pass
def prom(n,u,v,p):
    fx,fy,cy,R=kam(C()[n]);d=R@np.array([(u-.5)/fx,(v-cy)/fy,1.]);nn=np.cross(p[1],p[2]);t=(p[0]@nn)/(d@nn);return d*t
SZACH=None
def szach(p,s=.29):
    h,w=int(p[4]*G),int(p[3]*G);y,x=np.mgrid[:h,:w]/G;a=(x+y)/np.sqrt(2)/s;b=(x-y)/np.sqrt(2)/s;c=(np.floor(a)+np.floor(b))%2;rn=np.random.default_rng(1);nz=cv2.GaussianBlur(rn.normal(0,1,(h,w)).astype('f4'),(0,0),5);nz/=nz.std();K=np.where(c[...,None]>0,np.array([150,186,212.]),np.array([72,128,190.]));f=np.minimum(np.abs(a-np.round(a)),np.abs(b-np.round(b)))*s*G;K=K*(1+nz[...,None]*.03);K[f<1.6]=(120,150,170);return ao_podl(K.astype('f4'))
def hol(b,otw,drz,wys,kol=(150,190,214.)):
    """korytarz za otworem: b=pudelko, otw=(sciana k, od, do) otwor, drz=[(sciana,poz)]"""
    H=z_box(b);kh=np.array(kol);T=[farba(*zer(H[i]),kh*(.95 if i<2 else 1),(.06,(110,140,165))) if i in(0,1,4,5) else farba(*zer(H[i]),(196,208,214)) if i==2 else szach(H[i]) for i in range(6)]
    for k,x in drz:T[k]=drzwi(T[k],x,wys)
    k,a,c=otw;o=b[4] if k<2 else b[0];x=np.arange(T[k].shape[1])/G+o;T[k]=np.dstack([T[k],np.where((x>a)&(x<c),0,1)[None]*np.ones(T[k].shape[:2],'f4')]);return H,T
def otwor(T,maska):return np.dstack([T[...,:3],np.where(maska,0,1).astype('f4')])
def sklej(idn,PL,TX,oko=(0,0,0),zostaw=None,utnij=None,rama=None,zap=None,pioro=5,D=None):
    """panorama: zdjecie glowne + (zostaw) kawalki innych zdjec + plaszczyzny; zapis p/<idn>_2.npz"""
    d=np.load(W+f'p/{idn}_0.npz');V=d['V'].astype('f4');st=d['stan'].copy();Z=d['Z'].copy();D=kier(WP,HP).astype('f4') if D is None else D;O,t=pano_p(oko,PL,TX,D);yaw=np.degrees(np.arctan2(D[...,0],D[...,2]));pit=-np.degrees(np.arcsin(np.clip(D[...,1],-1,1)))
    z=np.ones(st.shape,bool) if zostaw is None else zostaw(yaw,pit,Z,d['OS']);st[(st==1)&~z]=2
    if utnij is not None or rama:
        fx,fy,cy,R=kam(C()[idn]);e=D@R.astype('f4');zz=np.where(e[...,2]>.05,e[...,2],1);u=e[...,0]/zz*fx+.5;v=e[...,1]/zz*fy+cy;k=np.zeros(st.shape,bool)
        if rama:k|=(u<rama[0])|(v<rama[1])|(u>rama[2])|(v>rama[3])
        if utnij is not None:k|=utnij(u,v)
        st[(st==0)&k]=2
    zn=(st<2).astype('u1');zo=cv2.morphologyEx(zn,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)));st[(st==1)&(zo==0)]=2;V[st==2]=0
    br=~np.isfinite(t)
    if br.any():O=np.where(br[...,None],rozlej(O,~br),O);t=np.where(br,1.5,t)
    g=st==2;N=blend(V,O,st<2,g|(cv2.dilate(g.astype('u1'),np.ones((41,41)))>0))
    q=cv2.GaussianBlur((~g).astype('f4'),(0,0),pioro);e=(~g)&(q<.98);w=np.clip((q-.5)*2,0,1);V[g]=N[g];V[e]=V[e]*w[e][:,None]+N[e]*(1-w[e])[:,None]
    Z[g]=t[g];Z[st==0]=t[st==0];st[g]=3;np.savez(W+f'p/{idn}_2.npz',V=np.clip(V,0,255).round().astype('u1'),stan=st,Z=Z.astype('f4'));cv2.imwrite(W+f'p/{idn}_2.jpg',cv2.resize(np.clip(V,0,255).astype('u1'),(2048,1024),interpolation=cv2.INTER_AREA),[1,92]);return V,st
def tylko(idn):
    """panorama z jednego zdjecia"""
    if not os.path.exists(W+f'p/{idn}_0.npz'):zloz(idn,idn,[])
def do_ukl(PL,f):return [((np.asarray(o)-f['t'])@f['R'],U@f['R'],V@f['R'],a,b) for o,U,V,a,b in PL]
def wycT(p,T,pn):
    """fragment tekstury plaszczyzny p dla mniejszej plaszczyzny pn (ta sama os i kierunki)"""
    d=pn[0]-p[0];x=int(round((d@p[1])*G));y=int(round((d@p[2])*G));w,h=rozmiar(pn);H,WW=T.shape[:2];X,Y=np.meshgrid(np.arange(w)+x,np.arange(h)+y);return cv2.remap(T,X.astype('f4'),Y.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def meble(b,kol,szum=2.,sc=(1,1,1,1,1,1)):
    P=z_box(b);return P,[farba(*zer(p),np.array(kol)*s,szum=szum) for p,s in zip(P,sc)]
