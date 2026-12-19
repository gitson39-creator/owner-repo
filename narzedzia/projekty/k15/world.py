# ===================================================================== K15 LOTITO sets + cast (appended after world_base.py)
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
# ===================================================================== K15 shared props
def uvstrip(o, u0, u1):
    """remap a plane's UVs to the horizontal slice u0..u1 of its texture"""
    me = o.data; uvl = me.uv_layers.active.data
    for poly in me.polygons:
        for li in poly.loop_indices:
            v = me.vertices[me.loops[li].vertex_index].co; uvl[li].uv = (u0 if v.x < 0 else u1, 0.0 if v.y < 0 else 1.0)
BRASS = cmat('brassm', '#D8A840', 0.35, 0.25, metal=0.3)
METAL = hexm('metalm', '#C8D0D8', 0.35, 0.15)
LIVM = tmat('livm', TX + 'livery.png', 0.45, 0.12)
DARK = hexm('darkm', '#2A2A30', 0.5, 0.06)
REDM = hexm('redm', '#C8202A', 0.5, 0.15)
def table(name, c, w, d, top, cloth=True, col='#8A5228'):
    c = Vector(c); wm = hexm('tw_' + col, col, 0.6, 0.08)
    rbox(name + 't', (w, d, 0.06), c + Vector((0, 0, top - 0.03)), wm, bev=0.02)
    for sx in (-1, 1):
        for sy in (-1, 1): rbox(name + 'l', (0.06, 0.06, top - 0.06), c + Vector((sx * (w / 2 - 0.08), sy * (d / 2 - 0.08), (top - 0.06) / 2)), wm, bev=0.0)
    if cloth:
        cm = tmat('tclothm', TX + 'tablecloth.png', 0.8, 0.15, rep=(2, 2))
        rbox(name + 'c', (w + 0.12, d + 0.12, 0.02), c + Vector((0, 0, top + 0.01)), cm, bev=0.0)
        for sy in (-1, 1): rbox(name + 'cf', (w + 0.12, 0.02, 0.24), c + Vector((0, sy * (d / 2 + 0.06), top - 0.11)), cm, bev=0.0)
def chair(name, c, yaw=0, seat=0.32, col='#8A5228'):
    r = empty(name, c); r.rotation_euler = (0, 0, math.radians(yaw)); m = hexm('ch_' + col, col, 0.6, 0.08)
    rbox(name + 's', (0.5, 0.5, 0.06), (0, 0, seat), m, r, bev=0.02); rbox(name + 'b', (0.5, 0.06, 0.6), (0, 0.24, seat + 0.3), m, r, bev=0.02)
    for sx in (-1, 1):
        for sy in (-1, 1): rbox(name + 'l', (0.05, 0.05, seat), (sx * 0.2, sy * 0.2, seat / 2), m, r, bev=0.0)
    return r
def plate(name, r=0.16, parent=None):
    o = cylr(name, r, 0.025, PARK if parent is None else (0, 0, 0), WHITE, parent, r2=r * 1.1, seg=24); add_ink(o, 0.004); return o
def fork_knife(name):
    e = empty(name, PARK)
    rbox(name + 'f', (0.025, 0.2, 0.008), (-0.22, 0, 0.004), METAL, e, bev=0.0); rbox(name + 'k', (0.025, 0.22, 0.008), (0.22, 0, 0.004), METAL, e, bev=0.0)
    return e
# metal chunks (airplane pieces) + bits for chewing FX
PIECES = [rbox('piece', (0.12, 0.1, 0.03), PARK, LIVM if k % 2 else METAL, rot=(0, 0, 0), bev=0.008) for k in range(24)]
CRUMB = [rbox('crumb', (0.025, 0.02, 0.01), PARK, METAL if k % 3 else LIVM, bev=0.0) for k in range(14)]
SPARK = [ball('spk', 0.03, PARK, GLOW('spkm', '#FFE27A', 6.0), seg=8) for k in range(16)]
SWEAT = [ball('sweat', 0.035, PARK, cmat('sweatm', '#BFE8FF', 0.1, 0.4), (0.8, 0.8, 1.3), seg=10) for k in range(6)]
STARS = [ball('star', 0.05, PARK, GLOW('starm', '#FFE27A', 4.0), (1, 1, 1), seg=8) for k in range(6)]
GROWL = [rbox('growl', (0.18, 0.02, 0.03), PARK, hexm('growlm', '#2A1A10', 0.6, 0.0), bev=0.0) for k in range(6)]
CONF = [rbox('conf', (0.06, 0.06, 0.005), PARK, hexm('conf%d' % (k % 5), ['#FF4A7A', '#FFC93A', '#2F8FE0', '#3EB04A', '#FFFFFF'][k % 5], 0.6, 0.5), bev=0.01) for k in range(40)]
COINS = [cylr('coin', 0.05, 0.012, PARK, GOLD, seg=14) for k in range(18)]
HANDLE = rbox('handlep', (0.3, 0.05, 0.05), PARK, GOLD, bev=0.01)
QMARK = [sign_plane('qm%d' % k, 'qmark.png', 0.4, 0.5, PARK, emit=0.7) for k in range(3)]

