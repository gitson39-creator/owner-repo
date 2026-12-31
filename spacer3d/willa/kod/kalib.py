# kalibracja aparatu z linii prostych (3 kierunki pokoju); start z MoGe
import sys,json,os;sys.path.insert(0,'/tmp/claude-0/s/020109963714/scratchpad/willa/kod')
from geo import *
from scipy.optimize import least_squares
def segm(im,mn=45):
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);s=1500/max(g.shape);g=cv2.resize(g,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    l=cv2.createLineSegmentDetector(cv2.LSD_REFINE_ADV).detect(g)[0].reshape(-1,4);d=np.hypot(l[:,2]-l[:,0],l[:,3]-l[:,1]);l=l[d>mn];h,w=g.shape
    return l/np.array([w,h,w,h]),np.hypot((l[:,2]-l[:,0]),(l[:,3]-l[:,1])),w/h
def model(p):
    f,cy,yaw,pit,rol=p;return f,cy,rot('y',yaw)@rot('x',pit)@rot('z',rol)
def res(p,S,wg,asp,lam,full=False):
    f,cy,R=model(p) # f = fx (w szerokosciach), fy=f*asp
    a=np.stack([(S[:,0]-.5)/f,(S[:,1]-cy)/(f*asp),np.ones(len(S))],-1)@R.T;b=np.stack([(S[:,2]-.5)/f,(S[:,3]-cy)/(f*asp),np.ones(len(S))],-1)@R.T
    n=np.cross(a,b);n/=np.linalg.norm(n,axis=1,keepdims=True);e=np.abs(n);k=e.argmin(1);r=e.min(1)
    if full:return r,k
    return np.r_[np.sqrt(wg)*np.minimum(r,.05)*30,lam*np.array([(cy-.5)/.25*.6,p[3]/.2*1.5,p[4]/.03])]
def kalib(n,f0=None):
    im=cv2.imread(plik(n));S,d,asp=segm(im);P,m,K=wczyt(n);R0,_=manhattan(P,m);y,pi,ro=np.radians(katy(R0));wg=d/d.mean();best=None
    for f in np.array([1,.9,1.1,1.2])*K[0,0]:
        for cy,pt in((.5,pi),(.5+np.tan(pi)*K[1,1],0.),(.5+np.tan(pi)*K[1,1]*.5,pi/2)):
            for dy in(0,-.06,.06):
                f1=min(max(f,.41),.52);q=least_squares(res,[f1,min(max(cy,.3),.7),y+dy,pt,0],bounds=([.40,.25,-1.2,-.4,-.05],[.53,.75,1.2,.4,.05]),args=(S,wg,asp,1.),x_scale=[.05,.05,.05,.05,.01],loss='soft_l1')
                if best is None or q.cost<best.cost:best=q
    p=best.x;r,k=res(p,S,wg,asp,0,True);ok=r<.012
    return dict(f=p[0],cy=p[1],yaw=p[2],pit=p[3],rol=p[4],asp=asp,zg=float((wg*ok).sum()/wg.sum()),fm=float(K[0,0]),pm=float(pi)),S,k,ok,im
if __name__=='__main__':
    J=W+'kalib.json';C=json.load(open(J)) if os.path.exists(J) else {}
    for n in sys.argv[1:]:
        c,S,k,ok,im=kalib(n);C[n]=c
        print(n,'hfov %.1f (moge %.1f) cy %.3f yaw %.1f pit %.1f rol %.2f zgodnosc %.2f'%(2*np.degrees(np.arctan(.5/c['f'])),2*np.degrees(np.arctan(.5/c['fm'])),c['cy'],*np.degrees([c['yaw'],c['pit'],c['rol']]),c['zg']),flush=True)
        v=cv2.resize(im,(1000,round(1000/c['asp'])));h,w=v.shape[:2]
        for s,kk,o in zip(S,k,ok):cv2.line(v,(int(s[0]*w),int(s[1]*h)),(int(s[2]*w),int(s[3]*h)),[(0,0,255),(0,255,0),(255,80,0)][kk] if o else (190,190,190),2)
        cv2.line(v,(0,int(c['cy']*h+np.tan(c['pit'])*c['f']*c['asp']*h)),(w,int(c['cy']*h+np.tan(c['pit'])*c['f']*c['asp']*h)),(255,0,255),1)
        cv2.imwrite(W+f'g/{n}_lin.jpg',v);json.dump(C,open(J,'w'),indent=1)
