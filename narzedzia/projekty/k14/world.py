# ===================================================================== K14 EINSTEIN sets + cast (appended after world_base.py)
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

# ===================================================================== props: brain, jars, crate, cooler
def make_brain(name, s=1.0, parent=None):
    r = empty(name, PARK if parent is None else (0, 0, 0), parent); parts = []
    for sx in (-1, 1):
        h = ball(name + 'h', 1.0, (sx * 0.27 * s, 0, 0), PINK, (0.33 * s, 0.6 * s, 0.42 * s), r, seg=32)
        sb = h.modifiers.new('sub', 'SUBSURF'); sb.levels = 1; sb.render_levels = 1
        tx = bpy.data.textures.new(name + '_g', 'CLOUDS'); tx.noise_scale = 0.18; tx.noise_basis = 'VORONOI_F2'
        dm = h.modifiers.new('gyri', 'DISPLACE'); dm.texture = tx; dm.strength = 0.25; dm.mid_level = 0.6
        parts.append(h)
    parts.append(ball(name + 'cb', 1.0, (0, 0.42 * s, -0.25 * s), hexm('brainc', '#E07A96', 0.55, 0.15), (0.36 * s, 0.2 * s, 0.16 * s), r))
    parts.append(cylr(name + 'st', 0.07 * s, 0.25 * s, (0, 0.28 * s, -0.45 * s), hexm('brainc', '#E07A96'), r))
    bpy.context.view_layer.update()
    for o in parts: add_ink(o, 0.012 * s)
    return r
BRAIN = make_brain('brain', 0.32)                        # the whole brain (~19 cm long)
BRAIN_SM = make_brain('brainsm', 0.27); BRAIN_N = make_brain('brainn', 0.34)
BRAIN_GLOW = plight('brainL', PARK, '#FF8AB0', 0, 0.2)
def make_jar(name, r=0.09, h=0.22, piece=True, big=False):
    j = empty(name, PARK)
    cylr(name + 'g', r, h, (0, 0, 0), GLASS, j, seg=20)
    cylr(name + 'liq', r * 0.92, h * 0.8, (0, 0, 0.005), hexm('liq', '#F4E8A0', 0.2, 0.25), j, seg=16).hide_render = True
    lid = cylr(name + 'l', r * 1.06, h * 0.12, (0, 0, h), hexm('lidm', '#C8B040', 0.35, 0.15), j, seg=20); add_ink(lid, 0.006)
    if piece: p = ball(name + 'p', r * 0.55, (0, 0, h * 0.4), PINK, (1, 0.8, 0.7), j, seg=16); add_ink(p, 0.005)
    return j
JARS = [make_jar('jar%d' % k) for k in range(16)]
BIGJAR = make_jar('bigjar', 0.24, 0.42, piece=False)
def crate(name, loc, w=0.9, d=0.6, h=0.5, label='lab_cider.png'):
    c = empty(name, loc); cm = tmat('cratem', TX + 'crate.png', 0.8, 0.1, box=0.9)
    rbox(name + 'b', (w, d, 0.04), (0, 0, 0.02), cm, c, bev=0.0)
    for sx in (-1, 1): rbox(name + 'w', (0.04, d, h), (sx * w / 2, 0, h / 2), cm, c, bev=0.0)
    for sy in (-1, 1): rbox(name + 'w', (w, 0.04, h), (0, sy * d / 2, h / 2), cm, c, bev=0.0)
    plane(name + 'lab', w * 0.8, h * 0.6, (0, -d / 2 - 0.025, h / 2), tmat(name + 'labm', TX + label, 0.8, 0.3), c, (math.radians(90), 0, 0))
    return c
CRATE = crate('crate', PARK)
CR_LID = rbox('crlid', (0.92, 0.62, 0.04), PARK, tmat('cratem', TX + 'crate.png', 0.8, 0.1, box=0.9), bev=0.0)
COOLER = empty('cooler', PARK)
rbox('coolb', (1.1, 0.6, 0.7), (0, 0, 0.35), hexm('coolm', '#C8202A', 0.4, 0.15), COOLER, bev=0.06)
rbox('cooll', (1.14, 0.64, 0.1), (0, 0, 0.74), WHITE, COOLER, bev=0.04)
plane('coollab', 0.8, 0.4, (0, -0.31, 0.38), tmat('beerm', TX + 'lab_beer.png', 0.8, 0.3), COOLER, (math.radians(90), 0, 0))
for o_ in COOLER.children: add_ink(o_, 0.01)
# newspapers (flying + held)
NEWS = [plane('news', 0.42, 0.56, PARK, tmat('newsm', TX + 'news.png', 0.9, 0.4)) for k in range(14)]
NEWSBIG = plane('newsbig', 0.62, 0.82, PARK, tmat('newsm', TX + 'news.png', 0.9, 0.4))
NEWS2 = plane('news2', 0.62, 0.82, PARK, tmat('news2m', TX + 'news2.png', 0.9, 0.4))
# knife, pencil, surgical tools
KNIFE = empty('knife', PARK)
rbox('kblade', (0.03, 0.006, 0.22), (0, 0, 0.16), STEEL, KNIFE, bev=0.003); rbox('khand', (0.04, 0.03, 0.12), (0, 0, -0.01), hexm('khm', '#3A2418', 0.6, 0.1), KNIFE, bev=0.01)
PENCIL = empty('pencil', PARK)
cylr('pcb', 0.018, 0.22, (0, 0, 0), hexm('pencm', '#FFC93A', 0.5, 0.2), PENCIL, seg=6); cylr('pct', 0.018, 0.05, (0, 0, 0.22), hexm('pwood', '#F2D0A0', 0.7, 0.15), PENCIL, r2=0.002, seg=6)
cylr('pce', 0.019, 0.03, (0, 0, -0.03), hexm('peras', '#F28AA6', 0.7, 0.15), PENCIL, seg=12)
for o_ in PENCIL.children: add_ink(o_, 0.004)
# FX
SPARK = [ball('spk', 0.05, PARK, GLOW('spkm', '#FFE27A', 6.0), seg=8) for k in range(16)]
SWEAT = [ball('sweat', 0.035, PARK, cmat('sweatm', '#BFE8FF', 0.1, 0.4), (0.8, 0.8, 1.3), seg=10) for k in range(6)]
for o_ in SWEAT: add_ink(o_, 0.006)
DUSTP = [ball('dustp', 0.03, PARK, hexm('dustm', '#C8B898', 1.0, 0.3), seg=6) for k in range(18)]
STEAM = [ball('steam', 0.5, PARK, hexm('steamm', '#E8E4F0', 1.0, 0.5)) for k in range(8)]       # anger puffs / exhaust
QMARK = [plane('qm', 0.5, 0.5, PARK, tmat('qmm', TX + 'lab_jar.png', 0.9, 0.5)) for k in range(1)]

