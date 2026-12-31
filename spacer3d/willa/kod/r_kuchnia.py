from silnik import *
B=[-2.98,.07,-1.29,1.58,-.9,2.98];f1=foto('b18');f2=para_f('b18','b19');A=z_box(B);krem=np.array([128,160,190.]);bial=(205,208,210);ciem=np.array([24,30,42.]);blat=np.array([34,34,36.])
pf,mf=tekst_p(A[3],[f2]);lat=pf[231:418,578:763];cv2.imwrite(W+'t/plytka_k.png',lat)
sufit=None;t2,m2=teks(A[2],[f1,f2]);sufit=wklej(t2,m2,rozlej(t2,m2))
t1,m1=teks(A[1],[f2],wolne=dict(b19=[(1.2,3.85,.95,1.82)]));t1=lama(t1,m1) # sciana z blatem, ze zdjecia b19
t4,m4=teks(A[4],[f2],wolne=dict(b19=[(2.12,3.05,.35,2.8)]));p5,m5=teks(A[5],[f1],wolne=dict(b18=[(.35,2.3,.25,2.6)]))
def kuchnia18():
    PL=[];TX=[]
    P=A[3];t,m=tekst_p(P,[f1]);PL.append(P);TX.append(wklej(t,m,dop_kol(t,m,kafle(P,lat,128,880-187*4))))
    PL.append(A[2]);TX.append(sufit)
    PL.append(A[4]);c=farba(t4,m4,krem,(.06,(110,140,165)));TX.append(c)
    # drzwi po lewej
    p=prostok((-1.45,-1.29,-.9),'z','y',.98,2.87);T=farba(*zer(p),krem,(.06,(110,140,165)));PL.append(p);TX.append(drzwi(T,.53,2.33))
    # sciana prawa: plytki za blatem, luk do salonu
    p=A[1];yy,xx=np.mgrid[:t1.shape[0],:t1.shape[1]];z=xx/G+B[4];y=yy/G+B[2];cz,rz,top=-.33,.40,-.80;otw=(np.abs(z-cz)<rz)&(y>top+.35-np.sqrt(np.maximum(0,1-((z-cz)/rz)**2))*.35);T=wklej(t1,z>.32,farba(*zer(p),krem,(.06,(110,140,165))),3);PL.append(p);TX.append(otwor(T,otw))
    S=z_box((.13,3.2,-1.29,1.58,-3.2,2.6));s=[farba(*zer(q),(112,166,190)) for q in S];lam=cv2.imread(W+'t/laminat.png').astype('f4');s[3]=wzor(*zer(S[3]),lam);s[2]=farba(*zer(S[2]),(150,170,180));w,h=rozmiar(S[1]);s[1]=z_foto('b20',[(.44,.10),(.985,-.02),(.985,.68),(.44,.56)],w,h)[:,::-1]
    ww=np.arange(s[0].shape[1])/G-3.2;s[0]=np.dstack([s[0],np.where(np.abs(ww-cz)<rz+.03,0,1)[None]*np.ones(s[0].shape[:2],'f4')]);PL+=S;TX+=s
    # blat, szafki dolne i gorne
    p=prostok((-.73,.6,.33),'x','z',.8,2.65);t,m=tekst_p(p,[f1]);PL.append(p);TX.append(wklej(t,m,dop_kol(t,m,farba(*zer(p),np.median(t[m],0),szum=4))))
    p=prostok((-.73,.6,.33),'x','y',.8,.98);PL.append(p);T=farba(*zer(p),ciem*1.3,szum=5);T[:int(.05*G)]=blat;TX.append(T)
    P_,T_=meble((-.70,.07,.64,1.58,.36,2.98),bial,.6);T_[0][int((1.42-.64)*G):]=ciem;PL+=P_;TX+=T_
    P_,T_=meble((-.5,.07,-1.12,-.375,.46,1.28),ciem*1.25,5);T_[0]=farba(*zer(P_[0]),bial,szum=.6)
    b,mb=tekst_p(P_[3],[f1]);T_[3]=wklej(b,mb,dop_kol(b,mb,T_[3])) if mb.sum()>500 else T_[3];PL+=P_;TX+=T_
    tylko('b18');return sklej('b18',PL,TX,zostaw=lambda y,p,Z,o:y*0>1,rama=(.022,0,1,1))
