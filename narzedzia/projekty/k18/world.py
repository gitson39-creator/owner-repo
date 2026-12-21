# ===================================================================== K18 PILECKI sets + cast (appended after world_base.py)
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
# ===================================================================== K18 shared materials
BRASS = cmat('brassm', '#D8A840', 0.35, 0.25, metal=0.3)
METAL = hexm('metalm', '#C8D0D8', 0.35, 0.15)
DARK = hexm('darkm', '#2A2A30', 0.5, 0.06)
REDM = hexm('redm', '#C8202A', 0.5, 0.15)
TIRE = hexm('tirem', '#1E1E22', 0.7, 0.05)
WOOD = tmat('woodm', TX + 'planks.png', 0.7, 0.08, box=0.5)
BUNKW = tmat('bunkwm', TX + 'bunkwood.png', 0.75, 0.08, box=0.5)
GREYP = tmat('greypm', TX + 'greypaint.png', 0.6, 0.08, box=0.4)
CANVAS = tmat('canvasm', TX + 'canvas.png', 0.85, 0.1, box=0.3)
BRICK = tmat('brickm', TX + 'brick.png', 0.85, 0.06, box=0.45)
CONC = hexm('concm', '#C8C4BC', 0.85, 0.1)
WIREM = hexm('wirem', '#3A3A3A', 0.4, 0.04)
STRAW = hexm('strawm', '#C8A868', 0.9, 0.1)
BREADM = tmat('breadm', TX + 'bread.png', 0.7, 0.15, box=2.0)
DOUGH = hexm('doughm', '#F2E4C8', 0.8, 0.2)
NIGHTM = emis_mat('nightm', TX + 'night_bg.png', 0.8)
# ---------------------------------------------------------------- set builders
def gtruck(name, c, yaw=0):
    """grey army truck with canvas cover, cab at -X, open back at +X"""
    r = empty(name, c); r.rotation_euler = (0, 0, math.radians(yaw)); objs = []
    objs.append(rbox(name + 'cab', (1.6, 2.1, 1.5), (-2.2, 0, 1.55), GREYP, r, bev=0.08))
    objs.append(rbox(name + 'hood', (1.3, 1.9, 0.9), (-3.4, 0, 1.25), GREYP, r, bev=0.08))
    objs.append(rbox(name + 'bed', (3.6, 2.2, 0.25), (0.6, 0, 1.0), GREYP, r, bev=0.03))
    for sy in (-1, 1): objs.append(rbox(name + 'side', (3.6, 0.08, 0.6), (0.6, sy * 1.08, 1.42), WOOD, r, bev=0.01))
    objs.append(rbox(name + 'chas', (5.6, 1.4, 0.3), (-0.6, 0, 0.7), DARK, r, bev=0.02))
    cov = cylr(name + 'cov', 1.12, 3.6, (-1.2, 0, 1.7), CANVAS, r, seg=20, rot=(0, 90, 0)); cov.scale = (1.0, 1.0, 1.0); objs.append(cov)
    cyl_hole = plane(name + 'covin', 2.0, 1.0, (2.39, 0, 2.0), hexm('covin', '#2A2620', 0.9, 0.02), r, (math.radians(90), 0, math.radians(90)))
    for x in (-3.3, 0.0, 1.5):
        for sy in (-1, 1): objs.append(cylr(name + 'wh', 0.5, 0.32, (x, sy * 0.95, 0.5), TIRE, r, rot=(90 if sy < 0 else -90, 0, 0)))
    plane(name + 'win', 1.2, 0.6, (-2.2, -1.06, 1.95), cmat('twin', '#9ACDE8', 0.15, 0.35), r, (math.radians(90), 0, 0))
    plane(name + 'wsc', 1.6, 0.6, (-3.02, 0, 1.95), cmat('twin', '#9ACDE8'), r, (math.radians(90), 0, math.radians(-90)))
    bpy.context.view_layer.update()
    for o in objs: add_ink(o, 0.02)
    return r
def fence(c, x0, x1, step=2.6, h=2.6, n=6, lamps=True):
    """camp fence along X at c.y: concrete posts bent inward (+Y) + barbed wire"""
    c = Vector(c); x = x0
    while x <= x1 + 1e-3:
        p = rbox('fpost', (0.16, 0.16, h), c + Vector((x, 0, h / 2)), CONC, bev=0.02); add_ink(p, 0.01)
        t = rbox('ftop', (0.14, 0.6, 0.14), c + Vector((x, 0.22, h + 0.12)), CONC, rot=(35, 0, 0), bev=0.02); add_ink(t, 0.01)
        if lamps and int(round((x - x0) / step)) % 2 == 0:
            ball('flamp', 0.09, c + Vector((x, 0.5, h + 0.32)), GLOW('flampm', '#FFE6A0', 4.0))
        x += step
    for k in range(n):
        z = 0.35 + (h - 0.4) * k / (n - 1); w = cylr('fwire', 0.009, x1 - x0, c + Vector((x0, 0, z)), WIREM, seg=6, rot=(0, 90, 0))
    for k in range(int((x1 - x0) / 0.4)):
        xx = x0 + 0.4 * k
        for j in range(n): ball('barb', 0.02, c + Vector((xx + 0.2 * (j % 2), 0, 0.35 + (h - 0.4) * j / (n - 1))), WIREM, (1.6, 0.4, 0.4), seg=6)
