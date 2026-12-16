# ===================================================================== K13 sets + cast (appended after world_base.py)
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

# ===================================================================== SET 1: LOUVRE GALLERY (origin) 18 x 12 x 6.5
LV = Vector((0, 0, 0)); LW, LD, LH = 18.0, 12.0, 6.5
WRED = wall_m('wred', 'wall_red.png', 0.5, 0.05); PARQ = tmat('parq', TX + 'parquet.png', 0.45, 0.05, box=0.32)
room('lv', LV, LW, LD, LH, WRED, PARQ, hexm('lvceil', '#E8D8B0', 0.9, 0.12), base_m=GOLD)
# coffered gold ceiling beams + skylight glow
for k in range(-3, 4): rbox('lvbeam', (0.25, LD, 0.3), LV + Vector((k * 2.6, 0, LH - 0.15)), GOLD, bev=0.02)
SKY_L = plight('lvsky', LV + Vector((0, 0, LH - 0.6)), '#FFE6C0', 900, 3.0)
CHANDS = [chandelier(LV + Vector((x, 0.5, 4.8))) for x in (-5.5, 0.0, 5.5)]
# paintings on the back and side walls (big, bright) — Mona is small, in the dark corner (back wall, right)
PAINTS = []
for (png, x, w, h) in [('paint_1.png', -6.2, 2.6, 1.9), ('paint_4.png', -2.4, 1.8, 2.4), ('paint_2.png', 1.4, 2.4, 1.8)]:
    PAINTS.append(framed('pt', png, LV + Vector((x, LD / 2 - 0.16, 2.7)), w, h, 0, 0.18))
for (png, y, w, h) in [('paint_3.png', -2.5, 2.0, 1.5), ('paint_1.png', 2.0, 2.2, 1.6)]:
    PAINTS.append(framed('ptl', png, LV + Vector((-LW / 2 + 0.16, y, 2.7)), w, h, -90, 0.16))
    PAINTS.append(framed('ptr', png.replace('1', '2'), LV + Vector((LW / 2 - 0.16, y - 1.0, 2.7)), w, h, 90, 0.16))
MONA_WALL = LV + Vector((6.6, LD / 2 - 0.16, 1.75))
MW, MH = 0.62, 0.93
MONA, CANV, FRAME = framed('mona', 'mona_smile.png', MONA_WALL, MW, MH, 0, 0.1, emit=0.55)
FRAME_E = empty('frameE', MONA_WALL); FRAME_E.rotation_euler = (0, 0, 0)
for f_ in FRAME: f_.parent = FRAME_E
MONA_M = CANV.data.materials[0]
def texswap(m, path): m.node_tree.nodes['Image Texture'].image = img(path)
def mona_face(e): texswap(MONA_M, TX + 'mona_%s.png' % e)
# glass box (Vincenzo built it)
_gm = bpy.data.materials.new('glass'); _gm.use_nodes = True; _gb = _gm.node_tree.nodes['Principled BSDF']
_gb.inputs['Base Color'].default_value = (0.8, 0.95, 1.0, 1); _gb.inputs['Alpha'].default_value = 0.16; _gb.inputs['Roughness'].default_value = 0.05
try: _gm.surface_render_method = 'BLENDED'
except Exception: pass
GLASSBOX = rbox('glassbox', (MW + 0.4, 0.24, MH + 0.4), MONA_WALL + Vector((0, -0.12, 0)), _gm, bev=0.01)
# empty-wall evidence: pale patch + 4 iron hooks
PATCH = plane('patch', MW + 0.3, MH + 0.3, MONA_WALL + Vector((0, -0.005, 0)), hexm('patchm', '#D88A80', 0.9, 0.12), None, (math.radians(90), 0, 0))
HOOKS = [ball('hook', 0.035, MONA_WALL + Vector((sx * (MW / 2 + 0.05), -0.04, sz * (MH / 2 + 0.05))), INKC) for sx in (-1, 1) for sz in (-1, 1)]
CORNER_L = plight('cornerL', MONA_WALL + Vector((0, -1.4, 0.6)), '#FFD8A0', 0, 0.5)
# museum dressing: velvet benches, rope stanchions, banner, statues on plinths, palm pots
VELV = hexm('velv', '#9D0D3A', 0.9, 0.1)
for x in (-4.0, 0.5):
    rbox('bench', (2.4, 0.7, 0.42), LV + Vector((x, -0.6, 0.3)), VELV, bev=0.08)
    for s in (-1, 1): cylr('bleg', 0.05, 0.12, LV + Vector((x + s * 1.0, -0.6, 0)), GOLD)
