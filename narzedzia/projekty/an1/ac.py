# ===================================================================== ANIME core (Blender 4.2, Eevee Next): cel shading, ink outline, anime characters, render loop
import bpy, math, os, sys, json, random, bmesh
from mathutils import Vector, Euler, Matrix
D = os.environ.get('AND', os.path.dirname(os.path.abspath(__file__)) + '/')
TX = D + 'tex/'; FC = D + 'faces/'
ARGV = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
FPS = 30
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
SC = bpy.context.scene; COL = SC.collection
SC.render.engine = 'BLENDER_EEVEE_NEXT'
SC.render.resolution_x = int(os.environ.get('RESX', '720')); SC.render.resolution_y = SC.render.resolution_x * 16 // 9
SC.render.resolution_percentage = 100; SC.render.fps = FPS
EE = SC.eevee; EE.taa_render_samples = int(os.environ.get('SAMPLES', '8'))
EE.use_shadows = True; EE.shadow_ray_count = 1; EE.shadow_step_count = 2
EE.shadow_resolution_scale = float(os.environ.get('SHRES', '0.5'))
try: EE.use_raytracing = False
except Exception: pass
SC.view_settings.view_transform = 'Standard'; SC.view_settings.look = 'None'; SC.view_settings.exposure = 0.0
SC.render.image_settings.file_format = 'JPEG'; SC.render.image_settings.quality = 93
SC.render.film_transparent = False; SC.render.filter_size = 1.2

def lin1(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def lin(h, a=1.0):
    h = h.lstrip('#'); return (lin1(int(h[0:2], 16) / 255), lin1(int(h[2:4], 16) / 255), lin1(int(h[4:6], 16) / 255), a)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in(x): x = clamp(x); return x ** 3
def mix(a, b, k): return a + (b - a) * k
def vmix(a, b, k): return Vector(a).lerp(Vector(b), k)
def V(*a): return Vector(a)
def hexmul(h, k):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return '#%02X%02X%02X' % tuple(int(clamp(x * kk / 255) * 255) for x, kk in zip(c, k))

def link(o, parent=None):
    COL.objects.link(o)
    if parent: o.parent = parent
    return o
def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None); o.location = loc; return link(o, parent)
IMGS = {}
def img(path):
    if path not in IMGS: IMGS[path] = bpy.data.images.load(path, check_existing=True)
    return IMGS[path]

# ---------------------------------------------------------------- cel (toon) material
MATS = {}
SHADE_K = (0.62, 0.5, 0.78)          # anime shadow tint: darker, cooler, more saturated (purple-ish)
TH = float(os.environ.get('TOON_TH', '0.32'))
def toon(name, hexc=None, shade=None, tex=None, box=0.0, rep=(1, 1), emit=0.0, hi=None, alpha_tex=False, uv='UV'):
    """2-tone cel shading: Diffuse -> Shader to RGB -> constant ramp -> mix(shade, base) -> Emission.
       Cast shadows from the sun become crisp cel shadows. hi = optional 3rd highlight tone (hair/metal)."""
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    df = nt.nodes.new('ShaderNodeBsdfDiffuse'); df.inputs['Color'].default_value = (1, 1, 1, 1)
    s2r = nt.nodes.new('ShaderNodeShaderToRGB'); nt.links.new(df.outputs[0], s2r.inputs[0])
    bw = nt.nodes.new('ShaderNodeRGBToBW'); nt.links.new(s2r.outputs['Color'], bw.inputs[0])
    rp = nt.nodes.new('ShaderNodeValToRGB'); rp.name = 'ramp'; rp.color_ramp.interpolation = 'CONSTANT'
    rp.color_ramp.elements[0].position = 0.0; rp.color_ramp.elements[0].color = (0, 0, 0, 1)
    rp.color_ramp.elements[1].position = TH; rp.color_ramp.elements[1].color = (1, 1, 1, 1)
    if hi:
        e = rp.color_ramp.elements.new(0.9); e.color = (2, 2, 2, 1)
    nt.links.new(bw.outputs[0], rp.inputs['Fac'])
    if tex:
        tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = img(tex); tx.interpolation = 'Linear'; tx.name = 'tex'
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
        if box > 0:
            tx.projection = 'BOX'; tx.projection_blend = 0.2; nt.links.new(tc.outputs['Object'], mp.inputs[0]); mp.inputs['Scale'].default_value = (box, box, box)
        else:
            nt.links.new(tc.outputs[uv], mp.inputs[0]); mp.inputs['Scale'].default_value = (rep[0], rep[1], 1)
        nt.links.new(mp.outputs[0], tx.inputs[0]); base = tx.outputs['Color']
        tint = nt.nodes.new('ShaderNodeMix'); tint.data_type = 'RGBA'; tint.blend_type = 'MULTIPLY'; tint.inputs['Factor'].default_value = 1.0
        nt.links.new(base, tint.inputs[6]); tint.inputs[7].default_value = lin(hexmul('#FFFFFF', SHADE_K) if not shade else shade)
        shc = tint.outputs[2]
    else:
        rgb = nt.nodes.new('ShaderNodeRGB'); rgb.name = 'base'; rgb.outputs[0].default_value = lin(hexc); base = rgb.outputs[0]
        rs = nt.nodes.new('ShaderNodeRGB'); rs.name = 'shade'; rs.outputs[0].default_value = lin(shade or hexmul(hexc, SHADE_K)); shc = rs.outputs[0]
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(rp.outputs['Color'], mx.inputs['Factor'])
    nt.links.new(shc, mx.inputs[6]); nt.links.new(base, mx.inputs[7])
    if hi:
        # factor 2 (above 0.9) -> lighten toward hi
        gt = nt.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 1.5; nt.links.new(rp.outputs['Color'], gt.inputs[0])
        mh = nt.nodes.new('ShaderNodeMix'); mh.data_type = 'RGBA'; nt.links.new(gt.outputs[0], mh.inputs['Factor'])
        nt.links.new(mx.outputs[2], mh.inputs[6]); mh.inputs[7].default_value = lin(hi); col = mh.outputs[2]
        mx.clamp_factor = True
    else: col = mx.outputs[2]
    em = nt.nodes.new('ShaderNodeEmission'); em.name = 'em'; em.inputs['Strength'].default_value = 1.0 + emit; nt.links.new(col, em.inputs['Color'])
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    if alpha_tex and tex:
        tr = nt.nodes.new('ShaderNodeBsdfTransparent'); ms = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(tx.outputs['Alpha'], ms.inputs['Fac']); nt.links.new(tr.outputs[0], ms.inputs[1]); nt.links.new(em.outputs[0], ms.inputs[2])
        nt.links.new(ms.outputs[0], out.inputs['Surface'])
        try: m.surface_render_method = 'DITHERED'
        except Exception: pass
    else: nt.links.new(em.outputs[0], out.inputs['Surface'])
    MATS[name] = m; return m
