# glebia i kat aparatu dla kazdego zdjecia (MoGe, licencja MIT)
import sys,os,time
W='/tmp/claude-0/s/020109963714/scratchpad/willa/'
sys.path[:0]=[W+'shim',W+'src/m/MoGe-main']
import torch,numpy as np,cv2
from moge.model.v1 import MoGeModel
torch.set_num_threads(4)
L=[l.split()[0] for l in open(W+'kod/lista.txt')]
def plik(n):
    if n[0]=='b':return W+f'duze/{L[int(n[1:])-1]}.jpg'
    if n[0]=='w':return W+f'wo/{int(n[1:]):02d}.jpg'
    return W+f'o/{int(n[1:]):02d}.jpg'
if __name__=='__main__':
    os.makedirs(W+'g',exist_ok=True)
    m=MoGeModel.from_pretrained(W+'mod/moge/model.pt').eval()
    for n in sys.argv[1:]:
        f=W+f'g/{n}.npz'
        if os.path.exists(f):continue
        t=time.time();im=cv2.cvtColor(cv2.imread(plik(n)),cv2.COLOR_BGR2RGB);h,w=im.shape[:2];s=1024/max(h,w)
        im=cv2.resize(im,(round(w*s),round(h*s)),interpolation=cv2.INTER_AREA)
        with torch.inference_mode(),torch.autocast('cpu',torch.bfloat16):
            o=m.infer(torch.from_numpy(im).permute(2,0,1).float()/255,resolution_level=9,use_fp16=False)
        K=o['intrinsics'].float().numpy();P=o['points'].float().numpy()
        np.savez_compressed(f,p=P.astype('f4'),m=o['mask'].numpy(),K=K)
        fx=float(K[0,0]);fy=float(K[1,1]);print(n,(w,h),'hfov %.1f vfov %.1f'%(2*np.degrees(np.arctan(.5/fx)),2*np.degrees(np.arctan(.5/fy))),'glebia %.2f-%.2f'%tuple(np.nanpercentile(P[...,2][o['mask'].numpy()],[2,98])),'%.0fs'%(time.time()-t),flush=True)