STAN = []
for x in (-7.4, -4.4, -1.4, 1.6):
    p = LV + Vector((x, LD / 2 - 1.3, 0)); cylr('stan', 0.05, 0.95, p, GOLD); ball('stanb', 0.08, p + Vector((0, 0, 0.98)), GOLD); STAN.append(p)
for a, b in zip(STAN[:-1], STAN[1:]):
    m = (a + b) / 2 + Vector((0, 0, 0.72)); r_ = rbox('rope', ((b - a).length, 0.06, 0.06), m, VELV, bev=0.02)
for (x, y) in [(-8.0, -4.6), (8.0, -4.6)]:
    rbox('plinth', (0.9, 0.9, 1.1), LV + Vector((x, y, 0.55)), hexm('marb', '#F2EEE6', 0.4, 0.15), bev=0.04)
    b_ = ball('bust', 0.32, LV + Vector((x, y, 1.45)), hexm('marb', '#F2EEE6', 0.4, 0.15), (1, 0.9, 1.2)); add_ink(b_, 0.02)
    cylr('bustb', 0.22, 0.3, LV + Vector((x, y, 1.1)), hexm('marb', '#F2EEE6', 0.4, 0.15), r2=0.12)
for (x, y) in [(-8.2, 4.8), (4.2, 4.9)]:
    cylr('pot', 0.3, 0.6, LV + Vector((x, y, 0)), hexm('potm', '#C9572B', 0.6, 0.1), r2=0.38)
    for k in range(7):
        a = k * 0.9; lf = ball('palm', 0.5, LV + Vector((x + 0.45 * math.cos(a), y + 0.45 * math.sin(a), 1.2 + 0.1 * (k % 3))), hexm('palmm', '#3E9A4A', 0.7, 0.12), (1.0, 0.25, 0.12))
        lf.rotation_euler = (0, math.radians(-30), a)
SIGN_LV = plane('signlv', 4.2, 1.05, LV + Vector((0, -LD / 2 + 0.12, 5.3)), tmat('signlvm', TX + 'sign_louvre.png', 0.7, 0.3), None, (math.radians(90), 0, math.radians(180)))
# camera flash prop (guards: "being photographed") — big wooden box camera on a tripod
PHOTOCAM = empty('photocam', PARK)
rbox('pcbox', (0.42, 0.5, 0.4), (0, 0, 1.5), hexm('pcw', '#6A3A1E', 0.6, 0.1), PHOTOCAM, bev=0.03)
cylr('pclens', 0.11, 0.18, (0, -0.25, 1.5), INKC, PHOTOCAM, rot=(90, 0, 0))
for k in range(3): l_ = cylr('pcleg', 0.025, 1.5, (0, 0, 0), hexm('pcw', '#6A3A1E'), PHOTOCAM); l_.location = (0.3 * math.cos(k * 2.1), 0.3 * math.sin(k * 2.1), 0); l_.rotation_euler = (math.radians(12) * math.sin(k * 2.1), -math.radians(12) * math.cos(k * 2.1), 0)
FLASH = ball('flash', 0.25, PARK, GLOW('flashm', '#FFFFFF', 30.0)); FLASHL = plight('flashL', PARK, '#FFFFFF', 0, 0.3)

# ===================================================================== SET 2: CLOSET (x=100) 3 x 2.6 x 3, night, a line of light under the door
CL = Vector((100, 0, 0))
room('cl', CL, 3.0, 2.6, 3.0, wall_m('cldk', 'planks_dark.png', 0.5, 0.03), tmat('clfl', TX + 'planks.png', 0.8, 0.03, box=0.5), hexm('clce', '#3A2418'))
CL_DOOR = rbox('cldoor', (1.0, 0.08, 2.1), CL + Vector((0.6, -1.26, 1.05)), hexm('cldm', '#6A3A1E', 0.7, 0.05), bev=0.02)
CL_GAP = rbox('clgap', (1.0, 0.1, 0.04), CL + Vector((0.6, -1.25, 0.02)), GLOW('gapm', '#FFD27A', 8.0), bev=0.0)
CL_L = plight('clL', CL + Vector((0.6, -0.9, 0.2)), '#FFC070', 40, 0.3)
CL_MOON = plight('clM', CL + Vector((-0.6, 0.2, 2.6)), '#8A6CFF', 25, 0.5)
for k, (x, c_) in enumerate([(-1.1, '#C8343A'), (-0.7, '#2F6FC0')]):
    cylr('bucket', 0.2, 0.32, CL + Vector((x, 0.8, 0)), hexm('bk%d' % k, c_, 0.6, 0.1), r2=0.24)
