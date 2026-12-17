# ===================================================================== K14 EINSTEIN BRAIN — world (KING style)
K13 = os.environ.get('K13', KR); TX = K13 + 'tex/'; FC = K13 + 'faces/'
SC.view_settings.view_transform = 'Standard'; SC.view_settings.look = 'None'; SC.view_settings.exposure = 0.0
try: EE.use_bloom = True
except Exception: pass
try: EE.shadow_pool_size = '512'
except Exception: pass
try: EE.fast_gi_method = 'GLOBAL_ILLUMINATION'
except Exception: pass
import bmesh
PARK = Vector((0, 0, -500))
# ---------------------------------------------------------------- world (gradient sky, swappable per set)
_w = bpy.data.worlds.new('W12'); SC.world = _w; _w.use_nodes = True; _nt = _w.node_tree; _nt.nodes.clear()
_tc = _nt.nodes.new('ShaderNodeTexCoord'); _sep = _nt.nodes.new('ShaderNodeSeparateXYZ'); _nt.links.new(_tc.outputs['Generated'], _sep.inputs[0])
_mr = _nt.nodes.new('ShaderNodeMapRange'); _mr.inputs['From Min'].default_value = -0.1; _mr.inputs['From Max'].default_value = 0.7; _nt.links.new(_sep.outputs['Z'], _mr.inputs['Value'])
_ramp = _nt.nodes.new('ShaderNodeValToRGB'); _nt.links.new(_mr.outputs['Result'], _ramp.inputs['Fac'])
_map = _nt.nodes.new('ShaderNodeMapping'); _nt.links.new(_tc.outputs['Generated'], _map.inputs[0]); _map.inputs['Scale'].default_value = (1.3, 1.3, 10.0)
_ns = _nt.nodes.new('ShaderNodeTexNoise'); _ns.inputs['Scale'].default_value = 2.4; _ns.inputs['Detail'].default_value = 3.0; _nt.links.new(_map.outputs[0], _ns.inputs['Vector'])
_cr = _nt.nodes.new('ShaderNodeMapRange'); _cr.inputs['From Min'].default_value = 0.52; _cr.inputs['From Max'].default_value = 0.62; _nt.links.new(_ns.outputs['Fac'], _cr.inputs['Value'])
_b1 = _nt.nodes.new('ShaderNodeMapRange'); _b1.inputs['From Min'].default_value = 0.0; _b1.inputs['From Max'].default_value = 0.12; _nt.links.new(_sep.outputs['Z'], _b1.inputs['Value'])
_b2 = _nt.nodes.new('ShaderNodeMapRange'); _b2.inputs['From Min'].default_value = 0.6; _b2.inputs['From Max'].default_value = 0.3; _nt.links.new(_sep.outputs['Z'], _b2.inputs['Value'])
_m1 = _nt.nodes.new('ShaderNodeMath'); _m1.operation = 'MULTIPLY'; _nt.links.new(_cr.outputs[0], _m1.inputs[0]); _nt.links.new(_b1.outputs[0], _m1.inputs[1])
_m2 = _nt.nodes.new('ShaderNodeMath'); _m2.operation = 'MULTIPLY'; _nt.links.new(_m1.outputs[0], _m2.inputs[0]); _nt.links.new(_b2.outputs[0], _m2.inputs[1])
_m3 = _nt.nodes.new('ShaderNodeMath'); _m3.operation = 'MULTIPLY'; _nt.links.new(_m2.outputs[0], _m3.inputs[0]); _m3.inputs[1].default_value = 0.0
_cmix = _nt.nodes.new('ShaderNodeMix'); _cmix.data_type = 'RGBA'; _nt.links.new(_m3.outputs[0], _cmix.inputs['Factor'])
_nt.links.new(_ramp.outputs['Color'], _cmix.inputs[6]); _cmix.inputs[7].default_value = (1, 1, 1, 1)
_bg = _nt.nodes.new('ShaderNodeBackground'); _nt.links.new(_cmix.outputs[2], _bg.inputs['Color'])
_lp = _nt.nodes.new('ShaderNodeLightPath'); _amb = _nt.nodes.new('ShaderNodeBackground'); _mxw = _nt.nodes.new('ShaderNodeMixShader')
_nt.links.new(_ramp.outputs['Color'], _amb.inputs['Color'])
_nt.links.new(_lp.outputs['Is Camera Ray'], _mxw.inputs['Fac']); _nt.links.new(_amb.outputs[0], _mxw.inputs[1]); _nt.links.new(_bg.outputs[0], _mxw.inputs[2])
_out = _nt.nodes.new('ShaderNodeOutputWorld'); _nt.links.new(_mxw.outputs[0], _out.inputs[0])
_sun_d = bpy.data.lights.new('Sun', 'SUN'); _sun_d.angle = math.radians(3.0)
SUN = bpy.data.objects.new('Sun', _sun_d); link(SUN)
def sky(hor, zen, cam_k=1.0, amb_k=0.35, sun_e=4.0, sun_col='#FFE6C0', elev=48, az=-35, cloud=None):
    _ramp.color_ramp.elements[0].color = lin(hor); _ramp.color_ramp.elements[1].color = lin(zen)
    _m3.inputs[1].default_value = cloud[1] if cloud else 0.0
    if cloud: _cmix.inputs[7].default_value = lin(cloud[0])
    _bg.inputs['Strength'].default_value = cam_k; _amb.inputs['Strength'].default_value = amb_k
    _sun_d.energy = sun_e; _sun_d.color = lin(sun_col)[:3]
    SUN.rotation_euler = (math.radians(90 - elev), 0, math.radians(az))
