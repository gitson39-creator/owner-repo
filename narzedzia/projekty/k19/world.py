# ===================================================================== K19 YAMAGUCHI sets + cast (appended after world_base.py)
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
# ===================================================================== K19 shared materials
BRASS = cmat('brassm', '#D8A840', 0.35, 0.25, metal=0.3)
METAL = hexm('metalm', '#C8D0D8', 0.35, 0.15)
DARK = hexm('darkm', '#2A2A30', 0.5, 0.06)
REDM = hexm('redm', '#C8202A', 0.5, 0.15)
TIRE = hexm('tirem', '#1E1E22', 0.7, 0.05)
WOOD = tmat('woodm', TX + 'planks.png', 0.7, 0.08, box=0.5)
GREYP = tmat('greypm', TX + 'greypaint.png', 0.6, 0.08, box=0.4)
BRICK = tmat('brickm', TX + 'brick.png', 0.85, 0.06, box=0.45)
CONC = hexm('concm', '#C8C4BC', 0.85, 0.1)
WIREM = hexm('wirem', '#3A3A3A', 0.4, 0.04)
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
def pine(c, h=4.0):
    cylr('ptr', 0.12, h * 0.3, c, hexm('ptrm', '#4A3A2A', 0.8, 0.05), seg=8)
    for k in range(3):
        cn = cylr('pcone', h * (0.32 - 0.07 * k), h * 0.4, Vector(c) + Vector((0, 0, h * (0.25 + 0.22 * k))), hexm('pinem', '#1E4A36', 0.8, 0.06), r2=0.02, seg=12); add_ink(cn, 0.02)

def amat(name, png, rough=0.8, emit=0.6):
    m = tmat(name, TX + png, rough, emit)
    try: m.blend_method = 'CLIP'; m.surface_render_method = 'DITHERED'
    except Exception: pass
    nt = m.node_tree; nt.links.new(nt.nodes['Image Texture'].outputs['Alpha'], nt.nodes['Principled BSDF'].inputs['Alpha'])
    img(TX + png).alpha_mode = 'STRAIGHT'; return m
def jhouse3d(name, c, w=3.0, d=2.6, h=2.4, yaw=0, wall='#E8DCC0'):
    r = empty(name, c); r.rotation_euler = (0, 0, math.radians(yaw))
    b = rbox(name + 'b', (w, d, h), (0, 0, h / 2), hexm('jw_' + wall, wall, 0.85, 0.08), r, bev=0.02)
    for k in range(int(w / 0.9) + 1): rbox(name + 'p', (0.08, 0.06, h), (-w / 2 + 0.9 * k, -d / 2 - 0.02, h / 2), hexm('jpost', '#5A3A22', 0.8, 0.06), r, bev=0.0)
    plane(name + 'sh', w * 0.5, h * 0.55, (w * 0.12, -d / 2 - 0.03, h * 0.42), tmat('shojim', TX + 'shoji.png', 0.8, 0.25, rep=(1.5, 1)), r, (math.radians(90), 0, 0))
    rf = wedge(name + 'rf', w + 0.7, d + 0.7, 1.0, (0, 0, h), hexm('jroof', '#3A3A48', 0.7, 0.06), 90); rf.parent = r; rf.location = (0, 0, h)
    bpy.context.view_layer.update(); add_ink(b, 0.02); add_ink(rf, 0.02); return r
def upole(c, h=6.0):
    p = cylr('upole', 0.09, h, c, hexm('upolem', '#5A4A3A', 0.8, 0.05), seg=8); add_ink(p, 0.01)
    rbox('upx', (1.4, 0.08, 0.08), Vector(c) + Vector((0, 0, h - 0.4)), hexm('upolem', '#5A4A3A'), bev=0.0)