for k in range(3):
    br = cylr('broom', 0.025, 1.5, CL + Vector((1.2 - 0.18 * k, 1.1, 0.2)), hexm('brw', '#C8955A', 0.7, 0.1)); br.rotation_euler = (math.radians(-12), math.radians(8 * k - 8), 0)
    bh = rbox('broomh', (0.35, 0.1, 0.3), CL + Vector((1.2 - 0.18 * k, 1.16, 0.15)), hexm('brh', '#E0B030', 0.9, 0.1), bev=0.03)
rbox('clshelf', (2.6, 0.4, 0.06), CL + Vector((0, 1.05, 2.0)), hexm('shm', '#8A5228', 0.7, 0.05))
for k in range(5): rbox('jar', (0.18, 0.18, 0.28), CL + Vector((-1.0 + 0.45 * k, 1.05, 2.17)), hexm('jar%d' % (k % 3), ['#3E9A4A', '#E0B030', '#9D0D3A'][k % 3], 0.4, 0.15), bev=0.03)
SMOCK_HANG = rbox('smockh', (0.6, 0.08, 1.0), CL + Vector((-1.35, 0.3, 1.6)), hexm('smh', '#F4F4EE', 0.9, 0.12), rot=(0, 0, 90), bev=0.06)

# ===================================================================== SET 3: STAIRWELL (x=200) stone, steps down to a glass door
ST = Vector((200, 0, 0))
STN = wall_m('stn', 'stone.png', 0.45, 0.06)
room('st', ST, 6.0, 9.0, 8.0, STN, STN, hexm('stce', '#5A4A3A'))
STEPS = []
for k in range(14):   # steps go down from back (y=+3.5, z=3.4) to front (y=-2.4, z=0)
    z = 3.4 - k * 0.245; y = 3.5 - k * 0.42
    STEPS.append(rbox('step', (2.6, 0.44, 0.25), ST + Vector((-1.2, y, z - 0.12)), STN, bev=0.02))
rbox('stland', (2.6, 1.6, 0.25), ST + Vector((-1.2, 4.0, 3.28)), STN, bev=0.02)
for k in range(8): cylr('baluster', 0.04, 0.9, ST + Vector((0.12, 3.5 - k * 0.8, 3.4 - k * 0.47)), hexm('irn', '#2A2A30', 0.5, 0.05))
RAIL = rbox('rail', (0.08, 7.6, 0.08), ST + Vector((0.12, 0.6, 3.9 - 1.75)), hexm('railm', '#6A3A1E', 0.5, 0.1)); RAIL.rotation_euler = (math.atan2(3.4, 5.9), 0, 0)
ST_DOOR_P = ST + Vector((1.4, -4.26, 0))
plane('stday', 1.2, 2.4, ST_DOOR_P + Vector((0, -0.08, 1.2)), GLOW('stdaym', '#FFF2D0', 4.0), None, (math.radians(90), 0, 0))
ST_DOOR = empty('stdoor', ST_DOOR_P)      # hinge at the left edge (x - 0.6)
_dw = rbox('stdw', (1.2, 0.1, 2.4), (0.6, 0, 1.2), hexm('stdm', '#3E6A4A', 0.6, 0.08), ST_DOOR, bev=0.03)
plane('stdg', 0.8, 1.0, (0.6, -0.06, 1.6), GLOW('stdgm', '#FFE6A8', 3.0), ST_DOOR, (math.radians(90), 0, 0))
ball('stknob', 0.06, (1.05, -0.1, 1.1), GOLD, parent=ST_DOOR)
ST_DOOR.location = ST_DOOR_P + Vector((-0.6, 0, 0))
ST_DAY = plight('stday', ST_DOOR_P + Vector((0, -1.2, 2.0)), '#FFE6C0', 0, 1.0)
for (x, y, z) in [(-2.8, 1.0, 4.6), (2.8, -2.0, 2.6)]:
    ball('sconce', 0.12, ST + Vector((x, y, z)), FLM, (0.7, 0.7, 1.3)); plight('stsc', ST + Vector((x * 0.9, y, z)), '#FFB050', 90, 0.2)
FRAME_FALL = empty('framefall', PARK)    # thrown frame (copy of the gold frame)
for (sz, p) in [((MW + 0.2, 0.1, 0.1), (0, 0, MH / 2 + 0.05)), ((MW + 0.2, 0.1, 0.1), (0, 0, -MH / 2 - 0.05)), ((0.1, 0.1, MH), (-MW / 2 - 0.05, 0, 0)), ((0.1, 0.1, MH), (MW / 2 + 0.05, 0, 0))]:
    rbox('ffr', sz, p, GOLD, FRAME_FALL, bev=0.02)