def set_col(m, hexc, shade=None):
    m.node_tree.nodes['base'].outputs[0].default_value = lin(hexc)
    m.node_tree.nodes['shade'].outputs[0].default_value = lin(shade or hexmul(hexc, SHADE_K))

def flat(name, hexc, strength=1.0, alpha=None, tex=None, blend=False):
    """unlit flat colour / texture (sky cards, glows, effects). alpha: constant opacity or texture alpha"""
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    em = nt.nodes.new('ShaderNodeEmission'); em.name = 'em'; em.inputs['Strength'].default_value = strength
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    a_out = None
    if tex:
        tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = img(tex); tx.interpolation = 'Linear'; tx.extension = 'CLIP'; tx.name = 'tex'
        if hexc:
            mu = nt.nodes.new('ShaderNodeMix'); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs['Factor'].default_value = 1.0
            nt.links.new(tx.outputs['Color'], mu.inputs[6]); mu.inputs[7].default_value = lin(hexc); mu.name = 'tint'; nt.links.new(mu.outputs[2], em.inputs['Color'])
        else: nt.links.new(tx.outputs['Color'], em.inputs['Color'])
        a_out = tx.outputs['Alpha']
    else:
        em.inputs['Color'].default_value = lin(hexc)
    if a_out is not None or alpha is not None:
        tr = nt.nodes.new('ShaderNodeBsdfTransparent'); ms = nt.nodes.new('ShaderNodeMixShader'); ms.name = 'amix'
        if a_out is not None and alpha is not None:
            mm = nt.nodes.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; mm.name = 'amul'; mm.inputs[1].default_value = alpha
            nt.links.new(a_out, mm.inputs[0]); nt.links.new(mm.outputs[0], ms.inputs['Fac'])
        elif a_out is not None: nt.links.new(a_out, ms.inputs['Fac'])
        else: ms.inputs['Fac'].default_value = alpha
        nt.links.new(tr.outputs[0], ms.inputs[1]); nt.links.new(em.outputs[0], ms.inputs[2]); nt.links.new(ms.outputs[0], out.inputs['Surface'])
        try: m.surface_render_method = 'BLENDED' if blend else 'DITHERED'
        except Exception: pass
        m.use_backface_culling = False
        try: m.use_transparent_shadow = True
        except Exception: pass
    else: nt.links.new(em.outputs[0], out.inputs['Surface'])
    MATS[name] = m; return m
