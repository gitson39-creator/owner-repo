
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
ICE = empty('IceTruck', (24, -3.6, 0))
rbox('ITBody', (10, 4.4, 5.2), (0, 0, 3.4), mat('itpink', '#FFD3E6', 0.5), ICE, 0.1); rbox('ITCab', (3.2, 4.2, 3.6), (6.4, 0, 2.6), mat('itwhite', '#F6F6F6', 0.5), ICE, 0.1)
rbox('ITWin', (5, 0.3, 2.2), (-0.6, -2.25, 3.8), mat('itdark', '#3A2A3A', 0.4), ICE, 0.04)
rbox('ITCounter', (5.4, 1.0, 0.3), (-0.6, -2.6, 2.6), mat('itwhite', '#F6F6F6', 0.5), ICE, 0.04)
noshadow(tex_plane('ITSign', 6, 1.5, tex_mat('sign_ice', 's_icecream.png', 0.6, emit=0.2), (-0.6, -2.28, 5.6), parent=ICE))
obj_from(SPH, 'ITCone', (-0.6, 0, 6.9), ICE, mat('scoop', '#FF8FC0', 0.5), (1.0, 1.0, 1.0)); obj_from(SPIKE, 'ITConeB', (-0.6, 0, 6.2), ICE, mat('cone', '#E0A050', 0.6), (1.2, 1.2, -1.6))
for wx in (-3.2, 3.2, 6.4):
    for wy in (-2.1, 2.1): obj_from(CYL, 'Wheel', (wx, wy, 0.8), ICE, mat('tire', '#16161A', 0.8), (0.8, 0.8, 0.4), (math.radians(90), 0, 0))
TOWN_SIGN = empty('TownSign', (-14, 11.8, 0)); box('TSPost', (0.3, 0.3, 4), (-3, 0, 2), mat('steel', '#5A606E', 0.4), TOWN_SIGN); box('TSPost', (0.3, 0.3, 4), (3, 0, 2), mat('steel', '#5A606E', 0.4), TOWN_SIGN)
noshadow(tex_plane('TS', 7.4, 2.3, tex_mat('sign_town', 's_town.png', 0.6), (0, -0.2, 4.6), parent=TOWN_SIGN))
# banner across the street (NO MORE MONDAYS), poles on both sidewalks
BANNER_ST = empty('BannerSt', (-40, 0, 0))
for s in (-1, 1): box('BPole', (0.4, 0.4, 13), (0, s * 10.5, 6.5), mat('steel', '#5A606E', 0.4), BANNER_ST)
noshadow(tex_plane('BNomon', 18, 4.5, tex_mat('sign_nomon', 's_nomon.png', 0.6, emit=0.1), (0, 0, 10.5), rot=(0, 0, math.radians(90)), parent=BANNER_ST))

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
rbox('Monitor', (3.4, 0.3, 2.2), (RX + 7.5, 7.8, 5.0), mat('monblk', '#1E1E24', 0.3), None, 0.05); noshadow(tex_plane('MonScr', 3.1, 1.9, tex_mat('scr_level', 'tv_level.png', 0.3, emit=0.8), (RX + 7.5, 7.62, 5.0)))
rbox('Chair', (2.2, 2.2, 0.4), (RX + 7.0, 3.6, 2.2), mat('chair', '#E2382E', 0.5), None, 0.08); rbox('ChairB', (2.2, 0.4, 2.6), (RX + 7.0, 4.7, 3.6), mat('chair', '#E2382E', 0.5), None, 0.08)
for i, (px, png) in enumerate([(RX + 4.5, 'w_poster1.png'), (RX + 9.5, 'w_poster2.png')]): noshadow(tex_plane('Poster', 2.4, 3.2, tex_mat('poster%d' % i, png, 0.6), (px, 8.7, 8.4)))
noshadow(tex_plane('Rug', 8, 6, mat('rug', '#F2C12E', 0.9), (RX + 0.5, -0.5, 0.03), rot=(math.radians(-90), 0, 0)))
rbox('Shelf', (4, 1.2, 0.25), (RX - 9, 8.4, 7.8), mat('deskw', '#F2F0EA', 0.5), None, 0.03)
for i, c in enumerate(['#E2382E', '#2D63C8', '#4FB862', '#F2C12E']): rbox('Book', (0.4, 0.9, 1.2), (RX - 10.4 + i * 0.5, 8.4, 8.55), mat('book' + c, c, 0.6), None, 0.03)
MESS = []
rr = random.Random(21)
for k in range(26):
    c = rr.choice(['#E2382E', '#2D63C8', '#F2C12E', '#4FB862', '#FFFFFF', '#1E1E24', '#FF8FC0'])
    kind = rr.random(); x = RX + rr.uniform(-6, 9); y = rr.uniform(-6, 5)
    if kind < 0.45: o = rbox('Cloth', (rr.uniform(1.4, 2.6), rr.uniform(1.0, 2.0), 0.2), (x, y, 0.12), mat('cl' + c, c, 0.8), None, 0.08, rot=(0, 0, rr.uniform(0, 3)))
    elif kind < 0.7: o = rbox('Pizza', (2.2, 2.2, 0.3), (x, y, 0.16 + 0.3 * rr.randint(0, 2)), mat('pizzabox', '#D8B07A', 0.8), None, 0.03, rot=(0, 0, rr.uniform(0, 3)))
    else: o = rbox('Block', (0.8, 0.8, 0.8), (x, y, 0.4), mat('cl' + c, c, 0.5), None, 0.05, rot=(0, 0, rr.uniform(0, 3)))
    MESS.append(o)