CARRY = empty('carry', PARK)             # the canvas Vincenzo carries (plane + thin back)
plane('carrycv', MW, MH, (0, -0.02, 0), MONA_M, CARRY, (math.radians(90), 0, 0)); rbox('carryb', (MW, 0.03, MH), (0, 0.0, 0), hexm('cbk', '#8A6A3A'), CARRY, bev=0.0)

# ===================================================================== SET 4: PARIS STREET AT NIGHT (x=300) + station platform with a train
PA = Vector((300, 0, 0))
COB = tmat('cob', TX + 'cobble.png', 0.5, 0.04, box=0.35)
rbox('pa_ground', (40, 60, 0.2), PA + Vector((0, 0, -0.1)), COB, bev=0.0)
FAC = wall_m('facn', 'facade_night.png', 0.16, 0.25)
ROOF = tmat('roofm', TX + 'roof.png', 0.5, 0.06, box=0.5)
for s in (-1, 1):
    for k in range(5):
        c = PA + Vector((s * 6.5, -16 + k * 8.2, 0)); h = 9.5 + (k % 2) * 1.5
        rbox('pab', (3.0, 8.0, h), c + Vector((s * 1.5, 0, h / 2)), FAC, bev=0.0)
        wd = wedge('par', 8.0, 4.0, 2.4, c + Vector((s * 1.5, 0, h)), ROOF, rot=90); wd.scale = (1, 0.75, 1)
        rbox('awn', (0.9, 6.0, 0.12), c + Vector((-s * 0.45, 0, 3.0)), hexm('awn%d' % (k % 3), ['#C8343A', '#2F6FC0', '#E0B030'][k % 3], 0.8, 0.15), rot=(0, s * 14, 0))
PA_LAMPS = [lamp_post(PA + Vector((s * 4.6, y, 0))) for s in (-1, 1) for y in (-12, -2, 8)]
SKYLINE = plane('skyline', 70, 35, PA + Vector((0, 34, 15)), tmat('skym', TX + 'skyline.png', 0.9, 1.0), None, (math.radians(90), 0, 0))
MOON = ball('moon', 3.0, PA + Vector((-12, 60, 28)), GLOW('moonm', '#FFF4D0', 2.5))
STARS = [ball('star', 0.12, PA + Vector((random.Random(k).uniform(-30, 30), 58, random.Random(k + 99).uniform(16, 34))), GLOW('starm', '#FFFFFF', 4.0), seg=6) for k in range(40)]
# kiosk with newspapers
KIOSK = PA + Vector((-3.0, 2.0, 0))
cylr('kiosk', 0.9, 2.6, KIOSK, hexm('kgreen', '#2E6A3A', 0.6, 0.12)); cylr('kroof', 1.15, 0.6, KIOSK + Vector((0, 0, 2.6)), hexm('kgreen', '#2E6A3A'), r2=0.1)
for k in range(6):
    p_ = plane('kpaper', 0.55, 0.72, KIOSK + Vector((0.92 * math.cos(-1.2 - k * 0.42), 0.92 * math.sin(-1.2 - k * 0.42), 1.3 + 0.0 * k)), tmat('newsm', TX + 'news.png', 0.9, 0.4), None, (math.radians(90), 0, -1.2 - k * 0.42 + math.pi / 2 + math.pi))
NEWS = [plane('news', 0.42, 0.56, PARK, tmat('newsm', TX + 'news.png', 0.9, 0.4)) for k in range(14)]
# train at the end of the street (station: platform + sign + clock)
TR0 = PA + Vector((0, 20, 0))
rbox('platform', (24, 4.0, 0.6), TR0 + Vector((0, -2.6, 0.3)), STN, bev=0.03)
TRAIN = rbox('train', (22, 3.0, 3.4), TR0 + Vector((0, 1.0, 2.0)), tmat('trainm', TX + 'train.png', 0.6, 0.2), bev=0.1)
rbox('trroof', (22, 3.2, 0.3), TR0 + Vector((0, 1.0, 3.85)), hexm('trr', '#1E3A22', 0.6, 0.1), bev=0.1)
for k in range(8): cylr('wheel', 0.45, 0.2, TR0 + Vector((-9 + k * 2.6, -0.55, 0.45)), INKC, rot=(90, 0, 0))
plane('signgare', 5.0, 1.25, TR0 + Vector((0, -4.2, 4.6)), tmat('garem', TX + 'sign_gare.png', 0.7, 0.4), None, (math.radians(90), 0, 0))
for x in (-8, 8): cylr('gpost', 0.12, 4.6, TR0 + Vector((x, -4.0, 0)), hexm('irn', '#2A2A30'))
TR_L = [plight('trL', TR0 + Vector((x, -2.0, 3.6)), '#FFC070', 220, 0.4) for x in (-6, 0, 6)]
STEAM = [ball('steam', 0.6, PARK, hexm('steamm', '#E8E4F0', 1.0, 0.5)) for k in range(10)]

