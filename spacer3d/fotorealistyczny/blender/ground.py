# teren i dachy z góry, z cieniami drzew, domów i aut
import sys,time;sys.path.insert(0,'/tmp/claude-0/s/020109963714/scratchpad/sp2')
from common import *
a=sys.argv[sys.argv.index('--')+1:];which,PX,spp=a[0],int(a[1]),int(a[2]);cx,cz,S={'near':(11,8,160),'mid':(60,0,800),'far':(-200,0,5000)}[which]
if len(a)>3:sub=[float(x) for x in a[3].split(',')]   # wycinek próbny: cx,cz,rozmiar
else:sub=(cx,cz,S)
L=json.load(open(R+'layout.json'));Y0=-25.6;rng=np.random.default_rng(5)
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;world(s)
def img(f,nc=False):
  im=bpy.data.images.load(f)
  if nc:im.colorspace_settings.name='Non-Color'
  return im
class N:
  def __init__(z,n):z.m=bpy.data.materials.new(n);z.m.use_nodes=True;z.t=z.m.node_tree;z.p=z.t.nodes['Principled BSDF'];z.p.inputs['Roughness'].default_value=.95;z.p.inputs['Specular IOR Level'].default_value=.1;z.g=z.t.nodes.new('ShaderNodeNewGeometry')
  def n(z,k,**kw):
    x=z.t.nodes.new(k)
    for q,v in kw.items():setattr(x,q,v)
    return x
  def l(z,a,b):z.t.links.new(a,b)
  def pos(z,sc):
    x=z.n('ShaderNodeVectorMath',operation='SCALE');z.l(z.g.outputs['Position'],x.inputs[0]);x.inputs['Scale'].default_value=sc;return x.outputs[0]
  def tex(z,f,size,mul,vec=None):
    t=z.n('ShaderNodeTexImage');t.image=img(R+f'gt/{f}.jpg');z.l(vec or z.pos(1/size),t.inputs[0]);x=z.n('ShaderNodeVectorMath',operation='MULTIPLY');z.l(t.outputs[0],x.inputs[0]);x.inputs[1].default_value=mul if isinstance(mul,tuple) else (mul,)*3;return x.outputs[0]
  def noise(z,size,lo,hi,det=6):
    t=z.n('ShaderNodeTexNoise');t.inputs['Detail'].default_value=det;t.inputs['Scale'].default_value=1;z.l(z.pos(1/size),t.inputs['Vector']);r=z.n('ShaderNodeMapRange');r.inputs[1].default_value=.35;r.inputs[2].default_value=.65;r.inputs[3].default_value=lo;r.inputs[4].default_value=hi;z.l(t.outputs['Fac'],r.inputs[0]);return r.outputs[0]
  def mix(z,f,a,b):
    x=z.n('ShaderNodeMix',data_type='RGBA');
    if isinstance(f,(int,float)):x.inputs[0].default_value=f
    else:z.l(f,x.inputs[0])
    for i,v in((6,a),(7,b)):
      if isinstance(v,tuple):x.inputs[i].default_value=(*v,1)
      else:z.l(v,x.inputs[i])
    return x.outputs[2]
  def scale(z,a,f):
    x=z.n('ShaderNodeVectorMath',operation='SCALE');z.l(a,x.inputs[0]);z.l(f,x.inputs['Scale']);return x.outputs[0]
  def out(z,c):z.l(c,z.p.inputs['Base Color']);return z.m
g=N('teren');GS=.05
def lum(f,size,c,mean):   # jasność zdjęcia jako faktura, kolor zadany
  t=g.n('ShaderNodeTexImage');t.image=img(R+f'gt/{f}.jpg');g.l(g.pos(1/size),t.inputs[0]);b=g.n('ShaderNodeRGBToBW');g.l(t.outputs[0],b.inputs[0]);d=g.n('ShaderNodeMath',operation='DIVIDE');g.l(b.outputs[0],d.inputs[0]);d.inputs[1].default_value=mean;x=g.n('ShaderNodeVectorMath',operation='SCALE')
  if isinstance(c,tuple):x.inputs[0].default_value=c
  else:g.l(c,x.inputs[0])
  g.l(d.outputs[0],x.inputs['Scale']);return x.outputs[0]
