# impostory drzew: każde drzewo z 8x8 kierunków półsfery (rozkład hemi-oktaedryczny), światło jak w spacerze
import sys;sys.path.insert(0,'/tmp/claude-0/s/020109963714/scratchpad/sp2')
from common import *
a=sys.argv[sys.argv.index('--')+1:];kind,PX,spp=a[0],int(a[1]),int(a[2]);views=[int(x) for x in a[3].split(',')] if len(a)>3 else range(64)
G=8
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def load(k):
  f=R+f'ph/{k}/{k}.blend'
  with bpy.data.libraries.load(f) as (src,dst): dst.objects=src.objects
  obs=[o for o in dst.objects if o and o.type=='MESH']
  return obs
SPEC={ # nazwa: [(model, filtr obiektów, skala, obrót, przesunięcie)], odcień
 'lipa':[('jacaranda_tree',None,1,0,(0,0)),('jacaranda_tree',None,.92,2.2,(.4,.3))],
 'dab':[('island_tree_01',None,1,0,(0,0)),('island_tree_01',None,.95,1.9,(.2,0)),('island_tree_01',None,.9,4.1,(0,.2))],
 'klon':[('tree_small_02',None,1,0,(0,0)),('tree_small_02',None,1.05,2.4,(0,0)),('tree_small_02',None,.9,4.3,(.2,0))],
 'wiaz':[('island_tree_02',None,1,0,(0,0)),('island_tree_02',None,.95,2.6,(0,.1)),('island_tree_02',None,1,4.4,(0,0))]}

def build(k):
  # jedno drzewo = połączone obroty tego samego skanu (gęstsza korona), wysokość 1
  parts=[]
  for m,_,sc,rot,off in SPEC[k]:
    obs=load(m);n=m+'_LOD1';o=[x for x in obs if x.name.split('.')[0]==n][0];s.collection.objects.link(o)
    for x in obs:
      if x is not o:bpy.data.objects.remove(x)
    if parts:
      import bmesh;tm=[i for i,mm in enumerate(o.data.materials) if mm.name.split('.')[0] in('jacaranda_tree_trunk','island_tree_01','tree_small_02_trunk')];bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index in tm],context='FACES');bm.to_mesh(o.data);bm.free()
    o.location=(off[0],off[1],0);o.rotation_euler=(0,0,rot);o.scale=(sc,sc,sc*(1 if not parts else .97));parts.append(o)
  bpy.context.view_layer.update()
  for o in parts:o.select_set(True)
  bpy.context.view_layer.objects.active=parts[0]
  if len(parts)>1:bpy.ops.object.join()
  o=bpy.context.view_layer.objects.active;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
  n=len(o.data.vertices);c=np.empty(n*3,np.float32);o.data.vertices.foreach_get('co',c);c=c.reshape(-1,3);h=np.percentile(c[:,2],99.95);c[:,:2]-=np.median(c[c[:,2]<h*.06][:,:2],0) if (c[:,2]<h*.06).any() else 0
  c/=h;ct=np.array([0,0,.52]);r=np.percentile(np.linalg.norm(c-ct,axis=1),99.98);o.data.vertices.foreach_set('co',c.ravel());o.data.update();o.name=k;o['r']=float(r);print('DRZEWO',k,'r',r,'szer',np.ptp(c[:,0]),np.ptp(c[:,1]),len(o.data.polygons),flush=True)
  for m in o.data.materials:
    m.use_backface_culling=False
  return o
def viewdir(i,j):
  # półsfera -> kwadrat (hemi-oktaedr): u,v w -1..1
  u=(i+.5)/G*2-1 if False else i/(G-1)*2-1;v=j/(G-1)*2-1;p,q=(u+v)/2,(u-v)/2;y=1-abs(p)-abs(q);d=np.array([p,max(y,0.0),q]);return d/np.linalg.norm(d)   # układ strony: x,y w górę,z
if __name__=='__main__':
  import time
  o=build(kind);r=o['r'];world(s)
  bpy.data.libraries.write(R+f'tr/{kind}.blend',{o})
  cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=2*r;cam.clip_end=100;co=bpy.data.objects.new('c',cam);s.collection.objects.link(co);s.camera=co
  s.render.resolution_x=s.render.resolution_y=PX;s.render.film_transparent=True;cyc(s,spp,True);s.cycles.max_bounces=5;s.cycles.diffuse_bounces=3;s.cycles.transmission_bounces=4;s.cycles.transparent_max_bounces=24;s.render.use_persistent_data=True;s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL'
  # odbicie od trawy pod drzewem
  g=bpy.data.meshes.new('g');g.from_pydata([(-6,-6,0),(6,-6,0),(6,6,0),(-6,6,0)],[],[(0,1,2,3)]);gm=bpy.data.materials.new('g');gm.use_nodes=True;gm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.07,.10,.035,1);g.materials.append(gm);go=bpy.data.objects.new('g',g);s.collection.objects.link(go);go.visible_camera=False;go.visible_shadow=False
  st=s.render.image_settings;st.file_format='OPEN_EXR';st.color_mode='RGBA';st.color_depth='16'
  for n in views:
    i,j=n%G,n//G;d=viewdir(i,j);D=V(*d);up=mu.Vector((0,0,1)) if abs(d[1])<.999 else mu.Vector((0,1,0))
    z=D;x=up.cross(z).normalized();y=z.cross(x);c=mu.Vector((0,0,.52));co.matrix_world=mu.Matrix((( x.x,y.x,z.x,c.x+z.x*20),(x.y,y.y,z.y,c.y+z.y*20),(x.z,y.z,z.z,c.z+z.z*20),(0,0,0,1)))
    s.render.filepath=R+f'tr/{kind}_{n:02d}.exr';t0=time.time();bpy.ops.render.render(write_still=True);print('WIDOK',n,round(time.time()-t0,1),flush=True)
