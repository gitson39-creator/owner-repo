# okna.py wyjscie id wersja  yaw,pit,fov ...  -> kilka widokow perspektywicznych obok siebie
from pano import *
o,i,v=sys.argv[1:4];d=np.load(W+f'p/{i}_{v}.npz');R=[]
for a in sys.argv[4:]:
    y,p,f=map(float,a.split(','));im=widok(d['V'],y,p,f,900)[0] if isinstance(widok(d['V'],y,p,f,64),tuple) else widok(d['V'],y,p,f,900);im=np.ascontiguousarray(im);cv2.putText(im,a,(10,30),0,.8,(0,0,255),2);R.append(im)
cv2.imwrite(o,np.hstack(R))