for k in range(6): MESS.append(rbox('BedCloth', (1.8, 1.4, 0.2), (RX - 8.3 + rr.uniform(-2, 2), 3.6 + rr.uniform(-3, 3), 2.4), mat('cl#FF8FC0', '#FF8FC0', 0.8), None, 0.08, rot=(0, 0, rr.uniform(0, 3))))
ceiling_light(RX, 0, 11.9)

# ======================== KITCHEN (x=1000): white walls, wood floor, table with broccoli, door on back-left
KX = 1000.0
floor_tex('KFloor', 26, 20, tex_mat('ktiles', 'w_tiles.png', 0.4), (KX, 0, 0.01), 3)
KWALL = mat('kwall', '#F2EEE4', 0.85)
room_walls(KX, 26, 20, 12, KWALL, back_open=(3.5, 6.4, 7, 5))
window(KX + 3.5, 10.0, 6.4, 7, 5)
# hallway door (left part of the back wall, a recess with a darker hall behind)
rbox('KDoorF', (4.6, 0.6, 7.6), (KX - 7.5, 9.9, 3.8), WHITEP, None, 0.03); noshadow(box('KHall', (4.0, 0.62, 7.0), (KX - 7.5, 9.95, 3.5), mat('hall', '#BFA88A', 0.9)))
CAB = mat('cab', '#C8E0E8', 0.5); CTOP = mat('ctop', '#F6F6F6', 0.3)
rbox('Counter', (8, 3, 3.6), (KX + 3.5, 8.2, 1.8), CAB, None, 0.04); rbox('CTop', (8.4, 3.4, 0.3), (KX + 3.5, 8.2, 3.75), CTOP, None, 0.03)
rbox('Fridge', (4, 3.4, 9), (KX + 10.5, 7.8, 4.5), mat('fridge', '#F4F4F6', 0.3), None, 0.15); box('FHandle', (0.3, 0.3, 3), (KX + 9.2, 6.0, 5.5), mat('steel', '#5A606E', 0.4))
rbox('KTable', (8, 5, 0.4), (KX, 0, 3.4), mat('ktable', '#C8925A', 0.5), None, 0.05)
for dx in (-3.4, 3.4):
    for dy in (-2, 2): box('KTLeg', (0.4, 0.4, 3.2), (KX + dx, dy, 1.6), mat('ktable', '#C8925A', 0.5))
for dx in (-2.4, 2.4): rbox('KChair', (2.2, 2.2, 0.35), (KX + dx, -3.6, 2.0), mat('kchair', '#F2F2F2', 0.5), None, 0.05); rbox('KChairB', (2.2, 0.35, 2.6), (KX + dx, -4.6, 3.3), mat('kchair', '#F2F2F2', 0.5), None, 0.05)
noshadow(tex_plane('KCal', 3.2, 3.2, tex_mat('kcal', 'p_cal.png', 0.6), (KX - 11.0, 9.7, 7.0)))
ceiling_light(KX, 0, 11.9)
# broccoli
BROC_G = mat('broc', '#3E9A3A', 0.8); BROC_S = mat('brocs', '#8CC870', 0.8)
def broccoli(name, loc, s=1.0, parent=None):
    r_ = empty(name, loc, parent); rbox('BStem', (0.35, 0.35, 0.7), (0, 0, 0.35), BROC_S, r_, 0.05)
    for (dx, dy, dz, rs) in ((0, 0, 0.95, 0.45), (0.33, 0.1, 0.8, 0.34), (-0.32, 0.05, 0.82, 0.34), (0.05, 0.32, 0.8, 0.32), (0.02, -0.3, 0.82, 0.32)):
        obj_from(SPH, 'BHead', (dx, dy, dz), r_, BROC_G, (rs, rs, rs * 0.9))
    r_.scale = (s, s, s); return r_
