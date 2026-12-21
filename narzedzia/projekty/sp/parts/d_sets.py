
# ---------------------------------------------------------------- SETS (one scene, sets at x offsets). Camera mostly looks +Y; sun from front-top-left.
def noshadow(o):
    try: o.visible_shadow = False
    except Exception: pass
    return o
def wall(name, size, loc, m, parent=None): return noshadow(box(name, size, loc, m, parent))
WOODF = tex_mat('woodfloor', 'w_wood.png', 0.6, grain=0.6)
def uvbox(name, size, loc, m, rep=4.0, parent=None):
    """box with world-scaled UVs (for wood / brick / tile textures)"""
    o = box(name, size, loc, m, parent); return o
def floor_tex(name, w, d, m, loc, rep):
    return floor_plane(name, w, d, m, loc, (w / rep, d / rep))
def wall_tex(name, w, h, m, loc, rep, rot=(0, 0, 0)):
    return noshadow(tex_plane(name, w, h, m, loc, rot, uvr=(w / rep, h / rep)))
VIEW = tex_mat('view', 'w_view.png', 1.0, emit=0.9)
def window(x, y, z, w, h, frame='#FFFFFF', view=True, parent=None):
    fm = mat('wframe' + frame, frame, 0.5)
    for dx in (-1, 1): box('WinSide', (0.3, 0.5, h + 0.3), (x + dx * w / 2, y, z), fm, parent)
    for dz in (-1, 1): box('WinTB', (w + 0.3, 0.5, 0.3), (x, y, z + dz * h / 2), fm, parent)
    box('WinMull', (0.16, 0.4, h), (x, y, z), fm, parent); box('WinSill', (w + 0.8, 0.9, 0.2), (x, y - 0.3, z - h / 2 - 0.2), fm, parent)
    if view: noshadow(tex_plane('WinView', w * 2.2, h * 2.2, VIEW, (x, y + 6, z + h * 0.15), parent=parent))
def room_walls(x0, w, d, h, wallm, back_open=None, left_open=None, base='#FFFFFF'):
    """back wall at y=d/2 with an optional opening (cx, cz, ow, oh); side walls at x0 +- w/2"""
    y = d / 2
    if back_open:
        cx, cz, ow, oh = back_open
        wall('BackL', ((w / 2 + cx - ow / 2), 0.5, h), (x0 - w / 2 + (w / 2 + cx - ow / 2) / 2, y, h / 2), wallm)
        wall('BackR', ((w / 2 - cx - ow / 2), 0.5, h), (x0 + w / 2 - (w / 2 - cx - ow / 2) / 2, y, h / 2), wallm)
        wall('BackB', (ow, 0.5, cz - oh / 2), (x0 + cx, y, (cz - oh / 2) / 2), wallm)
        wall('BackT', (ow, 0.5, h - cz - oh / 2), (x0 + cx, y, h - (h - cz - oh / 2) / 2), wallm)
    else: wall('Back', (w, 0.5, h), (x0, y, h / 2), wallm)
    for s in (-1, 1): wall('Side', (0.5, d, h), (x0 + s * w / 2, 0, h / 2), wallm)
    bm = mat('base' + base, base, 0.5)
    box('BaseB', (w, 0.2, 0.5), (x0, y - 0.3, 0.25), bm)
    for s in (-1, 1): box('BaseS', (0.2, d, 0.5), (x0 + s * (w / 2 - 0.3), 0, 0.25), bm)
def ceiling_light(x, y, z, w=4, d=1.2):
    rbox('CeilLight', (w, d, 0.15), (x, y, z), mat('ceil_l', '#FFFFFF', 0.3, '#FFFFFF', 3.0), None, 0.04)

# ======================== STREET (x=0): road along X, houses north (y=+22) facing -Y and south (y=-24) facing +Y
SX = 0.0
ASPH = noise_mat('asphalt', '#4A505E', '#566070', 40.0, 0.9, 0.3, 0.7, grain=1.6)
GRASS = noise_mat('grass', '#6FAE52', '#7DBA5C', 0.8, 1.0)
box('Ground', (900, 900, 1), (0, 0, -0.52), GRASS)
box('Road', (600, 14, 0.06), (0, 0, 0.03), ASPH)
WHITEP = mat('paint', '#F2F2F2', 0.7)
for k in range(10): box('Zebra', (3.6, 0.7, 0.02), (0, -6.2 + k * 1.38, 0.07), WHITEP)
for xx in range(-290, 291, 12):
    if abs(xx) > 4: box('Dash', (4, 0.35, 0.02), (xx, 0, 0.07), mat('ylw', '#F2C12E', 0.7))
