# ===================================================================== K17 JULIANE sets + cast (appended after world_base.py)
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
BRASS = cmat('brassm', '#D8A840', 0.35, 0.25, metal=0.3)
METAL = hexm('metalm', '#C8D0D8', 0.35, 0.15)
DARK = hexm('darkm', '#2A2A30', 0.5, 0.06)
REDM = hexm('redm', '#C8202A', 0.5, 0.15)
TIRE = hexm('tirem', '#1E1E22', 0.7, 0.05)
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
METAL = hexm('metalm', '#C8D0D8', 0.35, 0.15)
WOOD = tmat('woodm', TX + 'planks.png', 0.7, 0.08, box=0.5)
BOARDW = tmat('boardwm', TX + 'boardw.png', 0.75, 0.08, box=0.5)
BARK = tmat('barkm', TX + 'bark.png', 0.85, 0.06, box=0.5)
LEAF = tmat('leafm', TX + 'leaves.png', 0.7, 0.12, box=0.6)
LEAF2 = hexm('leaf2m', '#2E7A34', 0.7, 0.12)
FERN = hexm('fernm', '#4EA048', 0.7, 0.14)
WATERM = tmat('waterm', TX + 'water.png', 0.15, 0.25, box=0.12)
SEATM = tmat('seatm', TX + 'seat.png', 0.8, 0.1, box=0.8)
WHITEP = hexm('planewm', '#F4F6F8', 0.4, 0.15)
BLUEP = hexm('planebm', '#1E5AB0', 0.4, 0.15)
def KCL(C): return C.parts
# ---------------------------------------------------------------- jungle building blocks
def jtree(name, p, h=8.0, r=0.35, crown=2.6, k=1.0):
    p = Vector(p); t = cylr(name + 't', r, h, p, BARK, r2=r * 0.7, seg=14); add_ink(t, 0.03); objs = [t]
    for j in range(5):
        a = j * 1.26 + p.x; q = p + Vector((crown * 0.6 * math.cos(a), crown * 0.6 * math.sin(a), h + 0.3 * (j % 2)))
        b = ball(name + 'c', crown * 0.75 * k, q, LEAF, (1.0, 1.0, 0.6), seg=14); add_ink(b, 0.04); objs.append(b)
    b = ball(name + 'c', crown * k, p + Vector((0, 0, h + 0.8)), LEAF, (1.0, 1.0, 0.65), seg=16); add_ink(b, 0.05); objs.append(b)
    return objs
def fern(p, s=1.0, n=6):
    p = Vector(p)
    for j in range(n):
        a = j * 2 * math.pi / n + p.y; lf = ball('fern', 0.5 * s, p + Vector((0.4 * s * math.cos(a), 0.4 * s * math.sin(a), 0.12 * s)), FERN, (1.4, 0.35, 0.08), seg=10)
        lf.rotation_euler = (0, math.radians(-25), a); add_ink(lf, 0.01)
def vine(p, L=4.0):
    cylr('vine', 0.03, L, Vector(p) + Vector((0, 0, -L)), LEAF2, seg=6)
    for j in range(4): ball('vinel', 0.08, Vector(p) + Vector((0.05, 0, -L * (j + 1) / 5)), FERN, (1.4, 0.4, 1.0), seg=8)
def jungle_ring(c, r0=7.0, r1=16.0, n=18, seed=1, h=(7, 10), skip=None):
    rd = random.Random(seed); c = Vector(c)
    for k in range(n):
        a = 2 * math.pi * k / n + rd.uniform(-0.15, 0.15); rr = rd.uniform(r0, r1); p = c + Vector((rr * math.sin(a), rr * math.cos(a), 0))
        if skip and skip(p): continue
        jtree('jt', p, rd.uniform(*h), rd.uniform(0.25, 0.45), rd.uniform(2.0, 3.0))
        fern(p + Vector((rd.uniform(-1.5, 1.5), -1.0, 0)), rd.uniform(0.8, 1.4))
def seat_row(name, parent=None):
    """3-seat airliner row (blue), facing -Y, seat top z=0.45; returns root"""
    r = empty(name, PARK if parent is None else (0, 0, 0), parent)
    for k in range(3):
        x = (k - 1) * 0.52
        a = rbox(name + 's', (0.48, 0.48, 0.12), (x, 0, 0.39), SEATM, r, bev=0.04); b = rbox(name + 'b', (0.48, 0.12, 0.72), (x, 0.24, 0.78), SEATM, r, rot=(-8, 0, 0), bev=0.05)
        hr = rbox(name + 'h', (0.36, 0.1, 0.16), (x, 0.27, 1.2), hexm('seathd', '#F4F1E8', 0.8, 0.15), r, bev=0.03)
        for o in (a, b): add_ink(o, 0.012)
    for k in range(4): rbox(name + 'a', (0.05, 0.42, 0.06), ((k - 1.5) * 0.52, 0.02, 0.56), DARK, r, bev=0.01)
    rbox(name + 'leg', (1.4, 0.06, 0.06), (0, 0, 0.1), METAL, r, bev=0.0)
    for sx in (-0.6, 0.6): rbox(name + 'lg', (0.06, 0.4, 0.33), (sx, 0, 0.17), METAL, r, bev=0.0)
    return r