PLATE = empty('Plate', HIDE); obj_from(CYL, 'PlateD', (0, 0, 0.08), PLATE, mat('plate', '#FAFAFA', 0.3), (1.5, 1.5, 0.16))
for k, (dx, dy) in enumerate(((0, 0), (0.6, 0.3), (-0.6, 0.2), (0.1, -0.6))): broccoli('PB', (dx, dy, 0.16), 0.55, PLATE)
BMOUNT = empty('BroccoliMountain', HIDE)
rr = random.Random(5)
for k in range(70):
    a = rr.uniform(0, 2 * math.pi); rad = rr.uniform(0, 4.0) ** 0.9; h = max(0.0, 4.5 - rad * 1.05)
    broccoli('MB', (rad * math.cos(a) * 0.9, rad * math.sin(a) * 0.6, h * rr.uniform(0.7, 1.0)), rr.uniform(0.8, 1.2), BMOUNT)
BOWL = None

# ======================== CLASSROOM (x=1500)
CX = 1500.0
floor_tex('CFloor', 30, 24, WOODF, (CX, 0, 0.01), 4)
CWALL = mat('cwall', '#EDE6D2', 0.85)
room_walls(CX, 30, 24, 13, CWALL)
rbox('Board', (14, 0.4, 6), (CX, 11.6, 7.0), mat('boardfr', '#B48A5A', 0.6), None, 0.05)
BOARD_M = tex_mat('board', 's_math.png', 0.8, emit=0.05); noshadow(tex_plane('BoardTex', 13.2, 5.4, BOARD_M, (CX, 11.35, 7.0)))
STAMP_M = tex_mat('stamp', 'p_stamp.png', 0.6, alpha=True)
STAMP_B = noshadow(tex_plane('StampBoard', 9, 4, STAMP_M, HIDE));
window(CX - 14.9, 2, 7, 7, 5, view=False); noshadow(tex_plane('CView', 30, 16, VIEW, (CX - 22, 2, 7), rot=(0, 0, math.radians(-90))))
for i, (px, png) in enumerate([(CX + 10.5, 'w_poster3.png'), (CX - 10.5, 'w_poster4.png')]): noshadow(tex_plane('CPoster', 2.4, 3.2, tex_mat('cposter%d' % i, png, 0.6), (px, 11.7, 7.4)))
noshadow(tex_plane('CMap', 6, 4, tex_mat('cmap', 'p_usmap.png', 0.6), (CX + 14.7, 2, 7.0), rot=(0, 0, math.radians(-90))))
MAP_M = MATS['cmap']
TDESK = rbox('TDesk', (7, 3.4, 3.6), (CX + 6, 7.0, 1.8), mat('tdesk', '#A86A3A', 0.5), None, 0.05)
noshadow(tex_plane('TName', 3.0, 0.75, tex_mat('tname', 's_teacher.png', 0.5), (CX + 6, 5.2, 3.95)))
DESKS = []
for row in range(3):
    for col in range(4):
        x = CX - 9 + col * 6; y = -6 + row * 5.0
        rbox('SDesk', (3.6, 2.4, 0.3), (x, y, 3.0), mat('sdesk', '#E8D8B8', 0.5), None, 0.03)
        for dx in (-1.5, 1.5): box('SLeg', (0.25, 0.25, 2.9), (x + dx, y, 1.45), mat('steel', '#5A606E', 0.4))
        rbox('SChair', (2.2, 2.0, 0.3), (x, y - 2.2, 1.9), mat('schair', '#2D63C8', 0.5), None, 0.04); rbox('SChairB', (2.2, 0.3, 2.0), (x, y - 3.1, 3.0), mat('schair', '#2D63C8', 0.5), None, 0.04)
        DESKS.append((x, y))
TESTS = []
for k in range(14):
    o = noshadow(tex_plane('Test', 2.0, 2.5, tex_mat('test', 'p_test.png', 0.7), HIDE, rot=(math.radians(-90), 0, 0))); TESTS.append(o)
TESTS_SK = []
for k in range(14):
    o = noshadow(tex_plane('TestSk', 2.0, 2.5, tex_mat('testsk', 'p_test_sk.png', 0.7), HIDE, rot=(math.radians(-90), 0, 0))); TESTS_SK.append(o)
for x in (CX - 6, CX + 6): ceiling_light(x, 0, 12.9)

