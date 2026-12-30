# makieta mieszkania ze śledzeniem promieni: -- stan(flat|roof) klatki "0,18" z ilu, szer, próbki, folder
import bpy,sys,math,time,json,os,mathutils as mu,numpy as np
D='/tmp/claude-0/s/020109963714/scratchpad/sp2/';a=sys.argv[sys.argv.index('--')+1:];ST,FR,NF,W,SPP,OUT=a[0],a[1],int(a[2]),int(a[3]),int(a[4]),a[5]
KIND='gole' if ST.endswith('_b') else 'dom';NAME=ST;ST=ST.split('_')[0];sys.path.insert(0,D);import common
bpy.ops.wm.open_mainfile(filepath=D+f'ovr/{KIND}.blend');s=bpy.context.scene
V=lambda x,y,z:mu.Vector((x,-z,y));CUT=2.7
import bmesh
WALL=set()
for o in list(bpy.data.objects):
  if o.type!='MESH':bpy.data.objects.remove(o);continue
  if ST=='flat' and KIND=='gole' and o.name in('s_m34','s_m35'):bpy.data.objects.remove(o);continue   # klimatyzator i kanały wiszące pod odciętym sufitem
  o.data=o.data.copy() if o.data.users>1 else o.data
  c=[o.matrix_world@mu.Vector(v) for v in o.bound_box];lo=min(q.z for q in c);hi=max(q.z for q in c)
  if ST=='flat' and lo>2.95:bpy.data.objects.remove(o);continue
  cuts=[]
  if ST=='flat' and lo<CUT-.3 and hi>CUT:WALL.add(o.data.materials[0].name.split('.')[0])
  if lo<-.36:cuts.append((-.35,False))
  if ST=='flat' and hi>CUT:cuts.append((CUT,True))
  if cuts:
    bm=bmesh.new();bm.from_mesh(o.data);bm.transform(o.matrix_world)
    for z,up in cuts:bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,z),plane_no=(0,0,1 if up else -1),clear_outer=True)
    bm.to_mesh(o.data);bm.free();o.parent=None;o.matrix_world=mu.Matrix()
# wszystko poza naszym mieszkaniem (klatka schodowa, sąsiad) znika
for o in list(bpy.data.objects):
  bm=bmesh.new();bm.from_mesh(o.data);MW=o.matrix_world;out=[p for p in bm.faces if any((lambda c:c.x>23.6 or -c.y>17.2)(MW@v.co) for v in p.verts)]
  if out:print('USUWAM',o.name,len(out),flush=True);bmesh.ops.delete(bm,geom=out,context='FACES');bm.to_mesh(o.data)
  bm.free()
NG=0;NUV=0
def opp(a,b,e):   # sąsiad po drugiej stronie krawędzi, a nie trójkąt nachodzący na ten sam
  p=e.verts[0].co;d=(e.verts[1].co-p).cross(a.normal);return (a.calc_center_median()-p).dot(d)*(b.calc_center_median()-p).dot(d)<0
