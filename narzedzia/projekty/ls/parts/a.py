# Roblox-style short "THE SKIP REMOTE" (RAINBOW style), built from code in Blender 4.2 (headless).
#   blender -b --factory-startup --python build.py -- MODE OUT [FRAMES]
#   MODE: stills  -> one 50% still (12 samples) from the middle of every shot into OUT/shot_XX.jpg
#         frames  -> full frames (FRAMES like "0-1500" or "10,20,30") into OUT/f0000.jpg
#         probe   -> render the listed frames at 50% (quick checks)
import bpy, math, json, sys, os, random
from mathutils import Vector, Euler, Matrix

ROOT = os.path.dirname(os.path.abspath(__file__))
ARGS = sys.argv[sys.argv.index('--') + 1:]
MODE = ARGS[0]; OUT = os.path.abspath(ARGS[1]); FRAMES = ARGS[2] if len(ARGS) > 2 else None
os.makedirs(OUT, exist_ok=True)
FPS = 30
TM = json.load(open(os.path.join(ROOT, 'work/timing.json')))
WD = TM['words']; END = TM['end']
def W0(i): return WD[i]['t0']
def W1(i): return WD[i]['t1']
NFR = int(math.ceil(END * FPS))

# ---------------------------------------------------------------- helpers
def lin1(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def lin(h, a=1.0):
    h = h.lstrip('#'); return (lin1(int(h[0:2], 16) / 255), lin1(int(h[2:4], 16) / 255), lin1(int(h[4:6], 16) / 255), a)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(x): x = clamp(x); return x * x * (3 - 2 * x)
def back(x, s=2.2): x = clamp(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def snap(t, t0, a, b, dur=0.14):
    if t <= t0: return a
    if t >= t0 + dur: return b
    return a + (b - a) * back((t - t0) / dur)
def lerp(a, b, u): return a + (b - a) * u
def vlerp(a, b, u): return Vector(a).lerp(Vector(b), u)
def flick_lit(t, tdie):
    """light state around a death time: lit before tdie-0.12, flicker for 0.12 s, dead after tdie"""
    if t < tdie - 0.12: return 1.0
    if t >= tdie: return 0.0
    return 1.0 if (math.sin(61 * t) + math.sin(37 * t)) > -0.25 else 0.0


def setv(sock, v):
    if abs(sock.default_value - v) > 1e-6: sock.default_value = v
def sete(L, v):
    if abs(L.data.energy - v) > 1e-6: L.data.energy = v
def setm(o, m):
    if o.material_slots[0].material is not m: o.material_slots[0].material = m
def seth(o, v):
    if o.hide_render != v: o.hide_render = v
bpy.ops.wm.read_factory_settings(use_empty=True)
SC = bpy.context.scene
COL = SC.collection
random.seed(7)

MATS = {}
def mat(name, hexc, rough=0.7, emit=None, estr=0.0, metal=0.0, grain=1.0):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = lin(hexc); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = lin(emit); b.inputs['Emission Strength'].default_value = estr
    if grain: add_grain(m, grain)
    MATS[name] = m; return m
def add_grain(m, k=1.0, scale=380.0):
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 2.0
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = 0.07 * k; bm.inputs['Distance'].default_value = 0.02
    nt.links.new(nz.outputs['Fac'], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
def emission_of(m): return m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']

def unit_cube():
    me = bpy.data.meshes.new('UnitCube')
    v = [(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me.from_pydata(v, [], f); me.update(); me.materials.append(None); return me
CUBE = unit_cube()
def obj_from(me, name, loc=(0, 0, 0), parent=None, m=None, scale=(1, 1, 1), rot=(0, 0, 0)):
    o = bpy.data.objects.new(name, me); COL.objects.link(o)
    if parent: o.parent = parent
    o.location = loc; o.scale = scale; o.rotation_euler = rot
    if m is not None and len(o.material_slots):
        o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m
    return o
def box(name, size, loc, m, parent=None, rot=(0, 0, 0)):
    return obj_from(CUBE, name, loc, parent, m, size, rot)
def empty(name, loc=(0, 0, 0), parent=None, rot=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); COL.objects.link(o)
    if parent: o.parent = parent
    o.location = loc; o.rotation_euler = rot; return o
def cyl_mesh(name, r, h, n=24, cap=True):
    me = bpy.data.meshes.new(name); v = []; f = []
    for i in range(n):
        a = 2 * math.pi * i / n; v += [(r * math.cos(a), r * math.sin(a), -h / 2), (r * math.cos(a), r * math.sin(a), h / 2)]
    for i in range(n):
        j = (i + 1) % n; f.append((2 * i, 2 * j, 2 * j + 1, 2 * i + 1))
    if cap: f.append(tuple(2 * i for i in range(n))[::-1]); f.append(tuple(2 * i + 1 for i in range(n)))
    me.from_pydata(v, [], f)
    for p in me.polygons: p.use_smooth = True
    me.update(); me.materials.append(None); return me
def sphere_mesh(name, r, seg=24, ring=12):
    me = bpy.data.meshes.new(name); v = [(0, 0, -r)]; f = []
    for j in range(1, ring):
        ph = -math.pi / 2 + math.pi * j / ring
        for i in range(seg):
            a = 2 * math.pi * i / seg; v.append((r * math.cos(ph) * math.cos(a), r * math.cos(ph) * math.sin(a), r * math.sin(ph)))
    v.append((0, 0, r)); top = len(v) - 1
    for i in range(seg): f.append((0, 1 + (i + 1) % seg, 1 + i))
    for j in range(ring - 2):
        for i in range(seg):
            a = 1 + j * seg + i; b = 1 + j * seg + (i + 1) % seg; f.append((a, b, b + seg, a + seg))
    for i in range(seg): f.append((1 + (ring - 2) * seg + i, 1 + (ring - 2) * seg + (i + 1) % seg, top))
    me.from_pydata(v, [], f)
    for p in me.polygons: p.use_smooth = True
    me.update(); me.materials.append(None); return me
def prism_mesh(name):   # roof: unit triangular prism, ridge along x
    me = bpy.data.meshes.new(name)
    v = [(-.5, -.5, 0), (-.5, .5, 0), (-.5, 0, 1), (.5, -.5, 0), (.5, .5, 0), (.5, 0, 1)]
    f = [(0, 2, 1), (3, 4, 5), (0, 3, 5, 2), (1, 2, 5, 4), (0, 1, 4, 3)]
    me.from_pydata(v, [], f); me.update(); me.materials.append(None); return me
PRISM = prism_mesh('Prism')
SPH = sphere_mesh('Sph', 1.0)
CYL = cyl_mesh('Cyl', 1.0, 1.0)

def head_mesh():   # cylinder r .62 h 1.22 with 0.22 rounded bevel
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=0.62, depth=1.22)
    o = bpy.context.object; md = o.modifiers.new('bv', 'BEVEL'); md.width = 0.22; md.segments = 5; md.limit_method = 'ANGLE'
    bpy.ops.object.modifier_apply(modifier='bv'); bpy.ops.object.shade_smooth()
    me = o.data; me.name = 'HeadMesh'; bpy.data.objects.remove(o)
    if not me.materials: me.materials.append(None)
    return me
HEAD = head_mesh()
DECAL_FLIP = os.environ.get('DFLIP', '1') == '1'
def decal_mesh(r=0.632, arc=130, hgt=0.90, n=28):
    me = bpy.data.meshes.new('Decal'); v = []; f = []; uv = []
    for i in range(n + 1):
        a = math.radians(-90 - arc / 2 + arc * i / n)   # centred on -Y (the front)
        v += [(r * math.cos(a), r * math.sin(a), -hgt / 2), (r * math.cos(a), r * math.sin(a), hgt / 2)]
    for i in range(n): f.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
    me.from_pydata(v, [], f); lay = me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:
            vi = me.loops[li].vertex_index; i = vi // 2
            lay.data[li].uv = (i / n if DECAL_FLIP else 1 - i / n, vi % 2)
    for p in me.polygons: p.use_smooth = True
    me.update(); me.materials.append(None); return me
DECAL = decal_mesh()

RB_CACHE = {}
def rbox_mesh(sx, sy, sz, bev):
    key = (round(sx, 3), round(sy, 3), round(sz, 3), round(bev, 3))
    if key in RB_CACHE: return RB_CACHE[key]
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = (sx, sy, sz)
    bpy.ops.object.transform_apply(scale=True)
    md = o.modifiers.new('bv', 'BEVEL'); md.width = min(bev, min(sx, sy, sz) * 0.45); md.segments = 4; md.limit_method = 'ANGLE'
    bpy.ops.object.modifier_apply(modifier='bv')
    try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35))
    except Exception: bpy.ops.object.shade_smooth()
    me = o.data; me.name = 'RB'; bpy.data.objects.remove(o)
    if not me.materials: me.materials.append(None)
    RB_CACHE[key] = me; return me
def rbox(name, size, loc, m, parent=None, bev=0.05, rot=(0, 0, 0)):
    return obj_from(rbox_mesh(size[0], size[1], size[2], bev), name, loc, parent, m, (1, 1, 1), rot)
def spike_mesh():
    me = bpy.data.meshes.new('Spike'); v = [(-.5, -.5, 0), (.5, -.5, 0), (.5, .5, 0), (-.5, .5, 0), (0, 0, 1)]
    me.from_pydata(v, [], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (3, 2, 1, 0)]); me.update(); me.materials.append(None); return me
SPIKE = spike_mesh()
def plane_mesh(w, h):
    me = bpy.data.meshes.new('FacePlane'); me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:
            vi = me.loops[li].vertex_index; uv.data[li].uv = ((0, 1, 1, 0)[vi], (0, 0, 1, 1)[vi])
    me.update(); me.materials.append(None); return me
FACEPLANE = plane_mesh(1.22, 1.22)
FACE_MATS = {}
def face_mat(name, glow=False):
    key = name + ('_g' if glow else '')
    if key in FACE_MATS: return FACE_MATS[key]
    m = bpy.data.materials.new('face_' + key); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); tex = nt.nodes.new('ShaderNodeTexImage')
    tex.image = bpy.data.images.load(os.path.join(ROOT, 'faces', name + '.png')); tex.interpolation = 'Linear'
    mix = nt.nodes.new('ShaderNodeMixShader'); tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    if glow:
        sh = nt.nodes.new('ShaderNodeEmission'); sh.inputs['Strength'].default_value = 5.0
        nt.links.new(tex.outputs['Color'], sh.inputs['Color'])
    else:
        sh = nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(tex.outputs['Color'], sh.inputs['Base Color']); sh.inputs['Roughness'].default_value = 0.6
    nt.links.new(tex.outputs['Alpha'], mix.inputs['Fac']); nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(sh.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs['Surface'])
    m.surface_render_method = 'DITHERED'
    FACE_MATS[key] = m; return m
FACES = ['neutral', 'blink', 'smile', 'shock', 'grin', 'stars', 'hearts', 'angry', 'worried', 'smug', 'happy', 'skeptic', 'cry', 'evil', 'money', 'sleep', 'burp']
for fn in FACES: face_mat(fn)
def darker(h, f):
    c = [int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]; return '#%02X%02X%02X' % tuple(int(x * f) for x in c)
