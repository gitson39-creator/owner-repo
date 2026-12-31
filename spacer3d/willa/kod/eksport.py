# zasoby strony: panorama 4096, oryginalne zdjecie jako ostra latka z maska, maska dorobionych czesci, glebia, miniatura
import sys;sys.argv_=sys.argv
from plener import *
sys.path.insert(0,W+'kod')
S=W+'str/'
def rogi(n):
    if n in HF:
        hf,ho=HF[n];im=cv2.imread(plik(n));h,w=im.shape[:2];f=.5/np.tan(np.radians(hf/2));fx,fy,cy,R=f,f*w/h,ho,np.eye(3)
    elif n=='o6':im=cv2.imread(plik(n));h,w=im.shape[:2];f=.5/np.tan(np.radians(73.7/2));fx,fy,cy,R=f,f*w/h,.425,np.eye(3)
    else:c=C()[n];fx,fy,cy,R=c['f'],c['f']*c['asp'],c['cy'],rot('y',c['yaw'])@rot('x',c['pit'])@rot('z',c['rol'])
    return lambda u,v:np.stack([(u-.5)/fx,(v-cy)/fy,np.ones_like(u)],-1)@R.T
def jeden(n):
    d=np.load(W+f'p/{n}_2.npz');V=d['V'];st=d['stan'];Z=d['Z'];cv2.imwrite(S+f'pano/{n}.webp',V,[cv2.IMWRITE_WEBP_QUALITY,80]);cv2.imwrite(S+f'dane/{n}_m.jpg',cv2.resize(V,(512,256),interpolation=cv2.INTER_AREA),[1,60])
    im=czyste(n);h,w=im.shape[:2];k=min(1,2600/max(h,w));im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else im;h,w=im.shape[:2];kie=rogi(n);g=4;U,Vv=np.meshgrid((np.arange(w//g)+.5)/(w//g),(np.arange(h//g)+.5)/(h//g));D=kie(U,Vv);D=D/np.linalg.norm(D,axis=-1,keepdims=True);px=((np.arctan2(D[...,0],D[...,2])/(2*np.pi)+.5)*WP-.5).astype('f4');py=((np.arcsin(D[...,1])/np.pi+.5)*HP-.5).astype('f4')
    m=cv2.remap((st==0).astype('u1'),px,py,cv2.INTER_NEAREST);m[:1]=m[-1:]=0;m[:,:1]=m[:,-1:]=0;ds=cv2.distanceTransform(m,cv2.DIST_L2,5);a=np.clip((ds-3)/(.018*w/g),0,1);a=a*a*(3-2*a);A=cv2.resize((a*255).astype('u1'),(w,h),interpolation=cv2.INTER_LINEAR)
    P=cv2.remap(V,px,py,cv2.INTER_LINEAR).astype('f4');F=cv2.resize(im,(w//g,h//g),interpolation=cv2.INTER_AREA).astype('f4');q=a>.99;df=np.abs(cv2.GaussianBlur(P,(0,0),2)-cv2.GaussianBlur(F,(0,0),2)).mean(2)[q].mean()
    cv2.imwrite(S+f'foto/{n}.webp',np.dstack([im,A]),[cv2.IMWRITE_WEBP_QUALITY,86])
    L=np.log(np.clip(cv2.resize(Z.astype('f4'),(256,128),interpolation=cv2.INTER_AREA),.05,60));lo,hi=float(L.min()),float(max(L.max(),L.min()+.01));cv2.imwrite(S+f'dane/{n}_z.png',np.dstack([((L-lo)/(hi-lo)*255).round().astype('u1')]*2+[cv2.resize(((st==0)*0+(st==1)*110+(st>=2)*255).astype('u1'),(256,128),interpolation=cv2.INTER_AREA)]))
    r=kie(np.array([0.,1,0,1]),np.array([0.,0,1,1]));mid=kie(np.array(.5),np.array(.5));json.dump(dict(id=n,rogi=np.round(r,5).tolist(),yaw=round(float(np.degrees(np.arctan2(mid[0],mid[2]))),2),pit=round(float(np.degrees(np.arctan2(-mid[1],np.hypot(mid[0],mid[2])))),2),zl=lo,zh=hi,praw=round(float((st==0).mean()),3),inne=round(float((st==1).mean()),3)),open(S+f'dane/{n}.json','w'))
    # podglad z siatka katow
    s=cv2.resize(V,(1440,720),interpolation=cv2.INTER_AREA)
    for y in range(-180,180,30):x=int((y/360+.5)*1440);cv2.line(s,(x,100),(x,620),(0,0,255),1);cv2.putText(s,str(y),(x+2,116),0,.45,(0,0,255),1)
    for p_ in(-30,0,30):cv2.line(s,(0,360-p_*4),(1440,360-p_*4),(0,0,255),1)
    cv2.putText(s,n,(8,150),0,1,(0,0,255),3);cv2.imwrite(W+f'p/{n}_s.png',s[100:620]);print(n,w,h,'roznica %.1f'%df,[os.path.getsize(S+f'{a}/{n}.webp')//1000 for a in('pano','foto')],flush=True)
for n in sys.argv[1:]:jeden(n)