camera()

# ---------------------------------------------------------------- materials
def tmat(name, path, rough=0.7, emit=0.08, rep=(1, 1), box=0.0, metal=0.0):
    """image material. box>0: box projection in object space (metres * box) for applied-scale meshes"""
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = img(path); tx.interpolation = 'Linear'
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    if box > 0:
        tx.projection = 'BOX'; tx.projection_blend = 0.15; nt.links.new(tc.outputs['Object'], mp.inputs[0]); mp.inputs['Scale'].default_value = (box, box, box)
    else:
        nt.links.new(tc.outputs['UV'], mp.inputs[0]); mp.inputs['Scale'].default_value = (rep[0], rep[1], 1)
    nt.links.new(mp.outputs[0], tx.inputs[0]); nt.links.new(tx.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    try: b.inputs['Specular IOR Level'].default_value = 0.3
    except Exception: pass
    if emit: nt.links.new(tx.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    MATS[name] = m; return m
def cmat(name, hexc, rough=0.6, emit=0.08, metal=0.0, glow=0.0):
    if name in MATS: return MATS[name]
    m = soft_mat(name, hexc, rough, 0.35, emit, metal=metal)
    bb = m.node_tree.nodes['Principled BSDF']
    if not bb.inputs['Emission Color'].links: bb.inputs['Emission Color'].default_value = lin(hexc)
    bb.inputs['Emission Strength'].default_value = glow if glow else emit
    return m
GOLD = cmat('goldm', '#E8A61C', 0.4, 0.3)

def rbox(name, size, loc, m, parent=None, rot=(0, 0, 0), bev=0.04):
    """box with real-size mesh (box texture projection works in metres)"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); link(o, parent)
    o.location = loc; o.rotation_euler = tuple(math.radians(a) for a in rot); me.materials.append(m)
    if bev > 0: md = o.modifiers.new('bv', 'BEVEL'); md.width = bev; md.segments = 2
    return o
def wedge(name, w, d, h, loc, m, rot=0):
    """gable roof prism: width w (x), depth d (y), height h"""
    bm = bmesh.new(); hw, hd = w / 2, d / 2
    v = [bm.verts.new(p) for p in [(-hw, -hd, 0), (hw, -hd, 0), (hw, hd, 0), (-hw, hd, 0), (-hw, -hd - 0.0, 0), (0, -hd, h), (0, hd, h)]]
    bm.faces.new((v[0], v[1], v[5])); bm.faces.new((v[2], v[3], v[6])); bm.faces.new((v[1], v[2], v[6], v[5])); bm.faces.new((v[3], v[0], v[5], v[6]))
    bm.faces.new((v[0], v[3], v[2], v[1]))
    bmesh.ops.delete(bm, geom=[v[4]], context='VERTS')
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); link(o)
    o.location = loc; o.rotation_euler = (0, 0, math.radians(rot)); me.materials.append(m); return o
def ball(name, r, loc, m, scale=(1, 1, 1), parent=None, seg=24):
    o = uvsphere(name, 1.0, seg, seg // 2, m, parent); o.location = loc; o.scale = (r * scale[0], r * scale[1], r * scale[2]); return o
def cylr(name, r, h, loc, m, parent=None, r2=None, seg=24, rot=(0, 0, 0)):
    prof = [(r, 0), (r2 if r2 is not None else r, h)]
    o = lathe(name, prof, seg, m, parent); o.location = loc; o.rotation_euler = tuple(math.radians(a) for a in rot); return o
def lump(o, s=0.08, sc=0.3):
    d = o.modifiers.new('lump', 'DISPLACE'); tx = bpy.data.textures.new(o.name + '_t', 'CLOUDS'); tx.noise_scale = sc; d.texture = tx; d.strength = s
def plight(name, loc, col, e, r=0.1):
    ld = bpy.data.lights.new(name, 'POINT'); ld.energy = e; ld.color = lin(col)[:3]; ld.shadow_soft_size = r
    o = bpy.data.objects.new(name, ld); link(o); o.location = loc; return o
def flame(name, loc, s=1.0):
    fm = cmat('flame', '#FFB23A', 0.5, 0.0, glow=0.0)
    fm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 6.0
    o = ball(name, 0.05 * s, loc, fm, (0.7, 0.7, 1.4)); return o