SIDEW = noise_mat('sidewalk', '#CFCFD6', '#DADAE0', 3.0, 0.85)
for s in (-1, 1):
    box('Walk', (600, 4.2, 0.36), (0, s * 9.1, 0.18), SIDEW); box('Curb', (600, 0.4, 0.4), (0, s * 7.1, 0.2), mat('curb', '#E8E8EE', 0.8))
    for xx in range(-290, 291, 5): box('Joint', (0.08, 4.2, 0.02), (xx, s * 9.1, 0.37), mat('joint', '#A8A8B2', 1))
CREAM = '#E8E2D0'; BLUED = '#2D63C8'; MAROON = '#8E3A4A'
HOUSE_COLS = [CREAM, '#F0E6D8', '#DCE4EC', CREAM, '#EADCC8', '#E4ECE0']
def house(x, y, face, idx, shop=None):
    root = empty('House', (x, y, 0), rot=(0, 0, 0 if face < 0 else math.pi))
    wm = mat('hwall%d' % (idx % len(HOUSE_COLS)), HOUSE_COLS[idx % len(HOUSE_COLS)], 0.8)
    rbox('HBody', (14, 10, 9), (0, 0, 4.5), wm, root, 0.06)
    obj_from(PRISM, 'HRoof', (0, 0, 9), root, mat('hroof%d' % (idx % 3), ['#5E5E6A', '#7A4A3A', '#4A5A6E'][idx % 3], 0.8), (15, 11, 3.6))
    rbox('HDoor', (2.4, 0.3, 4.2), (-3.0, -5.05, 2.1), mat('hdoor', BLUED, 0.45), root, 0.04)
    rbox('HKnob', (0.25, 0.25, 0.25), (-2.2, -5.25, 2.1), mat('brass', '#E0B040', 0.3, metal=0.8), root, 0.05)
    rbox('HAwn', (4.0, 1.6, 0.3), (-3.0, -5.8, 4.6), mat('awn', MAROON, 0.6), root, 0.04, rot=(math.radians(-14), 0, 0))
    gl = mat('hglass', '#A8D0F0', 0.15, '#CFE8FF', 0.4)
    for wx in (1.6, 4.6):
        rbox('HWinF', (2.4, 0.3, 2.6), (wx, -5.05, 3.4), WHITEP, root, 0.03); rbox('HWin', (2.0, 0.34, 2.2), (wx, -5.07, 3.4), gl, root, 0.02)
    for wx in (-3.0, 3.1): rbox('HWinF2', (2.4, 0.3, 2.2), (wx, -5.05, 7.0), WHITEP, root, 0.03); rbox('HWin2', (2.0, 0.34, 1.8), (wx, -5.07, 7.0), gl, root, 0.02)
    box('HStep', (3.0, 1.2, 0.4), (-3.0, -5.6, 0.2), SIDEW, root)
    if shop: noshadow(tex_plane('ShopSign', 6, 1.5, tex_mat('sign_' + shop, shop, 0.6, emit=0.15), (2.6, -5.25, 5.6), parent=root))
    for bx in (1.0, 5.4): obj_from(SPH, 'Bush', (bx, -5.9, 0.6), root, mat('bush', '#4E9A42', 0.9), (1.2, 0.8, 0.9))
    return root
for i, xx in enumerate(range(-96, 97, 16)):
    house(xx, 19.5, -1, i, 's_shop.png' if xx == 16 else None)
    if abs(xx + 6) > 64: house(xx + 6, -21.5, 1, i + 3)
TRUNK = mat('trunk', '#7A5232', 0.9); LEAF = mat('leaf', '#4E9A42', 0.9); LEAF2 = mat('leaf2', '#5FAE4A', 0.9)
def tree(x, y, s=1.0):
    rbox('Trunk', (0.8 * s, 0.8 * s, 4 * s), (x, y, 2 * s), TRUNK, None, 0.05); obj_from(SPH, 'Canopy', (x, y, 5.6 * s), None, LEAF if int(x + y) % 2 else LEAF2, (2.6 * s, 2.6 * s, 2.4 * s))
for xx in range(-100, 101, 16):
    for s in (-1, 1):
        if s > 0 or abs(xx + 8) > 64: tree(xx + 8, s * 12.4)
