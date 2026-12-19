
# ---------------------------------------------------------------- world, light, camera, render (RAINBOW look)
CUR_T = [0.0]
WORLD = bpy.data.worlds.new('Day'); SC.world = WORLD; WORLD.use_nodes = True
wn = WORLD.node_tree; wn.nodes.clear()
wo = wn.nodes.new('ShaderNodeOutputWorld'); bg = wn.nodes.new('ShaderNodeBackground'); bg.inputs['Strength'].default_value = 1.0
tc = wn.nodes.new('ShaderNodeTexCoord'); sep = wn.nodes.new('ShaderNodeSeparateXYZ'); ramp = wn.nodes.new('ShaderNodeValToRGB')
RAMP = ramp.color_ramp; RAMP.elements[0].position = 0.0; RAMP.elements[1].position = 0.45
wn.links.new(tc.outputs['Generated'], sep.inputs[0]); wn.links.new(sep.outputs['Z'], ramp.inputs['Fac'])
wn.links.new(ramp.outputs['Color'], bg.inputs['Color']); wn.links.new(bg.outputs[0], wo.inputs['Surface'])
WBG = bg
bpy.ops.object.light_add(type='SUN', location=(0, 0, 80)); SUN = bpy.context.object
SUN.data.angle = math.radians(4.0)
SKY_MODE = ['']
SKIES = {   # horizon, zenith, sun colour, sun energy, sun rotation, world strength
    'day': ('#E4EEF6', '#8DBBE8', '#FFF4E4', 3.4, (50, 0, -32), 1.0),
    'snow': ('#E8EEF4', '#B4C8DC', '#FFF6EE', 2.6, (52, 0, -30), 1.05),
    'night': ('#1A2244', '#0A1028', '#8FA8FF', 0.35, (50, 0, -30), 0.3),
    'space': ('#05060C', '#020208', '#FFF8F0', 4.0, (40, 0, -50), 0.25),
    'future': ('#F6E6F0', '#8FB4F0', '#FFF2E6', 3.4, (50, 0, -32), 1.0),
}
def sky(mode):
    if SKY_MODE[0] == mode: return
    SKY_MODE[0] = mode; a, b, sc_, se, sr, ws = SKIES[mode]
    RAMP.elements[0].color = lin(a); RAMP.elements[1].color = lin(b)
    SUN.data.color = lin(sc_)[:3]; SUN.data.energy = se; SUN.rotation_euler = tuple(math.radians(x) for x in sr); WBG.inputs['Strength'].default_value = ws
sky('day')

TEXC = {}
def tex_img(png):
    if png not in TEXC: TEXC[png] = bpy.data.images.load(os.path.join(ROOT, 'tex', png))
    return TEXC[png]
def tex_mat(name, png, rough=0.7, emit=0.0, alpha=False, grain=0.0):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = tex_img(png); tx.interpolation = 'Linear'; tx.extension = 'CLIP' if alpha else 'REPEAT'
    nt.links.new(tx.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    if emit: nt.links.new(tx.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    if alpha: nt.links.new(tx.outputs['Alpha'], b.inputs['Alpha']); m.surface_render_method = 'DITHERED'
    if grain: add_grain(m, grain)
    m['tex'] = tx.name; MATS[name] = m; return m
def tex_swap(m, png):
    tx = m.node_tree.nodes[m['tex']]; im = tex_img(png)
    if tx.image is not im: tx.image = im
def plane_me(name, w, h, uvr=(1, 1)):
    me = bpy.data.meshes.new(name); me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:
            vi = me.loops[li].vertex_index; uv.data[li].uv = ((0, 1, 1, 0)[vi] * uvr[0], (0, 0, 1, 1)[vi] * uvr[1])
    me.update(); me.materials.append(None); return me
def tex_plane(name, w, h, m, loc, rot=(0, 0, 0), parent=None, uvr=(1, 1)):
    """vertical plane in local XZ, facing -Y, UV 0..1 (left->right, bottom->top)"""
    o = obj_from(plane_me(name, w, h, uvr), name, loc, parent, m, (1, 1, 1), rot); return o
def floor_plane(name, w, d, m, loc, uvr=(1, 1), parent=None):
    return tex_plane(name, w, d, m, loc, (math.radians(-90), 0, 0), parent, uvr)

def noise_mat(name, c1, c2, scale, rough=0.85, p0=0.35, p1=0.65, grain=1.0):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough
    tc_ = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 6
    nt.links.new(tc_.outputs['Object'], nz.inputs['Vector'])
    rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = lin(c1); rp.color_ramp.elements[1].color = lin(c2)
    rp.color_ramp.elements[0].position = p0; rp.color_ramp.elements[1].position = p1
    nt.links.new(nz.outputs['Fac'], rp.inputs['Fac']); nt.links.new(rp.outputs['Color'], b.inputs['Base Color'])
    if grain: add_grain(m, grain)
    MATS[name] = m; return m

# ---------------------------------------------------------------- camera + render settings
bpy.ops.object.camera_add(); CAM = bpy.context.object; SC.camera = CAM
bpy.ops.object.light_add(type='AREA'); CFILL = bpy.context.object; CFILL.parent = CAM; CFILL.location = (1.2, 1.0, 0.3)
CFILL.data.energy = 120; CFILL.data.size = 6; CFILL.data.color = lin('#FFF6E8')[:3]; CFILL.data.use_shadow = False
CAM.data.sensor_fit = 'VERTICAL'; CAM.data.clip_start = 0.05; CAM.data.clip_end = 3000; CAM.data.dof.use_dof = False
FILLK = [1.0]
def look(pos, tgt, fov, roll=0.0):
    pos = Vector(pos); tgt = Vector(tgt)
    CFILL.data.energy = FILLK[0] * (120.0 * min(1.0, ((pos - tgt).length / 12.0) ** 2) + 8.0)
    CAM.location = pos; d = tgt - pos
    CAM.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); CAM.rotation_euler.rotate_axis('Z', math.radians(roll))
    CAM.data.angle = math.radians(fov)
r = SC.render; r.engine = 'BLENDER_EEVEE_NEXT'
RESX = int(os.environ.get('RESX', '720'))
r.resolution_x, r.resolution_y = RESX, RESX * 16 // 9; r.resolution_percentage = 100; r.fps = FPS
r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95; r.use_motion_blur = False
SC.view_settings.view_transform = os.environ.get('VT', 'Standard'); SC.view_settings.look = os.environ.get('VLOOK', 'Medium High Contrast')
SC.view_settings.exposure = float(os.environ.get('EXPO', '-0.6')); SC.view_settings.gamma = 1.0
ee = SC.eevee; ee.taa_render_samples = int(os.environ.get('SAMPLES', '8')); ee.use_shadows = True; ee.use_raytracing = False
ee.shadow_ray_count = 1; ee.shadow_step_count = int(os.environ.get('SSTEPS', '3'))
try: ee.shadow_resolution_scale = float(os.environ.get('SRES', '0.5'))
except Exception: pass
try: ee.use_gtao = False
except Exception: pass
try:
    ee.fast_gi_method = 'AMBIENT_OCCLUSION_ONLY'
except Exception: pass
HIDE = Vector((0, 0, -500))