# ===================================================================== SET 5: POLICE OFFICE (x=400) brick, hanging lamp, desk, cell bars
PO = Vector((400, 0, 0))
room('po', PO, 8.0, 7.0, 4.2, wall_m('brk', 'brick.png', 0.5, 0.05), tmat('pofl', TX + 'planks.png', 0.7, 0.04, box=0.5), hexm('poce', '#3A2A22'))
DESK = PO + Vector((0, 0.6, 0))
rbox('desk', (2.6, 1.2, 0.12), DESK + Vector((0, 0, 0.82)), hexm('deskm', '#6A3A1E', 0.5, 0.08), bev=0.03)
for sx in (-1, 1):
    for sy in (-1, 1): rbox('dleg', (0.1, 0.1, 0.8), DESK + Vector((sx * 1.15, sy * 0.5, 0.4)), hexm('deskm', '#6A3A1E'), bev=0.0)
PO_LAMP = DESK + Vector((0, -0.2, 2.6))
cylr('pocord', 0.015, 1.4, PO_LAMP + Vector((0, 0, 0.2)), INKC); cylr('poshade', 0.45, 0.3, PO_LAMP, hexm('shade', '#2F6A3A', 0.5, 0.1), r2=0.1)
ball('pobulb', 0.12, PO_LAMP + Vector((0, 0, -0.02)), GLOW('pobm', '#FFE6A0', 8.0))
PO_L = plight('poL', PO_LAMP + Vector((0, 0, -0.3)), '#FFD08A', 320, 0.2)
for k in range(9): cylr('bar', 0.04, 4.2, PO + Vector((3.95, -3.0 + k * 0.35, 0)), hexm('irn', '#2A2A30'))
plane('posign', 2.4, 0.8, PO + Vector((0, 3.38, 3.2)), tmat('posm', TX + 'sign_police.png', 0.7, 0.4), None, (math.radians(90), 0, 0))
plane('powanted', 1.6, 0.4, PO + Vector((-2.8, 3.38, 2.2)), tmat('wantm', TX + 'sign_wanted.png', 0.8, 0.3), None, (math.radians(90), 0, 0))
PO_CHAIR = PO + Vector((0, -0.4, 0))
rbox('pochair', (0.6, 0.6, 0.08), PO_CHAIR + Vector((0, 0, 0.5)), hexm('chm', '#8A5228', 0.6, 0.08)); rbox('pochb', (0.6, 0.08, 0.7), PO_CHAIR + Vector((0, -0.3, 0.9)), hexm('chm', '#8A5228'))
SWEAT = [ball('sweat', 0.035, PARK, cmat('sweatm', '#BFE8FF', 0.1, 0.4), (0.8, 0.8, 1.3), seg=10) for k in range(6)]
for o_ in SWEAT: add_ink(o_, 0.006)
for k in range(5): rbox('file', (0.32, 0.42, 0.04), DESK + Vector((-0.8 + 0.12 * k, 0.2, 0.9 + 0.04 * k)), hexm('filem', '#E8D8B0', 0.9, 0.15), rot=(0, 0, 8 * k), bev=0.0)

