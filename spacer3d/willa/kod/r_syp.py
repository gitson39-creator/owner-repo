from silnik import *
LAM=cv2.imread(W+'t/laminat.png').astype('f4');LI=(.055,(120,145,165))
def med(t,m):return np.median(t[m],0)
class R:
    def __init__(s,n):s.n=n;s.f=foto(n);s.PL=[];s.TX=[];s.im=cv2.imread(plik(n))
    def d(s,p,T):s.PL.append(p);s.TX.append(T)
    def t(s,p,tol=.12,w=None):return tekst_p(p,[s.f],tol,wolne=[w] if w else ())
    def pel(s,p):return s.t(p,.35,(0,p[3],0,p[4]))
    def kol(s,u,v,r=.012):h,w=s.im.shape[:2];return np.median(s.im[int((v-r)*h):int((v+r)*h),int((u-r)*w):int((u+r)*w)].reshape(-1,3),0)
    def sciana(s,p,kol,li=LI,dr=None,**k):
        t,m=s.t(p,**k);T=wklej(t,m,farba(*zer(p),kol,li))
        if dr:T=drzwi(T,*dr)
        s.d(p,T);return T
    def podloga(s,p,lat=LAM,obr=False):
        t,m=s.t(p);L=cv2.rotate(lat,cv2.ROTATE_90_CLOCKWISE) if obr else lat;K=wzor(*zer(p),L);K*=med(t,m)/np.median(K.reshape(-1,3),0);s.d(p,ao_podl(wklej(t,m,dop_kol(t,m,K))))
    def koniec(s,**k):tylko(s.n);return sklej(s.n,s.PL,s.TX,**k)
def slo(h,w,skala=.8,seed=1,s=.10):
    rn=np.random.default_rng(seed);n=cv2.GaussianBlur(rn.normal(0,1,(h,w)).astype('f4'),(0,0),sigmaX=45,sigmaY=skala);n/=n.std();return (1+n*s)[...,None]
def drewno(p,kol,pion=False,s=.12):
    w,h=rozmiar(p);T=np.ones((h,w,3),'f4')*np.array(kol);return T*(slo(w,h,s=s).transpose(1,0,2) if pion else slo(h,w,s=s))
def deski_pion(DS,p,y0,dol,T):
    """boazeria nad sciana: deski pionowe do wysokosci y0 (px), listwa"""
    w,h=rozmiar(p);D=cv2.rotate(DS,cv2.ROTATE_90_CLOCKWISE);B=wzor(*zer(p),D);T=T.copy();T[:y0]=B[:y0];T[y0-int(.03*G):y0]=np.median(DS.reshape(-1,3),0)*.75;T[y0:y0+4]*=.7;return T
def b24():
    r=R('b24');B=(-1.77,.08,-1.03,.655,-.75,1.96);A=z_box(B);zo=r.kol(.68,.35)
    r.podloga(A[3]);t,m=r.t(A[2]);r.d(A[2],wklej(t,m,rozlej(t,m)));r.sciana(A[0],r.kol(.08,.3));r.sciana(A[5],zo);r.sciana(A[4],r.kol(.08,.3))
    T=farba(*zer(A[1]),r.kol(.08,.3)*1.05,LI);z=np.arange(T.shape[1])/G+B[4];y=np.arange(T.shape[0])/G+B[2];ot=((z>-.27)&(z<.40))[None]&(y>-.72)[:,None];fr=(((z>-.31)&(z<.44))[None]&(y>-.76)[:,None])&~ot;T[fr]=(28,36,58);r.d(A[1],otwor(T,ot))
    H,TH=hol((.12,1.25,-1.03,.655,-1.7,1.6),(0,-.27,.40),[(1,1.55)],1.37);r.PL+=H;r.TX+=TH
    # komoda
    K=z_box((-1.77,-1.28,.02,.655,-.27,.29));p=K[1];t,m=r.pel(p);m&=(np.arange(m.shape[1])/G-.27>.0)[None];r.d(p,lustro(t,m));c=med(t,m);r.d(K[2],drewno(K[2],r.kol(.1,.478,.004),True));r.d(K[4],drewno(K[4],c*.8));r.d(K[5],drewno(K[5],c))
    # lozko - rog przy dolnej krawedzi
    p=prostok((-1.23,.36,.54),'x','y',.95,.295);t,m=r.pel(p);y=np.arange(m.shape[0])/G;r.d(p,wklej(t,m,rozlej(t,m)*slo(*m.shape,s=.05)));p=prostok((-1.23,.36,.54),'x','z',.95,1.4);t,m=r.pel(p);r.d(p,wklej(t,m,rozlej(t,m)))
    p=prostok((-.28,.36,.54),'z','y',1.4,.295);t,m=r.pel(p);r.d(p,wklej(t,m,rozlej(t,m)))
    r.koniec(rama=(0,0,.972,1))