for k in range(60):
    rr = random.Random(k); tx_, ty_ = rr.uniform(-160, 160), rr.choice((-1, 1)) * rr.uniform(34, 90)
    if ty_ < 0 and abs(tx_) < 70: ty_ -= 30
    tree(tx_, ty_, rr.uniform(1.2, 1.8))
for xx in range(-96, 97, 24):
    for s in (-1, 1):
        if xx == -24 and s == 1: continue
        box('LampPole', (0.3, 0.3, 8), (xx + 4, s * 7.8, 4), mat('steel', '#5A606E', 0.4))
        rbox('LampHead', (1.4, 0.7, 0.4), (xx + 4, s * 7.8 - s * 0.5, 8), mat('lamph', '#3A3F4A', 0.5), None, 0.05)
def car(x, y, col, rot=0.0):
    r_ = empty('Car', (x, y, 0), rot=(0, 0, rot)); cm = mat('car' + col, col, 0.3)
    rbox('CarBody', (7.0, 3.2, 1.6), (0, 0, 1.2), cm, r_, 0.12); rbox('Cabin', (3.8, 2.9, 1.3), (-0.3, 0, 2.6), cm, r_, 0.12)
    rbox('CGlass', (3.9, 2.95, 1.0), (-0.3, 0, 2.6), mat('cglass', '#2A3A4C', 0.1), r_, 0.08)
    for wx in (-2.3, 2.3):
        for wy in (-1.5, 1.5): obj_from(CYL, 'Wheel', (wx, wy, 0.7), r_, mat('tire', '#16161A', 0.8), (0.7, 0.7, 0.35), (math.radians(90), 0, 0))
    return r_
car(-30, -4.2, '#C0392B'); car(36, 4.2, '#F2F2F2'); car(-60, 4.2, '#2471A3'); car(62, -4.2, '#F1C40F')
# ice cream truck (parked at x=24, y=-3.8, serving window toward -Y)

# ======================== MAX ROOM (x=500): 24 x 18, walls pale blue, wood floor
RX = 500.0
floor_tex('RFloor', 24, 18, WOODF, (RX, 0, 0.01), 4)
RWALL = mat('rwall', '#DCE8F2', 0.85)
room_walls(RX, 24, 18, 12, RWALL, back_open=(-2.5, 6.4, 6.5, 5))
window(RX - 2.5, 9.0, 6.4, 6.5, 5)
# door frame on the back wall right (mom shot 7 is staged in the hallway door at the kitchen set)
rbox('BedFrame', (6.5, 9, 1.4), (RX - 8.3, 3.6, 0.9), mat('bedwood', '#E8E0D4', 0.6), None, 0.05)
rbox('Mattress', (6.2, 8.6, 0.8), (RX - 8.3, 3.6, 1.9), mat('blanket', '#3E78D8', 0.7), None, 0.1)
rbox('Pillow', (4.4, 1.8, 0.7), (RX - 8.3, 7.0, 2.6), WHITE, None, 0.2); rbox('HeadB', (6.6, 0.5, 3.6), (RX - 8.3, 8.4, 1.8), mat('bedwood', '#E8E0D4', 0.6), None, 0.05)
rbox('Desk', (6.5, 3.2, 0.35), (RX + 7.5, 6.8, 3.4), mat('deskw', '#F2F0EA', 0.5), None, 0.04)
for dx in (-3, 3): box('DeskLeg', (0.3, 3.0, 3.3), (RX + 7.5 + dx, 6.8, 1.65), mat('deskw', '#F2F0EA', 0.5))
rbox('Monitor', (3.4, 0.3, 2.2), (RX + 7.5, 7.8, 5.0), mat('monblk', '#1E1E24', 0.3), None, 0.05); noshadow(tex_plane('MonScr', 3.1, 1.9, tex_mat('scr_level', 'tv_off.png', 0.3, emit=0.8), (RX + 7.5, 7.62, 5.0)))
rbox('Chair', (2.2, 2.2, 0.4), (RX + 7.0, 3.6, 2.2), mat('chair', '#E2382E', 0.5), None, 0.08); rbox('ChairB', (2.2, 0.4, 2.6), (RX + 7.0, 4.7, 3.6), mat('chair', '#E2382E', 0.5), None, 0.08)
for i, (px, png) in enumerate([(RX + 4.5, 'w_poster1.png'), (RX + 9.5, 'w_poster2.png')]): noshadow(tex_plane('Poster', 2.4, 3.2, tex_mat('poster%d' % i, png, 0.6), (px, 8.7, 8.4)))
noshadow(tex_plane('Rug', 8, 6, mat('rug', '#F2C12E', 0.9), (RX + 0.5, -0.5, 0.03), rot=(math.radians(-90), 0, 0)))
rbox('Shelf', (4, 1.2, 0.25), (RX - 9, 8.4, 7.8), mat('deskw', '#F2F0EA', 0.5), None, 0.03)
for i, c in enumerate(['#E2382E', '#2D63C8', '#4FB862', '#F2C12E']): rbox('Book', (0.4, 0.9, 1.2), (RX - 10.4 + i * 0.5, 8.4, 8.55), mat('book' + c, c, 0.6), None, 0.03)
MESS = []
ceiling_light(RX, 0, 11.9)

