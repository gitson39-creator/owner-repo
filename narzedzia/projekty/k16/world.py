# ===================================================================== K16 WOJTEK sets + cast (appended after world_base.py)
PARK = Vector((0, 0, -500))
def hexm(name, hexc, rough=0.8, emit=0.08): return cmat(name, hexc, rough, emit)
def wall_m(name, png, box=0.45, emit=0.06): return tmat(name, TX + png, 0.85, emit, box=box)
GLOW = lambda name, hexc, e: cmat(name, hexc, 0.5, 0.0, glow=e)
FLM = GLOW('flm', '#FFB23A', 6.0)
INKC = hexm('inkc', '#2E0905', 0.8, 0.0)

def room(name, c, w, d, h, wallm, floorm, ceilm=None, front=True, base_m=None):
    """box room around c (floor at c.z): back wall +Y, front wall -Y"""
    c = Vector(c); o = []
    o.append(rbox(name + '_fl', (w, d, 0.2), c + Vector((0, 0, -0.1)), floorm, bev=0.0))
    o.append(rbox(name + '_wb', (w, 0.2, h), c + Vector((0, d / 2, h / 2)), wallm, bev=0.0))
    if front: o.append(rbox(name + '_wf', (w, 0.2, h), c + Vector((0, -d / 2, h / 2)), wallm, bev=0.0))
    for s in (-1, 1): o.append(rbox(name + '_ws', (0.2, d, h), c + Vector((s * w / 2, 0, h / 2)), wallm, bev=0.0))
    if ceilm: o.append(rbox(name + '_ce', (w, d, 0.2), c + Vector((0, 0, h + 0.1)), ceilm, bev=0.0))
    if base_m:   # skirting + dado rail (gold / wood)
        for (sz, p) in [((w, 0.08, 0.22), (0, d / 2 - 0.12, 0.11)), ((w, 0.08, 0.08), (0, d / 2 - 0.12, 1.05)),
                        ((0.08, d, 0.22), (-w / 2 + 0.12, 0, 0.11)), ((0.08, d, 0.22), (w / 2 - 0.12, 0, 0.11)),
                        ((0.08, d, 0.08), (-w / 2 + 0.12, 0, 1.05)), ((0.08, d, 0.08), (w / 2 - 0.12, 0, 1.05))]:
            o.append(rbox(name + '_tr', sz, c + Vector(p), base_m, bev=0.01))
    return o
def framed(name, png, c, w, h, yaw=0, fw=0.12, frame_m=None, parent=None, emit=0.35):
    """gold-framed picture facing -Y (yaw rotates). returns (root, canvas, frame-objects)"""
    r = empty(name, c, parent); r.rotation_euler = (0, 0, math.radians(yaw))
    cv = plane(name + '_cv', w, h, (0, -0.03, 0), tmat(name + '_m', TX + png, 0.8, emit), r, (math.radians(90), 0, 0))
    fm = frame_m or GOLD; fr = []
    for (sz, p) in [((w + 2 * fw, 0.1, fw), (0, 0, h / 2 + fw / 2)), ((w + 2 * fw, 0.1, fw), (0, 0, -h / 2 - fw / 2)),
                    ((fw, 0.1, h), (-w / 2 - fw / 2, 0, 0)), ((fw, 0.1, h), (w / 2 + fw / 2, 0, 0))]:
        fr.append(rbox(name + '_fr', sz, p, fm, r, bev=0.02))
    return r, cv, fr
def lamp_post(p, h=3.6):
    cylr('lpost', 0.07, h, p, hexm('lpm', '#1E1E26', 0.5)); b = ball('lbulb', 0.2, Vector(p) + Vector((0, 0, h + 0.1)), GLOW('lbm', '#FFD27A', 5.0))
    return plight('lpL', Vector(p) + Vector((0, 0, h - 0.2)), '#FFB050', 160, 0.3)
def chandelier(p, n=8, r=0.7):
    cylr('chrod', 0.03, 1.2, Vector(p) + Vector((0, 0, 0.2)), GOLD); ball('chb', 0.22, p, GOLD)
    for k in range(n):
        a = 2 * math.pi * k / n; q = Vector(p) + Vector((r * math.cos(a), r * math.sin(a), 0.05))
        cylr('chc', 0.04, 0.18, q, hexm('candm', '#F4EFE2', 0.6, 0.2)); ball('chf', 0.05, q + Vector((0, 0, 0.24)), FLM, (0.7, 0.7, 1.4))
    return plight('chL', Vector(p) + Vector((0, 0, -0.2)), '#FFB868', 260, 0.6)

_gm = bpy.data.materials.new('glass'); _gm.use_nodes = True; _gb = _gm.node_tree.nodes['Principled BSDF']
_gb.inputs['Base Color'].default_value = (0.8, 0.95, 1.0, 1); _gb.inputs['Alpha'].default_value = 0.18; _gb.inputs['Roughness'].default_value = 0.05
try: _gm.surface_render_method = 'BLENDED'
except Exception: pass
GLASS = _gm
STEEL = hexm('steel', '#B8C4CC', 0.3, 0.12)
PINK = hexm('brainm', '#F28AA6', 0.55, 0.18)
WHITE = hexm('whitem', '#F4F6F8', 0.8, 0.15)
def sign_plane(name, png, w, h, loc, yaw=0, parent=None, emit=0.35):
    return plane(name, w, h, loc, tmat(name + 'm', TX + png, 0.8, emit), parent, (math.radians(90), 0, math.radians(yaw)))