def b25():
    r=R('b25');B=(-.31,2.39,-1.29,.835,-.65,2.46);A=z_box(B);k=r.kol(.75,.2)
    r.podloga(A[3],obr=True);t,m=r.t(A[2]);r.d(A[2],wklej(t,m,rozlej(t,m)));r.sciana(A[0],k*.95);r.sciana(A[1],k);r.sciana(A[5],k);r.sciana(A[4],k*.95,dr=(.95,1.72))
    S=z_box((-.31,.34,-1.29,.835,1.79,2.46));t,m=r.pel(S[4]);r.d(S[4],wklej(t,m,rozlej(t,m)))
    x0,x1,z0,z1=.50,2.33,.03,1.37;p=prostok((x0,.40,z0),'x','z',x1-x0,z1-z0);t,m=r.pel(p);nie=r.kol(.93,.90,.008);print('niebieski',nie)
    L=lustro(t,m,0);yy=np.arange(m.shape[0])/G;L[yy<.09]=nie;L=cv2.GaussianBlur(L,(0,0),1.2);T=wklej(t,m,L);r.d(p,T)
    for q,ln in((prostok((x0,.40,z0),'x','y',x1-x0,.435),x1-x0),(prostok((x0,.40,z0),'z','y',z1-z0,.435),0)):
        T=np.zeros(zer(q)[0].shape,'f4');rn=np.random.default_rng(1);n=cv2.GaussianBlur(rn.normal(0,1,T.shape[:2]).astype('f4'),(0,0),1.5);n/=n.std();T[:]=r.kol(.425,.86);a=int(.13*G);T[:a]=nie*np.linspace(1,.65,a)[:,None,None];T*=(1+n*.03)[...,None];T[a:a+4]*=.5;T[a:]*=np.linspace(1,.7,T.shape[0]-a)[:,None,None];r.d(q,T)
    r.koniec()
def dach(r,B,nach,scx,dy,belka):
    """nach: lista (y,z)-(y,z) polaci; dy = gora scian; boazeria z najwiekszej polaci"""
    x0,x1=B[0],B[1];DS=None
    for i,((ya,za),(yb,zb)) in enumerate(nach):
        V=np.array([0,yb-ya,zb-za],'f8');l=np.linalg.norm(V);p=(np.array([x0,ya,za],'f8'),np.array([1.,0,0]),V/l,x1-x0,l);t,m=r.t(p,.2)
        if DS is None:q=prost(cv2.erode(m.astype('u1'),np.ones((9,9)))>0,50);DS=t[q[1]:q[3],q[0]:q[2]].copy();print('boazeria',m.mean(),q);cv2.imwrite(W+f't/boaz_{r.n}.png',DS)
        K=wzor(*zer(p),DS);K*=np.linspace(.9,1.05,K.shape[0])[:,None,None];r.d(p,wklej(t,m,dop_kol(t,m,K) if i==0 else K) if m.sum()>3000 else K)
    b=z_box((x0,x1,*belka));c=np.median(DS.reshape(-1,3),0)
    for k,s in((2,.8),(3,.75),(4,1.0),(5,1.)):r.d(b[k],drewno(b[k],c*s))
    return DS
def b28():
    r=R('b28');B=(-1.12,.20,-1.47,.555,-.75,2.16);A=z_box(B);k=r.kol(.2,.3);DS=dach(r,B,[((-1.456,.7),(-.845,2.16)),((-1.456,.7),(-.845,-.75))],0,-.79,(-.90,-.785,.80,.90));y0=int((-.79+1.47)*G)
    r.podloga(A[3],obr=False)
    for i,kk in((0,k),(1,r.kol(.95,.3)),(5,r.kol(.8,.27)),(4,k*.97)):
        t,m=r.t(A[i]);T=farba(*zer(A[i]),kk,LI,szum=2.2);T=deski_pion(DS,A[i],y0,0,T);m2=m.copy();T2=wklej(t,m2,dop_kol(t,m2,T) if m.sum()>3000 else T);T2[:y0]=wklej(t,m,T)[:y0]
        if i==4:T2=drzwi(T2,.55,1.10)
        r.d(A[i],T2)
    K=z_box((-1.12,-.86,.09,.555,-.40,.42));p=K[1];t,m=r.pel(p);m&=(np.arange(m.shape[1])/G-.40>.06)[None];r.d(p,lustro(t,m));c=r.kol(.15,.522,.004);r.d(K[2],drewno(K[2],c,True));r.d(K[4],drewno(K[4],c))
    r.koniec()
