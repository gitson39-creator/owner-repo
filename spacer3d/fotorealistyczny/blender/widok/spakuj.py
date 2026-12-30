# kadry PNG -> webp z brzegami wtopionymi w jednolite tło
import glob,os,numpy as np;from PIL import Image;from concurrent.futures import ThreadPoolExecutor
D='/tmp/claude-0/s/020109963714/scratchpad/sp2/';O=D+'site/assets/widok/';os.makedirs(O,exist_ok=True);F=sorted(glob.glob(D+'ovr/k/*.png'))
C=np.median([np.asarray(Image.open(f))[:8,:8,:3].reshape(-1,3).mean(0) for f in F[::3]],0).round();print('tło',C)
def one(f):
  n=os.path.basename(f)[:-4];o=O+n+'.webp'
  if os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(f):return 0
  a=np.asarray(Image.open(f).convert('RGB')).astype(np.float32);h,w,_=a.shape;s=lambda n:np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/(n*.085),0,1);m=np.outer(s(h),s(w));m=(m*m*(3-2*m))[...,None]
  d=np.abs(a-C).max(2,keepdims=True);q=np.clip((d-3)/5,0,1);a=(C+(a-C)*q)*m+C*(1-m);im=Image.fromarray(np.clip(a+.5,0,255).astype(np.uint8));im.save(o,quality=90 if w>1100 else 80,method=5)
  if w>1100:im.resize((1024,800),Image.LANCZOS).save(O+n+'_s.webp',quality=84,method=5)
  return 1
with ThreadPoolExecutor(2) as p:print('nowe',sum(p.map(one,F)),'MB',sum(os.path.getsize(f) for f in glob.glob(O+'*'))/1e6)
