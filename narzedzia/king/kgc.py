# ===================================================================== KING-style character (styl „The Invincible King”)
# sphere head with a drawn 2D face (atlas, front projection), bean/barrel torso (lathe, UV), tube limbs, mitten hands,
# 3D ears / hair / beard, inverted-hull ink outline on everything. Requires kb.py imported first (scene set-up + helpers).
import bpy, math, json, os, bmesh
from mathutils import Vector
from kb import lin, link, empty, MATS, img, COL

def _mesh_obj(name, bm, m=None, parent=None, smooth=True):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth:
        for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); link(o, parent)
    if m: me.materials.append(m)
    return o

def lathe(name, prof, seg=32, m=None, parent=None, cap_top=True, cap_bot=True):
    """prof = [(r, z), ...] bottom->top. UV: u = angle/2pi (front -Y at u=0.75), v = 0..1 along profile"""
    bm = bmesh.new(); uv = bm.loops.layers.uv.new('UV'); rows = []
    for (r, z) in prof:
        rows.append([bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)])
    n = len(prof); vs = [k / (n - 1) for k in range(n)]
    for k in range(n - 1):
        for i in range(seg):
            j = (i + 1) % seg
            f = bm.faces.new((rows[k][i], rows[k][j], rows[k + 1][j], rows[k + 1][i]))
            us = (i / seg, (i + 1) / seg, (i + 1) / seg, i / seg); vv = (vs[k], vs[k], vs[k + 1], vs[k + 1])
            for l, uu, v_ in zip(f.loops, us, vv): l[uv].uv = (uu, v_)
    if cap_bot and prof[0][0] > 1e-4:
        c = bm.verts.new((0, 0, prof[0][1]))
        for i in range(seg): bm.faces.new((rows[0][(i + 1) % seg], rows[0][i], c))
    if cap_top and prof[-1][0] > 1e-4:
        c = bm.verts.new((0, 0, prof[-1][1]))
        for i in range(seg): bm.faces.new((rows[-1][i], rows[-1][(i + 1) % seg], c))
    return _mesh_obj(name, bm, m, parent)

def uvsphere(name, r=1.0, seg=48, ring=24, m=None, parent=None):
    bm = bmesh.new(); bm.loops.layers.uv.new('UV')   # round 4: without a UV layer calc_uvs did nothing (textures on spheres never showed)
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=ring, radius=r, calc_uvs=True)
    return _mesh_obj(name, bm, m, parent)

def capsule(name, r, length, m=None, parent=None, seg=16):
    """capsule along -Z from origin (limb segment)"""
    prof = [(0.0001, -length - r)] + [(r * math.sin(math.radians(a)), -length - r * math.cos(math.radians(a))) for a in range(15, 91, 15)] + \
           [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(0, 76, 15)] + [(0.0001, r)]
    return lathe(name, prof, seg, m, parent, False, False)