def b29():
    r=R('b29');B=(-1.92,.17,-1.56,.625,-.72,2.66);A=z_box(B);k=r.kol(.05,.3);DS=dach(r,B,[((-1.47,1.19),(-.85,2.66)),((-1.51,.2),(-.945,1.19)),((-1.51,.2),(-.985,-.72))],0,-.83,(-.95,-.83,1.13,1.25));y0=int((-.85+1.56)*G)
    r.podloga(A[3])
    for i,kk in((0,k),(1,r.kol(.97,.3)),(5,r.kol(.62,.35)),(4,k*.97)):
        t,m=r.t(A[i]);T=farba(*zer(A[i]),kk,LI,szum=1.2);T=deski_pion(DS,A[i],y0,0,T);T2=wklej(t,m,dop_kol(t,m,T) if m.sum()>3000 else T);T2[:y0]=wklej(t,m,T)[:y0]
        if i==4:T2=drzwi(T2,1.2,1.19)
        r.d(A[i],T2)
    x0,x1,z0,z1=-1.92,-.46,-.05,.50;p=prostok((x0,.30,z0),'x','z',x1-x0,z1-z0);t,m=r.pel(p);T=wklej(t,m,lustro(t,m,0));e=np.arange(T.shape[0])/G;T*=(.7+.3*np.clip(e/.05,0,1))[:,None,None];r.d(p,T)
    for q in(prostok((x0,.30,z0),'x','y',x1-x0,.325),prostok((x1,.30,z0),'z','y',z1-z0,.325)):
        T=np.zeros(zer(q)[0].shape,'f4');T[:]=r.kol(.42,.95,.008);a=int(.05*G);P=np.load(W+'t/pasy.npz')['a'];T[:a]=np.tile(cv2.rotate(P,cv2.ROTATE_90_CLOCKWISE),(1,8,1))[:a,:T.shape[1]]*.6;T[a:]*=np.linspace(1,.7,T.shape[0]-a)[:,None,None];r.d(q,T)
    r.koniec()