# ======================== LIVING ROOM (x=2000): couch facing TV at back wall
LX = 2000.0
floor_tex('LFloor', 28, 22, WOODF, (LX, 0, 0.01), 4)
LWALL = mat('lwall', '#F0E8DA', 0.85)
room_walls(LX, 28, 22, 12, LWALL, back_open=(-9, 6.4, 5, 5))
window(LX - 9, 11.0, 6.4, 5, 5)
rbox('TVStand', (9, 2.4, 2.2), (LX + 2, 9.4, 1.1), mat('tvstand', '#3A3A44', 0.5), None, 0.04)
rbox('TV', (10, 0.5, 5.8), (LX + 2, 9.6, 5.6), mat('tvblk', '#121216', 0.3), None, 0.06)
TV_M = tex_mat('tvscr', 'tv_level.png', 0.3, emit=1.0); TVS = noshadow(tex_plane('TVScr', 9.4, 5.3, TV_M, (LX + 2, 9.33, 5.6)))
bpy.ops.object.light_add(type='AREA', location=(LX + 2, 8.6, 5.6), rotation=(math.radians(-90), 0, 0)); TVGLOW = bpy.context.object
TVGLOW.data.size = 9.0; TVGLOW.data.energy = 0.0; TVGLOW.data.color = (0.55, 0.75, 1.0)
COUCH = mat('couch', '#5A7FB8', 0.8)
rbox('CouchSeat', (11, 4, 1.6), (LX + 2, -4, 1.3), COUCH, None, 0.2); rbox('CouchBack', (11, 1.4, 4), (LX + 2, -6.2, 2.5), COUCH, None, 0.2)
for dx in (-6.0, 6.0): rbox('CouchArm', (1.4, 5.4, 2.8), (LX + 2 + dx, -4.6, 1.9), COUCH, None, 0.2)
noshadow(tex_plane('LRug', 12, 8, mat('lrug', '#E8C8A0', 0.9), (LX + 2, 2.5, 0.03), rot=(math.radians(-90), 0, 0)))
rbox('Lamp', (0.4, 0.4, 7), (LX + 10.5, 7.5, 3.5), mat('steel', '#5A606E', 0.4), None, 0.05); obj_from(CYL, 'LampShade', (LX + 10.5, 7.5, 7.4), None, mat('shade', '#FFF4D8', 0.6, '#FFE8B0', 1.5), (1.0, 1.0, 1.4))
rbox('Pot', (1.6, 1.6, 1.6), (LX - 11, 8.5, 0.8), mat('pot', '#C8673A', 0.6), None, 0.1); obj_from(SPH, 'Plant', (LX - 11, 8.5, 3.0), None, LEAF, (1.6, 1.6, 2.2))
rbox('Nightstand', (2.6, 2.4, 2.6), (LX - 6.6, -4.5, 1.3), mat('deskw', '#F2F0EA', 0.5), None, 0.04)
rbox('Clock', (1.8, 0.9, 0.9), (LX - 6.6, -4.5, 3.05), mat('clockb', '#1E1E24', 0.4), None, 0.08)
noshadow(tex_plane('ClockScr', 1.5, 0.75, tex_mat('clockscr', 'p_clock.png', 0.3, emit=2.0), (LX - 6.6, -4.96, 3.05)))
ceiling_light(LX, 0, 11.9)
NAMEPLATE = empty('Nameplate', HIDE); rbox('NPBase', (3.0, 0.8, 0.8), (0, 0, 0.4), mat('npb', '#3A2A1E', 0.5), NAMEPLATE, 0.04); rbox('NPDesk', (6.0, 2.6, 2.6), (0, 0.4, -1.3), mat('deskw', '#F2F0EA', 0.5), NAMEPLATE, 0.04)
noshadow(tex_plane('NPTex', 2.8, 0.7, tex_mat('npassist', 's_assist.png', 0.4, emit=0.2), (0, -0.42, 0.45), parent=NAMEPLATE))

# ======================== BEACH (x=2500)
BX = 2500.0
box('Sand', (300, 120, 1), (BX, -30, -0.49), noise_mat('sand', '#EED9A4', '#F5E4B6', 2.0, 0.95))
SEA = mat('sea', '#3FA6D8', 0.15); box('Sea', (400, 200, 1), (BX, 130, -0.7), SEA)
box('Foam', (300, 1.2, 0.05), (BX, 30.3, 0.02), mat('foam', '#FFFFFF', 0.6))
def umbrella(x, y, c1, c2):
    box('UPole', (0.25, 0.25, 7), (x, y, 3.5), WHITEP)
    for k in range(8):
        obj_from(SPIKE, 'UCan', (x, y, 7.6), None, mat('um' + (c1 if k % 2 else c2), c1 if k % 2 else c2, 0.6), (3.4, 0.9, -1.4), (0, 0, math.radians(22.5 * 2 * k)))