# ===================================================================== SET A: HANGAR + THE AIRPLANE (x=0)
SA = Vector((0, 0, 0))
room('sa', SA, 18.0, 14.0, 7.0, wall_m('hangarm', 'hangar.png', 0.35, 0.06), tmat('safl', TX + 'concrete.png', 0.7, 0.05, box=0.25), hexm('sace', '#5A6A78', 0.9, 0.06))
sign_plane('hsign', 'sign_hangar.png', 3.2, 0.8, SA + Vector((-5.0, 6.88, 5.4)), emit=0.6)
for x in (-6, -2, 2, 6): rbox('beam', (0.3, 14, 0.4), SA + Vector((x, 0, 6.8)), hexm('beamm', '#3A4A58', 0.6, 0.05), bev=0.0)
for x in (-4, 0, 4):
    cylr('hlamp', 0.5, 0.3, SA + Vector((x, 1.5, 6.1)), hexm('hlampm', '#2A3440', 0.5, 0.05), r2=0.15)
    ball('hbulb', 0.25, SA + Vector((x, 1.5, 6.05)), GLOW('hbm', '#FFF2D0', 5.0), (1, 1, 0.5))
AP = empty('airplane', SA + Vector((0.6, 3.0, 0)))            # nose toward -X, side profile to the camera (-Y)
P_BODY = empty('p_body', (0, 0, 0), AP); P_WINGS = empty('p_wings', (0, 0, 0), AP); P_WHEELS = empty('p_wheels', (0, 0, 0), AP); P_TAIL = empty('p_tail', (0, 0, 0), AP)
FUS = lathe('fus', [(0.06, 0), (0.42, 0.12), (0.6, 0.5), (0.72, 1.2), (0.75, 2.4), (0.62, 3.8), (0.38, 5.6), (0.18, 7.0)], 32, LIVM, P_BODY)
FUS.location = (-3.6, 0, 1.3); FUS.rotation_euler = (0, math.radians(90), 0)
CABIN = rbox('cabin', (1.6, 1.56, 0.5), (-1.5, 0, 1.8), cmat('winm', '#5A9AD0', 0.15, 0.35), P_BODY, bev=0.1)
rbox('cabtop', (1.7, 1.25, 0.1), (-1.5, 0, 2.3), LIVM, P_BODY, bev=0.03)
cylr('spinner', 0.2, 0.32, (-3.62, 0, 1.3), REDM, P_BODY, r2=0.02, rot=(0, -90, 0))
PROP = empty('prop', (-3.78, 0, 1.3), P_BODY)
for s in (-1, 1): rbox('blade', (0.05, 0.16, 0.85), (0, 0, s * 0.45), DARK, PROP, bev=0.02)
WING = rbox('wing', (1.4, 7.6, 0.14), (-1.4, 0, 2.42), LIVM, P_WINGS, bev=0.05)
for s in (-1, 1):
    rbox('wtip', (1.42, 0.1, 0.16), (-1.4, s * 3.8, 2.42), REDM, P_WINGS, bev=0.02)
    st = cylr('strut', 0.04, 2.31, (-1.2, s * 0.6, 0.9), METAL, P_WINGS, rot=(s * -51, 0, 0))
rbox('fin', (1.2, 0.1, 1.3), (3.0, 0, 2.0), REDM, P_TAIL, rot=(0, -12, 0), bev=0.04)
rbox('stab', (0.9, 3.0, 0.08), (3.1, 0, 1.5), LIVM, P_TAIL, bev=0.03)
TIRE = hexm('tirem', '#1E1E22', 0.7, 0.05)
for (x, y, r) in [(-1.0, -1.0, 0.32), (-1.0, 1.0, 0.32), (-3.0, 0, 0.26)]:
    cylr('wheel', r, 0.18, (x, y - 0.09, r), TIRE, P_WHEELS, rot=(-90, 0, 0)); cylr('hub', r * 0.4, 0.2, (x, y - 0.1, r), METAL, P_WHEELS, rot=(-90, 0, 0))
    cylr('gear', 0.04, 0.77 if y else 0.6, (x, y, r), METAL, P_WHEELS, rot=(y * 51, 0, 0))
for o_ in AP.children_recursive:
    if o_.type == 'MESH' and o_.name[:5] not in ('cabin',): add_ink(o_, 0.02)
SEATS = empty('seats', PARK)
for sx in (-0.35, 0.35):
    rbox('seat', (0.55, 0.55, 0.14), (sx, 0, 0.42), hexm('seatm', '#7A3A2A', 0.7, 0.1), SEATS, bev=0.05)
    rbox('seatb', (0.55, 0.14, 0.7), (sx, 0.24, 0.8), hexm('seatm', '#7A3A2A'), SEATS, bev=0.05)
    for k in (-0.2, 0.2): cylr('seatl', 0.03, 0.36, (sx + k, 0, 0), METAL, SEATS)