# ===================================================================== SET A: EINSTEIN'S STUDY (x=0)
SA = Vector((0, 0, 0))
room('sa', SA, 8.0, 6.0, 3.6, wall_m('panel', 'panel.png', 0.5, 0.06), tmat('safl', TX + 'planks.png', 0.6, 0.05, box=0.5), hexm('sace', '#E8D8B0', 0.9, 0.1), base_m=hexm('skirt', '#4A2A16'))
BOARD_P = SA + Vector((0.4, 2.86, 1.85))
plane('board', 4.4, 2.2, BOARD_P, tmat('boardm', TX + 'chalkboard.png', 0.9, 0.35), None, (math.radians(90), 0, 0))
for (sz, p) in [((4.6, 0.1, 0.1), (0, 0, 1.15)), ((4.6, 0.16, 0.1), (0, -0.05, -1.15)), ((0.1, 0.1, 2.4), (-2.25, 0, 0)), ((0.1, 0.1, 2.4), (2.25, 0, 0))]:
    rbox('bfr', sz, BOARD_P + Vector(p), hexm('bfrm', '#8A5228', 0.6, 0.08), bev=0.02)
DESK_A = SA + Vector((-2.4, 0.6, 0))
rbox('desk', (1.8, 0.9, 0.1), DESK_A + Vector((0, 0, 0.8)), hexm('deskm', '#6A3A1E', 0.5, 0.08), bev=0.03)
for sx in (-1, 1): rbox('dped', (0.5, 0.85, 0.78), DESK_A + Vector((sx * 0.62, 0, 0.39)), hexm('deskm', '#6A3A1E'), bev=0.02)
for k in range(9):
    c_ = ['#C8343A', '#2F6FC0', '#3E9A4A', '#E0B030', '#7A3FA0'][k % 5]
    rbox('book', (0.08, 0.3, 0.36 + 0.06 * (k % 3)), SA + Vector((-3.6 + 0.1 * k, 2.6, 1.6 + 0.03 * (k % 3))), hexm('bk%d' % (k % 5), c_, 0.7, 0.12), bev=0.01)
    rbox('book', (0.08, 0.3, 0.34 + 0.05 * (k % 2)), SA + Vector((-3.6 + 0.1 * k, 2.6, 0.75)), hexm('bk%d' % ((k + 2) % 5), ['#C8343A', '#2F6FC0', '#3E9A4A', '#E0B030', '#7A3FA0'][(k + 2) % 5], 0.7, 0.12), bev=0.01)
for z in (0.55, 1.4): rbox('shelf', (1.2, 0.4, 0.05), SA + Vector((-3.1, 2.6, z)), hexm('shm', '#8A5228'))
PAPERS = [rbox('paper', (0.3, 0.4, 0.004), DESK_A + Vector((-0.4 + 0.25 * k, 0.05 * k, 0.86 + 0.004 * k)), hexm('papm', '#F4F2EA', 0.9, 0.3), rot=(0, 0, 12 * k - 10), bev=0.0) for k in range(4)]
cylr('pipe', 0.03, 0.08, DESK_A + Vector((0.6, -0.2, 0.86)), hexm('pipem', '#3A2418', 0.5, 0.08))
SA_L = plight('saL', SA + Vector((0.5, -0.5, 3.0)), '#FFE6C0', 420, 1.5); SA_F = plight('saF', SA + Vector((-2.4, 0.2, 2.0)), '#FFB868', 160, 0.6)
CHALK = ball('chalk', 0.02, PARK, WHITE, (1, 1, 2.5))

# ===================================================================== SET B: HOSPITAL ROOM / AUTOPSY (x=100)
SB = Vector((100, 0, 0))
room('sb', SB, 8.0, 7.0, 3.6, wall_m('tileg', 'tile_green.png', 0.6, 0.08), tmat('sbfl', TX + 'tile_floor.png', 0.4, 0.06, box=0.4), hexm('sbce', '#E8F0E8', 0.9, 0.12))
BED = SB + Vector((0, 0.6, 0))           # bed/table: head end at -x
rbox('bedf', (2.3, 1.0, 0.14), BED + Vector((0, 0, 0.82)), STEEL, bev=0.03)
for sx in (-1, 1):
    for sy in (-1, 1): cylr('bedl', 0.035, 0.8, BED + Vector((sx * 1.05, sy * 0.42, 0)), STEEL)
