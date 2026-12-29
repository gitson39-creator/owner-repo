import bpy,sys,math,json,mathutils as mu
a=sys.argv[sys.argv.index('--')+1:];out,W,spp,exp=a[0],int(a[1]),int(a[2]),float(a[3]);stop=a[4] if len(a)>4 else 'salon'
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='flat2.glb')
s=bpy.context.scene
V=lambda x,y,z:mu.Vector((x,-z,y))
CAM={'salon':(14.6,1.62,6.9,-.72,-.05),'kuchnia':(6.1,1.62,5.8,.05,-.05),'lazienka':(5.01,1.62,11.2,-1.4,-.05)}
x,y,z,yaw,pit=CAM[stop]
if len(a)>5: pit=float(a[5])
d=V(-math.sin(yaw)*math.cos(pit),math.sin(pit),-math.cos(yaw)*math.cos(pit))
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);s.collection.objects.link(co);s.camera=co
co.location=V(x,y,z);co.rotation_euler=d.to_track_quat('-Z','Y').to_euler();c.sensor_fit='VERTICAL';c.angle_y=math.radians(68);c.clip_start=.02;c.clip_end=5000
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;nt=w.node_tree;sky=nt.nodes.new('ShaderNodeTexSky');sky.sky_type='NISHITA'
S=V(0.5423271750959731,0.32556815445715676,-0.774523474115396);sky.sun_elevation=math.asin(S.z);sky.sun_rotation=math.atan2(S.x,S.y);sky.sun_size=math.radians(1.2);sky.air_density=1.2;sky.dust_density=2;sky.sun_intensity=.55
nt.links.new(sky.outputs[0],nt.nodes['Background'].inputs[0]);nt.nodes['Background'].inputs[1].default_value=.25
info=[]
for m in bpy.data.materials:
  if not m.use_nodes: continue
  b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
  if not b: continue
  N=m.node_tree;bv=N.nodes.new('ShaderNodeBevel');bv.samples=4;bv.inputs[0].default_value=.004
  nm=b.inputs['Normal']
  if nm.is_linked:
    src=nm.links[0].from_node
  else: N.links.new(bv.outputs[0],nm)
r=s.render;r.engine='CYCLES';cy=s.cycles;cy.device='CPU';cy.samples=spp;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.02;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=12;cy.diffuse_bounces=8;cy.glossy_bounces=4;cy.transparent_max_bounces=24;cy.sample_clamp_indirect=8;cy.caustics_reflective=False;cy.caustics_refractive=False
r.resolution_x=W;r.resolution_y=W*9//16;r.threads_mode='AUTO';r.image_settings.file_format='PNG';r.filepath=out
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=exp
exec(open('fix.py').read()) if len(a)>6 else None
bpy.ops.render.render(write_still=True)
