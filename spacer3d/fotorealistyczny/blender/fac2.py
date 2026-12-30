# kafle elewacji: 7 typów x 4 strony świata, prawdziwe wnęki okienne, balkony, firanki, odbicia nieba
import sys;sys.path.insert(0,'/tmp/claude-0/s/020109963714/scratchpad/sp2')
from common import *
a=sys.argv[sys.argv.index('--')+1:];types=[int(x) for x in a[0].split(',')];PX=int(a[1]);spp=int(a[2]);faces=a[3].split(',') if len(a)>3 else ['E','W','S','N']
SIZE={0:(9.6,12.8),1:(10.8,11.2),2:(9.0,14.4),3:(8.4,14.4),4:(8,13.6),5:(8,14),6:(9.6,12.8)}
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;world(s)
def mat(n,c,rough=.85,kind=None,**k):
  m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;p=nt.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=rough
  if kind=='plaster':
    t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=k.get('sc',.7);t.inputs['Detail'].default_value=8;g=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(g.outputs['Object'],t.inputs['Vector']);r=nt.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value=.88;r.inputs[4].default_value=1.06;nt.links.new(t.outputs['Fac'],r.inputs[0])
    x=nt.nodes.new('ShaderNodeVectorMath');x.operation='SCALE';x.inputs[0].default_value=c;nt.links.new(r.outputs[0],x.inputs['Scale']);nt.links.new(x.outputs[0],p.inputs['Base Color'])
  if kind=='glass':
    nt.nodes.remove(p);gl=nt.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.0;gl.inputs['Color'].default_value=(*c,1);tr=nt.nodes.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(*k.get('tr',(.82,.86,.86)),1);f=nt.nodes.new('ShaderNodeFresnel');f.inputs[0].default_value=k.get('ior',1.7);ad=nt.nodes.new('ShaderNodeMath');ad.operation='ADD';ad.inputs[1].default_value=k.get('add',.06);nt.links.new(f.outputs[0],ad.inputs[0]);mx=nt.nodes.new('ShaderNodeMixShader');nt.links.new(ad.outputs[0],mx.inputs[0]);nt.links.new(tr.outputs[0],mx.inputs[1]);nt.links.new(gl.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],nt.nodes['Material Output'].inputs[0])
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.35;b=nt.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.12;b.inputs['Distance'].default_value=.12;g=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(g.outputs['Object'],n.inputs['Vector']);nt.links.new(n.outputs[0],b.inputs['Height']);nt.links.new(b.outputs[0],gl.inputs['Normal'])
  if kind=='cur':
    w=nt.nodes.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=2.2;w.inputs['Distortion'].default_value=2;g=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(g.outputs['Object'],w.inputs['Vector']);r=nt.nodes.new('ShaderNodeMapRange');r.inputs[3].default_value=.62;r.inputs[4].default_value=1;nt.links.new(w.outputs['Fac'],r.inputs[0]);x=nt.nodes.new('ShaderNodeVectorMath');x.operation='SCALE';x.inputs[0].default_value=c;nt.links.new(r.outputs[0],x.inputs['Scale']);nt.links.new(x.outputs[0],p.inputs['Base Color'])
  return m
M=dict(pl=mat('pl',(.68,.66,.61),kind='plaster'),pl2=mat('pl2',(.50,.47,.42),kind='plaster'),trim=mat('trim',(.74,.72,.67),kind='plaster'),stone=mat('stone',(.56,.52,.45),kind='plaster',sc=1.5),
 white=mat('white',(.82,.82,.80),.4),anth=mat('anth',(.045,.045,.05),.4),bronze=mat('bronze',(.20,.115,.055),.35),brown=mat('brown',(.16,.09,.05),.5),glass=mat('glass',(1,1,1),kind='glass'),gtow=mat('gtow',(.75,.88,1),kind='glass',tr=(.18,.24,.28),ior=2.2,add=.22),rail=mat('rail',(1,1,1),kind='glass',tr=(.8,.86,.85),add=.04),
 room=mat('room',(.42,.38,.33)),roomd=mat('roomd',(.2,.19,.18)),cur=mat('cur',(.86,.84,.78),kind='cur'),curb=mat('curb',(.55,.47,.36),kind='cur'),blind=mat('blind',(.72,.71,.68)),slab=mat('slab',(.55,.54,.52),kind='plaster'),panel=mat('panel',(.62,.44,.24),kind='plaster'),metal=mat('metal',(.35,.36,.37),.35),pot=mat('pot',(.035,.065,.022)),dark=mat('dark',(.03,.03,.032),.5))