MATT = rbox('matt', (2.2, 0.95, 0.12), BED + Vector((0, 0, 0.94)), hexm('mattm', '#E8F0F4', 0.9, 0.15), bev=0.05)
PILLOW = ball('pillow', 0.3, BED + Vector((-0.85, 0, 1.06)), hexm('pilm', '#FFFFFF', 0.9, 0.2), (0.9, 1.4, 0.4))
BLANKET = rbox('blanket', (1.55, 1.02, 0.2), BED + Vector((0.3, 0, 1.06)), hexm('blankm', '#A8D0E8', 0.9, 0.15), bev=0.08)
SHEET = empty('sheet', PARK)            # body under a white sheet (autopsy)
rbox('shb', (1.75, 0.72, 0.32), (0.15, 0, 0.16), hexm('sheetm', '#F4F6F8', 0.95, 0.22), SHEET, bev=0.14)
ball('shh', 0.2, (-0.85, 0, 0.18), hexm('sheetm', '#F4F6F8'), (1.1, 1.0, 0.9), SHEET)
for sx in (-1, 1): ball('sht', 0.1, (0.95, sx * 0.17, 0.3), hexm('sheetm', '#F4F6F8'), (1, 0.8, 1.3), SHEET)
for o_ in SHEET.children: add_ink(o_, 0.012)
MON = BED + Vector((-1.6, 0.9, 0))
cylr('monp', 0.03, 1.3, MON, STEEL); rbox('monb', (0.6, 0.35, 0.45), MON + Vector((0, 0, 1.5)), hexm('monm', '#3A4450', 0.4, 0.1), bev=0.04)
MON_LINE = [rbox('monl', (0.05, 0.02, 0.03), MON + Vector((-0.22 + 0.05 * k, -0.18, 1.5)), GLOW('monlm', '#5AFF8A', 5.0), bev=0.0) for k in range(9)]
LAMP_B = BED + Vector((0, 0, 2.9))
cylr('surgr', 0.03, 0.7, LAMP_B + Vector((0, 0, 0.1)), STEEL); cylr('surgs', 0.55, 0.2, LAMP_B, hexm('surgm', '#E8ECEE', 0.3, 0.2), r2=0.25)
ball('surgb', 0.4, LAMP_B + Vector((0, 0, -0.02)), GLOW('surgg', '#FFFFF0', 4.0), (1, 1, 0.12))
SB_L = plight('sbL', LAMP_B + Vector((0, 0, -0.5)), '#FFFFF0', 520, 0.8); SB_F = plight('sbF', SB + Vector((0, -2.5, 2.8)), '#C8FFE0', 200, 2.0)
TRAY = BED + Vector((1.3, -0.9, 0))
cylr('trayp', 0.03, 0.9, TRAY, STEEL); rbox('tray', (0.6, 0.4, 0.03), TRAY + Vector((0, 0, 0.92)), STEEL, bev=0.01)
for k in range(4): rbox('tool', (0.02, 0.18, 0.01), TRAY + Vector((-0.2 + 0.12 * k, 0, 0.95)), STEEL, bev=0.0)
rbox('jshelf', (2.0, 0.35, 0.05), SB + Vector((2.2, 3.3, 1.6)), STEEL)
for k in range(5): cylr('sjar', 0.1, 0.25, SB + Vector((1.4 + 0.4 * k, 3.3, 1.63)), GLASS)
sign_plane('sbsign', 'sign_morgue.png', 1.8, 0.6, SB + Vector((-1.8, 3.38, 2.9)))
DOOR_B = rbox('doorb', (1.2, 0.1, 2.2), SB + Vector((-3.0, 3.4, 1.1)), hexm('doorbm', '#E8ECEE', 0.6, 0.12), bev=0.02)

# ===================================================================== SET C: SON'S LIVING ROOM (x=200)
SCC = Vector((200, 0, 0))
room('sc', SCC, 8.0, 6.0, 3.4, wall_m('wson', 'wall_son.png', 0.5, 0.06), tmat('scfl', TX + 'planks_light.png', 0.6, 0.05, box=0.5), hexm('scce', '#F4E8C8', 0.9, 0.12), base_m=hexm('skirt', '#4A2A16'))
ARM = SCC + Vector((0, 0.8, 0))
rbox('armseat', (1.1, 0.9, 0.4), ARM + Vector((0, 0, 0.3)), hexm('armm', '#2F6A3A', 0.8, 0.1), bev=0.1)
rbox('armback', (1.1, 0.25, 1.0), ARM + Vector((0, 0.42, 0.75)), hexm('armm', '#2F6A3A'), bev=0.1)
for sx in (-1, 1): rbox('armarm', (0.22, 0.9, 0.62), ARM + Vector((sx * 0.55, 0, 0.5)), hexm('armm', '#2F6A3A'), bev=0.08)
WIN_C = SCC + Vector((2.4, 2.88, 1.9))
plane('winc', 1.4, 1.6, WIN_C + Vector((0, 0.05, 0)), tmat('skyd', TX + 'sky_day.png', 0.9, 1.2), None, (math.radians(90), 0, 0))
for (sz, p) in [((1.6, 0.12, 0.1), (0, 0, 0.85)), ((1.6, 0.12, 0.1), (0, 0, -0.85)), ((0.1, 0.12, 1.8), (-0.75, 0, 0)), ((0.1, 0.12, 1.8), (0.75, 0, 0)), ((0.06, 0.12, 1.6), (0, 0, 0))]:
    rbox('wfr', sz, WIN_C + Vector(p), hexm('wfrm', '#F4EFE2', 0.6, 0.15), bev=0.01)