umbrella(BX - 6, 8, '#E2382E', '#FFFFFF'); umbrella(BX + 12, 14, '#2D63C8', '#F2C12E')
noshadow(tex_plane('Towel', 3, 6, mat('towel', '#FF8FC0', 0.9), (BX - 3, 6, 0.04), rot=(math.radians(-90), 0, 0)))
def palm(x, y):
    for k in range(6): rbox('PTrunk', (0.9, 0.9, 2.2), (x + 0.15 * k, y, 1.1 + 2.1 * k), mat('ptrunk', '#9A6A3A', 0.9), None, 0.08, rot=(0, math.radians(4), 0))
    for k in range(6): obj_from(SPIKE, 'PLeaf', (x + 0.9, y, 12.6), None, LEAF2, (1.4, 0.3, 5), (math.radians(105), 0, math.radians(60 * k)))
palm(BX - 16, 16); palm(BX + 20, 20)
CHAIRB = empty('DeckChair', (BX + 4, 4, 0))
for k in range(5): rbox('DCSlat', (3.2, 0.9, 0.2), (0, -2.2 + k * 0.85, 1.4 + (0.55 * (k - 2) if k > 2 else 0)), mat('dc', '#F2F2F2', 0.6), CHAIRB, 0.03, rot=(math.radians(-35 if k > 2 else 0), 0, 0))
for dx in (-1.5, 1.5): box('DCLeg', (0.2, 4.2, 0.2), (dx, 0, 1.2), mat('dcleg', '#2D63C8', 0.5), CHAIRB)
RETSIGN = empty('RetSign', HIDE); box('RSPost', (0.25, 0.25, 4), (0, 0, 2), mat('trunk', '#7A5232', 0.9), RETSIGN); noshadow(tex_plane('RS', 3.4, 1.7, tex_mat('sign_ret', 's_retired.png', 0.6), (0, -0.15, 4.4), parent=RETSIGN))

# ======================== SNOW TOWN (x=3000): snow ground, snowy houses, pines, Christmas tree, Santa's door
NX = 3000.0
SNOWM = noise_mat('snow', '#EEF2F8', '#FFFFFF', 1.5, 0.85)
box('SnowGround', (400, 300, 1), (NX, 0, -0.48), SNOWM)
def snow_house(x, y, idx):
    root = empty('SHouse', (x, y, 0))
    rbox('SHBody', (14, 10, 9), (0, 0, 4.5), mat('shw%d' % (idx % 3), ['#B5583F', '#E8E2D0', '#7A9A8A'][idx % 3], 0.8), root, 0.06)
    obj_from(PRISM, 'SHRoof', (0, 0, 9), root, SNOWM, (15.4, 11.4, 3.8))
    rbox('SHDoor', (2.4, 0.3, 4.2), (-3.0, -5.05, 2.1), mat('sdoor', '#2E7D4F', 0.45), root, 0.04)
    gl = mat('swglass', '#FFE9A8', 0.2, '#FFD878', 2.0)
    for wx in (1.6, 4.6): rbox('SWinF', (2.4, 0.3, 2.6), (wx, -5.05, 3.4), WHITEP, root, 0.03); rbox('SWin', (2.0, 0.34, 2.2), (wx, -5.07, 3.4), gl, root, 0.02)
    for k in range(14):   # fairy lights along the roof edge
        obj_from(SPH, 'Bulb', (-6.8 + k * 1.05, -5.4, 8.9), root, mat('bulb%d' % (k % 4), ['#FF4040', '#40D060', '#FFD040', '#4080FF'][k % 4], 0.3, ['#FF4040', '#40D060', '#FFD040', '#4080FF'][k % 4], 6.0), (0.18, 0.18, 0.18))
    return root
for i, xx in enumerate(range(-48, 49, 18)): snow_house(NX + xx, 22, i)
def pine(x, y, s=1.0, lights=False):
    rbox('PineT', (0.8 * s, 0.8 * s, 2 * s), (x, y, 1 * s), TRUNK, None, 0.05)
    for k in range(3):
        obj_from(SPIKE, 'PineL', (x, y, (1.6 + 1.9 * k) * s), None, mat('pine', '#2E6E3E', 0.9), ((4.4 - 1.1 * k) * s, (4.4 - 1.1 * k) * s, 3.2 * s))
        obj_from(SPIKE, 'PineS', (x, y, (2.6 + 1.9 * k) * s), None, SNOWM, ((2.6 - 0.7 * k) * s, (2.6 - 0.7 * k) * s, 2.2 * s))
    if lights:
        rr_ = random.Random(int(x))
        for k in range(26):
            h = rr_.uniform(1.8, 7.4); rad = (4.4 - (h - 1.6) / 1.9 * 1.1) * s * 0.42; a = rr_.uniform(0, 2 * math.pi)
            c = ['#FF4040', '#40D060', '#FFD040', '#4080FF'][k % 4]; obj_from(SPH, 'TBulb', (x + rad * math.cos(a), y + rad * math.sin(a), h * s), None, mat('bulb' + c, c, 0.3, c, 6.0), (0.22 * s, 0.22 * s, 0.22 * s))
        obj_from(SPIKE, 'TStar', (x, y, 8.4 * s), None, mat('tstar', '#FFD040', 0.3, '#FFD040', 4.0), (0.9 * s, 0.3 * s, 1.0 * s))
