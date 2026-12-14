import json,glob,sys,numpy as np
sys.path.insert(0,'qa')
from km import m
from PIL import Image
import colorsys
S=json.load(open('frames/_shots.json'))
fs=sorted(glob.glob('qa/o_*.png'))
def skin(f):
    a=np.asarray(Image.open(f).convert('RGB').resize((270,480))).astype(float)/255
    mx=a.max(2);mn=a.min(2);sat=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
    r,g,b=a[...,0],a[...,1],a[...,2];d=np.maximum(mx-mn,1e-6)
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
    return ((h>22)&(h<48)&(sat>0.25)&(sat<0.75)&(mx>0.6)).mean()
for s in S:
    ks=[i for i in range(len(fs)) if s['t']<=(i+0.5)/2<s['end']]
    if not ks: continue
    E=[m(fs[i])['edge'] for i in ks]; G=[m(fs[i])['orange_gold'] for i in ks]; K=[skin(fs[i]) for i in ks]
    print(s['name'],'n=%d edge %.3f gold %.3f skin %.3f skin>3%% %d/%d'%(len(ks),np.mean(E),np.mean(G),np.median(K),sum(k>0.03 for k in K),len(ks)))
