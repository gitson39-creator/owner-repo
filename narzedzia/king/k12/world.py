# ===================================================================== K12 TURTLE HOUSE — world (KING style)
K12 = KR + 'k12/'; TX = K12 + 'tex/'; FC = K12 + 'faces/'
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

# ===================================================================== SET 1: FORTUNE TENT (origin)
T0 = Vector((0, 0, 0))
tent_m = tmat('tent', TX + 'tent.png', 0.8, 0.12, rep=(8, 1.5))
rug_m = tmat('rug', TX + 'rug.png', 0.85, 0.08)
o = rbox('tfloor', (9, 9, 0.1), (0, 0, -0.05), tmat('tilesm', TX + 'tiles.png', 0.6, 0.08, box=0.7), bev=0)
o = plane('trug', 4.2, 6.0, (0, -0.4, 0.005), rug_m)
o = lathe('twall', [(3.4, 0), (3.4, 3.0), (3.2, 3.2)], 48, tent_m);
o = lathe('troof', [(3.25, 3.15), (1.6, 4.3), (0.05, 5.0)], 48, tmat('tent2', TX + 'tent.png', 0.8, 0.10, rep=(8, 1)))
for k in range(12):   # gold rope swags along the wall top
    a = 2 * math.pi * k / 12; ball('swag', 0.12, (3.25 * math.cos(a), 3.25 * math.sin(a), 3.05), GOLD)
tcl = tmat('tcloth', TX + 'tcloth.png', 0.8, 0.1)
TABLE = cylr('table', 0.62, 0.78, (0, 0.35, 0), tmat('tclbox', TX + 'tcloth.png', 0.8, 0.1, box=2.2), r2=0.66)
cylr('tabtop', 0.70, 0.04, (0, 0.35, 0.78), tmat('tabtopm', TX + 'rug.png', 0.8, 0.05))
cylr('tabrim', 0.72, 0.025, (0, 0.35, 0.765), GOLD)
cylr('ballstand', 0.12, 0.08, (0, 0.35, 0.82), GOLD, r2=0.07)
orbm = bpy.data.materials.new('orb'); orbm.use_nodes = True; _b = orbm.node_tree.nodes['Principled BSDF']
_b.inputs['Base Color'].default_value = lin('#B48CFF'); _b.inputs['Emission Color'].default_value = lin('#9F6BFF'); _b.inputs['Emission Strength'].default_value = 1.2
_b.inputs['Roughness'].default_value = 0.05; _b.inputs['Coat Weight'].default_value = 1.0
ORB = ball('orb', 0.2, (0, 0.35, 1.04), orbm, seg=32)
ORBL = plight('orbL', (0, 0.35, 1.05), '#A070FF', 45, 0.15)
for k, (x, y) in enumerate([(-0.45, 0.6), (0.5, 0.65), (-0.55, 0.05), (0.55, 0.1)]):
    cylr('candle', 0.035, 0.16 + 0.05 * (k % 2), (x, 0.35 + y - 0.3, 0.82), cmat('wax', '#F6EAD0', 0.6, 0.15))
    flame('fl', (x, 0.35 + y - 0.3, 0.82 + 0.2 + 0.05 * (k % 2)))
plight('candL1', (-0.5, 0.4, 1.1), '#FFA040', 25); plight('candL2', (0.5, 0.5, 1.1), '#FFA040', 25)
for k in range(5):   # hanging lanterns
    a = 2 * math.pi * k / 5 + 0.4; p = (2.3 * math.cos(a), 2.3 * math.sin(a), 2.55)
    cylr('chain', 0.008, 0.6, (p[0], p[1], p[2] + 0.15), GOLD)
    lm = cmat('lantern', '#FFC24A', 0.4, 0.0); lm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3.0
    ball('lantern', 0.14, p, lm, (1, 1, 1.25)); plight('lanL', p, '#FFB040', 30, 0.2)
for k, (x, y, c) in enumerate([(-2.2, 1.6, '#E2A01A'), (-1.6, 2.2, '#9D0D3A'), (2.1, 1.8, '#2E9C96'), (1.5, 2.4, '#E2A01A'), (-2.6, -1.0, '#6C117F'), (2.5, -1.4, '#9D0D3A')]):
    ball('cush', 0.42, (x, y, 0.16), cmat('cush%d' % k, c, 0.7, 0.1), (1, 1, 0.4))
# shelf with jars + skull-free mystic props
rbox('shelf', (1.6, 0.35, 0.06), (-1.8, 2.6, 1.3), cmat('wood', '#7A4A2A', 0.7, 0.08), rot=(0, 0, 35))
rbox('shelf2', (1.6, 0.35, 0.06), (-1.8, 2.6, 1.8), bpy.data.materials['wood'], rot=(0, 0, 35))
for k in range(8):
    c = ['#2E9C96', '#E2A01A', '#C8343A', '#7A3FA0'][k % 4]; z = 1.33 if k < 4 else 1.83
    ball('jar', 0.1 + 0.03 * (k % 3), (-2.3 + 0.32 * (k % 4) * 0.82, 2.6 + 0.32 * (k % 4) * 0.57 - 0.25, z + 0.12), cmat('jar%d' % (k % 4), c, 0.25, 0.15), (1, 1, 1.3))
# entrance curtains (front, behind camera side in wide shots)
for sx in (-1, 1):
    o = plane('curt', 1.6, 3.0, (sx * 1.0, -3.25, 1.5), tent_m, rot=(math.radians(90), 0, math.radians(sx * 8)))
for k in range(14):      # floor candles + brass pots around the wall
    a = 2 * math.pi * k / 14 + 0.2; p = (2.8 * math.cos(a), 2.8 * math.sin(a), 0)
    if k % 2: cylr('fcand', 0.05, 0.3 + 0.1 * (k % 3), p, cmat('wax', '#F6EAD0', 0.6, 0.15)); flame('ffl', (p[0], p[1], 0.38 + 0.1 * (k % 3)), 1.2)
    else: o = ball('pot', 0.2, (p[0], p[1], 0.18), GOLD, (1, 1, 0.9), seg=12); add_ink(o, 0.012)
for k in range(10):      # gold chains of beads hanging from the roof
    a = 2 * math.pi * k / 10; r0 = 2.6
    for j in range(7): ball('bead', 0.045, (r0 * math.cos(a), r0 * math.sin(a), 3.1 - 0.12 * j), cmat('bead%d' % (k % 3), ['#E8A61C', '#D81030', '#20A060'][k % 3], 0.4, 0.4), seg=8)
pouf_m = cmat('poufm', '#E2A01A', 0.7, 0.1)
for (x, y) in ((0, 1.3), (0, -0.62)): o = ball('pouf', 0.36, (x, y, 0.1), pouf_m, (1, 1, 0.42)); add_ink(o, 0.015)
FT = KChar('ft', FC + 'ft_atlas.png', (0, 1.25, 0), H=1.45, skin='#F0A85A', cloth_tex=FC + 'ft_cloth.png', sleeve='#1E3A1E', girth=1.15, skirt=0.2, hair='hood', hairc='#1E3A1E', expr='mystic')
for sx in (-1, 1):   # big gold hoop earrings
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.12, major_segments=24, minor_segments=6); e = bpy.context.object
    e.parent = FT.headr; e.location = (sx * FT.R * 1.0, 0, -FT.R * 0.45); e.scale = (FT.R * 0.22,) * 3; e.rotation_euler = (0, math.radians(90), 0); e.data.materials.append(GOLD); add_ink(e, FT.R * 0.05)
ld = bpy.data.lights.new('tentFill', 'AREA'); ld.energy = 260; ld.size = 4.0; ld.color = lin('#B060FF')[:3]
TFILL = bpy.data.objects.new('tentFill', ld); link(TFILL); TFILL.location = (-2.2, -2.4, 3.2); TFILL.rotation_euler = (math.radians(50), 0, math.radians(-40))
VISION = empty('vision', PARK)
rbox('vhouse', (0.1, 0.09, 0.08), (0, 0, 0.04), cmat('vwall', '#F2E6D0', 0.6, 0.6), VISION, bev=0.005)
_vr = wedge('vroof', 0.12, 0.11, 0.05, (0, 0, 0), cmat('vroofm', '#E0402A', 0.6, 0.6)); _vr.parent = VISION; _vr.location = (0, 0, 0.08)
VHEAD = ball('vhead', 0.035, (0, 0, -0.06), cmat('vheadm', '#F2BD6F', 0.6, 0.6), parent=VISION)

