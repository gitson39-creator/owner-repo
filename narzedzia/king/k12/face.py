import sys,numpy as np
from PIL import Image
for f in sys.argv[1:]:
  a=np.asarray(Image.open(f).convert('RGB').resize((270,480))).astype(float)/255
  p=a[60:260,40:230].reshape(-1,3)
  mx=p.max(1);mn=p.min(1);sat=(mx-mn)/np.maximum(mx,1e-6);r,g,b=p.T;d=np.maximum(mx-mn,1e-6)
  h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
  k=(h>15)&(h<75)&(mx>0.6)
  s=(h>22)&(h<48)&(sat>0.25)&(sat<0.75)&(mx>0.6)
  print(f.split('/')[-1],k.sum(),'hue',np.percentile(h[k],[10,50,90]).round(1),'sat',np.percentile(sat[k],[10,50,90]).round(2),'skinfrac %.3f'%s.mean())