def set_alpha(m, a):
    nt = m.node_tree
    if 'amul' in nt.nodes: nt.nodes['amul'].inputs[1].default_value = a
    elif 'amix' in nt.nodes: nt.nodes['amix'].inputs['Fac'].default_value = a
def set_strength(m, s): m.node_tree.nodes['em'].inputs['Strength'].default_value = s

# ---------------------------------------------------------------- ink outline (inverted hull)
INKS = {}
def ink_mat(hexc='#1A0E14'):
    if hexc in INKS: return INKS[hexc]
    m = bpy.data.materials.new('ink' + hexc); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value = lin(hexc)
    lp = nt.nodes.new('ShaderNodeLightPath'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(lp.outputs['Is Shadow Ray'], mx.inputs['Fac']); nt.links.new(e.outputs[0], mx.inputs[1]); nt.links.new(tr.outputs[0], mx.inputs[2])
    o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(mx.outputs[0], o.inputs['Surface'])
    m.use_backface_culling = True
    try: m.use_transparent_shadow = True
    except Exception: pass
    try: m.use_backface_culling_shadow = True
    except Exception: pass
    INKS[hexc] = m; return m
def add_ink(o, th, hexc='#1A0E14'):
    sc = sum(abs(x) for x in o.matrix_world.to_scale()) / 3 or 1
    sd = o.modifiers.new('ink', 'SOLIDIFY'); sd.thickness = th / sc; sd.offset = 1.0; sd.use_flip_normals = True; sd.use_rim = False
    sd.material_offset = len(o.data.materials); o.data.materials.append(ink_mat(hexc))
    return sd

# ---------------------------------------------------------------- geometry
def mesh_obj(name, bm, m=None, parent=None, smooth_=True):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth_:
        for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); link(o, parent)
    if m: me.materials.append(m)
    return o
def lathe(name, prof, seg=32, m=None, parent=None, cap_top=True, cap_bot=True, sy=1.0):
    bm = bmesh.new(); uv = bm.loops.layers.uv.new('UV'); rows = []
    for (r, z) in prof:
        rows.append([bm.verts.new((r * math.cos(2 * math.pi * i / seg), sy * r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)])
    n = len(prof)
    for k in range(n - 1):
        for i in range(seg):
            j = (i + 1) % seg
            f = bm.faces.new((rows[k][i], rows[k][j], rows[k + 1][j], rows[k + 1][i]))
            for l, uu, v_ in zip(f.loops, (i / seg, (i + 1) / seg, (i + 1) / seg, i / seg), (k / (n - 1),) * 2 + ((k + 1) / (n - 1),) * 2): l[uv].uv = (uu, v_)
    if cap_bot and prof[0][0] > 1e-4:
        c = bm.verts.new((0, 0, prof[0][1]))
        for i in range(seg): bm.faces.new((rows[0][(i + 1) % seg], rows[0][i], c))
    if cap_top and prof[-1][0] > 1e-4:
        c = bm.verts.new((0, 0, prof[-1][1]))
        for i in range(seg): bm.faces.new((rows[-1][i], rows[-1][(i + 1) % seg], c))
    return mesh_obj(name, bm, m, parent)
def uvsphere(name, r=1.0, seg=32, ring=16, m=None, parent=None):
    bm = bmesh.new(); bm.loops.layers.uv.new('UV'); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=ring, radius=r, calc_uvs=True)
    return mesh_obj(name, bm, m, parent)