# ===================================================================== props
SMOKE = [ball('smk', 1.0, PARK, cmat('smkm', '#3A3440', 0.9, 0.1), seg=12) for k in range(12)]
FIRE = [ball('fire', 1.0, PARK, GLOW('firem', '#FF8A2A', 7.0), seg=12) for k in range(10)]
FLASH = [ball('flash', 1.0, PARK, GLOW('flashm', '#FFF6C0', 10.0), seg=12) for k in range(2)]
DEBRIS = [rbox('deb', (0.5, 0.3, 0.05), PARK, WHITEP if k % 3 else BLUEP, bev=0.01) for k in range(16)]
LEAVES = [ball('lf', 0.12, PARK, FERN, (1.4, 0.5, 0.08), seg=8) for k in range(30)]
SWEAT = [ball('sweat', 0.035, PARK, cmat('sweatm', '#BFE8FF', 0.1, 0.4), (0.8, 0.8, 1.3), seg=10) for k in range(6)]
DROPS = [ball('drop', 0.03, PARK, cmat('dropm', '#BFE8FF', 0.1, 0.5), (0.7, 0.7, 1.6), seg=8) for k in range(30)]
STARS = [ball('star', 0.05, PARK, GLOW('starm', '#FFE27A', 4.0), (1, 1, 1), seg=8) for k in range(6)]
SPARK = [ball('spk', 0.03, PARK, GLOW('spkm', '#FFE27A', 6.0), seg=8) for k in range(16)]
GLOWB = [ball('spirit', 0.05, PARK, GLOW('spiritm', '#BFF6FF', 6.0), seg=8) for k in range(16)]
CANDIES = [ball('candy', 0.035, PARK, hexm('candy%d' % (k % 4), ['#FF4A7A', '#FFC93A', '#2F8FE0', '#3EB04A'][k % 4], 0.3, 0.5), (1.4, 1, 1), seg=10) for k in range(6)]
BAG = empty('candybag', PARK)
b_ = ball('bagb', 0.14, (0, 0, 0.12), tmat('bagm', TX + 'candybag.png', 0.7, 0.25), (1.0, 0.6, 1.1), BAG, seg=16); add_ink(b_, 0.008)
cylr('bagt', 0.04, 0.06, (0, 0, 0.27), hexm('bagtie', '#E8A61C', 0.5, 0.3), BAG, seg=10)
FLIES = []
for k in range(7):
    f = empty('fly', PARK); ball('flyb', 0.025, (0, 0, 0), hexm('flym', '#1A1A22', 0.4, 0.05), (1.3, 1, 1), f, seg=8)
    for sx in (-1, 1): plane('flyw', 0.04, 0.025, (0, sx * 0.025, 0.02), cmat('flywm', '#E8F4FF', 0.2, 0.5), f, (0, 0, 0))
    FLIES.append(f)
WORMS = [capsule('worm', 0.012, 0.05, hexm('wormm', '#F4F0D8', 0.6, 0.3), None) for k in range(12)]
for w_ in WORMS: w_.location = PARK
GASCAN = empty('gascan', PARK)
gc_ = rbox('gcb', (0.3, 0.16, 0.36), (0, 0, 0.18), hexm('gasm', '#C8202A', 0.5, 0.15), GASCAN, bev=0.03); add_ink(gc_, 0.01)
plane('gcl', 0.26, 0.12, (0, -0.082, 0.18), tmat('gclm', TX + 'lab_gas.png', 0.7, 0.35), GASCAN, (math.radians(90), 0, 0))
cylr('gcs', 0.025, 0.14, (0.1, 0, 0.36), hexm('gasm2', '#3A3A3A', 0.5, 0.1), GASCAN, seg=10, rot=(0, 30, 0))
rbox('gch', (0.14, 0.03, 0.04), (-0.05, 0, 0.39), hexm('gasm2', '#3A3A3A'), GASCAN, bev=0.01)
GASDROPS = [ball('gdrop', 0.02, PARK, cmat('gdropm', '#E8D870', 0.1, 0.5), (0.7, 0.7, 1.5), seg=8) for k in range(14)]
BROKEN_GL = empty('brokengl', PARK)
for sx in (-1, 1):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.05, minor_radius=0.006, major_segments=24, minor_segments=6); t_ = bpy.context.object; t_.name = 'bgl'; t_.parent = BROKEN_GL
    t_.location = (sx * 0.06, 0, 0.01); t_.data.materials.append(hexm('bglm', '#2A1A10', 0.4, 0.05))
rbox('bglb', (0.04, 0.006, 0.006), (0, 0, 0.01), hexm('bglm', '#2A1A10'), BROKEN_GL, bev=0.0)
SANDAL = empty('sandal', PARK); s_ = ball('sandb', 0.06, (0, 0, 0.02), hexm('sandm', '#C8763A', 0.6, 0.15), (1.0, 1.9, 0.35), SANDAL, seg=12); add_ink(s_, 0.006)
AXES = []
for k in range(3):
    a_ = empty('axe%d' % k, PARK); cylr('axh', 0.02, 0.8, (0, 0, -0.4), WOOD, a_, seg=8); rbox('axb', (0.18, 0.03, 0.12), (0.06, 0, 0.36), METAL, a_, bev=0.01); AXES.append(a_)
PADDLES = []
for k in range(2):
    p_ = empty('pad%d' % k, PARK); cylr('padh', 0.02, 1.2, (0, 0, -0.6), WOOD, p_, seg=8); ball('padb', 0.12, (0, 0, -0.65), WOOD, (1.0, 0.25, 1.8), p_, seg=10); PADDLES.append(p_)