def hat(C, kind, col):
    R = C.R; hm = soft_mat(C.key + '_hat', col, 0.6, 0.2, 0.12); vis = soft_mat(C.key + '_vis', '#1A1A22', 0.5, 0.2, 0.05); parts = []
    if kind == 'kepi':
        parts.append(cylr(C.key + '_kepi', R * 0.86, R * 0.62, (0, R * 0.05, R * 0.42), hm, C.headr, r2=R * 0.94))
        parts.append(cylr(C.key + '_kband', R * 0.88, R * 0.12, (0, R * 0.05, R * 0.44), soft_mat('kband', '#E8B030', 0.4, 0.3, 0.2), C.headr))
        v = ball(C.key + '_kvis', R * 0.62, (0, -R * 0.62, R * 0.46), vis, (1.0, 0.7, 0.1), C.headr); v.rotation_euler = (math.radians(-18), 0, 0); parts.append(v)
    elif kind == 'flat':
        parts.append(ball(C.key + '_cap', R * 1.06, (0, R * 0.1, R * 0.42), hm, (1.0, 1.06, 0.42), C.headr))
        v = ball(C.key + '_cvis', R * 0.55, (0, -R * 0.78, R * 0.36), hm, (1.0, 0.75, 0.12), C.headr); v.rotation_euler = (math.radians(-12), 0, 0); parts.append(v)
    elif kind == 'bowler':
        parts.append(ball(C.key + '_bowl', R * 0.86, (0, R * 0.05, R * 0.62), hm, (1.0, 1.0, 0.8), C.headr))
        parts.append(cylr(C.key + '_brim', R * 1.3, R * 0.06, (0, R * 0.05, R * 0.5), hm, C.headr))
    elif kind == 'fedora':
        parts.append(cylr(C.key + '_fed', R * 0.8, R * 0.7, (0, R * 0.05, R * 0.5), hm, C.headr, r2=R * 0.62))
        parts.append(cylr(C.key + '_fedb', R * 0.82, R * 0.14, (0, R * 0.05, R * 0.52), soft_mat('fband', '#2A1A10', 0.6, 0.2, 0.05), C.headr))
        parts.append(cylr(C.key + '_fbrim', R * 1.35, R * 0.05, (0, R * 0.05, R * 0.48), hm, C.headr))
    elif kind == 'beret':
        parts.append(ball(C.key + '_beret', R * 1.04, (R * 0.15, R * 0.08, R * 0.6), hm, (1.1, 1.06, 0.35), C.headr))
    elif kind == 'helmet':      # WW2 dish helmet
        parts.append(ball(C.key + '_helm', R * 1.1, (0, R * 0.05, R * 0.38), hm, (1.0, 1.0, 0.62), C.headr))
        parts.append(cylr(C.key + '_hbrim', R * 1.5, R * 0.05, (0, R * 0.05, R * 0.36), hm, C.headr, r2=R * 1.38))
        parts.append(cylr(C.key + '_hstrap', R * 1.0, R * 0.04, (0, R * 0.05, -R * 0.55), soft_mat('hstrap', '#4A3A20', 0.7, 0.1, 0.05), C.headr, r2=R * 0.6))
    bpy.context.view_layer.update()
    for o in parts: add_ink(o, R * 0.05)
    C.parts += parts
def glasses(C, col='#2A1A10', round_=True):
    R = C.R; gm = soft_mat(C.key + '_gl', col, 0.4, 0.2, 0.05); parts = []
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.09, major_segments=32, minor_segments=6)
        t = bpy.context.object; t.name = C.key + '_glr'; t.parent = C.headr; t.location = (sx * R * 0.36, -R * 0.93, R * 0.12)
        t.scale = (R * 0.27, R * 0.27, R * 0.27); t.rotation_euler = (math.radians(90), 0, 0); t.data.materials.append(gm); parts.append(t)
    parts.append(rbox(C.key + '_glb', (R * 0.2, R * 0.04, R * 0.04), (0, -R * 0.95, R * 0.14), gm, C.headr, bev=0.0))
    C.parts += parts
def bowtie(C, col='#C8202A'):
    R = C.R; bm_ = soft_mat(C.key + '_bt', col, 0.5, 0.3, 0.15); parts = []
    for sx in (-1, 1):
        b = ball(C.key + '_btw', R * 0.22, (sx * R * 0.2, -R * 0.62, R * 0.02), bm_, (1.0, 0.5, 0.7), C.neck); parts.append(b)
    parts.append(ball(C.key + '_btk', R * 0.08, (0, -R * 0.68, R * 0.02), bm_, parent=C.neck))
    bpy.context.view_layer.update()
    for o in parts: add_ink(o, R * 0.04)
    C.parts += parts
def KC(key, atlas, cloth, **kw): return KChar(key, FC + atlas + '_atlas.png', PARK, cloth_tex=FC + cloth + '.png', **kw)
# ===================================================================== K16 shared helpers / materials
BRASS = cmat('brassm', '#D8A840', 0.35, 0.25, metal=0.3)
METAL = hexm('metalm', '#C8D0D8', 0.35, 0.15)
DARK = hexm('darkm', '#2A2A30', 0.5, 0.06)
REDM = hexm('redm', '#C8202A', 0.5, 0.15)
TIRE = hexm('tirem', '#1E1E22', 0.7, 0.05)
KHAKI = tmat('khakim', TX + 'khaki.png', 0.7, 0.08, box=0.4)
CANVAS = tmat('canvasm', TX + 'canvas.png', 0.85, 0.1, box=0.3)
WOOD = tmat('woodm', TX + 'planks.png', 0.7, 0.08, box=0.5)
CRATEW = tmat('cratewm', TX + 'crate.png', 0.75, 0.1, box=0.9)
def emis_mat(name, path, k=1.0):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = img(path); tx.extension = 'REPEAT'
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = k; nt.links.new(tx.outputs['Color'], em.inputs['Color'])
    out = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(em.outputs[0], out.inputs['Surface']); MATS[name] = m; return m
def backdrop(name, png, c, R=34.0, h=24.0, a0=-110, a1=110, z0=-1.5, rep=2.0, k=1.0):
    """painted panorama on a partial cylinder around c (a=0 -> +Y, behind the subjects)"""
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new(); n = 64; cols = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n); cols.append((bm.verts.new((R * math.sin(a), R * math.cos(a), z0)), bm.verts.new((R * math.sin(a), R * math.cos(a), z0 + h))))
    for i in range(n):
        f = bm.faces.new((cols[i][0], cols[i + 1][0], cols[i + 1][1], cols[i][1])); u0, u1 = rep * i / n, rep * (i + 1) / n
        for lp, uv in zip(f.loops, [(u0, 0), (u1, 0), (u1, 1), (u0, 1)]): lp[uvl].uv = uv
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); link(o)
    o.location = Vector(c); me.materials.append(emis_mat(name + 'm', TX + png, k))
    try: o.visible_shadow = False
    except Exception: pass
    return o
def ground(name, c, w, d, m): return rbox(name, (w, d, 0.4), Vector(c) + Vector((0, 0, -0.2)), m, bev=0.0)
def tent(name, c, w=4.0, d=5.0, h=2.8, yaw=0):
    r = empty(name, c); r.rotation_euler = (0, 0, math.radians(yaw))
    o = wedge(name + 'w', w, d, h, (0, 0, 0), CANVAS); o.parent = r; o.location = (0, 0, 0)
    plane(name + 'door', w * 0.35, h * 0.6, (0, -d / 2 - 0.02, h * 0.3), hexm('tentdoor', '#3A3020', 0.9, 0.02), r, (math.radians(90), 0, 0))
    bpy.context.view_layer.update(); add_ink(o, 0.03); return r
