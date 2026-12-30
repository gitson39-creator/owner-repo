# gęste próbki na ściankach: do szukania najbliższego oświetlonego miejsca
import numpy as np
from scipy.spatial import cKDTree
def samples(t,uv,A,mask,step=.12):
  idx=np.nonzero(mask)[0];k=np.clip(np.ceil(A[idx]/step**2).astype(int),3,400);f=np.repeat(idx,k);r=np.random.default_rng(1).random((len(f),2));fl=r.sum(1)>1;r[fl]=1-r[fl]
  w=np.stack([1-r.sum(1),r[:,0],r[:,1]],1);w=w*.96+.04/3
  return f,np.einsum('ij,ijk->ik',w,t[f]),np.einsum('ij,ijk->ik',w,uv[f])