BINOC = empty('binoc', PARK)
for sx in (-1, 1): cylr('binc', 0.03, 0.1, (sx * 0.035, 0, 0), DARK, BINOC, seg=10, rot=(90, 0, 0))
NET = empty('net', PARK); cylr('neth', 0.012, 1.0, (0, 0, -0.5), WOOD, NET, seg=8)
bpy.ops.mesh.primitive_torus_add(major_radius=0.18, minor_radius=0.01, major_segments=24, minor_segments=6); t_ = bpy.context.object; t_.name = 'netr'; t_.parent = NET; t_.location = (0, 0, 0.62)
t_.rotation_euler = (math.radians(90), 0, 0); t_.data.materials.append(METAL)
ball('netb', 0.17, (0, 0.12, 0.62), cmat('netm', '#F4F6F8', 0.8, 0.3), (1, 1.6, 1), NET, seg=12)
BFLY = empty('bfly', PARK); _bm = GLOW('bflym', '#2F8FFF', 2.5); BWING = []
for sx in (-1, 1):
    w_ = empty('bwr', (0, 0, 0), BFLY); ball('bw', 0.07, (sx * 0.07, 0, 0), _bm, (1.0, 0.8, 0.06), w_, seg=10); BWING.append(w_)
ball('bbody', 0.015, (0, 0, 0), DARK, (1, 3, 1), BFLY, seg=8)
POPS = {n: sign_plane('pop_' + n, 'sign_' + n + '.png', w, h, PARK, emit=0.9) for n, w, h in [('1971', 1.2, 0.45), ('3km', 1.6, 0.6), ('day5', 1.0, 0.5), ('day7', 1.0, 0.5), ('day10', 1.0, 0.5), ('35', 0.8, 0.6), ('92', 1.6, 0.6)]}
# ===================================================================== SET A: CABIN (x=0) aisle along Y, seats face -Y
SA = Vector((0, 0, 0))
CW, CL, CH = 3.4, 14.0, 2.3
room('sa', SA, CW, CL, CH, tmat('cabwm', TX + 'cabinwall.png', 0.7, 0.1, box=0.0), hexm('cabfl', '#5A4A6A', 0.8, 0.06), hexm('cabce', '#F2EEE6', 0.7, 0.2))
rbox('aisle', (0.7, CL, 0.02), SA + Vector((0, 0, 0.01)), hexm('aislem', '#B0302A', 0.8, 0.1), bev=0.0)
for sx in (-1, 1):
    rbox('bin', (0.7, CL, 0.4), SA + Vector((sx * (CW / 2 - 0.36), 0, CH - 0.25)), hexm('binm', '#ECE6DA', 0.6, 0.15), bev=0.04)
    plane('garl', CL, 0.28, SA + Vector((sx * (CW / 2 - 0.72), 0, CH - 0.5)), tmat('garlm', TX + 'garland.png', 0.7, 0.4), None, (math.radians(90), 0, math.radians(90 * sx)))
ROWS_Y = [-5.0 + 0.95 * k for k in range(11)]
SEATS_A = []
WIN_M = [emis_mat('winday', TX + 'win_day.png', 1.2), emis_mat('winstorm', TX + 'win_storm.png', 1.0)]
WINS = []
for y in ROWS_Y:
    for sx in (-1, 1):
        r_ = seat_row('row'); r_.location = SA + Vector((sx * 1.05, y, 0)); SEATS_A.append(r_)
        w_ = plane('win', 0.32, 0.4, SA + Vector((sx * (CW / 2 - 0.115), y - 0.1, 1.3)), WIN_M[0], None, (math.radians(90), 0, math.radians(-90 * sx))); WINS.append(w_)
        rbox('winfr', (0.04, 0.42, 0.52), SA + Vector((sx * (CW / 2 - 0.12), y - 0.1, 1.3)), hexm('winfrm', '#C8C0B0', 0.6, 0.1), bev=0.04)
JROW_Y = ROWS_Y[5]
SEATS_A[8].location = PARK      # the row in front of Juliane is removed (clear view of her face)
JSEAT = SA + Vector((-1.57, JROW_Y, 0)); MSEAT = SA + Vector((-1.05, JROW_Y, 0))
SA_L = plight('saL', SA + Vector((0, -1.0, 2.0)), '#FFF0D8', 300, 1.2); SA_F = plight('saF', SA + Vector((0, -5.5, 1.6)), '#FFE0C0', 160, 1.0)
# ===================================================================== SET B: STORM SKY (x=100), plane flying +X
SB = Vector((100, 0, 30))
backdrop('sbbg', 'storm_bg.png', SB + Vector((0, 0, -30)), 60, 70, -180, 180, -5.0, 3.0, 0.9)
_cm = cmat('stcloud', '#4A3E66', 0.9, 0.12)
for k in range(26):
    rd = random.Random(k); p = SB + Vector((rd.uniform(-30, 30), rd.uniform(-25, 25), rd.uniform(-10, 6)))
    if (p - SB).length < 9: continue
    for j in range(4): b = ball('scl', rd.uniform(2.0, 3.6), p + Vector((j * 2.2 - 3, rd.uniform(-1, 1), rd.uniform(-0.6, 0.6))), _cm, (1, 1, 0.6), seg=14)
