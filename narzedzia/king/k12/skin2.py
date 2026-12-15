import numpy as np,glob,sys
from PIL import Image
for pat in sys.argv[1:]:
    R=[]
    for f in sorted(glob.glob(pat)):
        im=Image.open(f).convert('RGB');w,h=im.size;im=im.resize((270,int(h*270/w)))
        a=np.asarray(im).astype(np.float32)/255;H=a.shape[0];a=a[int(H*.05):int(H*.62)]
        mx=a.max(-1);mn=a.min(-1);sat=(mx-mn)/(mx+1e-6);r,g,b=a[...,0],a[...,1],a[...,2];d=mx-mn+1e-6
        hue=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
        base=(mx>0.6)&(hue>10)&(hue<60)&(sat>.2)
        R.append([((hue>22)&(hue<48)&base&(sat<.75)&(sat>.25)).mean(), (base&(hue<=22)).mean(), (base&(hue>=48)).mean(), (base&(hue>22)&(hue<48)&(sat>=.75)).mean()])
    R=np.array(R); print(pat,'skin %.3f (>3%% %.2f >8%% %.2f) too red %.3f too yellow %.3f oversat %.3f'%(np.median(R[:,0]),(R[:,0]>.03).mean(),(R[:,0]>.08).mean(),*np.median(R[:,1:],0)))
