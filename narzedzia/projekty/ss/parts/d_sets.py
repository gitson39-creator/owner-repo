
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

# ======================== SISTER SOLD additions
TOWN_SIGN = empty('TownSign', (-14, 11.8, 0)); box('TSPost', (0.3, 0.3, 4), (-3, 0, 2), mat('steel', '#5A606E', 0.4), TOWN_SIGN); box('TSPost', (0.3, 0.3, 4), (3, 0, 2), mat('steel', '#5A606E', 0.4), TOWN_SIGN)
noshadow(tex_plane('TS', 7.4, 2.3, tex_mat('sign_town', 's_town.png', 0.6), (0, -0.2, 4.6), parent=TOWN_SIGN))
SCHOOL_SM = MATS['sign_school']
# ---- living room extras: coffee table + laptop (screen texture swapped per shot)
rbox('CTable', (6, 3.2, 0.35), (LX + 2, -0.2, 2.2), mat('ctable', '#C8925A', 0.5), None, 0.05)
for dx in (-2.6, 2.6):
    for dy in (-1.3, 1.3): box('CTLeg', (0.3, 0.3, 2.1), (LX + 2 + dx, -0.2 + dy, 1.05), mat('ctable', '#C8925A', 0.5))
LAPTOP = empty('Laptop', HIDE)
rbox('LapBase', (3.2, 2.2, 0.16), (0, 0, 0.08), mat('lapgrey', '#B8BCC6', 0.3, metal=0.5), LAPTOP, 0.05)
LAPLID = empty('LapLid', (0, 1.08, 0.16), LAPTOP, rot=(math.radians(-14), 0, 0))
rbox('LapLidB', (3.2, 0.12, 2.0), (0, 0, 1.0), mat('lapgrey', '#B8BCC6', 0.3, metal=0.5), LAPLID, 0.05)
LAP_M = tex_mat('lapscr', 'lap_list.png', 0.3, emit=1.0)
noshadow(tex_plane('LapScr', 2.95, 1.84, LAP_M, (0, -0.07, 1.0), parent=LAPLID))
noshadow(tex_plane('LapKeys', 2.8, 1.2, mat('lapkeys', '#3A3E48', 0.6), (0, -0.2, 0.17), rot=(math.radians(-90), 0, 0), parent=LAPTOP))
def lap(png): tex_swap(LAP_M, png)

# ---- golden limo (street)
LIMO = empty('Limo', HIDE); LG = mat('limogold', '#E8B830', 0.22, metal=0.85)
rbox('LBody', (16, 3.4, 1.8), (0, 0, 1.3), LG, LIMO, 0.25); rbox('LCabin', (11, 3.1, 1.3), (-0.6, 0, 2.7), LG, LIMO, 0.25)
rbox('LGlass', (11.1, 3.15, 0.95), (-0.6, 0, 2.7), mat('cglass', '#2A3A4C', 0.1), LIMO, 0.12)
for dx in (-3, 0.5): box('LPillar', (0.3, 3.2, 1.0), (dx, 0, 2.7), LG, LIMO)
for wx in (-5.6, -2.0, 5.6):
    for wy in (-1.6, 1.6): obj_from(CYL, 'Wheel', (wx, wy, 0.75), LIMO, mat('tire', '#16161A', 0.8), (0.75, 0.75, 0.35), (math.radians(90), 0, 0))
for wy in (-1.1, 1.1): obj_from(SPH, 'LHead', (8.0, wy, 1.4), LIMO, mat('lhead', '#FFF8D8', 0.2, '#FFF8D8', 3.0), (0.2, 0.45, 0.3))
rbox('LGrill', (0.2, 2.0, 0.6), (8.05, 0, 1.2), mat('chrome', '#E8E8F0', 0.15, metal=1.0), LIMO, 0.05)

# ---- pizza: slice mesh (triangular wedge, top textured), whole pizza, cut squares
def slice_mesh():
    me = bpy.data.meshes.new('Slice'); v = [(0, 0, 0), (1.0, -0.5, 0), (1.0, 0.5, 0), (0, 0, 0.12), (1.0, -0.5, 0.12), (1.0, 0.5, 0.12)]
    me.from_pydata(v, [], [(3, 4, 5), (0, 2, 1), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]); uv = me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:
            x, y, z = v[me.loops[li].vertex_index]; uv.data[li].uv = (0.5 + 0.45 * x, 0.5 + 0.45 * y)
    me.update(); me.materials.append(None); return me
