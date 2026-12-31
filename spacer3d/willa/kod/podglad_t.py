import cv2,numpy as np,sys
W='/tmp/claude-0/s/020109963714/scratchpad/willa/'
R=[]
for rm in sys.argv[2:]:
    A=np.zeros((260,2000,3),'u1')+60;x=0
    for k in(3,2,0,1,4,5):
        t=cv2.imread(W+f't/{rm}_{k}.png',-1);c=t[...,:3].copy();c[t[...,3]==0]=(120,0,120);s=min(330/c.shape[1],235/c.shape[0]);c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);A[22:22+c.shape[0],x:x+c.shape[1]]=c;cv2.putText(A,f"{rm} {['x-','x+','sufit','podloga','z-','z+'][k]} {t.shape[1]}x{t.shape[0]}",(x+3,15),0,.42,(255,255,255),1);x+=334
    R.append(A)
cv2.imwrite(sys.argv[1],np.vstack(R))