def kuchnia19():
    x0=-3.5;z1=3.15;B2=[x0,.07,-1.29,1.58,-.9,z1];Q=z_box(B2);PL=[];TX=[]
    T,m=tekst_p(Q[3],[f2]);PL.append(Q[3]);TX.append(wklej(T,m,dop_kol(T,m,kafle(Q[3],lat,392+187.2-187*2,230))))
    PL.append(Q[2]);T,m=tekst_p(Q[2],[f2]);TX.append(wklej(T,m,rozlej(T,m)))
    # sciana z oknem
    w=lama(p5,m5);c=farba(*zer(Q[5]),krem*.95,(.06,(110,140,165)));o=int((-2.98-x0)*G);W5=c.copy();ok=np.zeros(p5.shape[:2],'f4');ok[int(.18*G):int(1.92*G),int(.60*G):int(2.36*G)]=1;ok[int(1.95*G):int(2.72*G),int(.46*G):int(2.05*G)]=1;ok[:,int(2.36*G):]=0;ok*=cv2.dilate(cv2.morphologyEx(m5.astype('u1'),cv2.MORPH_OPEN,np.ones((9,9))),np.ones((41,41)));ok[int(1.95*G):]*=(np.arange(p5.shape[1])<int(1.72*G));k=cv2.GaussianBlur(ok,(0,0),3)[...,None];h=min(W5.shape[0],p5.shape[0]);n=min(p5.shape[1],W5.shape[1]-o);W5[:h,o:o+n]=W5[:h,o:o+n]*(1-k[:h,:n])+w[:h,:n]*k[:h,:n];
    yy,xx=np.mgrid[:W5.shape[0],:W5.shape[1]]/float(G);lu=((yy<.75)&(yy>.12)&(yy<.18+(xx-1.93)*.66+.05)&(xx>1.95)&(xx<2.95))|((xx>2.68)&(xx<2.92)&(yy>1.70)&(yy<1.93));MX=cv2.remap(W5.astype('f4'),((3.875-xx)*G).astype('f4'),(yy*G).astype('f4'),cv2.INTER_LINEAR);kk=cv2.GaussianBlur(lu.astype('f4'),(0,0),2)[...,None];W5=W5*(1-kk)+MX*kk
    gr=(yy>1.93)&(yy<2.72)&(xx>1.60)&(xx<2.27)&(yy>2.62-(xx-1.72)*.86-.05);MX=cv2.remap(W5.astype('f4'),(np.where(xx>2.0,3.54-xx+.0,xx-.27)*G).astype('f4'),(yy*G).astype('f4'),cv2.INTER_LINEAR);W5=np.where(gr[...,None],MX,W5);le=(yy>1.88)&(yy<2.75)&(xx>.9)&(xx<1.295);W5=np.where(le[...,None],c[:,:W5.shape[1]],W5);W5=np.where(((yy>2.67)&(yy<2.76)&(xx>1.2)&(xx<2.3))[...,None],c,W5);PL.append(Q[5]);TX.append(W5);cv2.imwrite(W+'z22.png',W5)
    PL.append(Q[0]);TX.append(farba(*zer(Q[0]),krem,(.06,(110,140,165))));PL.append(Q[4]);TX.append(farba(*zer(Q[4]),krem));PL.append(Q[1]);TX.append(farba(*zer(Q[1]),krem))
    # lodowka
    P_,T_=meble((x0,-2.93,-.62,1.55,1.48,2.12),(120,124,126),1.5);w_,h_=rozmiar(P_[1]);T_[1]=z_foto('b18',[(.3535,.253),(.431,.272),(.431,.70),(.3535,.748)],w_,h_)[:,::1];T_[5]=farba(*zer(P_[5]),(140,144,147),szum=1);PL+=P_;TX+=T_
    # szafki pod oknem/blatem
    for b,ff in(((-.70,.07,.64,1.58,.36,z1),0),((x0,-2.42,.62,1.58,.52,1.48),1)):
        P_,T_=meble(b,bial,.6);i=0 if ff==0 else 1;t,m=tekst_p(P_[i],[f2],.2);L=farba(*zer(P_[i]),bial,szum=.6);L[int((1.42-b[2])*G):]=ciem;TT=wklej(t,m,dop_kol(t,m,L)) if m.sum()>2000 else L;TT[int((1.42-b[2])*G):]=np.where(m[int((1.42-b[2])*G):,:,None],TT[int((1.42-b[2])*G):],ciem);T_[i]=TT;PL+=P_;TX+=T_
    p=prostok((x0,.60,.50),'x','z',1.16,.98);PL.append(p);TX.append(farba(*zer(p),blat,szum=4))
    p=prostok((-.73,.6,.33),'x','z',.8,z1-.33);PL.append(p);TX.append(farba(*zer(p),blat,szum=4))
    tylko('b19');return sklej('b19',do_ukl(PL,f2),TX,zostaw=lambda y,p,Z,o:y*0>1)
if __name__=='__main__':
    for a in sys.argv[1:]:dict(a=kuchnia18,b=kuchnia19)[a]()