TABLE_A = SA + Vector((-0.6, -2.6, 0))
table('ta', TABLE_A, 1.5, 0.9, 0.62); chair('cha', TABLE_A + Vector((0, 0.75, 0)), 0)
PLATE_A = plate('platea', 0.2); FK_A = fork_knife('fka')
PLATE_A.location = TABLE_A + Vector((0, -0.05, 0.64)); FK_A.location = TABLE_A + Vector((0, -0.05, 0.635))
cylr('wglass', 0.04, 0.16, TABLE_A + Vector((0.5, 0.1, 0.64)), GLASS, seg=12)
ball('candle', 0.03, TABLE_A + Vector((-0.55, 0.15, 0.84)), FLM, (0.7, 0.7, 1.4)); cylr('candst', 0.03, 0.2, TABLE_A + Vector((-0.55, 0.15, 0.64)), WHITE, seg=10)
CAL = plane('cal', 1.6, 2.0, SA + Vector((-5.2, 6.88, 3.2)), tmat('calm', TX + 'cal_1978.png', 0.9, 0.4), None, (math.radians(90), 0, 0)); CAL_M = CAL.data.materials[0]
CALPAGES = [plane('calp', 1.5, 1.9, PARK, tmat('calpm', TX + 'cal_1979.png', 0.9, 0.4)) for k in range(6)]
# workshop corner: bench, hacksaw, scale, oil, water
BENCH = SA + Vector((-5.4, -1.0, 0))
rbox('bench', (2.4, 1.0, 0.08), BENCH + Vector((0, 0, 0.86)), hexm('benchm', '#8A5228', 0.6, 0.08), bev=0.02)
for sx in (-1, 1): rbox('benchl', (0.1, 0.9, 0.82), BENCH + Vector((sx * 1.1, 0, 0.41)), hexm('benchm', '#8A5228'), bev=0.0)
SAW = empty('saw', PARK)
rbox('sawb', (0.6, 0.012, 0.08), (0, 0, 0), METAL, SAW, bev=0.0); rbox('sawf', (0.62, 0.03, 0.03), (0, 0, 0.18), REDM, SAW, bev=0.01)
for sx in (-1, 1): rbox('sawu', (0.03, 0.03, 0.2), (sx * 0.3, 0, 0.09), REDM, SAW, bev=0.0)
rbox('sawh', (0.12, 0.05, 0.16), (0.36, 0, 0.06), hexm('sawhm', '#3A2418', 0.6, 0.08), SAW, bev=0.02)
SCALE_P = BENCH + Vector((0.5, -0.1, 0.9))
rbox('scaleb', (0.42, 0.36, 0.1), SCALE_P + Vector((0, 0, 0.05)), WHITE, bev=0.03); cylr('scalet', 0.22, 0.02, SCALE_P + Vector((0, 0, 0.1)), METAL)
sign_plane('kg', 'lab_kg.png', 0.3, 0.15, SCALE_P + Vector((0, -0.19, 0.05)), emit=1.2)
PILE = [rbox('pile', (0.12, 0.1, 0.03), SCALE_P + Vector((random.Random(k).uniform(-0.12, 0.12), random.Random(k + 9).uniform(-0.1, 0.1), 0.13 + 0.02 * k)), LIVM if k % 2 else METAL, rot=(0, 0, 37 * k), bev=0.008) for k in range(9)]
OIL = empty('oil', BENCH + Vector((-0.4, 0.1, 0.9)))
cylr('oilb', 0.1, 0.34, (0, 0, 0), cmat('oilm', '#E8C040', 0.2, 0.25), OIL, seg=16); cylr('oiln', 0.035, 0.1, (0, 0, 0.34), cmat('oilm', '#E8C040'), OIL, seg=10)
plane('oill', 0.2, 0.12, (0, -0.101, 0.17), tmat('oillm', TX + 'lab_oil.png', 0.8, 0.4), OIL, (math.radians(90), 0, 0))
WATER = empty('water', BENCH + Vector((-0.9, 0.15, 0.9)))
cylr('watb', 0.14, 0.5, (0, 0, 0), cmat('watm', '#8AC8F0', 0.1, 0.3), WATER, seg=18); cylr('watc', 0.06, 0.06, (0, 0, 0.5), hexm('watcap', '#2F6FC0', 0.5, 0.2), WATER, seg=10)
plane('watl', 0.24, 0.13, (0, -0.141, 0.25), tmat('watlm', TX + 'lab_water.png', 0.8, 0.4), WATER, (math.radians(90), 0, 0))
for o_ in list(OIL.children) + list(WATER.children) + list(SAW.children): add_ink(o_, 0.006)
CRATE = empty('crate', BENCH + Vector((1.9, 0.2, 0)))
for (sz, p) in [((0.9, 0.7, 0.04), (0, 0, 0.02)), ((0.04, 0.7, 0.5), (-0.45, 0, 0.25)), ((0.04, 0.7, 0.5), (0.45, 0, 0.25)), ((0.9, 0.04, 0.5), (0, -0.35, 0.25)), ((0.9, 0.04, 0.5), (0, 0.35, 0.25))]:
    rbox('crw', sz, p, tmat('cratem', TX + 'crate.png', 0.8, 0.1, box=0.9), CRATE, bev=0.0)
for k in range(16): rbox('crp', (0.14, 0.11, 0.03), (random.Random(k).uniform(-0.35, 0.35), random.Random(k + 3).uniform(-0.25, 0.25), 0.42 + 0.01 * k), LIVM if k % 2 else METAL, CRATE, rot=(10 * k, 5 * k, 37 * k), bev=0.008)
SA_L = plight('saL', SA + Vector((0, -1.0, 5.5)), '#FFF2D8', 2600, 3.0); SA_F = plight('saF', SA + Vector((-0.6, -4.5, 2.8)), '#FFE0B8', 500, 1.5)

# ===================================================================== SET B: KITCHEN (x=100)
SB = Vector((100, 0, 0))
room('sb', SB, 7.0, 6.0, 3.2, wall_m('wkit', 'wall_kitchen.png', 0.45, 0.1), tmat('sbfl', TX + 'check.png', 0.5, 0.06, box=0.5), hexm('sbce', '#FFF4E0', 0.9, 0.15), base_m=hexm('skirtb', '#2F6FC0'))
TABLE_B = SB + Vector((0, 0.2, 0))
table('tb', TABLE_B, 1.5, 0.9, 0.62)
CHB = [chair('chb', TABLE_B + Vector((0, 0.75, 0)), 0, 0.32, '#2F6FC0'), chair('chb2', TABLE_B + Vector((-1.0, 0, 0)), -90, 0.32, '#2F6FC0')]
for x in (-2.4, -1.4, 1.4):
    rbox('cab', (1.0, 0.6, 0.9), SB + Vector((x, 2.6, 0.45)), hexm('cabm', '#F4ECD8', 0.6, 0.12), bev=0.03)
    rbox('cabt', (1.04, 0.64, 0.05), SB + Vector((x, 2.6, 0.92)), hexm('cabtm', '#C8202A', 0.5, 0.15), bev=0.01)
    rbox('cabu', (1.0, 0.4, 0.7), SB + Vector((x, 2.75, 2.2)), hexm('cabm', '#F4ECD8'), bev=0.03)