# płaskie bryły ścian: cieniowanie z samej geometrii
for o in list(bpy.data.objects):
  if o.type!='MESH' or not len(o.data.polygons):continue
  k=o.data.materials[0].name.split('.')[0];n=len(o.data.polygons);A=np.empty(n,np.float32);o.data.polygons.foreach_get('area',A)
  if (k in WALL or A.mean()>.12) and o.name.startswith('s_'):
    with bpy.context.temp_override(object=o,active_object=o,selected_objects=[o]):bpy.ops.mesh.customdata_custom_splitnormals_clear()
    o.data.shade_flat();NG+=1
    # ścianki w jednej płaszczyźnie: każda grupa odsunięta o inny ułamek milimetra
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bm.faces.ensure_lookup_table();gr={};g=0
    for p in bm.faces:
      if p.index in gr:continue
      g+=1;gr[p.index]=g;S=[p]
      while S:
        a_=S.pop()
        for e in a_.edges:
          for q in e.link_faces:
            if q.index not in gr and q.normal.dot(a_.normal)>.9999 and opp(a_,q,e):gr[q.index]=g;S.append(q)
    bmesh.ops.split_edges(bm,edges=[e for e in bm.edges if len({gr[q.index] for q in e.link_faces})>1]);bm.faces.ensure_lookup_table();mv={};rot=o.matrix_world.to_3x3()
    for p in bm.faces:
      h=(((gr[p.index]*7+NG*3)%11)+1)*1.5e-4
      for v in p.verts:mv[v]=p.normal*h
      u=bm.loops.layers.uv.active
      if u:
        q=[l[u].uv.copy() for l in p.loops];ua=abs((q[1]-q[0]).cross(q[2]-q[0]));
        if ua<1e-4*max(p.calc_area(),1e-6):
          NUV+=1;n_=p.normal;ax=max(range(3),key=lambda i:abs(n_[i]))
          for l in p.loops:c_=l.vert.co;l[u].uv=(c_[1] if ax==0 else c_[0],c_[1] if ax==2 else c_[2])
    for v,q in mv.items():v.co+=q
    bm.to_mesh(o.data);bm.free();o.data.shade_flat()
info={x[0]:x for x in json.load(open(D+f'ovr/info_{KIND}.json'))}
def new(m):nt=m.node_tree;nt.nodes.clear();return nt,nt.nodes.new('ShaderNodeOutputMaterial')
for m in bpy.data.materials:
  k=m.name.split('.')[0]
  if k not in info:continue
  i=info[k];m.use_nodes=True;nt=m.node_tree
  if i[2]=='MeshPhysicalMaterial' and i[6]<.3:
    nt,o=new(m);t=nt.nodes.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(.93,.96,.955,1);g=nt.nodes.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.02;f=nt.nodes.new('ShaderNodeLayerWeight');f.inputs[0].default_value=.5;q=nt.nodes.new('ShaderNodeMath');q.operation='POWER';q.inputs[1].default_value=5;nt.links.new(f.outputs['Facing'],q.inputs[0]);r=nt.nodes.new('ShaderNodeMath');r.operation='MULTIPLY_ADD';r.inputs[1].default_value=.6;r.inputs[2].default_value=.03;nt.links.new(q.outputs[0],r.inputs[0]);x=nt.nodes.new('ShaderNodeMixShader');nt.links.new(r.outputs[0],x.inputs[0]);nt.links.new(t.outputs[0],x.inputs[1]);nt.links.new(g.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],o.inputs[0]);continue
  if i[2]=='MeshBasicMaterial':nt,o=new(m);e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(1,.86,.66,1);e.inputs[1].default_value=3;nt.links.new(e.outputs[0],o.inputs[0]);continue
  p=next((n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'),None)
  if not p:continue
  # przecięte ściany: widok do wnętrza ściany = równy, jasny przekrój
  if ST=='flat' and k in WALL and not i[7] and not i[1]:
    o=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL');g=nt.nodes.new('ShaderNodeNewGeometry');lp=nt.nodes.new('ShaderNodeLightPath');mm=nt.nodes.new('ShaderNodeMath');mm.operation='MULTIPLY';nt.links.new(g.outputs['Backfacing'],mm.inputs[0]);nt.links.new(lp.outputs['Is Camera Ray'],mm.inputs[1]);e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.035,.035,.038,1);x=nt.nodes.new('ShaderNodeMixShader');nt.links.new(mm.outputs[0],x.inputs[0]);nt.links.new(p.outputs[0],x.inputs[1]);nt.links.new(e.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],o.inputs[0])
  if 'leaf' in i[1] or i[1].startswith('taras-'):
    o=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL');bc=p.inputs['Base Color'];src=bc.links[0].from_socket if bc.links else None;h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Value'].default_value=2.1;h.inputs['Saturation'].default_value=.95
    if src:nt.links.new(src,h.inputs['Color']);nt.links.new(h.outputs[0],bc)
    tl=nt.nodes.new('ShaderNodeBsdfTranslucent');nt.links.new(h.outputs[0],tl.inputs[0]);tp=nt.nodes.new('ShaderNodeBsdfTransparent');al=p.inputs['Alpha'];m2=nt.nodes.new('ShaderNodeMixShader')
    if al.links:nt.links.new(al.links[0].from_socket,m2.inputs[0])
    else:m2.inputs[0].default_value=1
    nt.links.new(tp.outputs[0],m2.inputs[1]);nt.links.new(tl.outputs[0],m2.inputs[2]);x=nt.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=.38;nt.links.new(p.outputs[0],x.inputs[1]);nt.links.new(m2.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],o.inputs[0])