def cloud(c, s=1.0, m=None, seed=1):
    rd = random.Random(seed); m = m or cmat('cloudm', '#FFFFFF', 0.9, 0.5)
    for k in range(5): ball('cl', s * rd.uniform(0.5, 0.9), Vector(c) + Vector((s * (k - 2) * 0.6, rd.uniform(-0.2, 0.2) * s, rd.uniform(-0.15, 0.25) * s)), m, seg=12)
# ===================================================================== K19 shared materials
PAPERM = hexm('paperm', '#F8F4E8', 0.8, 0.3)
BANDM = hexm('bandm', '#F4F0E8', 0.8, 0.3)
LEATHER = hexm('leatherm', '#6A3A1A', 0.6, 0.08)
# ---------------------------------------------------------------- props
SMOKE = [ball('smk', 1.0, PARK, cmat('smkm', '#6A6060', 0.9, 0.12), seg=12) for k in range(12)]
FIRE = [ball('fire', 1.0, PARK, GLOW('firem', '#FF8A2A', 7.0), seg=12) for k in range(10)]
SWEAT = [ball('sweat', 0.035, PARK, cmat('sweatm', '#BFE8FF', 0.1, 0.4), (0.8, 0.8, 1.3), seg=10) for k in range(6)]
STARS = [ball('star', 0.05, PARK, GLOW('starm', '#FFE27A', 4.0), (1, 1, 1), seg=8) for k in range(6)]
SPARK = [ball('spk', 0.03, PARK, GLOW('spkm', '#FFE27A', 6.0), seg=8) for k in range(16)]
DEBRIS = [ball('deb', 1.0, PARK, hexm('debm%d' % (k % 3), ['#8A7E70', '#5A4A3A', '#A89880'][k % 3], 0.9, 0.08), (1.3, 1.0, 0.7), seg=8) for k in range(14)]
PAPERS = [plane('ppr', 0.21, 0.28, PARK, PAPERM, None, (math.radians(90), 0, 0)) for k in range(10)]
BRIEF = empty('brief', PARK); b_ = rbox('brb', (0.42, 0.1, 0.3), (0, 0, -0.18), LEATHER, BRIEF, bev=0.02); add_ink(b_, 0.006)
rbox('brh', (0.12, 0.03, 0.04), (0, 0, 0.0), DARK, BRIEF, bev=0.01)
SUIT = empty('suitc', PARK); b_ = rbox('suitb', (0.55, 0.18, 0.4), (0, 0, -0.22), hexm('suitm', '#8A5A2A', 0.6, 0.08), SUIT, bev=0.03); add_ink(b_, 0.008)
rbox('suith', (0.14, 0.03, 0.04), (0, 0, 0.0), DARK, SUIT, bev=0.01)
HANKO = empty('hanko', PARK); cylr('hkb', 0.018, 0.07, (0, 0, 0), hexm('hkm', '#E8D8B0', 0.5, 0.2), HANKO, seg=12); cylr('hkr', 0.019, 0.008, (0, 0, -0.004), REDM, HANKO, seg=12)
CERT = plane('cert', 0.36, 0.48, PARK, tmat('certm', TX + 'cert.png', 0.8, 0.5), None, (math.radians(90), 0, 0))
# bomber (fuselage along +X)
BOMBER = empty('bomber', PARK); _bm = hexm('bomberm', '#C8CCD0', 0.35, 0.15)
fu = capsule('bfus', 0.55, 7.0, _bm, BOMBER); fu.rotation_euler = (0, math.radians(90), 0); fu.location = (3.5, 0, 0); add_ink(fu, 0.05)
wg = rbox('bwing', (1.6, 12.0, 0.12), (0.4, 0, 0.1), _bm, BOMBER, bev=0.03); add_ink(wg, 0.04)
tl = rbox('btail', (1.0, 3.6, 0.1), (-3.2, 0, 0.2), _bm, BOMBER, bev=0.02); add_ink(tl, 0.03)
fn = rbox('bfin', (1.2, 0.1, 1.6), (-3.3, 0, 1.0), _bm, BOMBER, bev=0.02); add_ink(fn, 0.03)
for y in (-4.0, -2.0, 2.0, 4.0): e_ = cylr('beng', 0.28, 0.9, (1.0, y, 0.05), _bm, BOMBER, seg=12, rot=(0, 90, 0)); add_ink(e_, 0.02)
ball('bnose', 0.5, (3.4, 0, 0.0), GLASS, (0.6, 1, 1), BOMBER, seg=16)
BOMB = empty('bomb', PARK); bb_ = capsule('bombb', 0.32, 1.6, hexm('bombm', '#4A5048', 0.4, 0.1), BOMB); add_ink(bb_, 0.03)
for a in range(4): rbox('bombf', (0.04, 0.5, 0.4), (0, 0, 0.15), hexm('bombm', '#4A5048'), BOMB, rot=(0, 0, 45 + 90 * a), bev=0.01)
# mushroom cloud: root -> stem (scale z) + cap (location z)
MUSH = empty('mush', PARK); _mm = cmat('mushm', '#D8C8B8', 0.9, 0.35); _mo = GLOW('mushg', '#FF9A4A', 3.0)
MSTEM = empty('mstem', (0, 0, 0), MUSH)
for k in range(6): b_ = ball('ms', 0.9 - 0.08 * k, (0.1 * math.sin(k), 0, 1.0 + 1.7 * k), _mm, (1, 1, 1.4), MSTEM, seg=14); lump(b_, 0.12, 0.6)
MCAP = empty('mcap', (0, 0, 10.0), MUSH)
for k in range(9):
    a = k * 2 * math.pi / 9; b_ = ball('mc', 1.9, (2.6 * math.cos(a), 2.6 * math.sin(a), 0.2 * math.sin(3 * a)), _mm, (1, 1, 0.8), MCAP, seg=14); lump(b_, 0.15, 0.6)