for k in range(30):
    rr = random.Random(100 + k); pine(NX + rr.uniform(-70, 70), rr.uniform(32, 80), rr.uniform(1.4, 2.2))
pine(NX + 6, 8, 1.6, lights=True)
for k in range(8): pine(NX - 30 + k * 9, -44, 1.2)
rbox('Bench', (6, 1.6, 0.4), (NX - 8, 4, 1.6), mat('bench', '#8A5A30', 0.7), None, 0.04); rbox('BenchSnow', (6, 1.6, 0.3), (NX - 8, 4, 1.95), SNOWM, None, 0.1)
for dx in (-2.6, 2.6): box('BenchLeg', (0.3, 1.4, 1.6), (NX - 8 + dx, 4, 0.8), mat('steel', '#5A606E', 0.4))
SNOWF = [obj_from(SPH, 'Flake', HIDE, None, mat('flake', '#FFFFFF', 0.5, '#FFFFFF', 0.6), (0.09, 0.09, 0.09)) for _ in range(90)]
# Santa's red house door (close set)
SANTA_H = snow_house(NX + 60, 22, 0)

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
FLAG = noshadow(tex_plane('Flag', 6, 4, tex_mat('flag', 'w_flag.png', 0.7), (SCX + 21.2, 14, 19.6)))
BANNER = empty('Banner', (SCX, 25.0, 8.6))
BAN_M = tex_mat('banner', 's_year.png', 0.6, emit=0.1)
noshadow(tex_plane('BanFront', 18, 4.5, BAN_M, (0, 0, 0), parent=BANNER))
BAN_M2 = tex_mat('banner2', 's_skipped.png', 0.6, emit=0.1)
noshadow(tex_plane('BanBack', 18, 4.5, BAN_M2, (0, 0.02, 0), rot=(0, math.pi, math.pi), parent=BANNER))
for k in range(10): tree(SCX - 40 + k * 9 if abs(k - 4.5) > 1.5 else SCX + 60, 4 if k % 2 else -12, 1.3)
SIGNS = []
for k in range(6):
    sg = empty('KidSign', HIDE); box('KSStick', (0.25, 0.25, 4), (0, 0, -2), mat('trunk', '#7A5232', 0.9), sg)
    noshadow(tex_plane('KSBoard', 3.2, 2.0, tex_mat('ksign%d' % (k % 2), 's_skipmon.png' if k % 2 == 0 else 's_skipmon2.png', 0.6), (0, -0.15, 0.6), parent=sg)); SIGNS.append(sg)

# ======================== STAGE / AUDITORIUM (x=4000)
STX = 4000.0
floor_tex('StFloor', 50, 40, WOODF, (STX, -6, 0.01), 4)
SWALL = mat('swall', '#E8E0CC', 0.85)
room_walls(STX, 50, 40, 20, SWALL)
rbox('Stage', (34, 12, 3), (STX, 12, 1.5), mat('stagewood', '#A86A3A', 0.5), None, 0.04)
floor_tex('StageTop', 34, 12, WOODF, (STX, 12, 3.02), 3)
CURT = mat('curtain', '#B01E2E', 0.8)
for k in range(9):
    for s in (-1, 1): rbox('Curtain', (1.4, 1.2, 17), (STX + s * (16.5 - k * 1.2), 17.2, 11.5), CURT, None, 0.3)