# ======================== CLASSROOM (x=1500)
CX = 1500.0
floor_tex('CFloor', 30, 24, WOODF, (CX, 0, 0.01), 4)
CWALL = mat('cwall', '#EDE6D2', 0.85)
room_walls(CX, 30, 24, 13, CWALL)
rbox('Board', (14, 0.4, 6), (CX, 11.6, 7.0), mat('boardfr', '#B48A5A', 0.6), None, 0.05)
BOARD_M = tex_mat('board', 's_math.png', 0.8, emit=0.05); noshadow(tex_plane('BoardTex', 13.2, 5.4, BOARD_M, (CX, 11.35, 7.0)))
window(CX - 14.9, 2, 7, 7, 5, view=False); noshadow(tex_plane('CView', 30, 16, VIEW, (CX - 22, 2, 7), rot=(0, 0, math.radians(-90))))
for i, (px, png) in enumerate([(CX + 10.5, 'w_poster3.png'), (CX - 10.5, 'w_poster4.png')]): noshadow(tex_plane('CPoster', 2.4, 3.2, tex_mat('cposter%d' % i, png, 0.6), (px, 11.7, 7.4)))
noshadow(tex_plane('CMap', 6, 4, tex_mat('cmap', 'w_poster2.png', 0.6), (CX + 14.7, 2, 7.0), rot=(0, 0, math.radians(-90))))
MAP_M = MATS['cmap']
TDESK = rbox('TDesk', (7, 3.4, 3.6), (CX + 6, 7.0, 1.8), mat('tdesk', '#A86A3A', 0.5), None, 0.05)
DESKS = []
for row in range(3):
    for col in range(4):
        x = CX - 9 + col * 6; y = -6 + row * 5.0
        rbox('SDesk', (3.6, 2.4, 0.3), (x, y, 3.0), mat('sdesk', '#E8D8B8', 0.5), None, 0.03)
        for dx in (-1.5, 1.5): box('SLeg', (0.25, 0.25, 2.9), (x + dx, y, 1.45), mat('steel', '#5A606E', 0.4))
        rbox('SChair', (2.2, 2.0, 0.3), (x, y - 2.2, 1.9), mat('schair', '#2D63C8', 0.5), None, 0.04); rbox('SChairB', (2.2, 0.3, 2.0), (x, y - 3.1, 3.0), mat('schair', '#2D63C8', 0.5), None, 0.04)
        DESKS.append((x, y))
for x in (CX - 6, CX + 6): ceiling_light(x, 0, 12.9)