# ===================================================================== characters: Aeschylus young/old, friends
AESY = KChar('aesY', FC + 'aesY_atlas.png', PARK, H=1.6, skin='#F5C766', cloth_tex=FC + 'aes_cloth.png', sleeve='#F4EFE2', skirt=0.12, hair='cap', hairc='#1A1010', hat='wreath', expr='neutral')
AESO = KChar('aes', FC + 'aes_atlas.png', PARK, H=1.55, skin='#F5C766', cloth_tex=FC + 'aeso_cloth.png', sleeve='#6C117F', legc='#6C117F', skirt=0.12, hair='fringe', hairc='#F4F2EC', beard='long', beardc='#F6F4EE', hat='wreath', expr='calm')
_lm = cmat('laurel', '#7A9A2E', 0.7, 0.3)
for k in range(16):      # gold-green laurel leaves on the old man's band
    a = 2 * math.pi * k / 16; lf = ball('laurel', 1.0, (AESO.R * 0.88 * math.cos(a), AESO.R * 0.84 * math.sin(a), AESO.R * 0.58), _lm, (AESO.R * 0.07, AESO.R * 0.07, AESO.R * 0.16), AESO.headr, seg=8)
    lf.rotation_euler = (0, math.radians(40), a)
FR1 = KChar('fr1', FC + 'fr1_atlas.png', PARK, H=1.55, cloth_tex=FC + 'fr1_cloth.png', skirt=0.1, hair='cap', hairc='#2A1A14', expr='laugh')
FR2 = KChar('fr2', FC + 'fr2_atlas.png', PARK, H=1.65, cloth_tex=FC + 'fr2_cloth.png', girth=1.2, belly=0.4, skirt=0.1, hair='cap', hairc='#6A3A1E', beard='short', beardc='#6A3A1E', hat='wreath', expr='laugh')
# shiny bald head: a little extra specular on the head material (the "looks like a rock" gag)
for C in (AESO,):
    C.headm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.42
    C.headm.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0.5
SCROLL = rbox('scroll', (0.32, 0.02, 0.22), PARK, tmat('scrollm', TX + 'scroll.png', 0.8, 0.12), bev=0.005)
for sx in (-1, 1): cylr('scrollr', 0.025, 0.26, (sx * 0.16, 0, -0.13), cmat('scrollw', '#D9B878', 0.6), SCROLL)
QUILL = cylr('quill', 0.008, 0.28, PARK, cmat('quillm', '#F4F2EC', 0.6, 0.1), r2=0.03)
BUNDLE = ball('bundle', 0.15, PARK, cmat('bundlem', '#C8343A', 0.8, 0.1)); add_ink(BUNDLE, 0.012)
STICK = cylr('stick', 0.02, 1.1, (0, 0, 0), bpy.data.materials['wood'], BUNDLE); STICK.rotation_euler = (math.radians(130), 0, 0)
OLIVE_BOWL = cylr('obowl', 0.16, 0.08, PARK, cmat('bowlm', '#C9572B', 0.6, 0.1), r2=0.2)
for k in range(7): ball('olive', 0.035, (0.08 * math.cos(k), 0.08 * math.sin(k), 0.09), cmat('olivem', '#3A4A14', 0.3, 0.05), (1, 1, 1.3), OLIVE_BOWL)
add_ink(OLIVE_BOWL, 0.01)

# ===================================================================== SET 2: ATHENS STREET (x=100)
A0 = Vector((100, 0, 0))
st_m = tmat('street', TX + 'street.png', 0.85, 0.06, box=0.42)
ww_m = tmat('whitewall', TX + 'whitewall.png', 0.85, 0.08, box=0.5 * float(os.environ.get('WALLK', '1.0')))
ss_m = tmat('sandstone', TX + 'sandstone.png', 0.85, 0.08, box=0.55 * float(os.environ.get('WALLK', '1.0')))
roof_m = tmat('roof', TX + 'roof.png', 0.75, 0.08, box=0.9)
rbox('astreet', (14, 80, 0.2), A0 + Vector((0, 10, -0.1)), st_m, bev=0)
HOUSES = []
door_m = cmat('door', '#5A2E1A', 0.7, 0.06); doorglow_m = cmat('doorglow', '#FFB050', 0.5, 0.0, glow=4.0); win_m = cmat('win', '#FFB040', 0.5, 0.0, glow=2.5); shut_m = cmat('shut', '#9D0D3A', 0.6, 0.1)
for side in (-1, 1):
    y = -12
    for k in range(9):
        w = 4.2 + (k * 0.7) % 1.5; h = 3.2 + (k * 1.3) % 1.6; d = 5.0
        x = A0.x + side * (4.2 + d / 2); c = Vector((x, y + w / 2, 0))
        m = ww_m if (k + (side > 0)) % 3 else ss_m
        hb = rbox('house', (d, w, h), c + Vector((0, 0, h / 2)), m, bev=0.06)
        rf = wedge('roofw', d + 0.5, w + 0.4, 1.2, c + Vector((0, 0, h)), roof_m, rot=0); rf.rotation_euler = (0, 0, math.radians(90)); rf.scale = (1, 1, 1)
        rf.location = c + Vector((0, 0, h)); rf.rotation_euler = (0, 0, 0)
        fx = x - side * d / 2
        dr = rbox('door', (0.12, 1.0, 2.0), Vector((fx - side * 0.04, y + w / 2, 1.0)), door_m, bev=0.02)
        for wy in (-1.3, 1.3):
            rbox('win', (0.1, 0.7, 0.8), Vector((fx - side * 0.04, y + w / 2 + wy, 2.1)), win_m, bev=0.02)
            for s2 in (-1, 1): rbox('shutter', (0.08, 0.36, 0.84), Vector((fx - side * 0.06, y + w / 2 + wy + s2 * 0.55, 2.1)), shut_m, bev=0.01)
        pot = cylr('pot', 0.25, 0.45, Vector((fx - side * 0.5, y + w / 2 + 0.85, 0)), cmat('potm', '#C9572B', 0.6, 0.1), r2=0.32)
        ball('bush', 0.38, Vector((fx - side * 0.5, y + w / 2 + 0.85, 0.75)), cmat('bushm', '#3F9A2E', 0.7, 0.1), (1, 1, 0.9))
        for f in range(4): ball('flower', 0.07, Vector((fx - side * 0.5 + 0.2 * math.cos(f * 1.6), y + w / 2 + 0.85 + 0.2 * math.sin(f * 1.6), 0.95)), cmat('flowm%d' % (f % 2), ['#FF5E8A', '#FFD84A'][f % 2], 0.5, 0.2))
        HOUSES.append(dict(body=hb, roof=rf, side=side, c=c.copy(), h=h, door=dr)); y += w + 0.3
# Aeschylus' house: lit doorway (night) on the left, k=3
AH = HOUSES[3]; AH_DOOR = AH['door']; AH_DOOR.location.z = 1.0
AHL = plight('ahL', AH['c'] + Vector((2.2, 0, 1.4)), '#FFB050', 0, 0.3)
# temple on the hill at the end of the street
TP0 = A0 + Vector((0, 52, 4))
rbox('acro', (40, 30, 8), TP0 + Vector((0, 6, -4.2)), ss_m, bev=0.5)
rbox('stylob', (16, 9, 0.8), TP0 + Vector((0, 0, 0.4)), cmat('marble', '#F2EAD8', 0.6, 0.1))
col_m = tmat('column', TX + 'column.png', 0.6, 0.1, rep=(3, 1))
for i in range(8):
    for j in (0, 1):
        cylr('tcol', 0.42, 5.0, TP0 + Vector((-7 + 2 * i, -4 + 8 * j, 0.8)), col_m, r2=0.36, seg=16)
rbox('archi', (16.4, 9.4, 0.9), TP0 + Vector((0, 0, 6.25)), bpy.data.materials['marble'])
pd = wedge('ped', 9.6, 16.6, 1.8, TP0 + Vector((0, 0, 6.7)), roof_m); pd.rotation_euler = (0, 0, math.radians(90))
# street torches / lamps
TORCHES = []
for k, (sx, yy) in enumerate([(-1, -6), (1, 0), (-1, 8), (1, 14)]):
    p = A0 + Vector((sx * 3.6, yy, 0)); cylr('tpost', 0.06, 2.2, p, bpy.data.materials['wood'])
    cylr('tbowl', 0.2, 0.22, p + Vector((0, 0, 2.2)), GOLD, r2=0.28); f = flame('tfl', p + Vector((0, 0, 2.62)), 3.5)
    L = plight('torchL', p + Vector((0, 0, 2.8)), '#FFC24A', 0, 0.3); TORCHES.append((f, L))