# ===================================================================== SET 6/7: VINCENZO'S ROOM (x=500, night) and FLORENCE HOTEL (x=600, day)
def bedroom(c, wall_png, night, win_png=None):
    c = Vector(c)
    room('rm', c, 7.0, 6.0, 3.6, wall_m('w_' + wall_png, wall_png, 0.5, 0.06), tmat('rmfl', TX + 'planks_light.png', 0.6, 0.05, box=0.5), hexm('rmce', '#E8D8B0', 0.9, 0.1), base_m=hexm('skirt', '#6A3A1E'))
    rbox('bed', (1.4, 2.2, 0.5), c + Vector((-2.4, 1.6, 0.35)), hexm('bedm', '#F4EFE2', 0.9, 0.12), bev=0.12)
    rbox('bedb', (1.4, 0.12, 1.2), c + Vector((-2.4, 2.75, 0.6)), hexm('bedw', '#6A3A1E', 0.5, 0.08), bev=0.04)
    rbox('blanket', (1.45, 1.4, 0.12), c + Vector((-2.4, 1.2, 0.64)), hexm('blank' + wall_png, '#9D0D3A' if night else '#2F6FC0', 0.9, 0.12), bev=0.05)
    ball('pillow', 0.4, c + Vector((-2.4, 2.4, 0.72)), hexm('pilm', '#FFFFFF', 0.9, 0.2), (1.3, 0.6, 0.35))
    wx = c + Vector((1.2, 2.88, 1.9))
    plane('win', 1.4, 1.6, wx + Vector((0, 0.05, 0)), tmat('wv' + wall_png, TX + (win_png or 'skyline.png'), 0.9, 1.2) if not night else GLOW('wnight' + wall_png, '#3B20A1', 1.5), None, (math.radians(90), 0, 0))
    for (sz, p) in [((1.6, 0.12, 0.1), (0, 0, 0.85)), ((1.6, 0.12, 0.1), (0, 0, -0.85)), ((0.1, 0.12, 1.8), (-0.75, 0, 0)), ((0.1, 0.12, 1.8), (0.75, 0, 0)), ((0.06, 0.12, 1.6), (0, 0, 0))]:
        rbox('wfr', sz, wx + Vector(p), hexm('wfrm', '#F4EFE2', 0.6, 0.15), bev=0.01)
    for s in (-1, 1): rbox('curt', (0.5, 0.1, 2.2), wx + Vector((s * 1.0, -0.08, -0.1)), hexm('cur' + wall_png, '#C8343A' if night else '#3E9A4A', 0.9, 0.12), bev=0.08)
    rbox('table', (0.9, 0.7, 0.06), c + Vector((2.6, 0.6, 0.78)), hexm('tbw', '#8A5228', 0.6, 0.08))
    for sx in (-1, 1):
        for sy in (-1, 1): rbox('tleg', (0.06, 0.06, 0.76), c + Vector((2.6 + sx * 0.38, 0.6 + sy * 0.28, 0.38)), hexm('tbw', '#8A5228'), bev=0.0)
    return wx
RM = Vector((500, 0, 0)); HO = Vector((600, 0, 0))
RM_WIN = bedroom(RM, 'wall_green.png', True)
HO_WIN = bedroom(HO, 'wall_hotel.png', False, 'florence.png')
cylr('candle', 0.05, 0.25, RM + Vector((2.6, 0.6, 0.81)), hexm('candm', '#F4EFE2', 0.6, 0.2)); ball('cflame', 0.05, RM + Vector((2.6, 0.6, 1.12)), FLM, (0.7, 0.7, 1.4))
RM_L = plight('rmL', RM + Vector((2.4, 0.4, 1.4)), '#FFB050', 140, 0.2); RM_FILL = plight('rmF', RM + Vector((0, -1.5, 2.8)), '#8A6CFF', 120, 1.5)
HO_L = plight('hoL', HO + Vector((1.2, 1.8, 2.2)), '#FFE6C0', 520, 1.2); HO_FILL = plight('hoF', HO + Vector((-1, -1.5, 2.8)), '#FFD8A0', 160, 1.5)
CAL = plane('cal', 0.5, 0.62, RM + Vector((-0.6, 2.88, 1.9)), tmat('calm', TX + 'cal_1911.png', 0.9, 0.4), None, (math.radians(90), 0, 0))
CAL_M = CAL.data.materials[0]
plane('hosign', 2.4, 0.6, HO + Vector((-1.2, 2.88, 2.9)), tmat('hosm', TX + 'sign_hotel.png', 0.8, 0.35), None, (math.radians(90), 0, 0))
HO_DOOR_P = HO + Vector((3.38, -1.2, 0))
HO_DOOR = empty('hodoor', HO_DOOR_P); rbox('hodw', (0.1, 1.1, 2.3), (0, 0, 1.15), hexm('hodm', '#6A3A1E', 0.6, 0.08), HO_DOOR, bev=0.03)
ball('hoknob', 0.05, (-0.08, -0.4, 1.1), GOLD, parent=HO_DOOR)
# the trunk (lid hinged at the back), moved between the two rooms
TRUNK = empty('trunk', PARK)
TRM = tmat('trunkm', TX + 'trunk.png', 0.6, 0.08, box=0.9)
rbox('trbody', (1.2, 0.7, 0.6), (0, 0, 0.3), TRM, TRUNK, bev=0.04)
for sx in (-1, 1): rbox('trwall', (0.05, 0.7, 0.1), (sx * 0.575, 0, 0.65), TRM, TRUNK, bev=0.0)
for sy in (-1, 1): rbox('trwall', (1.2, 0.05, 0.1), (0, sy * 0.325, 0.65), TRM, TRUNK, bev=0.0)
TR_LID = empty('trlid', (0, 0.35, 0.7), TRUNK); rbox('trlidb', (1.22, 0.72, 0.18), (0, -0.36, 0.09), TRM, TR_LID, bev=0.05)
rbox('trinside', (1.1, 0.6, 0.02), (0, 0, 0.61), hexm('trin', '#3A2418', 0.9, 0.05), TRUNK, bev=0.0)
TR_CANV = plane('trcanv', 0.42, 0.55, (0, 0, 0.625), MONA_M, TRUNK)          # Mona lying in the trunk (face up)
TR_CANV.rotation_euler = (0, 0, 0)
SHOES = [ball('shoe', 0.14, PARK, hexm('shoem', '#3A2418', 0.6, 0.08), (1.6, 0.8, 0.6)) for k in range(2)]
SHIRTS = [rbox('shirt', (0.5, 0.06, 0.45), PARK, hexm('shirt%d' % k, ['#E8E0C8', '#C8B898', '#D8C8A8'][k], 0.9, 0.12), bev=0.08) for k in range(3)]
for o_ in SHOES + SHIRTS: add_ink(o_, 0.01)
FLIES = [ball('fly', 0.03, PARK, INKC, seg=6) for k in range(4)]
SPARK = [ball('spk', 0.05, PARK, GLOW('spkm', '#FFE27A', 6.0), seg=8) for k in range(16)]