SLICE = slice_mesh(); PIZZA_M = tex_mat('pizza', 'p_pizza.png', 0.6)
FOUNT_SL = []
def fountain(x, y, s=1.0, n=10, keep=None):
    root = empty('Fountain', (x, y, 0)); stone = mat('fstone', '#E8E4DA', 0.6)
    obj_from(CYL, 'FBasin', (0, 0, 0.6), root, stone, (6 * s, 6 * s, 1.2)); obj_from(CYL, 'FSauce', (0, 0, 1.15), root, mat('sauce', '#D8442E', 0.3), (5.5 * s, 5.5 * s, 0.1))
    obj_from(CYL, 'FCol', (0, 0, 2.6), root, stone, (0.8 * s, 0.8 * s, 3.0 * s)); obj_from(CYL, 'FTop', (0, 0, 4.2 * s), root, stone, (2.6 * s, 2.6 * s, 0.5 * s))
    obj_from(CYL, 'FPizza', (0, 0, 4.5 * s), root, PIZZA_M, (2.3 * s, 2.3 * s, 0.12))
    sl = []
    for k in range(n):
        o = obj_from(SLICE, 'FSlice', (0, 0, 0), root, PIZZA_M, (1.3 * s, 1.3 * s, 1.3 * s)); sl.append(o)
    for k in range(5):
        a = k * 1.3; obj_from(SLICE, 'FSl', (3.6 * s * math.cos(a), 3.6 * s * math.sin(a), 1.25), root, PIZZA_M, (1.2 * s, 1.2 * s, 1.2 * s), (0, 0, a + 2))
    if keep is not None: keep.append((root, sl, s))
    return root
def fountain_anim(f, t):
    root, sl, s = f; n = len(sl)
    for k, o in enumerate(sl):
        ph = (t * 0.9 + k / n) % 1.0; a = 2 * math.pi * k / n
        r_ = 4.8 * s * ph; z = 4.6 * s + 6.0 * s * ph - 9.0 * s * ph * ph
        o.location = (r_ * math.cos(a), r_ * math.sin(a), max(1.2, z)); o.rotation_euler = (ph * 6 + k, ph * 4, a)

# ======================== MANSION (x=2600): white palace, 3 pools in front, pizza fountain, gold gate. faces -Y
MX0 = 2600.0
box('MGround', (400, 400, 1), (MX0, 0, -0.52), GRASS)
MW = mat('mwhite', '#F6F4EE', 0.6); MGOLD = mat('mgold', '#E8B830', 0.25, metal=0.8)
rbox('MBody', (70, 22, 24), (MX0, 40, 12), MW, None, 0.1); rbox('MWingL', (24, 18, 16), (MX0 - 46, 36, 8), MW, None, 0.1); rbox('MWingR', (24, 18, 16), (MX0 + 46, 36, 8), MW, None, 0.1)
obj_from(PRISM, 'MRoof', (MX0, 40, 24), None, mat('mroof', '#3A4456', 0.7), (72, 24, 6))
for wx in (-46, 46): obj_from(PRISM, 'MRoofW', (MX0 + wx, 36, 16), None, mat('mroof', '#3A4456', 0.7), (25, 19, 4))
obj_from(SPH, 'MDome', (MX0, 40, 30), None, MGOLD, (7, 7, 6))
for k in range(8): obj_from(CYL, 'MCol', (MX0 - 17.5 + k * 5, 27, 9), None, MW, (0.9, 0.9, 18))
rbox('MPortico', (42, 6, 2), (MX0, 27, 19), MW, None, 0.1); obj_from(PRISM, 'MPed', (MX0, 27, 20), None, MW, (42, 6, 5))
rbox('MDoor', (6, 0.6, 10), (MX0, 28.8, 5), MGOLD, None, 0.06)
noshadow(tex_plane('MSign', 16, 3.1, tex_mat('sign_mansion', 's_mansion.png', 0.4, emit=0.2), (MX0, 23.8, 16.5)))
mgl = mat('mglass', '#A8D0F0', 0.12, '#CFE8FF', 0.5)
for wx in list(range(-30, -19, 5)) + list(range(20, 31, 5)):
    for wz in (6, 15): rbox('MWin', (3, 0.5, 5), (MX0 + wx, 28.8, wz), mgl, None, 0.04); rbox('MWinF', (3.6, 0.4, 5.6), (MX0 + wx, 28.9, wz), MGOLD, None, 0.04)
