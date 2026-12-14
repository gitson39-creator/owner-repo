import os,sys,numpy as np,importlib.util,types
from PIL import Image,ImageFilter
S='/tmp/claude-0/-home-user-owner-repo/3c88b56e-3afe-5f26-aa10-b67078d5c087/scratchpad/kr/'
src=open(S+'common/finish_king.py').read().split('if not AO:')[0]
exec(open('/home/user/owner-repo/narzedzia/king_metrics.py').read().split('fs = sorted')[0])
sys.argv=['x',S+'k12']
g={}; exec(src,g)
fr=list(range(15,2170,36))
import json
for cfg in json.loads(os.environ['CFGS']):
    for k,v in cfg.items(): g[k]=v
    os.environ['SAT']=str(cfg.get('SAT_',1.3)); os.environ['CON']=str(cfg.get('CON_',1.06)); os.environ['GEXP']=str(cfg.get('GEXP_',1.18))
    R=[]
    for f in fr:
        im=g['frame'](f).resize((1080,1920),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=cfg.get('UR',1.2),percent=cfg.get('UP',60),threshold=2))
        im=g['grade'](im); im.save('/tmp/claude-0/-home-user-owner-repo/3c88b56e-3afe-5f26-aa10-b67078d5c087/scratchpad/kr/k12/qa/_t.png'); R.append(m('/tmp/claude-0/-home-user-owner-repo/3c88b56e-3afe-5f26-aa10-b67078d5c087/scratchpad/kr/k12/qa/_t.png'))
    print(cfg, ' '.join(f'{k}={np.median([r[k] for r in R]):.3f}' for k in R[0]),flush=True)
