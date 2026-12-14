import numpy as np
def tone(a, ps, hs):
    L = (0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2])[..., None]
    w = np.clip((0.45-L)/0.45, 0, 1)*ps; a = a*(1-w) + L*np.array([1.05, 0.55, 1.45])*w
    w = np.clip((L-0.40)/0.45, 0, 1)*hs; a = a*(1-w) + np.clip(L*np.array([1.22, 0.98, 0.5]), 0, 1)*w
    return np.clip(a, 0, 1)