def crate(name, parent=None, size=(0.7, 0.5, 0.45)):
    e = empty(name, PARK if parent is None else (0, 0, 0), parent); w, d, h = size
    b = rbox(name + 'b', size, (0, 0, h / 2), CRATEW, e, bev=0.02)
    for sy, yaw in ((-1, 0), (1, 180)): plane(name + 'l', w * 0.86, h * 0.8, (0, sy * (d / 2 + 0.006), h / 2), tmat('ammom', TX + 'ammo.png', 0.8, 0.12), e, (math.radians(90), 0, math.radians(yaw)))
    bpy.context.view_layer.update(); add_ink(b, 0.012); return e
def sandbags(c, n=6, yaw=0):
    r = empty('sbags', c); r.rotation_euler = (0, 0, math.radians(yaw)); m = hexm('sbagm', '#B8A070', 0.9, 0.08)
    for row in range(2):
        for k in range(n - row):
            b = ball('sbag', 0.3, ((k - (n - row - 1) / 2) * 0.55, 0, 0.16 + row * 0.26), m, (1.0, 0.6, 0.45), r, seg=14); add_ink(b, 0.012)
    return r
def gun(name, c, yaw=0):
    """field gun: 2 wheels, shield, barrel (BARREL child for recoil), trail"""
    r = empty(name, c); r.rotation_euler = (0, 0, math.radians(yaw))
    for sx in (-0.75, 0.75):
        w = cylr(name + 'wh', 0.55, 0.16, (sx - (0.16 if sx < 0 else 0) + (0.0 if sx < 0 else 0), 0, 0.55), TIRE, r, rot=(0, 90, 0)); add_ink(w, 0.015)
        cylr(name + 'hub', 0.2, 0.2, (sx - 0.02, 0, 0.55), KHAKI, r, rot=(0, 90, 0))
    rbox(name + 'axle', (1.5, 0.18, 0.18), (0, 0, 0.55), KHAKI, r, bev=0.02)
    sh = rbox(name + 'sh', (1.6, 0.08, 1.0), (0, -0.25, 1.05), KHAKI, r, rot=(-8, 0, 0), bev=0.03); add_ink(sh, 0.015)
    br = empty(name + 'br', (0, -0.1, 1.05), r); br.rotation_euler = (math.radians(-14), 0, 0)
    b = cylr(name + 'bar', 0.11, 2.6, (0, 0, 0), KHAKI, br, r2=0.09, rot=(90, 0, 0)); b.location = (0, 0.6, 0); b.rotation_euler = (math.radians(90), 0, 0); add_ink(b, 0.012)
    cylr(name + 'muz', 0.13, 0.25, (0, -1.9, 0), DARK, br, rot=(90, 0, 0))
    rbox(name + 'cradle', (0.4, 1.2, 0.3), (0, 0.4, -0.15), KHAKI, br, bev=0.03)
    for sx in (-1, 1): t = rbox(name + 'trail', (0.16, 2.4, 0.16), (sx * 0.35, 1.5, 0.3), KHAKI, r, rot=(14, 0, sx * -8), bev=0.02); add_ink(t, 0.01)
    return r, br
def truck(name, c, yaw=0):
    """army truck, cab at -X, side (badge) faces -Y"""
    r = empty(name, c); r.rotation_euler = (0, 0, math.radians(yaw)); objs = []
    objs.append(rbox(name + 'cab', (1.6, 2.1, 1.5), (-2.2, 0, 1.55), KHAKI, r, bev=0.08))
    objs.append(rbox(name + 'hood', (1.3, 1.9, 0.9), (-3.4, 0, 1.25), KHAKI, r, bev=0.08))
    objs.append(rbox(name + 'bed', (3.6, 2.2, 0.25), (0.6, 0, 1.0), KHAKI, r, bev=0.03))
    for sy in (-1, 1): objs.append(rbox(name + 'side', (3.6, 0.08, 0.6), (0.6, sy * 1.08, 1.42), WOOD, r, bev=0.01))
    objs.append(rbox(name + 'tail', (0.08, 2.2, 0.6), (2.38, 0, 1.42), WOOD, r, bev=0.01))
    objs.append(rbox(name + 'chas', (5.6, 1.4, 0.3), (-0.6, 0, 0.7), DARK, r, bev=0.02))
    for x in (-3.3, 0.0, 1.5):
        for sy in (-1, 1):
            w = cylr(name + 'wh', 0.5, 0.32, (x, sy * 0.95 - (0.32 if sy > 0 else 0) + (0.32 if sy > 0 else 0), 0.5), TIRE, r, rot=(90 if sy < 0 else -90, 0, 0)); objs.append(w)
    plane(name + 'win', 1.2, 0.6, (-2.2, -1.06, 1.95), cmat('twin', '#9ACDE8', 0.15, 0.35), r, (math.radians(90), 0, 0))
    plane(name + 'wsc', 1.6, 0.6, (-3.02, 0, 1.95), cmat('twin', '#9ACDE8'), r, (math.radians(90), 0, math.radians(-90)))
    BD = plane(name + 'badge', 1.05, 1.05, (-2.2, -1.065, 1.2), tmat('badgem', TX + 'badge.png', 0.6, 0.3), r, (math.radians(90), 0, 0))
    bpy.context.view_layer.update()
    for o in objs: add_ink(o, 0.02)
    return r, BD
def post_sign(name, png, c, w, h, yaw=0, hp=2.0):
    r = empty(name, c); r.rotation_euler = (0, 0, math.radians(yaw))
    cylr(name + 'p', 0.06, hp + h / 2, (0, 0.05, 0), WOOD, r, seg=10)
    rbox(name + 'bd', (w + 0.12, 0.06, h + 0.12), (0, 0.06, hp), WOOD, r, bev=0.01)
    plane(name + 's', w, h, (0, 0.025, hp), tmat(name + 'm', TX + png, 0.8, 0.45), r, (math.radians(90), 0, 0))
    return r
def chair(name, c, yaw=0, seat=0.32, col='#8A5228'):
    r = empty(name, c); r.rotation_euler = (0, 0, math.radians(yaw)); m = hexm('ch_' + col, col, 0.6, 0.08)
    rbox(name + 's', (0.5, 0.5, 0.06), (0, 0, seat), m, r, bev=0.02); rbox(name + 'b', (0.5, 0.06, 0.6), (0, 0.24, seat + 0.3), m, r, bev=0.02)
    for sx in (-1, 1):
        for sy in (-1, 1): rbox(name + 'l', (0.05, 0.05, seat), (sx * 0.2, sy * 0.2, seat / 2), m, r, bev=0.0)
    return r
