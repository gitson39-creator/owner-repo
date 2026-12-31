# panoramy plenerowe: pierscien ze zdjec (glowne + sasiednie, odbicia na brzegach, szew graph-cut, mieszanie wielopasmowe), niebo i trawnik
from silnik import *
HF=dict(o7=(96.7,.505),o2=(96.7,.512),o8=(96.7,.512),o3=(96.7,.515),o16=(96.7,.47),w16=(79.6,.62),w1=(74,.73),b8=(92,.505),b11=(50,.552),b13=(71.5,.461),b10=(68.5,.492),b5=(72,.60),b7=(52,.52),b9=(50,.555),b6=(50,.51),b2=(76,.56),b40=(80,.5))
YA=((np.arange(WP)+.5)/WP-.5)*360;PI=(.5-(np.arange(HP)+.5)/HP)*180
def czyste(n):
    """zdjecie bez bialych strzalek galerii (znak portalu zostaje)"""
    im=cv2.imread(plik(n));S=dict(w16=[(.063,.483),(.942,.483)],w1=[(.061,.505),(.939,.505)],b13=[(.062,.77),(.938,.77)],b2=[(.937,.504)],b5=[(.06,.63),(.935,.63)]).get(n)
    if not S:return im
    p=W+f'czyste_{n}.png'
    if os.path.exists(p):return cv2.imread(p)
    h,w=im.shape[:2];k=512
    for u,v in S:
        x=int(np.clip(u*w-k/2,0,w-k));y=int(np.clip(v*h-k/2,0,h-k));c=im[y:y+k,x:x+k].astype('f4');M=np.zeros((k,k),'u1');cx,cy=int(u*w-x),int(v*h-y);d=c.min(2)-cv2.medianBlur(c.astype('u1'),41).min(2);M[max(cy-55,0):cy+55,max(cx-40,0):cx+40]=(d[max(cy-55,0):cy+55,max(cx-40,0):cx+40]>22);M=cv2.dilate(M,np.ones((9,9)));im[y:y+k,x:x+k]=lama(c,M==0).round().astype('u1')
    cv2.imwrite(p,im);return im
def niebo_m(o,ho,wyt=()):
    """miekka maska nieba (0..1) w ukladzie zdjecia"""
    h,w=o.shape[:2];o=o.astype('f4');B,G,R=o[...,0],o[...,1],o[...,2];a=np.minimum(B-np.maximum(G*1.0,R*1.03)-4,B-95);b=np.where(np.abs(R-B)<30,o.min(2)-168,-50)*.8;ms=np.clip(np.maximum(a,b)/18,0,1);ms[int(h*(ho-.03)):]=0
    for x0,y0,x1,y1 in wyt:ms[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]=0
    k=(ms>.5).astype('u1');_,lb,st,_=cv2.connectedComponentsWithStats(k);maly=st[:,4]<14;maly[0]=False;ms[maly[lb]]=0;return cv2.GaussianBlur(cv2.dilate(ms,np.ones((3,3))),(0,0),.7)