# ---------------------------------------------------------------- materials
INKM = None
def ink_mat():
    global INKM
    if INKM is None:
        INKM = bpy.data.materials.new('kg_ink'); INKM.use_nodes = True; nt = INKM.node_tree; nt.nodes.clear()
        e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (0.027, 0.0028, 0.0015, 1)   # #2E0905 dark red-brown (reference ink)
        lp = nt.nodes.new('ShaderNodeLightPath'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(lp.outputs['Is Shadow Ray'], mx.inputs['Fac']); nt.links.new(e.outputs[0], mx.inputs[1]); nt.links.new(tr.outputs[0], mx.inputs[2])
        o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(mx.outputs[0], o.inputs['Surface'])
        INKM.use_backface_culling = True
        try: INKM.use_transparent_shadow = True
        except Exception: pass
        try: INKM.use_backface_culling_shadow = True
        except Exception: pass
    return INKM

MATTE = os.environ.get('MATTE', '1') == '1'; FILL = float(os.environ.get('FILL', '0.35'))
def soft_mat(name, hexc, rough=0.55, spec=0.35, fill=0.10, tex=None, metal=0.0, sheen=0.0):
    """soft shaded cartoon material: principled + a little emission fill so shadow sides stay colourful (reference look)"""
    if name in MATS: return MATS[name]
    if MATTE and metal <= 0.0: rough, spec, sheen = 1.0, 0.0, 0.0; fill = max(fill, FILL)   # round 2: matte, near-flat shading
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    try: b.inputs['Specular IOR Level'].default_value = spec
    except Exception: pass
    if sheen:
        try: b.inputs['Sheen Weight'].default_value = sheen
        except Exception: pass
    if tex:
        tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = img(tex); tx.interpolation = 'Linear'
        col = tx.outputs['Color']
    else:
        rgb = nt.nodes.new('ShaderNodeRGB'); rgb.outputs[0].default_value = lin(hexc); col = rgb.outputs[0]
    nt.links.new(col, b.inputs['Base Color'])
    if fill > 0:
        nt.links.new(col, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = fill
    MATS[name] = m; return m

def head_mat(name, skin, atlas_path):
    """skin colour (node 'skin', animatable per frame) + drawn face from atlas projected on the front of the head (object space x,z)"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 1.0 if MATTE else 0.42
    try: b.inputs['Specular IOR Level'].default_value = 0.0 if MATTE else 0.45
    except Exception: pass
    meta = json.load(open(atlas_path[:-4] + '.json')); C, R = meta['cols'], meta['rows']
    sk = nt.nodes.new('ShaderNodeRGB'); sk.name = 'skin'; sk.outputs[0].default_value = lin(skin)
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
    # u = ((x*.5+.5) + col)/C ; v = ((z*.5+.5) + (R-1-row))/R  -> mapping node scale/offset set per expression
    cmb = nt.nodes.new('ShaderNodeCombineXYZ')
    def lin_map(src, dst, nm):
        ma = nt.nodes.new('ShaderNodeMath'); ma.operation = 'MULTIPLY_ADD'; ma.name = nm
        ma.inputs[1].default_value = 0.5; ma.inputs[2].default_value = 0.5; nt.links.new(src, ma.inputs[0])
        mb = nt.nodes.new('ShaderNodeMath'); mb.operation = 'MULTIPLY_ADD'; mb.name = nm + '_cell'
        mb.inputs[1].default_value = 1.0 / (C if nm == 'u' else R); mb.inputs[2].default_value = 0.0
        # clamp inside the cell so neighbours never bleed
        cl = nt.nodes.new('ShaderNodeClamp'); cl.inputs['Min'].default_value = 0.002; cl.inputs['Max'].default_value = 0.998
        nt.links.new(ma.outputs[0], cl.inputs['Value']); nt.links.new(cl.outputs[0], mb.inputs[0]); nt.links.new(mb.outputs[0], dst)
    lin_map(sep.outputs['X'], cmb.inputs['X'], 'u'); lin_map(sep.outputs['Z'], cmb.inputs['Y'], 'v')
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = img(atlas_path); tx.interpolation = 'Linear'; tx.extension = 'CLIP'; tx.name = 'face'
    nt.links.new(cmb.outputs[0], tx.inputs['Vector'])
    # front mask: only where object-space y < -0.05 (front hemisphere)
    fm = nt.nodes.new('ShaderNodeMapRange'); fm.inputs['From Min'].default_value = -0.05; fm.inputs['From Max'].default_value = -0.25
    nt.links.new(sep.outputs['Y'], fm.inputs['Value'])
    al = nt.nodes.new('ShaderNodeMath'); al.operation = 'MULTIPLY'; nt.links.new(tx.outputs['Alpha'], al.inputs[0]); nt.links.new(fm.outputs['Result'], al.inputs[1])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(al.outputs[0], mx.inputs['Factor'])
    nt.links.new(sk.outputs[0], mx.inputs[6]); nt.links.new(tx.outputs['Color'], mx.inputs[7])
    nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    nt.links.new(mx.outputs[2], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = FILL if MATTE else 0.12
    m['C'] = C; m['R'] = R; m['names'] = meta['names']
    return m

HAIRLINE = float(os.environ.get('HAIRLINE', '0.52'))

def hand_mat(name, skin):
    """mitten hand: skin + 3 dark finger-separation lines on the lower half (object space: hand hangs along -Z, fingers split along X)"""
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 1.0
    try: b.inputs['Specular IOR Level'].default_value = 0.0
    except Exception: pass
    tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp.inputs[0])
    def M(op, a, bb=None, c=None):
        n = nt.nodes.new('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((a, bb, c)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: nt.links.new(v, n.inputs[i])
        return n.outputs[0]
    # stripes at x = -0.33, 0, 0.33 : |fract(x*1.5+0.5) - 0.5| < 0.06
    fx = M('FRACT', M('MULTIPLY_ADD', sp.outputs['X'], 1.5, 0.5)); d = M('ABSOLUTE', M('SUBTRACT', fx, 0.5))
    line = M('LESS_THAN', d, 0.07)
    inner = M('LESS_THAN', M('ABSOLUTE', sp.outputs['X']), 0.55)          # not the outer ones
    low = M('LESS_THAN', sp.outputs['Z'], -0.05)                           # lower half (fingers)
    k = M('MULTIPLY', M('MULTIPLY', line, inner), low)
    sk = nt.nodes.new('ShaderNodeRGB'); sk.outputs[0].default_value = lin(skin)
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(k, mx.inputs['Factor'])
    nt.links.new(sk.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (0.027, 0.0028, 0.0015, 1)
    nt.links.new(mx.outputs[2], b.inputs['Base Color']); nt.links.new(mx.outputs[2], b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value = FILL
    MATS[name] = m; return m

def set_face(m, expr):
    names = list(m['names']); i = names.index(expr) if expr in names else 0
    C, R = m['C'], m['R']; col, row = i % C, i // C
    nt = m.node_tree
    nt.nodes['u_cell'].inputs[2].default_value = col / C
    nt.nodes['v_cell'].inputs[2].default_value = (R - 1 - row) / R

def set_skin(m, hexc):
    m.node_tree.nodes['skin'].outputs[0].default_value = lin(hexc)

def mix_hex(a, b, k):
    a = a.lstrip('#'); b = b.lstrip('#')
    ca = [int(a[i:i + 2], 16) for i in (0, 2, 4)]; cb = [int(b[i:i + 2], 16) for i in (0, 2, 4)]
    return '#%02X%02X%02X' % tuple(int(x + (y - x) * k) for x, y in zip(ca, cb))

def add_ink(o, th):
    sc = sum(abs(x) for x in o.matrix_world.to_scale()) / 3 or 1
    sd = o.modifiers.new('ink', 'SOLIDIFY'); sd.thickness = th / sc; sd.offset = 1.0; sd.use_flip_normals = True; sd.use_rim = False
    sd.material_offset = len(o.data.materials); o.data.materials.append(ink_mat())

# ---------------------------------------------------------------- character
KCHARS = []
class KChar:
    """
    root(ground) -> hips -> torso(lathe) -> neck -> head(sphere, face atlas) + ears + hair + beard + hat
    shoulders -> upper arm -> elbow -> forearm + hand ; hips -> thigh -> knee -> shin + foot
    sizes in metres; H = total height. head R ~ H/7.4 (≈3.7 heads tall)
    """
    def __init__(self, key, atlas, loc=(0, 0, 0), H=1.6, skin='#F0BE78', cloth='#F4F1E8', cloth_tex=None, sleeve='skin',
                 legc=None, shoe='#7A4A2A', girth=1.0, belly=0.0, hair=None, hairc='#1A1414', beard=None, beardc='#F6F4EE',
                 hat=None, ink=None, skirt=0.0, head_k=1.0, expr='neutral'):
        self.key = key; self.H = H; self.skin = skin; self.expr = None
        R = H / 6.0 * head_k; self.R = R
        leg = H * 0.21; torso_h = H - leg - 2 * R * 0.93
        self.root = empty('K_' + key, loc)
        self.hips = empty(key + '_hips', (0, 0, leg), self.root)
        self.leg0 = leg   # rest hip height (pose() must not read back its own previous output)
        inkw = ink or R * 0.055
        skinm = soft_mat(key + '_skin', skin, 0.5, 0.35, 0.12)
        clothm = soft_mat(key + '_cloth', cloth, 0.7, 0.25, 0.10, tex=cloth_tex)
        # torso profile: barrel/bean, optional skirt flare at bottom
        w = R * 0.92 * girth
        prof = [(w * (0.72 + skirt), -leg * 0.22 * (1 if skirt else 0) - 0.02), (w * (0.9 + skirt * 0.8), 0.02), (w * (1.0 + belly * 0.35), torso_h * 0.28),
                (w * (1.0 + belly * 0.5), torso_h * 0.5), (w * 0.95, torso_h * 0.74), (w * 0.78, torso_h * 0.92), (w * 0.45, torso_h * 1.02), (R * 0.25, torso_h * 1.06)]
        self.torso = lathe(key + '_torso', prof, 40, clothm, self.hips)
        self.neck = empty(key + '_neck', (0, 0, torso_h * 0.98), self.hips)
        self.headr = empty(key + '_headr', (0, 0, R * 0.86), self.neck)
        self.head = uvsphere(key + '_head', 1.0, 48, 24, None, self.headr); self.head.scale = (R * 1.02, R * 0.96, R * 0.98)
        self.headm = head_mat(key + '_headm', skin, atlas); self.head.data.materials.append(self.headm)
        self.parts = [self.torso, self.head]
        for sx in (-1, 1):
            e = uvsphere(key + '_ear', 1.0, 16, 8, skinm, self.headr); e.location = (sx * R * 1.0, R * 0.05, -R * 0.02); e.scale = (R * 0.10, R * 0.13, R * 0.17)
            self.parts.append(e)
        # hair / beard / hat
        if hair == 'cap':
            hm = soft_mat(key + '_hair', hairc, 0.55, 0.3, 0.06)
            h = uvsphere(key + '_hairo', 1.0, 40, 20, hm, self.headr); h.scale = (R * 1.07, R * 1.03, R * 1.05)
            bm = bmesh.new(); bm.from_mesh(h.data)
            kill = [v for v in bm.verts if (v.co.z < HAIRLINE - 0.25 * max(0.0, abs(v.co.x) - 0.5) and v.co.y < -0.2) or v.co.z < -0.25]
            bmesh.ops.delete(bm, geom=kill, context='VERTS'); bm.to_mesh(h.data); bm.free(); self.parts.append(h)
        elif hair == 'hood':       # round 2: dark hood framing the face (fortune teller, like the reference poisoner)
            hm = soft_mat(key + '_hair', hairc, 1.0, 0.0, 0.12)
            h = uvsphere(key + '_hood', 1.0, 48, 24, hm, self.headr); h.scale = (R * 1.16, R * 1.13, R * 1.15)
            bm = bmesh.new(); bm.from_mesh(h.data)
            kill = [v for v in bm.verts if v.co.y < -0.15 and (v.co.x / 0.78) ** 2 + ((v.co.z + 0.1) / 0.76) ** 2 < 1.0]   # round 3: oval face opening
            bmesh.ops.delete(bm, geom=kill, context='VERTS'); bm.to_mesh(h.data); bm.free()
            pk = lathe(key + '_peak', [(R * 0.55, 0), (R * 0.3, R * 0.45), (R * 0.02, R * 0.8)], 24, hm, self.headr)
            pk.location = (0, R * 0.35, R * 0.75); pk.rotation_euler = (math.radians(35), 0, 0)
            fr = uvsphere(key + '_fringe', 1.0, 32, 16, soft_mat(key + '_fr', '#160C10', 1.0, 0.0, 0.1), self.headr); fr.scale = (R * 1.03, R * 1.0, R * 1.02)
            bm = bmesh.new(); bm.from_mesh(fr.data)
            kill = [v for v in bm.verts if v.co.z < 0.46 - 0.1 * v.co.x * v.co.x]
            bmesh.ops.delete(bm, geom=kill, context='VERTS'); bm.to_mesh(fr.data); bm.free()
            self.parts += [h, pk, fr]
        elif hair == 'fringe':     # bald on top, ring of hair at the back/sides (old man)
            hm = soft_mat(key + '_hair', hairc, 0.8, 0.2, 0.08, sheen=0.4)
            h = uvsphere(key + '_hairo', 1.0, 40, 20, hm, self.headr); h.scale = (R * 1.1, R * 1.1, R * 1.05)
            bm = bmesh.new(); bm.from_mesh(h.data)
            kill = [v for v in bm.verts if v.co.y < -0.2 or v.co.z > 0.02 + 0.22 * max(0.0, v.co.y) or v.co.z < -0.5]
            bmesh.ops.delete(bm, geom=kill, context='VERTS'); bm.to_mesh(h.data); bm.free()
            d = h.modifiers.new('lump', 'DISPLACE'); tx = bpy.data.textures.new(key + '_cl', 'CLOUDS'); tx.noise_scale = 0.12; d.texture = tx; d.strength = 0.16
            self.parts.append(h)
        self.noink = []
        if beard:
            # round 2: "crumpled foil" beard - wedge under the mouth, subdivided + strong fine noise, jagged rim, no ink
            bmat = soft_mat(key + '_beard', beardc, 1.0, 0.0, 0.10)
            L_ = 1.6 if beard == 'long' else 0.8
            prof = [(0.04, -L_), (0.22, -L_ * 0.9), (0.36, -L_ * 0.75), (0.5, -L_ * 0.55), (0.62, -L_ * 0.38), (0.7, -L_ * 0.2), (0.75, -0.05), (0.74, 0.06), (0.62, 0.15)]
            b = lathe(key + '_beard', [(r * R, z * R) for r, z in prof], 48, bmat, self.headr)
            b.location = (0, -R * 0.5, -R * 0.8); b.scale = (1.0, 0.6, 1.0)
            ss = b.modifiers.new('sub', 'SUBSURF'); ss.levels = 2; ss.render_levels = 2
            tx = bpy.data.textures.new(key + '_bcl', 'CLOUDS'); tx.noise_scale = 0.035; tx.noise_depth = 2; tx.noise_basis = 'IMPROVED_PERLIN'
            d = b.modifiers.new('crumple', 'DISPLACE'); d.texture = tx; d.strength = R * 0.13; d.mid_level = 0.5
            tx2 = bpy.data.textures.new(key + '_bcl2', 'CLOUDS'); tx2.noise_scale = 0.08
            d2 = b.modifiers.new('lump', 'DISPLACE'); d2.texture = tx2; d2.strength = R * 0.1
            self.parts.append(b); self.noink.append(b)
        if hat == 'wreath':
            gm = soft_mat('gold', '#E8A61C', 1.0, 0.0, 0.3)
            bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.075, major_segments=48, minor_segments=8)
            t = bpy.context.object; t.name = key + '_wreath'; COL.objects.unlink(t) if False else None
            t.parent = self.headr; t.location = (0, 0, R * 0.56); t.scale = (R * 0.87, R * 0.83, R); t.rotation_euler = (math.radians(-8), 0, 0)
            t.data.materials.append(gm); self.parts.append(t)
        # arms
        arm_r = R * 0.22; ua = torso_h * 0.42; fa = torso_h * 0.42
        armm = skinm if sleeve == 'skin' else soft_mat(key + '_sleeve', sleeve, 0.7, 0.25, 0.1)
        self.arms = []
        for sx in (-1, 1):
            sh = empty(key + '_sh', (sx * w * 0.93, 0, torso_h * 0.80), self.hips)
            up = capsule(key + '_ua', arm_r, ua, armm, sh)
            el = empty(key + '_el', (0, 0, -ua), sh)
            fo = capsule(key + '_fa', arm_r * 0.92, fa * 0.75, armm, el)
            hand = uvsphere(key + '_hand', 1.0, 24, 12, hand_mat(key + '_handm', skin), el); hand.location = (0, 0, -fa * 0.95); hand.scale = (R * 0.3, R * 0.22, R * 0.34)
            th = uvsphere(key + '_thumb', 1.0, 12, 6, skinm, el); th.location = (-sx * R * 0.24, -R * 0.08, -fa * 0.84); th.scale = (R * 0.1, R * 0.1, R * 0.15)
            th.rotation_euler = (0, math.radians(-sx * 30), 0)
            self.arms.append((sh, el)); self.parts += [up, fo, hand, th]
        # legs
        leg_r = R * (0.2 if legc else 0.12); legm = soft_mat(key + '_leg', legc, 0.6, 0.3, 0.1) if legc else skinm
        shoem = soft_mat(key + '_shoe', shoe, 0.6, 0.3, 0.08)
        self.legs = []
        for sx in (-1, 1):
            hp = empty(key + '_hip', (sx * w * 0.45, 0, 0.02), self.hips)
            th_ = capsule(key + '_th', leg_r, leg * 0.48, legm, hp)
            kn = empty(key + '_kn', (0, 0, -leg * 0.5), hp)
            sh_ = capsule(key + '_sn', leg_r * 0.95, leg * 0.42, legm, kn)
            ft = uvsphere(key + '_foot', 1.0, 20, 10, shoem, kn); ft.location = (0, -R * 0.12, -leg * 0.5 + R * 0.02); ft.scale = (R * 0.17, R * 0.27, R * 0.11)
            self.legs.append((hp, kn)); self.parts += [th_, sh_, ft]
        bpy.context.view_layer.update()
        for o in self.parts:
            if o not in getattr(self, 'noink', ()): add_ink(o, inkw * (1.2 if o is self.head else 1.0))
        self.set_expr(expr); KCHARS.append(self)

    # ------------------------------------------------------------ per-frame control
    def set_expr(self, e):
        if e != self.expr: set_face(self.headm, e); self.expr = e
    def set_sick(self, k):
        """0 = normal skin, 1 = poisoned/sick green-yellow"""
        set_skin(self.headm, mix_hex(self.skin, '#B9D24A', k))
    def pose(self, loc=None, yaw=0.0, t=0.0, walk=0.0, lean=0.0, side=0.0, head=(0, 0, 0), armL=(10, 10, 15), armR=(10, 10, 15),
             legL=(0, 0), legR=(0, 0), bob=1.0, sit=0.0, lie=0.0, jump=0.0, squash=0.0):
        """armX = (forward swing deg, out to side deg, elbow bend deg); legX = (thigh forward deg, knee bend deg)
           head = (nod deg, tilt deg, turn deg); sit 0..1 bends hips/knees 90; lie = fall backwards angle 0..1 (stiff plank)"""
        if loc is not None: self.root.location = Vector(loc)
        ph = t * walk * 2 * math.pi
        self.root.rotation_euler = (math.radians(-90 * lie), 0, math.radians(yaw))
        leg = self.leg0
        self.hips.location = (0, 0, (leg if not sit else leg * (1 - 0.55 * sit)) + jump + (abs(math.sin(ph)) * 0.04 * self.H if walk else 0.006 * bob * self.H * math.sin(t * 3.0)))
        self.hips.location.z = self.hips.location.z if lie == 0 else self.hips.location.z
        self.hips.rotation_euler = (math.radians(lean), math.radians(side), 0)
        self.hips.scale = (1 + squash * 0.4, 1 + squash * 0.4, 1 - squash)
        self.headr.rotation_euler = (math.radians(head[0] + 1.5 * bob * math.sin(t * 2.2)), math.radians(head[1]), math.radians(head[2]))
        for i, (sh, el) in enumerate(self.arms):
            fw, out, bend = (armL, armR)[i]; s = 1 if i == 0 else -1   # round 2: positive 'out' = away from the body
            a = fw + (math.sin(ph + i * math.pi) * 30 if walk else 2 * bob * math.sin(t * 2.0 + i))
            sh.rotation_euler = (math.radians(-a), math.radians(s * out), 0)
            el.rotation_euler = (math.radians(-bend), 0, 0)
        for i, (hp, kn) in enumerate(self.legs):
            fw, bend = (legL, legR)[i]
            a = fw + (math.sin(ph + i * math.pi) * 32 if walk else 0) + 90 * sit
            hp.rotation_euler = (math.radians(-a), 0, 0)
            kn.rotation_euler = (math.radians((bend + (max(0, math.sin(ph + i * math.pi)) * 40 if walk else 0) + 90 * sit)), 0, 0)
    def headw(self):
        bpy.context.view_layer.update(); return self.headr.matrix_world.translation.copy()
    def handw(self, side='R'):
        bpy.context.view_layer.update(); sh, el = self.arms[1 if side == 'R' else 0]
        return el.matrix_world @ Vector((0, 0, -self.H * 0.1))
    def hide(self, h=True):
        for o in [self.root] + list(self.root.children_recursive): o.hide_render = h