green=g.mix(g.noise(19,0,1),(.056,.082,.026),(.104,.118,.044));green=g.mix(g.noise(3.2,0,.55),green,(.13,.125,.05));green=g.mix(g.noise(1.1,-.6,.7,8),green,(.115,.095,.055));green=g.mix(g.noise(46,0,.6),green,(.048,.074,.022));grass=g.mix(g.noise(5,0,1),lum('leafy_grass',2.6,green,.17),lum('sparse_grass',3.7,green,GS))
asph=g.scale(g.scale(g.tex('asphalt_02',4.5,(1.25,1.22,1.18)),g.noise(6,.75,1.2)),g.noise(1.3,.86,1.1,8));pave=g.scale(g.tex('square_concrete_pavers',2.4,(1.55,1.85,2.0)),g.noise(5,.8,1.15));path=g.scale(g.tex('gravel_ground_01',3,(1.5,1.35,1.15)),g.noise(4,.8,1.15))
m=g.n('ShaderNodeTexImage',interpolation='Closest',extension='EXTEND');m.image=img(R+f'm_{which}.png',True)
mp=g.n('ShaderNodeMapping');mp.vector_type='POINT';mp.inputs['Scale'].default_value=(1/S,1/S,1);mp.inputs['Location'].default_value=(.5-cx/S,.5+cz/S,0);g.l(g.g.outputs['Position'],mp.inputs[0]);
wn=g.n('ShaderNodeTexNoise');wn.inputs['Detail'].default_value=4;g.l(g.pos(1/.55),wn.inputs['Vector']);ws=g.n('ShaderNodeVectorMath',operation='SUBTRACT');g.l(wn.outputs['Color'],ws.inputs[0]);ws.inputs[1].default_value=(.5,.5,.5);wk=g.n('ShaderNodeVectorMath',operation='SCALE');g.l(ws.outputs[0],wk.inputs[0]);wk.inputs['Scale'].default_value=.34/S;wa=g.n('ShaderNodeVectorMath',operation='ADD');g.l(mp.outputs[0],wa.inputs[0]);g.l(wk.outputs[0],wa.inputs[1]);g.l(wa.outputs[0],m.inputs[0])
k=g.n('ShaderNodeMath',operation='MULTIPLY');g.l(m.outputs[0],k.inputs[0]);k.inputs[1].default_value=255;c=grass
for i,v in((1,asph),(2,pave),(3,path),(4,(.018,.030,.026)),(6,g.mix(g.noise(1.5,0,.6),(.55,.55,.53),asph)),(7,g.mix(g.noise(1.4,.1,.8,7),grass,(.125,.10,.065))),(8,g.scale(g.tex('square_concrete_pavers',2.4,(2.3,2.7,2.9)),g.noise(2,.8,1.1)))):
  q=g.n('ShaderNodeMath',operation='COMPARE');g.l(k.outputs[0],q.inputs[0]);q.inputs[1].default_value=i;q.inputs[2].default_value=.5;c=g.mix(q.outputs[0],c,v)
GM=g.out(c)
def mesh(n,v,f,mats,mi=None,uv=None):
  me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);[me.materials.append(x) for x in mats]
  if mi is not None:me.polygons.foreach_set('material_index',mi)
  if uv is not None:me.uv_layers.new(name='u').uv.foreach_set('vector',np.array(uv,np.float32).ravel())
  me.update();o=bpy.data.objects.new(n,me);s.collection.objects.link(o);return o
