import sys,time;sys.path.insert(0,'/tmp/claude-0/s/020109963714/scratchpad/sp2')
from common import *
a=sys.argv[sys.argv.index('--')+1:];TG=a[4] if len(a)>4 else '';st,RES,spp,vspp=a[0],int(a[1]),int(a[2]),int(a[3])   # st: F urządzone, B stan deweloperski
bpy.ops.wm.open_mainfile(filepath=R+'uv2.blend');s=bpy.context.scene;t0=time.time();rng=np.random.default_rng(3)
L=bpy.data.objects['LM']
def split_stage(o):
  me=o.data;n=len(me.polygons);g=np.empty(n,np.int32);me.attributes['stg'].data.foreach_get('value',g);keep={'F':g!=2,'B':g!=1}[st];return keep
# rozsunięcie ścianek leżących w jednej płaszczyźnie (te same wartości dostaje strona)
import bmesh
me=L.data;z=np.load(R+'off.npz');k_=split_stage(L);bm=bmesh.new();bm.from_mesh(me);bm.faces.ensure_lookup_table();bm.edges.ensure_lookup_table();gid,off=z['gid'],z['off']
bmesh.ops.split_edges(bm,edges=[e for e in bm.edges if len({(gid[f.index] if off[f.index] else -1) for f in e.link_faces})>1]);bm.faces.ensure_lookup_table()
mv={}
for f in bm.faces:
  h=float(off[f.index])*1e-5
  if h:
    for v in f.verts:mv.setdefault(v,f.normal*h)
for v,q in mv.items():v.co+=q
bmesh.ops.delete(bm,geom=[bm.faces[i] for i in np.nonzero(~k_)[0]],context='FACES');bm.to_mesh(me);bm.free()
print('gładkich',sum(p.use_smooth for p in me.polygons),'własne normalne',me.has_custom_normals)
me.shade_flat()
vl=[]
for o in list(bpy.data.objects):
  if o.name.startswith('vl'):
    if o['grp']=={'F':'bare','B':'staged'}[st]: bpy.data.objects.remove(o)
    else:
      m=o.data;n=len(m.vertices);x=m.attributes.new('mid','INT','POINT');x.data.foreach_set('value',np.full(n,o['i'],np.int32));x=m.attributes.new('vid','INT','POINT');x.data.foreach_set('value',np.arange(n,dtype=np.int32));vl.append(o)
bpy.ops.object.select_all(action='DESELECT')
for o in vl:o.select_set(True)
bpy.context.view_layer.objects.active=vl[0];bpy.ops.object.join();VO=bpy.context.object;VO.name='VL';bpy.ops.object.shade_smooth_by_angle(angle=math.radians(50))
VO.data.color_attributes.new('lv','FLOAT_COLOR','POINT');VO.data.color_attributes.active_color_index=0
sun=world(s)
def area(x,y,z,sx,sz,p,col=(1,.80,.58)):
  l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sz;l.energy=p*.55;l.color=(1,.86,.68);o=bpy.data.objects.new('l',l);o.location=V(x,y,z);s.collection.objects.link(o)
def pt(x,y,z,r,p,col=(1,.72,.45)):
  l=bpy.data.lights.new('p','POINT');l.shadow_soft_size=r;l.energy=p*.6;l.color=(1,.78,.55);o=bpy.data.objects.new('p',l);o.location=V(x,y,z);s.collection.objects.link(o)
area(15.2,2.86,8.55,2.2,.25,55);area(19,2.86,6.4,2,.25,45);area(19.4,2.86,8.2,1,.6,45);area(6,2.86,10.5,2.4,1.0,75);area(5.2,2.86,7.65,3.4,.3,60);area(1.2,2.86,8,.8,.6,40);area(6,2.86,13.5,2.4,.8,70)
if st=='F': pt(5.95,2.1,2,.14,22);pt(6.85,2.1,2,.14,22);pt(10.95,1.75,5.45,.15,14);pt(3.3,.95,10.42,.08,5)
img=bpy.data.images.new('lm',RES,RES,float_buffer=True);img.colorspace_settings.name='Non-Color'
for m in L.data.materials:
  n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=img;m.node_tree.nodes.active=n;n.select=True
L.data.uv_layers.active=L.data.uv_layers['lm']
def bake(o,target,filt):
  bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
  bpy.ops.object.bake(type='DIFFUSE',pass_filter=filt,target=target,margin=0,use_clear=True)
out={}
for nm,filt,su in (('ind',{'INDIRECT'},True),('dir',{'DIRECT'},False)):
  sun.hide_render=not su;cyc(s,spp);bake(L,'IMAGE_TEXTURES',filt);x=np.empty(RES*RES*4,np.float32);img.pixels.foreach_get(x);np.save(R+f'b_{st}{TG}_{nm}.npy',x.reshape(RES,RES,4)[::-1].astype(np.float16));print(nm,'LM',time.time()-t0,flush=True)
  cyc(s,vspp);bake(VO,'VERTEX_COLORS',filt);n=len(VO.data.vertices);x=np.empty(n*4,np.float32);VO.data.color_attributes['lv'].data.foreach_get('color',x);out[nm]=x.reshape(-1,4)[:,:3].copy();print(nm,'VL',time.time()-t0,flush=True)
g=lambda k:(lambda b:(VO.data.attributes[k].data.foreach_get('value',b),b)[1])(np.empty(n,np.int32))
np.savez(R+f'v_{st}{TG}.npz',mid=g('mid'),vid=g('vid'),lv=(out['ind']+out['dir']).astype(np.float32))