for wx in (-52, -46, -40, 40, 46, 52): rbox('MWin', (3, 0.5, 5), (MX0 + wx, 26.8, 8), mgl, None, 0.04)
box('MSteps', (24, 6, 1.2), (MX0, 22, 0.6), MW)
POOLM = tex_mat('pool', 'w_pool.png', 0.05, emit=0.25); PTILE = mat('ptile', '#F2F2F2', 0.4)
POOLS = [(-26, 6), (0, -4), (26, 6)]
for (px, py) in POOLS:
    rbox('PoolRim', (18, 11, 0.6), (MX0 + px, py, 0.3), PTILE, None, 0.1)
    floor_plane('PoolW', 16, 9, POOLM, (MX0 + px, py, 0.62), (2, 1))
    for sx in (-1, 1): box('Ladder', (0.15, 0.15, 1.6), (MX0 + px + 7.2, py + sx * 0.6 - 3.6, 1.2), mat('chrome', '#E8E8F0', 0.15, metal=1.0))
POOLS_W = [V_ for V_ in [(MX0 + px, py) for (px, py) in POOLS]]
box('MDrive', (14, 120, 0.06), (MX0, -60, 0.03), SIDEW)
MFOUNT = []; fountain(MX0, 12.0, 0.9, 12, MFOUNT)
def palm2(x, y, s=1.0):
    for k in range(6): rbox('PTrunk', (0.9 * s, 0.9 * s, 2.2 * s), (x + 0.15 * k * s, y, (1.1 + 2.1 * k) * s), mat('ptrunk', '#9A6A3A', 0.9), None, 0.08)
    for k in range(6): obj_from(SPIKE, 'PLeaf', (x + 0.9 * s, y, 12.6 * s), None, LEAF2, (1.4 * s, 0.3 * s, 5 * s), (math.radians(105), 0, math.radians(60 * k)))
for (x, y) in ((-40, -10), (40, -10), (-38, 18), (38, 18), (-14, -16), (14, -16)): palm2(MX0 + x, y)
for k in range(30):
    rr = random.Random(300 + k); tree(MX0 + rr.choice((-1, 1)) * rr.uniform(70, 140), rr.uniform(-60, 90), rr.uniform(1.4, 2.0))
GATE_Y = -36.0
for sx in (-1, 1):
    rbox('GPost', (2.4, 2.4, 9), (MX0 + sx * 9, GATE_Y, 4.5), MW, None, 0.1); obj_from(SPH, 'GBall', (MX0 + sx * 9, GATE_Y, 9.6), None, MGOLD, (1.2, 1.2, 1.2))
    for k in range(9): box('GBar', (0.3, 0.3, 7), (MX0 + sx * (1 + k * 0.85), GATE_Y, 3.5), MGOLD)
    box('GRail', (8, 0.3, 0.3), (MX0 + sx * 4.6, GATE_Y, 6.8), MGOLD)
    box('Wall', (60, 1.2, 4), (MX0 + sx * 40, GATE_Y, 2), MW)
box('MRoad', (600, 14, 0.06), (MX0, -48, 0.03), ASPH)
NETP = empty('Net', HIDE); box('NetPole', (0.15, 0.15, 7), (0, 0, 3.5), mat('chrome', '#E8E8F0', 0.15, metal=1.0), NETP)
obj_from(CYL, 'NetRing', (0, 0, 7.2), NETP, mat('netring', '#2D63C8', 0.4), (0.9, 0.9, 0.12), (math.radians(90), 0, 0))
obj_from(SPH, 'NetBag', (0, 0.25, 7.0), NETP, mat('netbag', '#DCE8F2', 0.8), (0.8, 0.5, 0.8))
LEAVES = [obj_from(SPH, 'PLeafF', HIDE, None, mat('leafy', '#8AB848', 0.8), (0.35, 0.25, 0.05)) for _ in range(14)]

