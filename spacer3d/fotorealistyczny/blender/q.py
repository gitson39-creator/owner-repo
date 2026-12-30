import sys;sys.path.insert(0,'/tmp/claude-0/s/020109963714/scratchpad/sp2')
from common import *
bpy.ops.wm.open_mainfile(filepath=R+'uv2.blend');me=bpy.data.objects['LM'].data;n=len(me.polygons);c=np.empty(n*3,np.float32);me.polygons.foreach_get('center',c);c=c.reshape(-1,3);no=np.empty(n*3,np.float32);me.polygons.foreach_get('normal',no);no=no.reshape(-1,3);mid=np.empty(n,np.int32);me.attributes['mid'].data.foreach_get('value',mid);fid=np.empty(n,np.int32);me.attributes['fid'].data.foreach_get('value',fid);A=np.empty(n,np.float32);me.polygons.foreach_get('area',A)
uv=np.empty(n*6,np.float32);me.uv_layers['lm'].uv.foreach_get('vector',uv);uv=uv.reshape(n,3,2)
np.savez(R+'q.npz',c=c,no=no,mid=mid,fid=fid,A=A,uv=uv)
co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);vi=np.empty(n*3,np.int32);me.loops.foreach_get('vertex_index',vi);np.savez(R+'q2.npz',t=co.reshape(-1,3)[vi].reshape(n,3,3))