# ======================== LIVING ROOM (x=2000): couch facing TV at back wall
LX = 2000.0
floor_tex('LFloor', 28, 22, WOODF, (LX, 0, 0.01), 4)
LWALL = mat('lwall', '#F0E8DA', 0.85)
room_walls(LX, 28, 22, 12, LWALL, back_open=(-9, 6.4, 5, 5))
window(LX - 9, 11.0, 6.4, 5, 5)
rbox('TVStand', (9, 2.4, 2.2), (LX + 2, 9.4, 1.1), mat('tvstand', '#3A3A44', 0.5), None, 0.04)
rbox('TV', (10, 0.5, 5.8), (LX + 2, 9.6, 5.6), mat('tvblk', '#121216', 0.3), None, 0.06)
TV_M = tex_mat('tvscr', 'tv_off.png', 0.3, emit=1.0); TVS = noshadow(tex_plane('TVScr', 9.4, 5.3, TV_M, (LX + 2, 9.33, 5.6)))
bpy.ops.object.light_add(type='AREA', location=(LX + 2, 8.6, 5.6), rotation=(math.radians(-90), 0, 0)); TVGLOW = bpy.context.object
TVGLOW.data.size = 9.0; TVGLOW.data.energy = 0.0; TVGLOW.data.color = (0.55, 0.75, 1.0)
COUCH = mat('couch', '#5A7FB8', 0.8)
rbox('CouchSeat', (11, 4, 1.6), (LX + 2, -4, 1.3), COUCH, None, 0.2); rbox('CouchBack', (11, 1.4, 4), (LX + 2, -6.2, 2.5), COUCH, None, 0.2)
for dx in (-6.0, 6.0): rbox('CouchArm', (1.4, 5.4, 2.8), (LX + 2 + dx, -4.6, 1.9), COUCH, None, 0.2)
noshadow(tex_plane('LRug', 12, 8, mat('lrug', '#E8C8A0', 0.9), (LX + 2, 2.5, 0.03), rot=(math.radians(-90), 0, 0)))
rbox('Lamp', (0.4, 0.4, 7), (LX + 10.5, 7.5, 3.5), mat('steel', '#5A606E', 0.4), None, 0.05); obj_from(CYL, 'LampShade', (LX + 10.5, 7.5, 7.4), None, mat('shade', '#FFF4D8', 0.6, '#FFE8B0', 1.5), (1.0, 1.0, 1.4))
rbox('Pot', (1.6, 1.6, 1.6), (LX - 11, 8.5, 0.8), mat('pot', '#C8673A', 0.6), None, 0.1); obj_from(SPH, 'Plant', (LX - 11, 8.5, 3.0), None, LEAF, (1.6, 1.6, 2.2))
rbox('Nightstand', (2.6, 2.4, 2.6), (LX - 6.6, -4.5, 1.3), mat('deskw', '#F2F0EA', 0.5), None, 0.04)
ceiling_light(LX, 0, 11.9)

# ======================== SCHOOL EXTERIOR (x=3500)
SCX = 3500.0
BRICK = tex_mat('brick', 'w_brick.png', 0.85, grain=0.6)
box('SchGround', (300, 300, 1), (SCX, 0, -0.52), GRASS)
SCH = empty('School', (SCX, 26, 0))
wall_tex('SchoolF', 60, 18, BRICK, (0, -0.01, 9), 4.0)
SCH_F = SC.objects if False else None
for o in list(bpy.data.objects):
    if o.name.startswith('SchoolF'): o.parent = SCH
box('SchoolBody', (60, 16, 18), (0, 8, 9), mat('schbody', '#B5583F', 0.85), SCH)
box('SchoolTrim', (61, 1, 1.2), (0, -0.3, 18.2), mat('trim', '#F2F2F2', 0.6), SCH)
noshadow(tex_plane('SchoolSign', 20, 5, tex_mat('sign_school', 's_school.png', 0.6, emit=0.1), (0, -0.55, 14.5), parent=SCH))
for wx in (-24, -16, 16, 24):
    for wz in (4.5, 10.5): rbox('SWinF', (5, 0.4, 3.6), (wx, -0.2, wz), WHITEP, SCH, 0.03); rbox('SWin', (4.4, 0.5, 3.0), (wx, -0.22, wz), mat('hglass', '#A8D0F0', 0.15, '#CFE8FF', 0.4), SCH, 0.02)
rbox('SDoors', (8, 0.5, 6), (0, -0.25, 3), mat('sdoors', '#2D63C8', 0.4), SCH, 0.04); box('SDoorLine', (0.2, 0.6, 6), (0, -0.3, 3), mat('trim', '#F2F2F2', 0.6), SCH)
box('SSteps', (14, 3, 0.6), (0, -1.5, 0.3), SIDEW, SCH)
box('SPath', (8, 30, 0.06), (SCX, 10, 0.03), SIDEW)
box('FlagPole', (0.4, 0.4, 22), (SCX + 18, 14, 11), mat('steel', '#C8CCD4', 0.3))
for k in range(10): tree(SCX - 40 + k * 9 if abs(k - 4.5) > 1.5 else SCX + 60, 4 if k % 2 else -12, 1.3)

# ======================== INSERT TABLE (x=6500): neutral wood desk top for paper / prop inserts
IX = 6500.0
floor_tex('ITable', 30, 30, WOODF, (IX, 0, 3.0), 4)
box('ITableBody', (30, 30, 3), (IX, 0, 1.5), mat('itb', '#8A5A30', 0.7))
wall('IWall', (40, 0.5, 20), (IX, 12, 10), mat('iwall', '#E8E2D0', 0.85))