# ===================================================================== SET 8: TOY ROOM (x=700) bright day
TY = Vector((700, 0, 0))
room('ty', TY, 7.0, 6.0, 3.4, wall_m('wtoy', 'wall_toy.png', 0.45, 0.1), tmat('tyfl', TX + 'planks_light.png', 0.6, 0.06, box=0.5), hexm('tyce', '#FFF4D8', 0.9, 0.2))
plane('rug', 3.2, 2.6, TY + Vector((0, 0, 0.01)), tmat('rugm', TX + 'rug.png', 0.9, 0.12))
TY_L = plight('tyL', TY + Vector((0, -0.5, 2.9)), '#FFF0D8', 600, 2.0)
TOYBOX = TY + Vector((1.8, 1.6, 0))
rbox('toybox', (1.4, 0.9, 0.8), TOYBOX + Vector((0, 0, 0.4)), hexm('tbx', '#2F8FE0', 0.6, 0.12), bev=0.06)
for k, c_ in enumerate(['#E8343A', '#FFC93A', '#3EB04A', '#C04AD0']):
    rbox('block', (0.3, 0.3, 0.3), TY + Vector((-1.6 + 0.36 * k, -0.6 + 0.2 * (k % 2), 0.15 + 0.3 * (k == 3))), hexm('blk%d' % k, c_, 0.5, 0.15), rot=(0, 0, 15 * k), bev=0.03)
rbox('shelf', (2.4, 0.35, 0.06), TY + Vector((-1.4, 2.8, 1.6)), hexm('shm', '#8A5228'))
for k, c_ in enumerate(['#E8343A', '#FFC93A', '#2F8FE0', '#3EB04A']):
    ball('tball', 0.16, TY + Vector((-2.3 + 0.55 * k, 2.8, 1.8)), hexm('tb%d' % k, c_, 0.4, 0.15))
# the old teddy (dusty, at the bottom of the toy box) — brown spheres with ink
TEDDY = empty('teddy', PARK)
_tm = hexm('teddym', '#B8763A', 0.9, 0.12)
for (r_, p, sc) in [(0.22, (0, 0, 0.25), (1, 0.85, 1.1)), (0.16, (0, 0, 0.58), (1, 1, 1)), (0.06, (-0.12, 0, 0.72), (1, 0.6, 1)), (0.06, (0.12, 0, 0.72), (1, 0.6, 1)),
                    (0.07, (-0.2, -0.05, 0.3), (1, 1, 1.3)), (0.07, (0.2, -0.05, 0.3), (1, 1, 1.3)), (0.08, (-0.1, -0.05, 0.05), (1, 1.3, 0.8)), (0.08, (0.1, -0.05, 0.05), (1, 1.3, 0.8))]:
    o_ = ball('ted', r_, p, _tm, sc, TEDDY); add_ink(o_, 0.012)
