from pokoj import *
def rozlej(T,m,s=6):
    h,w=m.shape;a=cv2.resize((T*m[...,None]).astype('f4'),(max(w//s,8),max(h//s,8)),interpolation=cv2.INTER_AREA);b=cv2.resize(m.astype('f4'),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA)
    if not m.any():return np.full(T.shape,128,'f4')
    A=[(a,b)]
    while min(A[-1][1].shape)>2:
        x,y=A[-1];z=(max(x.shape[1]//2,1),max(x.shape[0]//2,1));X=cv2.resize(x,z,interpolation=cv2.INTER_AREA);Y=cv2.resize(y,z,interpolation=cv2.INTER_AREA);g=np.minimum(1,Y*3)/np.maximum(Y,1e-6);A.append((X.reshape(z[1],z[0],3)*g.reshape(z[1],z[0],1),Y.reshape(z[1],z[0])*g.reshape(z[1],z[0])))
    sr=T[m].mean(0);x,y=A[-1];k=np.clip(y,0,1)[...,None];c=x/np.maximum(y,1e-6)[...,None]*k+sr*(1-k)
    for x,y in A[-2::-1]:c=cv2.resize(c.astype('f4'),(x.shape[1],x.shape[0]),interpolation=cv2.INTER_LINEAR).reshape(x.shape);k=np.clip(y,0,1)[...,None];c=c*(1-k)+np.where(k>1e-4,x/np.maximum(y,1e-6)[...,None],0)*k
    return cv2.resize(cv2.GaussianBlur(c.astype('f4'),(0,0),4),(w,h),interpolation=cv2.INTER_CUBIC)
def prost(m,mina=60):
    """najwiekszy znany prostokat (x0,y0,x1,y1)"""
    s=4;M=cv2.erode(m.astype('u1'),np.ones((9,9)))[::s,::s]>0;h=np.zeros(M.shape[1],int);best=(0,None)
    for y in range(M.shape[0]):
        h=np.where(M[y],h+1,0);st=[]
        for x in range(len(h)+1):
            c=h[x] if x<len(h) else 0;x0=x
            while st and st[-1][1]>=c:
                x0,hh=st.pop();a=min(hh,240//s*2)*min(x-x0,400//s*2)
                if a>best[0] and min(hh,x-x0)*s>=mina:best=(a,(x0*s,(y-hh+1)*s,x*s,(y+1)*s))
            st.append((x0,c))
    return best[1]
def wzor(T,m,p,kier=None,jasn=None,rozm=40):
    """wypelnienie powtorzonym lustrzanie wzorem p (BGR), jasnosc z rozlania znanych"""
    p=p.astype('f4');lo=cv2.GaussianBlur(p,(0,0),rozm,borderType=cv2.BORDER_REFLECT);det=p/np.maximum(lo,4);h,w=m.shape;ph,pw=det.shape[:2];yy=np.arange(h);xx=np.arange(w)
    if m.any():ys,xs=np.nonzero(m);yy=yy-int(ys.mean());xx=xx-int(xs.mean())
    # kazdy pas pionowy przesuniety, zeby nie bylo widac lustra
    a=yy%(2*ph);fy=np.where(a<ph,a,2*ph-1-a);b=xx%(2*pw);fx=np.where(b<pw,b,2*pw-1-b);D=det[fy][:,fx];L=rozlej(T,m) if m.sum()>4000 else np.full(T.shape,1,'f4')*(np.median(p.reshape(-1,3),0) if jasn is None else np.array(jasn))
    q=cv2.GaussianBlur(cv2.erode(m.astype('u1'),np.ones((11,11))).astype('f4'),(0,0),5)[...,None]*m[...,None];return T*q+L*D*(1-q)
def farba(T,m,kol,listwa=None,gzyms=None,szum=1.,mask=None):
    h,w=m.shape;rn=np.random.default_rng(3);n=cv2.GaussianBlur(rn.normal(0,1,m.shape).astype('f4'),(0,0),2.2);n/=n.std();n2=cv2.GaussianBlur(rn.normal(0,1,m.shape).astype('f4'),(0,0),40);n2/=n2.std()
    L=np.zeros(T.shape,'f4')+np.array(kol);L*=(1+(n*szum+n2*szum*1.5)/170)[...,None]
    y=np.arange(h)[:,None]/G;x=np.arange(w)[None]/G;ao=(1-.16*np.exp(-x/.16))*(1-.16*np.exp(-(w/G-x)/.16))*(1-.10*np.exp(-y/.18))*(1-.13*np.exp(-(h/G-y)/.22));L*=ao[...,None]
    if gzyms is not None:
        g=int(gzyms[0]*G);L[:g]=np.array(gzyms[1])*np.linspace(1.03,.93,g)[:,None,None];L[g:g+3]*=.86
    if listwa is not None:
        g=int(listwa[0]*G);L[-g:]=np.array(listwa[1])*np.linspace(1.04,.92,g)[:,None,None];L[-g-3:-g]*=.75;L[-5:]*=.6
    q=cv2.GaussianBlur(cv2.erode(m.astype('u1'),np.ones((15,15))).astype('f4'),(0,0),6)[...,None]*m[...,None];return T*q+L*(1-q)
def ao_podl(T,sila=.2,r=.2):
    h,w=T.shape[:2];y=np.arange(h)[:,None]/G;x=np.arange(w)[None]/G;a=(1-sila*np.exp(-x/r))*(1-sila*np.exp(-(w/G-x)/r))*(1-sila*np.exp(-y/r))*(1-sila*np.exp(-(h/G-y)/r));return T*a[...,None]
DRZWI=None
def drzwi(T,cx,wys,podl=None,odb=False,jasn=1.):
    """prawdziwe drzwi z kuchni jako wstawka; cx = srodek (jedn.), wys = wysokosc otworu (jedn.)"""
    global DRZWI
    if DRZWI is None:DRZWI=cv2.imread(W+'t/drzwi.png').astype('f4')
    h=int(wys*G);w=int(h*DRZWI.shape[1]/DRZWI.shape[0]);d=cv2.resize(DRZWI,(w,h),interpolation=cv2.INTER_AREA)*jasn;d=d[:,::-1] if odb else d;x=int(cx*G-w/2);H=T.shape[0];T=T.copy()
    x=max(0,min(x,T.shape[1]-60));sh=T[max(H-h-10,0):H,max(x-10,0):x+w+10];sh*=.8;n=min(w,T.shape[1]-x);h2=min(h,H);T[H-h2:H,x:x+n]=d[h-h2:,:n];return T
# --- plaszczyzny dowolne: (o,U,V,szer,wys): punkt=o+u*U+v*V
def z_box(box):
    x0,x1,y0,y1,z0,z1=map(float,box);e=np.eye(3);X,Y,Z=e
    return [(np.array([x0,y0,z0]),Z,Y,z1-z0,y1-y0),(np.array([x1,y0,z0]),Z,Y,z1-z0,y1-y0),(np.array([x0,y0,z0]),X,Z,x1-x0,z1-z0),(np.array([x0,y1,z0]),X,Z,x1-x0,z1-z0),(np.array([x0,y0,z0]),X,Y,x1-x0,y1-y0),(np.array([x0,y0,z1]),X,Y,x1-x0,y1-y0)]
def pkt(p):o,U,V,a,b=p;u,v=np.meshgrid((np.arange(int(a*G))+.5)/G,(np.arange(int(b*G))+.5)/G);return o+u[...,None]*U+v[...,None]*V
def tekst_p(p,F,tol=.12,wolne=()):
    """tekstura dowolnej plaszczyzny ze zdjec"""
    P=pkt(p);n=np.cross(p[1],p[2]);T=np.zeros(P.shape,'f4');w=np.zeros(P.shape[:2],'f4')
    for f in F:
        Q=Qf(f['n']);ok=np.isfinite(Q[...,0]);r0=np.where(ok,np.linalg.norm(Q,axis=-1),0);nn,o=normalne(np.where(ok[...,None],Q,0),ok,3);o&=np.abs((nn@f['R'].T)@n)>.85;u,v,r,k=rzut(P,f);rp=sampl(r0.astype('f4'),u,v);S=sampl(cv2.erode(cv2.morphologyEx(o.astype('u1'),cv2.MORPH_CLOSE,np.ones((15,15))),np.ones((5,5))).astype('f4'),u,v);g=k&(np.abs(rp/r-1)<tol)&(S>.5)
        yy,xx=np.mgrid[:P.shape[0],:P.shape[1]]
        for a0,a1,b0,b1 in wolne:g|=k&(xx>=a0*G)&(xx<a1*G)&(yy>=b0*G)&(yy<b1*G)
        q=np.where(g,1/r,0);im=sampl(cv2.imread(plik(f['n'])),u,v);b=q>w;T[b]=im[b];w[b]=q[b]
    return T,w>0
def pano_p(oko,PL,TX,D):
    best=np.full(D.shape[:2],np.inf,'f4');O=np.zeros(D.shape,'f4');oko=np.asarray(oko,'f8')
    for p,T in zip(PL,TX):
        o,U,V,a,b=p;n=np.cross(U,V);den=(D@n.astype('f4'));t=float((o-oko)@n)/np.where(np.abs(den)<1e-7,1e-7,den);ok=(t>1e-3)&(t<best);u=(D@U.astype('f4'))*t+float((oko-o)@U);v=(D@V.astype('f4'))*t+float((oko-o)@V);e=.004;ok&=(u>-e)&(u<a+e)&(v>-e)&(v<b+e)
        if T.shape[2]==4:
            al=cv2.remap(T[...,3],np.where(ok,u*G-.5,0).astype('f4'),np.where(ok,v*G-.5,0).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);ok&=al>.5
        # antyalias: rozmyj teksture stosownie do odleglosci (mip)
        g=(t*2*np.pi/WP)*G;c=np.zeros(D.shape,'f4')
        for i,(lo,hi) in enumerate(((0,1.6),(1.6,3.2),(3.2,1e9))):
            m=ok&(g>=lo)&(g<hi)
            if not m.any():continue
            s=1/(2**i);X=cv2.resize(T[...,:3].astype('f4'),None,fx=s,fy=s,interpolation=cv2.INTER_AREA) if i else T[...,:3].astype('f4');q=cv2.remap(X,np.where(m,u*G*s-.5,0).astype('f4'),np.where(m,v*G*s-.5,0).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);c[m]=q[m]
        O[ok]=c[ok];best[ok]=t[ok]
    return O,best
def wczytT(rm,k):t=cv2.imread(W+f't/{rm}_{k}.png',-1);return t[...,:3].astype('f4'),t[...,3]>0
def przesun(PL,t):return [(o-np.asarray(t),U,V,a,b) for o,U,V,a,b in PL]
def dopelnij(idn,PL,TX,oko=(0,0,0),wytnij=None,miesz=1.):
    """uzupelnij braki panoramy plaszczyznami pokoju (uklad punktu idn)"""
    d=np.load(W+f'p/{idn}_0.npz');V=d['V'].astype('f4');st=d['stan'].copy();Z=d['Z'].copy();D=kier(WP,HP).astype('f4');O,t=pano_p(oko,PL,TX,D)
    if wytnij is not None:st[(st==1)&wytnij(D,Z,d['OS'])]=2
    # postrzepione resztki zdjecia pomocniczego
    zn=(st<2).astype('u1');zo=cv2.morphologyEx(zn,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)));st[(st==1)&(zo==0)]=2;V[st==2]=0
    g=st==2;N=blend(V,O,st<2,g|(cv2.dilate(g.astype('u1'),np.ones((41,41)))>0));N=O+(N-O)*miesz
    q=cv2.GaussianBlur((~g).astype('f4'),(0,0),5);e=(~g)&(st==1)&(q<.98);V[g]=N[g];w=np.clip((q-.5)*2,0,1);V[e]=V[e]*w[e][:,None]+N[e]*(1-w[e])[:,None]
    Z[g]=t[g];st[g]=3;np.savez(W+f'p/{idn}_2.npz',V=np.clip(V,0,255).round().astype('u1'),stan=st,Z=Z,OS=d['OS']);cv2.imwrite(W+f'p/{idn}_2.jpg',cv2.resize(np.clip(V,0,255).astype('u1'),(2048,1024),interpolation=cv2.INTER_AREA),[1,92]);return V,st
