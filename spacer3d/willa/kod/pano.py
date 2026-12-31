# panoramy punktow: zloz (zdjecia) + uzupelnij (malarz) ; p/<id>.npz: kolor BGR, stan 0 glowne 1 inne 2 brak, odl
from sklad import *
import subprocess,time,os,OpenEXR,scipy.sparse as sp,scipy.sparse.linalg as sl
from scipy import ndimage as nd
BL='/tmp/claude-0/s/020109963714/scratchpad/rb/blender-4.2.23-linux-x64/blender'
WP,HP=4096,2048
def glowne(n,D,w3=None):
    c=C()[n];fx,fy,cy,R=kam(c);im=cv2.imread(plik(n));k=(w3 or 2200)/im.shape[1]
    if k<1:im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    return na_pano(im,np.array([[fx,0,.5],[0,fy,cy],[0,0,1]]),R,D)
def exr(f):
    e=OpenEXR.File(f,separate_channels=True);ch=e.parts[0].channels if len(e.parts)==1 else {k:v for p in e.parts for k,v in p.channels.items()}
    g=lambda s:np.array(next(v.pixels for k,v in ch.items() if k.endswith(s))).astype('f4')
    a=g('Combined.A');z=g('Depth.Z');c=np.stack([g('Combined.B'),g('Combined.G'),g('Combined.R')],-1)
    try:
        u,v=(g('UV.U'),g('UV.V')) if any(k.endswith('UV.U') for k in ch) else (g('UV.X'),g('UV.Y'));dx=lambda q:cv2.blur(np.gradient(q,axis=1),(5,5));dy=lambda q:cv2.blur(np.gradient(q,axis=0),(5,5))
        a1,b1,c1,d1=dx(u)*3000,dy(u)*3000,dx(v)*2000,dy(v)*2000;E=(a1**2+b1**2+c1**2+d1**2)/2;F=np.abs(a1*d1-b1*c1);q=np.sqrt(np.maximum(E-np.sqrt(np.maximum(E*E-F*F,0)),0))
    except StopIteration:print('brak uv',list(ch)[:12]);q=np.ones_like(z)
    return c/np.maximum(a,1e-3)[...,None],a,z,q
def blend(baza,nowe,mb,mn,it=0):
    """dopasuj nowe do bazy: roznica kolorow na styku rozlana gladko (Laplace) po obszarze nowe"""
    s=4;h,w=baza.shape[0]//s,baza.shape[1]//s;f=lambda x,m:cv2.resize((x*m[...,None]).astype('f4'),(w,h),interpolation=cv2.INTER_AREA)/np.maximum(cv2.resize(m.astype('f4'),(w,h),interpolation=cv2.INTER_AREA),1e-3)[...,None]
    B=cv2.resize(mb.astype('f4'),(w,h),interpolation=cv2.INTER_AREA)>.5;N=cv2.resize(mn.astype('f4'),(w,h),interpolation=cv2.INTER_AREA)>.5
    st=N&B;R=N&~B
    if st.sum()<20 or R.sum()<1:return nowe
    d=f(baza,mb)-f(nowe,mn);d=cv2.GaussianBlur(np.where(st[...,None],d,0).astype('f4'),(0,0),3)/np.maximum(cv2.GaussianBlur(st.astype('f4'),(0,0),3),1e-3)[...,None]
    d=np.clip(d,-70,70);ix=np.full((h,w),-1);ix[R]=np.arange(R.sum());y,x=np.nonzero(R);n=len(y);rows=[];cols=[];val=[];b=np.zeros((n,3));dg=np.full(n,.0015)
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
        yy=y+dy;xx=(x+dx)%w;o=(yy>=0)&(yy<h);yy=np.clip(yy,0,h-1);inR=o&R[yy,xx];inS=o&st[yy,xx];dg+=inR+inS;i=np.nonzero(inR)[0];rows.append(i);cols.append(ix[yy[i],xx[i]]);val.append(-np.ones(len(i)));j=np.nonzero(inS)[0];b[j]+=d[yy[j],xx[j]]
    A=sp.csr_matrix((np.r_[tuple(val)],(np.r_[tuple(rows)],np.r_[tuple(cols)])),(n,n))+sp.diags(dg);lu=sl.splu(A.tocsc());G=np.zeros((h,w,3),'f4');G[st]=d[st];G[R]=lu.solve(b)
    m=(st|R).astype('f4');G=cv2.GaussianBlur(G*m[...,None],(0,0),1.5)/np.maximum(cv2.GaussianBlur(m,(0,0),1.5),1e-3)[...,None]
    return np.clip(nowe+cv2.resize(G,(baza.shape[1],baza.shape[0]),interpolation=cv2.INTER_LINEAR),0,255)
