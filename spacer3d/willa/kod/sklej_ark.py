import cv2,numpy as np,sys,glob
o,k=sys.argv[1],int(sys.argv[2]);R=[]
for q in sys.argv[3:]:R+=[cv2.imread(f) for f in sorted(glob.glob(q+'_*.png'),key=lambda f:int(f.rsplit('_',1)[1][:-4]))]
while len(R)%k:R.append(np.zeros_like(R[0]))
cv2.imwrite(o,np.vstack([np.hstack(R[i:i+k]) for i in range(0,len(R),k)]))