# ---------------------------------------------------------------- props
TIN = empty('tin', PARK); cylr('tinb', 0.07, 0.11, (0, 0, 0), METAL, TIN, seg=20)
for a in range(4): plane('tinl', 0.11, 0.075, (0.071 * math.sin(a * 1.5708), -0.071 * math.cos(a * 1.5708), 0.055), tmat('tinlm', TX + 'lab_tin.png', 0.7, 0.3), TIN, (math.radians(90), 0, a * 1.5708))
CHOC = empty('choc', PARK); rbox('chocb', (0.22, 0.1, 0.03), (0, 0, 0.015), hexm('chocm', '#5A2A14', 0.6, 0.1), CHOC, bev=0.005)
plane('chocl', 0.2, 0.085, (0, 0, 0.031), tmat('choclm', TX + 'lab_choc.png', 0.7, 0.3), CHOC)
KNIFE = empty('knife', PARK); rbox('knh', (0.11, 0.03, 0.025), (0, 0, 0), REDM, KNIFE, bev=0.008); rbox('knb', (0.1, 0.008, 0.02), (0.1, 0, 0.002), METAL, KNIFE, bev=0.0)
ball('knx', 0.008, (0, -0.016, 0.0), hexm('whitem2', '#FFFFFF', 0.5, 0.4), parent=KNIFE, seg=8)
BOTTLE = empty('bottle', PARK)
cylr('botb', 0.05, 0.17, (0, 0, 0), cmat('botm', '#E8F4F8', 0.15, 0.4), BOTTLE, seg=18); cylr('botn', 0.02, 0.08, (0, 0, 0.17), cmat('botm', '#E8F4F8'), BOTTLE, r2=0.016, seg=12)
cylr('botnip', 0.017, 0.04, (0, 0, 0.25), hexm('nipm', '#E8A070', 0.6, 0.2), BOTTLE, r2=0.006, seg=10)
plane('botl', 0.09, 0.06, (0, -0.051, 0.08), tmat('botlm', TX + 'lab_vodka.png', 0.7, 0.35), BOTTLE, (math.radians(90), 0, 0))
BEER = empty('beer', PARK)
cylr('beb', 0.05, 0.16, (0, 0, 0), cmat('beerm', '#7A3A10', 0.15, 0.3), BEER, seg=18); cylr('ben', 0.02, 0.09, (0, 0, 0.16), cmat('beerm', '#7A3A10'), BEER, r2=0.015, seg=12)
plane('bel', 0.09, 0.06, (0, -0.051, 0.07), tmat('belm', TX + 'lab_beer.png', 0.7, 0.35), BEER, (math.radians(90), 0, 0))
def cig(name):
    e = empty(name, PARK); cylr(name + 'w', 0.011, 0.07, (0, 0, 0), hexm('cigw', '#F8F6F0', 0.6, 0.4), e, seg=8, rot=(0, 90, 0))
    cylr(name + 'f', 0.0115, 0.025, (0, 0, 0), hexm('cigf', '#E0902A', 0.6, 0.3), e, seg=8, rot=(0, 90, 0)); ball(name + 't', 0.012, (0.072, 0, 0), GLOW('cigt', '#FF6A1A', 5.0), parent=e, seg=8)
    return e
CIG = cig('cig'); CIG2 = cig('cig2')
SMOKE = [ball('smk', 1.0, PARK, cmat('smkm', '#E8E4DC', 0.9, 0.35), seg=12) for k in range(10)]
BIGSMOKE = [ball('bsmk', 1.0, PARK, cmat('bsmkm', '#B8B0A4', 0.9, 0.25), seg=14) for k in range(14)]
FLASH = [ball('flash', 1.0, PARK, GLOW('flashm', '#FFD060', 8.0), seg=12) for k in range(2)]
SHELL = empty('shell', PARK); cylr('shb', 0.08, 0.3, (0, 0, 0), BRASS, SHELL, seg=18); cylr('sht', 0.08, 0.16, (0, 0, 0.3), cmat('shtm', '#8A9A5A', 0.5, 0.15), SHELL, r2=0.01, seg=18)
for o_ in SHELL.children: add_ink(o_, 0.008)
PAYBOOK = empty('paybook', PARK); plane('pbk', 0.42, 0.29, (0, 0, 0), tmat('pbkm', TX + 'paybook.png', 0.8, 0.5), PAYBOOK, (math.radians(90), 0, 0))
rbox('pbkc', (0.44, 0.01, 0.31), (0, 0.008, 0), hexm('pbkcm', '#7A5A3A', 0.7, 0.1), PAYBOOK, bev=0.0)
STAMP = empty('stamp', PARK); cylr('stb', 0.06, 0.05, (0, 0, 0), REDM, STAMP, seg=14); cylr('sth', 0.025, 0.12, (0, 0, 0.05), hexm('sthm', '#5A3418', 0.6, 0.1), STAMP, seg=10); ball('stk', 0.04, (0, 0, 0.18), hexm('sthm', '#5A3418'), parent=STAMP, seg=10)
DOC = plane('docpaper', 0.3, 0.4, PARK, hexm('paperm', '#F6F0E0', 0.9, 0.3))
INKMARK = plane('inkmark', 0.12, 0.12, PARK, hexm('inkmarkm', '#C8202A', 0.8, 0.3))
TAG = empty('dogtag', PARK); rbox('tagp', (0.07, 0.008, 0.1), (0, 0, 0), METAL, TAG, bev=0.01)
BRUSH = empty('brush', PARK); cylr('brh', 0.015, 0.35, (0, 0, 0), hexm('brhm', '#C8955A', 0.6, 0.1), BRUSH, seg=8); cylr('brt', 0.03, 0.08, (0, 0, -0.08), hexm('brtm', '#6A3E1E', 0.8, 0.1), BRUSH, r2=0.012, seg=10)
DROPS = [ball('drop', 0.025, PARK, cmat('dropm', '#BFE8FF', 0.1, 0.5), (0.7, 0.7, 1.6), seg=8) for k in range(40)]
SWEAT = [ball('sweat', 0.035, PARK, cmat('sweatm', '#BFE8FF', 0.1, 0.4), (0.8, 0.8, 1.3), seg=10) for k in range(6)]
STARS = [ball('star', 0.05, PARK, GLOW('starm', '#FFE27A', 4.0), (1, 1, 1), seg=8) for k in range(6)]
SPARK = [ball('spk', 0.03, PARK, GLOW('spkm', '#FFE27A', 6.0), seg=8) for k in range(16)]
CONF = [rbox('conf', (0.06, 0.06, 0.005), PARK, hexm('conf%d' % (k % 5), ['#FF4A7A', '#FFC93A', '#2F8FE0', '#3EB04A', '#FFFFFF'][k % 5], 0.6, 0.5), bev=0.01) for k in range(40)]
POPS = [sign_plane('pop_tin', 'lab_tin.png', 0.9, 0.45, PARK, emit=0.8), sign_plane('pop_choc', 'lab_choc.png', 1.0, 0.38, PARK, emit=0.8)]
NOSIGN = empty('nosign', PARK); plane('nos', 1.6, 0.6, (0, 0, 0), tmat('nosm', TX + 'sign_noanimals.png', 0.8, 0.6), NOSIGN, (math.radians(90), 0, 0))
rbox('nosb', (1.7, 0.05, 0.7), (0, 0.03, 0), WOOD, NOSIGN, bev=0.01); cylr('nosp', 0.05, 1.6, (0, 0.06, -1.6), WOOD, NOSIGN, seg=10)
PRIVSIGN = empty('privsign', PARK); plane('prs', 1.8, 0.45, (0, 0, 0), tmat('prsm', TX + 'sign_private.png', 0.8, 0.7), PRIVSIGN, (math.radians(90), 0, 0))
CRATES = [crate('cr%d' % k) for k in range(9)]
SEESAW = empty('seesaw', PARK); PLANK = empty('plank', (0, 0, 0.55), SEESAW)
rbox('sspl', (5.0, 0.4, 0.08), (0, 0, 0), WOOD, PLANK, bev=0.02)
for sx in (-1, 1): rbox('ssh', (0.05, 0.36, 0.25), (sx * 1.9, 0, 0.16), DARK, PLANK, bev=0.0)
wedge('ssbase', 0.8, 0.5, 0.55, (0, 0, 0), WOOD).parent = SEESAW
for o_ in list(PLANK.children) + list(SEESAW.children):
    if o_.type == 'MESH': add_ink(o_, 0.015)