framed('scpic', 'portrait_ein.png', SCC + Vector((-1.6, 2.86, 2.0)), 0.75, 1.0, 0, 0.1, emit=0.4)
LAMP_C = SCC + Vector((-1.2, 1.2, 0))
cylr('flamp', 0.03, 1.5, LAMP_C, GOLD); cylr('flshade', 0.32, 0.35, LAMP_C + Vector((0, 0, 1.45)), hexm('shade', '#F4D890', 0.7, 0.5), r2=0.18)
SC_L = plight('scL', LAMP_C + Vector((0, -0.2, 1.5)), '#FFD8A0', 260, 0.4); SC_F = plight('scF', SCC + Vector((0.6, -2.0, 2.8)), '#FFF0D8', 260, 2.0)
rbox('rugc', (3.0, 2.2, 0.01), SCC + Vector((0, 0, 0.005)), hexm('rugm', '#9D2A3A', 0.9, 0.12), bev=0.0)

# ===================================================================== SET D: HOSPITAL EXTERIOR (x=300)
SD = Vector((300, 0, 0))
rbox('sdg', (60, 60, 0.2), SD + Vector((0, 0, -0.1)), tmat('sidew', TX + 'sidewalk.png', 0.6, 0.06, box=0.25), bev=0.0)
rbox('sdroad', (60, 8, 0.02), SD + Vector((0, -9, 0.01)), hexm('asph', '#4A4A52', 0.8, 0.06), bev=0.0)
HOSP = SD + Vector((0, 4, 0))
rbox('hosp', (22, 4, 11), HOSP + Vector((0, 2, 5.5)), tmat('hospm', TX + 'facade_hosp.png', 0.8, 0.12, box=0.16), bev=0.0)
sign_plane('hsign', 'sign_hosp.png', 6.0, 1.5, HOSP + Vector((0, -0.08, 4.4)), emit=0.5)
HDOOR = HOSP + Vector((0, -0.05, 0))
rbox('hdoorf', (2.6, 0.2, 3.0), HDOOR + Vector((0, 0, 1.5)), hexm('hdfm', '#F4F2EA', 0.6, 0.15), bev=0.02)
HD_L = empty('hdl', HDOOR + Vector((-1.1, -0.12, 0))); rbox('hdlw', (1.1, 0.08, 2.7), (0.55, 0, 1.35), hexm('hdwm', '#2F6A8A', 0.5, 0.12), HD_L, bev=0.02)
HD_R = empty('hdr', HDOOR + Vector((1.1, -0.12, 0))); rbox('hdrw', (1.1, 0.08, 2.7), (-0.55, 0, 1.35), hexm('hdwm', '#2F6A8A'), HD_R, bev=0.02)
rbox('step', (4.0, 1.8, 0.04), HDOOR + Vector((0, -1.0, 0.02)), hexm('stepm', '#D8D0C0', 0.7, 0.1), bev=0.01)
for x in (-6, 6):
    cylr('tree', 0.18, 2.4, SD + Vector((x, 0.5, 0)), hexm('trunkm', '#6A3A1E', 0.8, 0.08))
    b_ = ball('treeb', 1.4, SD + Vector((x, 0.5, 3.2)), hexm('leafm', '#3E9A4A', 0.8, 0.12), (1, 1, 0.9)); lump(b_, 0.4, 0.6); add_ink(b_, 0.03)
plane('sdsky', 90, 40, SD + Vector((0, 30, 14)), tmat('skyd', TX + 'sky_day.png', 0.9, 1.2), None, (math.radians(90), 0, 0))
FIRED = sign_plane('fired', 'sign_fired.png', 2.4, 0.6, PARK, emit=0.8)
BOX_H = empty('boxh', PARK)              # the cardboard box Harvey carries out (jar on top)
rbox('boxhb', (0.6, 0.45, 0.35), (0, 0, 0), hexm('cardm', '#C8955A', 0.9, 0.12), BOX_H, bev=0.02)
for o_ in BOX_H.children: add_ink(o_, 0.01)

# ===================================================================== SET E: HARVEY'S OFFICE, WICHITA (x=400)
SE = Vector((400, 0, 0))
room('se', SE, 8.0, 6.0, 3.2, wall_m('panel2', 'panel.png', 0.5, 0.05), tmat('sefl', TX + 'planks.png', 0.6, 0.05, box=0.5), hexm('sece', '#C8B898', 0.9, 0.1), base_m=hexm('skirt', '#4A2A16'))
DESK_E = SE + Vector((1.8, 1.4, 0))
rbox('desk', (1.8, 0.9, 0.1), DESK_E + Vector((0, 0, 0.8)), hexm('deskm', '#6A3A1E', 0.5, 0.08), bev=0.03)
for sx in (-1, 1): rbox('dped', (0.5, 0.85, 0.78), DESK_E + Vector((sx * 0.62, 0, 0.39)), hexm('deskm', '#6A3A1E'), bev=0.02)
CRATE_E = SE + Vector((-1.6, 2.2, 0)); COOL_E = SE + Vector((-1.6, 1.2, 0))      # cider box in the corner, beer cooler in front of it
WIN_E = SE + Vector((0.6, 2.88, 1.9))
WINE_M = tmat('skye', TX + 'desert.png', 0.9, 1.2)
plane('wine', 1.4, 1.4, WIN_E + Vector((0, 0.05, 0)), WINE_M, None, (math.radians(90), 0, 0))
for (sz, p) in [((1.6, 0.12, 0.1), (0, 0, 0.75)), ((1.6, 0.12, 0.1), (0, 0, -0.75)), ((0.1, 0.12, 1.6), (-0.75, 0, 0)), ((0.1, 0.12, 1.6), (0.75, 0, 0))]:
    rbox('wfr', sz, WIN_E + Vector(p), hexm('wfrm', '#F4EFE2', 0.6, 0.15), bev=0.01)