def tower(name, c):
    r = empty(name, c)
    for sx in (-1, 1):
        for sy in (-1, 1): l = rbox(name + 'leg', (0.16, 0.16, 4.2), (sx * 0.9, sy * 0.9, 2.1), WOOD, r, bev=0.01); add_ink(l, 0.01)
    pl = rbox(name + 'pl', (2.6, 2.6, 0.2), (0, 0, 4.3), WOOD, r, bev=0.02); add_ink(pl, 0.015)
    for (sz, p) in [((2.6, 0.08, 1.0), (0, -1.26, 4.9)), ((2.6, 0.08, 1.0), (0, 1.26, 4.9)), ((0.08, 2.6, 1.0), (-1.26, 0, 4.9)), ((0.08, 2.6, 1.0), (1.26, 0, 4.9))]:
        w = rbox(name + 'rail', sz, p, WOOD, r, bev=0.01); add_ink(w, 0.01)
    rf = wedge(name + 'roof', 3.2, 3.2, 1.0, (0, 0, 6.2), hexm('roofm', '#4A3A2A', 0.8, 0.06)); rf.parent = r; rf.location = (0, 0, 6.2); add_ink(rf, 0.02)
    for sx in (-1, 1):
        for sy in (-1, 1): rbox(name + 'post', (0.1, 0.1, 0.9), (sx * 1.2, sy * 1.2, 5.75), WOOD, r, bev=0.0)
    return r
def block(name, c, w=9.0, d=5.0, h=6.0):
    b = rbox(name, (w, d, h), Vector(c) + Vector((0, 0, h / 2)), BRICK, bev=0.05); add_ink(b, 0.03)
    rf = wedge(name + 'roof', w + 0.4, d + 0.4, 1.4, Vector(c) + Vector((0, 0, h)), hexm('broofm', '#5A3A30', 0.8, 0.06), 90); add_ink(rf, 0.03)
    for fl in range(2):
        for k in range(int(w / 1.2)):
            plane(name + 'w', 0.5, 0.8, Vector(c) + Vector((-w / 2 + 0.7 + 1.2 * k, -d / 2 - 0.01, 1.4 + 2.4 * fl)), hexm('bwinm', '#2A2A34', 0.5, 0.05), None, (math.radians(90), 0, 0))
    return b
def bunk(name, c, w=2.0, d=0.9, levels=3):
    r = empty(name, c)
    for sx in (-1, 1):
        for sy in (-1, 1): p = rbox(name + 'p', (0.1, 0.1, 2.5), (sx * w / 2, sy * d / 2, 1.25), BUNKW, r, bev=0.0); add_ink(p, 0.008)
    for k in range(levels):
        z = 0.35 + 0.8 * k
        b = rbox(name + 'b', (w, d, 0.08), (0, 0, z), BUNKW, r, bev=0.01); add_ink(b, 0.008)
        m = rbox(name + 'm', (w - 0.1, d - 0.1, 0.1), (0, 0, z + 0.09), STRAW, r, bev=0.03)
    return r
def table(name, c, w=1.4, d=0.8, h=0.76, m=None):
    r = empty(name, c); m = m or WOOD
    t = rbox(name + 't', (w, d, 0.06), (0, 0, h), m, r, bev=0.02); add_ink(t, 0.01)
    for sx in (-1, 1):
        for sy in (-1, 1): rbox(name + 'l', (0.06, 0.06, h), (sx * (w / 2 - 0.08), sy * (d / 2 - 0.08), h / 2), m, r, bev=0.0)
    return r
def candle(name, p):
    cylr(name, 0.025, 0.12, p, hexm('candm', '#F4EFE2', 0.6, 0.25), seg=10); f = ball(name + 'f', 0.022, Vector(p) + Vector((0, 0, 0.15)), FLM, (0.7, 0.7, 1.5), seg=8); return f
def rubble(c, n=10, r0=0.3, r1=0.9, seed=1):
    rd = random.Random(seed)
    for k in range(n):
        b = ball('rub', rd.uniform(r0, r1), Vector(c) + Vector((rd.uniform(-3, 3), rd.uniform(-1.5, 1.5), 0.0)), hexm('rubm%d' % (k % 3), ['#8A7E70', '#7A6E62', '#9A8A7A'][k % 3], 0.9, 0.08), (1.3, 1.0, 0.6), seg=10)
        lump(b, 0.12, 0.6); add_ink(b, 0.02)
def sandbags(c, n=6, yaw=0):
    r = empty('sbags', c); r.rotation_euler = (0, 0, math.radians(yaw)); m = hexm('sbagm', '#B8A070', 0.9, 0.08)
    for row in range(3):
        for k in range(n - row):
            b = ball('sbag', 0.3, ((k - (n - row - 1) / 2) * 0.55, 0, 0.16 + row * 0.26), m, (1.0, 0.6, 0.45), r, seg=14); add_ink(b, 0.012)
    return r
def pine(c, h=4.0):
    cylr('ptr', 0.12, h * 0.3, c, hexm('ptrm', '#4A3A2A', 0.8, 0.05), seg=8)
    for k in range(3):
        cn = cylr('pcone', h * (0.32 - 0.07 * k), h * 0.4, Vector(c) + Vector((0, 0, h * (0.25 + 0.22 * k))), hexm('pinem', '#1E4A36', 0.8, 0.06), r2=0.02, seg=12); add_ink(cn, 0.02)
def flagpole(name, c, h=3.4):
    cylr(name + 'p', 0.04, h, c, hexm('fpolem', '#E8E8E8', 0.5, 0.2), seg=10)
    return plane(name + 'f', 1.2, 0.75, Vector(c) + Vector((0.62, 0, h - 0.45)), tmat('flagm', TX + 'flag_pl.png', 0.8, 0.4), None, (math.radians(90), 0, 0))

