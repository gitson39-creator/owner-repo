# wnetrze sauny: beczka (walec) + lawy + podloga, faktury ze zdjecia o6
from plener import *
n='o6';im=cv2.imread(plik(n)).astype('f4');H,Wd=im.shape[:2];hf,ho=73.7,.425;f=.5/np.tan(np.radians(hf/2));fy=f*Wd/H;YW=np.radians(1.3)
# uklad beczki (jednostka = promien): x w prawo, y w dol, z w glab (os), kamera w 0
AX,AY,ZP,ZT=0.,.54,1.46,-.95;YL,YP=.90,1.40;XL,XR=-.40,.365;YO=.547
def kam(X): # beczka -> zdjecie
    c,s=np.cos(YW),np.sin(YW);x=X[...,0]*c+X[...,2]*s;z=-X[...,0]*s+X[...,2]*c;return .5+f*x/np.maximum(z,1e-3),ho+fy*X[...,1]/np.maximum(z,1e-3),z
def smp(X):
    u,v,z=kam(X);return cv2.remap(im,(u*Wd-.5).astype('f4'),(v*H-.5).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101),(u>.004)&(u<.996)&(v>.004)&(v<.996)&(z>0)
def fala(z,a,b):t=((z-a)/(b-a))%2;return a+(b-a)*np.where(t>1,2-t,t)
def szkic():
    A=im.astype('u1').copy();t=np.linspace(0,2*np.pi,400);P=lambda x,y,z:np.stack(np.broadcast_arrays(np.asarray(x,float),y,z),-1);L=[P(AX+np.cos(t),AY+np.sin(t),ZP),P(AX+np.cos(t),AY+np.sin(t),.8),P(XL,YL,np.linspace(.6,ZP,50)),P(XR,YL,np.linspace(.6,ZP,50)),P(XL,YP,np.linspace(.6,ZP,50)),P(XR,YP,np.linspace(.6,ZP,50)),P(np.linspace(-1,1,50),YO,ZP),P(AX-.985,YL,np.linspace(.6,ZP,50))]
    for i,X in enumerate(L):u,v,_=kam(X);cv2.polylines(A,[np.stack([u*Wd,v*H],1).round().astype('i4')],False,[(0,0,255),(0,160,255),(255,0,0),(255,0,0),(0,255,0),(0,255,0),(255,0,255),(255,255,0)][i],4)
    cv2.imwrite(W+'z19.png',cv2.resize(A,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
def pano():
    D=kier(WP,HP).astype('f8');c,s=np.cos(YW),np.sin(YW);d=np.stack([D[...,0]*c-D[...,2]*s,D[...,1],D[...,0]*s+D[...,2]*c],-1);inf=1e9
    a=d[...,0]**2+d[...,1]**2;b=-(d[...,0]*AX+d[...,1]*AY);cc=AX*AX+AY*AY-1;tw=(-b+np.sqrt(np.maximum(b*b-a*cc,0)))/np.maximum(a,1e-9)
    tz=np.where(d[...,2]>0,ZP/np.maximum(d[...,2],1e-9),ZT/np.minimum(d[...,2],-1e-9));ty=lambda y:np.where(d[...,1]>1e-6,y/np.maximum(d[...,1],1e-6),inf)
    tl=ty(YL);xl=d[...,0]*tl;tl=np.where((xl<XL)|(xl>XR),tl,inf);tp=ty(YP);tx=np.where(d[...,0]>1e-6,XR/np.maximum(d[...,0],1e-6),np.where(d[...,0]<-1e-6,XL/np.minimum(d[...,0],-1e-6),inf));yx=d[...,1]*tx;tx=np.where((yx>YL)&(yx<YP),tx,inf)
    T=np.stack([tw,tz,tl,tp,tx]);k=T.argmin(0);t=T.min(0);X=d*t[...,None];O=np.zeros(D.shape,'f4')
    # walec
    m=k==0;x,y,z=X[...,0],X[...,1],X[...,2]
    def zakres(x,y): # najblizsze widoczne z dla punktu na scianie
        u0=np.abs(x+.0)*f/.485;v0=np.where(y<0,-y*fy/(ho-.012),y*fy/(.985-ho));return np.maximum(u0*1.03,v0)
    ph=np.degrees(np.arctan2(x-AX,-(y-AY)));w_=np.abs(ph)%80;ph=np.radians(np.where(w_>40,80-w_,w_)*np.sign(ph));xs=AX+np.sin(ph);ysw=AY-np.cos(ph);x_,y_=x,y;x,y=xs,ysw;za=np.minimum(zakres(x,y),1.30);Xw=np.stack([x,y,fala(z,za,1.40)],-1);O=np.where(m[...,None],smp(Xw)[0]*(1-.18*np.clip((np.abs(np.degrees(np.arctan2(x_-AX,-(y_-AY))))-50)/70,0,1))[...,None],O);x,y=x_,y_
    # lawy, podloga, fronty: mala widoczna czesc rozciagnieta wzdluz slojow
    for kk,(zb,zc,st) in {2:(None,1.20,2.2),3:(None,1.17,6.),4:(None,1.38,2.5)}.items():
        m=k==kk;za=np.minimum(zakres(x,y),zc-.06);q=fala(za+(z-za)/st,za,zc);O=np.where(m[...,None],smp(np.stack([x,y,q],-1))[0],O)
    # tyl: szyba z widokiem jak z przodu, deski ze sciany przy oknie
    m=(k==1)&(z<0);xx=-(x-AX)*.985;yy=(y-AY)*.985+AY;okno=yy<YO-.04;ys=np.where((np.abs(xx-.0)<.32)&(yy>.40),.80-yy,yy);A=np.stack([xx+AX,ys,np.full_like(x,ZP)],-1);yb=np.where(yy>.93,fala(yy,.66,.93),yy);B=np.stack([fala(xx,.34,.80)+AX,yb,np.full_like(x,ZP)],-1);C_=np.where(okno[...,None],smp(A)[0],smp(B)[0]);O=np.where(m[...,None],C_,O)
    # styki: lekkie przyciemnienie przy krawedziach powierzchni
    TS=np.sort(T,0);dt=(TS[1]-TS[0])/TS[0];ao=1-.35*np.exp(-dt/.06);O*=ao[...,None]*(1-.10*np.clip((.3-z)/1.2,0,1))[...,None]
    Dk=D;zz=np.maximum(Dk[...,2],1e-3);u=.5+f*Dk[...,0]/zz;v=ho+fy*Dk[...,1]/zz;mz=(Dk[...,2]>0)&(u>.002)&(u<.998)&(v>.002)&(v<.998);F=cv2.remap(im,(u*Wd-.5).astype('f4'),(v*H-.5).astype('f4'),cv2.INTER_LINEAR);me=cv2.erode(mz.astype('u1'),np.ones((25,25)))>0;al=np.ones((HP,WP),bool);R=pasma([[F,mz,mz],[O.astype('f4'),al,al]],np.where(me,0,1),5);w=np.clip(cv2.distanceTransform(mz.astype('u1'),cv2.DIST_L2,5)/40,0,1)[...,None];R=F*w+R*(1-w)
    cv2.imwrite(W+'p/sauna_bez.jpg',cv2.resize(np.clip(O,0,255).astype('u1'),(2048,1024)));R=np.clip(R,0,255).round().astype('u1');np.savez(W+'p/o6_2.npz',V=R,stan=np.where(mz,0,3).astype('u1'),Z=t.astype('f4'));cv2.imwrite(W+'p/o6_2.jpg',cv2.resize(R,(2048,1024),interpolation=cv2.INTER_AREA),[1,92]);print('sauna')
szkic()
if len(sys.argv)>1:pano()