sign_plane('ksign', 'sign_kansas.png', 2.0, 0.5, SE + Vector((2.0, 2.88, 2.6)))
CAL = plane('cal', 0.5, 0.62, SE + Vector((-0.6, 2.88, 1.9)), tmat('calm', TX + 'cal_1955.png', 0.9, 0.4), None, (math.radians(90), 0, 0))
CAL_M = CAL.data.materials[0]
SE_LAMP = DESK_E + Vector((0.5, 0.2, 0.86))
cylr('dlamp', 0.02, 0.4, SE_LAMP, GOLD); cylr('dlsh', 0.16, 0.16, SE_LAMP + Vector((0, 0, 0.36)), hexm('dshm', '#2F6A3A', 0.5, 0.2), r2=0.06)
SE_L = plight('seL', SE_LAMP + Vector((0, -0.1, 0.4)), '#FFD08A', 200, 0.2); SE_F = plight('seF', SE + Vector((0, -1.5, 2.6)), '#FFE6C0', 260, 1.6)
SE_N = plight('seN', SE + Vector((-1.0, 1.0, 2.6)), '#6A5CFF', 0, 1.5)
COBWEB = []
for (c, a0) in [(SE + Vector((-3.9, 2.9, 3.1)), 0), (SE + Vector((-1.0, 1.9, 0.75)), 0)]:
    for k in range(5):
        a = math.radians(-90 + 22 * k); o_ = cylr('web', 0.004, 0.8, c, hexm('webm', '#F4F4F4', 0.9, 0.5), seg=4); o_.rotation_euler = (0, math.pi / 2 + a, 0); COBWEB.append(o_)

# ===================================================================== SET F: KIDS ROOM (x=500)
SF = Vector((500, 0, 0))
room('sf', SF, 7.0, 6.0, 3.2, wall_m('wkid', 'wall_kid.png', 0.45, 0.1), tmat('sffl', TX + 'planks_light.png', 0.6, 0.06, box=0.5), hexm('sfce', '#FFF4D8', 0.9, 0.2))
TABLE_F = SF + Vector((0, 0.6, 0))
rbox('tablef', (1.8, 0.9, 0.06), TABLE_F + Vector((0, 0, 0.6)), hexm('tablem', '#E0B030', 0.6, 0.15), bev=0.02)
for sx in (-1, 1):
    for sy in (-1, 1): rbox('tl', (0.06, 0.06, 0.58), TABLE_F + Vector((sx * 0.8, sy * 0.38, 0.29)), hexm('tablem', '#E0B030'), bev=0.0)
CLOCK = SF + Vector((-1.5, 2.88, 2.2))
cylr('clk', 0.45, 0.08, CLOCK, hexm('clkm', '#FFFFFF', 0.6, 0.3), rot=(90, 0, 0)); cylr('clkr', 0.5, 0.06, CLOCK + Vector((0, 0.02, 0)), hexm('clkr', '#2F6FC0', 0.5, 0.15), rot=(90, 0, 0))
HAND_H = empty('handh', CLOCK + Vector((0, -0.1, 0))); rbox('hh', (0.04, 0.02, 0.24), (0, 0, 0.1), INKC, HAND_H, bev=0.0)
HAND_M = empty('handm', CLOCK + Vector((0, -0.11, 0))); rbox('hm', (0.03, 0.02, 0.36), (0, 0, 0.16), hexm('redh', '#C8202A', 0.6, 0.2), HAND_M, bev=0.0)
CALF = plane('calf', 0.5, 0.62, SF + Vector((1.4, 2.88, 2.0)), tmat('calfm', TX + 'cal_MON.png', 0.9, 0.4), None, (math.radians(90), 0, 0))
CALF_M = CALF.data.materials[0]
SF_L = plight('sfL', SF + Vector((0, -0.5, 2.8)), '#FFF0D8', 380, 2.0)
CALPAGES = [plane('calp', 0.4, 0.5, PARK, tmat('calpm', TX + 'cal_WEEK.png', 0.9, 0.4)) for k in range(8)]

# ===================================================================== SET G: ROAD ACROSS AMERICA (x=600), the road runs along +Y
SG = Vector((600, 0, 0))
rbox('sgsand', (120, 400, 0.2), SG + Vector((0, 150, -0.1)), tmat('sandm', TX + 'sand.png', 0.9, 0.08, box=0.08), bev=0.0)
for k in range(10): plane('road', 8, 40, SG + Vector((0, -20 + 40 * k, 0.02)), tmat('roadm', TX + 'road.png', 0.8, 0.08))
DESERT = plane('desert', 300, 70, SG + Vector((0, 260, 26)), tmat('desm', TX + 'desert.png', 0.9, 1.1), None, (math.radians(90), 0, 0))
for s in (-1, 1): plane('dside', 400, 60, SG + Vector((s * 70, 150, 22)), tmat('desm', TX + 'desert.png', 0.9, 1.1), None, (math.radians(90), 0, math.radians(-s * 90)))
CACTI = []
_rc = random.Random(5)
for k in range(30):
    x = _rc.choice((-1, 1)) * _rc.uniform(6, 22); y = _rc.uniform(-10, 240); h = _rc.uniform(1.6, 3.2)
    cm = hexm('cactm', '#3E8A3A', 0.7, 0.12); b0 = SG + Vector((x, y, 0))
    t_ = cylr('cact', 0.28, h, b0, cm, r2=0.24); cap = ball('cactt', 0.24, b0 + Vector((0, 0, h)), cm); parts = [t_, cap]
    for sx in (-1, 1):
        if _rc.random() < 0.7:
            z = h * _rc.uniform(0.35, 0.6); a = cylr('cacta', 0.16, 0.5, b0 + Vector((sx * 0.35, 0, z)), cm); a2 = ball('cacte', 0.16, b0 + Vector((sx * 0.35, 0, z + 0.5)), cm)
            a3 = rbox('cactj', (0.4, 0.26, 0.26), b0 + Vector((sx * 0.2, 0, z)), cm, bev=0.1); parts += [a, a2, a3]
    for o_ in parts: add_ink(o_, 0.02)