# ---------------------------------------------------------------- props
GLOWB = None
SMOKE = [ball('smk', 1.0, PARK, cmat('smkm', '#5A5050', 0.9, 0.12), seg=12) for k in range(12)]
FIRE = [ball('fire', 1.0, PARK, GLOW('firem', '#FF8A2A', 7.0), seg=12) for k in range(10)]
FLASH = [ball('flash', 1.0, PARK, GLOW('flashm', '#FFF6C0', 10.0), seg=12) for k in range(2)]
SWEAT = [ball('sweat', 0.035, PARK, cmat('sweatm', '#BFE8FF', 0.1, 0.4), (0.8, 0.8, 1.3), seg=10) for k in range(6)]
DROPS = [ball('drop', 0.03, PARK, cmat('dropm', '#BFE8FF', 0.1, 0.5), (0.5, 0.5, 2.2), seg=8) for k in range(60)]
STARS = [ball('star', 0.05, PARK, GLOW('starm', '#FFE27A', 4.0), (1, 1, 1), seg=8) for k in range(6)]
SPARK = [ball('spk', 0.03, PARK, GLOW('spkm', '#FFE27A', 6.0), seg=8) for k in range(16)]
BOWL = empty('bowl', PARK); b_ = cylr('bowlb', 0.1, 0.07, (0, 0, 0), hexm('bowlm', '#8A9AA8', 0.4, 0.15), BOWL, r2=0.13, seg=20); add_ink(b_, 0.006)
cylr('soup', 0.115, 0.005, (0, 0, 0.055), cmat('soupm', '#B8A878', 0.2, 0.3), BOWL, seg=20)
BREAD = empty('bread', PARK); b_ = ball('breadb', 0.11, (0, 0, 0.05), BREADM, (1.4, 0.8, 0.6), BREAD, seg=14); add_ink(b_, 0.006)
BATON = empty('baton', PARK); cylr('batb', 0.025, 0.55, (0, 0, 0), hexm('batm', '#2A2A2A', 0.5, 0.05), BATON, seg=8)
PAPER = empty('paper', PARK); plane('papp', 0.21, 0.28, (0, 0, 0), tmat('reportm', TX + 'report.png', 0.8, 0.45), PAPER, (math.radians(90), 0, 0))
ROLL = empty('roll', PARK); cylr('rollb', 0.018, 0.12, (0, 0, 0), hexm('rollm', '#F4ECD8', 0.8, 0.3), ROLL, seg=10, rot=(0, 90, 0))
PENCIL = empty('pencil', PARK); cylr('penb', 0.007, 0.15, (0, 0, 0), hexm('penm', '#E8B030', 0.6, 0.2), PENCIL, seg=6)
PLIERS = empty('pliers', PARK)
for sx in (-1, 1): rbox('plh', (0.02, 0.02, 0.14), (sx * 0.015, 0, -0.07), REDM, PLIERS, rot=(0, sx * 8, 0), bev=0.005)
rbox('plj', (0.03, 0.02, 0.06), (0, 0, 0.03), METAL, PLIERS, bev=0.005)
KEY = empty('key', PARK); cylr('keyb', 0.006, 0.08, (0, 0, 0), BRASS, KEY, seg=8, rot=(0, 90, 0))
bpy.ops.mesh.primitive_torus_add(major_radius=0.02, minor_radius=0.005, major_segments=16, minor_segments=6); t_ = bpy.context.object; t_.name = 'keyr'; t_.parent = KEY; t_.location = (-0.02, 0, 0); t_.rotation_euler = (math.radians(90), 0, 0); t_.data.materials.append(BRASS)
rbox('keyt', (0.012, 0.004, 0.02), (0.075, 0, -0.01), BRASS, KEY, bev=0.0)
MAGN = empty('magn', PARK); cylr('mgh', 0.012, 0.14, (0, 0, -0.16), DARK, MAGN, seg=8)
bpy.ops.mesh.primitive_torus_add(major_radius=0.07, minor_radius=0.01, major_segments=24, minor_segments=6); t_ = bpy.context.object; t_.name = 'mgr'; t_.parent = MAGN; t_.rotation_euler = (math.radians(90), 0, 0); t_.data.materials.append(BRASS)
ball('mgg', 0.068, (0, 0, 0), GLASS, (1, 0.12, 1), MAGN, seg=16)
RIFLE = empty('rifle', PARK); rbox('rfs', (0.06, 0.05, 0.4), (0, 0, -0.2), WOOD, RIFLE, bev=0.01); cylr('rfb', 0.015, 0.6, (0, 0, 0), DARK, RIFLE, seg=8)
TEA = empty('tea', PARK); cylr('teac', 0.04, 0.09, (0, 0, 0), hexm('team', '#F4F0E8', 0.4, 0.25), TEA, seg=14); cylr('teat', 0.037, 0.004, (0, 0, 0.075), cmat('teatm', '#A0602A', 0.2, 0.2), TEA, seg=14)
TEADROPS = [ball('tdrop', 0.02, PARK, cmat('tdropm', '#C8803A', 0.1, 0.4), (0.8, 0.8, 1.3), seg=8) for k in range(10)]
CALS = [plane('cal%d' % y, 0.45, 0.56, PARK, tmat('calm%d' % y, TX + 'cal%d.png' % y, 0.8, 0.6), None, (math.radians(90), 0, 0)) for y in (1940, 1941, 1942, 1943)]
NEWS = plane('news', 0.8, 1.0, PARK, tmat('newsm', TX + 'newspaper.png', 0.8, 0.5), None, (math.radians(90), 0, 0))
_stm = tmat('stampfm', TX + 'stamp_forbidden.png', 0.8, 0.9)
try: _stm.blend_method = 'CLIP'; _stm.surface_render_method = 'DITHERED'
except Exception: pass
_sb = _stm.node_tree.nodes['Principled BSDF']; _stm.node_tree.links.new(_stm.node_tree.nodes['Image Texture'].outputs['Alpha'], _sb.inputs['Alpha'])
img(TX + 'stamp_forbidden.png').alpha_mode = 'STRAIGHT'
STAMPF = plane('stampf', 0.7, 0.26, PARK, _stm, None, (math.radians(90), 0, 0))
POPS = {n: sign_plane('pop_' + n, 'sign_' + n + '.png', w, h, PARK, emit=0.9) for n, w, h in [('1940', 1.2, 0.45), ('warsaw', 1.2, 0.45), ('1943', 1.2, 0.45), ('1948', 1.2, 0.45), ('4859', 1.3, 0.49), ('q', 0.7, 0.52), ('kitchen', 1.1, 0.41), ('london', 1.2, 0.45), ('hero', 1.3, 0.49), ('years', 1.2, 0.45), ('40', 1.2, 0.45)]}