h=9000;mesh('teren',[(-h,-h,Y0),(h,-h,Y0),(h,h,Y0),(-h,h,Y0)],[(0,1,2,3)],[GM])
# dachy
def flat(n,f,size,mul,pas=1.0):
  z=N(n);mr=z.n('ShaderNodeMapping');mr.vector_type='POINT';mr.inputs['Rotation'].default_value=(0,0,.93);mr.inputs['Scale'].default_value=(1/(size*1.73),)*3;z.l(z.g.outputs['Position'],mr.inputs[0])
  c=z.mix(z.noise(1.9,0,1,5),z.tex(f,size,mul),z.tex(f,size,mul,mr.outputs[0]));c=z.scale(z.scale(c,z.noise(7,.72,1.18)),z.noise(1.2,.82,1.12,9))
  sx=z.n('ShaderNodeSeparateXYZ');z.l(z.g.outputs['Position'],sx.inputs[0]);w=z.n('ShaderNodeMath',operation='PINGPONG');z.l(sx.outputs[0],w.inputs[0]);w.inputs[1].default_value=pas/2;q=z.n('ShaderNodeMapRange');z.l(w.outputs[0],q.inputs[0]);q.inputs[1].default_value=0;q.inputs[2].default_value=.035;q.inputs[3].default_value=.72;q.inputs[4].default_value=1
  return z.out(z.scale(c,q.outputs[0]))
def pitch(n,f,mul):
  z=N(n);u=z.n('ShaderNodeUVMap');return z.out(z.scale(z.tex(f,1,mul,u.outputs[0]),z.noise(5,.7,1.15)))
PA=(1.7,1.9,2.3);ZW=(4.2,4.5,5.2);JA=(5.6,6.4,6.9)
def plain(n,c,r=.8):z=N(n);z.p.inputs['Base Color'].default_value=(*c,1);z.p.inputs['Roughness'].default_value=r;return z.m
RM=[flat('papa','tarred_gravel',2.3,PA),flat('zwir','tarred_gravel',2.6,ZW),flat('jasny','bitumen',2.2,JA),pitch('dach1','clay_roof_tiles_02',(.36,.52,.68)),pitch('dach2','roof_07',(1.0,.9,.85)),pitch('blacha','asphalt_02',(.55,.58,.62)),plain('mur',(.5,.48,.44)),plain('kom',(.35,.17,.11)),plain('jed',(.6,.61,.62),.5),plain('swiet',(.05,.08,.1),.1),plain('ziel',(.07,.11,.03)),pitch('grafit','asphalt_02',(.30,.32,.36)),pitch('blachacz','asphalt_02',(.62,.30,.24))]
V0=[];F0=[];MI=[];UV=[]
def quad(p,mi,uv=None):i=len(V0);V0.extend(p);F0.append(tuple(range(i,i+len(p))));MI.append(mi);UV.extend(uv or [(0,0)]*len(p))
def box(x0,x1,z0,z1,y0,y1,mt,ms=None):
  ms=mt if ms is None else ms;P=lambda x,y,z:(x,-z,y);quad([P(x0,y1,z1),P(x1,y1,z1),P(x1,y1,z0),P(x0,y1,z0)],mt)
  for A,B in(((x0,z1),(x1,z1)),((x1,z1),(x1,z0)),((x1,z0),(x0,z0)),((x0,z0),(x0,z1))):quad([P(A[0],y0,A[1]),P(B[0],y0,B[1]),P(B[0],y1,B[1]),P(A[0],y1,A[1])],ms)
