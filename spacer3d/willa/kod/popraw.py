# poprawa glebi do punktow z triangulacji (skala wspolna = uklad zdjecia a)
from pary import *
import pary,sklad
sklad.Qf=lambda n:np.load(W+f'g0/{n}_p.npz')['Q'].astype('f8')
from tri import tri
def dop(n,d,r,cel,lam=.02):
    l=np.log(cel/r);A=np.stack([np.ones(len(r)),np.log(r)-np.log(np.median(r)),d[:,0],d[:,1],d[:,2]],1);m=np.log(np.median(r))
    w=np.ones(len(r))
    for _ in range(20):
        S=A.T@(A*w[:,None])+np.diag([1e-6,lam*3,lam*8,lam*8,lam*8]);c=np.linalg.solve(S,A.T@(w*l));e=l-A@c;w=1/np.maximum(1,np.abs(e)/.05)
    Q=np.load(W+f'g0/{n}_p.npz')['Q'].astype('f8');R=np.linalg.norm(Q,axis=-1);D=Q/R[...,None];g=c[0]+c[1]*(np.log(R)-m)+D@c[2:];g=np.clip(g,*( [l.min()-.35,l.max()+.35]));Q2=Q*np.exp(g)[...,None];np.savez_compressed(W+f'g/{n}_p.npz',Q=Q2.astype('f4'))
    print(n,'wsp',c.round(2),'reszty',e.round(2))
for a,b in PARY:
    q,t,s=para(a,b);X,ra,rb,da,db=tri(a,b,t);dop(a,da,ra,X[:,0]);dop(b,db@rot('y',q*np.pi/2),rb,X[:,1]);json.dump(dict(q=q,t=t.tolist(),s=1.0),open(W+f'g/{a}_{b}.json','w'))