PLANE = empty('plane', SB); PLANE_F = empty('planef', (0, 0, 0), PLANE); PLANE_B = empty('planeb', (0, 0, 0), PLANE)
FUS = tmat('fusm', TX + 'fuselage.png', 0.4, 0.2)
f1 = cylr('fusf', 0.8, 4.6, (0.2, 0, 0), FUS, PLANE_F, seg=28, rot=(0, 90, 0)); f2 = cylr('fusb', 0.8, 3.4, (-3.2, 0, 0), FUS, PLANE_B, seg=28, r2=0.45, rot=(0, 90, 0))
n1 = ball('nose', 0.8, (4.8, 0, 0), WHITEP, (1.4, 1, 1), PLANE_F, seg=24); ball('cockpit', 0.42, (5.3, 0, 0.35), hexm('cockm', '#2A3A5A', 0.3, 0.3), (1.2, 1.3, 0.5), PLANE_F, seg=16)
fin = rbox('fin', (1.6, 0.12, 1.8), (-3.2, 0, 1.2), BLUEP, PLANE_B, rot=(0, -20, 0), bev=0.05); tp_ = rbox('tailp', (1.2, 3.6, 0.1), (-3.1, 0, 0.2), WHITEP, PLANE_B, bev=0.04)
WING_L = empty('wingl', (1.6, 0, -0.35), PLANE_F); WING_R = empty('wingr', (1.6, 0, -0.35), PLANE_F)
PROPS_ = []
for side, W_ in ((1, WING_L), (-1, WING_R)):
    w = rbox('wing', (1.7, 6.2, 0.16), (0, side * 3.4, 0), WHITEP, W_, rot=(side * -4, 0, 0), bev=0.05); add_ink(w, 0.03)
    for y_ in (1.9, 4.0):
        e = cylr('eng', 0.32, 1.5, (0.9, side * y_, -0.1), WHITEP, W_, seg=16, r2=0.24, rot=(0, 90, 0)); add_ink(e, 0.02)
        pr = empty('prop', (1.68, side * y_, -0.1), W_); PROPS_.append(pr)
        for a in range(4): rbox('blade', (0.03, 0.12, 0.7), (0, 0, 0.35), DARK, pr, rot=(a * 90, 0, 0), bev=0.0)
        bpy.context.view_layer.update()
        for bl in pr.children: bl.location = (0, 0.35 * math.sin(math.radians(a * 90)), 0.35 * math.cos(math.radians(a * 90))) if False else bl.location
for o_ in (f1, f2, n1, fin, tp_): add_ink(o_, 0.03)
def blade_fix():
    for pr in PROPS_:
        for a, bl in enumerate(pr.children):
            ang = math.radians(a * 90); bl.location = (0, -0.35 * math.sin(ang), 0.35 * math.cos(ang)); bl.rotation_euler = (ang, 0, 0)
blade_fix()
BOLT = empty('bolt', PARK); _bolt_m = GLOW('boltm', '#FFFBE0', 14.0)
_pp = [Vector((0, 0, 0))]; _rd = random.Random(5)
for k in range(9): _pp.append(_pp[-1] + Vector((_rd.uniform(-0.8, 0.8), _rd.uniform(-0.3, 0.3), 1.6)))
for a_, b_ in zip(_pp[:-1], _pp[1:]):
    d_ = b_ - a_; c_ = cylr('boltseg', 0.07, d_.length, (0, 0, 0), _bolt_m, BOLT, seg=8); c_.location = a_; c_.rotation_euler = d_.to_track_quat('Z', 'Y').to_euler()
SB_FLASH = plight('sbFl', SB + Vector((0, -6, 8)), '#E8E0FF', 0, 3.0)
# ===================================================================== SET B2: FALL SKY (x=150): seat row falls, clouds stream up, jungle far below
SF2 = Vector((150, 0, 60))
backdrop('sf2bg', 'sky_bg.png', SF2 + Vector((0, 0, -80)), 70, 140, -180, 180, 0.0, 3.0, 1.0)
plane('aerial', 600, 600, SF2 + Vector((0, 0, -70)), emis_mat('aerialm', TX + 'aerial.png', 0.9))
bpy.data.objects['aerial'].data.uv_layers[0].data.foreach_set('uv', [c * 6 for c in (0, 0, 1, 0, 1, 1, 0, 1)])
_cw = cmat('wcloud', '#FFFFFF', 0.9, 0.45)
FCLOUDS = []
for k in range(14):
    e = empty('fcl', PARK)
    for j in range(4): ball('fclb', 1.0 + 0.3 * (j % 2), (j * 1.1 - 1.6, 0, 0.25 * (j % 2)), _cw, (1, 1, 0.6), e, seg=12)
    FCLOUDS.append(e)