b_ = ball('mct', 3.0, (0, 0, 1.2), _mm, (1, 1, 0.7), MCAP, seg=18); lump(b_, 0.15, 0.6)
ball('mcg', 2.6, (0, 0, -0.6), _mo, (1.2, 1.2, 0.5), MCAP, seg=16)
MSKIRT = empty('mskirt', (0, 0, 0), MUSH)
for k in range(10): a = k * 2 * math.pi / 10; b_ = ball('msk', 1.3, (3.2 * math.cos(a), 3.2 * math.sin(a), 0.6), _mm, (1, 1, 0.6), MSKIRT, seg=12); lump(b_, 0.15, 0.6)
def mush_grow(u, base=None):
    u = clamp(u); MSTEM.scale = (0.4 + 0.6 * u, 0.4 + 0.6 * u, max(0.02, u)); MCAP.location = (0, 0, 10.0 * u + 0.5); s = 0.15 + 0.85 * u; MCAP.scale = (s, s, s)
    k = clamp(u * 1.5); MSKIRT.scale = (0.3 + 0.7 * k, 0.3 + 0.7 * k, 0.3 + 0.7 * k)
# big flash ball (behind sets) + camera whiteout overlay
FLASHB = ball('flashb', 1.0, PARK, GLOW('flashbm', '#FFFBE8', 30.0), seg=24)
_wm = bpy.data.materials.new('whiteout'); _wm.use_nodes = True; _nt = _wm.node_tree
for n in list(_nt.nodes):
    if n.type != 'OUTPUT_MATERIAL': _nt.nodes.remove(n)