for y in (30, 110, 190):
    cylr('rspost', 0.08, 3.0, SG + Vector((5.2, y, 0)), STEEL); sign_plane('rsign', 'sign_road.png', 2.4, 0.6, SG + Vector((5.2, y - 0.1, 3.0)), 180, emit=0.5)
CAR = empty('car', PARK)
_cb = hexm('carm', '#2FB0B0', 0.35, 0.18); _cw = hexm('carw', '#F4F2EA', 0.4, 0.2)
rbox('carb', (1.9, 4.4, 0.7), (0, 0, 0.75), _cb, CAR, bev=0.22)
rbox('carc', (1.6, 2.0, 0.65), (0, 0.15, 1.35), _cb, CAR, bev=0.18)
for (sz, p) in [((1.45, 0.06, 0.45), (0, -0.88, 1.38)), ((1.45, 0.06, 0.45), (0, 1.17, 1.38)), ((0.06, 1.7, 0.42), (-0.81, 0.15, 1.38)), ((0.06, 1.7, 0.42), (0.81, 0.15, 1.38))]:
    rbox('carwin', sz, p, hexm('cwin', '#9FD8F0', 0.1, 0.5), CAR, bev=0.03)
rbox('carstripe', (1.92, 4.0, 0.12), (0, 0, 0.75), _cw, CAR, bev=0.04)
for sx in (-1, 1):
    for sy in (-1, 1):
        w_ = cylr('wheel', 0.38, 0.3, (sx * 0.88, sy * 1.4, 0.38), INKC, CAR, rot=(0, 90, 0)); w_.location.x -= 0.15 * sx
        cylr('hub', 0.16, 0.32, (sx * 0.88, sy * 1.4, 0.38), _cw, CAR, rot=(0, 90, 0)).location.x -= 0.16 * sx
    ball('hl', 0.14, (sx * 0.62, -2.18, 0.85), GLOW('hlm', '#FFF6C0', 3.0), (1, 0.4, 1), CAR); ball('tl', 0.1, (sx * 0.66, 2.2, 0.85), GLOW('tlm', '#FF3A3A', 3.0), (1, 0.4, 1), CAR)
TRUNK_LID = empty('trunklid', (0, 1.55, 1.1), CAR); rbox('tlid', (1.7, 0.9, 0.08), (0, 0.42, 0), _cb, TRUNK_LID, bev=0.03)
for o_ in [c for c in CAR.children_recursive if c.type == 'MESH']: add_ink(o_, 0.02)
SG_L = plight('sgL', PARK, '#FFE6C0', 0, 1.0)

# ===================================================================== SET H: GRANDDAUGHTER'S PORCH (x=700)
SH_ = Vector((700, 0, 0))
rbox('shg', (60, 60, 0.2), SH_ + Vector((0, 0, -0.1)), hexm('lawn', '#5EB04A', 0.9, 0.1), bev=0.0)
rbox('shpath', (1.6, 8, 0.02), SH_ + Vector((0, -3, 0.01)), tmat('sidew', TX + 'sidewalk.png', 0.6, 0.06, box=0.25), bev=0.0)
HOUSE = SH_ + Vector((0, 3, 0))
rbox('house', (12, 6, 5.2), HOUSE + Vector((0, 3, 2.6)), tmat('housem', TX + 'facade_house.png', 0.8, 0.12, box=0.2), bev=0.0)
wedge('hroof', 12.6, 7.0, 2.6, HOUSE + Vector((0, 3, 5.2)), hexm('roofm', '#C8502A', 0.7, 0.1))
rbox('porch', (5, 2.4, 0.3), HOUSE + Vector((0, -1.2, 0.15)), tmat('porchm', TX + 'planks_light.png', 0.6, 0.06, box=0.5), bev=0.02)
for x in (-2.3, 2.3): cylr('pcol', 0.1, 2.8, HOUSE + Vector((x, -2.2, 0.3)), WHITE)
rbox('proof', (5.4, 2.6, 0.15), HOUSE + Vector((0, -1.2, 3.15)), WHITE, bev=0.02)
HDOOR_H = HOUSE + Vector((0, -0.02, 0.3))
H_DOOR = empty('hdoor', HDOOR_H + Vector((-0.55, 0, 0))); rbox('hdw', (1.1, 0.08, 2.2), (0.55, 0, 1.1), hexm('hdoorm', '#C8202A', 0.5, 0.12), H_DOOR, bev=0.03)
ball('hknob', 0.05, (0.95, -0.08, 1.05), GOLD, parent=H_DOOR)
plane('hdark', 1.1, 2.2, HDOOR_H + Vector((0, 0.03, 1.1)), hexm('hdk', '#3A2418', 0.9, 0.05), None, (math.radians(90), 0, 0))
for x in (-1.8, 1.8):
    cylr('fpot', 0.25, 0.4, HOUSE + Vector((x, -1.6, 0.3)), hexm('potm', '#C9572B', 0.6, 0.1), r2=0.3)
    for k in range(5): ball('flw', 0.1, HOUSE + Vector((x + 0.15 * math.cos(k * 1.3), -1.6 + 0.15 * math.sin(k * 1.3), 0.85 + 0.05 * k % 2)), hexm('flw%d' % (k % 3), ['#FF4A7A', '#FFC93A', '#FFFFFF'][k % 3], 0.6, 0.3))
plane('shsky', 90, 40, SH_ + Vector((0, 30, 14)), tmat('skyd', TX + 'sky_day.png', 0.9, 1.2), None, (math.radians(90), 0, 0))
CAR_H = SH_ + Vector((5.5, -5.5, 0))