for sx in (-1, 1): ball('tede', 0.022, (sx * 0.06, -0.15, 0.6), INKC, parent=TEDDY)
ball('tedn', 0.03, (0, -0.16, 0.55), INKC, parent=TEDDY)
TAG = plane('tag', 0.36, 0.18, (0, -0.25, 0.32), tmat('tagm', TX + 'tag_toy.png', 0.9, 0.4), TEDDY, (math.radians(90), 0, 0))
DUSTP = [ball('dustp', 0.03, PARK, hexm('dustm', '#C8B898', 1.0, 0.3), seg=6) for k in range(14)]
HEARTS = [ball('heart', 0.08, PARK, GLOW('heartm', '#FF4A7A', 3.0), seg=8) for k in range(6)]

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
    elif kind == 'beret':
        parts.append(ball(C.key + '_beret', R * 1.04, (R * 0.15, R * 0.08, R * 0.6), hm, (1.1, 1.06, 0.35), C.headr))
    bpy.context.view_layer.update()
    for o in parts: add_ink(o, R * 0.05)
    C.parts += parts
def KC(key, atlas, cloth, **kw): return KChar(key, FC + atlas + '_atlas.png', PARK, cloth_tex=FC + cloth + '.png', **kw)
VIN = KC('vin', 'vin', 'vin_smock', H=1.6, skin='#F0BE78', sleeve='#F4F4EE', legc='#3A3A44', hair='cap', hairc='#1A1414', skirt=0.18, expr='neutral')
VINS = KC('vins', 'vin', 'vin_suit', H=1.6, skin='#F0BE78', sleeve='#6A4A2E', legc='#4A3220', hair='cap', hairc='#1A1414', expr='neutral'); hat(VINS, 'flat', '#5A4A3A')
GUARD = KC('guard', 'guard', 'guard_c', H=1.62, sleeve='#24305A', legc='#1A2244', girth=1.2, belly=0.4, hair='cap', hairc='#5A3A24', expr='neutral'); hat(GUARD, 'kepi', '#24305A')
GUARD2 = KC('guard2', 'guard', 'guard_c', H=1.55, sleeve='#24305A', legc='#1A2244', girth=1.05, hair='cap', hairc='#2A1A14', expr='neutral'); hat(GUARD2, 'kepi', '#24305A')
COP = KC('cop', 'cop', 'cop_c', H=1.65, sleeve='#1E2A5A', legc='#1E2A5A', girth=1.1, hair='cap', hairc='#1A1414', expr='angry'); hat(COP, 'kepi', '#1E2A5A')
COP2 = KC('cop2', 'cop', 'cop_c', H=1.58, sleeve='#1E2A5A', legc='#1E2A5A', girth=1.2, belly=0.3, hair='cap', hairc='#6A3A1E', expr='angry'); hat(COP2, 'kepi', '#1E2A5A')
PLUMBER = KC('plumber', 'plumber', 'plumber_c', H=1.55, sleeve='#E8343A', legc='#2F6FC0', girth=1.25, belly=0.5, hair='cap', hairc='#8A3A1A', expr='happy'); hat(PLUMBER, 'flat', '#2F6FC0')
POET = KC('poet', 'poet', 'poet_c', H=1.62, sleeve='#3A3A44', legc='#2A2A30', girth=1.3, belly=0.6, hair='cap', hairc='#4A3020', expr='scared'); hat(POET, 'bowler', '#2A2A30')
PICASSO = KC('picasso', 'picasso', 'picasso_c', H=1.5, sleeve='#FFFFFF', legc='#2A2A30', hair='cap', hairc='#141010', expr='worried')
DEALER = KC('dealer', 'dealer', 'dealer_c', H=1.55, sleeve='#7A6A5A', legc='#4A3A2A', girth=1.1, hair='fringe', hairc='#F4F2EC', expr='neutral'); hat(DEALER, 'bowler', '#3A2A1E')
KID = KC('kid', 'kid', 'kid_c', H=1.05, sleeve='skin', legc='#2F6FC0', hair='cap', hairc='#B8762A', head_k=1.15, expr='happy')
BRO = KC('bro', 'bro', 'bro_c', H=1.3, sleeve='skin', legc='#3A3A44', hair='cap', hairc='#6A3A1E', head_k=1.1, expr='grin')
ALLC = [VIN, VINS, GUARD, GUARD2, COP, COP2, PLUMBER, POET, PICASSO, DEALER, KID, BRO]
# smock bulge (hidden painting) on Vincenzo's belly
BULGE = rbox('bulge', (0.5, 0.14, 0.62), (0, -0.0, 0), hexm('smockb', '#F4F4EE', 0.9, 0.2), bev=0.07); BULGE.location = PARK
add_ink(BULGE, 0.012)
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
MOVABLE = [PHOTOCAM, FLASH, FLASHL, FRAME_FALL, CARRY, TRUNK, TEDDY, BULGE] + NEWS + STEAM + SWEAT + SHOES + SHIRTS + FLIES + SPARK + DUSTP + HEARTS
def hide_all():
    for C in ALLC: C.root.location = PARK
    for o in MOVABLE: o.location = PARK
    crowd_place([])
