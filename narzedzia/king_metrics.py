import sys, glob, numpy as np
from PIL import Image
def m(f, W=270):
    im = Image.open(f).convert('RGB'); w, h = im.size
    im = im.resize((W, int(h * W / w)), Image.BILINEAR)
    a = np.asarray(im).astype(np.float32) / 255
    H = a.shape[0]; a = a[int(H*0.05):int(H*0.62)]  # omit caption band & top
    mx = a.max(-1); mn = a.min(-1); sat = (mx - mn) / (mx + 1e-6)
    L = 0.2126*a[...,0] + 0.7152*a[...,1] + 0.0722*a[...,2]
    gx = np.abs(np.diff(L, axis=1))[:-1]; gy = np.abs(np.diff(L, axis=0))[:, :-1]; g = gx + gy
    # hue
    r, gg, b = a[...,0], a[...,1], a[...,2]; d = mx - mn + 1e-6
    hue = np.where(mx == r, ((gg - b) / d) % 6, np.where(mx == gg, (b - r) / d + 2, (r - gg) / d + 4)) * 60
    col = sat > 0.3
    bins = {'red': ((hue < 20) | (hue >= 340)), 'orange_gold': (hue >= 20) & (hue < 60), 'green': (hue >= 60) & (hue < 170), 'blue': (hue >= 170) & (hue < 250), 'purple': (hue >= 250) & (hue < 340)}
    hs = {k: float((v & col).mean()) for k, v in bins.items()}
    dark = float((L < 0.12).mean())
    return dict(sat=float(np.median(sat)), lum=float(np.median(L)), grad=float(g.mean()), edge=float((g > 0.12).mean()), dark=dark, **hs)
fs = sorted(sum([glob.glob(p) for p in sys.argv[1:]], []))
R = [m(f) for f in fs]
keys = R[0].keys()
print(len(fs), ' '.join(f'{k}={np.median([r[k] for r in R]):.3f}' for k in keys))
