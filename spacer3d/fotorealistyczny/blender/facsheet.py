import sys;sys.path.insert(0,'/tmp/claude-0/s/020109963714/scratchpad/sp2')
from common import *
import glob
o=[]
for f in sorted(glob.glob(R+'fac/*.exr')):
  im=bpy.data.images.load(f);w,h=im.size;x=np.empty(w*h*4,np.float32);im.pixels.foreach_get(x);np.save(f[:-3]+'npy',x.reshape(h,w,4)[::-1,:,:3].astype(np.float16))