rbox('fridge', (0.9, 0.7, 1.9), SB + Vector((2.6, 2.5, 0.95)), hexm('fridgem', '#BFE3F0', 0.4, 0.15), bev=0.12)
WIN_B = SB + Vector((0.2, 2.88, 1.8))
plane('winb', 1.4, 1.0, WIN_B, tmat('skyb', TX + 'sky.png', 0.9, 1.0), None, (math.radians(90), 0, 0))
for (sz, p) in [((1.6, 0.1, 0.1), (0, -0.02, 0.55)), ((1.6, 0.1, 0.1), (0, -0.02, -0.55)), ((0.1, 0.1, 1.2), (-0.75, -0.02, 0)), ((0.1, 0.1, 1.2), (0.75, -0.02, 0)), ((0.06, 0.1, 1.0), (0, -0.03, 0))]:
    rbox('wfr', sz, WIN_B + Vector(p), WHITE, bev=0.01)
CUP = cylr('cup', 0.05, 0.13, PARK, cmat('cupm', '#CFEFFF', 0.1, 0.35), seg=14); add_ink(CUP, 0.004)
SHARDS = [rbox('shard', (0.05, 0.035, 0.006), PARK, cmat('cupm', '#CFEFFF'), rot=(0, 0, 0), bev=0.0) for k in range(12)]
BROOM = empty('broom', PARK)
cylr('broh', 0.025, 1.3, (0, 0, 0.2), hexm('brohm', '#C8955A', 0.6, 0.1), BROOM); cylr('brob', 0.16, 0.25, (0, 0, -0.05), hexm('brobm', '#E0B030', 0.8, 0.12), BROOM, r2=0.05)
# broccoli with a propeller
BROC = empty('broc', PARK); _gm2 = hexm('brocm', '#3E9A3A', 0.8, 0.18)
cylr('brocs', 0.035, 0.12, (0, 0, 0), hexm('brocsm', '#8AC86A', 0.7, 0.15), BROC, r2=0.025)
for k, (x, y, z, r) in enumerate([(0, 0, 0.17, 0.08), (0.06, 0.03, 0.14, 0.06), (-0.06, 0.02, 0.14, 0.06), (0.02, -0.06, 0.14, 0.06), (-0.02, 0.06, 0.15, 0.06)]):
    b = ball('brocb', r, (x, y, z), _gm2, (1, 1, 0.85), BROC, seg=12); lump(b, 0.012, 0.04)
cylr('brocpin', 0.008, 0.1, (0, 0, 0.24), DARK, BROC, seg=6)
PROP2 = empty('prop2', (0, 0, 0.34), BROC)
for s in (-1, 1): rbox('pblade', (0.16, 0.035, 0.008), (s * 0.08, 0, 0), REDM, PROP2, rot=(s * 15, 0, 0), bev=0.0)
for o_ in BROC.children_recursive:
    if o_.type == 'MESH': add_ink(o_, 0.004)
PLATE_B = plate('plateb', 0.18)
# fancy dinner: silver cloche, banana, eggs
CLOCHE = empty('cloche', PARK)
lathe('cloched', [(0.24, 0), (0.23, 0.06), (0.19, 0.14), (0.11, 0.2), (0.0, 0.22)], 28, hexm('silverm', '#DCE4EC', 0.15, 0.2), CLOCHE, cap_bot=False)
ball('clochek', 0.03, (0, 0, 0.24), hexm('silverm', '#DCE4EC'), parent=CLOCHE)
CLOCHE2 = empty('cloche2', PARK)
lathe('cloched2', [(0.24, 0), (0.23, 0.06), (0.19, 0.14), (0.11, 0.2), (0.0, 0.22)], 28, hexm('silverm', '#DCE4EC'), CLOCHE2, cap_bot=False)
ball('clochek2', 0.03, (0, 0, 0.24), hexm('silverm', '#DCE4EC'), parent=CLOCHE2)
for o_ in list(CLOCHE.children) + list(CLOCHE2.children): add_ink(o_, 0.006)
BANANA = empty('banana', PARK); _ym = hexm('banm', '#FFD83A', 0.6, 0.25)
for k in range(7):
    a = math.radians(-60 + 20 * k); r = 0.03 + 0.012 * math.sin(math.pi * k / 6)
    ball('banb', r, (0.16 * math.sin(a), 0, 0.16 * (1 - math.cos(a))), _ym, (1.2, 1, 1), BANANA, seg=10)
ball('bantip', 0.012, (0.16 * math.sin(math.radians(66)), 0, 0.16 * (1 - math.cos(math.radians(66)))), hexm('bantipm', '#5A3A1A', 0.6, 0.05), parent=BANANA)
EGGS = empty('eggs', PARK)
for k, x in enumerate((-0.07, 0.07)):
    ball('egg', 0.045, (x, 0, 0.05), hexm('eggm', '#FFFFFF', 0.6, 0.25), (1, 1, 1.25), EGGS, seg=14)
ball('yolk', 0.03, (0.0, -0.06, 0.03), hexm('yolkm', '#FFB81A', 0.5, 0.3), (1, 1, 0.5), EGGS, seg=12)
ball('white', 0.05, (0.0, -0.06, 0.012), hexm('eggm', '#FFFFFF'), (1, 1, 0.3), EGGS, seg=12)
for o_ in list(BANANA.children) + list(EGGS.children): add_ink(o_, 0.004)
SB_L = plight('sbL', SB + Vector((0, -0.4, 2.9)), '#FFF0D8', 420, 1.8); SB_F = plight('sbF', SB + Vector((0.5, -2.2, 2.0)), '#FFE6C0', 160, 1.0)

