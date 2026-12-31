from pano import *
from pary import odwr
def tr(a,b):
    j=W+f'g/{a}_{b}.json'
    if os.path.exists(j):d=json.load(open(j));return (b,d['q'],np.array(d['t']),1.)
    d=json.load(open(W+f'g/{b}_{a}.json'));q,t,s=odwr(d['q'],np.array(d['t']),1.);return (b,q,t,s)
if __name__=='__main__':
    for a,b in [x.split('+') for x in sys.argv[1:]]:
        f=W+f'p/{a}_{b}.exr'
        if os.path.exists(f):os.remove(f)
        V,st=zloz(a,a,[tr(a,b)]);cv2.imwrite(W+f'p/{a}_0.jpg',cv2.resize(V,(2048,1024),interpolation=cv2.INTER_AREA))
