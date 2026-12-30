import sys,time;sys.path.insert(0,'/tmp/claude-0/s/020109963714/scratchpad/sp2')
from common import *
RES=4096
bpy.ops.wm.open_mainfile(filepath=R+'uv.blend');L=bpy.data.objects['LM'];me=L.data;n=len(me.polygons)
uv=np.empty(n*6,np.float32);l=me.uv_layers['lm'];l.uv.foreach_get('vector',uv);uv=uv.reshape(n,3,2)
# wyspy: trójkąty wspólne przez rogi o tym samym uv
k=np.round(uv.reshape(-1,2)*200000).astype(np.int64);_,inv=np.unique(k,axis=0,return_inverse=True);inv=inv.reshape(n,3);lab=np.arange(inv.max()+1)
while True:
  m=np.minimum(np.minimum(lab[inv[:,0]],lab[inv[:,1]]),lab[inv[:,2]]);q=lab.copy()
  for c in range(3):np.minimum.at(q,inv[:,c],m)
  q=q[q]
  if (q==lab).all():break
  lab=q
isl=np.unique(lab[inv[:,0]],return_inverse=True)[1];ni=isl.max()+1
T=sum(np.maximum(np.load(R+f'b_{s}_{p}.npy').astype(np.float32)[...,:3].max(2),0) for s in 'FB' for p in('ind','dir'));N=1024
# próbki w trójkątach
rng=np.random.default_rng(0);mx=np.zeros(ni);S=24
for _ in range(S):
  b=rng.dirichlet((1,1,1),n);p=(uv*b[:,:,None]).sum(1);v=T[np.clip(((1-p[:,1])*N).astype(int),0,N-1),np.clip((p[:,0]*N).astype(int),0,N-1)];np.add.at(mx,isl,v/S)
cnt=np.bincount(isl,minlength=ni);mean=mx/cnt
A=np.empty(n,np.float32);me.polygons.foreach_get('area',A);ia=np.bincount(isl,weights=A,minlength=ni)
uvA=np.bincount(isl,weights=np.abs(np.cross(uv[:,1]-uv[:,0],uv[:,2]-uv[:,0]))/2*N*N,minlength=ni)
dark=(mean<.006)&(uvA>6);print('wysp',ni,'ciemnych',dark.sum(),'pow. ciemna',ia[dark].sum(),'z',ia.sum())
D=dark[isl];a=me.attributes.new('dark','INT','FACE');a.data.foreach_set('value',D.astype(np.int32))
sel=np.repeat(~D,3)
bpy.context.view_layer.objects.active=L;L.select_set(True)
me.polygons.foreach_set('select',~D);bpy.context.scene.tool_settings.use_uv_select_sync=False
v=np.zeros(len(me.vertices),bool);vi=np.empty(n*3,np.int32);me.loops.foreach_get('vertex_index',vi);v[vi[sel]]=True;me.vertices.foreach_set('select',v)
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_mode(type='FACE');bpy.ops.object.mode_set(mode='OBJECT');me.polygons.foreach_set('select',~D);bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(rotate=True,rotate_method='AXIS_ALIGNED',scale=True,margin_method='FRACTION',margin=4.0/RES,shape_method='CONVEX')
bpy.ops.object.mode_set(mode='OBJECT');x=np.empty(n*6,np.float32);l=me.uv_layers['lm'];l.uv.foreach_get('vector',x);x=x.reshape(n,3,2)
# górny lewy róg: komórka 8 px dla ciemnych; reszta ściśnięta o 8 px
x=x*(1-10/RES);x[...,0]+=9/RES;x[D]=np.array([4/RES,1-4/RES]);l.uv.foreach_set('vector',x.ravel())
ar=(np.abs(np.cross(x[:,1]-x[:,0],x[:,2]-x[:,0]))/2);w=np.empty(n,np.float32);me.attributes['wt'].data.foreach_get('value',w);print('zapełnienie',ar.sum(),'cm/teksel',100/np.sqrt(ar.sum()*RES*RES/(A*w)[~D].sum()),x.min(),x.max())
bpy.ops.wm.save_as_mainfile(filepath=R+'uv2.blend')