# ===================================================================== SET C: DOCTOR (x=200)
SCC = Vector((200, 0, 0))
room('sc', SCC, 7.0, 6.0, 3.2, wall_m('tileg', 'tile_green.png', 0.6, 0.08), tmat('scfl', TX + 'tile_floor.png', 0.4, 0.06, box=0.4), hexm('scce', '#E8F0E8', 0.9, 0.12))
XRAY_P = SCC + Vector((0.3, 2.88, 1.75))
plane('xray', 2.8, 1.4, XRAY_P, tmat('xraym', TX + 'xray.png', 0.8, 1.6), None, (math.radians(90), 0, 0))
rbox('xfr', (3.0, 0.1, 1.6), XRAY_P + Vector((0, 0.06, 0)), hexm('xfrm', '#D8DEE4', 0.5, 0.1), bev=0.02)
sign_plane('docsign', 'lab_doctor.png', 1.6, 0.4, SCC + Vector((-2.2, 2.88, 2.6)), emit=0.5)
EXAM = SCC + Vector((2.0, 0.6, 0))
rbox('exam', (1.0, 2.0, 0.5), EXAM + Vector((0, 0, 0.25)), hexm('examm', '#8AC8E8', 0.6, 0.12), bev=0.06)
rbox('examp', (0.9, 1.9, 0.06), EXAM + Vector((0, 0, 0.53)), WHITE, bev=0.02)
DESK_C = SCC + Vector((-2.4, 1.6, 0))
rbox('deskc', (1.4, 0.8, 0.06), DESK_C + Vector((0, 0, 0.78)), hexm('deskcm', '#8A5228', 0.6, 0.08), bev=0.02)
for sx in (-1, 1): rbox('deskcl', (0.08, 0.7, 0.75), DESK_C + Vector((sx * 0.62, 0, 0.375)), hexm('deskcm', '#8A5228'), bev=0.0)
cylr('skel', 0.04, 1.5, SCC + Vector((-3.0, 0.4, 0)), WHITE); ball('skull', 0.16, SCC + Vector((-3.0, 0.4, 1.62)), WHITE, (0.9, 1, 1.1))
POINTER = empty('pointer', PARK); cylr('ptr', 0.012, 0.7, (0, 0, 0), hexm('ptrm', '#8A5228', 0.6, 0.1), POINTER, seg=8)
SC_L = plight('scL', SCC + Vector((0, -0.5, 2.9)), '#F0FFF4', 420, 1.8); SC_F = plight('scF', XRAY_P + Vector((0, -1.2, 0)), '#BFE3FF', 120, 1.0)

# ===================================================================== SET D: THEATER STAGE (x=300)
SD = Vector((300, 0, 0))
rbox('sdfloor', (18, 14, 0.2), SD + Vector((0, 0, -0.1)), hexm('sdfl', '#2A1A24', 0.6, 0.04), bev=0.0)
STG = SD + Vector((0, 2.6, 0.8))            # stage surface centre
rbox('stage', (10, 4.4, 0.8), SD + Vector((0, 2.6, 0.4)), tmat('stagem', TX + 'planks.png', 0.5, 0.06, box=0.5), bev=0.03)
rbox('stagelip', (10.1, 0.12, 0.12), SD + Vector((0, 0.42, 0.78)), GOLD, bev=0.02)
plane('curt', 14, 8, SD + Vector((0, 4.9, 4)), tmat('curtm', TX + 'curtain.png', 0.9, 0.35), None, (math.radians(90), 0, 0))
for sx in (-1, 1):
    plane('curts', 3, 8, SD + Vector((sx * 5.6, 2.0, 4)), tmat('curtm', TX + 'curtain.png'), None, (math.radians(90), 0, math.radians(sx * 70)))
rbox('valance', (14, 0.3, 1.2), SD + Vector((0, 4.4, 6.6)), tmat('curtm', TX + 'curtain.png'), bev=0.0)
sign_plane('stname', 'sign_name.png', 3.6, 0.9, SD + Vector((0, 4.8, 5.3)), emit=0.9)
POSTER_P = SD + Vector((-3.4, 3.2, 0.8))
framed('poster', 'poster.png', POSTER_P + Vector((0, 0, 1.7)), 1.3, 1.85, 0, 0.1, emit=0.6)
cylr('easel', 0.04, 1.1, POSTER_P + Vector((0, 0.1, 0)), hexm('easm', '#5A3A1A', 0.6, 0.08))
TRAY_D = STG + Vector((1.6, -0.2, 0))
rbox('trayt', (0.9, 0.6, 0.05), TRAY_D + Vector((0, 0, 0.9)), REDM, bev=0.02); cylr('trayl', 0.05, 0.88, TRAY_D, GOLD)
BULB = empty('bulb', PARK)
ball('bulbg', 0.06, (0, 0, 0.09), cmat('bulbm', '#FFF6C8', 0.1, 0.6, glow=1.5), (1, 1, 1.2), BULB, seg=14); cylr('bulbs', 0.03, 0.05, (0, 0, 0.0), METAL, BULB, seg=10)
BLADES = [rbox('rblade', (0.09, 0.045, 0.004), PARK, METAL, bev=0.0) for k in range(4)]
DPLATE = plate('dplate', 0.13)
TRAYITEMS = [ball('tbulb', 0.05, TRAY_D + Vector((-0.3, 0, 0.98)), cmat('bulbm', '#FFF6C8'), (1, 1, 1.2), seg=12),
             plate('tplate', 0.12), rbox('tblade', (0.09, 0.045, 0.004), TRAY_D + Vector((0.25, 0.12, 0.93)), METAL, bev=0.0)]