# ---- dense KING-style dressing: bunting, garlands, lanterns, amphoras, market stall, banners
BUNT = ['#E8343A', '#FFC93A', '#2F8FE0', '#3EB04A', '#C04AD0', '#FF7A2A']
def bunting(p0, p1, n=14, sag=0.6, size=0.32, seed=0):
    _r = random.Random(seed)
    cv = bpy.data.curves.new('bunt', 'CURVE'); cv.dimensions = '3D'; cv.bevel_depth = 0.012
    sp = cv.splines.new('POLY'); sp.points.add(16)
    for i in range(17):
        u = i / 16; q = Vector(p0).lerp(Vector(p1), u); q.z -= sag * 4 * u * (1 - u); sp.points[i].co = (q.x, q.y, q.z, 1)
    o = bpy.data.objects.new('buntl', cv); link(o); cv.materials.append(cmat('rope', '#3A2A1E', 0.8, 0.05))
    for i in range(1, n):
        u = i / n; q = Vector(p0).lerp(Vector(p1), u); q.z -= sag * 4 * u * (1 - u)
        f = wedge('flag', size * 0.9, 0.02, size, q + Vector((0, 0, -size)), cmat('bunt%d' % (i % 6), BUNT[(i + seed) % 6], 0.6, 0.18))
        f.rotation_euler = (math.radians(180), 0, math.atan2(Vector(p1).y - Vector(p0).y, Vector(p1).x - Vector(p0).x)); f.location = q
def lantern(p, col):
    cylr('lanstr', 0.01, 0.4, p + Vector((0, 0, 0.0)), bpy.data.materials['rope'])
    b = ball('lantern', 0.17, p + Vector((0, 0, -0.12)), cmat('lan_' + col, col, 0.4, 0.0, glow=1.6), (1, 1, 1.25), seg=16)
def amphora(p, col='#C9572B', s=1.0):
    m = cmat('amph_' + col, col, 0.55, 0.1)
    b = ball('amph', 0.22 * s, p + Vector((0, 0, 0.32 * s)), m, (1, 1, 1.45)); add_ink(b, 0.012)
    cylr('amphn', 0.07 * s, 0.22 * s, p + Vector((0, 0, 0.6 * s)), m, r2=0.1 * s)
    rbox('amphband', (0.33 * s, 0.33 * s, 0.05 * s), p + Vector((0, 0, 0.36 * s)), cmat('amphb', '#1A1414', 0.6, 0.05), bev=0.02)
for k in range(7):
    y = -10 + 6.0 * k
    bunting(A0 + Vector((-4.0, y, 4.1)), A0 + Vector((4.0, y + 1.5, 4.0)), 12, 0.7, 0.34, k)
    for j in range(5): lantern(A0 + Vector((-3 + 1.5 * j, y + 0.4 + 0.3 * j, 3.6 - 0.35 * math.sin(j * 0.8))), BUNT[(j + k) % 6])
_ra = random.Random(5)
for side in (-1, 1):
    for k in range(16):
        x = A0.x + side * 3.65; y = -11 + 3.6 * k + _ra.uniform(-0.5, 0.5)
        amphora(Vector((x - side * _ra.uniform(0, 0.25), y, 0)), _ra.choice(['#C9572B', '#D9822B', '#2F6FC0', '#B8402A']), _ra.uniform(0.8, 1.25))
        if k % 3 == 0:  # coloured cloth banner hanging from the wall
            rbox('wban', (0.04, 0.8, 1.5), Vector((x + side * 0.02, y + 1.2, 2.7)), cmat('wban%d' % (k % 4), ['#C8343A', '#2F6FC0', '#E0B030', '#7A3FA0'][k % 4], 0.7, 0.15), bev=0.01)
# market stall with striped awning + fruit
def stall(p, yaw, ca, cb):
    r = empty('stall', p); r.rotation_euler = (0, 0, math.radians(yaw))
    rbox('stab', (1.8, 0.8, 0.9), (0, 0, 0.45), bpy.data.materials['wood'], r)
    for i in range(6):
        rbox('awn', (0.3, 1.1, 0.05), (-0.75 + 0.3 * i, -0.25, 2.05), cmat('awn' + (ca if i % 2 else cb), ca if i % 2 else cb, 0.7, 0.12), r, rot=(math.radians(-18), 0, 0))
    for sx in (-1, 1): cylr('spost', 0.04, 2.1, (sx * 0.85, 0.3, 0), bpy.data.materials['wood'], r)
    _rf = random.Random(int(p.y * 10))
    for i in range(14):
        ball('fruit', 0.09, (-0.7 + 0.1 * i, -0.15 + 0.1 * (i % 3), 0.98), cmat('fr' + ['#FF8A1A', '#E8343A', '#FFD23A', '#7AC23A'][i % 4], ['#FF8A1A', '#E8343A', '#FFD23A', '#7AC23A'][i % 4], 0.45, 0.15), parent=r)
    return r
stall(A0 + Vector((-2.6, 3.0, 0)), 90, '#E8343A', '#FFF4E0'); stall(A0 + Vector((2.6, 9.0, 0)), -90, '#2F8FE0', '#FFF4E0')
stall(A0 + Vector((-2.6, -4.0, 0)), 90, '#3EB04A', '#FFE14A'); stall(A0 + Vector((2.6, 18.0, 0)), -90, '#C04AD0', '#FFF4E0')
# moon + stars (night)
moonm = cmat('moonm', '#FFF8E0', 0.5, 0.0); moonm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3.0
MOON = ball('moon', 6, PARK, moonm, seg=32)
starm = cmat('starm', '#FFFFFF', 0.5, 0.0); starm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 4.0
STARS = empty('STARS', PARK)
_rs = random.Random(11)
for k in range(140):
    a = _rs.uniform(0, 2 * math.pi); e = _rs.uniform(0.15, 1.3); r = 180
    ball('star', _rs.uniform(0.25, 0.6), (r * math.cos(e) * math.cos(a), r * math.cos(e) * math.sin(a), r * math.sin(e)), starm, parent=STARS, seg=8)

# ---------------------------------------------------------------- lightweight crowd person (theatre, earthquake)
_crowd_head = None
def crowd_person(name, loc, cloth, hairc='#2A1A14', H=1.45, yaw=180, parent=None):
    global _crowd_head
    if _crowd_head is None: _crowd_head = head_mat('crowd_head', '#F5C766', FC + 'crowd_atlas.png')
    root = empty(name, loc, parent); root.rotation_euler = (0, 0, math.radians(yaw)); R = H / 6.6
    cm = soft_mat('cl_' + cloth, '#FFFFFF', 0.7, 0.25, 0.1, tex=FC + cloth + '.png')
    tor = lathe(name + 't', [(R * 0.95, 0), (R * 1.0, R * 0.6), (R * 0.85, R * 1.3), (R * 0.4, R * 1.6), (R * 0.2, R * 1.65)], 20, cm, root)
    hd = uvsphere(name + 'h', 1.0, 24, 12, _crowd_head, root); hd.location = (0, 0, R * 2.35); hd.scale = (R * 1.02, R * 0.96, R * 0.98)
    hm = soft_mat('ch_' + hairc, hairc, 0.6, 0.3, 0.06)
    hr = uvsphere(name + 'hr', 1.0, 20, 10, hm, root); hr.location = (0, R * 0.18, R * 2.52); hr.scale = (R * 1.1, R * 1.06, R * 0.92)
    arms = []
    for sx in (-1, 1):
        sh = empty(name + 'sh', (sx * R * 0.9, 0, R * 1.3), root); a = capsule(name + 'a', R * 0.13, R * 1.0, soft_mat('crowd_skin', '#F5C766', 0.5, 0.35, 0.12), sh); arms.append(sh)
    bpy.context.view_layer.update()
    for o in (tor, hd, hr): add_ink(o, R * 0.08)
    return dict(root=root, arms=arms, R=R)
CLOTHS = ['crowd_C8343A', 'crowd_2F6FC0', 'crowd_7A3FA0', 'crowd_3E9A4A', 'crowd_E0B030']
HAIRS = ['#2A1A14', '#6A3A1E', '#1A1414', '#B8762A']

# ===================================================================== SET 3: THEATRE (x=200)
TH0 = Vector((200, 0, 0))
th_m = tmat('theatre', TX + 'theatre.png', 0.85, 0.08, box=0.55 * float(os.environ.get('WALLK', '1.0')))
rbox('thground', (60, 60, 0.2), TH0 + Vector((0, 0, -0.1)), tmat('thdirt', TX + 'street.png', 0.9, 0.06, box=0.2), bev=0)
cylr('orch', 6.0, 0.05, TH0, tmat('orchm', TX + 'tiles2.png', 0.6, 0.08, box=0.6), seg=48)
def ring_step(name, r0, r1, z, h, a0, a1, m, seg=40):
    bm = bmesh.new(); verts = []
    for i in range(seg + 1):
        a = math.radians(a0 + (a1 - a0) * i / seg)
        verts.append([bm.verts.new((r * math.cos(a), r * math.sin(a), zz)) for (r, zz) in ((r0, z), (r0, z + h), (r1, z + h), (r1, z))])
    for i in range(seg):
        A, B = verts[i], verts[i + 1]
        for k in range(3): bm.faces.new((A[k], B[k], B[k + 1], A[k + 1]))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); link(o); me.materials.append(m); return o
TIERS = []
for k in range(9):
    o = ring_step('tier', 7.0 + 1.0 * k, 7.0 + 1.0 * (k + 1), 0.45 * k, 0.45, 20, 160, ss_m); o.location = TH0; TIERS.append(o)