def zloz(idn,gl,inne=(),pioro=14,usun=None):
    """inne: [(nazwa, cwiartki, t, s)]"""
    D=kier(WP,HP);A,m=glowne(gl,D);A=A.astype('f4');Z=np.zeros((HP,WP),'f4');stan=np.where(m>0,0,2).astype('u1');V=A*(m>0)[...,None];OS=np.ones((HP,WP),'f4')*9
    J=[]
    for i,(n,q,t,s) in enumerate(inne):
        if not os.path.exists(W+f'g/{n}_s.npz'):from siatka import siatka;siatka(n)
        J.append(dict(wy=W+f'p/{idn}_{n}.exr',szer=WP,siatki=[dict(n=n,img=plik(n),R=rot('y',q*np.pi/2).tolist(),s=float(s),t=[float(x) for x in t])]))
    J=[j for j in J if not os.path.exists(j['wy'])]
    if J:json.dump(J,open(W+f'p/{idn}.json','w'));o=subprocess.run([BL,'-b','--factory-startup','-P',W+'kod/bl_pano.py','--',W+f'p/{idn}.json'],capture_output=True,text=True);print([l for l in o.stdout.splitlines() if 'PANO' in l or 'Error' in l] or o.stderr[-800:])
    for n,q,t,s in inne:
        c,a,z,ost=exr(W+f'p/{idn}_{n}.exr');mn=cv2.erode((a>.98).astype('u1'),np.ones((3,3)))>0
        if usun and n in usun:
            for x0,y0,x1,y1 in usun[n]:mn[y0:y1,x0:x1]=0
        c=c*255 if c.max()<1.5 else c;mb=stan<2;N=blend(V,c,mb,mn);g=mn&~mb;V[g]=N[g];Z[g]=z[g];stan[g]=1;OS[g]=ost[g]
        if n==inne[0][0]:
            al=np.clip(m*A.shape[1]/ (2*np.pi)/pioro*1.2,0,1);al=al*al*(3-2*al);u=mn&(m>0)&(al<1);V[u]=(A[u]*al[u][:,None]+N[u]*(1-al[u])[:,None])
    np.savez(W+f'p/{idn}_0.npz',V=np.clip(V,0,255).round().astype('u1'),stan=stan,Z=Z,OS=np.where(stan==1,OS,9).astype('f2'));print(idn,'brak %.0f%%'%(100*((stan==2)*np.cos((np.arange(HP)+.5)/HP*np.pi-np.pi/2)[:,None]).sum()/(np.cos((np.arange(HP)+.5)/HP*np.pi-np.pi/2).sum()*WP)));return V,stan
def widok(V,yaw,pit,fov,N,inter=cv2.INTER_LINEAR):
    f=.5/np.tan(np.radians(fov)/2);u,v=np.meshgrid((np.arange(N)+.5)/N-.5,(np.arange(N)+.5)/N-.5);d=np.stack([u/f,v/f,np.ones_like(u)],-1)@(rot('y',np.radians(yaw))@rot('x',np.radians(pit))).T;d/=np.linalg.norm(d,axis=-1,keepdims=True)
    h,w=V.shape[:2];x=((np.arctan2(d[...,0],d[...,2])/(2*np.pi)+.5)*w-.5);y=(np.arcsin(np.clip(d[...,1],-1,1))/np.pi+.5)*h-.5
    P=np.concatenate([V[:,-8:],V,V[:,:8]],1);return cv2.remap(P,(x+8).astype('f4'),y.astype('f4'),inter,borderMode=cv2.BORDER_REPLICATE)