_tr = _nt.nodes.new('ShaderNodeBsdfTransparent'); _em = _nt.nodes.new('ShaderNodeEmission'); _em.inputs['Strength'].default_value = 1.6; _em.inputs['Color'].default_value = (1, 0.98, 0.92, 1)
_mx = _nt.nodes.new('ShaderNodeMixShader'); _nt.links.new(_tr.outputs[0], _mx.inputs[1]); _nt.links.new(_em.outputs[0], _mx.inputs[2])
_nt.links.new(_mx.outputs[0], _nt.nodes['Material Output'].inputs['Surface'])
try: _wm.surface_render_method = 'BLENDED'
except Exception: pass
try: _wm.blend_method = 'BLEND'
except Exception: pass
WHITE_K = _mx.inputs[0]
WHITEOUT = plane('whiteout', 2.0, 2.0, (0, 0, -0.25), _wm, CAM, (0, 0, 0))
def whiteout(k): WHITE_K.default_value = clamp(k); WHITEOUT.hide_render = k <= 0.001
whiteout(0.0)
_cm = amat('clockm', 'clock815.png')
POPS = {n: sign_plane('pop_' + n, 'sign_' + n + '.png', w, h, PARK, emit=0.9) for n, w, h in [('aug6', 1.2, 0.45), ('aug9', 1.2, 0.45), ('815', 1.2, 0.45), ('3km', 1.1, 0.41), ('again', 1.2, 0.45), ('both', 1.2, 0.45), ('93', 0.7, 0.52), ('q', 0.7, 0.52)]}
POPS['hanko'] = sign_plane('pop_hanko', 'hanko.png', 0.5, 0.5, PARK, emit=0.9)
POPS['clock'] = plane('pop_clock', 0.9, 0.9, PARK, _cm, None, (math.radians(90), 0, 0))
# ===================================================================== SET A: HIROSHIMA STREET (x=0), morning; houses along y=4.5
SA = Vector((0, 0, 0))
ground('sag', SA, 140, 140, tmat('earthm', TX + 'earth.png', 0.9, 0.06, box=0.25))
backdrop('sabg', 'hiro_bg.png', SA + Vector((0, -4, 0)), 24, 16, -125, 125, -0.5, 2.0)
for k, x in enumerate((-9.5, -6.0, -2.6, 0.9, 4.4, 7.9)): jhouse3d('jh', SA + Vector((x, 4.6, 0)), 3.1, 2.6, 2.3 + 0.3 * (k % 2), 0, ['#E8DCC0', '#D8C8A8', '#C8A880'][k % 3])
for x in (-7.8, -1.0, 6.0): upole(SA + Vector((x, 2.8, 0)), 6.0)
for k in range(3): cylr('uwire', 0.008, 14.0, SA + Vector((-7.8, 2.8, 5.4 - 0.25 * k)), WIREM, seg=6, rot=(0, 90, 0))
rbox('road', (40, 3.0, 0.02), SA + Vector((0, 0.6, 0.01)), hexm('roadm', '#A89878', 0.9, 0.06), bev=0.0)
SA_F = plight('saF', SA + Vector((0.5, -3.0, 3.0)), '#FFE8C8', 300, 2.0)
# ===================================================================== SET B: CITY FROM ABOVE (x=100)
SB = Vector((100, 0, 0))
plane('citytop', 80, 80, SB, tmat('citym', TX + 'city_top.png', 0.9, 0.25, rep=(2, 2)), None, (0, 0, 0))
for k, p in enumerate([(-8, 6, 16), (10, -4, 17), (2, 14, 15), (-14, -10, 16), (14, 12, 18)]): cloud(SB + Vector(p), 2.2, None, k)
# ===================================================================== SET C: SHELTER (x=200)
SC_ = Vector((200, 0, 0))
room('sc', SC_, 6.0, 4.0, 2.4, tmat('shelw', TX + 'greywall.png', 0.9, 0.06, box=0.4), tmat('shelf', TX + 'earth.png', 0.9, 0.05, box=0.4), hexm('shelc', '#4A4440', 0.9, 0.05))
for k in range(5): rbox('beam', (0.2, 4.0, 0.2), SC_ + Vector((-2.4 + 1.2 * k, 0, 2.3)), WOOD, bev=0.01)
BENCH_C = SC_ + Vector((0.0, 1.5, 0)); rbox('bench', (3.6, 0.5, 0.42), BENCH_C + Vector((0, 0, 0.21)), WOOD, bev=0.02)
CANDLE_C = SC_ + Vector((0.9, 0.9, 0.0)); candle('candc', CANDLE_C)
SC_L = plight('scL', CANDLE_C + Vector((0, 0, 0.4)), '#FFB868', 160, 0.3); SC_F = plight('scF', SC_ + Vector((0.4, -1.4, 2.0)), '#8AA0D0', 90, 1.5)
# ===================================================================== SET D: TRAIN CARRIAGE (x=300), window along back wall
SD = Vector((300, 0, 0))
room('sd', SD, 8.0, 3.0, 2.6, tmat('trainw', TX + 'planks.png', 0.75, 0.08, box=0.5), hexm('trainfl', '#5A4A3A', 0.85, 0.05), hexm('trainc', '#E8E0C8', 0.8, 0.15))
for x in (-2.4, 0.0, 2.4): plane('twin', 1.6, 0.9, SD + Vector((x, 1.39, 1.5)), GLASS, None, (math.radians(90), 0, 0))
_bwall = SD + Vector((0, 1.39, 1.5))
COUNTRY = empty('country', SD + Vector((0, 4.0, 1.4)))
for k in range(3): plane('cbg', 12.0, 6.0, (-12.0 + 12.0 * k, 0, 0), emis_mat('countrym', TX + 'country_bg.png', 1.0), COUNTRY, (math.radians(90), 0, 0))
BENCH_D = SD + Vector((0.0, 0.95, 0)); rbox('tbench', (7.6, 0.6, 0.45), BENCH_D + Vector((0, 0, 0.225)), hexm('tbenchm', '#6A4A2A', 0.7, 0.08), bev=0.02)
rbox('tback', (7.6, 0.12, 0.6), BENCH_D + Vector((0, 0.32, 0.75)), hexm('tbenchm', '#6A4A2A'), bev=0.02)
NAGB = sign_plane('nagb', 'st_naga.png', 1.6, 0.5, PARK, 0, None, 0.6)
SD_L = plight('sdL', SD + Vector((0, 0.0, 2.3)), '#FFF0D8', 160, 1.0); SD_F = plight('sdF', SD + Vector((0.3, -1.2, 1.8)), '#FFE8C8', 120, 1.2)
# ===================================================================== SET E: NAGASAKI OFFICE (x=400): big window in back wall
SE = Vector((400, 0, 0))
room('se', SE, 6.0, 5.0, 3.0, tmat('offwm', TX + 'officewall2.png', 0.8, 0.1, box=0.4), WOOD, hexm('offce', '#F0ECE0', 0.8, 0.15))
WIN_E = SE + Vector((-0.6, 2.37, 1.65))
plane('sewin', 2.4, 1.4, WIN_E, emis_mat('nagam', TX + 'naga_bg.png', 1.0), None, (math.radians(90), 0, 0))
for (sz, p) in [((2.6, 0.1, 0.1), (0, 0, 0.75)), ((2.6, 0.1, 0.1), (0, 0, -0.75)), ((0.1, 0.1, 1.5), (-1.25, 0, 0)), ((0.1, 0.1, 1.5), (1.25, 0, 0)), ((0.06, 0.08, 1.4), (0, 0, 0))]:
    rbox('sewf', sz, WIN_E + Vector(p) + Vector((0, -0.03, 0)), WOOD, bev=0.0)
