# czarne ślady po płytach balkonów (wnętrze muru) -> piksele z kafla z widocznymi płytami
import numpy as np;from PIL import Image,ImageFilter
R='/tmp/claude-0/s/020109963714/scratchpad/sp2/';a=np.asarray(Image.open(R+'site/assets/city/fac.webp').convert('RGB')).astype(np.float32);b=np.asarray(Image.open(R+'fac_stare.webp').convert('RGB')).astype(np.float32)
la,lb=a.max(2),b.max(2);print('percentyle',np.percentile(la,[.5,1,2,5]).round());m=((la<26)&(lb>la+8));m[3*512:6*512]=False;y=np.arange(la.shape[0])%128;m[(y>=10)&(y<122)]=False
M=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.7));k=np.asarray(M).astype(np.float32)[...,None]/255
o=(a*(1-k)+b*k).clip(0,255).astype(np.uint8);print('zmienione %',round(m.mean()*100,2));Image.fromarray(o).save(R+'site/assets/city/fac.webp',quality=88,method=4)
Image.fromarray(np.concatenate([a[:1536,:512],o[:1536,:512],a[:1536,512:1024],o[:1536,512:1024]],1).astype(np.uint8)).save(R+'c1.png')
