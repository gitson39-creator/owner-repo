import sys;sys.path.insert(0,'/tmp/claude-0/s/020109963714/scratchpad/sp2')
from common import *
bpy.ops.wm.open_mainfile(filepath=R+'uv2.blend');me=bpy.data.objects['LM'].data;n=len(me.polygons)
def g(k,t=np.int32):
  b=np.empty(n,t);me.attributes[k].data.foreach_get('value',b);return b
uv=np.empty(n*6,np.float32);me.uv_layers['lm'].uv.foreach_get('vector',uv);np.savez(R+'uv.npz',mid=g('mid'),fid=g('fid'),uv=uv.reshape(n,6))
