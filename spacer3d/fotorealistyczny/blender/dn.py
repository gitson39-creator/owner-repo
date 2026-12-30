# odszumianie mapy światła z podziałem na wyspy: python3 dn.py F
import numpy as np,sys,time;from PIL import Image,ImageDraw;Image.MAX_IMAGE_PIXELS=None
from concurrent.futures import ThreadPoolExecutor as TP
R='/tmp/claude-0/s/020109963714/scratchpad/sp2/';st=sys.argv[1];pre=sys.argv[2] if len(sys.argv)>2 else 'b';t0=time.time()
a=np.load(R+f'{pre}_{st}_ind.npy').astype(np.float32);b=np.load(R+f'{pre}_{st}_dir.npy').astype(np.float32);T=a[...,:3]+b[...,:3];A=a[...,3];N=T.shape[0];del a,b
q=np.load(R+'q.npz');uv=q['uv'];n=len(uv)
k=np.round(uv.reshape(-1,2)*200000).astype(np.int64);k=k[:,0]*400000+k[:,1];_,inv=np.unique(k,return_inverse=True);inv=inv.reshape(n,3);lab=np.arange(inv.max()+1)
while True:
  m=np.minimum(np.minimum(lab[inv[:,0]],lab[inv[:,1]]),lab[inv[:,2]]);z=lab.copy()
  for c in range(3):np.minimum.at(z,inv[:,c],m)
  z=z[z]
  if (z==lab).all():break
  lab=z
isl=lab[inv[:,0]]+1;im=Image.new('I',(N,N),0);d=ImageDraw.Draw(im);P=np.stack([uv[...,0]*N,(1-uv[...,1])*N],-1)-.5
for i in range(n):d.polygon([tuple(v) for v in P[i]],fill=int(isl[i]),outline=int(isl[i]))
I=np.array(im,np.int32);print('wyspy',time.time()-t0,flush=True)
ok=(A>.5)&(I>0)&(T.max(2)>.0035)
# brzegi przy zasłoniętych miejscach (teksel w połowie pod ścianą) też są niepewne
L=np.log(T@np.array([.3,.55,.15],np.float32)+.01)
def sh(x,dy,dx):
  o=np.zeros_like(x);H=N;o[max(0,-dy):H-max(0,dy),max(0,-dx):H-max(0,dx)]=x[max(0,dy):H+min(0,dy),max(0,dx):H+min(0,dx)];return o
def bands(f):
  s=np.linspace(0,N,9).astype(int)
  with TP(4) as p:list(p.map(lambda j:f(s[j],s[j+1]),range(8)))
def pas(X,G,step,rad,sr):
  O=np.empty_like(X);pad=step*rad
  def f(y0,y1):
    a0,a1=max(0,y0-pad),min(N,y1+pad);x=X[a0:a1];g=G[a0:a1];i=I[a0:a1];o=ok[a0:a1];h=y1-y0;of=y0-a0;S=np.zeros((h,N,3),np.float32);W=np.full((h,N),1e-6,np.float32);gc=g[of:of+h];ic=i[of:of+h]
    for dy in range(-rad,rad+1):
      for dx in range(-rad,rad+1):
        ys=of+dy*step;u0,u1=max(0,-ys),min(h,a1-a0-ys);xs=dx*step;v0,v1=max(0,-xs),min(N,N-xs)
        if u1<=u0:continue
        s=np.s_[u0+ys:u1+ys,v0+xs:v1+xs];t=np.s_[u0:u1,v0:v1]
        w=(i[s]==ic[t])&o[s]
        dd=(g[s]-gc[t])/sr;ww=np.exp(-.5*(dx*dx+dy*dy)/(rad*.7)**2)*w/(1+dd*dd*dd*dd) if sr else np.exp(-.5*(dx*dx+dy*dy)/(rad*.7)**2)*w
        ww=ww.astype(np.float32);S[t]+=x[s]*ww[...,None];W[t]+=ww
    O[y0:y1]=S/W[...,None]
  bands(f);return O
lum=lambda X:np.log(X@np.array([.3,.55,.15],np.float32)+.01)
G=lum(pas(T,L,1,2,0));print('wstęp',time.time()-t0,flush=True)
X=T
for step,sr in((1,.30),(2,.22),(4,.16),(1,.16)):X=pas(X,G,step,2,sr);X=np.where(ok[...,None],X,T);G=lum(X) if step>1 else G;print(step,time.time()-t0,flush=True)
# wypełnienie: najpierw w obrębie wyspy, potem dowolnie
w=ok.astype(np.float32);F=X*w[...,None]
# wyspy cieńsze niż teksel albo całe zasłonięte: jasność od najbliższych ścianek tego samego kierunku, nie od sąsiada na mapie
from scipy.spatial import cKDTree;sys.path.insert(0,R)
mx=int(isl.max())+1;cn=np.bincount(I[ok],minlength=mx);fc=uv.mean(1);fx=np.clip((fc[:,0]*N).astype(int),0,N-1);fy=np.clip(((1-fc[:,1])*N).astype(int),0,N-1)
good=(cn[isl]>=6)&ok[fy,fx]&(I[fy,fx]==isl);bad=cn[isl]<6;ft=np.concatenate([q['c'],q['no']*.03,q['mid'][:,None]*2.],1)
if bad.any():
  from smp import samples
  f_,p_,u_=samples(np.load(R+'q2.npz')['t'],uv,q['A'],cn[isl]>=6);x_=np.clip((u_[:,0]*N).astype(int),0,N-1);y_=np.clip(((1-u_[:,1])*N).astype(int),0,N-1);h_=ok[y_,x_]&(I[y_,x_]==isl[f_]);f_,p_,x_,y_=f_[h_],p_[h_],x_[h_],y_[h_]
  dd,ii=cKDTree(np.concatenate([p_,q['no'][f_]*.03],1)).query(np.concatenate([q['c'],q['no']*.03],1)[bad],k=6,workers=4);gv=X[y_,x_];wg=1/(dd+.01)**2;val=(gv[ii]*wg[...,None]).sum(1)/wg.sum(1)[:,None]*np.clip(1.1-dd[:,:1]*1.5,.25,.95)
  ar=np.maximum(q['A'][bad],1e-9);LV=np.zeros((mx,3),np.float32);LW=np.zeros(mx);np.add.at(LV,isl[bad],val*ar[:,None]);np.add.at(LW,isl[bad],ar);LV/=np.maximum(LW,1e-12)[:,None]
  BI=np.zeros(mx,bool);BI[isl[bad]]=True;m=BI[I];F[m]=LV[I[m]];w[m]=1;print('wysp bez światła',BI.sum(),'teksele',m.sum(),time.time()-t0,flush=True)