# ===================================================================== SET I: BRAIN LAB (x=800)
SI = Vector((800, 0, 0))
room('si', SI, 8.0, 6.0, 3.4, wall_m('tilew', 'tile_white.png', 0.6, 0.12), tmat('sifl', TX + 'check.png', 0.4, 0.06, box=0.4), hexm('sice', '#F4F6F8', 0.9, 0.15))
BENCH = SI + Vector((0, 0.8, 0))
rbox('bench', (3.4, 1.0, 0.08), BENCH + Vector((0, 0, 0.9)), hexm('benchm', '#2A3A4A', 0.4, 0.1), bev=0.02)
for sx in (-1, 1): rbox('bped', (0.9, 0.95, 0.86), BENCH + Vector((sx * 1.2, 0, 0.43)), WHITE, bev=0.02)
SCALE = empty('scale', BENCH + Vector((0.4, 0, 0.94)))
cylr('scb', 0.25, 0.06, (0, 0, 0), GOLD, SCALE); cylr('scp', 0.04, 0.8, (0, 0, 0.06), GOLD, SCALE)
BEAM = empty('beam', (0, 0, 0.88), SCALE); rbox('beamb', (1.3, 0.06, 0.06), (0, 0, 0), GOLD, BEAM, bev=0.01)
PANS = []
for sx in (-1, 1):
    pe = empty('pan', (sx * 0.6, 0, 0), BEAM)
    for k in range(3): c_ = cylr('pstr', 0.006, 0.45, (0.18 * math.cos(k * 2.1), 0.18 * math.sin(k * 2.1), -0.45), GOLD, pe, seg=4)
    cylr('pdish', 0.24, 0.05, (0, 0, -0.48), GOLD, pe, r2=0.3); PANS.append(pe)
LABS = [sign_plane('labn', 'lab_ein.png', 0.6, 0.2, (0, 0, 0), parent=None, emit=0.5), sign_plane('labn2', 'lab_normal.png', 0.6, 0.2, (0, 0, 0), parent=None, emit=0.5)]
MICRO = BENCH + Vector((-1.2, 0.1, 0.94))
cylr('mib', 0.14, 0.05, MICRO, INKC); cylr('mia', 0.04, 0.4, MICRO + Vector((0, 0.08, 0.05)), hexm('mim', '#3A4450', 0.4, 0.12))
cylr('mit', 0.05, 0.3, MICRO + Vector((0, -0.02, 0.32)), hexm('mim', '#3A4450'), rot=(-25, 0, 0)); rbox('mis', (0.2, 0.18, 0.02), MICRO + Vector((0, -0.05, 0.2)), STEEL, bev=0.0)
sign_plane('lsign', 'sign_lab.png', 2.0, 0.65, SI + Vector((0, 2.88, 2.6)))
SI_L = plight('siL', SI + Vector((0, -0.5, 3.0)), '#F0F8FF', 480, 2.0); SI_F = plight('siF', BENCH + Vector((0.4, -1.4, 2.0)), '#FFFFFF', 160, 1.0)

# ===================================================================== SET J: MUSEUM (x=900) dark room, lit glass case + portrait
SJ = Vector((900, 0, 0))
room('sj', SJ, 10.0, 8.0, 4.0, wall_m('wmus', 'wall_grand.png', 0.5, 0.04), tmat('sjfl', TX + 'planks.png', 0.5, 0.04, box=0.5), hexm('sjce', '#2A2A30'))
CASE = SJ + Vector((0, 1.8, 0))
rbox('casep', (2.4, 1.0, 0.9), CASE + Vector((0, 0, 0.45)), hexm('casem', '#3A2418', 0.6, 0.08), bev=0.03)
plane('slides', 2.1, 0.8, CASE + Vector((0, 0, 0.92)), tmat('slidem', TX + 'slides.png', 0.6, 1.0))
rbox('caseg', (2.3, 0.95, 0.7), CASE + Vector((0, 0, 1.27)), GLASS, bev=0.01)
framed('jportrait', 'portrait_ein.png', SJ + Vector((0, 3.86, 2.6)), 1.2, 1.6, 0, 0.14, emit=0.5)
sign_plane('jsign', 'sign_museum.png', 3.6, 0.9, SJ + Vector((0, 3.86, 3.6)), emit=0.5)
SJ_L = plight('sjL', CASE + Vector((0, 0, 2.6)), '#FFF0D0', 380, 0.4); SJ_F = plight('sjF', SJ + Vector((0, -1, 3.2)), '#B8A0FF', 220, 2.0)
SJ_P = plight('sjP', SJ + Vector((0, 2.8, 3.4)), '#FFE6C0', 160, 0.4)

# ===================================================================== SET K: STAGE FINALE (x=1000)
SK = Vector((1000, 0, 0))
rbox('skfloor', (16, 12, 0.2), SK + Vector((0, 0, -0.1)), hexm('skfl', '#1A1420', 0.6, 0.04), bev=0.0)
rbox('stage', (9, 4, 0.8), SK + Vector((0, 2.5, 0.4)), tmat('stagem', TX + 'planks.png', 0.5, 0.06, box=0.5), bev=0.03)
plane('curt', 14, 8, SK + Vector((0, 4.6, 4)), tmat('curtm', TX + 'curtain.png', 0.9, 0.35), None, (math.radians(90), 0, 0))
PODS = []
for k, (x, png, col) in enumerate([(-1.8, 'sign_einstein.png', '#E0B030'), (1.8, 'sign_harvey.png', '#C8202A')]):
    p = SK + Vector((x, 2.0, 0.8))
    rbox('pod', (1.0, 0.7, 1.0), p + Vector((0, 0, 0.5)), hexm('podm%d' % k, col, 0.5, 0.2), bev=0.04)
    sign_plane('pods', png, 2.2, 0.55, p + Vector((0, -0.2, 3.0)), emit=0.9); PODS.append(p)