# ======================== MAX FLOOR (x=3100): huge golden bedroom floor, bed on a platform, waterslide down to breakfast
FX0 = 3100.0
floor_tex('FFloor', 80, 50, tex_mat('marble', 'w_tiles.png', 0.25), (FX0, 0, 0.01), 6)
FWALL = mat('fwall', '#F4EEDF', 0.8)
room_walls(FX0, 80, 50, 26, FWALL, back_open=(-22, 13, 14, 14))
window(FX0 - 22, 25.0, 13, 14, 14, frame='#E8B830')
for wx in (6, 26): window(FX0 + wx, 25.0, 13, 10, 14, frame='#E8B830', view=False); noshadow(tex_plane('FView', 26, 26, VIEW, (FX0 + wx, 31, 14)))
box('FTrim', (80, 0.4, 0.6), (FX0, 24.7, 24.5), MGOLD)
for (cx, cy) in ((FX0 - 14, 2), (FX0 + 14, 2)):
    obj_from(SPH, 'Chand', (cx, cy, 22.5), None, mat('chand', '#FFF4D0', 0.2, '#FFE8A0', 3.5), (1.8, 1.8, 1.2)); box('ChandC', (0.1, 0.1, 3), (cx, cy, 24.5), MGOLD)
# platform with the bed (top z = 9)
rbox('Plat', (20, 16, 9), (FX0 + 26, 14, 4.5), mat('plat', '#E9DFC8', 0.6), None, 0.1)
BED_Z = 9.0; BX_, BY_ = FX0 + 26, 15.0
rbox('BBed', (8, 10, 1.6), (BX_, BY_, BED_Z + 0.8), MGOLD, None, 0.1); rbox('BMat', (7.6, 9.6, 1.0), (BX_, BY_, BED_Z + 2.0), mat('bblanket', '#C0181E', 0.6), None, 0.2)
rbox('BHead', (8.4, 0.8, 6), (BX_, BY_ + 5.2, BED_Z + 3), MGOLD, None, 0.1); rbox('BPill', (5, 2, 0.8), (BX_, BY_ + 3.5, BED_Z + 2.8), WHITE, None, 0.3)
# waterslide: chain of tilted open chutes from the bed edge (x = BX_-4) down to the breakfast table (x = FX0-6)
SLIDE_PTS = []
SL0 = Vector((BX_ - 4.5, BY_ - 2, BED_Z + 2.2)); SL1 = Vector((FX0 - 4, -6, 3.4))
SLM = mat('slide', '#2DA8E8', 0.25); SLW = mat('slidew', '#BFF0FF', 0.1, '#BFF0FF', 0.6)
for k in range(24):
    u0 = k / 24; u1 = (k + 1) / 24
    def sp(u): return SL0.lerp(SL1, u) + Vector((0, -7 * math.sin(math.pi * u), 1.2 * math.sin(math.pi * u)))
    a, b = sp(u0), sp(u1); c = (a + b) / 2; dv = b - a; L_ = dv.length
    seg = empty('SlSeg', c, rot=(0, 0, 0)); seg.rotation_euler = dv.to_track_quat('X', 'Z').to_euler()
    rbox('SlBot', (L_ + 0.1, 2.6, 0.25), (0, 0, -0.6), SLM, seg, 0.08)
    for sy in (-1, 1): rbox('SlSide', (L_ + 0.1, 0.25, 1.2), (0, sy * 1.3, 0), SLM, seg, 0.08)
    noshadow(floor_plane('SlWater', L_, 2.2, SLW, (0, 0, -0.46), parent=seg))
    SLIDE_PTS.append(c)
    if k % 4 == 0: box('SlLeg', (0.4, 0.4, c.z), (c.x, c.y, c.z / 2), mat('chrome', '#E8E8F0', 0.15, metal=1.0))
def slide_pos(u):
    return SL0.lerp(SL1, u) + Vector((0, -7 * math.sin(math.pi * u), 1.2 * math.sin(math.pi * u)))
# breakfast table at the slide end
TBX, TBY = FX0 - 10, -8.0
rbox('BTable', (10, 5, 0.4), (TBX, TBY, 3.4), mat('btable', '#FAFAFA', 0.3), None, 0.05)
for dx in (-4.4, 4.4):
    for dy in (-2, 2): box('BTLeg', (0.4, 0.4, 3.2), (TBX + dx, TBY + dy, 1.6), MGOLD)