WINFLASH = plane('winflash', 2.4, 1.4, PARK, GLOW('winflm', '#FFFFFF', 25.0), None, (math.radians(90), 0, 0))
DESK = empty('desk', SE + Vector((0.8, 0.5, 0)))
dt = rbox('deskt', (1.8, 0.9, 0.06), (0, 0, 0.76), WOOD, DESK, bev=0.02); add_ink(dt, 0.01)
for sx in (-1, 1): rbox('deskp', (0.08, 0.86, 0.74), (sx * 0.84, 0, 0.37), WOOD, DESK, bev=0.01)
for k in range(3): rbox('dpap', (0.25, 0.32, 0.01 + 0.01 * k), (-0.5 + 0.12 * k, -0.1, 0.8 + 0.01 * k), PAPERM, DESK, rot=(0, 0, 8 * k), bev=0.0)
rbox('dphone', (0.2, 0.16, 0.1), (0.55, 0.15, 0.84), DARK, DESK, bev=0.02)
chair('che', SE + Vector((0.8, 1.15, 0)), 0, 0.45, '#5A3A22')
for k in range(2): rbox('cab', (0.8, 0.5, 1.4), SE + Vector((2.4, 1.6 - 1.0 * k, 0.7)), GREYP, bev=0.02)
SE_L = plight('seL', SE + Vector((0, 0.4, 2.6)), '#FFE8C8', 260, 0.6); SE_F = plight('seF', SE + Vector((0.5, -2.0, 2.0)), '#FFE0C0', 140, 1.5)
SE_W = plight('seW', WIN_E + Vector((0, -0.6, 0)), '#FFFFFF', 0, 1.5)
# ===================================================================== SET F: NAGASAKI HARBOUR (x=500)
SF = Vector((500, 0, 0))
ground('sfg', SF, 140, 140, tmat('grassm', TX + 'grass.png', 0.9, 0.06, box=0.2))
backdrop('sfbg', 'naga_bg.png', SF + Vector((0, -4, 0)), 24, 16, -125, 125, -0.5, 2.0)
plane('sfsea', 60, 6, SF + Vector((0, 8.0, 0.02)), cmat('seam', '#3A7AB0', 0.2, 0.3), None, (0, 0, 0))
for k, x in enumerate((-6.5, -3.0, 3.5, 7.0)): jhouse3d('jhf', SF + Vector((x, 3.4, 0)), 2.8, 2.4, 2.3, 0, ['#D8C8A8', '#E8DCC0'][k % 2])
SF_F = plight('sfF', SF + Vector((0, -2.5, 3.0)), '#FFE8C8', 260, 2.0)
# ===================================================================== SET G: COUNTRY ROAD (x=600)
SG = Vector((600, 0, 0))
ground('sgg', SG, 140, 140, tmat('grassm', TX + 'grass.png', 0.9, 0.06, box=0.2))
backdrop('sgbg', 'country_bg.png', SG + Vector((0, -4, 0)), 26, 16, -125, 125, -0.5, 2.0)
rbox('groad', (3.0, 40, 0.02), SG + Vector((0, 10, 0.01)), hexm('roadm', '#A89878'), bev=0.0)
for p in [(-4, 3), (4.5, 6), (-5, 10), (5, 13)]: pine(SG + Vector((p[0], p[1], 0)), 4.0)
SG_F = plight('sgF', SG + Vector((0, -2.5, 3.0)), '#FFE8C8', 260, 2.0)
# ===================================================================== SET H: PEACE STAGE (x=700)
SH = Vector((700, 0, 0))
ground('shg', SH, 140, 140, tmat('shgm', TX + 'cobble.png', 0.85, 0.06, box=0.35))
backdrop('shbg', 'hiro_bg.png', SH + Vector((0, -4, 0)), 26, 16, -125, 125, -0.5, 2.0)
STAGE = SH + Vector((0, 2.0, 0)); st_ = rbox('stage', (6.0, 3.0, 0.5), STAGE + Vector((0, 0, 0.25)), WOOD, bev=0.03); add_ink(st_, 0.02)
BANNER = sign_plane('banner', 'banner.png', 4.0, 1.0, STAGE + Vector((0, 1.4, 2.6)), 0, None, 0.6)
for x in (-2.1, 2.1): cylr('bpole', 0.05, 3.2, STAGE + Vector((x, 1.45, 0.5)), DARK, seg=8)
POD = STAGE + Vector((0.0, -0.6, 0.5)); pd = rbox('podium', (0.7, 0.5, 1.05), POD + Vector((0, 0, 0.52)), hexm('podm', '#5A3A22', 0.7, 0.08), bev=0.03); add_ink(pd, 0.01)
cylr('mic', 0.01, 0.3, POD + Vector((0, -0.18, 1.05)), DARK, seg=6); ball('mich', 0.035, POD + Vector((0, -0.2, 1.37)), DARK, seg=10)
for k in range(10): ball('fl', 0.08, STAGE + Vector((-2.5 + 0.55 * k, -1.45, 0.55)), hexm('flw%d' % (k % 2), ['#FFFFFF', '#E8B030'][k % 2], 0.6, 0.3), seg=10)
SH_F = plight('shF', SH + Vector((0, -2.0, 3.0)), '#FFF4E0', 220, 2.0)
# ===================================================================== SET W: TSUTOMU'S HOME, years later (x=800)
SW = Vector((800, 0, 0))
room('sw', SW, 6.0, 5.0, 2.8, tmat('shojiw', TX + 'shoji.png', 0.8, 0.2, box=0.5), tmat('tatm', TX + 'tatami.png', 0.85, 0.08, box=0.5), hexm('swce', '#E8DCC0', 0.8, 0.15))
TABLE_W = SW + Vector((0.0, 0.6, 0)); table('tabw', TABLE_W, 1.2, 0.7, 0.35, hexm('lowtm', '#5A3A22', 0.6, 0.08))
CERTW, CERTW_CV, _ = framed('certw', 'cert.png', SW + Vector((1.3, 2.38, 1.6)), 0.6, 0.8, 0, 0.06, WOOD, emit=0.5)
plane('swwin', 1.2, 1.0, SW + Vector((-1.4, 2.39, 1.6)), emis_mat('swwinm', TX + 'hiro_bg.png', 1.0), None, (math.radians(90), 0, 0))
SW_L = plight('swL', SW + Vector((0, 0.4, 2.3)), '#FFE8C8', 220, 0.6); SW_F = plight('swF', SW + Vector((0.5, -2.0, 2.0)), '#FFE0C0', 140, 1.5)