for g in (TIN, CHOC, KNIFE, BOTTLE, BEER, STAMP, BRUSH):
    for o_ in g.children: add_ink(o_, 0.005)

# ===================================================================== SET A: DESERT CAMP, IRAN (x=0)
SA = Vector((0, 0, 0))
ground('sag', SA, 140, 140, tmat('sandm', TX + 'sand.png', 0.9, 0.06, box=0.12))
backdrop('sabg', 'desert_bg.png', SA + Vector((0, -4, 0)), 46, 30, -125, 125, -2.0, 2.0)
for (x, y, yaw) in [(-7, 7, 10), (-2, 9, -5), (5, 8, 8), (10, 5, -20), (-11, 3, 25)]: tent('tent', SA + Vector((x, y, 0)), 4.0, 5.0, 2.8, yaw)
SIGN_A = post_sign('signa', 'sign_1942.png', SA + Vector((-3.2, 1.6, 0)), 1.3, 0.5, 12, 1.9)
for k, (x, y) in enumerate([(4.0, 2.6), (4.8, 3.2), (4.3, 3.6)]):
    c_ = crate('acr%d' % k); c_.location = SA + Vector((x, y, 0.45 * (k == 2))); c_.rotation_euler = (0, 0, 0.3 * k)
TBL_A = SA + Vector((0.4, 0.2, 0))      # trade crate (price items)
c_ = crate('tradecr', size=(0.8, 0.6, 0.6)); c_.location = TBL_A
for (x, y) in [(-6, -2), (7, -1), (-9, 9), (12, 9)]: cylr('palm', 0.18, 4.2, SA + Vector((x, y + 14, 0)), hexm('palmt', '#8A6A3A', 0.8, 0.08), r2=0.12)
for (x, y) in [(-6, -2), (7, -1), (-9, 9), (12, 9)]:
    for k in range(6):
        lf = ball('palml', 1.0, SA + Vector((x + 1.0 * math.cos(k), y + 14 + 1.0 * math.sin(k), 4.2)), hexm('palmlm', '#4E9A3A', 0.7, 0.15), (1.4, 0.35, 0.1), seg=10); lf.rotation_euler = (0, math.radians(-20), k)
SEESAW_P = SA + Vector((6.0, -3.0, 0))
WREST_P = SA + Vector((-4.0, -2.6, 0))
GROW_P = SA + Vector((-0.8, -1.8, 0))
# ===================================================================== SET B: TENT INTERIOR (x=100): cot + enlistment desk
SB = Vector((100, 0, 0))
room('sb', SB, 7.0, 6.0, 3.0, CANVAS, tmat('sbfl', TX + 'mud.png', 0.9, 0.06, box=0.4), CANVAS)
COT = SB + Vector((-1.4, 1.2, 0))
rbox('cotb', (2.0, 0.8, 0.1), COT + Vector((0, 0, 0.42)), hexm('cotm', '#6E7442', 0.8, 0.1), bev=0.03)
for sx in (-1, 1):
    for sy in (-1, 1): rbox('cotl', (0.05, 0.05, 0.4), COT + Vector((sx * 0.9, sy * 0.35, 0.2)), WOOD, bev=0.0)
ball('cotpil', 0.2, COT + Vector((-0.75, 0, 0.53)), hexm('pilm', '#F0E8D0', 0.8, 0.2), (0.8, 1.5, 0.4))
LANT = SB + Vector((0.3, 1.6, 0))
rbox('ltab', (1.0, 0.6, 0.05), LANT + Vector((0, 0, 0.72)), WOOD, bev=0.01)
for sx in (-1, 1): rbox('ltabl', (0.05, 0.5, 0.7), LANT + Vector((sx * 0.45, 0, 0.35)), WOOD, bev=0.0)
cylr('lantb', 0.08, 0.04, LANT + Vector((0, 0, 0.75)), DARK); ball('lantg', 0.09, LANT + Vector((0, 0, 0.88)), GLOW('lantgm', '#FFC860', 4.0), (1, 1, 1.3))
DESK = SB + Vector((1.6, 1.0, 0))
rbox('desk', (1.6, 0.8, 0.06), DESK + Vector((0, 0, 0.76)), WOOD, bev=0.02)
for sx in (-1, 1): rbox('deskl', (0.06, 0.7, 0.73), DESK + Vector((sx * 0.75, 0, 0.365)), WOOD, bev=0.0)
chair('dch', DESK + Vector((0, 0.75, 0)), 0, 0.45, '#6A4A2A')
plane('flag', 1.4, 0.88, SB + Vector((1.6, 2.88, 1.9)), tmat('flagm', TX + 'flag_pl.png', 0.8, 0.4), None, (math.radians(90), 0, 0))
PRIV_P = SB + Vector((1.6, 2.86, 2.6))
SB_L = plight('sbL', LANT + Vector((0, 0, 1.2)), '#FFC070', 380, 0.4); SB_F = plight('sbF', SB + Vector((0.5, -2.2, 2.2)), '#FFE0B8', 200, 1.2)
# ===================================================================== SET C: SHOWER TENT AT NIGHT (x=200)
SCC = Vector((200, 0, 0))
room('sc', SCC, 6.0, 5.0, 3.0, tmat('sctile', TX + 'tile_white.png', 0.4, 0.08, box=0.6), tmat('scfl', TX + 'tile_white.png', 0.4, 0.06, box=0.8), CANVAS)
sign_plane('shsign', 'sign_shower.png', 1.6, 0.4, SCC + Vector((-1.6, 2.38, 2.5)), emit=0.6)
SHOWERS = [SCC + Vector((x, 1.9, 2.3)) for x in (-1.6, 0.0, 1.6)]
for p in SHOWERS:
    cylr('shp', 0.03, 0.6, p + Vector((0, 0.4, 0)), METAL, rot=(90, 0, 0)); cylr('shh', 0.13, 0.08, p, METAL, r2=0.05)