def b22():
    r=R('b22');B=(-1.04,.78,-.86,1.08,-.55,1.79);A=z_box(B);t,m=r.t(A[5]);lat=t[327:446,210:438].copy();gg=lat.reshape(-1,3).mean(0);
    for i in range(3):lat[:,i*76:(i+1)*76]*=(gg/lat[4:-4,i*76+4:(i+1)*76-4].reshape(-1,3).mean(0))**.75
    lat=cv2.resize(lat,(229,122));cv2.imwrite(W+'t/plytka_l1.png',lat)
    kf=lambda p,ox=134:kafle(p,lat,ox,326-243,3,1)
    for i in(0,1,4,5):
        t,m=r.t(A[i],.12);T=kf(A[i]);T=wklej(t,m,dop_kol(t,m,T)) if m.sum()>3000 else T
        if i==4:T=drzwi(T,.95,1.62)
        if i==0:
            t,m=r.pel(prostok((-1.04,-.86,-.55),'z','y',2.34,1.94));x=np.arange(T.shape[1])/G-.55;y=np.arange(T.shape[0])/G-.86;w=((x>.385)&(x<.97))[None]&((y>-.50)&(y<.0))[:,None]&m;q=T.copy();ax=int((.385+.55)*G);n=int(.58*G);y0,y1=int(.325*G),int(.868*G);src=t[y0:y1,ax:ax+n].copy();sm=m[y0:y1,ax:ax+n]
            src=wklej(src,sm,rozlej(src,sm),2);q[y0:y1,ax:ax+n]=src;q[y0:y1,ax-n:ax]=src[:,::-1];T=q
        r.d(A[i],T)
    t,m=r.t(A[2]);r.d(A[2],wklej(t,m,rozlej(t,m)));t,m=r.t(A[3]);c=r.kol(.56,.92);K=drewno(A[3],c,True,.10);s=int(.5*G);K[::s]*=.7;K[1::s]*=.7;K[:,int(.42*G)::int(.17*G)]*=.72;r.d(A[3],ao_podl(wklej(t,m,dop_kol(t,m,K))))
    # blat, szafka, pralka, umywalka
    p=prostok((-1.04,.33,-.55),'x','z',.49,1.62);t,m=r.t(p,.12);c=r.kol(.33,.66,.006);r.d(p,wklej(t,m,dop_kol(t,m,drewno(p,c,True)) if m.sum()>2000 else drewno(p,c,True)))
    p=prostok((-.55,.33,-.55),'z','y',1.60,.75);t,m=r.pel(p);z=np.arange(m.shape[1])/G-.55;y=np.arange(m.shape[0])/G;L=drewno(p,r.kol(.25,.93),False,.08);L[:,z>.60]=(200,202,205);L[int(.70*G):]=(20,22,26);L[:int(.03*G)]=c*.8;L[:,np.abs(z-.0)<.004]*=.4;L[:,np.abs(z-.6)<.006]*=.4;r.d(p,wklej(t,m,L))



    # wanna
    kr=np.array([(-.03,1.79),(-.03,1.68),(-.02,1.32),(0,1.03),(.05,.85),(.12,.68),(.24,.50),(.42,.33),(.62,.22),(.78,.18)]);from scipy.interpolate import splprep,splev
    tck,_=splprep(kr.T,s=1e-4);kr=np.array(splev(np.linspace(0,1,34),tck)).T;p=prostok((-.05,.6,.1),'x','z',.83,1.69);w,h=rozmiar(p);pol=np.vstack([kr,[(.79,1.8)]]);M=np.zeros((h,w),'u1');cv2.fillPoly(M,[((pol-[-.05,.1])*G).astype(int)],1);ds=cv2.distanceTransform(cv2.copyMakeBorder(M,1,1,1,1,cv2.BORDER_CONSTANT),cv2.DIST_L2,5)[1:-1,1:-1]/G;T=np.ones((h,w,3),'f4')*np.array([214,220,224.]);g=np.clip((ds-.07)/.03,0,1);T*=(1-g*.20+.10*g*np.clip(ds/.35,0,1))[...,None];T*=(1-.25*np.exp(-np.abs(ds-.075)/.006))[...,None];r.d(p,otwor(T,M==0))
    for a,b in zip(kr[:-1],kr[1:]):
        U=np.array([b[0]-a[0],0,b[1]-a[1]]);l=np.linalg.norm(U);q=(np.array([a[0],.6,a[1]]),U/l,np.array([0,1.,0]),l+.004,.48);sw=.80+.16*abs(U[0]/l);T=np.ones(zer(q)[0].shape,'f4')*np.array([206,212,217.])*sw;T*=np.linspace(1.03,.82,T.shape[0])[:,None,None];T[:int(.035*G)]*=1.08;T[int(.035*G):int(.045*G)]*=.7;r.d(q,T)
    r.koniec()
    umywalka()
