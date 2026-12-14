# ===================================================================== KRESKÓWKA Blender core (NOT the Roblox pipeline)
# 2D drawn character cards (face camera) in a painted 3D world. Frame-by-frame python animation.
import bpy, math, os, sys, json, random
from mathutils import Vector, Euler
KR = '/tmp/claude-0/-home-user-owner-repo/3c88b56e-3afe-5f26-aa10-b67078d5c087/scratchpad/kr/'
ART = KR + 'art/chars/'
ARGV = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
FPS = 30
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
SC = bpy.context.scene; COL = SC.collection
SC.render.engine = 'BLENDER_EEVEE_NEXT'
SC.render.resolution_x = int(os.environ.get('RESX', '720')); SC.render.resolution_y = SC.render.resolution_x * 16 // 9
SC.render.resolution_percentage = 100; SC.render.fps = FPS
EE = SC.eevee; EE.taa_render_samples = int(os.environ.get('SAMPLES', '8'))
if os.environ.get('SIMP'): SC.render.use_simplify = True; SC.render.simplify_subdivision_render = int(os.environ['SIMP'])   # cap subsurf at render (memory)
EE.use_shadows = True; EE.shadow_ray_count = 1; EE.shadow_step_count = 4
EE.shadow_resolution_scale = float(os.environ.get('SHRES', '0.5'))  # 0.5: 3-4x faster on CPU, visually identical (tested k3)
try: EE.use_raytracing = os.environ.get('RT', '0') == '1'
except Exception: pass
SC.view_settings.view_transform = 'Standard'; SC.view_settings.look = 'None'; SC.view_settings.exposure = 0.0
SC.render.image_settings.file_format = 'JPEG'; SC.render.image_settings.quality = 93
SC.render.film_transparent = False