WYT=dict(b5=[(.27,.27,.80,.7)],w1=[(0,.42,1,1),(.45,.2,1,1)],b8=[(.44,.3,.8,1)],b10=[(0,.1,1,1)],b6=[(.0,.42,1,1)],b7=[(.55,.3,1,1)],b9=[(0,.45,1,1)],o16=[(.6,.42,1,1)],o2=[(.4,.45,1,1)],b4=[],o3=[(.2,0,1,.22),(.5,.3,1,1)],w16=[(.26,.16,.82,1)],b2=[(0,0,1,1)])
def warp(n,yaw,ext=6,crop=(0,1),grade=None,flip=False,gora=30,dol=7):
    """zdjecie na sferze z odbiciem po bokach (ext st.) i w gore (gora st.). Zwraca kolor, maske prawdziwa, maske z odbiciem, alfe nieba"""
    im=czyste(n).astype('f4');im=im[:,::-1] if flip else im;h,w=im.shape[:2];hf,ho=HF[n];f=.5/np.tan(np.radians(hf/2));fy=f*w/h
    if w>2300:im=cv2.resize(im,(2300,int(h*2300/w)),interpolation=cv2.INTER_AREA)
    ms=niebo_m(im,ho,[(1-c,b,1-a,d) if flip else (a,b,c,d) for a,b,c,d in WYT.get(n,())])
    if grade:im=np.clip(255*np.clip(im/255*np.array(grade[0]),0,1)**grade[1],0,255);g=im.mean(2,keepdims=True);im=np.clip(g+(im-g)*grade[2],0,255)
    im=np.dstack([im,ms*255]);a0,a1=[np.degrees(np.arctan((c-.5)/f)) for c in crop];y=(YA-yaw+180)%360-180;e=(ext,ext) if np.isscalar(ext) else ext;yr=np.where(y>a1,2*a1-y,np.where(y<a0,2*a0-y,y));ok=(y>=a0-e[0])&(y<=a1+e[1])&(np.abs(yr)<80);yr=np.clip(yr,-80,80);rr=np.radians(yr);u=.5+f*np.tan(rr);pt=np.degrees(np.arctan(ho*np.cos(rr)/fy));P=np.broadcast_to(PI[:,None],(HP,WP));Pr=np.where(P>pt[None]-.3,2*(pt[None]-.3)-P,P);pb=-np.degrees(np.arctan((1-ho)*np.cos(rr)/fy))[None]+.25;Pr=np.where(P<pb,2*pb-P,Pr);T=np.tan(np.radians(np.clip(Pr,-89,89)))/np.cos(rr)[None];v=ho-fy*T;U=np.broadcast_to(u[None],v.shape);H,Wd=im.shape[:2];C_=cv2.remap(im,(U*Wd-.5).astype('f4'),(v*H-.5).astype('f4'),cv2.INTER_LINEAR if w>1500 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    m=(v>.001)&(v<.999)&ok[None]&(P<pt[None]+gora)&(P>pb-dol);mb=m&(P>=pb);mz=mb&((y>=a0)&(y<=a1))[None]&(P<=pt[None]-.3);return [np.clip(C_[...,:3],0,255),mz,m,np.clip(C_[...,3]/255,0,1),np.where(ok,pt,np.nan),mb]
def stat(C_,mz,q,lo,hi):
    m=mz&(PI[:,None]>lo)&(PI[:,None]<hi)&(q<.05)&(C_[...,1]>C_[...,2]*1.02)&(C_[...,1]>C_[...,0]*1.15);p=C_[m];return (np.exp(np.log(p+3).mean(0)),len(p)) if len(p)>2000 else (None,0)
def dopasuj(L,sila=(.6,.9)):
    """jasnosc mocno, barwa slabo; pelna korekta trawy tylko na zieleni, reszta sama jasnoscia"""
    S=lambda l,lo,hi:stat(l[0],l[1],l[3],lo,hi);a=S(L[0],2,30);b=S(L[0],-35,-4)
    def gn(x,y,k):
        if not(x[1] and y[1]):return np.ones(3),1.
        g=x[0]/y[0];l_=float(np.exp(np.log(g).mean()));return np.clip(l_**k*(g/l_)**.55,.6,1.55),float(np.clip(l_**(k*.45),.75,1.25))
    for l in L[1:]:
        g0,h0=gn(a,S(l,2,30),sila[0]);g1,h1=gn(b,S(l,-35,-4),sila[1])
        if not b[1]:g1,h1=g0,h0
        t=np.clip((PI+7)/8,0,1)[:,None,None];C_=l[0];zi=np.clip((C_[...,1]-np.maximum(C_[...,2]*1.02,C_[...,0]*1.1))/(C_[...,1]+8)*9,0,1);zi=cv2.GaussianBlur(cv2.resize(zi,(1024,512),interpolation=cv2.INTER_AREA),(0,0),3);zi=cv2.resize(zi,(WP,HP))[...,None];G=(g1*zi+h1*(1-zi))*(1-t)+(g0*zi+h0*(1-zi))*t;x=C_/255;G=G.astype('f4');l[0]=np.clip(np.where(G>1,1-(1-np.clip(x,0,1))**G,x*G),0,1).astype('f4')*255
def niebo_s(L,zen=None,hor=None):
    """model nieba z nieba zdjecia glownego: barwa wg wysokosci + lokalne dopasowanie przy zdjeciu"""
    C_,mz,_,q=L[0][:4];m=mz&(q>.95);xs,cs=[],[]
    for a in np.arange(0,60,2.):
        z=m&(PI[:,None]>=a)&(PI[:,None]<a+2)
        if z.sum()>800:xs.append(a+1);cs.append(np.median(C_[z],0))
    if hor is not None:xs,cs=[2,40],[np.array(hor,float),np.array(zen,float)]
    xs=np.array(xs,float);cs=np.array(cs);A=np.stack([np.ones(len(xs)),np.exp(-xs/16)],1);k=np.linalg.lstsq(A,cs,rcond=None)[0];mn,mx=cs.min(0)*.8,np.minimum(cs.max(0)*1.06,255);p=np.maximum(PI,0);S=np.clip(np.stack([np.ones(HP),np.exp(-p/16)],1)@k,mn,mx);t=np.clip((p-35)/55,0,1)[:,None];S=(S*(1-t*np.array([.05,.13,.22])))[:,None].repeat(WP,1).astype('f4')
    if m.sum()>5000:
        s=(1024,512);mm=cv2.resize(m.astype('u1'),s,interpolation=cv2.INTER_NEAREST)>0;df=cv2.resize(np.where(m[...,None],C_-S,0).astype('f4'),s,interpolation=cv2.INTER_AREA);mm=cv2.erode(mm.astype('u1'),np.ones((3,3)))>0;R=rozlej(df,mm,6);ds=cv2.distanceTransform(np.concatenate([~mm]*3,1).astype('u1'),cv2.DIST_L2,5)[:,1024:2048];R=cv2.GaussianBlur(R,(0,0),5)*np.exp(-ds/70)[...,None];S=S+cv2.resize(R.astype('f4'),(WP,HP))
    return np.clip(S,0,255)
def pas(L):
    """laczy warstwy; L[0] = glowne (nienaruszone). Szwy graph-cut w nakladkach"""
    s=4;h,w=HP//s,WP//s;n=len(L);kor=[];im8=[];ma=[]
    # obrot, zeby szew 360 wypadl w srodku tylnej warstwy: liczenie na podwojonej szerokosci zbedne - warstwy tniemy parami
    lab=np.full((HP,WP),-1,'i2');cost=np.full((HP,WP),1e9,'f4')
    low=[cv2.resize(c,(w,h),interpolation=cv2.INTER_AREA) for c in [l[0] for l in L]];mm=[cv2.resize(m.astype('u1'),(w,h),interpolation=cv2.INTER_NEAREST)>0 for m in [l[2] for l in L]];mz=[cv2.resize(m.astype('u1'),(w,h),interpolation=cv2.INTER_NEAREST)>0 for m in [l[1] for l in L]]
    # bezpieczna baza: kazdemu pikselowi warstwa, ktorej prawdziwa czesc jest najblizej
    D=[]
    for i in range(n):q=np.concatenate([~mz[i]]*3,1).astype('u1');d=cv2.distanceTransform(q,cv2.DIST_L2,5)[:,w:2*w];D.append(np.where(mm[i],d+(0 if i==0 else 2),1e6))
    D=np.stack(D);lb=D.argmin(0);lb[D.min(0)>9e5]=-1
    # poprawa szwow: dynamiczne programowanie wzdluz pionowych granic
    lb=szwy(lb,low,mm,mz,w,h);return cv2.resize(lb.astype('i2'),(WP,HP),interpolation=cv2.INTER_NEAREST)
def szwy(lb,low,mm,mz,w,h):
    lb2=np.concatenate([lb,lb],1).copy();mid=h//2;r=lb2[mid];gr=[x for x in range(w//4,w//4+w) if r[x]!=r[x+1] and r[x]>=0 and r[x+1]>=0]
    for x in gr:
        a,b=r[x],r[x+1];pas_=60;xs=np.arange(x-pas_,x+pas_)%w;A,B=low[a][:,xs],low[b][:,xs];ok=mm[a][:,xs]&mm[b][:,xs];gx=lambda I:np.abs(np.gradient(I,axis=1)).sum(2);E=np.abs(A-B).sum(2)+.6*np.abs(gx(A)-gx(B))+.25*(gx(A)+gx(B))+.25*np.abs(np.arange(-pas_,pas_))[None]
        E=np.where(ok,E,900)
        if a==0:E=np.where(mz[0][:,xs],3000,E)
        if b==0:E=np.where(mz[0][:,xs],3000,E)
        C_=E.copy();P=np.zeros(E.shape,int)
        for y in range(1,h):
            q=np.stack([np.r_[1e9,1e9,C_[y-1,:-2]],np.r_[1e9,C_[y-1,:-1]],C_[y-1],np.r_[C_[y-1,1:],1e9],np.r_[C_[y-1,2:],1e9,1e9]]);k=q.argmin(0);P[y]=k-2;C_[y]+=q.min(0)
        j=int(C_[-1].argmin());S=np.zeros(h,int)
        for y in range(h-1,-1,-1):S[y]=j;j=int(np.clip(j+P[y,j],0,2*pas_-1))
        for y in range(h):
            o=lb[y,xs];n=np.where(np.arange(2*pas_)<=S[y],a,b);z=np.isin(o,(a,b));mA=mm[a][y,xs];mB=mm[b][y,xs];n=np.where((n==a)&~mA&mB,b,np.where((n==b)&~mB&mA,a,n));lb[y,xs]=np.where(z&(mA|mB),n,o)
    return lb
def pasma(L,lab,ile=6):
    """mieszanie wielopasmowe wg etykiet"""
    Z=None;ws=None;zn=lab>=0;pad=256
    for i,(c,mz,m) in enumerate([l[:3] for l in L]):
        g=(lab==i).astype('f4');cc=np.where(m[...,None],c,0).astype('f4')
        # rozlej kolor poza maske, zeby pasma nie ciagnely czerni
        cc=np.where(m[...,None],cc,cv2.resize(rozlej(cv2.resize(cc,(1024,512),interpolation=cv2.INTER_AREA),cv2.erode(cv2.resize(m.astype('u1'),(1024,512),interpolation=cv2.INTER_NEAREST),np.ones((3,3)))>0,2),(WP,HP)));cc=np.concatenate([cc[:,-pad:],cc,cc[:,:pad]],1);g=np.concatenate([g[:,-pad:],g,g[:,:pad]],1);GP=[g];LP=[];x=cc
        for k in range(ile):y=cv2.pyrDown(x);LP.append(x-cv2.pyrUp(y,dstsize=(x.shape[1],x.shape[0])));x=y;GP.append(cv2.pyrDown(GP[-1]))
        LP.append(x)
        if Z is None:Z=[l*q[...,None] for l,q in zip(LP,GP)];ws=GP
        else:Z=[a+l*q[...,None] for a,l,q in zip(Z,LP,GP)];ws=[a+q for a,q in zip(ws,GP)]
    Z=[a/np.maximum(q,1e-3)[...,None] for a,q in zip(Z,ws)];x=Z[-1]
    for a in Z[-2::-1]:x=cv2.pyrUp(x,dstsize=(a.shape[1],a.shape[0]))+a
    return np.clip(x[:,pad:-pad],0,255)
def szum2(h,w,sg,seed):
    rn=np.random.default_rng(seed);a=0
    for s,k in sg:n=rn.normal(0,1,(max(h//s,2)+2,max(w//s,2))).astype('f4');n=cv2.resize(np.concatenate([n,n[:,:1]],1),(w+s,h),interpolation=cv2.INTER_CUBIC)[:,:w];a=a+n/n.std()*k
    return a
def trawa_t(nazwa='trawa'):return cv2.imread(W+f't/{nazwa}.png').astype('f4')
def gora_dol(V,L,lab,S,mzL,latka,seed,maxd,korony,wys=1.,al=.8,grunt=None,wgl=False):
    h,w=HP,WP;Y=np.arange(h)[:,None]*np.ones((1,w));zn=lab>=0
    # --- korony: wysokosc nad gornym brzegiem zdjecia, wygladzona
    pt=np.stack([l[4] for l in L]);mid=lab[int(h*.42)];col=np.array([pt[mid[x],x] if mid[x]>=0 and np.isfinite(pt[mid[x],x]) else 25 for x in range(w)]);wr=lambda a,k:cv2.GaussianBlur(np.r_[a[-900:],a,a[:900]].astype('f4')[None],(0,0),k)[0,900:-900];cs=np.minimum(wr(col,45),col+4);cw=np.where(lab>=0,np.nan_to_num(pt,nan=25)[np.maximum(lab,0),np.arange(w)[None]],99) if wgl else 99.;d=PI[:,None]-np.minimum(cs[None],cw+2)
    # czy przy gornym brzegu sa liscie
    q=np.zeros((h,w),'f4')
    for i,l in enumerate(L):q[lab==i]=l[3][lab==i]
    yt=np.clip(((90-col)/180*h).astype(int)+6,0,h-30);lis=np.array([1-q[yt[x]:yt[x]+22,x].mean() for x in range(w)]);lis=np.clip((wr(lis,16)-.15)/.6,0,1)
    for yw,sz,dd in korony:lis=np.maximum(lis,np.exp(-.5*(((YA-yw+180)%360-180)/sz)**4))
    n=szum2(h,w,((420,1.),(170,.8),(70,.45)),seed);n/=n.std();lim=maxd*(.62+.22*n)
    for yw,sz,dd in korony:lim=lim+dd*np.exp(-.5*(((YA-yw+180)%360-180)/sz)**2)[None]
    lim=lim*lis[None]-(1-lis[None])*4;g=V.mean(2);lf=(g-cv2.GaussianBlur(g,(0,0),9))/(cv2.GaussianBlur(np.abs(g-cv2.GaussianBlur(g,(0,0),9)),(0,0),20)+4);n2=szum2(h,w,((26,.8),(11,.7),(5,.5)),seed+5);n2/=n2.std();W_=7.;t=(lim-d)/W_;a=np.clip((t+.20*lf+.26*n2-.35)/.16+.5,0,1);a=np.where(t>2.2,1,a);a=np.where(t<-.35,0,a);a=np.where(d<-.2,1,a)*(1-0*q);a=np.where(zn,a,0)
    kk=cv2.resize((a>.5).astype('u1'),(w//2,h//2),interpolation=cv2.INTER_NEAREST);_,lb,st,_=cv2.connectedComponentsWithStats(kk,connectivity=8);big=st[:,4]>40000;big[0]=False;zos=cv2.resize(big[lb].astype('u1'),(w,h),interpolation=cv2.INTER_NEAREST);a=a*np.clip(cv2.GaussianBlur(cv2.dilate(zos,np.ones((3,3))).astype('f4'),(0,0),1.)*1.5,0,1);a=np.where(PI[:,None]<1,1,a);O=V*a[...,None]+S*(1-a[...,None])
    # --- grunt: plaszczyzna z czystej probki, barwa lokalna ze zdjec
    rz=np.zeros((h,w),bool)
    for i,l in enumerate(L):rz|=(lab==i)&l[5]
    rz|=mzL;tr_=lambda a:np.concatenate([a]*3,1).astype('u1');gor=PI[:,None]>-2;dist=cv2.distanceTransform(tr_(rz|gor),cv2.DIST_L2,5)[:,w:2*w];dout=cv2.distanceTransform(tr_(~(rz|gor)),cv2.DIST_L2,5)[:,w:2*w];D=kier(w,h).astype('f4');Gd=220;Rz=6.;N=int(2*Rz*Gd);p=(np.arange(N)+.5)/Gd-Rz;X,Zz=np.meshgrid(p,p);yaw=np.arctan2(X,Zz);pit=np.arctan2(wys,np.hypot(X,Zz));mx=((yaw/(2*np.pi)+.5)*w-.5).astype('f4');my=((pit/np.pi+.5)*h-.5).astype('f4');T=cv2.remap(np.concatenate([V,V[:,:2]],1).astype('f4'),mx,my,cv2.INTER_LINEAR);zt=cv2.remap(np.concatenate([dist,dist[:,:2]],1).astype('f4'),mx,my,cv2.INTER_NEAREST)>12;zt&=(T[...,1]>T[...,0]*1.12)&(T.mean(2)>35)
    K0=trawa_t(latka);kn=K0.shape[0];K=np.zeros((N,N,3),'f4');K1=np.concatenate([K0,K0[::-1]],0);K1=np.concatenate([K1,K1[:,::-1]],1);r=int(np.ceil(N/K1.shape[0]))+1;sh=szum2(N,N,((300,1.),),seed+9);K=np.tile(K1,(r,r,1))[:N,:N]
    sm=(N//8,N//8);lo=rozlej(cv2.resize(T,sm,interpolation=cv2.INTER_AREA),cv2.erode(cv2.resize(zt.astype('u1'),sm,interpolation=cv2.INTER_NEAREST),np.ones((5,5)))>0,4);lo=cv2.resize(cv2.GaussianBlur(lo.astype('f4'),(0,0),4),(N,N));med=np.exp(np.log(lo[::8,::8].reshape(-1,3)+3).mean(0));Kl=np.exp(np.log(K0.reshape(-1,3)+3).mean(0));gg_=med/Kl;gl=np.exp(np.log(gg_).mean());med=Kl*gl*(gg_/gl)**.85;K=Kl*(.45*K/Kl+.55*(K.mean(2)/Kl.mean())[...,None]);lok=(lo+3)/(med+3);lok=lok if grunt is None else np.ones((1,1,3));med=med if grunt is None else np.array(grunt,float);GR=np.clip(K*(med/Kl)*np.clip(lok.mean(2,keepdims=True)*.7+lok*.3,.42,1.7)**.95*(1+.05*sh[...,None]/sh.std()),0,255);dn=np.where(D[...,1]>.03,D[...,1],1);gx=D[...,0]/dn*wys;gz=D[...,2]/dn*wys;rr=np.hypot(gx,gz);GP=[GR.astype('f4')];C_=np.zeros(O.shape,'f4')
    for k in range(3):GP.append(cv2.pyrDown(GP[-1]))
    kom=np.clip(np.log2(np.maximum((rr**2+1)*Gd/(h/np.pi),1)),0,3) # piksele plaszczyzny na piksel panoramy
    for k in range(4):
        wg=np.clip(1-np.abs(kom-k),0,1);GX=cv2.remap(GP[k],((gx+Rz)*Gd/2**k-.5).astype('f4'),((gz+Rz)*Gd/2**k-.5).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101);C_+=GX*wg[...,None]
    n3=szum2(h,w,((40,1.),(12,.8),(5,.5)),seed+7);n3/=n3.std();dl=np.clip(1-(dout-4+n3*11)/62,0,1);dl=np.where(rz|gor,1,np.where(zn,dl,0));dl=dl*dl*(3-2*dl);din=cv2.distanceTransform(tr_(zn|gor),cv2.DIST_L2,5)[:,w:2*w];dl=dl*np.clip((din-2+n3*7)/50,0,1);dl=np.where(gor,1,dl);dl[mzL]=1;gg=PI[:,None]<-1;O=np.where(gg[...,None],V*dl[...,None]+C_*(1-dl[...,None]),O);return O
def plener(idn,main,inne,latka='trawa',extg=None,dopas=True,maxd=16,zen=None,hor=None,grade=None,seed=3,korony=(),ext=8,po=None,nb=None,grunt=None,nbd=95,dolg=7):
    t0=time.time();L=[warp(main,0,ext=ext if extg is None else extg,grade=grade,dol=dolg)]+[warp(n,y,**k) for n,y,k in inne];dopasuj(L) if dopas else None;S=niebo_s(L,zen,hor)
    ds_=230
    if nb:
        f_=.5/np.tan(np.radians(HF[main][0]/2));u_=.5+f_*np.tan(np.radians(np.clip(YA,-70,70)));c_=(u_>nb[0])&(u_<nb[1])&(np.abs(YA)<75);ab=(PI[:,None]>np.nan_to_num(L[0][4],nan=99)[None]-.3)&c_[None];L[0][3]=np.where(ab,1,L[0][3]);ds_=nbd
    for i,l in enumerate(L):
        q=l[3]
        if i==0:C0=l[0].copy();ds=cv2.distanceTransform(np.concatenate([~l[1]]*3,1).astype('u1'),cv2.DIST_L2,5)[:,WP:2*WP];fa=np.clip(ds/ds_,0,1);fa0=fa*fa*(3-2*fa);q=q*np.where(l[1],0,fa0)
        l[0]=(l[0]*(1-q[...,None])+S*q[...,None]).astype('f4')
    f0=(1. if nb else 0.)*np.where(L[0][2],cv2.GaussianBlur(cv2.erode((L[0][3]>.97).astype('u1'),np.ones((9,9))).astype('f4'),(0,0),4),0)*(1-np.where(L[0][1],0,fa0));S=S*(1-f0[...,None])+C0*f0[...,None]
    lab=pas(L);V=pasma(L,lab);c,mz=L[0][:2];w=np.clip(cv2.GaussianBlur(cv2.erode(mz.astype('u1'),np.ones((9,9))).astype('f4'),(0,0),4)*2-.6,0,1)[...,None]
    mm=V*(1-w)+c*w;O=gora_dol(mm,L,lab,S,mz,latka,seed,maxd,korony,grunt=grunt,wgl=bool(nb));O=O*(1-w)+c*w
    if nb: # odbicie glownego zdjecia wygasa plynnie, bez przecieku ciemnej zieleni w niebo
        dz=max(min(extg)*WP/360-6,10);we=np.clip(1-ds/dz,0,1);we=we*we*(3-2*we)*cv2.GaussianBlur((cv2.erode(((lab==0)&L[0][2]).astype('u1'),np.ones((5,5)))).astype('f4'),(0,0),5)*(PI[:,None]>-3);we=we[...,None];O=O*(1-we)+c*we
    if po:O=po(O,mz,c)
    st=np.where(mz,0,np.where((lab>=0)&np.any([l[1]&(lab==i) for i,l in enumerate(L)],0),1,3)).astype('u1');O=np.clip(O,0,255).round().astype('u1');np.savez(W+f'p/{idn}_2.npz',V=O,stan=st,Z=np.full(st.shape,3,'f4'));cv2.imwrite(W+f'p/{idn}_2.jpg',cv2.resize(O,(2048,1024),interpolation=cv2.INTER_AREA),[1,92]);print(idn,'%.0fs'%(time.time()-t0),flush=True);return O