def hip(x0,x1,z0,z1,y,H,mi):
  o=.45;x0-=o;x1+=o;z0-=o;z1+=o;w,d=x1-x0,z1-z0;P=lambda x,y,z:(x,-z,y)
  if w>=d:r0,r1=(x0+d/2*.9,(z0+z1)/2),(x1-d/2*.9,(z0+z1)/2)
  else:r0,r1=((x0+x1)/2,z0+w/2*.9),((x0+x1)/2,z1-w/2*.9)
  c=[(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
  fs=[(c[1],c[0],r0,r1),(c[2],c[1],r1),(c[3],c[2],r1,r0),(c[0],c[3],r0)] if w>=d else [(c[1],c[0],r0),(c[2],c[1],r0,r1),(c[3],c[2],r1),(c[0],c[3],r1,r0)]
  for f in fs:
    A,B=np.array(f[0]),np.array(f[1]);e=(B-A)/np.linalg.norm(B-A);pts=[P(f[0][0],y,f[0][1]),P(f[1][0],y,f[1][1])]+[P(q[0],y+H,q[1]) for q in f[2:]];uv=[(0,0),(np.linalg.norm(B-A)/2.4,0)]
    for q in f[2:]:v=np.array(q)-A;al=v@e;pr=np.linalg.norm(v-al*e);uv.append((al/2.4,np.hypot(pr,H)/2.4))
    quad(pts,mi,uv)
lim=sub[2]/2+60
DC=[(min(1,c[0]),)*0+tuple(c) for c in L['PAL']];nD=len(RM);RM+=[plain('d%d'%i,c,.8) for i,c in enumerate(DC)]
blisko=lambda x0,x1,z0,z1:math.hypot((x0+x1)/2-11,(z0+z1)/2-8)<330
for i,(x0,x1,z0,z1,h,t,ti,rf) in enumerate(L['B']):
  if abs((x0+x1)/2-sub[0])>lim+40 or abs((z0+z1)/2-sub[1])>lim+40:continue
  y=Y0+h;q=np.random.default_rng(i)
  if rf==1:
    box(x0,x1,z0,z1,Y0,y,6);hip(x0,x1,z0,z1,y,min(x1-x0,z1-z0)*.30,[5,3,11,4,12,11][ti%6])
    for _ in range(0 if blisko(x0,x1,z0,z1) else int((x1-x0)*(z1-z0)/90)+1):x=x0+2+q.random()*(x1-x0-4);z=z0+2+q.random()*(z1-z0-4);box(x-.4,x+.4,z-.25,z+.25,y,y+min(x1-x0,z1-z0)*.34,7)
    if S<2000:
      for _ in range(int((x1-x0)*(z1-z0)/70)):x=x0+2+q.random()*(x1-x0-4);sd=z0+(z1-z0)*(.25 if q.random()<.5 else .75)
  else:
    box(x0,x1,z0,z1,Y0,y-.5,[0,1,2,0,8,2,1][t] if ti%3 else [0,0,1,5,8,2,1][t],6)
    e=.35
    for b in((x0,x1,z0,z0+e),(x0,x1,z1-e,z1),(x0,x0+e,z0,z1),(x1-e,x1,z0,z1)):box(*b,y-.5,y,6)
    n=0 if blisko(x0,x1,z0,z1) else int((x1-x0)*(z1-z0)/60)+1
    for _ in range(n):
      k=q.random();x=x0+1.8+q.random()*(x1-x0-3.6);z=z0+1.8+q.random()*(z1-z0-3.6)
      if k<.25:box(x-1.3,x+1.3,z-1.1,z+1.1,y-.5,y+1.9,2,6)
      elif k<.5:box(x-.55,x+.55,z-.35,z+.35,y-.5,y+.5,8)
      elif k<.75:box(x-.5,x+.5,z-.5,z+.5,y-.5,y-.1,9,8)
      else:box(x-.3,x+.3,z-.3,z+.3,y-.5,y+.8,7)
for d in L['D']:
  if S<2000 and d[7]!=1 and abs(d[0]-sub[0])<lim and abs(d[2]-sub[1])<lim:box(*d[:6],nD+d[6])
for x0,x1,z0,z1,h0,h1,t in L['SK']:box(x0,x1,z0,z1,Y0+h0,Y0+h1,8 if t==4 else 2,6)
mesh('domy',V0,F0,RM,MI,UV)
V0.clear();F0.clear();MI.clear();UV.clear();box(-.2,22.9,-.15,9.3,Y0,3.1,1);box(-.2,8.9,9.3,16.65,Y0,3.1,1);box(8.9,26,9.3,18,Y0,3.3,1);box(-.2,26,9.3,18,Y0,-.3,1);mesh('nasz',V0,F0,RM,MI)
# drzewa: tylko cień
if S<2000:
  Z=np.load(R+'dz/drzewa_bl.npz');TO=[]
  lm=bpy.data.materials.new('liscie');lm.use_nodes=True;nt=lm.node_tree;im=nt.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(R+'dz/lisc.png');im.image.alpha_mode='CHANNEL_PACKED';im.extension='CLIP';tr=nt.nodes.new('ShaderNodeBsdfTransparent');df=nt.nodes.new('ShaderNodeBsdfDiffuse');df.inputs[0].default_value=(.06,.10,.025,1);tl=nt.nodes.new('ShaderNodeBsdfTranslucent');tl.inputs[0].default_value=(.07,.13,.012,1);ad=nt.nodes.new('ShaderNodeAddShader');mx=nt.nodes.new('ShaderNodeMixShader');ln=nt.links.new;ln(df.outputs[0],ad.inputs[0]);ln(tl.outputs[0],ad.inputs[1]);ln(im.outputs[1],mx.inputs[0]);ln(tr.outputs[0],mx.inputs[1]);ln(ad.outputs[0],mx.inputs[2]);ln(mx.outputs[0],nt.nodes['Material Output'].inputs[0])
  bm_=plain('kora',(.19,.16,.13),.9);lod=0 if which=='near' else 1
  for k in range(8):
    P=Z[f'{k}_{lod}_P'];I=Z[f'{k}_{lod}_I'];U=Z[f'{k}_{lod}_U'];Q=Z[f'{k}_{lod}_L'];me=bpy.data.meshes.new(f'd{k}');me.vertices.add(len(P));me.vertices.foreach_set('co',np.stack([P[:,0],-P[:,2],P[:,1]],1).astype(np.float32).ravel());me.loops.add(I.size);me.loops.foreach_set('vertex_index',I.ravel().astype(np.int32));me.polygons.add(len(I));me.polygons.foreach_set('loop_start',np.arange(0,I.size,3,dtype=np.int32));me.uv_layers.new(name='u').uv.foreach_set('vector',U[I.ravel()].astype(np.float32).ravel());me.materials.append(bm_);me.materials.append(lm);me.polygons.foreach_set('material_index',Q[I[:,0]].astype(np.int32));me.update(calc_edges=True);TO.append(me)
  for x,z,hh,sp,ti,sq in L['T']:
    if abs(x-sub[0])>sub[2]/2+45 or abs(z-sub[1])>sub[2]/2+45:continue
    o=bpy.data.objects.new('d',TO[sp]);o.location=(x,-z,Y0-.05);o.scale=(hh*sq,hh*sq,hh);s.collection.objects.link(o);o.visible_camera=False
  # auta: cień i ślad
  V0.clear();F0.clear();MI.clear();UV.clear()
  for x,z,r_,ci,ty in L['C']:
    w,l=(.88,2.15) if r_ in(0,180) else (2.15,.88);box(x-w,x+w,z-l,z+l,Y0+.28,Y0+.85,0);w2,l2=(.75,1.2) if r_ in(0,180) else (1.2,.75);box(x-w2,x+w2,z-l2,z+l2,Y0+.85,Y0+1.4,0)
  o=mesh('auta',V0,F0,[RM[0]],[0]*len(MI));o.visible_camera=False
else:
  # daleko: korony jako proste plamy cienia i zieleni
  me=bpy.data.meshes.new('k');import bmesh;bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1);bm.to_mesh(me);bm.free();me.materials.append(RM[10])
  for x,z,hh,sp,ti,sq in L['T']:
    o=bpy.data.objects.new('d',me);o.location=(x,-z,Y0+hh*.6);o.scale=(hh*.42,hh*.42,hh*.38);s.collection.objects.link(o)
cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=sub[2];cam.clip_end=2000;co=bpy.data.objects.new('c',cam);co.location=(sub[0],-sub[1],900);s.collection.objects.link(co);s.camera=co
s.render.resolution_x=s.render.resolution_y=PX;cyc(s,spp,True);s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL';s.cycles.max_bounces=3;s.cycles.diffuse_bounces=2;s.cycles.transparent_max_bounces=24
st=s.render.image_settings;st.file_format='OPEN_EXR';st.color_mode='RGB';st.color_depth='16';s.render.filepath=R+f'gr/{which}{"_t" if len(a)>3 else ""}.exr';t0=time.time();print('SCENA');bpy.ops.render.render(write_still=True);print('TEREN',which,round(time.time()-t0,1))