# ---------------------------------------------------------------- helpers
def lin1(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def lin(h, a=1.0):
    h = h.lstrip('#'); return (lin1(int(h[0:2], 16) / 255), lin1(int(h[2:4], 16) / 255), lin1(int(h[4:6], 16) / 255), a)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in(x): x = clamp(x); return x ** 3
def back(x, s=1.8): x = clamp(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def mix(a, b, k): return a + (b - a) * k
def vmix(a, b, k): return Vector(a).lerp(Vector(b), k)
def V(*a): return Vector(a)

MATS = {}
def mat(name, hexc, rough=0.8, emit=None, estr=0.0, metal=0.0, noise=0.0, nscale=2.0, spec=0.3):
    """painted material: optional noise colour variation (noise = strength)"""
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = lin(hexc); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    try: b.inputs['Specular IOR Level'].default_value = spec
    except Exception: pass
    if emit: b.inputs['Emission Color'].default_value = lin(emit); b.inputs['Emission Strength'].default_value = estr
    if noise > 0:
        nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = nscale; nz.inputs['Detail'].default_value = 3
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'
        rp = nt.nodes.new('ShaderNodeMapRange'); rp.inputs['To Min'].default_value = 1 - noise; rp.inputs['To Max'].default_value = 1 + noise * 0.4
        nt.links.new(nz.outputs['Fac'], rp.inputs['Value'])
        cm = nt.nodes.new('ShaderNodeCombineColor')
        for k in ('Red', 'Green', 'Blue'): nt.links.new(rp.outputs['Result'], cm.inputs[k])
        mx.inputs['Factor'].default_value = 1.0; mx.inputs[6].default_value = lin(hexc); nt.links.new(cm.outputs['Color'], mx.inputs[7])
        nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    MATS[name] = m; return m

def link(o, parent=None):
    COL.objects.link(o)
    if parent: o.parent = parent
    return o
def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None); o.location = loc; return link(o, parent)
def _prim(fn, name, loc, scale, m, parent, rot, bevel=0.0, smooth_=False, **kw):
    fn(location=(0, 0, 0), **kw); o = bpy.context.object; o.name = name
    COL.objects.unlink(o) if o.name in COL.objects and False else None
    o.location = loc; o.scale = scale; o.rotation_euler = rot
    if m: o.data.materials.append(m)
    if parent: o.parent = parent
    if bevel > 0:
        md = o.modifiers.new('bv', 'BEVEL'); md.width = bevel; md.segments = 2; md.limit_method = 'ANGLE'
    if smooth_:
        for p in o.data.polygons: p.use_smooth = True
    return o
def box(name, size, loc, m, parent=None, rot=(0, 0, 0), bevel=0.04):
    return _prim(bpy.ops.mesh.primitive_cube_add, name, loc, (size[0] / 2, size[1] / 2, size[2] / 2), m, parent, rot, bevel, size=2)
def cyl(name, r, h, loc, m, parent=None, rot=(0, 0, 0), verts=24, bevel=0.0, r2=None):
    if r2 is None:
        return _prim(bpy.ops.mesh.primitive_cylinder_add, name, loc, (r, r, h / 2), m, parent, rot, bevel, True, vertices=verts, radius=1, depth=2)
    return _prim(bpy.ops.mesh.primitive_cone_add, name, loc, (1, 1, h / 2), m, parent, rot, bevel, True, vertices=verts, radius1=r, radius2=r2, depth=2)
def sph(name, r, loc, m, parent=None, scale=None):
    o = _prim(bpy.ops.mesh.primitive_uv_sphere_add, name, loc, scale or (r, r, r), m, parent, (0, 0, 0), 0, True, segments=24, ring_count=12, radius=1)
    return o
def plane(name, w, h, loc, m, parent=None, rot=(0, 0, 0)):
    return _prim(bpy.ops.mesh.primitive_plane_add, name, loc, (w / 2, h / 2, 1), m, parent, rot, size=2)

IMGS = {}
def img(path):
    if path not in IMGS: IMGS[path] = bpy.data.images.load(path, check_existing=True)
    return IMGS[path]
def tex_mat(name, path, emit=1.0, shade=0.06):
    """drawn card material: texture with alpha, mostly self-lit so it keeps the drawn look, slight scene shading"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = img(path); tx.interpolation = 'Cubic'; tx.extension = 'CLIP'
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = emit
    df = nt.nodes.new('ShaderNodeBsdfDiffuse')
    ad = nt.nodes.new('ShaderNodeAddShader'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader')
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(tx.outputs['Color'], em.inputs['Color']); nt.links.new(tx.outputs['Color'], df.inputs['Color'])
    dfs = nt.nodes.new('ShaderNodeMixShader'); dfs.inputs['Fac'].default_value = shade
    nt.links.new(em.outputs[0], dfs.inputs[1]); nt.links.new(df.outputs[0], dfs.inputs[2])
    nt.links.new(tx.outputs['Alpha'], mx.inputs['Fac']); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(dfs.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs['Surface'])
    try: m.surface_render_method = 'DITHERED'
    except Exception: pass
    m['tex'] = tx.name
    return m
def set_tex(m, path): m.node_tree.nodes[m['tex']].image = img(path)

def text_img(path, lines, w=1024, h=512, bg='#F4EBD0', fg='#2A2420', font_size=110, border='#2A2420', sub=None):
    """called from system python (PIL) beforehand; kept here only as doc"""
    pass

# ---------------------------------------------------------------- world: sky, sun, ground
def setup_world(zen='#3F8FE0', hor='#BFE3FF', sun_e=3.2, sun_rot=(52, 0, 35), sun_col='#FFF1D6', amb=0.9):
    w = bpy.data.worlds.new('W'); SC.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'], sep.inputs[0])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = -0.05; mr.inputs['From Max'].default_value = 0.6
    nt.links.new(sep.outputs['Z'], mr.inputs['Value'])
    ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].color = lin(hor); ramp.color_ramp.elements[1].color = lin(zen)
    nt.links.new(mr.outputs['Result'], ramp.inputs['Fac'])
    bg = nt.nodes.new('ShaderNodeBackground'); bg.inputs['Strength'].default_value = amb; nt.links.new(ramp.outputs['Color'], bg.inputs['Color'])
    out = nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0], out.inputs[0])
    # world coordinates: use view direction instead of generated
    nt.links.remove(sep.inputs[0].links[0]); nt.links.new(tc.outputs['Window'], sep.inputs[0]) if False else nt.links.new(tc.outputs['Object'], sep.inputs[0])
    ld = bpy.data.lights.new('Sun', 'SUN'); ld.energy = sun_e; ld.color = lin(sun_col)[:3]; ld.angle = math.radians(2.5)
    sun = bpy.data.objects.new('Sun', ld); link(sun); sun.rotation_euler = tuple(math.radians(a) for a in sun_rot)
    return sun

CAM = None
def camera():
    global CAM
    cd = bpy.data.cameras.new('Cam'); cd.lens = 28; cd.clip_start = 0.05; cd.clip_end = 3000; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24
    CAM = bpy.data.objects.new('Cam', cd); link(CAM); SC.camera = CAM; return CAM
def look(pos, tgt, fov=50, roll=0.0):
    """fov = vertical field of view in degrees"""
    CAM.location = Vector(pos); d = Vector(tgt) - Vector(pos)
    q = d.to_track_quat('-Z', 'Y'); e = q.to_euler(); CAM.rotation_euler = e
    if roll: CAM.rotation_euler.rotate_axis('Z', math.radians(roll))
    CAM.data.lens = 12 / math.tan(math.radians(fov) / 2)
    CAM.data.dof.use_dof = False
def dof(focus_obj_or_dist, fstop=2.8):
    CAM.data.dof.use_dof = True; CAM.data.dof.aperture_fstop = fstop
    if isinstance(focus_obj_or_dist, (int, float)): CAM.data.dof.focus_distance = focus_obj_or_dist
    else: CAM.data.dof.focus_distance = (Vector(focus_obj_or_dist) - CAM.location).length
def orbit(center, radius, height, ang_deg):
    a = math.radians(ang_deg); c = Vector(center); return c + Vector((math.sin(a) * radius, -math.cos(a) * radius, height))

# ---------------------------------------------------------------- characters
INK = None
SHADOW_IMG = None
CHARS = []
def _shadow_mat():
    m = bpy.data.materials.new('blobshadow'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    tc = nt.nodes.new('ShaderNodeTexCoord'); gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (0, 0, 0)
    nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], gr.inputs[0])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Max'].default_value = 0.45; nt.links.new(gr.outputs['Fac'], mr.inputs['Value'])
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); bk = nt.nodes.new('ShaderNodeEmission'); bk.inputs['Color'].default_value = (0, 0, 0, 1)
    mx = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(mr.outputs['Result'], mx.inputs['Fac']); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(bk.outputs[0], mx.inputs[2])
    out = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(mx.outputs[0], out.inputs['Surface'])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    return m
SHM = None

class Char:
    """root (ground, yaw to camera) -> lean -> body card + neck -> head card; stick limbs."""
    def __init__(self, key, loc=(0, 0, 0), scale=1.0, wide=1.0, expr='neutral'):
        global INK, SHM
        if INK is None: INK = mat('ink', '#18161A', 0.6, spec=0.1)
        if SHM is None: SHM = _shadow_mat()
        self.key = key; self.expr = None; self.s = scale
        self.root = empty('C_' + key, loc); self.root.scale = (scale,) * 3
        self.lean = empty('lean', (0, 0, 0), self.root)
        bw, bh = 0.78 * wide, 0.92
        self.bw, self.bh = bw, bh
        self.hip_z = 0.95
        self.bodym = tex_mat('body_' + key, ART + key + '_body.png')
        self.body = plane('body', bw, bh, (0, 0, self.hip_z + bh / 2 - 0.08), self.bodym, self.lean, (math.radians(90), 0, 0))
        self.neck = empty('neck', (0, -0.01, self.hip_z + bh - 0.12), self.lean)
        self.headm = tex_mat('head_' + key, ART + key + '_neutral.png')
        hs = 1.25  # head card is 1.0 wide x 1.5 tall (hat room); head circle diameter ~0.94*1.25
        self.head = plane('head', hs, hs * 1.5, (0, -0.02, hs * 0.5 + 0.12), self.headm, self.neck, (math.radians(90), 0, 0))
        # stick limbs
        self.legs = []; self.arms = []
        for sx in (-1, 1):
            hip = empty('hip', (sx * 0.17, -0.005, self.hip_z), self.lean)
            leg = cyl('leg', 0.028, 1.0, (0, 0, -0.5), INK, hip); shoe = sph('shoe', 0.09, (0.05 * sx, -0.02, -0.96), INK, hip, (0.11, 0.08, 0.06))
            shoe.parent = hip; self.legs.append((hip, leg, shoe))
            sh = empty('sh', (sx * (bw / 2 - 0.06), -0.006, self.hip_z + bh * 0.62), self.lean)
            arm = cyl('arm', 0.024, 0.62, (0, 0, -0.31), INK, sh); hand = sph('hand', 0.065, (0, 0, -0.62), INK, sh)
            self.arms.append((sh, arm, hand))
        self.shadow = plane('shadow', 1.3, 0.7, (0, 0, 0.02), SHM, self.root)
        self.prop_hand = None
        self.set_expr(expr); CHARS.append(self)
    def set_expr(self, e):
        if e != self.expr: set_tex(self.headm, ART + f'{self.key}_{e}.png'); self.expr = e
    def pose(self, loc=None, t=0.0, walk=0.0, face_cam=True, lean=0.0, lean_side=0.0, head_tilt=0.0, bob=1.0,
             armL=(-8, 0), armR=(8, 0), jump=0.0, yaw_off=0.0, squash=0.0):
        """armX = (swing forward/back deg around X, out-to-side deg around Y). walk = cycles/sec (0 = idle)"""
        if loc is not None: self.root.location = Vector(loc)
        self._face = face_cam; self._yoff = yaw_off
        ph = t * walk * 2 * math.pi
        self.lean.location = (0, 0, jump + (abs(math.sin(ph)) * 0.08 if walk else 0.02 * bob * math.sin(t * 3.1)))
        self.lean.rotation_euler = (math.radians(lean), math.radians(lean_side), 0)
        self.lean.scale = (1 + squash * 0.5, 1, 1 - squash)
        self.neck.rotation_euler = (0, math.radians(head_tilt + 2.5 * bob * math.sin(t * 2.3)), 0)
        for i, (hip, leg, shoe) in enumerate(self.legs):
            a = math.sin(ph + i * math.pi) * 28 if walk else 0
            hip.rotation_euler = (math.radians(a), 0, 0)
        for i, (sh, arm, hand) in enumerate(self.arms):
            sw, out = (armL, armR)[i]; side = -1 if i == 0 else 1
            a = sw + (math.sin(ph + i * math.pi + math.pi) * 22 if walk else 0)
            sh.rotation_euler = (math.radians(a), math.radians(side * out), 0)
    def headw(self, up=0.0):
        bpy.context.view_layer.update(); return self.neck.matrix_world @ Vector((0, 0, 0.43 + up))
    def face(self):
        if getattr(self, '_face', True) and CAM:
            d = CAM.location - self.root.location; self.root.rotation_euler = (0, 0, math.atan2(d.x, -d.y) + math.radians(getattr(self, '_yoff', 0.0)))
    def hide(self, h=True):
        for o in [self.root] + list(self.root.children_recursive): o.hide_render = h

def talk_expr(t, base='talk', alt='neutral', rate=9.0):
    return base if int(t * rate) % 2 == 0 else alt

# ---------------------------------------------------------------- shots & render loop
SHOTS = []
POST = []   # callables run after each shot function (e.g. culling rain near the lens)
def shot(name, t0, t1, fn): SHOTS.append(dict(name=name, t=t0, end=t1, fn=fn))
def words(path):
    return json.load(open(path))
def active(t):
    for s in SHOTS:
        if s['t'] <= t < s['end']: return s
    return SHOTS[-1]
def run(outdir, pre=None):
    """modes: stills (SFRAC/ONLY env) | frames a-b (RESUME) | probe"""
    mode = ARGV[0] if ARGV else 'stills'; os.makedirs(outdir, exist_ok=True)
    json.dump([{k: v for k, v in s.items() if k != 'fn'} for s in SHOTS], open(os.path.join(outdir, '_shots.json'), 'w'), indent=0)
    def render_at(t, path, shot_=None):
        s = shot_ or active(t); lt = t - s['t']
        for c in CHARS: c.hide(False)
        if pre: pre(t)
        s['fn'](lt, s['end'] - s['t'])
        for f_ in POST: f_()
        for c in CHARS: c.face()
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
        # previous shot continued for XF frames past its end (for motion crossfades)
        XF = int(os.environ.get('XF', '7')); td = os.path.join(outdir, 'tails'); os.makedirs(td, exist_ok=True)
        rng_ = ARGV[2] if len(ARGV) > 2 else '1-999'; i0, i1 = [int(x) for x in rng_.split('-')]
        for i in range(max(1, i0), min(len(SHOTS) - 1, i1) + 1):
            prev, cur = SHOTS[i - 1], SHOTS[i]; f0 = math.ceil(cur['t'] * FPS)
            for k in range(XF):
                p = os.path.join(td, 'f%04d.jpg' % (f0 + k))
                if os.path.exists(p): continue
                render_at((f0 + k) / FPS, p, prev)
    elif mode == 'frames':
        a, b = [int(x) for x in ARGV[2].split('-')]
        for f in range(a + int(os.environ.get('FOFF', '0')), b + 1, int(os.environ.get('FSTEP', '1'))):
            p = os.path.join(outdir, 'f%04d.jpg' % f)
            if os.path.exists(p): continue
            tmp = os.path.join(outdir, '_tmp%s' % os.environ.get('WID', '0'), 'r%04d.jpg' % f); os.makedirs(os.path.dirname(tmp), exist_ok=True)
            render_at(f / FPS, tmp); os.replace(tmp, p)