def ball(name, r, loc, m, scale=(1, 1, 1), parent=None, seg=24):
    o = uvsphere(name, 1.0, seg, seg // 2, m, parent); o.location = loc; o.scale = (r * scale[0], r * scale[1], r * scale[2]); return o
def capsule(name, r, length, m=None, parent=None, seg=14, r2=None):
    r2 = r if r2 is None else r2
    prof = [(0.0001, -length - r2)] + [(r2 * math.sin(math.radians(a)), -length - r2 * math.cos(math.radians(a))) for a in range(20, 91, 35)] + \
           [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(0, 71, 35)] + [(0.0001, r)]
    return lathe(name, prof, seg, m, parent, False, False)
def rbox(name, size, loc, m, parent=None, rot=(0, 0, 0)):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    o = mesh_obj(name, bm, m, parent, smooth_=False); o.location = loc; o.rotation_euler = tuple(math.radians(a) for a in rot); return o
def cone(name, r, h, loc, m, parent=None, r2=0.0, seg=12, rot=(0, 0, 0)):
    o = lathe(name, [(r, 0), (max(r2, 0.0001), h)], seg, m, parent); o.location = loc; o.rotation_euler = tuple(math.radians(a) for a in rot); return o
def plane(name, w, h, loc, m, parent=None, rot=(90, 0, 0)):
    bm = bmesh.new(); uv = bm.loops.layers.uv.new('UV')
    vs = [bm.verts.new((x * w / 2, 0, z * h / 2)) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    f = bm.faces.new(vs)
    for l, c in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = c
    o = mesh_obj(name, bm, m, parent, False); o.location = loc; o.rotation_euler = tuple(math.radians(a - 90 if i == 0 else a) for i, a in enumerate(rot)); return o
def grid(name, w, d, n, m, loc=(0, 0, 0), fz=None, parent=None):
    """ground mesh (n x n quads), fz(x,y)->z height function, UV = world metres/10"""
    bm = bmesh.new(); uv = bm.loops.layers.uv.new('UV'); vs = []
    for j in range(n + 1):
        row = []
        for i in range(n + 1):
            x = -w / 2 + w * i / n; y = -d / 2 + d * j / n; z = fz(x + loc[0], y + loc[1]) if fz else 0.0
            row.append(bm.verts.new((x, y, z)))
        vs.append(row)
    for j in range(n):
        for i in range(n):
            f = bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
            for l in f.loops: l[uv].uv = ((l.vert.co.x + loc[0]) / 10.0, (l.vert.co.y + loc[1]) / 10.0)
    o = mesh_obj(name, bm, m, parent); o.location = loc; return o
def lump(o, s=0.08, sc=0.3, name=None):
    d = o.modifiers.new('lump', 'DISPLACE'); tx = bpy.data.textures.new((name or o.name) + '_t', 'CLOUDS'); tx.noise_scale = sc; d.texture = tx; d.strength = s; return d
def rock(name, r, loc, m, rnd, flat_=0.7, parent=None, ink=0.0):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
    for v in bm.verts:
        k = 1 + rnd.uniform(-0.18, 0.18); v.co = Vector((v.co.x * k, v.co.y * k, v.co.z * k * flat_))
        if v.co.z < -0.2 * flat_: v.co.z = -0.2 * flat_
    o = mesh_obj(name, bm, m, parent, smooth_=False); o.location = loc; o.scale = (r * rnd.uniform(0.8, 1.3), r * rnd.uniform(0.8, 1.2), r); o.rotation_euler = (0, 0, rnd.uniform(0, 6.3))
    if ink: add_ink(o, ink, '#3A1A2A')
    return o
def bend(o, ang, axis='X'):
    md = o.modifiers.new('bend', 'SIMPLE_DEFORM'); md.deform_method = 'BEND'; md.angle = math.radians(ang); md.deform_axis = axis; return md
def wave(o, h=0.03, w=0.4, sp=0.25, axis=None, falloff=0.0, start_pos=None):
    md = o.modifiers.new('wave', 'WAVE'); md.height = h; md.width = w; md.speed = sp; md.narrowness = 1.5
    if axis == 'X': md.use_y = False
    if axis == 'Y': md.use_x = False
    if falloff: md.falloff_radius = falloff
    return md
WAVES = []
def wave_t(md, t): md.time_offset = -t * FPS   # drive by film time (not scene frame)

# ---------------------------------------------------------------- camera
CAM = None
def camera():
    global CAM
    cd = bpy.data.cameras.new('Cam'); cd.lens = 28; cd.clip_start = 0.05; cd.clip_end = 6000; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24
    CAM = bpy.data.objects.new('Cam', cd); link(CAM); SC.camera = CAM; return CAM
camera()
def look(pos, tgt, fov=50, roll=0.0):
    """fov = vertical field of view (deg)"""
    CAM.location = Vector(pos); d = Vector(tgt) - Vector(pos)
    CAM.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    if roll: CAM.rotation_euler.rotate_axis('Z', math.radians(roll))
    CAM.data.lens = 12 / math.tan(math.radians(fov) / 2); CAM.data.dof.use_dof = False
def dof(dist, fstop=2.0):
    CAM.data.dof.use_dof = True; CAM.data.dof.aperture_fstop = fstop; CAM.data.dof.focus_distance = dist
def shake(t, amp=0.02, fr=13.0, seed=0.0):
    return V(math.sin(t * fr + seed) * amp + math.sin(t * fr * 2.3 + 1.7 + seed) * amp * 0.5, 0, math.sin(t * fr * 1.7 + 0.4 + seed) * amp)

# ---------------------------------------------------------------- face atlas on the egg head (front projection, object space)
def face_mat(name, skin, shade, atlas_path):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    meta = json.load(open(atlas_path[:-4] + '.json')); C, R = meta['cols'], meta['rows']
    df = nt.nodes.new('ShaderNodeBsdfDiffuse'); s2r = nt.nodes.new('ShaderNodeShaderToRGB'); nt.links.new(df.outputs[0], s2r.inputs[0])
    bw = nt.nodes.new('ShaderNodeRGBToBW'); nt.links.new(s2r.outputs['Color'], bw.inputs[0])
    rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.interpolation = 'CONSTANT'; rp.color_ramp.elements[1].position = TH * 0.8
    nt.links.new(bw.outputs[0], rp.inputs['Fac'])
    sk = nt.nodes.new('ShaderNodeRGB'); sk.name = 'skin'; sk.outputs[0].default_value = lin(skin)
    ss = nt.nodes.new('ShaderNodeRGB'); ss.name = 'skin_sh'; ss.outputs[0].default_value = lin(shade)
    skm = nt.nodes.new('ShaderNodeMix'); skm.data_type = 'RGBA'; nt.links.new(rp.outputs['Color'], skm.inputs['Factor']); nt.links.new(ss.outputs[0], skm.inputs[6]); nt.links.new(sk.outputs[0], skm.inputs[7])
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
    cmb = nt.nodes.new('ShaderNodeCombineXYZ')
    def lin_map(src, dst, nm):
        ma = nt.nodes.new('ShaderNodeMath'); ma.operation = 'MULTIPLY_ADD'; ma.inputs[1].default_value = 0.5; ma.inputs[2].default_value = 0.5; nt.links.new(src, ma.inputs[0])
        cl = nt.nodes.new('ShaderNodeClamp'); cl.inputs['Min'].default_value = 0.002; cl.inputs['Max'].default_value = 0.998; nt.links.new(ma.outputs[0], cl.inputs['Value'])
        mb = nt.nodes.new('ShaderNodeMath'); mb.operation = 'MULTIPLY_ADD'; mb.name = nm + '_cell'; mb.inputs[1].default_value = 1.0 / (C if nm == 'u' else R)
        nt.links.new(cl.outputs[0], mb.inputs[0]); nt.links.new(mb.outputs[0], dst)
    lin_map(sep.outputs['X'], cmb.inputs['X'], 'u'); lin_map(sep.outputs['Z'], cmb.inputs['Y'], 'v')
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = img(atlas_path); tx.interpolation = 'Linear'; tx.extension = 'CLIP'
    nt.links.new(cmb.outputs[0], tx.inputs['Vector'])
    fm = nt.nodes.new('ShaderNodeMapRange'); fm.inputs['From Min'].default_value = -0.1; fm.inputs['From Max'].default_value = -0.3; nt.links.new(sep.outputs['Y'], fm.inputs['Value'])
    al = nt.nodes.new('ShaderNodeMath'); al.operation = 'MULTIPLY'; nt.links.new(tx.outputs['Alpha'], al.inputs[0]); nt.links.new(fm.outputs['Result'], al.inputs[1])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(al.outputs[0], mx.inputs['Factor']); nt.links.new(skm.outputs[2], mx.inputs[6]); nt.links.new(tx.outputs['Color'], mx.inputs[7])
    em = nt.nodes.new('ShaderNodeEmission'); nt.links.new(mx.outputs[2], em.inputs['Color'])
    out = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(em.outputs[0], out.inputs['Surface'])
    m['C'] = C; m['R'] = R; m['names'] = meta['names']; return m
def set_face(m, expr):
    names = list(m['names']); i = names.index(expr) if expr in names else 0
    C, R = m['C'], m['R']; col, row = i % C, i // C; nt = m.node_tree
    nt.nodes['u_cell'].inputs[2].default_value = col / C; nt.nodes['v_cell'].inputs[2].default_value = (R - 1 - row) / R

# ---------------------------------------------------------------- anime character
ACHARS = []
class AChar:
    """
    root -> hips -> robe(lathe) / chest -> neck -> headr -> head(egg, face atlas) + hair + extras
    shoulders -> upper arm (sleeve) -> elbow -> forearm (bell sleeve) -> hand
    H = height (m), ~6.6 heads tall. Front of the character = -Y.
    """
    def __init__(self, key, atlas, H=1.8, skin='#F6D2B0', skin_sh='#D49A9A', robe='#F2EEE6', robe_sh=None, trim=None, sash=None,
                 sleeve_open=0.09, ink='#1A0E14', expr='neutral', loc=(0, 0, 0)):
        self.key = key; self.H = H; self.expr = None; self.ink = ink
        R = H / 13.2; self.R = R
        self.root = empty('A_' + key, loc)
        hip_z = H * 0.50; self.hip0 = hip_z
        self.hips = empty(key + '_hips', (0, 0, hip_z), self.root)
        self.parts = []; self.noink = []
        self.skinm = toon(key + '_skin', skin, skin_sh)
        robem = toon(key + '_robe', robe, robe_sh); self.robem = robem
        sh_z = H * 0.80 - hip_z           # shoulders relative to hips
        # robe from hem (ground) to neck: flared skirt, narrow waist, broad shoulders
        g = -hip_z + 0.015
        prof = [(H * 0.17, g), (H * 0.165, g + H * 0.06), (H * 0.14, g + H * 0.2), (H * 0.115, -H * 0.1), (H * 0.1, 0.0), (H * 0.093, H * 0.06),
                (H * 0.105, H * 0.17), (H * 0.112, sh_z - H * 0.06), (H * 0.1, sh_z - H * 0.01), (H * 0.06, sh_z + H * 0.025), (H * 0.035, sh_z + H * 0.04)]
        self.robe = lathe(key + '_robe', prof, 36, robem, self.hips, sy=0.72); self.parts.append(self.robe)
        self.robe_wave = wave(self.robe, H * 0.008, 0.25, 0.3)
        self.robe_wave.use_normal = False
        if trim:     # hem band
            tm = toon(key + '_trim', trim)
            hb = lathe(key + '_hem', [(H * 0.172, g - 0.002), (H * 0.168, g + H * 0.035)], 36, tm, self.hips, False, False, sy=0.73); self.parts.append(hb)
            self.hem = hb
        if sash:
            sm = toon(key + '_sash', sash)
            sb = lathe(key + '_sash', [(H * 0.097, -H * 0.02), (H * 0.096, H * 0.025)], 36, sm, self.hips, False, False, sy=0.74); self.parts.append(sb)
        self.neck = empty(key + '_neck', (0, 0, sh_z + H * 0.03), self.hips)
        nk = capsule(key + '_neckm', R * 0.32, R * 0.55, self.skinm, self.neck); nk.location = (0, 0, R * 0.6); self.parts.append(nk)
        self.headr = empty(key + '_headr', (0, 0, R * 0.62 + R * 0.95), self.neck)
        # egg head with a tapered chin (anime)
        bm = bmesh.new(); bm.loops.layers.uv.new('UV'); bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=24, radius=1.0, calc_uvs=True)
        for v in bm.verts:
            if v.co.z < 0:
                k = (-v.co.z) ** 1.5; v.co.x *= 1 - 0.36 * k; v.co.y = v.co.y * (1 - 0.18 * k) - 0.06 * k
                v.co.z *= 1.12
        self.head = mesh_obj(key + '_head', bm, None, self.headr); self.head.scale = (R * 0.93, R * 0.98, R * 1.0)
        self.headm = face_mat(key + '_face', skin, skin_sh, atlas); self.head.data.materials.append(self.headm); self.parts.append(self.head)
        for sx in (-1, 1):
            e = ball(key + '_ear', 1.0, (sx * R * 0.9, R * 0.05, -R * 0.12), self.skinm, (R * 0.1, R * 0.16, R * 0.22), self.headr); self.parts.append(e)
        # arms: wide sleeves (robe colour), hands skin
        self.arms = []; ua = H * 0.17; fa = H * 0.15
        for sx in (-1, 1):
            sh = empty(key + '_sh', (sx * H * 0.105, 0, sh_z - H * 0.025), self.hips)
            up = capsule(key + '_ua', H * 0.034, ua, robem, sh); self.parts.append(up)
            el = empty(key + '_el', (0, 0, -ua), sh)
            sl = lathe(key + '_sleeve', [(H * 0.032, 0.02), (H * 0.04, -fa * 0.5), (H * 0.05 + sleeve_open * 0.2, -fa * 0.92), (H * 0.046 + sleeve_open * 0.2, -fa * 0.95)], 18, robem, el, False, True)
            self.parts.append(sl)
            fo = capsule(key + '_fa', H * 0.02, fa * 0.75, self.skinm, el); self.parts.append(fo)
            hand = ball(key + '_hand', 1.0, (0, 0, -fa * 1.0), self.skinm, (R * 0.22, R * 0.12, R * 0.3), el); self.parts.append(hand)
            th = ball(key + '_thumb', 1.0, (-sx * R * 0.18, -R * 0.06, -fa * 0.95), self.skinm, (R * 0.07, R * 0.07, R * 0.15), el); self.parts.append(th)
            self.arms.append((sh, el))
        # sandals peeking under the hem
        for sx in (-1, 1):
            f = ball(key + '_foot', 1.0, (sx * H * 0.05, -H * 0.06, -hip_z + 0.03), toon(key + '_sandal', '#6A3A26'), (H * 0.035, H * 0.07, H * 0.022), self.hips); self.parts.append(f)
        self.capes = []; self.hairs = []; self.cape = None
        ACHARS.append(self)
        self._built = False
        self.set_expr(expr)
    def finish(self):
        bpy.context.view_layer.update()
        for o in self.parts:
            if o in self.noink: continue
            add_ink(o, self.R * (0.05 if o is self.head else 0.045), self.ink)
        self._built = True
    # ---- builders for hair / capes / extras
    def hair_mat(self, col, sh=None, hi=None): return toon(self.key + '_hair', col, sh, hi=hi)
    def cap(self, m, scale=1.08, line=0.35, part=0.0, back_low=-0.35):
        """skull cap: sphere shell, cut at the forehead hairline (with optional centre parting dip)"""
        R = self.R; h = uvsphere(self.key + '_cap', 1.0, 40, 20, m, self.headr); h.scale = (R * 0.98 * scale, R * 1.02 * scale, R * 1.04 * scale)
        bm = bmesh.new(); bm.from_mesh(h.data)
        kill = [v for v in bm.verts if (v.co.y < -0.1 and v.co.z < line + part * max(0.0, 0.25 - abs(v.co.x)) * 1.6 - 0.25 * v.co.x ** 2) or v.co.z < back_low]
        bmesh.ops.delete(bm, geom=kill, context='VERTS'); bm.to_mesh(h.data); bm.free(); self.parts.append(h); return h
    def lock(self, m, pos, rot, r, L, bend_=0.0, seg=10, tip=0.0001, wavy=0.0, name='lock'):
        """hair lock: tapered cone hanging along -Z from pos (head space), rotated (deg), optional bend; wavy -> wave modifier"""
        r *= self.R; L *= self.R
        o = lathe(self.key + '_' + name, [(r * 0.9, 0.0), (r, -L * 0.15), (r * 0.75, -L * 0.6), (tip, -L)], seg, m, self.headr)
        o.location = Vector(pos) * self.R; o.rotation_euler = tuple(math.radians(a) for a in rot); o.scale = (1.0, 0.55, 1.0)
        if bend_: bend(o, bend_, 'X')
        if wavy: self.hairs.append(wave(o, wavy, 0.35, 0.25))
        self.parts.append(o); return o
    def cape_add(self, m, w, L, top=0.0, lining=None, name='cape'):
        """cape hanging from the shoulders at the back: curved strip subdivided, wave modifier for wind"""
        H = self.H; bm = bmesh.new(); uv = bm.loops.layers.uv.new('UV'); nx, nz = 10, 14; vs = []
        for j in range(nz + 1):
            row = []; z = -L * j / nz; ww = w * (0.55 + 0.45 * j / nz)
            for i in range(nx + 1):
                a = math.pi * (0.15 + 0.7 * i / nx); x = -math.cos(a) * ww / 2; y = math.sin(a) * H * 0.07 + 0.03 * j / nz * H
                row.append(bm.verts.new((x, y, z)))
            vs.append(row)
        for j in range(nz):
            for i in range(nx):
                f = bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
                for l in f.loops: l[uv].uv = ((l.vert.co.x / w) + 0.5, -l.vert.co.z / L)
        o = mesh_obj(self.key + '_' + name, bm, m, self.hips); o.location = (0, H * 0.02, self.H * 0.80 - self.hip0 + top)
        sd = o.modifiers.new('thick', 'SOLIDIFY'); sd.thickness = 0.012; sd.offset = 0
        if lining: o.data.materials.append(lining); sd.material_offset = 1
        wv = wave(o, H * 0.025, 0.5, 0.35); wv.use_normal = False
        self.capes.append(wv); self.cape = o; self.parts.append(o); return o
    # ---- per-frame
    def set_expr(self, e):
        if e != self.expr: set_face(self.headm, e); self.expr = e
    def pose(self, loc=None, yaw=0.0, t=0.0, walk=0.0, lean=0.0, side=0.0, head=(0, 0, 0), armL=(5, 8, 10), armR=(5, 8, 10),
             bob=1.0, kneel=0.0, sit=0.0, float_=0.0, wind=1.0, scale=1.0):
        """armX = (forward deg, out deg, elbow bend deg); head = (nod, tilt, turn) deg; kneel/sit 0..1 lower the hips"""
        if loc is not None: self.root.location = Vector(loc)
        self.root.rotation_euler = (0, 0, math.radians(yaw)); self.root.scale = (scale,) * 3
        ph = t * walk * 2 * math.pi
        z = self.hip0 * (1 - 0.42 * kneel - 0.45 * sit) + float_ + (abs(math.sin(ph)) * 0.03 if walk else 0.004 * bob * math.sin(t * 2.4))
        self.hips.location = (0, 0, z)
        self.hips.rotation_euler = (math.radians(lean), math.radians(side), 0)
        self.headr.rotation_euler = (math.radians(head[0] + 1.2 * bob * math.sin(t * 1.9)), math.radians(head[1]), math.radians(head[2]))
        for i, (sh, el) in enumerate(self.arms):
            fw, out, bd = (armL, armR)[i]; s = 1 if i == 0 else -1
            a = fw + (math.sin(ph + i * math.pi) * 22 if walk else 1.5 * bob * math.sin(t * 1.7 + i))
            sh.rotation_euler = (math.radians(-a), math.radians(s * out), 0); el.rotation_euler = (math.radians(-bd), 0, 0)
        for w in self.capes: wave_t(w, t * wind); w.height = self.H * 0.025 * wind
        for w in self.hairs: wave_t(w, t * wind)
        wave_t(self.robe_wave, t * wind); self.robe_wave.height = self.H * 0.008 * wind
    def headw(self, up=0.0):
        bpy.context.view_layer.update(); return self.headr.matrix_world @ Vector((0, 0, up))
    def eyew(self): return self.headw(-self.R * 0.1)
    def handw(self, side='R'):
        bpy.context.view_layer.update(); sh, el = self.arms[1 if side == 'R' else 0]
        return el.matrix_world @ Vector((0, 0, -self.H * 0.15))
    def hide(self, h=True):
        for o in [self.root] + list(self.root.children_recursive): o.hide_render = h

def yaw_to(a, b):
    """yaw (deg) so a character at a faces point b (front = -Y)"""
    d = Vector(b) - Vector(a); return math.degrees(math.atan2(d.x, -d.y))

# ---------------------------------------------------------------- lip flap from words.json (speaker letter)
WORDS = json.load(open(D + 'words.json')) if os.path.exists(D + 'words.json') else []
def speaking(who, t):
    for w in WORDS:
        if w[3] == who and w[1] - 0.03 <= t <= w[2] + 0.02: return True
    return False
def mouth(who, t, base, talk, talk2=None):
    if not speaking(who, t): return base
    k = int(t * 11) % 3
    return (talk2 or talk) if k == 1 else (talk if k == 0 else base)

# ---------------------------------------------------------------- shots & render loop
SHOTS = []
def shot(name, t0, t1, fn, **fx): SHOTS.append(dict(name=name, t=t0, end=t1, fn=fn, **fx))
def active(t):
    for s in SHOTS:
        if s['t'] <= t < s['end']: return s
    return SHOTS[-1]
PRE = []
def run(outdir):
    mode = ARGV[0] if ARGV else 'stills'; os.makedirs(outdir, exist_ok=True)
    json.dump([{k: v for k, v in s.items() if k != 'fn'} for s in SHOTS], open(os.path.join(outdir, '_shots.json'), 'w'), indent=0)
    def render_at(t, path, shot_=None):
        s = shot_ or active(t); lt = t - s['t']
        for f_ in PRE: f_(t, s)
        s['fn'](lt, s['end'] - s['t'])
        bpy.context.view_layer.update()
        SC.render.filepath = path; bpy.ops.render.render(write_still=True)
    if mode == 'stills':
        only = [x for x in os.environ.get('ONLY', '').split(',') if x]
        for i, s in enumerate(SHOTS):
            if only and str(i) not in only and s['name'] not in only: continue
            for fr in [float(x) for x in os.environ.get('SFRAC', '0.5').split(',')]:
                t = s['t'] + (s['end'] - s['t']) * fr
                render_at(t, os.path.join(outdir, 'shot_%02d_%s_%02d.jpg' % (i, s['name'], int(fr * 100))), s)
    elif mode == 'tails':
        XF = int(os.environ.get('XF', '6')); td = os.path.join(outdir, 'tails'); os.makedirs(td, exist_ok=True)
        i0, i1 = [int(x) for x in (ARGV[2] if len(ARGV) > 2 else '1-999').split('-')]
        for i in range(max(1, i0), min(len(SHOTS) - 1, i1) + 1):
            prev, cur = SHOTS[i - 1], SHOTS[i]; f0 = math.ceil(cur['t'] * FPS)
            if cur.get('cut'): continue
            for k in range(XF):
                p = os.path.join(td, 'f%04d.jpg' % (f0 + k))
                if not os.path.exists(p): render_at((f0 + k) / FPS, p, prev)
    elif mode == 'frames':
        a, b = [int(x) for x in ARGV[2].split('-')]
        for f in range(a, b + 1, int(os.environ.get('FSTEP', '1'))):
            p = os.path.join(outdir, 'f%04d.jpg' % f)
            if os.path.exists(p): continue
            tmp = os.path.join(outdir, '_tmp%s' % os.environ.get('WID', '0'), 'r%04d.jpg' % f); os.makedirs(os.path.dirname(tmp), exist_ok=True)
            render_at(f / FPS, tmp); os.replace(tmp, p)
