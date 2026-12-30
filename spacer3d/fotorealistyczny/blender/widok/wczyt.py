import bpy,sys,time
t=time.time();D='/tmp/claude-0/s/020109963714/scratchpad/sp2/ovr/'
K=sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=D+K+'.glb');print('import',time.time()-t)
import mathutils as mu
for o in bpy.data.objects:
  if o.type=='MESH':
    c=[o.matrix_world@mu.Vector(v) for v in o.bound_box];lo=[min(q[i] for q in c) for i in range(3)];hi=[max(q[i] for q in c) for i in range(3)]
    print('OB',o.name,len(o.data.polygons),'x%.1f..%.1f z%.1f..%.1f y%.1f..%.1f'%(lo[0],hi[0],-hi[1],-lo[1],lo[2],hi[2]))
bpy.ops.wm.save_as_mainfile(filepath=D+K+'.blend')