SEATROW = seat_row('jrow')
# ===================================================================== SET C: JUNGLE (x=200): canopy above, crash site on the floor
SC_ = Vector((200, 0, 0))
ground('scg', SC_, 120, 120, tmat('jflm', TX + 'jfloor.png', 0.9, 0.06, box=0.15))
backdrop('scbg', 'jungle_bg.png', SC_ + Vector((0, 0, 0)), 26, 22, -180, 180, -1.0, 3.0, 0.9)
jungle_ring(SC_, 6.5, 14.0, 22, 3, (8, 11))
for p in [(-2.6, 2.4), (2.8, 3.0), (-3.4, -2.6), (3.6, -1.8)]: jtree('jtc', SC_ + Vector((p[0], p[1], 0)), 9.0, 0.32, 2.4)
for k in range(14): rd = random.Random(40 + k); fern(SC_ + Vector((rd.uniform(-5, 5), rd.uniform(-4, 5), 0)), rd.uniform(0.6, 1.2))
for k in range(8): rd = random.Random(60 + k); vine(SC_ + Vector((rd.uniform(-4, 4), rd.uniform(-3, 4), 9.0)), rd.uniform(3, 6))
CRASH = SC_ + Vector((0.4, 0.6, 0))
for k in range(5): b = ball('branch', 0.06, CRASH + Vector((-1.4 + 0.7 * k, -0.9 + 0.3 * (k % 2), 0.05)), BARK, (14, 1, 1), seg=8); b.rotation_euler = (0, 0, 0.6 * k)
# ===================================================================== SET D: RESEARCH STATION HUT, flashback (x=300)
SD = Vector((300, 0, 0))
room('sd', SD, 6.0, 5.0, 3.0, BOARDW, WOOD, BOARDW)
framed('mapb', 'mapboard.png', SD + Vector((0.6, 2.38, 1.6)), 1.8, 1.35, 0, 0.08, WOOD, emit=0.4)
sign_plane('stsign', 'sign_station.png', 2.0, 0.5, SD + Vector((-1.6, 2.38, 2.45)), emit=0.5)
rbox('sdtab', (1.6, 0.8, 0.06), SD + Vector((-1.6, 1.6, 0.76)), WOOD, bev=0.02)
for sx in (-1, 1): rbox('sdtl', (0.06, 0.7, 0.73), SD + Vector((-1.6 + sx * 0.75, 1.6, 0.365)), WOOD, bev=0.0)
for k in range(4): cylr('jar', 0.08, 0.22, SD + Vector((-2.2 + 0.35 * k, 1.7, 0.79)), cmat('jarm', '#BFE8D0', 0.1, 0.35), seg=14)
plane('sdwin', 1.2, 0.9, SD + Vector((-2.98, 0.0, 1.6)), emis_mat('sdwinm', TX + 'win_day.png', 1.2), None, (math.radians(90), 0, math.radians(-90)))
MAPB_P = SD + Vector((0.6, 2.3, 1.6))
SD_L = plight('sdL', SD + Vector((0, 0.5, 2.6)), '#FFD8A0', 320, 0.6); SD_F = plight('sdF', SD + Vector((0.4, -2.0, 1.8)), '#FFE8C8', 180, 1.0)
# ===================================================================== SET E: JUNGLE STREAM (x=400), stream along X at y=0
SE = Vector((400, 0, 0))
ground('seg1', SE + Vector((0, 4.5, 0)), 120, 7, tmat('bankm', TX + 'bank.png', 0.9, 0.06, box=0.2))
ground('seg2', SE + Vector((0, -4.5, 0)), 120, 7, tmat('bankm', TX + 'bank.png'))
rbox('sebed', (120, 2.2, 0.2), SE + Vector((0, 0, -0.5)), hexm('bedm', '#5A4A30', 0.9, 0.05), bev=0.0)
plane('sewater', 120, 2.2, SE + Vector((0, 0, -0.18)), WATERM)
backdrop('sebg', 'jungle_bg.png', SE + Vector((0, 0, 0)), 30, 22, -180, 180, -1.0, 3.0, 0.9)
for k in range(-6, 7):
    for side in (-1, 1):
        rd = random.Random(k * 7 + side); jtree('jts', SE + Vector((k * 4.0 + rd.uniform(-1, 1), side * rd.uniform(3.5, 7.0), 0)), rd.uniform(7, 10), 0.32, rd.uniform(2.0, 2.8))
        fern(SE + Vector((k * 4.0 + 1.5, side * 1.7, 0)), rd.uniform(0.7, 1.1))
