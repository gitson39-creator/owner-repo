mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1
mx.inputs[7].default_value=(.84,1.0,1.42,1)
nt.links.new(sky.outputs[0],mx.inputs[6]);nt.links.new(mx.outputs[2],nt.nodes['Background'].inputs[0])
s.view_settings.look='AgX - Medium High Contrast'
def area(x,y,z,sx,sz,p,col=(1,.86,.7)):
  l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sz;l.energy=p;l.color=col;o=bpy.data.objects.new('l',l);o.location=V(x,y,z);s.collection.objects.link(o);o.visible_camera=False;o.visible_glossy=False
area(15.4,2.6,8.55,2.6,.3,60);area(19,2.6,6.4,2,.3,40);area(6,2.6,10.5,2.5,1.2,60,(1,.97,.92));area(5,2.6,7.6,3,.4,45)
# ścianki leżące w jednej płaszczyźnie (złącza ram, gniazdka) dają w Cycles czarne plamy: każdą płaską wyspę odsuwamy o ułamek milimetra
import numpy as np
np.random.seed(1);cnt=0
for o in bpy.data.objects:
  if o.type!='MESH' or o.name.startswith(('m180','m181')): continue
  me=o.data;nv=len(me.vertices)
  if nv>60000 or nv==0: continue
  E_=np.empty(len(me.edges)*2,np.int32);me.edges.foreach_get('vertices',E_);E_=E_.reshape(-1,2);lab=np.arange(nv)
  while True:
    l=lab.copy();np.minimum.at(l,E_[:,0],lab[E_[:,1]]);np.minimum.at(l,E_[:,1],lab[E_[:,0]]);l=l[l]
    if (l==lab).all(): break
    lab=l
  P=np.empty(len(me.polygons)*3,np.float32);me.polygons.foreach_get('normal',P);P=P.reshape(-1,3)
  fv=np.empty(len(me.polygons),np.int32);me.polygons.foreach_get('loop_start',fv);lv=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',lv);pl=lab[lv[fv]]
  S_=np.zeros((nv,3));C=np.zeros(nv);np.add.at(S_,pl,P);np.add.at(C,pl,1)
  flat=(C>0)&(np.linalg.norm(S_,axis=1)>.9995*np.maximum(C,1));nrm=S_/np.maximum(np.linalg.norm(S_,axis=1,keepdims=True),1e-9)
  off=nrm*(np.random.rand(nv,1)*.0008+.0001)*flat[:,None]
  co_=np.empty(nv*3,np.float32);me.vertices.foreach_get('co',co_);co_=co_.reshape(-1,3)+off[lab].astype(np.float32);me.vertices.foreach_set('co',co_.ravel());me.update();cnt+=int(flat.sum())
print('PLASKIE',cnt)
# gniazdka: uszkodzone normalne z eksportu; siatka odbudowana z samych punktów, materiał prosty
for o in [o for o in bpy.data.objects if o.name.startswith('m016')]:
  me=o.data;n=bpy.data.meshes.new('g');n.from_pydata([v.co[:] for v in me.vertices],[],[p.vertices[:] for p in me.polygons]);n.update()
  bm=__import__('bmesh').new();bm.from_mesh(n);__import__('bmesh').ops.remove_doubles(bm,verts=bm.verts,dist=.0015);__import__('bmesh').ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(n)
  m=bpy.data.materials.new('gniazdko');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.86,.86,.84,1);n.materials.append(m);o.data=n
  print('GNIAZDKA',len(n.vertices),len(n.polygons),sorted({round(p.area,5) for p in n.polygons})[:6])