CURT = SCC + Vector((1.6, 1.1, 0))     # the spy hides behind this curtain
rbox('crod', (1.8, 0.04, 0.04), CURT + Vector((0, 0, 2.35)), METAL, bev=0.0)
CURTAIN = rbox('curtain', (1.7, 0.03, 2.1), CURT + Vector((0, 0, 1.25)), hexm('curtm', '#3A8AC8', 0.8, 0.15), bev=0.0); add_ink(CURTAIN, 0.01)
for k in range(5): rbox('cfold', (0.06, 0.06, 2.1), CURT + Vector((-0.7 + 0.35 * k, -0.03, 1.25)), hexm('curtm2', '#2E70A8', 0.8, 0.1), CURTAIN, bev=0.0).location = (-0.7 + 0.35 * k, -0.03, 0)
SC_L = plight('scL', SCC + Vector((0, 0, 2.8)), '#C8DCFF', 260, 0.3); SC_F = plight('scF', SCC + Vector((-1.0, -1.8, 2.0)), '#7A9AFF', 120, 1.0)
# ===================================================================== SET D: HARBOUR (x=300)
SD = Vector((300, 0, 0))
ground('sdq', SD + Vector((0, -10, 0)), 80, 30, tmat('quaym', TX + 'stone.png', 0.8, 0.06, box=0.3))
plane('sea', 200, 120, SD + Vector((0, 50, -0.6)), tmat('seam', TX + 'sea.png', 0.2, 0.3, rep=(14, 8)))
backdrop('sdbg', 'hills_bg.png', SD + Vector((0, -6, 0)), 70, 30, -100, 100, -3.0, 2.0)
SHIP = empty('ship', SD + Vector((2.0, 9.0, 0)))
rbox('hull', (30, 8, 6), (0, 0, 1.6), hexm('hullm', '#4A525E', 0.6, 0.08), SHIP, bev=0.3)
plane('hulls', 29.4, 5.8, (0, -4.02, 1.6), tmat('hullsm', TX + 'hull.png', 0.6, 0.2), SHIP, (math.radians(90), 0, 0))
rbox('deck1', (12, 6, 2.4), (2, 0, 5.8), hexm('supm', '#F0EEE6', 0.7, 0.15), SHIP, bev=0.15)
rbox('deck2', (6, 4.4, 1.8), (3, 0, 7.9), hexm('supm', '#F0EEE6'), SHIP, bev=0.12)
cylr('funnel', 1.0, 3.2, (6.5, 0, 8.6), REDM, SHIP); cylr('funtop', 1.02, 0.6, (6.5, 0, 11.2), DARK, SHIP)
for x in range(-3, 8, 2): ball('port', 0.3, (x, -3.02, 6.0), cmat('portm', '#FFE6A0', 0.3, 0.6), (1, 0.2, 1), SHIP, seg=12)
for o_ in SHIP.children:
    if o_.type == 'MESH' and o_.name[:4] != 'port' and o_.name[:5] != 'hulls': add_ink(o_, 0.06)