# ===================================================================== CAST
def KCT(key, cloth, **kw): return KC(key, 'tsu', cloth, H=1.72, shoe='#2A1A10', hair='cap', expr='neutral', hairc='#1A1414', **kw)
TSU = KCT('tsu', 'tsu_c', sleeve='#8A8458', legc='#6A6440')
TSUB = KCT('tsub', 'tsu_c', sleeve='#8A8458', legc='#6A6440')
TSUO = KC('tsuo', 'tsuo', 'tsuo_c', H=1.64, girth=0.92, sleeve='#3A3A4A', legc='#2A2A34', shoe='#1A1A1A', hair='cap', hairc='#DADADA', expr='calm'); glasses(TSUO, '#2A2A2A')
BOSS = KC('boss', 'boss', 'boss_c', H=1.74, girth=1.15, belly=0.3, sleeve='#6A6A70', legc='#4A4A50', shoe='#1A1A1A', hair='cap', hairc='#1A1414', expr='neutral'); glasses(BOSS, '#1A1A1A')
COLL = KC('col', 'col', 'col_c', H=1.76, sleeve='#7A7448', legc='#5A5434', shoe='#2A1A10', hair='cap', hairc='#2A1A14', expr='happy')
ALLC = [TSU, TSUB, TSUO, BOSS, COLL]
BAND = ball('bandage', TSUB.R * 1.08, (0, TSUB.R * 0.02, TSUB.R * 0.35), BANDM, (1.0, 1.0, 0.45), TSUB.headr, seg=20); add_ink(BAND, TSUB.R * 0.04)
BAND2 = ball('bandage2', TSUB.R * 0.6, (-TSUB.R * 0.55, -TSUB.R * 0.55, -TSUB.R * 0.15), BANDM, (0.6, 0.35, 0.6), TSUB.headr, seg=14)
ARMB = cylr('armband', TSUB.R * 0.24, TSUB.R * 0.9, (0, 0, -TSUB.R * 1.25), BANDM, TSUB.arms[0][0], seg=16)
# ---------------------------------------------------------------- crowds
_crowd_head = None
def crowd_person(name, loc, cloth, hairc='#1A1414', H=1.62, yaw=180, parent=None):
    global _crowd_head
    if _crowd_head is None: _crowd_head = head_mat('crowd_head', '#F0C890', FC + 'crowd_atlas.png')
    root = empty(name, loc, parent); root.rotation_euler = (0, 0, math.radians(yaw)); R = H / 6.6
    cm = soft_mat('cl_' + cloth, '#FFFFFF', 0.7, 0.25, 0.1, tex=FC + cloth + '.png')
    tor = lathe(name + 't', [(R * 0.95, 0), (R * 1.0, R * 0.6), (R * 0.85, R * 1.3), (R * 0.4, R * 1.6), (R * 0.2, R * 1.65)], 20, cm, root)
    hd = uvsphere(name + 'h', 1.0, 24, 12, _crowd_head, root); hd.location = (0, 0, R * 2.35); hd.scale = (R * 1.02, R * 0.96, R * 0.98)
    hm = soft_mat('ch_' + hairc, hairc, 0.6, 0.3, 0.06)
    hr = uvsphere(name + 'hr', 1.0, 20, 10, hm, root); hr.location = (0, R * 0.18, R * 2.52); hr.scale = (R * 1.1, R * 1.06, R * 0.92)
    arms = []
    for sx in (-1, 1):
        sh = empty(name + 'sh', (sx * R * 0.9, 0, R * 1.3), root); a = capsule(name + 'a', R * 0.13, R * 1.0, cm, sh); arms.append(sh)
    bpy.context.view_layer.update()
    for o in (tor, hd, hr): add_ink(o, R * 0.08)
    return dict(root=root, arms=arms, R=R, legs=None)