rbox('Valance', (36, 1.4, 3), (STX, 17.0, 18.5), CURT, None, 0.2)
noshadow(tex_plane('GradBanner', 16, 4, tex_mat('sign_grad', 's_grad.png', 0.6, emit=0.15), (STX, 17.4, 14.5)))
PODIUM = empty('Podium', (STX + 6, 9, 3)); rbox('PodBox', (3.2, 2.4, 4.4), (0, 0, 2.2), mat('podium', '#6A3A20', 0.5), PODIUM, 0.04)
box('MicStand', (0.12, 0.12, 2.0), (0, -0.6, 5.2), mat('steel', '#5A606E', 0.4), PODIUM); obj_from(SPH, 'Mic', (0, -0.9, 6.2), PODIUM, mat('mic', '#1E1E24', 0.3), (0.3, 0.3, 0.42))
PIANO = empty('Piano', (STX - 7, 11, 3)); rbox('PBody', (6, 3, 4), (0, 0, 2.6), mat('piano', '#141418', 0.2), PIANO, 0.06)
rbox('PKeys', (5.6, 1.2, 0.3), (0, -1.9, 2.5), WHITE, PIANO, 0.02)
for k in range(13): box('PBlack', (0.18, 0.7, 0.16), (-2.6 + k * 0.43, -1.7, 2.7), mat('piano', '#141418', 0.2), PIANO)
for dx in (-2.6, 2.6): box('PLeg', (0.4, 0.4, 1.0), (dx, -1, 0.5), mat('piano', '#141418', 0.2), PIANO)
EASEL = empty('Easel', (STX + 9, 13, 3)); box('ELeg', (0.3, 0.3, 8), (-2, 0.3, 4), mat('trunk', '#7A5232', 0.9), EASEL); box('ELeg', (0.3, 0.3, 8), (2, 0.3, 4), mat('trunk', '#7A5232', 0.9), EASEL)
REC_M = tex_mat('recital', 's_recital.png', 0.6, emit=0.1); noshadow(tex_plane('RecBoard', 6.4, 3.2, REC_M, (0, 0, 5.6), parent=EASEL))
for row in range(4):
    for col in range(8):
        x = STX - 14 + col * 4; y = -2 - row * 4.2
        rbox('AChair', (3, 2.6, 0.4), (x, y, 1.8), mat('achair', '#7A1E2E', 0.7), None, 0.06); rbox('AChairB', (3, 0.4, 3), (x, y - 1.3, 3.2), mat('achair', '#7A1E2E', 0.7), None, 0.06)
for x in (STX - 10, STX + 10): ceiling_light(x, 0, 19.9, 6, 2)

# ======================== SPACE (x=5000): Earth, stars
SPX = 5000.0
bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=20, location=(SPX, 60, 0)); EARTH = bpy.context.object; EARTH.name = 'Earth'
EARTH.data.materials.append(tex_mat('earth', 'w_earth.png', 0.6, emit=0.25)); bpy.ops.object.shade_smooth()
ATMO = obj_from(SPH, 'Atmo', (SPX, 60, 0), None, mat('atmo', '#8FD0FF', 0.5, '#8FD0FF', 0.6), (20.6, 20.6, 20.6))
ATMO.data = ATMO.data   # shared sphere mesh
try:
    am = MATS['atmo']; am.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = 0.25; am.surface_render_method = 'BLENDED'
except Exception as e: print('ATMOERR', e)
STARM = mat('star', '#FFFFFF', 0.5, '#FFFFFF', 8.0, grain=0)
rr = random.Random(77)
for k in range(400):
    a = rr.uniform(0, 2 * math.pi); e_ = rr.uniform(-1, 1); R = 400
    obj_from(SPH, 'Star', (SPX + R * math.cos(a) * math.sqrt(1 - e_ * e_), 60 + R * math.sin(a) * math.sqrt(1 - e_ * e_), R * e_), None, STARM, (0.6, 0.6, 0.6))
SKIPFX = obj_from(SPH, 'SkipRing', HIDE, None, mat('skipring', '#FFFFFF', 0.3, '#BFE8FF', 3.0, grain=0), (1, 1, 0.02))

# ======================== YEAR 3000 CITY (x=5500)
FX = 5500.0
box('FGround', (400, 400, 1), (FX, 0, -0.5), mat('fground', '#8E96A8', 0.4))
box('FRoad', (14, 400, 0.06), (FX, 0, 0.03), mat('froad', '#3A4050', 0.4))
for s in (-1, 1): box('FGlow', (0.4, 400, 0.05), (FX + s * 6.8, 0, 0.08), mat('fglow', '#8FE3FF', 0.3, '#8FE3FF', 6.0))
rr = random.Random(30)
for k in range(40):
    x = FX + rr.choice((-1, 1)) * rr.uniform(16, 70); y = rr.uniform(-20, 200); h = rr.uniform(25, 90); w = rr.uniform(8, 14)
    c = rr.choice(['#F4F6FA', '#8FB8E8', '#B8A0E8', '#7FD0D8', '#F2B8D8', '#DCE6F2'])
    rbox('Tower', (w, w, h), (x, y, h / 2), mat('tower' + c, c, 0.25), None, 0.6)
    for z in range(6, int(h), 6): box('TStrip', (w + 0.1, w + 0.1, 0.6), (x, y, z), mat('tstrip', '#7FD8FF', 0.2, '#7FD8FF', 3.0))
    if rr.random() < 0.4: obj_from(SPH, 'TDome', (x, y, h), None, mat('tdome', '#8FE3FF', 0.1, '#8FE3FF', 0.8), (w * 0.4, w * 0.4, w * 0.3))