SPOTS = [plight('spot', SK + Vector((x, 0.5, 4.8)), '#FFF0D0', 700, 0.3) for x in (-1.8, 1.8)]
SK_F = plight('skF', SK + Vector((0, -4, 3)), '#8A6CFF', 300, 2.5)
CONF = [rbox('conf', (0.06, 0.06, 0.005), PARK, hexm('conf%d' % (k % 5), ['#FF4A7A', '#FFC93A', '#2F8FE0', '#3EB04A', '#FFFFFF'][k % 5], 0.6, 0.5), bev=0.0) for k in range(40)]
# ===================================================================== CAST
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
def wild_hair(C, col='#F4F4F2'):
    """Einstein: big white puffs around the back/sides/top (the face stays clear)"""
    R = C.R; hm = soft_mat(C.key + '_wild', col, 0.9, 0.1, 0.25); parts = []; rr = random.Random(3)
    for k in range(16):
        a = math.radians(-115 + 230 * k / 15)                 # around the head from left over the back to right
        for ring, (el, rad) in enumerate([(0.15, 1.0), (0.65, 0.82)]):
            x = math.sin(a) * rad; y = math.cos(a) * rad * 0.95; z = el
            if y < -0.35 and ring == 0: continue
            b = ball(C.key + '_puff', R * rr.uniform(0.36, 0.5), (x * R * 1.08, y * R * 1.0 + R * 0.1, z * R + R * 0.15), hm, (1, 1, 0.9), C.headr, seg=12)
            parts.append(b)
    for k in range(5): parts.append(ball(C.key + '_puff', R * 0.45, (R * (-0.6 + 0.3 * k), R * 0.25, R * 0.95), hm, (1, 1, 0.8), C.headr, seg=12))
    for o in parts: lump(o, R * 0.12, R * 0.6)
    bpy.context.view_layer.update()
    for o in parts: add_ink(o, R * 0.04)
    C.parts += parts
def KC(key, atlas, cloth, **kw): return KChar(key, FC + atlas + '_atlas.png', PARK, cloth_tex=FC + cloth + '.png', **kw)
EIN = KC('ein', 'ein', 'ein_c', H=1.5, skin='#F0BE88', sleeve='#8A7A6A', legc='#5A4A3A', girth=1.12, belly=0.25, hair='fringe', hairc='#F4F4F2', expr='happy'); wild_hair(EIN)
EINB = KC('einb', 'ein', 'ein_gown', H=1.5, skin='#F0BE88', sleeve='skin', legc='#A8D0E8', girth=1.12, hair='fringe', hairc='#F4F4F2', expr='sleep'); wild_hair(EINB)
HAR = KC('har', 'har', 'har_c', H=1.72, sleeve='#F4F6F8', legc='#3A3A44', hair='cap', hairc='#3A2418', expr='smug'); glasses(HAR); bowtie(HAR)
HARO = KC('haro', 'haro', 'haro_c', H=1.66, sleeve='#8A5A3A', legc='#5A4A3A', girth=1.05, hair='fringe', hairc='#E8E8E8', expr='happy'); glasses(HARO); bowtie(HARO, '#2F6FC0')
SON = KC('son', 'son', 'son_c', H=1.72, sleeve='#6A4A2E', legc='#4A3220', hair='cap', hairc='#2A1A10', expr='angry')
BOSS = KC('boss', 'boss', 'boss_c', H=1.6, sleeve='#24305A', legc='#1A2244', girth=1.3, belly=0.6, hair='fringe', hairc='#9A9A9A', expr='angry')
REP = KC('rep', 'rep', 'rep_c', H=1.66, sleeve='#C8A870', legc='#4A3A2A', hair='cap', hairc='#6A3A1E', expr='grin'); hat(REP, 'fedora', '#5A4A3A')
KID = KC('kid', 'kid', 'kid_c', H=1.05, sleeve='skin', legc='#2F6FC0', hair='cap', hairc='#B8762A', head_k=1.15, expr='happy')
FRIEND = KC('friend', 'friend', 'friend_c', H=1.05, sleeve='skin', legc='#3A3A44', hair='cap', hairc='#1A1414', head_k=1.15, expr='happy')
FRIENDO = KC('friendo', 'friendo', 'friend_c', H=1.05, sleeve='skin', legc='#3A3A44', hair='fringe', hairc='#F4F4F2', head_k=1.15, beard='long', expr='angry')
GRAND = KC('grand', 'grand', 'grand_c', H=1.55, sleeve='#7A3FA0', legc='skin' if False else '#F0BE78', skirt=0.25, hair='cap', hairc='#8A5A3A', expr='neutral'); glasses(GRAND, '#7A3FA0')
SCI = KC('sci', 'sci', 'sci_c', H=1.58, sleeve='#F4F6F8', legc='#3A3A44', skirt=0.15, hair='cap', hairc='#C8762A', expr='neutral'); glasses(SCI)
SCI2 = KC('sci2', 'sci2', 'sci_c', H=1.68, sleeve='#F4F6F8', legc='#2A2A30', girth=1.1, hair='cap', hairc='#1A1414', expr='neutral')
ALLC = [EIN, EINB, HAR, HARO, SON, BOSS, REP, KID, FRIEND, FRIENDO, GRAND, SCI, SCI2]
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
MOVABLE = [BRAIN, BRAIN_SM, BRAIN_N, BRAIN_GLOW, BIGJAR, CRATE, CR_LID, COOLER, NEWSBIG, NEWS2, KNIFE, PENCIL, SHEET, CHALK, FIRED, BOX_H, CAR, SG_L] + JARS + NEWS + SPARK + SWEAT + DUSTP + STEAM + QMARK + CALPAGES + CONF + LABS
def hide_all():
    for C in ALLC: C.root.location = PARK
    for o in MOVABLE: o.location = PARK
    crowd_place([])