def rosnij(k):
 for _ in range(k):
  S=np.zeros_like(F);W=np.zeros_like(w)
  for dy,dx in((0,1),(1,0),(0,-1),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)):S+=sh(F,dy,dx);W+=sh(w,dy,dx)
  m=(w==0)&(W>0);F[m]=S[m]/W[m][:,None];w[m]=1
rosnij(2)
# zasłonięte kawałki ścianek (np. bok ściany nad drzwiami): światło najbliższego widocznego miejsca w przestrzeni
im=Image.new('I',(N,N),0);d=ImageDraw.Draw(im)
for i in range(n):d.polygon([tuple(v) for v in P[i]],fill=i+1)
FI=np.array(im,np.int32)-1;ys,xs=np.nonzero((FI>=0)&(w==0));fi=FI[ys,xs];tr=np.load(R+'q2.npz')['t']
p0,p1,p2=P[fi,0],P[fi,1],P[fi,2];de=(p1[:,0]-p0[:,0])*(p2[:,1]-p0[:,1])-(p2[:,0]-p0[:,0])*(p1[:,1]-p0[:,1]);de=np.where(np.abs(de)<1e-9,1e-9,de)
b1=((xs-p0[:,0])*(p2[:,1]-p0[:,1])-(p2[:,0]-p0[:,0])*(ys-p0[:,1]))/de;b2=((p1[:,0]-p0[:,0])*(ys-p0[:,1])-(xs-p0[:,0])*(p1[:,1]-p0[:,1]))/de;b1=np.clip(b1,0,1);b2=np.clip(b2,0,1-b1);b0=1-b1-b2
pp=tr[fi,0]*b0[:,None]+tr[fi,1]*b1[:,None]+tr[fi,2]*b2[:,None]
from smp import samples
f_,p_,u_=samples(tr,uv,q['A'],cn[isl]>=6);x_=np.clip((u_[:,0]*N).astype(int),0,N-1);y_=np.clip(((1-u_[:,1])*N).astype(int),0,N-1);h_=ok[y_,x_]&(I[y_,x_]==isl[f_]);p_,x_,y_=p_[h_],x_[h_],y_[h_]
dd,ii=cKDTree(p_).query(pp,k=16,workers=4);dd=dd+.08*(np.abs((q['no'][f_[h_]][ii]*q['no'][fi][:,None]).sum(2))>.9);cx=X[y_,x_][ii];lx=np.where(dd<dd.min(1)[:,None]+.07,cx.sum(2),1e9);b_=np.argsort(lx,1)[:,:2];rr=np.arange(len(b_));c0=cx[rr,b_[:,0]];c1=cx[rr,b_[:,1]];F[ys,xs]=np.where((lx[rr,b_[:,1]]<1.4*lx[rr,b_[:,0]])[:,None],(c0+c1)/2,c0);w[ys,xs]=1;print('zasłonięte teksele',len(ys),time.time()-t0,flush=True)
rosnij(8)
def down(x,w):return x.reshape(x.shape[0]//2,2,-1,2,3).sum((1,3)),w.reshape(w.shape[0]//2,2,-1,2).sum((1,3))
lv=[(F,w)];x,ww=F,w
while x.shape[0]>8:
  s,qq=down(x*ww[...,None],ww);x=s/np.maximum(qq,1e-9)[...,None];ww=np.minimum(qq,1);lv.append((x,ww))
o=lv[-1][0]
for x,ww in lv[-2::-1]:o=o.repeat(2,0).repeat(2,1);o=x*ww[...,None]+o*(1-ww[...,None])
np.save(R+f'lm_{st}.npy',o.astype(np.float16));print('gotowe',time.time()-t0,np.percentile(o[ok],[5,50,95]))
f=lambda x:(np.clip(x/1.2,0,1)**(1/2.2)*255).astype(np.uint8)
s=np.s_[int(.70*N):int(.70*N)+N//5,int(.29*N):int(.29*N)+N//5];Image.fromarray(np.hstack([f(T[s]),f(o[s])])).save(R+'dn.png')