CROWD = []
_rc = random.Random(3)
for k in range(1, 7):
    r = 7.0 + 1.0 * k + 0.45
    for j in range(16):
        a = math.radians(32 + 116 * (j + 0.5 * (k % 2)) / 16)
        if 78 < math.degrees(a) < 102 and k < 3: continue
        p = TH0 + Vector((r * math.cos(a), r * math.sin(a), 0.45 * (k + 1)))
        CROWD.append(crowd_person('cr', p, _rc.choice(CLOTHS), _rc.choice(HAIRS), H=1.35, yaw=math.degrees(a) - 90))
# stage building (skene) with columns + banners behind the orchestra (towards -y)
SK0 = TH0 + Vector((0, -7.5, 0))
rbox('skene', (16, 2.5, 5), SK0 + Vector((0, -1.2, 2.5)), ww_m, bev=0.1)
rbox('stage', (14, 3.5, 1.0), SK0 + Vector((0, 1.0, 0.5)), cmat('stagewood', '#8A5A32', 0.7, 0.08), bev=0.05)
for i in range(6): cylr('skcol', 0.3, 4.0, SK0 + Vector((-6.5 + 2.6 * i, 0.3, 1.0)), col_m, r2=0.27, seg=16)
ban_m = tmat('banner', TX + 'banner.png', 0.8, 0.15)
for i in range(3): plane('banner', 1.4, 2.8, SK0 + Vector((-5 + 5 * i, 0.05, 3.2)), ban_m, rot=(math.radians(90), 0, 0))
def torch(p, s=1.0, e=180, name='thT'):
    cylr(name + 'p', 0.05 * s, 1.6 * s, p, bpy.data.materials['wood']); cylr(name + 'b', 0.14 * s, 0.18 * s, p + Vector((0, 0, 1.6 * s)), GOLD, r2=0.2 * s)
    f = flame(name + 'f', p + Vector((0, 0, 1.92 * s)), 3.0 * s); L = plight(name + 'L', p + Vector((0, 0, 2.1 * s)), '#FFC24A', e, 0.25); return f, L
TH_TORCH = []
for k in range(11):
    a = math.radians(22 + 136 * k / 10); r = 16.4
    TH_TORCH.append(torch(TH0 + Vector((r * math.cos(a), r * math.sin(a), 4.05)), 1.0, 260))
for x in (-6.8, -2.3, 2.3, 6.8): TH_TORCH.append(torch(SK0 + Vector((x, 2.6, 1.0)), 1.0, 160))
for x in (-4.0, 4.0): TH_TORCH.append(torch(TH0 + Vector((x, 2.8, 0)), 1.1, 200))
def crown(C, n=8):
    cm = GOLD; r0 = C.R * 0.86; z0 = C.R * 0.55
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.13, major_segments=40, minor_segments=8); t = bpy.context.object
    t.parent = C.headr; t.location = (0, 0, z0); t.scale = (r0, r0 * 0.95, r0); t.data.materials.append(cm); add_ink(t, C.R * 0.04)
    for k in range(n):
        a = 2 * math.pi * k / n; sp = lathe('cspike', [(C.R * 0.11, 0), (C.R * 0.02, C.R * 0.5)], 8, cm, C.headr)
        sp.location = (r0 * math.cos(a), r0 * 0.95 * math.sin(a), z0); sp.rotation_euler = (math.radians(-12 * math.sin(a)), math.radians(12 * math.cos(a)), 0); add_ink(sp, C.R * 0.03)
        ball('ctip', C.R * 0.06, (r0 * 1.05 * math.cos(a), r0 * math.sin(a), z0 + C.R * 0.5), cm, parent=C.headr, seg=8)
        ball('cgem', C.R * 0.07, (r0 * 1.12 * math.cos(a), r0 * 1.07 * math.sin(a), z0), cmat('gem%d' % (k % 3), ['#D81030', '#20A060', '#2060E0'][k % 3], 0.3, 0.6), (1, 1, 1.2), C.headr, seg=8)
KINGS = []
for k, (at, ct, hc, dx) in enumerate([('fr2', 'king_cloth', '#1A1010', -2.4), ('crowd', 'king2_cloth', '#2A1410', 0.0), ('fr1', 'king_cloth', '#1A1010', 2.4)]):
    C = KChar('king%d' % k, FC + at + '_atlas.png', TH0 + Vector((dx, 1.2 + 0.4 * (k == 1), 0.5)), H=1.6, skin='#F5C766', cloth_tex=FC + ct + '.png', sleeve='#6C117F', legc='#6C117F',
              girth=1.15, skirt=0.12, hair='cap', hairc=hc, beard='short', beardc=hc, expr='happy')
    crown(C, 8 + (k == 1)); KINGS.append(C)
    tp = TH0 + Vector((dx, 1.55 + 0.4 * (k == 1), 0))
    rbox('throne', (1.0, 0.8, 0.5), tp + Vector((0, -0.1, 0.25)), GOLD, bev=0.06); rbox('throneb', (1.1, 0.18, 1.9), tp + Vector((0, 0.32, 0.95)), GOLD, bev=0.08)
    rbox('thronec', (0.9, 0.7, 0.08), tp + Vector((0, -0.1, 0.53)), cmat('velvet', '#9D0D3A', 0.8, 0.12), bev=0.03)
    for sx in (-1, 1): ball('throneball', 0.11, tp + Vector((sx * 0.5, 0.32, 1.95)), GOLD, seg=10)
def kings_pose(t, expr=None):
    for k, C in enumerate(KINGS):
        C.pose(TH0 + Vector((-2.4 + 2.4 * k, 1.1 + 0.4 * (k == 1), 0.02)), 0, t + k, sit=1.0, armL=(55, 12, 40), armR=(55, 12, 40))
        if expr: C.set_expr(expr if isinstance(expr, str) else expr[k])


# ===================================================================== SET 4: FIELD + OLIVE TREE (x=300)
F0 = Vector((300, 0, 0))
grass_m = tmat('grass', TX + 'grass.png', 0.9, 0.08, box=0.4)
rbox('field', (120, 120, 0.2), F0 + Vector((0, 20, -0.1)), grass_m, bev=0)
for k, (x, y, s) in enumerate([(-30, 60, 22), (25, 70, 28), (60, 40, 20), (-60, 30, 18), (5, 90, 30)]):
    h = ball('hill', s, F0 + Vector((x, y, -s * 0.72)), cmat('hillm%d' % (k % 2), ['#4FA83A', '#62BC45'][k % 2], 0.9, 0.12))
bark_m = tmat('bark', TX + 'bark.png', 0.85, 0.08, rep=(2, 1))
TREE0 = F0 + Vector((0.8, 1.6, 0))
for k, (dx, dy, tilt) in enumerate([(0, 0, 0), (0.15, 0.1, 25), (-0.2, 0.05, -28)]):
    tr = cylr('trunk', 0.34 - 0.08 * (k > 0), 2.4 - 0.4 * (k > 0), TREE0 + Vector((dx, dy, 0 if k == 0 else 1.5)), bark_m, r2=0.18, seg=16)
    tr.rotation_euler = (0, math.radians(tilt), 0); add_ink(tr, 0.02)
leaf_ms = [cmat('leaf%d' % i, c, 0.75, 0.1) for i, c in enumerate(['#5E8A2E', '#7AA23A', '#4E7A26'])]
_rl = random.Random(4)
for k in range(16):
    a = _rl.uniform(0, 2 * math.pi); r = _rl.uniform(0.3, 1.9)
    b = ball('canopy', _rl.uniform(0.7, 1.1), TREE0 + Vector((r * math.cos(a), r * math.sin(a) * 0.8, 2.9 + _rl.uniform(-0.3, 0.8))), leaf_ms[k % 3], (1, 1, 0.75)); lump(b, 0.18, 0.4)
for k in range(30):
    a = _rl.uniform(0, 2 * math.pi); r = _rl.uniform(0.6, 2.4)
    ball('olivef', 0.06, TREE0 + Vector((r * math.cos(a), r * math.sin(a) * 0.8 - 0.4, 2.4 + _rl.uniform(0, 1.1))), bpy.data.materials['olivem'], (1, 1, 1.3))
for k, (x, y) in enumerate([(-3, 3), (3.5, 2.5), (-1.8, -2.8), (5, -1), (-6, 6)]):
    rk = ball('frock', 0.45 + 0.2 * (k % 2), F0 + Vector((x, y, 0.1)), cmat('rockm', '#9A9AA8', 0.8, 0.08), (1.3, 1, 0.7)); lump(rk, 0.12, 0.5)
for k in range(14):   # wooden fence
    cylr('fpost', 0.06, 1.0, F0 + Vector((-8 + 1.3 * k, 6.5, 0)), bpy.data.materials['wood'])
