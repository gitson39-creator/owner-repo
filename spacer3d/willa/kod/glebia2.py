# glebia dla skalibrowanych zdjec: punkty od razu w ukladzie pokoju (X prawo, Y dol, Z glab), aparat w (0,0,0)
import sys,json,os,time;sys.path[:0]=['/tmp/claude-0/s/020109963714/scratchpad/willa/'+x for x in('kod','shim','src/m/MoGe-main')]
from geo import *
import torch
from moge.model.v1 import MoGeModel
def kam(c):return c['f'],c['f']*c['asp'],c['cy'],rot('y',c['yaw'])@rot('x',c['pit'])@rot('z',c['rol'])
def kier_foto(c,w,h):
    fx,fy,cy,R=kam(c);u,v=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h);d=np.stack([(u-.5)/fx,(v-cy)/fy,np.ones_like(u)],-1);return d@R.T
if __name__=='__main__':
    torch.set_num_threads(4);C=json.load(open(W+'kalib.json'));m=MoGeModel.from_pretrained(W+'mod/moge/model.pt').eval()
    for n in sys.argv[1:]:
        t=time.time();c=C[n];im=cv2.imread(plik(n));fx,fy,cy,R=kam(c)
        # wirtualny aparat pochylony tak, by srodek zdjecia byl w srodku kadru
        th=np.arctan((.5-cy)/fy);V=rot('x',-th);h,w=im.shape[:2];W2=1024;H2=round(W2*h/w)
        # zakres: rogi zdjecia
        co=np.array([[(u-.5)/fx,(v-cy)/fy,1] for u in(0,.5,1) for v in(0,1)])@V # do ukladu wirtualnego (V^-1 d)
        k=np.abs(co[:,0]/co[:,2]).max()*1.001;f2=.5/k;ky=np.abs(co[:,1]/co[:,2]).max();asp2=k/ky;H2=round(W2/asp2)
        u,v=np.meshgrid((np.arange(W2)+.5)/W2,(np.arange(H2)+.5)/H2);d=np.stack([(u-.5)/f2,(v-.5)/(f2*W2/H2),np.ones_like(u)],-1)@V.T
        U=d[...,0]/d[...,2]*fx+.5;Vv=d[...,1]/d[...,2]*fy+cy
        q=cv2.remap(cv2.resize(im,(1500,round(1500*h/w)),interpolation=cv2.INTER_AREA),(U*1500-.5).astype('f4'),(Vv*round(1500*h/w)-.5).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        with torch.inference_mode(),torch.autocast('cpu',torch.bfloat16):
            o=m.infer(torch.from_numpy(cv2.cvtColor(q,cv2.COLOR_BGR2RGB)).permute(2,0,1).float()/255,fov_x=float(2*np.degrees(np.arctan(k))),use_fp16=False)
        P=o['points'].float().numpy().astype('f8');M=o['mask'].numpy();z=P[...,2];z[~M]=np.nan
        # z na siatke zdjecia
        w3=1500;h3=round(1500*h/w);D=kier_foto(c,w3,h3);dv=(D@R)@V;uu=dv[...,0]/dv[...,2]*f2+.5;vv=dv[...,1]/dv[...,2]*f2*W2/H2+.5
        zz=cv2.remap(z.astype('f4'),(uu*W2-.5).astype('f4'),(vv*H2-.5).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        Q=D*(zz/dv[...,2])[...,None]
        np.savez_compressed(W+f'g/{n}_p.npz',Q=Q.astype('f4'));a=Q[np.isfinite(Q[...,0])]
        print(n,(w3,h3),'x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f'%tuple(np.percentile(a,[.5,99.5],axis=0).T.ravel()),'%.0fs'%(time.time()-t),flush=True)