TRAYITEMS[1].location = TRAY_D + Vector((0.12, -0.1, 0.93))
TIX = sign_plane('tix', 'sign_tix.png', 1.4, 0.45, SD + Vector((5.4, -2.0, 2.3)), yaw=-30, emit=0.8)
cylr('tixpole', 0.04, 2.1, SD + Vector((5.4, -1.95, 0)), DARK)
PLAQUE = empty('plaque', PARK)            # 3 strips: eaten one by one (left -> right)
PLQ = []
for k in range(3):
    o = plane('plq%d' % k, 0.2, 0.42, (-0.2 + 0.2 * k, -0.026, 0), tmat('plaqm', TX + 'plaque.png', 0.4, 0.4), PLAQUE, (math.radians(90), 0, 0)); uvstrip(o, k / 3, (k + 1) / 3)
    b = rbox('plqb%d' % k, (0.2, 0.05, 0.42), (-0.2 + 0.2 * k, 0, 0), BRASS, PLAQUE, bev=0.0); PLQ.append((o, b))
SPOTS = [plight('spot', SD + Vector((x, -1.0, 6.0)), '#FFF0D0', 1400, 0.3) for x in (-2.0, 2.0)]
SD_F = plight('sdF', SD + Vector((0, -5, 3)), '#8A6CFF', 500, 2.5)

# ===================================================================== SET E: SCRAPYARD SHOWROOM (x=400): 7 items in a row along +X
SE = Vector((400, 0, 0))
rbox('sefloor', (60, 30, 0.2), SE + Vector((0, 4, -0.1)), tmat('sefl', TX + 'concrete.png', 0.7, 0.05, box=0.25), bev=0.0)
rbox('sefence', (60, 0.2, 3.2), SE + Vector((0, 5.5, 1.6)), wall_m('fencem', 'hangar.png', 0.35, 0.08), bev=0.0)
ITEM_X = [-15, -10, -5, 0, 5, 10, 15]; ITEMS = []
def item_spot(i): return SE + Vector((ITEM_X[i], 1.8, 0))
def bike(p, yaw=0, col='#C8202A'):
    r = empty('bike', p); r.rotation_euler = (0, 0, math.radians(yaw)); fm = hexm('bikem' + col, col, 0.4, 0.2)
    for x in (-0.5, 0.5):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.34, minor_radius=0.035, major_segments=28, minor_segments=8)
        t = bpy.context.object; t.parent = r; t.location = (x, 0, 0.36); t.rotation_euler = (math.radians(90), 0, 0); t.data.materials.append(TIRE)
    for (a, b) in [((-0.5, 0.36), (0, 0.36)), ((0, 0.36), (0.38, 0.82)), ((-0.5, 0.36), (-0.12, 0.82)), ((-0.12, 0.82), (0.38, 0.82)), ((0.5, 0.36), (0.38, 0.82)), ((0, 0.36), (-0.12, 0.82))]:
        d = Vector((b[0] - a[0], 0, b[1] - a[1])); c = cylr('bf', 0.025, d.length, (a[0], 0, a[1]), fm, r, seg=8)
        c.rotation_euler = (0, math.atan2(d.x, d.z), 0)
    rbox('bseat', (0.22, 0.1, 0.05), (-0.14, 0, 0.9), DARK, r, bev=0.02); rbox('bbar', (0.05, 0.5, 0.04), (0.4, 0, 0.95), DARK, r, bev=0.0)
    return r
def cart(p, yaw=0):
    r = empty('cart', p); r.rotation_euler = (0, 0, math.radians(yaw)); wm = hexm('cartm', '#B8C4CC', 0.3, 0.15)
    for (sz, q) in [((0.9, 0.55, 0.03), (0, 0, 0.45)), ((0.03, 0.55, 0.5), (-0.45, 0, 0.7)), ((0.03, 0.55, 0.5), (0.45, 0, 0.7)), ((0.9, 0.03, 0.5), (0, -0.27, 0.7)), ((0.9, 0.03, 0.5), (0, 0.27, 0.7)), ((0.04, 0.6, 0.04), (0.55, 0, 1.0))]:
        rbox('cw', sz, q, wm, r, bev=0.0)
    for x in (-0.38, 0.38):
        for y in (-0.22, 0.22): cylr('cwh', 0.06, 0.04, (x, y - 0.02, 0.06), TIRE, r, rot=(-90, 0, 0), seg=10); cylr('cleg', 0.015, 0.4, (x, y, 0.06), wm, r, seg=6)
    rbox('chand', (0.06, 0.62, 0.06), (0.58, 0, 1.0), REDM, r, bev=0.01)
    return r
def tv(p, yaw=0):
    r = empty('tv', p); r.rotation_euler = (0, 0, math.radians(yaw))
    rbox('tvb', (0.7, 0.55, 0.55), (0, 0, 0.3), hexm('tvm', '#8A5228', 0.5, 0.1), r, bev=0.05)
    plane('tvs', 0.48, 0.38, (-0.06, -0.28, 0.32), tmat('tvsm', TX + 'tvscreen.png', 0.3, 1.2), r, (math.radians(90), 0, 0))
    for s in (-1, 1): cylr('ant', 0.01, 0.35, (0.05 * s, 0, 0.57), DARK, r, rot=(0, s * 30, 0), seg=6)
    return r
