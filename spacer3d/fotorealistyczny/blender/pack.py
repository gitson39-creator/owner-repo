import numpy as np,json
R='/tmp/claude-0/s/020109963714/scratchpad/sp2/';O=R+'site/assets/bake/';M=json.load(open(R+'meta2.json'));P=np.fromfile(R+'pos.bin','<f4').reshape(-1,3)
u=np.load(R+'uv.npz');mid,fid,uv=u['mid'],u['fid'],u['uv'];o=np.lexsort((fid,mid));mid,fid,uv=mid[o],fid[o],uv[o]
# rowki zwinięte przy pakowaniu do punktu: biorą światło z najbliższej ścianki tego samego mebla (do 9 cm)
from scipy.spatial import cKDTree
uv=uv.reshape(-1,3,2);g=np.load(R+'q.npz');go=np.lexsort((g['fid'],g['mid']));gc=g['c'][go];gA=g['A'][go];ex=(uv.max(1)-uv.min(1)).max(1)*4096;pt=ex<.05;gd=(ex>2)&(np.abs(uv.max(1)-uv.min(1)).min(1)*4096>.8)
from smp import samples
gt=np.load(R+'q2.npz')['t'][go];f_,p_,u_=samples(gt,uv,gA,gd);uv=uv.copy();w=np.nonzero(pt)[0];m5=mid[:,None]*5.
# każdy róg osobno, najchętniej od ścianki o innym kierunku (tej, z którą zasłonięty bok się styka)
gn=g['no'][go];cp=(gt[w]*.995+gc[w][:,None]*.005).reshape(-1,3);wn=np.repeat(gn[w],3,0);wm=np.repeat(mid[w],3)
dd,ii=cKDTree(p_).query(cp,k=16,workers=4);sf=f_[ii];co_=dd+.10*(np.abs((gn[sf]*wn[:,None]).sum(2))>.9)+.04*(mid[sf]!=wm[:,None]);b=co_.argmin(1);r=np.arange(len(b))
kk=np.round(uv.reshape(-1,2)*200000).astype(np.int64);_,inv=np.unique(kk[:,0]*400000+kk[:,1],return_inverse=True);inv=inv.reshape(-1,3);lab=np.arange(inv.max()+1)
while True:
  m=lab[inv].min(1);z=lab.copy()
  for c in range(3):np.minimum.at(z,inv[:,c],m)
  z=z[z]
  if (z==lab).all():break
  lab=z
isl=lab[inv[:,0]];S3=isl[sf[r,b]].reshape(-1,3);one=(S3==S3[:,:1]).all(1)
LM=np.load(R+'lm_F.npy',mmap_mode='r');sl=np.asarray(LM[np.clip(((1-u_[:,1])*4096).astype(int),0,4095),np.clip((u_[:,0]*4096).astype(int),0,4095)]).astype(np.float32).sum(1)
d1,i1=cKDTree(p_).query(gc[w],k=24,workers=4);s1=f_[i1];c1=d1+.10*(np.abs((gn[s1]*gn[w][:,None]).sum(2))>.9)+.04*(mid[s1]!=mid[w][:,None]);c1=np.where(c1<c1.min(1)[:,None]+.02,sl[i1],1e9);r1=np.arange(len(w));b1=c1.argmin(1)
new=np.where(one[:,None,None],u_[ii[r,b]].reshape(-1,3,2),np.repeat(u_[i1[r1,b1]][:,None],3,1));uv[w]=new;print('zwiniętych',pt.sum(),'na jednej ściance',one.sum(),'najdalej',np.percentile(d1[r1,b1],[50,99,100]))
OF=np.load(R+'off.npz');q=np.lexsort((OF['fid'],OF['mid']));OF['off'][q].tofile(O+'off.bin') if False else None;ofs=OF['off'][q].copy();el=np.linalg.norm(gt-np.roll(gt,-1,1),axis=2);thin=2*gA/np.maximum(el.max(1),1e-9);ofs[pt&(thin>.05)&(gA>.01)&(ofs==0)]=255;print('cofniętych boków',(ofs==255).sum());OO=[]
out=[];U=[];uo=0;VF=[];VB=[];vo=0;MX=2.0
F=np.load(R+'v_F.npz')
try:B=np.load(R+'v_B.npz')
except Exception:B=None
def vl(Z,i,m):
  s=Z['mid']==i
  if not s.any():return np.zeros((m['nv'],3),np.uint8)
  t=np.zeros((s.sum(),3),np.float32);t[Z['vid'][s]]=Z['lv'][s]
  p=P[m['po']//3:][:m['nv']].astype(np.float64);q,inv=np.unique(np.round(p*20000).astype(np.int64),axis=0,return_inverse=True)
  return np.clip(np.sqrt(np.clip(t[inv.ravel()]/MX,0,1))*255+.5,0,255).astype(np.uint8)
for i,m in enumerate(M):
  if m['mode']=='lm':
    s=mid==i;n=s.sum();assert n==m['ni']//3,(i,n);x=uv[s].reshape(-1,2).copy();OO.append(ofs[s]);U.append(np.round(np.clip(x,0,1)*65535).astype('<u2'));out.append(dict(k=m['key'],m='lm',o=uo,n=int(n*3)));uo+=n*3*2
  elif m['mode']=='vl':
    VF.append(vl(F,i,m));VB.append(vl(B if B is not None else F,i,m) if m['grp']!='staged' else np.zeros((m['nv'],3),np.uint8));out.append(dict(k=m['key'],m='vl',o=vo,n=m['nv']));vo+=m['nv']*3
np.concatenate(OO).tofile(O+'off.bin');np.concatenate(U).tofile(O+'uv.bin');np.concatenate(VF).tofile(O+'vl_F.bin');np.concatenate(VB).tofile(O+'vl_B.bin');json.dump(dict(max=MX,meshes=[{k:(int(v) if not isinstance(v,str) else v) for k,v in d.items()} for d in out]),open(O+'light.json','w'));print(len(out),uo,vo)
