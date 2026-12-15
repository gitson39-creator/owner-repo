import numpy as np,glob,sys
from PIL import Image
for pat in sys.argv[1:]:
    R=[]
    for f in sorted(glob.glob(pat)):
        a=np.asarray(Image.open(f).convert('RGB').resize((135,240))).astype(np.float32)/255
        L=.2126*a[...,0]+.7152*a[...,1]+.0722*a[...,2]; s=np.r_[L[36:150,:20].ravel(),L[36:150,-20:].ravel()]
        R.append([L[:36].mean(),s.mean(),L[60:150,40:95].mean(),(s<.12).mean(),(L[60:150,40:95]<.12).mean()])
    print(pat,'top %.3f side %.3f centre %.3f | dark side %.3f dark centre %.3f'%tuple(np.array(R).mean(0)))