rbox('frail', (18, 0.06, 0.1), F0 + Vector((0.5, 6.5, 0.75)), bpy.data.materials['wood'], bev=0.01)
for k in range(6):   # distant Athens houses on the horizon
    rbox('fcity', (3, 3, 2 + k % 3), F0 + Vector((-25 + 9 * k, 48, 1)), ww_m, bev=0.1)
BEDROLL = rbox('bedroll', (0.8, 1.9, 0.12), PARK, cmat('bedm', '#9D0D3A', 0.8, 0.1), bev=0.05)
CF0 = F0 + Vector((0.95, -0.55, 0))
for k in range(5):
    lg = cylr('log', 0.06, 0.7, CF0 + Vector((0.3 * math.cos(k * 1.26), 0.3 * math.sin(k * 1.26), 0.05)), bark_m, seg=10); lg.rotation_euler = (math.radians(75), 0, k * 1.26 + math.pi / 2)
for k in range(8): ball('cfstone', 0.12, CF0 + Vector((0.5 * math.cos(k * 0.785), 0.5 * math.sin(k * 0.785), 0.05)), cmat('rockm', '#9A9AA8', 0.8, 0.08), (1.2, 1, 0.7), seg=10)
CFIRE = [flame('cff', CF0 + Vector((0.1 * math.cos(k * 2.1), 0.1 * math.sin(k * 2.1), 0.18 + 0.05 * k)), 4.5 - k) for k in range(3)]
CFS = [f.scale.copy() for f in CFIRE]
CFL = plight('cfL', CF0 + Vector((0, 0, 0.6)), '#FFB838', 0, 0.3)
embm = cmat('ember', '#FFB040', 0.5, 0.0, glow=8.0)
EMBERS = [ball('ember', 0.012, PARK, embm, seg=6) for k in range(24)]
def campfire(on, t=0.0, c=None):
    c = c or CF0; CFL.data.energy = (380 + 60 * math.sin(t * 17) + 40 * math.sin(t * 29)) if on else 0
    for i, f in enumerate(CFIRE):
        f.location = (c + Vector((0.1 * math.cos(i * 2.1), 0.1 * math.sin(i * 2.1), 0.18 + 0.05 * i))) if on else PARK
        bs = CFS[i]; f.scale = (bs.x, bs.y, bs.z * (1 + 0.2 * math.sin(t * 13 + i * 2)))
    for i, e in enumerate(EMBERS):
        ph = ((t * 0.55) + i * 0.137) % 1.0
        e.location = (c + Vector((0.25 * math.sin(i * 7.1 + t * 1.3) * ph, 0.25 * math.cos(i * 3.3) * ph, 0.25 + 2.2 * ph))) if on else PARK
TALLY = rbox('tallywall', (9.0, 0.5, 2.6), F0 + Vector((-1.2, 2.9, 1.3)), tmat('tallym', TX + 'tally.png', 0.85, 0.06, box=0.45), bev=0.06)
# rain + snow (positions driven per frame)
rain_m = cmat('rainm', '#9FD6FF', 0.2, 0.0); rain_m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0.6
snow_m = cmat('snowm', '#FFFFFF', 0.6, 0.0); snow_m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0.9
RAIN = [ball('rain', 0.018, PARK, rain_m, (1, 1, 7), seg=6) for k in range(260)]
SNOW = [ball('snow', 0.028, PARK, snow_m, seg=8) for k in range(220)]
SNOWCAP = ball('snowcap', 1.0, PARK, snow_m, (1, 1, 0.5))
def precip(kind, t, center, k=1.0, area=(6, 6), top=6.0):
    objs = RAIN if kind == 'rain' else SNOW; other = SNOW if kind == 'rain' else RAIN
    for o in other: o.location = PARK
    if kind is None:
        for o in objs: o.location = PARK
        return
    n = int(len(objs) * k)
    for i, o in enumerate(objs):
        if i >= n: o.location = PARK; continue
        ph = (i * 0.618) % 1.0; x = ((i * 0.377) % 1.0 - 0.5) * area[0]; y = ((i * 0.71) % 1.0 - 0.5) * area[1]
        sp = 9.0 if kind == 'rain' else 1.3; z = top - ((t * sp / top + ph) % 1.0) * top
        sw = 0.0 if kind == 'rain' else 0.25 * math.sin(t * 1.7 + i)
        o.location = Vector(center) + Vector((x + sw, y, z))

# ===================================================================== SET 5: SICILY HILL + SKY (x=400)
H0 = Vector((400, 0, 0))
dg_m = tmat('hillgrass', TX + 'drygrass.png', 0.9, 0.08, box=6.6)
HILL = ball('shill', 30, H0 + Vector((0, 0, -29.6)), dg_m, (1.2, 1.2, 1), seg=96)
def hz(x, y):
    r2 = ((x - H0.x) ** 2 + (y - H0.y) ** 2) / 36.0 ** 2
    return -29.6 + 30 * math.sqrt(max(0.0, 1 - r2))
seam = tmat('sea', TX + 'sea.png', 0.3, 0.12, box=0.08)   # round 4: wave crests instead of a flat purple plane
rbox('seaplane', (600, 600, 0.1), H0 + Vector((0, 0, -14)), seam, bev=0)
ROCKS = []
for k, (x, y, s) in enumerate([(0.9, 0.3, 0.55), (-2.5, 1.8, 0.8), (3.0, 2.5, 0.6), (-1.2, -3.0, 0.5), (4.5, -1.5, 0.9)]):
    rk = ball('rock', s, H0 + Vector((x, y, hz(H0.x + x, H0.y + y) + s * 0.3)), cmat('rock2', '#A8A49C', 0.75, 0.08), (1.3, 1.1, 0.75)); lump(rk, 0.15, 0.6); ROCKS.append(rk)
BIGROCK = ROCKS[0]
# hill dressing: olive bushes, wildflower clumps, a little ruined column, picnic cloth
_rh = random.Random(21)
for k in range(26):
    a = _rh.uniform(0, 2 * math.pi); r = _rh.uniform(3.5, 14)
    x, y = H0.x + r * math.cos(a), H0.y + r * math.sin(a)
    b = ball('hbush', _rh.uniform(0.35, 0.8), Vector((x, y, hz(x, y) + 0.15)), cmat('hbush%d' % (k % 3), ['#3F9A2E', '#5BB33A', '#2E7A26'][k % 3], 0.75, 0.12), (1, 1, 0.8)); lump(b, 0.15, 0.5)
for k in range(40):
    a = _rh.uniform(0, 2 * math.pi); r = _rh.uniform(1.2, 9)
    x, y = H0.x + r * math.cos(a), H0.y + r * math.sin(a)
    ball('hflow', 0.08, Vector((x, y, hz(x, y) + 0.06)), cmat('hfl%d' % (k % 4), ['#FF5E8A', '#FFD84A', '#FFFFFF', '#B05AE0'][k % 4], 0.5, 0.25), seg=8)
for k in range(60):     # stones + grass tufts around the old man's seat
    a = _rh.uniform(0, 2 * math.pi); r = _rh.uniform(1.0, 7)
    x, y = H0.x + r * math.cos(a), H0.y + r * math.sin(a)
    if k % 2: st_ = ball('hstone', _rh.uniform(0.08, 0.2), Vector((x, y, hz(x, y) + 0.03)), cmat('hst%d' % (k % 3), ['#B8A88A', '#9A8E7A', '#C8B090'][k % 3], 0.8, 0.1), (1.3, 1, 0.6), seg=8); add_ink(st_, 0.012)
    else: cylr('tuft', 0.09, 0.32, Vector((x, y, hz(x, y) - 0.02)), cmat('tuft%d' % (k % 3), ['#8AAA2E', '#C8A040', '#6A8A2A'][k % 3], 0.8, 0.12), r2=0.0, seg=6)
for k, (x, y) in enumerate([(-3.2, 2.6), (2.4, 4.4)]):
    x, y = H0.x + x, H0.y + y
    cylr('ruin', 0.32, 1.3 + 0.8 * k, Vector((x, y, hz(x, y) - 0.1)), col_m, r2=0.28, seg=16)

cyp_m = cmat('cypress', '#2E5A22', 0.8, 0.1)
for k, (x, y) in enumerate([(-6, 8), (-7.5, 9.5), (7, 10), (9, 7), (-12, 3)]):
    cylr('cypt', 0.1, 0.6, H0 + Vector((x, y, -0.3)), bark_m); c = cylr('cyp', 0.6, 4.0, H0 + Vector((x, y, 0.2)), cyp_m, r2=0.02, seg=16); lump(c, 0.12, 0.5)
for k in range(4):   # tiny far houses ("far from every house")
    rbox('farhouse', (1.2, 1.2, 1.0), H0 + Vector((-40 + 8 * k, 70, -6)), ww_m, bev=0.05)