def umywalka(XP=-.715,ZC=.34):
    """lewa polowa umywalki = lustrzane odbicie prawdziwej prawej (plaszczyzna przez os misy)"""
    d=np.load(W+'p/b22_2.npz');V=d['V'].astype('f4');st=d['stan'];pk=np.array([(566,391),(650,396),(760,402),(850,414),(884,425),(862,441),(800,479),(740,499),(660,509),(566,507)],float)/900-.5;f=.5/np.tan(np.radians(75)/2);q=np.stack([pk[:,0]/f,pk[:,1]/f,np.ones(len(pk))],-1)@(rot('y',np.radians(-82))@rot('x',np.radians(-18))).T;t=XP/q[:,0];zy=np.stack([q[:,2]*t,q[:,1]*t],1);print(np.round(zy,3).tolist())
    # rampa barwy: odcien ze zdjecia przy styku wygasa w lewo
    cut=np.array([np.nonzero(st[y,:WP//2]==0)[0][0] if (st[y,:WP//2]==0).any() else -1 for y in range(HP)]);R_=np.ones((HP,3))
    for y in range(HP):
        c=cut[y]
        if c>60:R_[y]=np.clip((V[y,c+12:c+50].mean(0)+4)/(V[y,c-60:c-22].mean(0)+4),.7,1.35)
    R_=cv2.GaussianBlur(R_.astype('f4'),(1,0),0,sigmaX=.1,sigmaY=34) if 0 else np.stack([np.convolve(np.pad(R_[:,i],60,'edge'),np.hanning(121)/np.hanning(121).sum(),'valid') for i in range(3)],1);xs=np.arange(WP)[None];c_=np.where(cut>60,cut,0)[:,None];ds=np.clip(c_-xs,0,None);w_=np.where((c_>0)&(xs<c_),np.exp(-ds/230.),0)[...,None];V=np.clip(V*(1+(R_[:,None]-1)*w_),0,255)
    D=kier(WP,HP);ok=D[...,0]<-1e-3;t=np.where(ok,XP/np.where(ok,D[...,0],-1),0);z=D[...,2]*t;y=D[...,1]*t;zm=2*ZC-z;K=1000;M=np.zeros((900,1600),'u1');cv2.fillPoly(M,[np.round((zy+[.3,.3])*K).astype('i4')],255,cv2.LINE_AA)
    ys=y+.015*np.clip(1-(.25-z)/.33,0,1);lewo=np.clip((ZC-z)*60+.5,0,1);a=cv2.remap(cv2.GaussianBlur(M,(0,0),2).astype('f4')/255,((zm+.3)*K).astype('f4'),((ys+.3)*K).astype('f4'),cv2.INTER_LINEAR)*ok*(st!=0);P=np.stack([np.full_like(zm,XP),ys,zm],-1);n=np.linalg.norm(P,axis=-1);px=((np.arctan2(P[...,0],P[...,2])/(2*np.pi)+.5)*WP-.5).astype('f4');py=((np.arcsin(np.clip(P[...,1]/n,-1,1))/np.pi+.5)*HP-.5).astype('f4');C_=cv2.remap(V,px,py,cv2.INTER_CUBIC)
    cien=cv2.GaussianBlur(np.roll(a,(26,0),(0,1)),(0,0),22)*(st!=0);V=V*(1-.55*np.clip(cien*1.2,0,1)[...,None]*(y>.255)[...,None]);V=V*(1-a[...,None])+C_*a[...,None];V=np.clip(V,0,255).round().astype('u1');np.savez(W+'p/b22_2.npz',V=V,stan=st,Z=d['Z']);cv2.imwrite(W+'p/b22_2.jpg',cv2.resize(V,(2048,1024),interpolation=cv2.INTER_AREA),[1,92])
def b23():
    r=R('b23');B=(-1.33,.32,-1.6,1.25,-.55,1.64);A=z_box(B);t,m=tekst_p(prostok((-1.33,-1.2,-.45),'z','y',2.09,2.2),[r.f]);lat=cv2.resize(t[314:430,417:651],(242,121),interpolation=cv2.INTER_CUBIC);cv2.imwrite(W+'t/plytka_l2.png',lat);print(m[312:431,415:654].mean())
    oy=int(1.6*G)%121;ox=int((.697+.55)*G)
    for i in(0,1,4,5):
        T=kafle(A[i],lat,ox,oy);t,m=r.t(A[i],.5 if i==1 else .12,(1.30,2.0,0,2.85) if i==1 else None)
        if m.sum()>3000:T=wklej(t,m,dop_kol(t,m,T))
        if i==4:T=drzwi(T,.75,2.1)
        r.d(A[i],T)
    r.d(A[2],farba(*zer(A[2]),(205,215,222),szum=.6));T=kafle(A[3],lat*np.array([.80,.80,.82]),ox,0);r.d(A[3],T)
    K=z_box((-1.33,-.675,.33,.98,.42,1.27));w_=np.array([226,228,230.]);sz=r.kol(.1,.96,.01);fr=r.kol(.30,.95,.01);print(sz,fr)
    r.d(K[2],farba(*zer(K[2]),w_,szum=.3));T=farba(*zer(K[4]),sz,szum=.5);T[:int(.05*G)]=w_*.93;r.d(K[4],T);p=K[1];t,m=r.pel(p);L=farba(*zer(p),fr,szum=.5);L[:int(.05*G)]=w_;L[int(.33*G):int(.34*G)]*=.55;r.d(p,wklej(t,m,dop_kol(t,m,L)));r.d(K[3],farba(*zer(K[3]),sz*.5))
    r.koniec()
if __name__=='__main__':
    for a in sys.argv[1:]:globals()[a]();print(a,'ok',flush=True)
