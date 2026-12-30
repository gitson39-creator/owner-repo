import numpy as np,glob,os,sys;from PIL import Image;Image.MAX_IMAGE_PIXELS=None
R='/tmp/claude-0/s/020109963714/scratchpad/sp2/';O=R+'site/assets/city/';rng=np.random.default_rng(2)
def enc(x,M):return np.clip(np.sqrt(np.clip(x/M,0,1))*255+rng.random(x.shape,np.float32),0,255).astype(np.uint8)
what=sys.argv[1:]
if 'fac' in what:
  W=np.zeros((7*512,4*512,3),np.uint8)
  for t in range(7):
    for c,f in enumerate('EWSN'):
      a=np.load(R+f'fac/{t}_{f}.npy').astype(np.float32);b=np.stack([np.asarray(Image.fromarray(a[...,k]).resize((512,512),Image.LANCZOS)) for k in range(3)],-1);W[t*512:t*512+512,c*512:c*512+512]=enc(np.maximum(b,0),3)
  Image.fromarray(W).save(O+'fac.webp',quality=88,method=4)
for k in('klon','dab','lipa'):
  if k in what:
    fs=sorted(glob.glob(R+f'tr/{k}_*.npy'));P=np.load(fs[0]).shape[0];W=np.zeros((8*P,8*P,4),np.uint8)
    for f in fs:
      n=int(f[-6:-4]);a=np.load(f).astype(np.float32);al=np.clip(a[...,3:],0,1);c=a[...,:3]/np.maximum(al,1e-3)
      # kolor rozlany pod krawędzie liści
      lv=[(a[...,:3]*1.0,al)];x,w=lv[0]
      while x.shape[0]>3 and x.shape[0]%2==0:
        x=x.reshape(x.shape[0]//2,2,-1,2,3).sum((1,3));w=w.reshape(w.shape[0]//2,2,-1,2,1).sum((1,3));lv.append((x,w))
      o=lv[-1][0]/np.maximum(lv[-1][1],1e-6)
      for x,w in lv[-2::-1]:
        o=o.repeat(2,0).repeat(2,1);m=np.clip(w*2,0,1);o=x/np.maximum(w,1e-6)*m+o*(1-m)
      i,j=n%8,n//8;W[j*P:j*P+P,i*P:i*P+P,:3]=enc(o,1.0);W[j*P:j*P+P,i*P:i*P+P,3]=(al[...,0]*255+.5).astype(np.uint8)
    im=Image.fromarray(W);im.save(O+k+'.webp',quality=86,method=4,exact=True);im.resize((4*P,4*P),Image.BOX).save(O+k+'_s.webp',quality=84,method=4,exact=True)
for k in('near','mid','far'):
  if k in what:
    f=R+f'gr/{k}.npy';a=np.load(f)[...,:3].astype(np.float32);im=Image.fromarray(enc(np.maximum(a,0),3));im.save(O+k+'.webp',quality=87,method=4);im.resize((2048,2048),Image.BOX).save(O+k+'_s.webp',quality=86,method=4)
if 'sky' in what:
  sys.path.insert(0,R);from sky import *
print([(f,os.path.getsize(O+f)//1024) for f in sorted(os.listdir(O))])