CLOUDS = []
_rcl = random.Random(9)
for k in range(9):      # low-poly mountains (flat-shaded cones) on the horizon
    a = math.radians(-20 + 220 * k / 8); r = _rcl.uniform(70, 95); hh = _rcl.uniform(18, 34)
    mt = lathe('mount', [(hh * 1.3, 0), (0.5, hh)], 7, cmat('mount%d' % (k % 3), ['#8A4A7A', '#6A3A7A', '#A0566A'][k % 3], 0.9, 0.1))
    mt.location = H0 + Vector((r * math.cos(a), r * math.sin(a), -16)); mt.rotation_euler = (0, 0, _rcl.uniform(0, 3))
for k in range(18):     # lollipop trees
    a = _rcl.uniform(0, 2 * math.pi); r = _rcl.uniform(6, 16); x, y = H0.x + r * math.cos(a), H0.y + r * math.sin(a)
    z = hz(x, y); s_ = _rcl.uniform(0.7, 1.2)
    cylr('lolt', 0.09 * s_, 1.6 * s_, Vector((x, y, z - 0.1)), bark_m, seg=8)
    b = ball('lolc', 0.85 * s_, Vector((x, y, z + 1.9 * s_)), cmat('lol%d' % (k % 3), ['#6A9A2E', '#8AAA2E', '#4E8A3A'][k % 3], 0.8, 0.12), (1, 1, 0.95), seg=16); lump(b, 0.08, 0.5)

# ---------------------------------------------------------------- animals: bird builder + turtle
class Bird:
    def __init__(self, key, atlas, s=1.0, body='#7A4A22', head='#F4F0E6', wing='#5A3416', tip='#2A1A10', beak='#F0B429', legc='#F0B429', expr='angry', ftex=('feath_eagle', 'feath_wing', 'feath_tip')):
        self.s = s; self.root = empty(key, PARK)
        self.body = empty(key + '_b', (0, 0, 0), self.root)
        bm_ = soft_mat(key + '_body', body, 0.7, 0.3, 0.1, tex=TX + ftex[0] + '.png'); wm = soft_mat(key + '_wing', wing, 0.7, 0.3, 0.1, tex=TX + ftex[1] + '.png'); tm = soft_mat(key + '_tip', tip, 0.7, 0.3, 0.08, tex=TX + ftex[2] + '.png')   # round 4: feather textures
        bk = soft_mat(key + '_beak', beak, 0.4, 0.5, 0.12)
        tor = uvsphere(key + '_tor', 1.0, 32, 16, bm_, self.body); tor.scale = (0.32 * s, 0.55 * s, 0.3 * s)
        self.headr = empty(key + '_hr', (0, -0.55 * s, 0.22 * s), self.body)
        hd = uvsphere(key + '_head', 1.0, 32, 16, None, self.headr); hd.scale = (0.25 * s,) * 3
        self.headm = head_mat(key + '_headm', head, atlas); hd.data.materials.append(self.headm)
        bko = cylr(key + '_beak', 0.07 * s, 0.2 * s, (0, -0.2 * s, -0.04 * s), bk, self.headr, r2=0.005, seg=12); bko.rotation_euler = (math.radians(100), 0, 0)
        self.wings = []
        for sx in (-1, 1):
            p = empty(key + '_wp', (sx * 0.25 * s, -0.05 * s, 0.12 * s), self.body)
            w = uvsphere(key + '_w', 1.0, 24, 12, wm, p); w.location = (sx * 0.55 * s, 0.05 * s, 0); w.scale = (0.6 * s, 0.26 * s, 0.05 * s)
            t = uvsphere(key + '_wt', 1.0, 16, 8, tm, p); t.location = (sx * 1.05 * s, 0.12 * s, 0); t.scale = (0.25 * s, 0.17 * s, 0.04 * s)
            self.wings.append((p, sx)); add_ink(w, 0.015 * s); add_ink(t, 0.012 * s)
        tl = uvsphere(key + '_tail', 1.0, 16, 8, tm, self.body); tl.location = (0, 0.6 * s, 0.05 * s); tl.scale = (0.22 * s, 0.28 * s, 0.04 * s)
        self.legs = []
        for sx in (-1, 1):
            lg = capsule(key + '_leg', 0.03 * s, 0.22 * s, soft_mat(key + '_legm', legc, 0.5, 0.3, 0.1), self.body); lg.location = (sx * 0.12 * s, -0.05 * s, -0.22 * s); self.legs.append(lg)
        bpy.context.view_layer.update()
        for o in (tor, hd, bko, tl): add_ink(o, 0.018 * s)
        set_face(self.headm, expr)
    def pose(self, loc, yaw=0.0, t=0.0, flap=2.5, amp=40, pitch=0.0, bank=0.0, expr=None, glide=False):
        self.root.location = Vector(loc); self.root.rotation_euler = (math.radians(pitch), math.radians(bank), math.radians(yaw))
        a = (12 if glide else amp * math.sin(t * flap * 2 * math.pi))
        for p, sx in self.wings: p.rotation_euler = (0, math.radians(-sx * a), 0)
        if expr: set_face(self.headm, expr)
EAGLE = Bird('eagle', FC + 'eagle_atlas.png', 1.0, expr='angry')
GULL = Bird('gull', FC + 'gull_atlas.png', 0.55, body='#F4F4F0', head='#FFFFFF', wing='#A8B0BC', tip='#2A2A30', beak='#F0B429', legc='#E89A50', expr='happy', ftex=('feath_gull', 'feath_gullw', 'feath_tip'))
PIGEONS = [Bird('pig%d' % k, FC + 'gull_atlas.png', 0.22, body='#8A8E9E', head='#9AA0B0', wing='#7A7E8E', tip='#4A4E5E', beak='#3A3A40', legc='#E07A8A', expr='calm', ftex=('feath_pig', 'feath_pig', 'feath_tip')) for k in range(3)]
class Turtle:
    def __init__(self):
        self.root = empty('turtle', PARK)
        shm = tmat('shellm', TX + 'shell.png', 0.45, 0.1)
        sh = uvsphere('shell', 1.0, 32, 16, shm, self.root)
        bm = bmesh.new(); bm.from_mesh(sh.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.05], context='VERTS'); bm.to_mesh(sh.data); bm.free()
        sh.scale = (0.3, 0.36, 0.22); self.shell = sh
        pl = cylr('plast', 0.3, 0.05, (0, 0, -0.03), soft_mat('plastm', '#E8D27A', 0.6, 0.3, 0.12, tex=TX + 'plastron.png'), self.root, seg=24); pl.scale = (1, 1.2, 1)
        sk = soft_mat('tskin', '#9CC24A', 0.5, 0.35, 0.12, tex=TX + 'tskin.png')
        self.headr = empty('t_hr', (0, -0.4, 0.06), self.root)
        hd = uvsphere('t_head', 1.0, 32, 16, None, self.headr); hd.scale = (0.12, 0.13, 0.11)
        self.headm = head_mat('t_headm', '#9CC24A', FC + 'turtle_atlas.png'); hd.data.materials.append(self.headm)
        nk = capsule('t_neck', 0.06, 0.1, sk, self.headr); nk.rotation_euler = (math.radians(80), 0, 0); nk.location = (0, 0.1, -0.02)
        self.legs = []
        for sx in (-1, 1):
            for sy in (-1, 1):
                p = empty('t_lp', (sx * 0.24, sy * 0.22, 0.0), self.root)
                lg = capsule('t_leg', 0.06, 0.08, sk, p); self.legs.append((p, sx, sy))
        bpy.context.view_layer.update()
        for o in (sh, pl, hd, nk) + tuple(c for p, _, _ in self.legs for c in p.children): add_ink(o, 0.014)
        set_face(self.headm, 'neutral')
    def pose(self, loc, rot=(0, 0, 0), t=0.0, wiggle=0.0, expr=None, tuck=0.0):
        self.root.location = Vector(loc); self.root.rotation_euler = tuple(math.radians(a) for a in rot)
        for p, sx, sy in self.legs:
            p.rotation_euler = (math.radians(sy * (20 + 35 * wiggle * math.sin(t * 14 + sx))), math.radians(-sx * 40), 0)
            p.scale = (1 - tuck,) * 3
        self.headr.scale = (1 - 0.6 * tuck,) * 3
        if expr: set_face(self.headm, expr)
