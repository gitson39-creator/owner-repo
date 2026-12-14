import numpy as np,glob,sys
from PIL import Image
import colorsys
S='/tmp/claude-0/-home-user-owner-repo/3c88b56e-3afe-5f26-aa10-b67078d5c087/scratchpad/kr/k12/'
def feat(p):
    im=Image.open(p).convert('RGB');w,h=im.size;im=im.resize((270,int(h*270/w)),Image.BILINEAR)
    a=np.asarray(im).astype(np.float32)/255;H=a.shape[0];a=a[int(H*.05):int(H*.62)]
    mx=a.max(-1);mn=a.min(-1);sat=(mx-mn)/(mx+1e-6);L=.2126*a[...,0]+.7152*a[...,1]+.0722*a[...,2]
    r,g,b=a[...,0],a[...,1],a[...,2];d=mx-mn+1e-6
    hue=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
    skin=(hue>22)&(hue<48)&(sat>0.25)&(sat<0.75)&(mx>0.6)
    white=(sat<0.15)&(L>0.75)
    gx=np.abs(np.diff(L,axis=1))[:-1];gy=np.abs(np.diff(L,axis=0))[:,:-1];e=(gx+gy)>0.12
    hh=e.shape[0]
    bands=[e[:hh//3].mean(),e[hh//3:2*hh//3].mean(),e[2*hh//3:].mean()]
    hi=(L>0.7).mean(); 
    # local contrast: std of L in 9x9 blocks
    Lb=L[:L.shape[0]//9*9,:L.shape[1]//9*9].reshape(L.shape[0]//9,9,-1,9).std(axis=(1,3)).mean()
    # colour count: unique quantized hues among saturated
    col=sat>0.3; hq=(hue[col]//30).astype(int); nh=len([k for k in range(12) if (hq==k).mean()>0.03]) if col.any() else 0
    return [skin.mean(),white.mean(),hi,Lb,nh]+bands
for name,pat in [('OURS','qa/o_*.png'),('REF','qa_ref/r_*.png')]:
    F=np.array([feat(p) for p in sorted(glob.glob(S+pat))])
    print(name,'skin med %.3f  share>3%% %.2f  share>8%% %.2f | white %.3f | hi %.3f | locstd %.3f | nhues %.1f | edge bands %.3f %.3f %.3f'%(np.median(F[:,0]),(F[:,0]>0.03).mean(),(F[:,0]>0.08).mean(),np.median(F[:,1]),np.median(F[:,2]),np.median(F[:,3]),F[:,4].mean(),*np.median(F[:,5:],0)))
