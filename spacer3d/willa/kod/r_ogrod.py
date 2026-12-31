from plener import *
def probka():
    # czysta trawa z o7 zrzutowana na plaszczyzne ziemi, jasnosc wyrownana, brzegi bezszwowe
    C_,mz=warp('o7',0,ext=0)[:2];Gd=220;x0,z0,x1,z1=-1.1,1.75,1.1,3.0;X,Z=np.meshgrid(np.arange(x0,x1,1/Gd),np.arange(z0,z1,1/Gd));a=np.arctan2(X,Z);b=np.arctan2(1.,np.hypot(X,Z));T=cv2.remap(C_.astype('f4'),((a/(2*np.pi)+.5)*WP-.5).astype('f4'),((b/np.pi+.5)*HP-.5).astype('f4'),cv2.INTER_CUBIC);l=cv2.GaussianBlur(T,(0,0),30);T=np.clip(T/l*l.reshape(-1,3).mean(0),0,255);cv2.imwrite(W+'t/trawa.png',T);print(T.shape)
PR=(.33,1)
def trawnik():plener('o7','o7',[('o8',32,{}),('b5',113,{}),('b13',183,{}),('o16',246,dict(crop=PR,ext=12))])
def sauna():plener('o2','o2',[('o8',43,dict(crop=(.52,1))),('b5',125,{}),('o7',200,{}),('o16',-87,dict(crop=PR))])
def strumien():plener('o16','o16',[('b10',43,dict(crop=(.6,1))),('o2',107,dict(crop=(.25,1))),('b5',191,{}),('o7',275,dict(crop=(0,.8)))],korony=((-24,9,10),))
def grill():plener('b8','b8',[('b13',48,dict(crop=(.5,1))),('o7',132,{}),('o16',201,dict(crop=PR)),('o8',297,dict(crop=(0,.4))),('o2',332,dict(crop=(0,.35)))])
def domy():plener('w1','w1',[('b13',69,{}),('o7',145,dict(crop=(0,.93))),('o8',232,{}),('o2',335,dict(crop=(0,.36)))],extg=(0,6),nb=(.17,2),hor=(238,222,206),zen=(205,160,112))
def ognisko():plener('b11','b11',[('b13',63,{}),('o7',147,dict(crop=(0,.93))),('b5',229,{}),('o8',315,dict(crop=(0,.58)))],zen=(222,205,192),hor=(232,226,220))
ZM=((.86,.72,.70),1.12,.72)
def odl(mz):return cv2.distanceTransform(np.concatenate([~mz]*3,1).astype('u1'),cv2.DIST_L2,5)[:,WP:2*WP]
def nocne(O,mz,c):
    # przy zdjeciu ciemno jak na zdjeciu, dalej oko przyzwyczaja sie do nocy
    t=np.clip(odl(mz)/420,0,1);t=t*t*(3-2*t);return O*np.where(mz,1,.40+.60*t)[...,None]
def napis(O,mz,c):
    # odbity w lustrze kawalek napisu portalu (poza zdjeciem) znika pod trawa z obok; napis na samym zdjeciu zostaje
    r=lambda g:np.roll(O,int(g/360*WP),1);l_=lambda a:np.maximum(cv2.GaussianBlur(a.astype('f4'),(0,0),30),4)
    for a0,a1,g in((-HF['w16'][0]/2-.2,-24,-22),(-52,-HF['w16'][0]/2+.6,13)):
        m=(~mz)&(YA[None]>a0)&(YA[None]<a1)&(PI[:,None]<-20)&(PI[:,None]>-39);B=r(g);a=np.where(mz,0,cv2.GaussianBlur(m.astype('f4'),(0,0),6))[...,None];a=np.maximum(a,(m&(cv2.GaussianBlur((~mz).astype('f4'),(0,0),1.5)>.5))[...,None]*1.) if a0>-45 else a;O=O*(1-a)+np.clip(B*l_(O)/l_(B),0,255)*a
    return O
def front():plener('w16','w16',[('b13',73,dict(grade=ZM)),('o7',155,dict(grade=ZM,crop=(0,.93))),('b5',237,dict(grade=ZM)),('o8',328,dict(grade=ZM,crop=(0,.42)))],extg=(5,5),maxd=12,nb=(-1,2),nbd=50,dolg=6,po=napis)
NC=((.36,.255,.215),1.08,.42)
def noc():plener('b2','b2',[('o8',88,dict(grade=NC,crop=(0,.5))),('o7',136,dict(grade=NC,crop=(0,.93))),('b13',217,dict(grade=NC)),('o16',285,dict(grade=NC,crop=PR))],extg=(2,2),dopas=False,grunt=(17,32,31),hor=(66,43,31),zen=(38,23,16),po=nocne)
if __name__=='__main__':
    for a in sys.argv[1:]:globals()[a]()