GANG = SD + Vector((-4.0, 3.4, 0))
gw = rbox('gangway', (1.4, 4.6, 0.1), GANG + Vector((0, 0.9, 1.4)), WOOD, rot=(36, 0, 0), bev=0.02); add_ink(gw, 0.015)
for sx in (-1, 1): rbox('gangr', (0.05, 4.6, 0.05), GANG + Vector((sx * 0.7, 0.75, 2.3)), METAL, rot=(36, 0, 0), bev=0.0)
for k in range(5): c_ = crate('hcr%d' % k); c_.location = SD + Vector((5.0 + 0.8 * (k % 3), 2.0 + 0.6 * (k // 3), 0.45 * (k == 4))); c_.rotation_euler = (0, 0, 0.2 * k)
for x in (-12, -8, 8, 12): cylr('bollard', 0.22, 0.6, SD + Vector((x, 4.2, 0)), DARK)
SD_GATE = GANG + Vector((0, -1.6, 0))
# ===================================================================== SET E: MONTE CASSINO BATTLEFIELD (x=400)
SE = Vector((400, 0, 0))
ground('seg', SE, 140, 140, tmat('mudm', TX + 'mud.png', 0.9, 0.05, box=0.15))
backdrop('sebg', 'cassino.png', SE + Vector((0, -4, 0)), 50, 32, -120, 120, -2.5, 2.0)
GUN1, BAR1 = gun('gun1', SE + Vector((-2.2, 3.2, 0)), 160); GUN2, BAR2 = gun('gun2', SE + Vector((2.6, 4.2, 0)), 170)
for (p, yaw) in [(SE + Vector((-2.4, 1.6, 0)), 10), (SE + Vector((2.8, 2.4, 0)), -5), (SE + Vector((-6, 4, 0)), 30)]: sandbags(p, 6, yaw)
TRUCK, BADGE = truck('truck', SE + Vector((-8.5, -1.0, 0)), 0)
TRUCK_BED = SE + Vector((-6.4, -1.0, 1.15))
for k in range(6):
    c_ = crate('tcr%d' % k); c_.parent = TRUCK; c_.location = (0.6 + 0.8 * (k % 3) - 0.8, -0.4 + 0.8 * (k // 3), 1.13)
SIGN_E = post_sign('signe', 'sign_1944.png', SE + Vector((5.2, 0.4, 0)), 1.5, 0.56, -20, 1.9)
STACK_P = SE + Vector((0.2, 2.0, 0))    # crates delivered to the guns
EMPTYCR = crate('emptycr'); EMPTYCR.location = SE + Vector((-0.9, 1.4, 0))
TRUCK2, BADGE2 = truck('truck2', SE + Vector((14.0, -6.0, 0)), 0)      # painting scene
# ===================================================================== SET F: ZOO, SCOTLAND (x=500)
SF = Vector((500, 0, 0))
ground('sfg', SF, 140, 140, tmat('grassm', TX + 'grass.png', 0.9, 0.06, box=0.15))
backdrop('sfbg', 'hills_bg.png', SF + Vector((0, -4, 0)), 50, 30, -120, 120, -2.0, 2.0)
PEN = SF + Vector((0, 2.5, 0))      # bear enclosure behind a low wall + bars, visitors on the -Y side
rbox('penfl', (9, 6, 0.2), PEN + Vector((0, 0, 0.1)), tmat('penflm', TX + 'mud.png', 0.9, 0.06, box=0.3), bev=0.0)
rbox('penwall', (9, 0.4, 0.8), PEN + Vector((0, -3.0, 0.4)), tmat('stonem', TX + 'stone.png', 0.85, 0.06, box=0.5), bev=0.03)
for k in range(19): cylr('bar', 0.03, 1.2, PEN + Vector((-4.5 + 0.5 * k, -3.0, 0.8)), DARK, seg=8)
rbox('barrail', (9, 0.06, 0.06), PEN + Vector((0, -3.0, 2.0)), DARK, bev=0.0)
for k in range(3): b = ball('rock', 0.9, PEN + Vector((-3.0 + 3.0 * k, 2.0, 0.2)), hexm('rockm', '#8A8478', 0.8, 0.08), (1.3, 1.0, 0.7)); lump(b, 0.15, 0.5); add_ink(b, 0.02)
cylr('tree', 0.25, 3.5, PEN + Vector((3.2, 2.2, 0)), hexm('treem', '#6A4A2A', 0.8, 0.08), r2=0.16)
ball('treec', 1.6, PEN + Vector((3.2, 2.2, 4.2)), hexm('treecm', '#3E8A3A', 0.8, 0.12), (1, 1, 0.85))
SIGN_F = post_sign('signf', 'sign_zoo.png', SF + Vector((-5.6, -1.2, 0)), 1.5, 0.56, 18, 2.0)
WOJ_PEN = PEN + Vector((0, -1.4, 0.2))
VIS_A = SF + Vector((-1.0, -1.6, 0)); VIS_B = SF + Vector((0.9, -1.9, 0))

# ===================================================================== CAST
WOJ = KC('woj', 'woj', 'fur', H=2.0, skin='#A86E40', sleeve='#A86E40', legc='#A86E40', shoe='#6A3E1E', girth=1.45, belly=0.7, head_k=1.2, expr='happy')
def bear_bits(C):
    R = C.R; fur = soft_mat('woj_furx', '#A86E40', 0.6, 0.25, 0.12); tan = soft_mat('woj_tan', '#E2BC8E', 0.6, 0.25, 0.14); blk = soft_mat('woj_nose', '#2A1410', 0.3, 0.4, 0.05)
    for o in C.parts[2:4]: o.scale = (1e-4, 1e-4, 1e-4)        # human ears off
    parts = []
    for sx in (-1, 1):
        parts.append(ball('woj_ear', R * 0.34, (sx * R * 0.66, R * 0.05, R * 0.78), fur, (1.0, 0.55, 1.0), C.headr))
        parts.append(ball('woj_eari', R * 0.2, (sx * R * 0.66, -R * 0.12, R * 0.78), tan, (1.0, 0.3, 1.0), C.headr))
    mz = ball('woj_muz', R * 0.36, (0, -R * 0.86, -R * 0.12), tan, (1.15, 0.55, 0.62), C.headr); parts.append(mz)
    parts.append(ball('woj_nos', R * 0.13, (0, -R * 1.06, -R * 0.02), blk, (1.3, 0.8, 0.9), C.headr))
    tw = C.torso; th = C.neck.location.z
    parts.append(ball('woj_bel', R * 1.0, (0, -R * 0.75, th * 0.42), tan, (1.0, 1.15, 1.1), C.hips))   # round belly (no flat plate from the side)
    bpy.context.view_layer.update()
    for o in parts: add_ink(o, R * 0.05)
    C.parts += parts; C.bits = parts
bear_bits(WOJ)
WCAP = []
_hm = soft_mat('wcap', '#6E7442', 0.6, 0.2, 0.12)
WCAP.append(ball('woj_beret', WOJ.R * 0.95, (WOJ.R * 0.1, WOJ.R * 0.1, WOJ.R * 0.72), _hm, (1.1, 1.06, 0.32), WOJ.headr))
WCAP.append(ball('woj_badge', WOJ.R * 0.12, (-WOJ.R * 0.3, -WOJ.R * 0.82, WOJ.R * 0.72), GOLD, (1, 0.4, 1), WOJ.headr))
add_ink(WCAP[0], WOJ.R * 0.05)
STRIPE = plane('woj_stripe', WOJ.R * 0.7, WOJ.R * 0.7, (-WOJ.R * 0.25, 0, -WOJ.R * 0.6), tmat('stripem', TX + 'stripes.png', 0.6, 0.6), WOJ.arms[0][0], (math.radians(90), 0, math.radians(-90)))
_sm = STRIPE.data.materials[0]
try: _sm.blend_method = 'CLIP'; _sm.surface_render_method = 'DITHERED'
except Exception: pass
_bn = _sm.node_tree.nodes['Principled BSDF']; _sm.node_tree.links.new(_sm.node_tree.nodes['Image Texture'].outputs['Alpha'], _bn.inputs['Alpha'])
img(TX + 'stripes.png').alpha_mode = 'STRAIGHT'
SOL1 = KC('sol1', 'sol1', 'khaki1', H=1.75, sleeve='#8A8A52', legc='#6E6E40', shoe='#3A2410', girth=1.05, hair='cap', hairc='#3A2418', expr='happy'); hat(SOL1, 'helmet', '#5E6638')
SOL2 = KC('sol2', 'sol2', 'khaki2', H=1.7, sleeve='#7E8048', legc='#62643A', shoe='#3A2410', hair='cap', hairc='#B8762A', expr='happy'); hat(SOL2, 'beret', '#6E7442')
SOL3 = KC('sol3', 'sol3', 'khaki1', H=1.78, sleeve='#8A8A52', legc='#6E6E40', shoe='#3A2410', girth=1.1, belly=0.2, hair='cap', hairc='#1A1414', expr='happy'); hat(SOL3, 'helmet', '#5E6638')
BOY = KC('boy', 'boy', 'boy_c', H=1.1, sleeve='skin', skin='#D8A070', legc='#5A4A3A', hair='cap', hairc='#1A1414', head_k=1.15, expr='happy')
SPY = KC('spy', 'spy', 'spy_c', H=1.72, sleeve='#2A2A30', legc='#1A1A20', shoe='#1A1A1A', hair='cap', hairc='#1A1414', expr='neutral'); hat(SPY, 'fedora', '#3A3A40')
OFF = KC('off', 'off', 'off_c', H=1.78, sleeve='#B8A070', legc='#8A7448', shoe='#2A1A10', hair='cap', hairc='#C8763A', expr='neutral'); hat(OFF, 'kepi', '#8A6A3A')
OLD1 = KC('old1', 'old1', 'old1_c', H=1.66, sleeve='#3A4A3A', legc='#2A2A30', girth=1.05, belly=0.3, hair='fringe', hairc='#E8E8E8', expr='happy'); hat(OLD1, 'beret', '#5E6638')
OLD2 = KC('old2', 'old2', 'old2_c', H=1.62, sleeve='#5A3A2A', legc='#3A3A44', hair='fringe', hairc='#D8D8D8', expr='happy'); glasses(OLD2)
ALLC = [WOJ, SOL1, SOL2, SOL3, BOY, SPY, OFF, OLD1, OLD2]
# ---------------------------------------------------------------- crowd (soldiers in the background)
_crowd_head = None
def crowd_person(name, loc, cloth, hairc='#2A1A14', H=1.65, yaw=180, parent=None, helmet=True):
    global _crowd_head
    if _crowd_head is None: _crowd_head = head_mat('crowd_head', '#F0BE78', FC + 'crowd_atlas.png')
    root = empty(name, loc, parent); root.rotation_euler = (0, 0, math.radians(yaw)); R = H / 6.6
    cm = soft_mat('cl_' + cloth, '#FFFFFF', 0.7, 0.25, 0.1, tex=FC + cloth + '.png')
    tor = lathe(name + 't', [(R * 0.95, 0), (R * 1.0, R * 0.6), (R * 0.85, R * 1.3), (R * 0.4, R * 1.6), (R * 0.2, R * 1.65)], 20, cm, root)
    hd = uvsphere(name + 'h', 1.0, 24, 12, _crowd_head, root); hd.location = (0, 0, R * 2.35); hd.scale = (R * 1.02, R * 0.96, R * 0.98)
    if helmet:
        hm = soft_mat('crowd_helm', '#5E6638', 0.6, 0.2, 0.1)
        hr = uvsphere(name + 'hr', 1.0, 20, 10, hm, root); hr.location = (0, R * 0.05, R * 2.7); hr.scale = (R * 1.14, R * 1.14, R * 0.7)
        cylr(name + 'hb', R * 1.5, R * 0.06, (0, R * 0.05, R * 2.66), hm, root, r2=R * 1.38)
    else:
        hm = soft_mat('ch_' + hairc, hairc, 0.6, 0.3, 0.06)
        hr = uvsphere(name + 'hr', 1.0, 20, 10, hm, root); hr.location = (0, R * 0.18, R * 2.52); hr.scale = (R * 1.1, R * 1.06, R * 0.92)
    arms = []
    for sx in (-1, 1):
        sh = empty(name + 'sh', (sx * R * 0.9, 0, R * 1.3), root); a = capsule(name + 'a', R * 0.13, R * 1.0, cm if helmet else soft_mat('crowd_skin', '#F0BE78', 0.5, 0.35, 0.12), sh); arms.append(sh)
    bpy.context.view_layer.update()
    for o in (tor, hd, hr): add_ink(o, R * 0.08)
    return dict(root=root, arms=arms, R=R, legs=None)
KHAKIS = ['crowd_8A8A52', 'crowd_7E8048', 'crowd_949A5A', 'crowd_6E7442']
CROWD = [crowd_person('cr%d' % k, PARK, KHAKIS[k % 4], H=random.Random(k).uniform(1.55, 1.8)) for k in range(16)]
def crowd_place(pts, t=0.0, yaw_fn=None, cheer=0.0, salute=False):
    for k, c in enumerate(CROWD):
        if k < len(pts):
            p = Vector((pts[k][0], pts[k][1], pts[k][2] if len(pts[k]) > 2 else 0.0)); c['root'].location = p
            c['root'].rotation_euler = (0, 0, math.radians(yaw_fn(k, p) if yaw_fn else 180))
            for i, sh in enumerate(c['arms']):
                if salute and i == 1: sh.rotation_euler = (math.radians(-150), math.radians(-50), 0)
                elif cheer > 0: sh.rotation_euler = (math.radians(-150 - 20 * math.sin(t * 9 + k + i)), math.radians((-1 if i == 0 else 1) * 25), 0)
                else: sh.rotation_euler = (math.radians(-8), math.radians((-1 if i == 0 else 1) * 10), 0)
        else: c['root'].location = PARK
# ---------------------------------------------------------------- floating sparkle dust in front of the lens
DUST = []
_dm = [cmat('dust%d' % k, c, 0.5, 0.0, glow=g) for k, (c, g) in enumerate([('#FFE6A0', 3.0), ('#FFFFFF', 2.5), ('#FFB84A', 3.0)])]
_rd = random.Random(77)
for k in range(46):
    o = ball('dust', 1.0, (0, 0, 0), _dm[k % 3], seg=6); o.parent = CAM
    DUST.append((o, _rd.uniform(-0.5, 0.5), _rd.uniform(-0.5, 0.5), _rd.uniform(1.2, 7.0), _rd.uniform(0, 6.28), _rd.uniform(0.4, 1.0)))
DUSTT = [0.0]
def dust_update():
    t = DUSTT[0]; th = 12.0 / CAM.data.lens
    for o, u, v, z, ph, sz in DUST:
        zz = z; x = (u + 0.05 * math.sin(t * 0.7 + ph)) * 2 * zz * th * 9 / 16; y = (v + 0.06 * math.sin(t * 0.5 + ph * 1.3) + ((t * 0.03 + ph) % 1.0) * 0.12) * 2 * zz * th
        o.location = (x, y, -zz); r = 0.0045 * zz * th * 1.6 * sz * (0.7 + 0.3 * math.sin(t * 3 + ph)); o.scale = (r, r, r)
POST.append(dust_update)
MOVABLE = [TIN, CHOC, KNIFE, BOTTLE, BEER, CIG, CIG2, SHELL, PAYBOOK, STAMP, DOC, INKMARK, TAG, BRUSH, NOSIGN, PRIVSIGN, SEESAW] + SMOKE + BIGSMOKE + FLASH + DROPS + SWEAT + STARS + SPARK + CONF + POPS + CRATES
def hide_all():
    for C in ALLC: C.root.location = PARK
    for o in MOVABLE: o.location = PARK
    crowd_place([])