K=list(M);VV=[];FF=[];MI=[]
def bx(x0,x1,z0,z1,y0,y1,m): # y<0 przed licem, y>0 w głąb
  i=len(VV)*8;VV.append([(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]);k=K.index(m)
  for f in((0,1,5,4),(2,6,7,3),(0,2,3,1),(4,5,7,6),(0,4,6,2),(1,3,7,5)):FF.append([i+q for q in f]);MI.append(k)
def window(x0,x1,z0,z1,dep,fr,rg,cols=2,trans=0,gl='glass',fw=.07,room=2.6):
  # ościeże robi ściana; tu rama, szyba, wnętrze
  y=dep
  bx(x0,x0+fw,z0,z1,y,y+.07,fr);bx(x1-fw,x1,z0,z1,y,y+.07,fr);bx(x0,x1,z0,z0+fw,y,y+.07,fr);bx(x0,x1,z1-fw,z1,y,y+.07,fr)
  for i in range(1,cols):
    c=x0+(x1-x0)*i/cols;bx(c-fw*.6,c+fw*.6,z0,z1,y,y+.07,fr)
  if trans:bx(x0,x1,trans-fw*.5,trans+fw*.5,y,y+.07,fr)
  bx(x0+.01,x1-.01,z0+.01,z1-.01,y+.03,y+.036,gl)
  k=rg.random();w=x1-x0
  if k<.34:bx(x0,x1,z0,z1,y+.22,y+.24,'cur')
  elif k<.6:
    e=w*(.18+.14*rg.random());m='curb' if rg.random()<.4 else 'cur';bx(x0,x0+e,z0,z1,y+.2,y+.24,m);bx(x1-e,x1,z0,z1,y+.2,y+.24,m)
  elif k<.75:bx(x0,x1,z1-(z1-z0)*(.25+.5*rg.random()),z1,y+.14,y+.15,'blind')
  bx(x0-.5,x1+.5,z0-.4,z1+.3,y+room,y+room+.05,'room' if rg.random()<.6 else 'roomd')
def wallgrid(W,H,holes,m,dep=.4,ox=0,oz=0):
  # ściana z prostokątnymi otworami: podział na paski
  xs=sorted({0,W,*[h[0] for h in holes],*[h[1] for h in holes]});zs=sorted({0,H,*[h[2] for h in holes],*[h[3] for h in holes]})
  for j in range(len(zs)-1):
    run=None
    for i in range(len(xs)-1):
      c=((xs[i]+xs[i+1])/2,(zs[j]+zs[j+1])/2);hole=any(h[0]<c[0]<h[1] and h[2]<c[1]<h[3] for h in holes)
      if not hole:run=[xs[i],xs[i+1]] if run is None else [run[0],xs[i+1]]
      if (hole or i==len(xs)-2) and run:bx(ox+run[0],ox+run[1],oz+zs[j],oz+zs[j+1],0,dep,m);run=None
def rails(x0,x1,z,y,kind,rg):
  if kind=='glass':bx(x0+.03,x1-.03,z+.08,z+1.05,y,y+.02,'rail');bx(x0,x1,z+1.05,z+1.1,y-.01,y+.04,'metal')
  else:
    bx(x0,x1,z+1.02,z+1.07,y,y+.04,'anth');bx(x0,x1,z+.08,z+.11,y,y+.03,'anth')
    for x in np.arange(x0+.05,x1,.12):bx(x,x+.018,z+.1,z+1.03,y,y+.018,'anth')
def tile(t,ox,oz):
  W,H=SIZE[t];rg=np.random.default_rng(100+t);ho=[];w=lambda x0,x1,z0,z1,*a,**k:(ho.append((x0,x1,z0,z1)),window(ox+x0,ox+x1,oz+z0,oz+z1,*a,rg,**k))
  if t in(0,6):
    fr='bronze' if t==6 else 'anth';base='pl' if t==0 else 'stone'
    for f in range(4):
      z=f*3.2
      w(.5,2.7,z+.12,z+2.65,.22,fr,cols=2);w(3.6,6.0,z+.05,z+2.65,.22,fr,cols=3);w(6.9,9.1,z+(.75 if t==0 else .12),z+2.65,.22,fr,cols=2)
      bx(ox+3.3,ox+6.4,oz+z-.2,oz+z+.02,-1.45,.0,'slab');rails(ox+3.32,ox+6.38,oz+z,-1.43,'glass' if t==6 or f%2 else 'bars',rg)
      for q in(3.32,6.34):bx(ox+q,ox+q+.04,oz+z+.08,oz+z+1.08,-1.43,0,'rail' if t==6 else 'anth')
      if rg.random()<.6:
        for q in range(int(rg.integers(2,5))):x=3.6+rg.random()*2.3;bx(ox+x,ox+x+.3,oz+z+.02,oz+z+.5+rg.random()*.7,-1.2,-.9,'pot')
      if t==0:bx(ox+2.72,ox+3.58,oz+z+.05,oz+z+2.65,-.03,0,'panel');bx(ox+6.02,ox+6.88,oz+z+.05,oz+z+2.65,-.03,0,'panel')
      else:
        bx(ox,ox+W,oz+z-.22,oz+z-.02,-.12,0,'trim')
        for q in(.3,2.82,6.62,9.2):bx(ox+q,ox+q+.12,oz+z,oz+z+2.98,-.1,0,'bronze')
    wallgrid(W,H,ho,base,ox=ox,oz=oz)
  if t==1:
    for f in range(4):
      z=f*2.8
      w(.6,2.5,z+.85,z+2.25,.14,'white',cols=2);w(3.3,4.6,z+.85,z+2.25,.14,'white',cols=2);w(8.7,10.2,z+.85,z+2.25,.14,'white',cols=2)
      ho.append((5.2,8.0,z+.02,z+2.6));x0,x1=ox+5.2,ox+8.0;zz=oz+z
      bx(x0-.05,x1+.05,zz-.16,zz+.02,-.55,1.3,'slab');bx(x0-.05,x0,zz,zz+2.62,0,1.3,'pl2');bx(x1,x1+.05,zz,zz+2.62,0,1.3,'pl2');bx(x0,x1,zz+2.6,zz+2.62,0,1.3,'slab')
      bx(x0,x0+.5,zz,zz+2.6,1.2,1.3,'pl2');bx(x1-.3,x1,zz,zz+2.6,1.2,1.3,'pl2');bx(x0,x1,zz+2.25,zz+2.6,1.2,1.3,'pl2');window(x0+.5,x1-.3,zz+.05,zz+2.25,1.2,'white',rg,cols=3)
      bx(x0,x1,zz+.06,zz+1.02,-.55,-.5,'panel' if f%2 else 'white');bx(x0-.02,x1+.02,zz+1.02,zz+1.07,-.57,-.48,'metal')
      for q in(x0,x1-.04):bx(q,q+.04,zz+.06,zz+1.02,-.5,0,'white')
      if rg.random()<.5:bx(x0+.3+rg.random(),x0+1.6+rg.random()*.5,zz+1.07,zz+1.35,-.62,-.4,'pot')
      for a0,a1 in((.6,2.5),(3.3,4.6),(8.7,10.2)):bx(ox+a0-.05,ox+a1+.05,zz+.79,zz+.85,-.06,.14,'metal')
    wallgrid(W,H,ho,'pl',ox=ox,oz=oz);bx(ox,ox+.02,oz,oz+H,-.004,0,'pl2')
    for f in range(4):bx(ox,ox+W,oz+f*2.8-.012,oz+f*2.8+.012,-.003,0,'pl2')
  if t in(2,3):
    n=3 if t==2 else 3;p=W/n
    for f in range(4):
      z=f*3.6
      for i in range(n):
        c=p*(i+.5);hw=.6 if t==2 else .62;z0,z1=z+.85,z+2.95;door=(t==2 and i==1 and f%2==0) or (t==3 and i==0 and f%2)
        if door:z0=z+.12
        w(c-hw,c+hw,z0,z1,.24,'white' if t==2 else 'brown',cols=2,trans=oz+z1-.62)
        X,Z=ox+c,oz
        for sg in(-1,1):bx(min(X+sg*hw,X+sg*(hw+.17)),max(X+sg*hw,X+sg*(hw+.17)),Z+z0,Z+z1+.17,-.06,0,'trim')
        bx(X-hw-.17,X+hw+.17,Z+z1,Z+z1+.17,-.07,0,'trim');bx(X-hw-.28,X+hw+.28,Z+z1+.3,Z+z1+.42,-.24,0,'trim')
        if t==2:bx(X-hw-.1,X+hw+.1,Z+z1+.17,Z+z1+.3,-.1,0,'trim')
        if not door:bx(X-hw-.2,X+hw+.2,Z+z0-.1,Z+z0,-.16,.2,'trim');bx(X-hw,X+hw,Z+z0-.6,Z+z0-.18,-.035,0,'trim')
        else:bx(X-1.05,X+1.05,Z+z-.12,Z+z+.06,-1.05,0,'slab');rails(X-1.03,X+1.03,Z+z,-1.03,'bars',rg);[bx(X+q,X+q+.03,Z+z+.08,Z+z+1.05,-1.03,0,'anth') for q in(-1.03,1.0)]
      bx(ox,ox+W,oz+z-.1,oz+z+.1,-.13 if f%2 else -.2,0,'trim');bx(ox,ox+W,oz+z+.1,oz+z+.16,-.07,0,'trim')
      if t==3 and f<2:
        for q in np.arange(.2,3.4,.4):
          for i in range(n+1):
            l=max(0,p*(i-.5)+.8);e=min(W,p*(i+.5)-.8)
            bx(ox+l,ox+e,oz+z+q,oz+z+q+.035,-.003,.0,'slab')
    if t==2:bx(ox-.25,ox+.25,oz,oz+H,-.09,0,'pl2')
    wallgrid(W,H,ho,'pl' if t==2 else 'pl2',ox=ox,oz=oz)
  if t==4:
    for f in range(4):
      z=oz+f*3.4
      for i in range(4):
        x=ox+i*2;bx(x+.04,x+1.96,z+.75,z+3.36,.05,.056,'gtow');bx(x+.04,x+1.96,z+.04,z+.7,.05,.056,'gtow');bx(x-.03,x+.03,z,z+3.4,-.12,.1,'metal')
        if rg.random()<.4:bx(x+.05,x+1.95,z+3.36-(.4+1.6*rg.random()),z+3.36,.2,.21,'blind')
      bx(ox,ox+W,z+.7,z+.75,-.03,.1,'metal');bx(ox,ox+W,z-.04,z+.04,-.05,.1,'metal');bx(ox,ox+W,z,z+.7,.4,.45,'roomd');bx(ox,ox+W,z,z+3.4,3,3.05,'room');bx(ox,ox+W,z-.15,z+.15,.3,3,'white')
  if t==5:
    for f in range(4):
      z=f*3.5
      for i in range(4):x=i*2;w(x+.65,x+1.75,z+.75,z+2.95,.35,'anth',cols=2);bx(ox+x-.0,ox+x+.4,oz+z,oz+z+3.5,-.35,0,'stone')
      bx(ox,ox+W,oz+z+3.1,oz+z+3.35,-.06,0,'trim')
    wallgrid(W,H,ho,'stone',ox=ox,oz=oz,dep=.5)
import time
for t in types:
  VV.clear();FF.clear();MI.clear();W,H=SIZE[t]
  for i in(-1,0,1):
    for j in(-1,0,1):tile(t,i*W,j*H)
  obs=[];hid=[t in(0,1,2,6) and min(p[1] for p in b)<-.3 for b in VV]
  for hh in(False,True):
    vv=[b for b,h in zip(VV,hid) if h==hh]
    if not vv:continue
    me=bpy.data.meshes.new('w');ff=[[i*8+q for q in f] for i in range(len(vv)) for f in((0,1,5,4),(2,6,7,3),(0,2,3,1),(4,5,7,6),(0,4,6,2),(1,3,7,5))];mi=[m for i,h in enumerate(hid) if h==hh for m in MI[i*6:i*6+6]]
    me.from_pydata([v for b in vv for v in b],[],ff);[me.materials.append(M[k]) for k in K];me.polygons.foreach_set('material_index',mi);me.update();o=bpy.data.objects.new('w',me);s.collection.objects.link(o);o.visible_camera=not hh;obs.append(o)
  cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=H;co=bpy.data.objects.new('c',cam);s.collection.objects.link(co);s.camera=co;s.render.resolution_y=PX;s.render.resolution_x=round(PX*W/H);cam.clip_end=200
  for fc in faces:
    # oś y obiektu (w głąb) i kierunek patrzenia: E patrzy od wschodu (+x), S od południa (+z strony = -y w Blenderze)
    ang={'S':0,'E':math.pi/2,'N':math.pi,'W':-math.pi/2}[fc];rot=mu.Matrix.Rotation(ang,4,'Z');[setattr(o,'matrix_world',rot) for o in obs]
    co.matrix_world=rot@(mu.Matrix.Translation((W/2,-30,H/2))@mu.Matrix.Rotation(math.pi/2,4,'X'))
    cyc(s,spp,True);s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL';s.cycles.max_bounces=5;s.cycles.diffuse_bounces=3
    r=s.render;r.image_settings.file_format='OPEN_EXR';r.image_settings.color_mode='RGB';r.image_settings.color_depth='16';r.filepath=R+f'fac/{t}_{fc}.exr';t0=time.time();bpy.ops.render.render(write_still=True);print('KAFEL',t,fc,round(time.time()-t0,1),flush=True)
  [bpy.data.objects.remove(o) for o in obs]