TURT = Turtle()
SHARDS = [ball('shard', 0.09, PARK, tmat('shellm', TX + 'shell.png'), (1, 0.8, 0.35), seg=8) for k in range(8)]
STARHIT = []
for k in range(5):
    s_ = empty('hitstar', PARK); STARHIT.append(s_)
    bm = bmesh.new(); pts = [bm.verts.new((0.12 * (1 if i % 2 == 0 else 0.45) * math.cos(math.pi * i / 5), 0, 0.12 * (1 if i % 2 == 0 else 0.45) * math.sin(math.pi * i / 5))) for i in range(10)]
    bm.faces.new(pts); me = bpy.data.meshes.new('hs'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('hs', me); link(o, s_)
    hm = cmat('hitm', '#FFE04A', 0.4, 0.0); hm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 2.5; me.materials.append(hm); add_ink(o, 0.008)

QFIRE = []
for i in (1, 4, 6, 10, 12, 15):
    H_ = HOUSES[i]; c = H_['c'] + Vector((-H_['side'] * 2.0, 0, 0.2))
    fl = [flame('qf', c + Vector((0.3 * math.cos(k * 2), 0.5 * math.sin(k * 2), 0.1 * k)), 6 - k) for k in range(3)]
    QFIRE.append((fl, plight('qfL', c + Vector((0, 0, 1.2)), '#FF7A20', 0, 0.5), c, [f.scale.copy() for f in fl]))
_rq = random.Random(13)
DEBRIS = [rbox('debris', (_rq.uniform(0.15, 0.45), _rq.uniform(0.15, 0.4), _rq.uniform(0.1, 0.3)), PARK, ww_m if k % 3 else roof_m, bev=0.02) for k in range(36)]
def quake_fx(on, t=0.0, tq=0.0):
    for j, (fl, L, c, bsl) in enumerate(QFIRE):
        u = smooth((t - tq - 0.6 - 0.2 * j) / 0.5) if on else 0
        L.data.energy = 900 * u * (1 + 0.15 * math.sin(t * 19 + j))
        for k, f in enumerate(fl):
            f.location = c + Vector((0.3 * math.cos(k * 2), 0.5 * math.sin(k * 2), 0.1 * k)) if u > 0 else PARK
            bs = bsl[k]; f.scale = (bs.x * u, bs.y * u, bs.z * u * (1 + 0.2 * math.sin(t * 15 + k))) if u > 0 else bs
    for i, o in enumerate(DEBRIS):
        H_ = HOUSES[(1, 4, 6, 10, 12, 15)[i % 6]]; k = t - tq - 0.35 - 0.04 * i
        if not on or k < 0: o.location = PARK; continue
        k = k % 1.6; a = i * 2.39
        v = Vector((-H_['side'] * (1.5 + (i % 4) * 0.6), 1.2 * math.cos(a), 3.0 + (i % 5) * 0.5))
        z = H_['h'] + v.z * k - 4.9 * k * k
        o.location = H_['c'] + Vector((-H_['side'] * 2.6 + v.x * k, v.y * k, max(0.1, z)))
        o.rotation_euler = (k * 7 + i, k * 5, k * 3)

# ===================================================================== SET 6: PARKING LOT (x=500)
P0 = Vector((500, 0, 0))
rbox('asph', (60, 60, 0.2), P0 + Vector((0, 0, -0.1)), tmat('asphalt', TX + 'asphalt.png', 0.85, 0.05, box=0.12), bev=0)
CARS = []
for k, (x, y, c) in enumerate([(-3.4, 2.0, '#D8342E'), (3.6, 2.2, '#2F7FD8'), (-3.4, 7.5, '#F0B429'), (3.8, 7.8, '#2E9C96'), (-3.4, -4.0, '#7A3FA0')]):
    root = empty('car', P0 + Vector((x, y, 0)))
    cm = cmat('car%d' % k, c, 0.25, 0.08)
    rbox('cbody', (1.9, 4.2, 0.8), (0, 0, 0.65), cm, root, bev=0.25); rbox('ccab', (1.7, 2.2, 0.7), (0, 0.3, 1.35), cm, root, bev=0.25)
    for wy in (-1.05, 1.05): rbox('cwin', (1.72, 0.1, 0.5), (0, 0.3 + wy * 1.05 - 0.0, 1.38), cmat('glass', '#9FD0F0', 0.1, 0.15), root, bev=0.05)
    for sx in (-1, 1):
        for sy in (-1, 1):
            w = cylr('wheel', 0.36, 0.3, (sx * 0.85, sy * 1.35, 0.36), cmat('tyre', '#1A1A1E', 0.8, 0.02), root, seg=20); w.rotation_euler = (0, math.radians(90), 0); w.location.x -= 0.15 * sx * -1
    bpy.context.view_layer.update()
    for ch in root.children:
        add_ink(ch, 0.03)
    CARS.append(root)
for k in range(3):
    p = P0 + Vector((-8 + 8 * k, 13, 0)); cylr('lamp', 0.08, 5.5, p, cmat('lampm', '#3A3E48', 0.4, 0.05)); ball('lampb', 0.3, p + Vector((0, -0.3, 5.5)), cmat('lampg', '#FFF2C0', 0.4, 0.6))
rbox('shop', (24, 4, 5), P0 + Vector((0, 17, 2.5)), cmat('shopw', '#F2C14A', 0.7, 0.1), bev=0.1)
for k in range(8):
    rbox('awn', (3.0, 1.2, 0.1), P0 + Vector((-10.5 + 3 * k, 14.4, 3.6)), cmat('awn%d' % (k % 2), ['#E03A3A', '#F4F2EA'][k % 2], 0.6, 0.12), rot=(-18, 0, 0), bev=0.02)
for k in range(4):
    rbox('shopwin', (2.4, 0.1, 1.8), P0 + Vector((-9 + 6 * k, 14.95, 1.6)), cmat('glass2', '#5FA8D8', 0.1, 0.2))
for k, x in enumerate([-12, 12]):
    p = P0 + Vector((x, 10, 0)); tr = cylr('palm', 0.2, 6.5, p, bark_m, r2=0.13, seg=12); add_ink(tr, 0.02)
    for j in range(7):
        lf = ball('frond', 1.6, p + Vector((1.2 * math.cos(j * 0.9), 1.2 * math.sin(j * 0.9), 6.4)), leaf_ms[1], (1, 0.25, 0.08)); lf.rotation_euler = (0, math.radians(20), j * 0.9)
BAR0 = P0 + Vector((0.5, 4.2, 0))
rbox('bar', (4.2, 2.2, 2.4), BAR0 + Vector((0, 0.6, 1.2)), cmat('barm', '#B80A2A', 0.7, 0.12), bev=0.08)
rbox('barc', (4.4, 0.6, 1.1), BAR0 + Vector((0, -0.6, 0.55)), cmat('barcm', '#0E6672', 0.7, 0.12), bev=0.05)
rbox('bartop', (4.6, 0.75, 0.08), BAR0 + Vector((0, -0.6, 1.14)), cmat('bartm', '#F1B441', 0.6, 0.15), bev=0.02)
rbox('barsign', (2.6, 0.12, 0.7), BAR0 + Vector((0, -0.55, 3.3)), cmat('barsm', '#F1B441', 0.6, 0.3), bev=0.05)
for k in range(9):
    sc = cylr('scal', 0.26, 0.05, BAR0 + Vector((-2.0 + 0.5 * k, -0.62, 2.6)), cmat('scal%d' % (k % 2), ['#F1B441', '#B80A2A'][k % 2], 0.6, 0.2), seg=16); sc.rotation_euler = (math.radians(90), 0, 0); sc.scale = (1, 1, 1)
rbox('awnb', (4.6, 0.9, 0.12), BAR0 + Vector((0, -0.4, 2.62)), cmat('awnbm', '#F4F2EA', 0.6, 0.15), rot=(-12, 0, 0), bev=0.02)
bulbm = cmat('bulb', '#FFE48A', 0.5, 0.0, glow=5.0)
for k in range(14):
    u = k / 13; ball('bulbb', 0.05, BAR0 + Vector((-2.3 + 4.6 * u, -0.9, 2.45 - 0.25 * math.sin(u * math.pi))), bulbm, seg=8)
for k in range(6):
    ball('bfruit', 0.14, BAR0 + Vector((-1.6 + 0.6 * k, -0.6, 1.28)), cmat('bfr%d' % (k % 3), ['#FF5A2A', '#F1B441', '#E8343A'][k % 3], 0.6, 0.2), (1, 1, 0.7), seg=10)
CLAM = empty('clam', PARK)
for k in (0, 1):
    hm_ = ball('clamh', 0.11, (0, 0, 0), tmat('clamm', TX + 'clam.png', 0.5, 0.12), (1, 0.85, 0.35), CLAM); add_ink(hm_, 0.01)
CLAM_TOP = CLAM.children[1]

# ===================================================================== ROUND 4: surface density for the flat shots (analysis k12_runda4.md)
# fortune teller hood: embroidered gold moons (was a flat dark green blob)
for _o in bpy.data.objects:
    if _o.name.startswith('ft_hood'): _o.data.materials[0] = soft_mat('ft_hoodtex', '#1E3A1E', 1.0, 0.0, 0.12, tex=TX + 'hood.png')
# hill: dense near-ground dressing around the seat and the drop rock (stones with ink, tufts, flowers), fence, temple ruin
_r4 = random.Random(404)
for (cx, cy, n) in ((0.9, 0.3, 140), (4.5, -1.5, 110)):
    for k in range(n):
        a = _r4.uniform(0, 2 * math.pi); r = _r4.uniform(0.7, 4.5); x, y = H0.x + cx + r * math.cos(a), H0.y + cy + r * math.sin(a)
        kk = k % 4
        if kk == 0: st_ = ball('r4st', _r4.uniform(0.05, 0.16), Vector((x, y, hz(x, y) + 0.02)), cmat('hst%d' % (k % 3), ['#B8A88A', '#9A8E7A', '#C8B090'][k % 3], 0.8, 0.1), (1.3, 1, 0.6), seg=8); add_ink(st_, 0.01)
        elif kk == 1: cylr('r4tuft', _r4.uniform(0.05, 0.1), _r4.uniform(0.2, 0.42), Vector((x, y, hz(x, y) - 0.02)), cmat('tuft%d' % (k % 3), ['#8AAA2E', '#C8A040', '#6A8A2A'][k % 3], 0.8, 0.12), r2=0.0, seg=5)
        else:
            z = hz(x, y); cylr('r4stem', 0.008, 0.16, Vector((x, y, z - 0.01)), cmat('stem', '#4E7A22', 0.8, 0.1), seg=4)
            ball('r4fl', 0.045, Vector((x, y, z + 0.16)), cmat('hfl%d' % (k % 4), ['#FF5E8A', '#FFD84A', '#FFFFFF', '#B05AE0'][k % 4], 0.5, 0.25), (1, 1, 0.6), seg=8)
_fence_m = cmat('fencem', '#8A5A32', 0.8, 0.1)
for k in range(9):      # little shepherd fence behind the seat
    x, y = H0.x - 1.6 + 0.55 * k, H0.y + 2.6 + 0.12 * k; z = hz(x, y)
    p_ = cylr('fpost', 0.04, 0.7, Vector((x, y, z - 0.05)), _fence_m, seg=6); add_ink(p_, 0.008)
    if k < 8:
        for zz in (0.3, 0.55): r_ = rbox('frail', (0.58, 0.04, 0.05), Vector((x + 0.275, y + 0.06, z + zz)), _fence_m, rot=(0, 0, 12), bev=0.005); add_ink(r_, 0.006)
for k in range(5):      # temple ruin: columns + fallen drums
    x, y = H0.x - 5.0 + 1.1 * k, H0.y - 2.5 - 0.3 * k; z = hz(x, y)
    c_ = cylr('r4col', 0.26, (2.4, 1.6, 2.6, 0.9, 2.0)[k], Vector((x, y, z - 0.1)), col_m, r2=0.23, seg=16); add_ink(c_, 0.012)
    if k % 2: d_ = cylr('r4drum', 0.26, 0.45, Vector((x + 0.5, y - 0.6, z + 0.25)), col_m, seg=16, rot=(90, 0, 30)); add_ink(d_, 0.012)
# parking lot: bunting over the lot, more cars, sign boards, three modern kids watching the gull
for k, (a, b) in enumerate([((-9, 13, 5.2), (9, 13, 5.2)), ((-9, 13, 5.0), (0, -6, 4.0)), ((9, 13, 5.0), (0, -6, 4.0))]):
    bunting(P0 + Vector(a), P0 + Vector(b), 18, 0.9, 0.38, seed=k + 3)
for k, (x, y, c) in enumerate([(-6.8, 2.0, '#F0B429'), (7.2, 2.2, '#D8342E'), (-6.8, 7.5, '#2E9C96'), (7.4, 7.8, '#7A3FA0'), (3.8, -4.0, '#2F7FD8'), (-6.8, -4.0, '#E0607A')]):
    root = empty('car', P0 + Vector((x, y, 0))); cm = cmat('car%d' % (k % 5), c, 0.25, 0.08)
    rbox('cbody', (1.9, 4.2, 0.8), (0, 0, 0.65), cm, root, bev=0.25); rbox('ccab', (1.7, 2.2, 0.7), (0, 0.3, 1.35), cm, root, bev=0.25)
    for wy in (-1.05, 1.05): rbox('cwin', (1.72, 0.1, 0.5), (0, 0.3 + wy * 1.05, 1.38), cmat('glass', '#9FD0F0', 0.1, 0.15), root, bev=0.05)
    for sx in (-1, 1):
        for sy in (-1, 1):
            w = cylr('wheel', 0.36, 0.3, (sx * 0.7, sy * 1.35, 0.36), cmat('tyre', '#1A1A1E', 0.8, 0.02), root, seg=20); w.rotation_euler = (0, math.radians(90), 0)
    bpy.context.view_layer.update()
    for ch in root.children: add_ink(ch, 0.03)
for k in range(5):      # coloured sign boards on the shop front
    sb = rbox('sign', (3.6, 0.15, 1.0), P0 + Vector((-10 + 5 * k, 14.85, 4.4)), cmat('sign%d' % (k % 3), ['#2E9C96', '#E03A3A', '#7A3FA0'][k % 3], 0.6, 0.25), bev=0.04); add_ink(sb, 0.02)
    for j in range(4): ball('signdot', 0.13, P0 + Vector((-11.2 + 5 * k + 0.8 * j, 14.7, 4.4)), cmat('signd', '#F2C14A', 0.5, 0.4), (1, 0.4, 1), seg=10)
for k in range(10):     # planters + bollards along the kerb
    x = -9 + 2 * k; bo = cylr('bollard', 0.12, 0.8, P0 + Vector((x, 11.5, 0)), cmat('bollm', ['#F2C14A', '#E03A3A'][k % 2], 0.5, 0.15), seg=12); add_ink(bo, 0.012)
PKIDS = []
for k, (x, y, cl, yaw) in enumerate([(-1.6, 2.6, 'crowd_2F6FC0', 200), (2.3, 2.9, 'crowd_E0B030', 160), (-2.9, 0.6, 'crowd_3E9A4A', 230)]):
    PKIDS.append(crowd_person('pkid%d' % k, P0 + Vector((x, y, 0)), cl, HAIRS[k % 4], H=1.5, yaw=yaw))
    PKIDS[-1]['home'] = P0 + Vector((x, y, 0))
# floating sparkle dust in front of the lens (reference has motes/glitter in most frames)
DUST = []
_dm = [cmat('dust%d' % k, c, 0.5, 0.0, glow=g) for k, (c, g) in enumerate([('#FFE6A0', 3.0), ('#FFFFFF', 2.5), ('#FFB84A', 3.0)])]
_rd = random.Random(77)
for k in range(46):
    o = ball('dust', 1.0, (0, 0, 0), _dm[k % 3], seg=6); o.parent = CAM
    DUST.append((o, _rd.uniform(-0.5, 0.5), _rd.uniform(-0.5, 0.5), _rd.uniform(1.2, 7.0), _rd.uniform(0, 6.28), _rd.uniform(0.4, 1.0)))
DUSTT = [0.0]
def dust_update():
    t = DUSTT[0]; th = 12.0 / CAM.data.lens      # tan(vfov/2)
    for o, u, v, z, ph, sz in DUST:
        zz = z; x = (u + 0.05 * math.sin(t * 0.7 + ph)) * 2 * zz * th * 9 / 16; y = (v + 0.06 * math.sin(t * 0.5 + ph * 1.3) + ((t * 0.03 + ph) % 1.0) * 0.12) * 2 * zz * th
        o.location = (x, y, -zz); r = 0.0045 * zz * th * 1.6 * sz * (0.7 + 0.3 * math.sin(t * 3 + ph)); o.scale = (r, r, r)
POST.append(dust_update)

ALLC = [FT, AESY, AESO, FR1, FR2]
def hide_all_chars():
    for C in ALLC: C.root.location = PARK
    for b in [EAGLE, GULL] + PIGEONS: b.root.location = PARK
    TURT.root.location = PARK; CLAM.location = PARK
    for c in PKIDS: c['root'].location = PARK
    for o in [SCROLL, QUILL, BUNDLE, OLIVE_BOWL, BEDROLL, SNOWCAP, MOON, VISION]: o.location = PARK
    STARS.location = PARK
    for o in SHARDS: o.location = PARK
    for o in STARHIT: o.location = PARK
    precip(None, 0, (0, 0, 0))

# ---- round 10 (k12): glossy plastic look like the reference - white specular glints on characters/props
_GR, _GS = float(os.environ.get('GLOSS_R', '1.0')), float(os.environ.get('GLOSS_S', '0'))
if _GR != 1.0 or _GS > 0:
    for _m in bpy.data.materials:
        if not _m.use_nodes or 'ink' in _m.name.lower() or 'outline' in _m.name.lower(): continue
        _b = _m.node_tree.nodes.get('Principled BSDF')
        if _b is None: continue
        if _b.inputs['Emission Strength'].default_value > 1.0: continue
        _b.inputs['Roughness'].default_value = max(0.12, _b.inputs['Roughness'].default_value * _GR)
        try: _b.inputs['Specular IOR Level'].default_value = max(_b.inputs['Specular IOR Level'].default_value, _GS)
        except Exception: pass
