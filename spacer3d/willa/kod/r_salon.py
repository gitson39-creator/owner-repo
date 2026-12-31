from silnik import *
from pok1 import POK
rm='salon';n,box=POK[rm];f1=foto('b20');f2=para_f('b20','b21');PL=z_box(box)
kr=np.median(wczytT(rm,0)[0][wczytT(rm,0)[1]],0)*1.04;ls=(.055,(150,168,176))
TX=[None]*6
p3,m3=teks(PL[3],[f2,f1]);lat=z_foto('b21',[(.0,.80),(.30,.80),(.30,.998),(.0,.998)],10,10)
pr=prost(m3,80);print('podloga',m3.mean(),pr);x0,y0,x1,y1=pr;cv2.imwrite(W+'t/laminat.png',p3[y0:y1,x0:x1]);TX[3]=ao_podl(wklej(p3,m3,dop_kol(p3,m3,wzor(p3*0,m3*False,p3[y0:y1,x0:x1]))))
t5,m5=teks(PL[5],[f2,f1]);TX[5]=lama(t5,m5);t2,m2=teks(PL[2],[f2,f1]);TX[2]=farba(t2,m2,np.median(t2[m2],0),szum=.6);TX[2]=wklej(t2,m2,rozlej(t2,m2))
t1,m1=teks(PL[1],[f1,f2],tol=.2,wolne=dict(b20=[(0,1.7,0,2.2)]));cv2.imwrite(W+'z20.png',t1);TX[1]=lama(t1,m1)
c=np.nonzero(m1.mean(0)>.25)[0][0]+6;x=np.arange(m1.shape[1]);zz=(x<c)[None]*np.ones((m1.shape[0],1),bool);TX[1]=wklej(TX[1],~zz,farba(*zer(PL[1]),kr,ls),4)
t0,m0=teks(PL[0],[f2,f1]);yy,xx=np.mgrid[:m0.shape[0],:m0.shape[1]];z=xx/G+box[4];y=yy/G+box[2];cz,rz=.06,.47;top=-.92;otw=(np.abs(z-cz)<rz)&(y>top+.42-np.sqrt(np.maximum(0,1-((z-cz)/rz)**2))*.42)
TX[0]=otwor(farba(t0,m0,kr,ls),otw);TX[4]=farba(*zer(PL[4]),kr*.98,ls)
H,TH=hol((-1.7,-.051,-1.04,1.16,-1.5,.75),(1,cz-rz-.02,cz+rz+.02),[(0,1.15)],1.78);PL+=H;TX+=TH
# koniec sofy (bok podlokietnika) ze zdjecia b21
sb=prostok((-.05,.66,.47),'x','y',.77,.5);PL.append(sb);TX.append(z_foto('b21',[(.1265,.505),(.208,.585),(.187,.72),(.128,.645)],*rozmiar(sb)))
BR=np.array([22,34,58.]);gp=prostok((-.05,.655,.47),'x','z',.74,.75);PL.append(gp);TX.append(farba(*zer(gp),BR,szum=5));bp=prostok((-.05,.42,.60),'x','y',.2,.3);PL.append(bp);TX.append(farba(*zer(bp),BR,szum=5))
if __name__=='__main__':
    for idn,b in(('b20','b21'),('b21','b20')):
        t=np.zeros(3) if idn=='b20' else f2['t']
        sklej(idn,przesun(PL,t),TX,zostaw=(lambda y,p,Z,o:(y>-105)&(y<-28)&(p<32)&(p>-42)) if idn=='b20' else (lambda y,p,Z,o:y*0>1),rama=None if idn=='b20' else (0,0,.968,1))