def z_widoku(T,yaw,pit,fov,D):
    f=.5/np.tan(np.radians(fov)/2);d=D@(rot('y',np.radians(yaw))@rot('x',np.radians(pit)));z=np.where(d[...,2]>.01,d[...,2],1);u=d[...,0]/z*f+.5;v=d[...,1]/z*f+.5;ok=(d[...,2]>.01)&(u>0)&(u<1)&(v>0)&(v<1);n=T.shape[0]
    return cv2.remap(T,(u*n-.5).astype('f4'),(v*n-.5).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),ok
def maluj(im,ma,prompt,naz,**k):
    f=W+f'zad/{naz}';np.savez(f+'_.npz.t',im=im[...,::-1],ma=ma,prompt=prompt,**k);os.replace(f+'_.npz.t.npz',f+'.npz')
    while not os.path.exists(f+'.png'):
        if os.path.exists(f+'.npz.zly'):raise RuntimeError('malarz')
        time.sleep(.3)
    o=cv2.imread(f+'.png');os.remove(f+'.png');return o
NEG='text, watermark, people, person, blurry, distorted, cartoon, painting, low quality, frame, collage'
def uzup(idn,prompty,widoki,N=1024,seed=7,start=None,kroki=7,D=None,cfg=1.5):
    d=np.load(W+f'p/{start or idn+"_0"}.npz');V=d['V'].astype('f4');stan=d['stan'].copy();D=kier(WP,HP) if D is None else D
    for i,(yaw,pit,fov,kl) in enumerate(widoki):
        zn=(stan<2).astype('u1')*255;K=widok(V,yaw,pit,fov,N);M=widok(zn,yaw,pit,fov,N,cv2.INTER_NEAREST)<255
        if M.mean()<.004:continue
        # wstepne wypelnienie: rozlany kolor
        M2=cv2.dilate(M.astype('u1'),np.ones((9,9)))>0;q=K.copy();q[M2]=0;w8=(~M2).astype('f4');acc=q.copy();ww=w8.copy()
        for sg in(4,12,40,120,300):
            a=cv2.GaussianBlur(q,(0,0),sg);b=cv2.GaussianBlur(w8,(0,0),sg);f=(ww<.02)&(b>.02);acc[f]=a[f]/b[f][:,None];ww[f]=1
        t=time.time();o=maluj(np.clip(acc,0,255).astype('u1'),M2.astype('u1')*255,prompty[kl],f'{idn}_{i:02d}',seed=seed+i,kroki=kroki,neg=NEG,cfg=cfg).astype('f4')
        P,ok=z_widoku(np.dstack([o,M2.astype('f4')*255]),yaw,pit,fov,D);braki=(stan==2)
        nz=ok&(P[...,3]>=0);Nn=blend(V,P[...,:3],stan<2,nz&(cv2.dilate(braki.astype('u1'),np.ones((25,25)))>0));g=nz&braki;V[g]=Nn[g];stan[g]=3
        print(idn,i,(yaw,pit,fov),'%.0fs'%(time.time()-t),flush=True)
        cv2.imwrite(W+f'p/{idn}_pod.jpg',cv2.resize(V,(2048,1024),interpolation=cv2.INTER_AREA))
    st0=d['stan'];np.savez(W+f'p/{idn}_1.npz',V=np.clip(V,0,255).round().astype('u1'),stan=np.where(st0==2,np.where(stan==2,2,3),st0),Z=d['Z'])
    return V,stan