# ===================================================================== SET A: WARSAW STREET (x=0), morning
SA = Vector((0, 0, 0))
ground('sag', SA, 140, 140, tmat('cobm', TX + 'cobble.png', 0.85, 0.06, box=0.35))
backdrop('sabg', 'warsaw_bg.png', SA + Vector((0, -4, 0)), 22, 16, -125, 125, -0.5, 2.0)
rbox('pave', (30, 2.4, 0.15), SA + Vector((0, 4.8, 0.07)), hexm('pavem', '#A8A49C', 0.85, 0.08), bev=0.02)
TRUCK = gtruck('truck', SA + Vector((-1.6, 2.4, 0)), 0)
TRUCK_BACK = SA + Vector((1.2, 2.4, 0))
for x in (-6.0, 5.0): lamp_post(SA + Vector((x, 4.2, 0)), 3.4)
SA_F = plight('saF', SA + Vector((0.5, -3.0, 3.0)), '#FFE8C8', 300, 2.0)
# ===================================================================== SET B: CAMP (x=100): fence along y=2, camp behind (+Y)
SB = Vector((100, 0, 0))
ground('sbg', SB, 140, 140, tmat('gravm', TX + 'gravel.png', 0.9, 0.06, box=0.25))
backdrop('sbbg', 'camp_bg.png', SB + Vector((0, -4, 0)), 30, 18, -125, 125, -1.0, 2.0)
FENCE_Y = 2.0
fence(SB + Vector((0, FENCE_Y, 0)), -13.0, 13.0)
TOWER = tower('tower', SB + Vector((6.5, 4.6, 0)))
block('blk1', SB + Vector((-5.0, 10.5, 0))); block('blk2', SB + Vector((5.5, 11.5, 0)))
SB_S = bpy.data.lights.new('sbS', 'SPOT'); SB_S.energy = 3000; SB_S.spot_size = math.radians(18); SB_S.color = lin('#FFF4D8')[:3]
SB_SO = bpy.data.objects.new('sbS', SB_S); link(SB_SO); SB_SO.location = SB + Vector((6.5, 4.6, 5.3))
ball('sbslamp', 0.18, SB + Vector((6.5, 3.6, 5.2)), GLOW('sbslm', '#FFF4D8', 6.0))
SB_F = plight('sbF', SB + Vector((0.0, -2.5, 3.0)), '#DDE4F0', 220, 2.0)
ROLL_P = [SB + Vector((-3.0 + 0.85 * (k % 8), 4.0 + 1.0 * (k // 8), 0)) for k in range(16)]
# ===================================================================== SET C: BARRACK (x=200)
SC_ = Vector((200, 0, 0))
room('sc', SC_, 8.0, 6.0, 3.0, BUNKW, WOOD, BUNKW)
for x in (-2.6, 0.0, 2.6): bunk('bunk', SC_ + Vector((x, 2.4, 0)))
bunk('bunks', SC_ + Vector((-3.4, 0.2, 0)), 2.0, 0.9).rotation_euler = (0, 0, math.radians(90))
TABLE_C = SC_ + Vector((0.8, -0.4, 0)); table('tabc', TABLE_C, 1.4, 0.8)
CANDLE_C = TABLE_C + Vector((0.4, 0.15, 0.79)); candle('candc', CANDLE_C)
STOOL_C = TABLE_C + Vector((0.0, -0.62, 0)); st_ = rbox('stool', (0.4, 0.4, 0.45), STOOL_C + Vector((0, 0, 0.225)), BUNKW, bev=0.02); add_ink(st_, 0.01)
MAPB, MAPB_CV, _ = framed('mapb', 'map_camp.png', SC_ + Vector((3.85, -0.6, 1.55)), 1.6, 1.2, -90, 0.08, WOOD, emit=0.45)
MAPB_P = SC_ + Vector((3.82, -0.6, 1.55))
plane('scwin', 0.6, 0.5, SC_ + Vector((-1.2, -2.89, 2.1)), hexm('scwinm', '#2A3A5A', 0.5, 0.3), None, (math.radians(90), 0, 0))
SC_L = plight('scL', CANDLE_C + Vector((0, 0, 0.4)), '#FFB868', 160, 0.3); SC_F = plight('scF', SC_ + Vector((0.4, -2.2, 2.4)), '#8AA0D0', 120, 1.5)
SICK_P = SC_ + Vector((0.0, 2.4, 0.53))       # lower bunk, middle
# ===================================================================== SET D: BAKERY (x=300), night shift
SD = Vector((300, 0, 0))
room('sd', SD, 7.0, 5.0, 3.0, tmat('bakewm', TX + 'bakewall.png', 0.8, 0.1, box=0.4), tmat('bakefl', TX + 'cobble.png', 0.85, 0.06, box=0.6), tmat('bakece', TX + 'planks.png', 0.8, 0.06, box=0.5))
OVEN = SD + Vector((-1.9, 1.7, 0))
ov = rbox('oven', (2.4, 1.4, 1.7), OVEN + Vector((0, 0, 0.85)), tmat('ovenm', TX + 'ovenbrick.png', 0.8, 0.1, box=0.5), bev=0.05); add_ink(ov, 0.02)
plane('ovenmouth', 0.9, 0.5, OVEN + Vector((0, -0.71, 0.75)), GLOW('ovenglow', '#FF8A2A', 5.0), None, (math.radians(90), 0, 0))
TABLE_D = SD + Vector((0.6, 0.3, 0)); table('tabd', TABLE_D, 2.0, 0.9, 0.86)
for k in range(5): b = ball('loaf', 0.13, TABLE_D + Vector((-0.7 + 0.35 * k, 0.15 * (k % 2), 0.94)), BREADM, (1.4, 0.8, 0.6), seg=14); add_ink(b, 0.008)
DOUGHS = [ball('dough', 0.12, TABLE_D + Vector((-0.4 + 0.4 * k, -0.2, 0.93)), DOUGH, (1.2, 1.0, 0.6), seg=14) for k in range(3)]
for k in range(3): rbox('shelf', (1.6, 0.4, 0.04), SD + Vector((3.2, -0.6, 0.8 + 0.6 * k)), WOOD, rot=(0, 0, 90), bev=0.01)
DOOR_P = SD + Vector((1.8, 2.38, 0))
plane('doorway', 0.96, 2.06, DOOR_P + Vector((0.48, -0.005, 1.03)), NIGHTM, None, (math.radians(90), 0, 0))
DOOR = empty('door', DOOR_P + Vector((0, -0.05, 0)))
dp = rbox('doorp', (0.94, 0.06, 2.02), (0.47, 0, 1.01), tmat('doorm', TX + 'door.png', 0.7, 0.08, box=0.6), DOOR, bev=0.01); add_ink(dp, 0.01)
rbox('lockp', (0.1, 0.03, 0.18), (0.82, -0.04, 1.0), BRASS, DOOR, bev=0.005)
KEYHOLE = DOOR_P + Vector((0.82, -0.1, 1.0))
PHONE_P = SD + Vector((3.38, 1.4, 1.5))
ph = rbox('phone', (0.06, 0.22, 0.3), PHONE_P, DARK, bev=0.01); add_ink(ph, 0.006)
rbox('phoneh', (0.06, 0.06, 0.24), PHONE_P + Vector((-0.06, -0.06, 0.0)), DARK, bev=0.01)
WIRE_TOP = empty('wiretop', PHONE_P + Vector((0, 0, 1.5)))       # wire from ceiling down to the phone, cut at CUT_Z
cylr('wirea', 0.01, 0.75, (0, 0, -0.75), WIREM, WIRE_TOP, seg=6)
WIRE_BOT = empty('wirebot', PHONE_P + Vector((0, 0, 0.75)))
cylr('wireb', 0.01, 0.6, (0, 0, -0.6), WIREM, WIRE_BOT, seg=6)
WIRE_CUT = PHONE_P + Vector((0, 0, 0.75))
SD_L = plight('sdL', SD + Vector((0.6, 0.0, 2.6)), '#FFD8A0', 220, 0.4); SD_O = plight('sdO', OVEN + Vector((0, -1.2, 0.9)), '#FF8A3A', 260, 0.5)
SD_F = plight('sdF', SD + Vector((0, -2.0, 2.0)), '#FFE0C0', 120, 1.5)
# ===================================================================== SET X: OUTSIDE THE BAKERY, night (x=350)
SX = Vector((350, 0, 0))
ground('sxg', SX, 140, 140, tmat('mudm', TX + 'mud.png', 0.9, 0.05, box=0.2))
backdrop('sxbg', 'night_bg.png', SX + Vector((0, -4, 0)), 30, 18, -125, 125, -1.0, 2.0, 0.8)
bw = rbox('bakeout', (9.0, 0.4, 3.4), SX + Vector((0, 3.2, 1.7)), BRICK, bev=0.03); add_ink(bw, 0.03)
XDOOR_P = SX + Vector((0.5, 2.98, 0))
plane('xdoorlit', 0.96, 2.06, XDOOR_P + Vector((0, 0, 1.03)), GLOW('xdoorm', '#FFB060', 2.5), None, (math.radians(90), 0, 0))
xd = rbox('xdoor', (0.94, 0.06, 2.02), XDOOR_P + Vector((-0.75, -0.35, 1.01)), tmat('doorm', TX + 'door.png'), rot=(0, 0, -55), bev=0.01); add_ink(xd, 0.01)
fence(SX + Vector((0, 9.0, 0)), -14.0, 14.0, 2.6, 2.6, 5)
for p in [(-5, -1), (-7, 2), (5.5, 0.5), (7.5, -2), (-9, -4), (9, 3)]: pine(SX + Vector((p[0], p[1], 0)), 4.6)
SX_L = plight('sxL', XDOOR_P + Vector((0, -1.0, 1.4)), '#FFB060', 200, 0.6); SX_F = plight('sxF', SX + Vector((0, -3.0, 3.0)), '#7A90D8', 220, 2.0)
# ===================================================================== SET E: LONDON OFFICE (x=400)
SE = Vector((400, 0, 0))
room('se', SE, 6.0, 5.0, 3.0, tmat('offwm', TX + 'officewall.png', 0.8, 0.1, box=0.4), WOOD, hexm('offce', '#F0ECE0', 0.8, 0.15))
TABLE_E = SE + Vector((0.0, 0.7, 0)); table('tabe', TABLE_E, 1.8, 0.9, 0.78)
cylr('elamp', 0.06, 0.35, TABLE_E + Vector((-0.6, 0.2, 0.81)), BRASS, seg=10); ball('elamps', 0.16, TABLE_E + Vector((-0.6, 0.2, 1.2)), GLOW('elampm', '#7ADA8A', 2.5), (1, 1, 0.6))
chair('che', TABLE_E + Vector((0, 0.75, 0)), 0, 0.45, '#5A3A22')
EMAP, EMAP_CV, _ = framed('emap', 'map_europe.png', SE + Vector((0.0, 2.38, 1.75)), 2.0, 1.5, 0, 0.1, WOOD, emit=0.5)
EMAP_P = SE + Vector((0.0, 2.33, 1.75))
SE_L = plight('seL', SE + Vector((0, 0.4, 2.5)), '#FFE8C8', 260, 0.5); SE_F = plight('seF', SE + Vector((0.5, -2.0, 2.0)), '#FFE0C0', 140, 1.5)
# ===================================================================== SET F: WARSAW 1944 RUINS (x=500)
SF = Vector((500, 0, 0))
ground('sfg', SF, 140, 140, tmat('rubm', TX + 'rubble.png', 0.9, 0.06, box=0.2))
backdrop('sfbg', 'ruins_bg.png', SF + Vector((0, -4, 0)), 26, 18, -125, 125, -1.0, 2.0)
rubble(SF + Vector((-3.5, 3.5, 0)), 10, seed=3); rubble(SF + Vector((4.0, 4.5, 0)), 10, seed=5)
for (p, rz) in [((-5.5, 6.0), 8), ((5.0, 7.0), -12)]:
    w = rbox('ruinw', (3.0, 0.4, 3.6), SF + Vector((p[0], p[1], 1.8)), BRICK, rot=(0, 0, rz), bev=0.04); add_ink(w, 0.02)
BARR = SF + Vector((0.0, 1.8, 0))
sandbags(BARR, 7, 0)
for k in range(3): rbox('barplank', (2.4, 0.08, 0.25), BARR + Vector((0.3 * k - 0.3, 0.25, 0.9 + 0.2 * k)), WOOD, rot=(0, 15 - 12 * k, 0), bev=0.01)
FLAGF = flagpole('flagf', BARR + Vector((1.6, 0.3, 0)), 3.0)
SF_F = plight('sfF', SF + Vector((0, -2.5, 3.0)), '#FFB070', 260, 2.0); SF_G = plight('sfG', SF + Vector((2.0, 4.0, 1.0)), '#FF7A2A', 400, 1.0)
# ===================================================================== SET G: PRISON (x=600): bars partition along x=0
SG = Vector((600, 0, 0))
room('sg', SG, 6.0, 5.0, 3.0, tmat('cellm', TX + 'cellwall.png', 0.85, 0.06, box=0.4), hexm('cellfl', '#5A5A58', 0.85, 0.05), hexm('cellce', '#6A6A68', 0.85, 0.05))
for k in range(11): cylr('pbar', 0.03, 3.0, SG + Vector((0, -2.0 + 0.4 * k, 0)), DARK, seg=8)
rbox('pbarr', (0.08, 4.4, 0.08), SG + Vector((0, 0, 1.0)), DARK, bev=0.0)
plane('gwin', 0.7, 0.45, SG + Vector((1.4, 2.39, 2.3)), cmat('gwinm', '#C8D8F0', 0.4, 1.2), None, (math.radians(90), 0, 0))
for k in range(4): cylr('gwbar', 0.015, 0.45, SG + Vector((1.12 + 0.18 * k, 2.36, 2.08)), DARK, seg=6)
CHAIR_G = SG + Vector((1.4, 0.4, 0)); chair('chg', CHAIR_G, 0, 0.45, '#4A4A48')
LAMPH = empty('lamph', SG + Vector((1.4, 0.1, 3.0)))
cylr('lcord', 0.008, 0.7, (0, 0, -0.7), DARK, LAMPH, seg=6)
sh_ = cylr('lshade', 0.06, 0.18, (0, 0, -0.88), DARK, LAMPH, r2=0.24, seg=16, rot=(180, 0, 0)); sh_.location = (0, 0, -0.7)
ball('lbulb', 0.06, (0, 0, -0.86), GLOW('lbulbm', '#FFE8A0', 6.0), parent=LAMPH, seg=10)
_ld = bpy.data.lights.new('sgL', 'POINT'); _ld.energy = 260; _ld.color = lin('#FFE0A0')[:3]; _ld.shadow_soft_size = 0.1
SG_L = bpy.data.objects.new('sgL', _ld); link(SG_L); SG_L.parent = LAMPH; SG_L.location = (0, 0, -0.95)
SG_F = plight('sgF', SG + Vector((0, -2.0, 2.0)), '#9AA8C8', 120, 1.5)
# ===================================================================== SET H: MEMORIAL TODAY (x=700)
SH = Vector((700, 0, 0))
ground('shg', SH, 140, 140, tmat('shgm', TX + 'grass.png', 0.9, 0.06, box=0.2))
rbox('plaza', (10, 8, 0.1), SH + Vector((0, 0.5, 0.05)), tmat('plazam', TX + 'cobble.png', 0.85, 0.06, box=0.4), bev=0.0)
backdrop('shbg', 'memorial_bg.png', SH + Vector((0, -4, 0)), 26, 16, -125, 125, -1.0, 2.0)
ped = rbox('ped', (1.6, 0.8, 1.2), SH + Vector((0, 2.0, 0.6)), hexm('pedm', '#B8B4AC', 0.8, 0.12), bev=0.04); add_ink(ped, 0.02)
PORT, PORT_CV, _ = framed('port', 'portrait.png', SH + Vector((0, 2.0, 1.95)), 0.9, 1.2, 0, 0.1, GOLD, emit=0.5)
PORT_P = SH + Vector((0, 1.95, 1.95))
for k in range(12): ball('flower', 0.07, SH + Vector((-0.9 + 0.16 * k, 1.45 + 0.08 * (k % 2), 0.17)), hexm('flw%d' % (k % 2), ['#D8202A', '#FFFFFF'][k % 2], 0.6, 0.3), seg=10)
for k in range(6): candle('mcand', SH + Vector((-0.7 + 0.28 * k, 1.25, 0.1)))
for x in (-3.0, 3.0): flagpole('flagh', SH + Vector((x, 2.6, 0)), 3.6)
SH_F = plight('shF', SH + Vector((0, -2.0, 3.0)), '#FFF4E0', 200, 2.0)
# ===================================================================== SET W: WARSAW APARTMENT (x=800)
SW = Vector((800, 0, 0))
room('sw', SW, 6.0, 5.0, 3.0, tmat('wallpm', TX + 'wallpaper.png', 0.8, 0.1, box=0.4), WOOD, hexm('swce', '#F0E8D8', 0.8, 0.15))
TABLE_W = SW + Vector((0.0, 0.4, 0)); table('tabw', TABLE_W, 1.4, 0.8)
chair('chw1', TABLE_W + Vector((-0.95, 0, 0)), 90, 0.45, '#6A4A2A'); chair('chw2', TABLE_W + Vector((0.95, 0, 0)), -90, 0.45, '#6A4A2A')
FLAGW, FLAGW_CV, _ = framed('flagw', 'flag_pl.png', SW + Vector((-1.5, 2.38, 1.8)), 1.3, 0.8, 0, 0.08, WOOD, emit=0.5)
plane('swwin', 1.0, 1.2, SW + Vector((1.4, 2.39, 1.6)), emis_mat('swwinm', TX + 'warsaw_bg.png', 1.0), None, (math.radians(90), 0, 0))
DOORW_P = SW + Vector((-2.98, -0.8, 0))
DOORW = empty('doorw', DOORW_P)
dw = rbox('doorwp', (0.06, 0.94, 2.02), (0, 0.47, 1.01), tmat('doorm', TX + 'door.png'), DOORW, bev=0.01); add_ink(dw, 0.01)
lamp_c = cylr('swlc', 0.01, 0.6, SW + Vector((0, 0.4, 2.4)), DARK, seg=6); ball('swlb', 0.12, SW + Vector((0, 0.4, 2.35)), GLOW('swlbm', '#FFD27A', 4.0))
SW_L = plight('swL', SW + Vector((0, 0.4, 2.2)), '#FFC880', 260, 0.4); SW_F = plight('swF', SW + Vector((0.5, -2.0, 2.0)), '#FFE0C0', 140, 1.5)

# ===================================================================== CAST
def KCW(key, cloth, **kw): return KC(key, 'wit', cloth, H=1.78, shoe='#2A1A10', hair='cap', expr='neutral', **kw)
WIT = KCW('wit', 'wit_c', sleeve='#7A6A58', legc='#4A4038', hairc='#3A2818')
WITU = KCW('witu', 'witu_c', sleeve='#6E7442', legc='#5A6038', hairc='#3A2818'); hat(WITU, 'kepi', '#6E7442')
WITP = KCW('witp', 'pris_c', sleeve='#5A6A8A', legc='#5A6A8A', hairc='#8A7A68', girth=0.9)
WITA = KCW('wita', 'witu_c', sleeve='#6E7442', legc='#5A6038', hairc='#3A2818'); hat(WITA, 'helmet', '#5E6638')
WITJ = KCW('witj', 'jail_c', sleeve='#5A5A58', legc='#3A3A38', hairc='#6A5A48', girth=0.88)
JAN = KC('jan', 'jan', 'pris_c', H=1.84, girth=1.05, sleeve='#5A6A8A', legc='#5A6A8A', shoe='#3A2A1A', hair='cap', hairc='#7A6A5A', expr='neutral')
EDEK = KC('edek', 'edek', 'pris_c', H=1.7, girth=0.9, sleeve='#5A6A8A', legc='#5A6A8A', shoe='#3A2A1A', hair='cap', hairc='#B89A6A', expr='neutral')
G1 = KC('g1', 'g1', 'guard_c', H=1.86, sleeve='#6A7066', legc='#4A4E48', shoe='#1A1A1A', hair='cap', hairc='#C8A060', expr='angry'); hat(G1, 'helmet', '#5A605A')
G2 = KC('g2', 'g2', 'guard_c', H=1.8, girth=1.15, belly=0.3, sleeve='#6A7066', legc='#4A4E48', shoe='#1A1A1A', hair='cap', hairc='#3A2818', expr='angry'); hat(G2, 'flat', '#5A605A')
COMM = KC('comm', 'comm', 'comm_c', H=1.82, sleeve='#3A4234', legc='#2A3024', shoe='#1A1A1A', hair='cap', hairc='#1A1414', expr='angry'); hat(COMM, 'flat', '#3A4234')
LON = KC('lon', 'lon', 'lon_c', H=1.76, sleeve='#8A7A4A', legc='#6A5A34', shoe='#3A2410', hair='cap', hairc='#C8A060', expr='neutral'); hat(LON, 'kepi', '#8A7A4A')
WIFE = KC('wife', 'wife', 'wife_c', H=1.66, skirt=0.2, sleeve='#7A3A4A', legc='#E8B888', shoe='#3A2410', hair='cap', hairc='#5A3A22', expr='sad')
KID = KC('kid', 'kid', 'kid_c', H=1.15, head_k=1.15, sleeve='#E8E8E8', legc='#3A3A44', hair='cap', hairc='#C89A4A', expr='happy')
FRIEND = KC('fr', 'jan', 'crowd_4A5A6A', H=1.82, girth=1.05, sleeve='#4A5A6A', legc='#3A3A44', shoe='#2A1A10', hair='cap', hairc='#5A3A22', expr='happy')
ALLC = [WIT, WITU, WITP, WITA, WITJ, JAN, EDEK, G1, G2, COMM, LON, WIFE, KID, FRIEND]
# armband (uprising), number patch (prisoner), bandage (prison)
ARMB = cylr('armband', WITA.R * 0.2, WITA.R * 0.3, (0, 0, -WITA.R * 0.85), tmat('armbm', TX + 'armband.png', 0.7, 0.4), WITA.arms[0][0], seg=16)
_th = WITP.neck.location.z; _w = WITP.R * 0.92 * 0.9
PATCH = plane('patch', WITP.R * 0.8, WITP.R * 0.27, (-WITP.R * 0.35, -_w * 1.0 - 0.012, _th * 0.72), tmat('patchm', TX + 'patch.png', 0.7, 0.5), WITP.hips, (math.radians(90), 0, 0))
BAND = ball('bandage', WITJ.R * 1.08, (0, WITJ.R * 0.02, WITJ.R * 0.35), hexm('bandm', '#F4F0E8', 0.8, 0.3), (1.0, 1.0, 0.45), WITJ.headr, seg=20); add_ink(BAND, WITJ.R * 0.04)
# ---------------------------------------------------------------- crowds
_crowd_head = None
def crowd_person(name, loc, cloth, hairc='#2A1A14', H=1.65, yaw=180, parent=None, helmet=None):
    global _crowd_head
    if _crowd_head is None: _crowd_head = head_mat('crowd_head', '#F0BE78', FC + 'crowd_atlas.png')
    root = empty(name, loc, parent); root.rotation_euler = (0, 0, math.radians(yaw)); R = H / 6.6
    cm = soft_mat('cl_' + cloth, '#FFFFFF', 0.7, 0.25, 0.1, tex=FC + cloth + '.png')
    tor = lathe(name + 't', [(R * 0.95, 0), (R * 1.0, R * 0.6), (R * 0.85, R * 1.3), (R * 0.4, R * 1.6), (R * 0.2, R * 1.65)], 20, cm, root)
    hd = uvsphere(name + 'h', 1.0, 24, 12, _crowd_head, root); hd.location = (0, 0, R * 2.35); hd.scale = (R * 1.02, R * 0.96, R * 0.98)
    if helmet:
        hm = soft_mat('crowd_helm' + helmet, helmet, 0.6, 0.2, 0.1)
        hr = uvsphere(name + 'hr', 1.0, 20, 10, hm, root); hr.location = (0, R * 0.05, R * 2.7); hr.scale = (R * 1.14, R * 1.14, R * 0.7)
        cylr(name + 'hb', R * 1.5, R * 0.06, (0, R * 0.05, R * 2.66), hm, root, r2=R * 1.38)
    else:
        hm = soft_mat('ch_' + hairc, hairc, 0.6, 0.3, 0.06)
        hr = uvsphere(name + 'hr', 1.0, 20, 10, hm, root); hr.location = (0, R * 0.18, R * 2.52); hr.scale = (R * 1.1, R * 1.06, R * 0.92)
    arms = []
    for sx in (-1, 1):
        sh = empty(name + 'sh', (sx * R * 0.9, 0, R * 1.3), root); a = capsule(name + 'a', R * 0.13, R * 1.0, cm, sh); arms.append(sh)
    bpy.context.view_layer.update()
    for o in (tor, hd, hr): add_ink(o, R * 0.08)
    return dict(root=root, arms=arms, R=R, legs=None)
CIVC = ['crowd_7A6A58', 'crowd_4A5A6A', 'crowd_8A4A3A', 'crowd_6A6A4A', 'crowd_3A3A44', 'crowd_9A8A6A', 'crowd_mD8202A', 'crowd_m3A5A8A', 'crowd_mE8B030', 'crowd_mFFFFFF']
HAIRS = ['#2A1A14', '#5A3A22', '#C89A4A', '#1A1414', '#8A5A3A', '#D8D8D8']
CIV = [crowd_person('cv%d' % k, PARK, CIVC[k % 10], HAIRS[(k * 5) % 6], H=random.Random(k).uniform(1.55, 1.8)) for k in range(12)]
PRIS = [crowd_person('pr%d' % k, PARK, 'crowd_pris', '#8A7A68', H=random.Random(50 + k).uniform(1.6, 1.8)) for k in range(16)]
GUARDS = [crowd_person('gd%d' % k, PARK, 'crowd_guard', H=random.Random(80 + k).uniform(1.75, 1.85), helmet='#5A605A') for k in range(3)]
ALLCROWD = CIV + PRIS + GUARDS
def crowd_place(grp, pts, t=0.0, yaw_fn=None, mode='idle'):
    for k, c in enumerate(grp):
        if k < len(pts):
            p = Vector((pts[k][0], pts[k][1], pts[k][2] if len(pts[k]) > 2 else 0.0)); c['root'].location = p
            c['root'].rotation_euler = (0, math.radians(6 * math.sin(t * 20 + k)) if mode == 'scared' else 0, math.radians(yaw_fn(k, p) if yaw_fn else 0))
            for i, sh in enumerate(c['arms']):
                if mode == 'scared': sh.rotation_euler = (math.radians(-160 - 15 * math.sin(t * 14 + k + i)), math.radians((-1 if i == 0 else 1) * 30), 0)
                elif mode == 'salute' and i == 1: sh.rotation_euler = (math.radians(-150), math.radians(-50), 0)
                elif mode == 'droop': sh.rotation_euler = (math.radians(-4), math.radians((-1 if i == 0 else 1) * 4), 0)
                else: sh.rotation_euler = (math.radians(-12), math.radians((-1 if i == 0 else 1) * 10), 0)
            if mode == 'droop': c['root'].rotation_euler = (math.radians(8), 0, math.radians(yaw_fn(k, p) if yaw_fn else 0))
        else: c['root'].location = PARK
# ---------------------------------------------------------------- floating dust in front of the lens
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
MOVABLE = [BOWL, BREAD, BATON, PAPER, ROLL, PENCIL, PLIERS, KEY, MAGN, RIFLE, TEA, NEWS, STAMPF] + SMOKE + FIRE + FLASH + SWEAT + DROPS + STARS + SPARK + TEADROPS + CALS + list(POPS.values())
def hide_all():
    for C in ALLC: C.root.location = PARK
    for o in MOVABLE: o.location = PARK
    crowd_place(ALLCROWD, [])