# światło: to samo niebo i słońce co w spacerze; w kadrze jasne tło
sun=common.world(s);sun.data.energy=5.2;sun.data.angle=math.radians(1.6);sun.rotation_euler=mu.Euler((math.radians(37),0,math.radians(float(os.environ.get('SAZ','35')))))
nt=s.world.node_tree;bg=nt.nodes['Background'];bg.inputs[1].default_value=.75
lp=nt.nodes.new('ShaderNodeLightPath');b2=nt.nodes.new('ShaderNodeBackground');b2.inputs[0].default_value=(.80,.79,.77,1);b2.inputs[1].default_value=1;x=nt.nodes.new('ShaderNodeMixShader');nt.links.new(lp.outputs['Is Camera Ray'],x.inputs[0]);nt.links.new(bg.outputs[0],x.inputs[1]);nt.links.new(b2.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],nt.nodes['World Output'].inputs[0])
# płyta stropu pod mieszkaniem i podłoże
def box(x0,x1,y0,y1,z0,z1,m):
  me=bpy.data.meshes.new('b');v=[V(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)];me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);me.materials.append(m);o=bpy.data.objects.new('b',me);s.collection.objects.link(o)
  bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();return o
def pl(c,r):m=bpy.data.materials.new('p');m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;return m
wal=pl((.72,.71,.68),.8)
box(-.35,23.1,-.6,-.12,-.35,9.45,wal);box(-.35,9.0,-.6,-.121,9.4,16.85,wal)
print('ŚCIANY bez uv',NUV)
gm=pl((.64,.612,.57),.9);h=400;me=bpy.data.meshes.new('g');me.from_pydata([(-h,-h,-.6),(h,-h,-.6),(h,h,-.6),(-h,h,-.6)],[],[(0,1,2,3)]);me.materials.append(gm);go=bpy.data.objects.new('g',me);s.collection.objects.link(go);
cyc=common.cyc;cyc(s,SPP,True);s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.04;s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL';s.cycles.max_bounces=7;s.cycles.diffuse_bounces=4;s.cycles.transparent_max_bounces=24;s.render.use_persistent_data=True
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=float(os.environ.get('EXP','0'))
s.render.resolution_x=W;s.render.resolution_y=round(W*25/32);s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
cam=bpy.data.cameras.new('c');cam.angle=math.radians(20.9);cam.clip_end=900;co=bpy.data.objects.new('c',cam);s.collection.objects.link(co);s.camera=co
if os.environ.get('WYC'):b=[float(q) for q in os.environ['WYC'].split(',')];r=s.render;r.use_border=True;r.use_crop_to_border=False;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=b
MID='m' if os.environ.get('MID') else '';os.makedirs(OUT,exist_ok=True);T=V(11.4,.8 if ST=='flat' else 1.5,8.2);EL=math.radians(float(os.environ.get('EL','50')));DIST=float(os.environ.get('DIST','94'))
for f in (sorted(range(NF),key=lambda f:(f%4!=0,f%2!=0,f)) if FR=='all' else map(int,FR.split(','))):
  fn=f'{OUT}/{NAME}_{MID}{f:03d}.png'
  if os.path.exists(fn):continue
  A=2*math.pi*(f+(.5 if MID else 0))/NF;d=V(math.sin(A)*math.cos(EL),math.sin(EL),-math.cos(A)*math.cos(EL));co.location=T+d*DIST;co.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
  t=time.time();s.render.filepath=fn;bpy.ops.render.render(write_still=True);print('KADR',ST,f,round(time.time()-t,1),flush=True)
