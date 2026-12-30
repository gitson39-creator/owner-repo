import bpy,numpy as np,json,math,mathutils as mu,os
R='/tmp/claude-0/s/020109963714/scratchpad/sp2/'
V=lambda x,y,z:mu.Vector((x,-z,y))
EL,AZ=28,145   # wysokość i kierunek słońca (jak w walk.js: setFromSphericalCoords(1,90-EL,145))
def sundir():
  p,t=math.radians(90-EL),math.radians(AZ);return V(math.sin(p)*math.sin(t),math.cos(p),math.sin(p)*math.cos(t))
SUNE=9.0;SUNC=(1,.84,.64)
def world(s,sun=True):
  w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;nt=w.node_tree
  a=np.load(R+'world.npy');H,W=a.shape[:2];im=bpy.data.images.new('sky',W,H,float_buffer=True);im.colorspace_settings.name='Linear Rec.709'
  im.pixels.foreach_set(np.concatenate([a[::-1],np.ones((H,W,1),np.float32)],2).ravel());im.pack()
  n=nt.nodes.new('ShaderNodeTexEnvironment');n.image=im;nt.links.new(n.outputs[0],nt.nodes['Background'].inputs[0]);w.cycles.sampling_method='MANUAL';w.cycles.sample_map_resolution=1024
  l=bpy.data.lights.new('sun','SUN');l.energy=SUNE;l.color=SUNC;l.angle=math.radians(.8);o=bpy.data.objects.new('sun',l);o.rotation_euler=sundir().to_track_quat('Z','Y').to_euler();s.collection.objects.link(o);o.hide_render=not sun;return o
def cyc(s,spp,denoise=False):
  r=s.render;r.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=False;c.use_denoising=denoise;c.max_bounces=8;c.diffuse_bounces=6;c.glossy_bounces=3;c.transparent_max_bounces=16;c.sample_clamp_indirect=6;c.caustics_reflective=False;c.caustics_refractive=False;r.threads_mode='AUTO'