SNAKE_P = SE + Vector((-3.0, 1.9, 1.9)); SPIDER_P = SE + Vector((0.6, -2.0, 1.6)); CAIMAN_P = SE + Vector((4.0, 1.9, 0.05))
b = ball('snbranch', 0.07, SNAKE_P + Vector((0, 0.3, -0.1)), BARK, (24, 1, 1), seg=8)
SNAKE = []
_snm = [hexm('snk1', '#3EA040', 0.5, 0.15), hexm('snk2', '#E8C23A', 0.5, 0.15)]
for k in range(16): o = ball('snk', 0.07, PARK, _snm[(k // 2) % 2], seg=10); SNAKE.append(o)
SNHEAD = ball('snh', 0.1, PARK, _snm[0], (1.3, 1.0, 0.7), seg=12); add_ink(SNHEAD, 0.008)
for sx in (-1, 1): ball('sne', 0.025, (sx * 0.05, -0.06, 0.05), hexm('snem', '#FFFFFF', 0.4, 0.6), parent=SNHEAD, seg=8); ball('snp', 0.012, (sx * 0.05, -0.08, 0.055), DARK, parent=SNHEAD, seg=6)
web = plane('web', 1.2, 1.2, SPIDER_P + Vector((0, 0.05, 0)), cmat('webm', '#F4F6F8', 0.5, 0.4), None, (math.radians(90), 0, 0)); web.scale = (1, 1, 1)
SPIDER = empty('spider', SPIDER_P); ball('spb', 0.12, (0, 0, 0), hexm('spm', '#2A1A2A', 0.5, 0.08), (1, 0.8, 1.2), SPIDER, seg=14); ball('sph', 0.07, (0, -0.02, 0.14), hexm('spm', '#2A1A2A'), parent=SPIDER, seg=12)
SPLEGS = []
for k in range(8):
    sx = -1 if k < 4 else 1; lg = empty('spl', (sx * 0.08, 0, 0.02 * (k % 4) - 0.02), SPIDER); cylr('splc', 0.012, 0.28, (0, 0, 0), hexm('spm', '#2A1A2A'), lg, seg=6, rot=(0, sx * 70, 0)); SPLEGS.append((lg, sx, k % 4))
for sx in (-1, 1): ball('spe', 0.02, (sx * 0.03, -0.07, 0.17), hexm('spem', '#FF3A3A', 0.3, 1.0), parent=SPIDER, seg=6)
CAIMAN = empty('caiman', CAIMAN_P); _ca = hexm('caim', '#5E7A3A', 0.6, 0.12); _cb = hexm('caib', '#C8C08A', 0.6, 0.14)
for k in range(6): b = ball('caib', 0.32 - 0.03 * abs(k - 2), (-0.5 * k + 0.6, 0, 0.18), _ca, (1.2, 1.0, 0.6), CAIMAN, seg=14); add_ink(b, 0.015)
CAIJAW = empty('caijaw', (0.9, 0, 0.16), CAIMAN)
sn = rbox('caisn', (0.9, 0.36, 0.12), (0.45, 0, 0.04), _ca, CAIJAW, bev=0.05); add_ink(sn, 0.012)
CAILIDS = []
for sx in (-1, 1):
    ball('caie', 0.06, (0.95, sx * 0.14, 0.32), _ca, (1, 1, 0.8), CAIMAN, seg=10); CAILIDS.append(ball('cail', 0.055, (0.97, sx * 0.14, 0.34), _cb, (1, 1, 0.5), CAIMAN, seg=10))
    for k in range(4): ball('cail2', 0.09, (-0.4 - 0.4 * k, sx * 0.25, 0.04), _ca, (1.6, 0.6, 0.5), CAIMAN, seg=8)
# ===================================================================== SET F: RIVER HUT + BOAT (x=500), river at y>2.5
SFH = Vector((500, 0, 0))
ground('sfg', SFH + Vector((0, -3, 0)), 120, 12, tmat('bankm', TX + 'bank.png'))
plane('sfwater', 120, 40, SFH + Vector((0, 22, -0.15)), WATERM)
backdrop('sfbg', 'jungle_bg.png', SFH + Vector((0, -2, 0)), 32, 22, -180, 180, -1.0, 3.0, 0.9)
HUT = SFH + Vector((-0.5, 0.6, 0))
rbox('hutfl', (3.0, 2.6, 0.15), HUT + Vector((0, 0, 0.3)), WOOD, bev=0.01)
for sx in (-1, 1):
    for sy in (-1, 1): cylr('hutp', 0.08, 2.4, HUT + Vector((sx * 1.4, sy * 1.2, 0)), BARK, seg=10)
for sx in (-1, 1): rbox('hutw', (0.08, 2.6, 1.4), HUT + Vector((sx * 1.45, 0, 1.05)), BOARDW, bev=0.0)
rbox('hutbw', (3.0, 0.08, 1.4), HUT + Vector((0, 1.25, 1.05)), BOARDW, bev=0.0)
rf = wedge('hutroof', 3.6, 3.2, 1.2, HUT + Vector((0, 0, 2.4)), hexm('thatch', '#C8A04A', 0.9, 0.12)); add_ink(rf, 0.03)
GAS_P = HUT + Vector((0.8, 0.6, 0.38))
BOAT = empty('boat', SFH + Vector((3.6, 2.9, -0.05)))
for k in range(5): b = ball('boath', 0.42, (-1.2 + 0.6 * k, 0, 0.18), WOOD, (1.0, 1.0, 0.45), BOAT, seg=14); add_ink(b, 0.015)
rbox('boatin', (2.6, 0.6, 0.06), (0, 0, 0.32), hexm('boatin', '#5A3A22', 0.8, 0.05), BOAT, bev=0.0)
for k in range(-4, 5):
    rd = random.Random(300 + k); jtree('jtf', SFH + Vector((k * 4.2 + rd.uniform(-1, 1), -rd.uniform(5.5, 9), 0)), rd.uniform(7, 10), 0.3, rd.uniform(2.0, 2.8))
    fern(SFH + Vector((k * 4.2 + 1.2, -3.5, 0)), 1.0)
# ===================================================================== SET G: DOWN THE RIVER (x=600), canoe moves +X
SG = Vector((600, 0, 0))
plane('sgwater', 300, 30, SG + Vector((60, 0, -0.1)), WATERM)
for side in (-1, 1):
    ground('sgbank', SG + Vector((60, side * 13, 0.2)), 300, 8, tmat('bankm', TX + 'bank.png'))
    for k in range(-4, 40):
        rd = random.Random(500 + k * 3 + side); jtree('jtg', SG + Vector((k * 4.0 + rd.uniform(-1, 1), side * rd.uniform(10, 15), 0.2)), rd.uniform(7, 10), 0.3, rd.uniform(2.2, 3.0))
backdrop('sgbg', 'jungle_dusk.png', SG + Vector((0, 0, 0)), 40, 26, -180, 180, -1.0, 3.0, 0.9)
CANOE = empty('canoe', PARK)
for k in range(7): b = ball('canh', 0.36, (-1.8 + 0.6 * k, 0, 0.15), hexm('canm', '#8A4A22', 0.7, 0.1), (1.0, 1.0, 0.45), CANOE, seg=14); add_ink(b, 0.015)
rbox('canin', (3.6, 0.5, 0.05), (0, 0, 0.27), hexm('canin', '#4A2A14', 0.8, 0.05), CANOE, bev=0.0)
# ===================================================================== SET H: HOSPITAL (x=700)
SH = Vector((700, 0, 0))
room('sh', SH, 6.0, 5.0, 3.0, tmat('shw', TX + 'tile_white.png', 0.5, 0.08, box=0.6), tmat('shfl', TX + 'tile_white.png', 0.4, 0.06, box=0.8), hexm('shce', '#F4F6F8', 0.7, 0.2))
sign_plane('hsign', 'sign_hosp.png', 1.6, 0.4, SH + Vector((-1.6, 2.38, 2.4)), emit=0.6)
BED = SH + Vector((0.0, 0.9, 0))
rbox('bedf', (1.0, 2.1, 0.5), BED + Vector((0, 0, 0.35)), METAL, bev=0.03); rbox('bedm', (0.95, 2.0, 0.16), BED + Vector((0, 0, 0.66)), hexm('bedsh', '#F4F6F8', 0.8, 0.25), bev=0.06)
rbox('bedhb', (1.0, 0.08, 0.9), BED + Vector((0, 1.05, 0.75)), METAL, bev=0.02); ball('pillow', 0.25, BED + Vector((0, 0.75, 0.82)), hexm('pilm', '#FFFFFF', 0.8, 0.3), (1.4, 0.8, 0.4))
BLANKET = rbox('blanket', (1.0, 1.3, 0.1), BED + Vector((0, -0.3, 0.8)), hexm('blankm', '#8AC8F0', 0.8, 0.2), bev=0.05); add_ink(BLANKET, 0.01)
plane('shwin', 1.2, 0.9, SH + Vector((2.98, 0.5, 1.6)), emis_mat('shwinm', TX + 'win_day.png', 1.2), None, (math.radians(90), 0, math.radians(90)))
SH_L = plight('shL', SH + Vector((0, 0.0, 2.7)), '#F4F8FF', 320, 0.8); SH_F = plight('shF', SH + Vector((0.4, -2.0, 1.8)), '#FFF0E0', 160, 1.0)

# ===================================================================== CAST
def long_hair(C, col, L=1.4, bun=False):
    R = C.R; hm = soft_mat(C.key + '_lh', col, 0.55, 0.3, 0.08); parts = []
    if bun: parts.append(ball(C.key + '_bun', R * 0.45, (0, R * 0.7, R * 0.55), hm, (1, 1, 1), C.headr, seg=16))
    else:
        parts.append(ball(C.key + '_back', R * 1.05, (0, R * 0.38, -R * 0.35 * L), hm, (1.0, 0.62, 0.55 + 0.45 * L), C.headr, seg=20))
        for sx in (-1, 1): parts.append(ball(C.key + '_lock', R * 0.32, (sx * R * 0.88, -R * 0.05, -R * 0.55 * L), hm, (0.7, 0.8, 1.0 + 0.6 * L), C.headr, seg=12))
    bpy.context.view_layer.update()
    for o in parts: add_ink(o, R * 0.05)
    C.parts += parts; return parts
def safari(C, col='#C8B080'):
    R = C.R; hm = soft_mat(C.key + '_saf', col, 0.7, 0.2, 0.12); parts = []
    parts.append(ball(C.key + '_safd', R * 1.08, (0, R * 0.05, R * 0.5), hm, (1.0, 1.0, 0.62), C.headr))
    parts.append(cylr(C.key + '_safb', R * 1.7, R * 0.05, (0, R * 0.05, R * 0.42), hm, C.headr, r2=R * 1.55))
    parts.append(cylr(C.key + '_safs', R * 1.1, R * 0.12, (0, R * 0.05, R * 0.5), soft_mat('safband', '#5A3A1E', 0.6, 0.2, 0.05), C.headr))
    bpy.context.view_layer.update()
    for o in parts: add_ink(o, R * 0.05)
    C.parts += parts; return parts
def feet(C): return [o for o in C.parts if o.name.startswith(C.key + '_foot')]
JUL = KC('jul', 'jul', 'jul_c', H=1.62, skin='#F2C08A', sleeve='skin', legc=None, shoe='#C8763A', skirt=0.25, hair='cap', hairc='#C89A4A', head_k=1.05, expr='happy')
long_hair(JUL, '#C89A4A', 1.4)
_n0 = len(JUL.parts); glasses(JUL, '#5A3A1E'); JUL_GL = JUL.parts[_n0:]
JUL_SKIN = bpy.data.materials.get('jul_skin'); JUL_SHOE = bpy.data.materials.get('jul_shoe'); JUL_FOOT = feet(JUL)
CUT = rbox('jcut', (0.035, 0.02, 0.15), (0, -0.05, -0.16), hexm('cutm', '#B01818', 0.6, 0.4), JUL.arms[0][1], bev=0.008)
JUL2 = KC('jul2', 'jul', 'jul2_c', H=1.66, skin='#F2C08A', sleeve='#B8A070', legc='#8A7448', shoe='#5A3A1E', hair='cap', hairc='#B88A3A', head_k=1.05, expr='happy')
long_hair(JUL2, '#B88A3A', 0.9); safari(JUL2)
KID = KC('kid', 'kid', 'kid_c', H=1.12, skin='#F2C08A', sleeve='skin', skirt=0.2, hair='cap', hairc='#E0B860', head_k=1.18, expr='happy'); long_hair(KID, '#E0B860', 0.9)
MOM = KC('mom', 'mom', 'mom_c', H=1.66, skin='#F0BE88', sleeve='skin', skirt=0.25, shoe='#2A1A10', hair='cap', hairc='#5A3A22', expr='happy'); long_hair(MOM, '#5A3A22', 0.0, bun=True)
DAD = KC('dad', 'dad', 'dad_c', H=1.82, skin='#F0BE88', sleeve='#C8B488', legc='#8A7448', shoe='#3A2410', hair='cap', hairc='#7A5230', expr='happy'); glasses(DAD)
WC1 = KC('wc1', 'wc1', 'wc1_c', H=1.66, skin='#C8885A', sleeve='#C8343A', legc='#4A4A5A', shoe='#2A1A10', hair='cap', hairc='#1A1414', expr='happy'); hat(WC1, 'bowler', '#3A2A1E')
WC2 = KC('wc2', 'wc2', 'wc2_c', H=1.72, skin='#B87A4A', sleeve='#3E7AB0', legc='#5A4A3A', shoe='#2A1A10', hair='cap', hairc='#1A1414', girth=1.1, expr='happy'); safari(WC2, '#D8C898')
WC3 = KC('wc3', 'wc3', 'wc3_c', H=1.6, skin='#C8885A', sleeve='skin', legc='#3A4A6A', shoe='#2A1A10', hair='cap', hairc='#1A1414', expr='happy')
ALLC = [JUL, JUL2, KID, MOM, DAD, WC1, WC2, WC3]
# ---------------------------------------------------------------- seated passengers (cabin)
_crowd_head = None
def crowd_person(name, loc, cloth, hairc='#2A1A14', H=1.65, yaw=180, parent=None):
    global _crowd_head
    if _crowd_head is None: _crowd_head = head_mat('crowd_head', '#F0BE78', FC + 'crowd_atlas.png')
    root = empty(name, loc, parent); root.rotation_euler = (0, 0, math.radians(yaw)); R = H / 6.6
    cm = soft_mat('cl_' + cloth, '#FFFFFF', 0.7, 0.25, 0.1, tex=FC + cloth + '.png')
    tor = lathe(name + 't', [(R * 0.95, 0), (R * 1.0, R * 0.6), (R * 0.85, R * 1.3), (R * 0.4, R * 1.6), (R * 0.2, R * 1.65)], 20, cm, root)
    hd = uvsphere(name + 'h', 1.0, 24, 12, _crowd_head, root); hd.location = (0, 0, R * 2.35); hd.scale = (R * 1.02, R * 0.96, R * 0.98)
    hm = soft_mat('ch_' + hairc, hairc, 0.6, 0.3, 0.06)
    hr = uvsphere(name + 'hr', 1.0, 20, 10, hm, root); hr.location = (0, R * 0.18, R * 2.52); hr.scale = (R * 1.1, R * 1.06, R * 0.92)
    arms = []
    for sx in (-1, 1):
        sh = empty(name + 'sh', (sx * R * 0.9, 0, R * 1.3), root); a = capsule(name + 'a', R * 0.13, R * 1.0, soft_mat('crowd_skin', '#F0BE78', 0.5, 0.35, 0.12), sh); arms.append(sh)
    bpy.context.view_layer.update()
    for o in (tor, hd, hr): add_ink(o, R * 0.08)
    return dict(root=root, arms=arms, R=R, legs=None)
CCOLS = ['crowd_C8343A', 'crowd_2F6FC0', 'crowd_3E9A4A', 'crowd_E0B030', 'crowd_8A5AA8', 'crowd_F4E8C8']
HAIRS = ['#2A1A14', '#5A3A22', '#C89A4A', '#1A1414', '#8A5A3A', '#D8D8D8']
CROWD = [crowd_person('cr%d' % k, PARK, CCOLS[k % 6], HAIRS[(k * 5) % 6], H=random.Random(k).uniform(1.6, 1.8)) for k in range(18)]
def crowd_place(pts, t=0.0, yaw_fn=None, cheer=0.0, scared=0.0):
    for k, c in enumerate(CROWD):
        if k < len(pts):
            p = Vector((pts[k][0], pts[k][1], pts[k][2] if len(pts[k]) > 2 else 0.0)); c['root'].location = p
            c['root'].rotation_euler = (0, math.radians(scared * 6 * math.sin(t * 20 + k)), math.radians(yaw_fn(k, p) if yaw_fn else 0))
            for i, sh in enumerate(c['arms']):
                if scared > 0: sh.rotation_euler = (math.radians(-160 - 15 * math.sin(t * 14 + k + i)), math.radians((-1 if i == 0 else 1) * 30), 0)
                else: sh.rotation_euler = (math.radians(-30), math.radians((-1 if i == 0 else 1) * 10), 0)
        else: c['root'].location = PARK
PASS_PTS = [SA + Vector((sx * 1.05 + dx * 0.52, y, 0.42)) for y in ROWS_Y for sx in (-1, 1) for dx in (-1, 0, 1) if not (abs(y - JROW_Y) < 0.1 and sx < 0) and not (abs(y - ROWS_Y[4]) < 0.1 and sx < 0) and (int(y * 7 + dx * 3 + sx) % 3 != 0)]
PASS_PTS = PASS_PTS[:18]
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
MOVABLE = [BAG, GASCAN, BROKEN_GL, SANDAL, BINOC, NET, BFLY, BOLT, SEATROW, CANOE, SNHEAD] + AXES + PADDLES + SMOKE + FIRE + FLASH + DEBRIS + LEAVES + SWEAT + DROPS + STARS + SPARK + GLOWB + CANDIES + FLIES + WORMS + GASDROPS + SNAKE + list(POPS.values()) + FCLOUDS
def hide_all():
    for C in ALLC: C.root.location = PARK
    for o in MOVABLE: o.location = PARK
    crowd_place([])