FCARS = []
for k in range(8):
    fc = empty('FlyCar', HIDE); c = ['#E2382E', '#F2F2F2', '#2D63C8', '#F2C12E', '#FF8FC0'][k % 5]
    rbox('FCBody', (5, 2.6, 1.2), (0, 0, 0), mat('fcar' + c, c, 0.2), fc, 0.4); obj_from(SPH, 'FCDome', (0.3, 0, 0.6), fc, mat('fcglass', '#8FE3FF', 0.05, '#8FE3FF', 0.4), (1.6, 1.1, 0.8))
    obj_from(CYL, 'FCGlow', (0, 0, -0.7), fc, mat('fcglow', '#8FE3FF', 0.3, '#8FE3FF', 8.0), (1.6, 1.0, 0.1)); FCARS.append(fc)
Y3K = empty('Y3KSign', (FX, 40, 0)); box('YPost', (0.5, 0.5, 10), (-6, 0, 5), mat('steel', '#C8CCD4', 0.3), Y3K); box('YPost', (0.5, 0.5, 10), (6, 0, 5), mat('steel', '#C8CCD4', 0.3), Y3K)
noshadow(tex_plane('Y3K', 16, 6, tex_mat('sign_y3k', 's_y3000.png', 0.5, emit=0.5), (0, -0.3, 12), parent=Y3K))
WIFI = empty('WifiSign', (FX + 14, 20, 0)); box('WPost', (0.5, 0.5, 8), (0, 0, 4), mat('steel', '#C8CCD4', 0.3), WIFI)
noshadow(tex_plane('Wifi', 10, 3.75, tex_mat('sign_wifi', 's_wifi.png', 0.5, emit=0.5), (0, -0.3, 9.8), parent=WIFI))

# ======================== BATHROOM MIRROR (x=6000): mirror = window into a duplicated room where the "reflection" stands
MX = 6000.0
floor_tex('MFloor', 20, 30, tex_mat('mtiles', 'w_tiles.png', 0.3), (MX, 4, 0.01), 3)
MT = tex_mat('mwall', 'w_tiles.png', 0.4)
for ((w_, h_), loc) in (((7.0, 13), (MX - 6.5, 3.0, 6.5)), ((7.0, 13), (MX + 6.5, 3.0, 6.5)), ((6.0, 2.4), (MX, 3.0, 1.2)), ((6.0, 1.5), (MX, 3.0, 12.25))):
    wall_tex('MirWall', w_, h_, MT, loc, 3.0)
for (sz, lc) in (((0.4, 0.5, 9.5), (MX - 3.1, 2.9, 6.9)), ((0.4, 0.5, 9.5), (MX + 3.1, 2.9, 6.9)), ((6.6, 0.5, 0.4), (MX, 2.9, 2.2)), ((6.6, 0.5, 0.4), (MX, 2.9, 11.25))):
    rbox('MirFrame', sz, lc, mat('mframe', '#D8B04A', 0.3), None, 0.05)
wall_tex('MirBack', 20, 13, MT, (MX, 16, 6.5), 3.0)
for s in (-1, 1): wall_tex('MirSide', 14, 13, MT, (MX + s * 6, 9.5, 6.5), 3.0, rot=(0, 0, math.radians(90 * s)))
rbox('Sink', (5, 2.4, 0.8), (MX, 1.6, 2.9), WHITE, None, 0.1); box('SinkLeg', (1.2, 1.2, 2.5), (MX, 1.8, 1.25), WHITE)
ceiling_light(MX, 9, 12.9, 4, 1.2)
GLASS_TINT = noshadow(tex_plane('MirTint', 6.0, 9.0, mat('mirtint', '#DDEEFF', 0.05), (MX, 2.85, 6.9)))
try:
    mtm = MATS['mirtint']; mtm.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = 0.12; mtm.surface_render_method = 'BLENDED'
except Exception as e: print('MIRERR', e)

# ======================== INSERT TABLE (x=6500): neutral wood desk top for paper / prop inserts
IX = 6500.0
floor_tex('ITable', 30, 30, WOODF, (IX, 0, 3.0), 4)
box('ITableBody', (30, 30, 3), (IX, 0, 1.5), mat('itb', '#8A5A30', 0.7))
wall('IWall', (40, 0.5, 20), (IX, 12, 10), mat('iwall', '#E8E2D0', 0.85))
PAPER = noshadow(tex_plane('Paper', 6, 4, tex_mat('paper', 'p_detention.png', 0.7), HIDE, rot=(math.radians(-90), 0, 0)))
PAPER_M = MATS['paper']