def chand(p):
    r = empty('chand', p); cylr('chr', 0.02, 0.4, (0, 0, 0.9), GOLD, r); ball('chb', 0.12, (0, 0, 0.85), GOLD, parent=r)
    for k in range(6):
        a = 2 * math.pi * k / 6; q = (0.32 * math.cos(a), 0.32 * math.sin(a), 0.82)
        cylr('chc', 0.025, 0.1, q, WHITE, r, seg=8); ball('chf', 0.03, (q[0], q[1], 0.96), FLM, (0.7, 0.7, 1.4), r, seg=8)
        rbox('charm', (0.32, 0.02, 0.02), (0.16 * math.cos(a), 0.16 * math.sin(a), 0.82), GOLD, r, rot=(0, 0, math.degrees(a)), bev=0.0)
    return r
def bed(p, yaw=0):
    r = empty('bedi', p); r.rotation_euler = (0, 0, math.radians(yaw))
    rbox('bfr', (1.9, 1.0, 0.3), (0, 0, 0.3), hexm('bedfm', '#8A5228', 0.6, 0.1), r, bev=0.03); rbox('bmat', (1.85, 0.95, 0.18), (0, 0, 0.53), WHITE, r, bev=0.06)
    rbox('bhead', (0.08, 1.0, 0.8), (-0.95, 0, 0.5), hexm('bedfm', '#8A5228'), r, bev=0.03); ball('bpil', 0.22, (-0.7, 0, 0.66), WHITE, (0.8, 1.6, 0.4), r)
    rbox('bblk', (1.1, 1.0, 0.08), (0.35, 0, 0.64), hexm('bblkm', '#2F6FC0', 0.8, 0.15), r, bev=0.03)
    return r
def skis(p):
    r = empty('skis', p)
    for x in (-0.12, 0.12):
        rbox('ski', (0.09, 0.03, 1.7), (x, 0, 0.88), hexm('skim', '#E86A2A', 0.4, 0.2), r, rot=(8, 0, 0), bev=0.01)
        rbox('skit', (0.09, 0.1, 0.03), (x, -0.12, 1.72), hexm('skim', '#E86A2A'), r, bev=0.01)
    return r
def coffin(p, yaw=0):
    r = empty('coffin', p); r.rotation_euler = (0, 0, math.radians(yaw))
    me = bpy.data.meshes.new('coffm'); bm = bmesh.new(); pts = [(-1.0, 0), (-0.55, 0.36), (1.0, 0.24)]
    prof = [(-1.0, -0.2), (-0.55, -0.34), (1.0, -0.22), (1.0, 0.22), (-0.55, 0.34), (-1.0, 0.2)]
    vb = [bm.verts.new((x, y, 0.0)) for (x, y) in prof]; vt = [bm.verts.new((x, y, 0.5)) for (x, y) in prof]
    bm.faces.new(list(reversed(vb))); bm.faces.new(vt)
    for i in range(6): j = (i + 1) % 6; bm.faces.new((vb[i], vb[j], vt[j], vt[i]))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('coffin_b', me); link(o, r); me.materials.append(hexm('coffm', '#5A3420', 0.5, 0.1))
    for x in (-0.4, 0.3):
        for s in (-1, 1): rbox('handle', (0.3, 0.05, 0.05), (x, s * 0.36, 0.28), GOLD, r, bev=0.01)
    rbox('ccross', (0.5, 0.06, 0.02), (0.1, 0, 0.51), GOLD, r, bev=0.0); rbox('ccross2', (0.06, 0.25, 0.02), (0.0, 0, 0.51), GOLD, r, bev=0.0)
    return r
_ib = []
_ib.append([bike(item_spot(0) + Vector((dx, dy, 0)), yaw, col) for (dx, dy, yaw, col) in [(-0.7, 0.4, 10, '#C8202A'), (0.6, 0.6, -15, '#2F6FC0'), (0, -0.2, 5, '#3E9A4A'), (0.1, 0.5, 80, '#E0B030')]])
_ib.append([cart(item_spot(1) + Vector((dx, dy, 0)), yaw) for (dx, dy, yaw) in [(-0.8, 0.3, 0), (0.2, 0.3, 0), (1.1, 0.4, 0), (0.0, -0.4, 10)]])
_ib.append([tv(item_spot(2) + Vector((dx, dy, dz)), yaw) for (dx, dy, dz, yaw) in [(-0.8, 0.2, 0, 10), (0.0, 0.2, 0, 0), (0.8, 0.2, 0, -10), (-0.4, 0.2, 0.58, 5), (0.4, 0.2, 0.58, -5), (0.0, 0.2, 1.16, 0)]])
_ib.append([chand(item_spot(3) + Vector((dx, dy, dz))) for (dx, dy, dz) in [(-0.8, 0.2, 0.9), (0.0, 0.2, 1.2), (0.8, 0.2, 0.9)]])
_ib.append([bed(item_spot(4) + Vector((0, dy, dz)), yaw) for (dy, dz, yaw) in [(0.3, 0, 0), (0.3, 0.68, 6)]])
_ib.append([skis(item_spot(5) + Vector((0, 0.4, 0)))])
_ib.append([coffin(item_spot(6) + Vector((0, 0.2, 0)), 0)])
for i, nm in enumerate(['c_bike', 'c_cart', 'c_tv', 'c_chan', 'c_bed', 'c_ski', 'c_coffin']):
    sign_plane('cnt%d' % i, nm + '.png', 2.6, 0.65, item_spot(i) + Vector((0, 2.0, 2.6)), emit=0.9)
    for sx in (-1, 1): cylr('cntp', 0.04, 2.3, item_spot(i) + Vector((sx * 1.2, 2.05, 0)), DARK, seg=8)
    rbox('ped', (3.4, 2.4, 0.08), item_spot(i) + Vector((0, 0.4, 0.04)), hexm('pedm%d' % (i % 2), ['#F4E8C0', '#E8D8B0'][i % 2], 0.7, 0.1), bev=0.02)
    ITEMS.append(_ib[i])
