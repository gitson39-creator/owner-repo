import numpy as np,sys,math;from PIL import Image;from scipy import ndimage as nd
R='/tmp/claude-0/s/020109963714/scratchpad/sp2/';rng=np.random.default_rng(1);M=1.6;S=[]
for k in range(8):
  a=np.fromfile(R+f'dz/ob_{k}.u16',np.uint16).astype(np.float32)/20000;N=int(math.sqrt(a.size/4));P=N//8;a=a.reshape(N,N,4);W=np.zeros((N,N,4),np.uint8)
  for j in range(8):
    for i in range(8):
      s=(slice(j*P,j*P+P),slice(i*P,i*P+P));f=a[s];al=f[...,3];num,den=f[...,:3].copy(),al.copy();o=num/np.maximum(den,1e-4)[...,None]
      for g in(1.5,4,12,40):
        w=nd.gaussian_filter(al,g);c=np.stack([nd.gaussian_filter(num[...,q],g) for q in range(3)],-1)/np.maximum(w,1e-6)[...,None];m=np.clip(al*5 if g==1.5 else ok,0,1)[...,None];o=o*m+c*(1-m) if g==1.5 else o*m+c*(1-m);ok=np.clip(np.maximum(m[...,0],w*12),0,1)
      W[s]=np.dstack([np.clip(np.sqrt(np.clip(o/M,0,1))*255+rng.random((P,P,1)),0,255),al*255+.5]).astype(np.uint8)
  im=Image.fromarray(W);n=f'd{k}';im.save(R+f'site/assets/city/{n}.webp',quality=86,method=4,exact=True);im.resize((N//2,N//2),Image.BOX).save(R+f'site/assets/city/{n}_s.webp',quality=84,method=4,exact=True)
  c=im.crop((0,3*P,8*P,5*P));bg=Image.new('RGB',c.size,(150,170,200));bg.paste(c.convert('RGB'),(0,0),c.split()[3]);S.append(bg)
T=Image.new('RGB',(S[0].width,S[0].height*4));[T.paste(x,(0,i*S[0].height)) for i,x in enumerate(S[::2])];T.save(R+'dz/ob.png')