for k, dx in enumerate((-3, 0, 3)):
    obj_from(CYL, 'BPlate', (TBX + dx, TBY - 0.8, 3.68), None, mat('plate', '#FAFAFA', 0.3), (1.0, 1.0, 0.1))
    for j in range(4): obj_from(CYL, 'Pancake', (TBX + dx, TBY - 0.8, 3.82 + j * 0.2), None, mat('pancake', '#E0A860', 0.6), (0.8, 0.8, 0.1))
    obj_from(CYL, 'Butter', (TBX + dx, TBY - 0.8, 4.65), None, mat('butter', '#FFE680', 0.4), (0.25, 0.25, 0.12))
SPLASH = obj_from(SPH, 'Splash', HIDE, None, mat('splash', '#BFF0FF', 0.1, '#BFF0FF', 1.0), (1, 1, 1))
# whole pizza on a board (Steve cuts squares): squares are separate tiles that separate when cut
PZB = empty('PizzaBoard', HIDE); rbox('PZBoard', (5, 5, 0.3), (0, 0, 0.15), mat('pzboard', '#C8925A', 0.6), PZB, 0.05)
PZSQ = []
for i in range(4):
    for j in range(4):
        o = rbox('PZSq', (1.0, 1.0, 0.18), (-1.65 + i * 1.1, -1.65 + j * 1.1, 0.4), PIZZA_M, PZB, 0.03); PZSQ.append((o, (-1.65 + i * 1.1, -1.65 + j * 1.1)))
KNIFE = empty('Knife', HIDE); rbox('KBlade', (0.08, 2.2, 0.5), (0, 0, 0), mat('chrome', '#E8E8F0', 0.15, metal=1.0), KNIFE, 0.03); rbox('KHandle', (0.2, 1.0, 0.3), (0, 1.5, 0), mat('khandle', '#1E1E24', 0.5), KNIFE, 0.05)

# ======================== TV STUDIO (x=4000): dark floor, LED wall, desk, studio cameras
STX = 4000.0
floor_tex('StFloor', 60, 40, tex_mat('stfloor', 'w_tiles.png', 0.2), (STX, 0, 0.01), 5)
STF = MATS['stfloor']
box('StBack', (60, 1, 26), (STX, 16, 13), mat('stback', '#141428', 0.7))
noshadow(tex_plane('StLED', 30, 16.9, tex_mat('stled', 'tv_lucky.png', 0.3, emit=1.6), (STX, 15.4, 11)))
noshadow(tex_plane('StSign', 14, 3.5, tex_mat('ststg', 's_studio.png', 0.4, emit=1.0), (STX - 22, 15.4, 18)))
for sx in (-1, 1):
    for k in range(5): rbox('StLight', (0.8, 0.8, 0.8), (STX + sx * (8 + k * 4), 12, 24), mat('stlamp', '#FFF6E0', 0.3, '#FFF6E0', 6.0), None, 0.1)
rbox('StDesk', (14, 4, 3.6), (STX, 4, 1.8), mat('stdesk', '#E2382E', 0.4), None, 0.1); rbox('StDeskT', (14.4, 4.4, 0.3), (STX, 4, 3.75), mat('stdeskt', '#FAFAFA', 0.2), None, 0.05)
for sx in (-1, 1):
    cam_ = empty('StCam', (STX + sx * 12, -14, 0), rot=(0, 0, sx * 0.4))
    for k in range(3): box('Tri', (0.2, 0.2, 5.6), (0.6 * math.cos(k * 2.1), 0.6 * math.sin(k * 2.1), 2.8), mat('steel', '#5A606E', 0.4), cam_)
    rbox('CamBody', (1.6, 3, 1.6), (0, 0, 6.2), mat('cambody', '#2B2B33', 0.4), cam_, 0.1); obj_from(CYL, 'CamLens', (0, -1.8, 6.2), cam_, mat('lens', '#14141A', 0.1), (0.6, 0.6, 1.0), (math.radians(90), 0, 0))
    rbox('CamRed', (0.3, 0.1, 0.3), (0.5, -1.55, 6.9), mat('camred', '#FF2A2A', 0.3, '#FF2A2A', 8.0), cam_, 0.05)
for k in range(3): box('StAud', (40, 3, 1.2 + k * 1.2), (STX, -22 - k * 3, 0.6 + k * 0.6), mat('staud', '#3A2A4A', 0.7))