for grp in _ib:
    for r_ in grp:
        bpy.context.view_layer.update()
        for o_ in r_.children_recursive:
            if o_.type == 'MESH' and 'chf' not in o_.name: add_ink(o_, 0.008)
for k, x in enumerate(range(-22, 23, 6)):
    rbox('junk', (1.6, 1.2, 0.9 + 0.3 * (k % 3)), SE + Vector((x + 2.5, 4.4, 0.45 + 0.15 * (k % 3))), hexm('junkm%d' % (k % 3), ['#8A6A4A', '#6A7A8A', '#9A5A3A'][k % 3], 0.7, 0.08), rot=(0, 0, 8 * k), bev=0.08)

# ===================================================================== CAST
MIC = KC('mic', 'mic', 'mic_c', H=1.72, sleeve='#F4F2EA', legc='#2A2A3A', girth=1.08, belly=0.25, hair='cap', hairc='#2A1A10', expr='grin'); hat(MIC, 'beret', '#1A1A22')
MICS = KC('mics', 'mic', 'mic_st', H=1.72, sleeve='#C8202A', legc='#1A1A22', girth=1.08, belly=0.25, hair='cap', hairc='#2A1A10', expr='grin'); bowtie(MICS, '#FFE27A')
MICK = KC('mick', 'mick', 'mick_c', H=1.05, sleeve='skin', legc='#2F4A7A', hair='cap', hairc='#2A1A10', head_k=1.15, expr='happy')
MOM = KC('mom', 'mom', 'mom_c', H=1.58, sleeve='#3E9A4A', legc='#F0BE78', skirt=0.25, hair='cap', hairc='#6A3A1E', expr='neutral')
DOC = KC('doc', 'doc', 'doc_c', H=1.66, sleeve='#F4F6F8', legc='#3A3A44', girth=1.05, hair='fringe', hairc='#E8E8E8', expr='neutral'); glasses(DOC)
OFF = KC('off', 'off', 'off_c', H=1.7, sleeve='#24305A', legc='#1A2244', hair='cap', hairc='#3A2418', expr='happy'); bowtie(OFF, '#E0B030')
KID2 = KC('kid2', 'kid2', 'kid2_c', H=1.05, sleeve='skin', legc='#3A3A44', hair='cap', hairc='#B8762A', head_k=1.15, expr='neutral')
ALLC = [MIC, MICS, MICK, MOM, DOC, OFF, KID2]
# ---------------------------------------------------------------- crowd (tourists / queue / modern visitors)
_crowd_head = None
def crowd_person(name, loc, cloth, hairc='#2A1A14', H=1.45, yaw=180, parent=None):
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
    ph = rbox(name + 'ph', (R * 0.45, R * 0.06, R * 0.8), (0, -R * 0.5, -R * 1.05), cmat('phonem', '#1A1A22', 0.3, 0.05), arms[1], bev=R * 0.05)   # modern phone (shown only today)
    bpy.context.view_layer.update()
    for o in (tor, hd, hr): add_ink(o, R * 0.08)
    return dict(root=root, arms=arms, R=R, phone=ph, legs=None)
CLOTHS = ['crowd_C8343A', 'crowd_2F6FC0', 'crowd_7A3FA0', 'crowd_3E9A4A', 'crowd_E0B030', 'crowd_E86A2A', 'crowd_1E8A8A']
HAIRS = ['#2A1A14', '#6A3A1E', '#1A1414', '#B8762A', '#8A3A1A']
CROWD = [crowd_person('cr%d' % k, PARK, CLOTHS[k % 7], HAIRS[k % 5], H=random.Random(k).uniform(1.38, 1.62)) for k in range(30)]
def crowd_place(pts, t=0.0, yaw_fn=None, phones=False, cheer=0.0, walk=None):
    """pts: list of (x, y) world; the rest parked. walk: (dir Vector, speed) moves everyone along dir"""
    for k, c in enumerate(CROWD):
        if k < len(pts):
            p = Vector((pts[k][0], pts[k][1], pts[k][2] if len(pts[k]) > 2 else 0.0))
            if walk: p = p + walk[0] * (walk[1] * t)
            p.z += abs(math.sin(t * 7 + k)) * 0.05 if walk else 0.0
            c['root'].location = p
            c['root'].rotation_euler = (0, 0, math.radians(yaw_fn(k, p) if yaw_fn else 180))
            up = phones or cheer > 0
            for i, sh in enumerate(c['arms']):
                if phones and i == 1: sh.rotation_euler = (math.radians(-150), 0, 0)
                elif cheer > 0: sh.rotation_euler = (math.radians(-150 - 20 * math.sin(t * 9 + k + i)), math.radians((-1 if i == 0 else 1) * 25), 0)
                else: sh.rotation_euler = (math.radians(-8 + (12 * math.sin(t * 7 + k + i * 3.1) if walk else 0)), math.radians((-1 if i == 0 else 1) * 10), 0)
            c['phone'].hide_render = not phones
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
MOVABLE = [HANDLE, CLOCHE2, SEATS, PLATE_A, FK_A, SAW, CUP, BROOM, BROC, PLATE_B, CLOCHE, BANANA, EGGS, POINTER, BULB, DPLATE, PLAQUE] + PIECES + CRUMB + SPARK + SWEAT + STARS + GROWL + CONF + COINS + QMARK + SHARDS + BLADES + CALPAGES
def hide_all():
    for C in ALLC: C.root.location = PARK
    for o in MOVABLE: o.location = PARK
    crowd_place([])