CIVC = ['crowd_2A3A6A', 'crowd_8A8458', 'crowd_E8E0D0', 'crowd_6A4A3A', 'crowd_4A5A4A', 'crowd_C8B898']
HAIRS = ['#1A1414', '#2A1A14', '#3A2A20', '#1A1414', '#D8D8D8', '#2A1A14']
CIV = [crowd_person('cv%d' % k, PARK, CIVC[k % 6], HAIRS[(k * 5) % 6], H=random.Random(k).uniform(1.5, 1.75)) for k in range(14)]
ALLCROWD = CIV
def crowd_place(grp, pts, t=0.0, yaw_fn=None, mode='idle'):
    for k, c in enumerate(grp):
        if k < len(pts):
            p = Vector((pts[k][0], pts[k][1], pts[k][2] if len(pts[k]) > 2 else 0.0)); c['root'].location = p
            c['root'].rotation_euler = (0, math.radians(6 * math.sin(t * 20 + k)) if mode == 'scared' else 0, math.radians(yaw_fn(k, p) if yaw_fn else 0))
            for i, sh in enumerate(c['arms']):
                if mode == 'scared': sh.rotation_euler = (math.radians(-160 - 15 * math.sin(t * 14 + k + i)), math.radians((-1 if i == 0 else 1) * 30), 0)
                elif mode == 'clap': sh.rotation_euler = (math.radians(-70), math.radians((1 if i == 0 else -1) * (25 + 12 * math.sin(t * 16 + k))), 0)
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
MOVABLE = [BRIEF, SUIT, HANKO, CERT, BOMBER, BOMB, MUSH, FLASHB, WINFLASH, NAGB] + SMOKE + FIRE + SWEAT + STARS + SPARK + DEBRIS + PAPERS + list(POPS.values())
def hide_all():
    for C in ALLC: C.root.location = PARK
    for o in MOVABLE: o.location = PARK
    crowd_place(ALLCROWD, [])
