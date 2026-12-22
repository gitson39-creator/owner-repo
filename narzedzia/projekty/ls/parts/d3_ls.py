# ======================== I GOT LOCKED IN MY SCHOOL FOR 100 DAYS: hallway, gym, basement, vent, closet, props, UI
def _asp(png):
    im = bpy.data.images.load(os.path.join(ROOT, 'tex', png), check_existing=True); w, h = im.size; return w / h
def ui_plane(name, png, h, emit=1.2):
    return noshadow(tex_plane(name, h * _asp(png), h, tex_mat('ui_' + name, png, 0.6, emit=emit, alpha=True), HIDE))
GOLDM = mat('trgold', '#F2C12E', 0.25, metal=0.8)
NUGM = mat('nugget', '#D9A040', 0.65, grain=1.4)
GREYM = mat('lgrey', '#9AA0AC', 0.4, metal=0.4)
# ---- HALLWAY (x=10000): 60 x 16, lockers on the back wall (y=+8), trophy case, front doors, clock, bathroom door
HX = 10000.0
HTILE = tex_mat('htile', 'w_tiles.png', 0.12, grain=0.3)
floor_tex('HFloor', 60, 16, HTILE, (HX, 0, 0.01), 3)
HWALL = mat('hwall', '#E9E2CC', 0.85)
room_walls(HX, 60, 16, 13, HWALL)
box('HStripe', (60, 0.1, 0.8), (HX, 7.7, 8.4), mat('hstripe', '#2D63C8', 0.5))
LOCKM = [mat('lock0', '#3A72C8', 0.45, metal=0.3), mat('lock1', '#3366BA', 0.45, metal=0.3)]
LOCKERS = {}
def locker_x(i): return HX - 21.0 + i * 1.9
for i in range(14):
    x = locker_x(i)
    if i == 6: continue                     # Max's locker is a door group
    rbox('Locker', (1.8, 1.4, 7.0), (x, 7.3, 3.6), LOCKM[i % 2], None, 0.03)
    for z in (5.8, 6.1, 6.4): box('LVent', (1.0, 0.05, 0.08), (x, 6.58, z), mat('lvent', '#1E2A44', 0.6))
    box('LHandle', (0.12, 0.08, 0.6), (x + 0.6, 6.56, 3.8), GREYM)
MLX = locker_x(6)
rbox('MLockBack', (1.8, 0.2, 7.0), (MLX, 7.95, 3.6), mat('mlback', '#1A2238', 0.8), None, 0.02)
for sx in (-1, 1): box('MLockSide', (0.1, 1.4, 7.0), (MLX + sx * 0.9, 7.3, 3.6), LOCKM[0])
MLDOOR = empty('MLDoor', (MLX - 0.9, 6.6, 0.1))     # hinge on the left edge, opens toward -Y (rot z negative)
rbox('MLDoorP', (1.8, 0.12, 7.0), (0.9, 0, 3.5), LOCKM[0], MLDOOR, 0.03)
for z in (5.7, 6.0, 6.3): box('MLVent', (1.0, 0.05, 0.08), (0.9, -0.07, z), mat('lvent', '#1E2A44', 0.6), MLDOOR)
box('MLHandle', (0.12, 0.08, 0.6), (1.5, -0.08, 3.7), GREYM, MLDOOR)
noshadow(tex_plane('MLTag', 0.9, 0.45, tex_mat('mltag', 'p_maxtag.png', 0.5), (0.9, -0.07, 4.9), parent=MLDOOR))
MLOCK_P = V3((MLX, 6.2, 0))
# trophy case (Max can stand inside: inner 4.6 x 1.8 x 6.4, floor z=0.6)
TCX = HX + 9.0
_tw = mat('tcwood', '#7A4A2A', 0.5)
rbox('TCBase', (6.0, 2.6, 0.6), (TCX, 6.6, 0.3), _tw, None, 0.04); rbox('TCTop', (6.0, 2.6, 0.5), (TCX, 6.6, 7.25), _tw, None, 0.04)
for sx in (-1, 1): rbox('TCSide', (0.4, 2.6, 7.0), (TCX + sx * 2.8, 6.6, 3.5), _tw, None, 0.04)
box('TCBack', (5.6, 0.2, 6.4), (TCX, 7.85, 3.8), mat('tcback', '#2A2A54', 0.7))
rbox('TCLight', (5.2, 0.3, 0.12), (TCX, 6.4, 6.9), mat('tclight', '#FFFFFF', 0.3, '#FFF6D8', 3.0), None, 0.03)
TC_SHELF = rbox('TCShelf', (5.2, 1.4, 0.12), (TCX, 7.1, 4.6), mat('tcglass', '#DDEEFF', 0.1), None, 0.02)
TROPHIES = []
for k, dx in enumerate((-1.9, -0.9, 0.9, 1.9)):
    g = empty('Troph%d' % k, (TCX + dx, 7.2, 4.66)); obj_from(CYL, 'TrB', (0, 0, 0.15), g, _tw, (0.3, 0.3, 0.3)); obj_from(CYL, 'TrS', (0, 0, 0.6), g, GOLDM, (0.08, 0.08, 0.6))
    obj_from(SPH, 'TrC', (0, 0, 1.15), g, GOLDM, (0.34, 0.34, 0.4)); TROPHIES.append(g)
PIC_M = tex_mat('tcpic', 'p_maxpic.png', 0.5, emit=0.3)
TCPIC = noshadow(tex_plane('TCPic', 1.6, 2.0, PIC_M, (TCX, 7.7, 2.2)))
# front doors (back wall, right): double doors with windows; summer sign
FDX = HX + 21.0
rbox('FDFrame', (8.6, 0.6, 8.6), (FDX, 7.8, 4.3), mat('fdframe', '#C8CCD4', 0.3, metal=0.6), None, 0.05)
for sx in (-1, 1):
    rbox('FDoor', (3.9, 0.4, 7.8), (FDX + sx * 2.0, 7.5, 3.9), mat('fdoor', '#2D63C8', 0.4), None, 0.04)
    box('FDWin', (2.6, 0.45, 3.0), (FDX + sx * 2.0, 7.48, 5.2), mat('fdwin', '#BFE0FF', 0.1, '#DDEEFF', 0.6))
    box('FDBar', (3.0, 0.5, 0.25), (FDX + sx * 2.0, 7.44, 3.6), GREYM)
CHAIN = empty('Chain', HIDE)
for k in range(9): obj_from(SPH, 'ChainL', (-1.6 + k * 0.4, 0, 0.2 * math.sin(k * 0.9)), CHAIN, GREYM, (0.24, 0.1, 0.16))
rbox('Padlock', (0.7, 0.4, 0.8), (0, -0.1, -0.2), GOLDM, CHAIN, 0.1)
SIGN_M = tex_mat('fdsign', 'p_summer.png', 0.5, emit=0.25)
FDSIGN = noshadow(tex_plane('FDSign', 3.4, 2.6, SIGN_M, (FDX, 7.2, 5.4)))
# clock + bathroom door + windows with bars
CLOCK_M = tex_mat('hclock', 'p_clock9.png', 0.4, emit=0.4)
obj_from(CYL, 'HClockR', (HX - 8.0, 7.85, 10.4), None, mat('clockr', '#1E1E24', 0.4), (1.3, 1.3, 0.2), rot=(math.radians(90), 0, 0))
noshadow(tex_plane('HClock', 2.2, 2.2, CLOCK_M, (HX - 8.0, 7.7, 10.4)))
BATHX = HX - 26.0
rbox('BathDoor', (3.6, 0.3, 7.6), (BATHX, 7.8, 3.8), mat('bathd', '#C86A3A', 0.5), None, 0.04)
BATH_M = tex_mat('bathsign', 'p_bath.png', 0.5, emit=0.2)
BATHSIGN = noshadow(tex_plane('BathSign', 2.6, 1.6, BATH_M, (BATHX, 7.6, 5.4)))
ceiling_light(HX - 15, 0, 12.9); ceiling_light(HX + 15, 0, 12.9)
# ---- GYM (x=10600): 50 x 36, hoop on the back wall, jello pool (box rising from the floor)
GX = 10600.0
floor_tex('GFloor', 50, 36, WOODF, (GX, 0, 0.01), 5)
GWALL = mat('gwall', '#E2DCC8', 0.85)
room_walls(GX, 50, 36, 16, GWALL)
box('GLine', (0.3, 36, 0.03), (GX, 0, 0.03), mat('gline', '#FFFFFF', 0.5)); obj_from(CYL, 'GCirc', (GX, 0, 0.025), None, mat('gcirc', '#D9262E', 0.5), (4, 4, 0.02))
rbox('Backboard', (7, 0.3, 4.6), (GX, 17.4, 11.0), WHITE, None, 0.04); obj_from(CYL, 'Hoop', (GX, 16.2, 9.0), None, mat('hoop', '#F26A1A', 0.4), (1.0, 1.0, 0.08))
for k in range(4): rbox('Bleach', (14, 2.0, 1.2 + k * 1.2), (GX - 17.0, 12.5 - k * 2.0, (1.2 + k * 1.2) / 2), mat('bleach', '#C8945E', 0.6), None, 0.03)
GMATS = []
for k in range(3): GMATS.append(rbox('GMat', (6, 3.6, 0.6), (GX + 16.0, 12.0 - k * 4.2, 0.3), mat('gmat', '#2D63C8', 0.6), None, 0.12))
noshadow(tex_plane('GBanner', 12, 3, tex_mat('s_gym', 's_gym.png', 0.5, emit=0.15), (GX, 17.7, 14.2)))
for x in (GX - 12, GX + 12):
    box('SprPipe', (0.3, 34, 0.3), (x, 0, 15.2), GREYM)
    for y in (-10, 0, 10): obj_from(CYL, 'SprHead', (x, y, 14.9), None, GREYM, (0.3, 0.3, 0.3))
JELLO_M = mat('jello', '#F0304A', 0.08, '#FF4A6A', 0.35)
JELLO = rbox('Jello', (46, 32, 6.0), (GX, -0.5, -3.1), JELLO_M, None, 0.6)   # top at z = location.z + 3.0
JELLO_Z0 = -3.1
JBOX = [rbox('JBox%d' % k, (0.9, 0.5, 1.2), HIDE, mat('jbox', '#F04A8A', 0.6), None, 0.05) for k in range(24)]
DROPS = [obj_from(SPH, 'Drop%d' % k, HIDE, None, mat('dropw', '#8FC8F0', 0.1, '#BFE4FF', 0.6), (0.1, 0.1, 0.22)) for k in range(30)]
for x in (GX - 15, GX, GX + 15): ceiling_light(x, 0, 15.9, 5, 1.4)
# ---- BASEMENT (x=11200): 40 x 30 concrete, boiler at the back, crates, nugget crumbs (night sky + warm lamp)
BX = 11200.0
CONC = noise_mat('conc', '#6E6E72', '#7A7A7E', 3.0, 0.9)
box('BFloor', (40, 30, 0.1), (BX, 0, -0.04), CONC)
BWALL = mat('bwall', '#4E4E56', 0.9)
room_walls(BX, 40, 30, 12, BWALL)
box('BCeil', (40, 30, 0.4), (BX, 0, 12.2), mat('bceil', '#3A3A40', 0.9))
_rust = mat('rust', '#8A4A2A', 0.6, metal=0.3)
obj_from(CYL, 'Boiler', (BX + 2.0, 10.0, 5.0), None, _rust, (4.0, 4.0, 5.0)); obj_from(SPH, 'BoilerT', (BX + 2.0, 10.0, 10.0), None, _rust, (4.0, 4.0, 1.6))
for k, (x, z) in enumerate([(-6.0, 9.0), (-6.0, 6.0), (10.0, 8.0)]): box('BPipe', (8.0, 0.6, 0.6), (BX + 2.0 + x, 11.0, z), GREYM)
for x in (BX - 12.0, BX + 12.0): box('BPipeV', (0.6, 0.6, 12), (x, 13.5, 6), GREYM)
obj_from(SPH, 'BGauge', (BX + 2.0, 5.95, 6.0), None, mat('gauge', '#F2F2F2', 0.3, '#FFFFFF', 0.5), (0.8, 0.2, 0.8))
for k, (x, y, s) in enumerate([(-14, 8, 3.0), (-11, 10, 2.2), (14, 6, 3.4), (12, 10, 2.4), (-15, -4, 2.6)]): rbox('Crate', (s, s, s), (BX + x, y, s / 2), mat('crate', '#A8784A', 0.7), None, 0.05)
CRUMBS = []
for k in range(26):
    rd = random.Random(500 + k); CRUMBS.append(rbox('Crumb', (rd.uniform(0.4, 1.0), rd.uniform(0.3, 0.8), rd.uniform(0.2, 0.4)), (BX + rd.uniform(-17, 17), rd.uniform(-12, 4), 0.15), NUGM, None, 0.12))
rbox('BStairs', (5, 8, 0.3), (BX - 14.0, -9.0, 3.0), mat('stairw', '#A86A3A', 0.6), None, 0.02, rot=(math.radians(-25), 0, 0))
BDOOR = rbox('BDoor', (4.0, 0.3, 7.0), (BX - 14.0, -14.6, 6.5), mat('bdoor', '#5A3A22', 0.6), None, 0.03)
# ---- VENT (x=11800): square duct 5 x 5 along +Y, length 60 (closed: lamp inside)
VX = 11800.0
_vm = mat('vent', '#A8AEB8', 0.35, metal=0.6)
box('VFloor', (5, 60, 0.2), (VX, 20, 0.0), _vm); box('VTop', (5, 60, 0.2), (VX, 20, 5.0), _vm)
for sx in (-1, 1): box('VSide', (0.2, 60, 5.2), (VX + sx * 2.5, 20, 2.5), _vm)
for y in range(-8, 50, 6): box('VSeam', (5.1, 0.15, 0.1), (VX, y, 0.12), mat('vseam', '#7A808A', 0.4))
VGRATE = empty('VGrate', (VX, 49.0, 2.5))
for k in range(7): box('VGB', (4.6, 0.2, 0.2), (0, 0, -2.1 + k * 0.7), mat('vgrate', '#D8DCE4', 0.3), VGRATE)
noshadow(tex_plane('VLightEnd', 5, 5, mat('vlend', '#FFFFFF', 0.4, '#FFF6E0', 3.0), (VX, 49.6, 2.5)))
# ---- SUPPLY CLOSET (x=12400): 16 x 12, shelves, sleeping bag, tiny TV, 1998 calendar, tally wall
QX = 12400.0
floor_tex('QFloor', 16, 12, TILE, (QX, 0, 0.01), 3)
QWALL = mat('qwall', '#C8C0A8', 0.9)
room_walls(QX, 16, 12, 11, QWALL)
for z in (3.0, 6.0, 9.0): rbox('QShelf', (10, 1.8, 0.25), (QX + 1.0, 5.0, z), mat('qshelf', '#8A6A4A', 0.6), None, 0.02)
for k in range(10):
    rd = random.Random(900 + k); c = ['#F2F2F2', '#3A9AE0', '#E8D040', '#E05A3A', '#7AC850'][k % 5]
    rbox('QBottle', (0.6, 0.6, rd.uniform(1.0, 1.8)), (QX - 3.0 + k * 1.0, 5.0, 3.13 + 3.0 * (k % 3) + 0.6), mat('qb' + c, c, 0.4), None, 0.15)
rbox('SleepBag', (3.0, 6.5, 0.7), (QX - 4.5, -0.5, 0.36), mat('sbag', '#3A7A4A', 0.8), None, 0.3); rbox('SBPillow', (2.4, 1.2, 0.6), (QX - 4.5, 2.4, 0.75), WHITE, None, 0.25)
rbox('QTVStand', (2.6, 1.8, 2.0), (QX + 4.6, 2.6, 1.0), mat('qtvs', '#6A4A2A', 0.6), None, 0.03)
rbox('QTV', (2.4, 1.8, 2.0), (QX + 4.6, 2.6, 3.0), mat('qtv', '#4A4A50', 0.5), None, 0.15)
QTV_M = tex_mat('qtvscr', 'p_tvstatic.png', 0.3, emit=1.2); noshadow(tex_plane('QTVScr', 1.7, 1.3, QTV_M, (QX + 4.6, 1.68, 3.05)))
CAL_M = tex_mat('cal98', 'p_cal1998.png', 0.6, emit=0.15); noshadow(tex_plane('QCal', 2.2, 3.0, CAL_M, (QX - 1.0, 5.7, 7.6)))
noshadow(tex_plane('QTally', 11, 8, tex_mat('tally', 'p_tally.png', 0.8, alpha=True), (QX - 7.7, 0.5, 5.0), rot=(0, 0, math.radians(-90))))
ceiling_light(QX, 0, 10.9, 2.0, 0.8)
for x0, w, d, h, m in [(HX, 60, 16, 13, HWALL), (GX, 50, 36, 16, GWALL), (BX, 40, 30, 12, BWALL), (QX, 16, 12, 11, QWALL)]:
    wall('Front', (w, 0.5, h), (x0, -d / 2, h / 2), m)
# ---- cafeteria additions: freezer (left of the counter), fort (parked)
FRZ = empty('Freezer', (FX - 14.0, 8.0, 0))
_fz = mat('frz', '#D8DCE4', 0.25, metal=0.6)
rbox('FrzBody', (5.0, 4.0, 7.6), (0, 0, 3.8), _fz, FRZ, 0.1)
FRZDOOR = empty('FrzDoor', (-2.5, -2.05, 0.2), FRZ)
rbox('FrzDoorP', (5.0, 0.3, 7.2), (2.5, 0, 3.6), _fz, FRZDOOR, 0.08); box('FrzHandle', (0.25, 0.3, 2.0), (4.4, -0.3, 3.8), GREYM, FRZDOOR)
noshadow(tex_plane('FrzSign', 2.4, 1.0, tex_mat('frzsign', 'p_nuggets.png', 0.5, emit=0.2), (2.5, -0.17, 6.2), parent=FRZDOOR))
box('FrzInside', (4.6, 0.2, 7.0), (0, 1.8, 3.8), mat('frzin', '#BFE4FF', 0.4, '#DDF2FF', 1.5), FRZ)
NUGPILE = empty('NugPile', (0, 0.4, 0), FRZ)
for k in range(60):
    rd = random.Random(70 + k); rbox('NugP', (0.5, 0.36, 0.25), (rd.uniform(-2.0, 2.0), rd.uniform(-1.2, 1.4), 0.6 + (k // 12) * 1.3 + rd.uniform(0, 0.8)), NUGM, NUGPILE, 0.12, rot=(rd.uniform(0, 3), rd.uniform(0, 3), rd.uniform(0, 3)))
FORT = empty('Fort', HIDE)
_ft = mat('ftable', '#E8D8B8', 0.5)
for k, (x, y, z, rx, rz) in enumerate([(-3.3, 0.4, 2.2, 90, 90), (3.3, 0.4, 2.2, 90, 90), (0, 2.6, 2.2, 90, 0), (0, 0.4, 4.6, 0, 0), (-1.5, 0.0, 5.3, 10, 15)]):
    rbox('FortT', (7.0, 4.0, 0.4), (x, y, z), _ft, FORT, 0.05, rot=(math.radians(rx), 0, math.radians(rz)))
rbox('FortDoor', (2.4, 0.15, 2.4), (0, -2.2, 1.3), mat('pizzab', '#C8A070', 0.7), FORT, 0.04)
noshadow(tex_plane('FortDoorT', 2.2, 2.2, tex_mat('pizzabox', 'p_pizzabox.png', 0.6), (0, -2.3, 1.3), parent=FORT))
rbox('FortMat', (5.6, 3.6, 0.6), (0, 0.4, 0.3), mat('gmat', '#2D63C8', 0.6), FORT, 0.12)
for k in range(8): rd = random.Random(30 + k); obj_from(SPH, 'Hoodie', (rd.uniform(-2, 2), rd.uniform(1.5, 2.1), 0.9 + rd.uniform(0, 0.4)), FORT, mat('hood%d' % (k % 4), ['#E2382E', '#3A72C8', '#3EB04A', '#F2C12E'][k % 4], 0.85), (0.9, 0.7, 0.35))
# ---- office: principal sign + microphone
OSIGN_M = MATS['s_office']
MIC = empty('Mic', HIDE); obj_from(CYL, 'MicBase', (0, 0, 0.05), MIC, mat('micb', '#1E1E24', 0.3), (0.5, 0.5, 0.1)); obj_from(CYL, 'MicPole', (0, 0, 0.8), MIC, GREYM, (0.06, 0.06, 0.8))
obj_from(SPH, 'MicHead', (0, -0.1, 1.7), MIC, mat('mich', '#3A3A44', 0.6), (0.25, 0.25, 0.35))
# ---- props
def rprop(name, size, m, bev=0.05): return rbox(name, size, HIDE, m, None, bev)
NUGS = [rbox('Nug%d' % k, (0.5, 0.36, 0.25), HIDE, NUGM, None, 0.12) for k in range(40)]
NUGBIG = rbox('NugBig', (1.0, 0.72, 0.5), HIDE, NUGM, None, 0.25)
PHONE = empty('Phone', HIDE); rbox('PhB', (0.5, 0.08, 0.9), (0, 0, 0), mat('phb', '#1E1E24', 0.3), PHONE, 0.05)
PHONE_M = tex_mat('phscr', 'p_bat1.png', 0.3, emit=1.0); noshadow(tex_plane('PhS', 0.44, 0.8, PHONE_M, (0, -0.045, 0), parent=PHONE))
RULER = rprop('Ruler', (0.25, 0.06, 2.6), mat('ruler', '#E8C84A', 0.5), 0.02)
FLASH = empty('Flash', HIDE); obj_from(CYL, 'FlB', (0, 0, 0), FLASH, mat('flb', '#2A2A30', 0.4), (0.18, 0.18, 0.6)); obj_from(CYL, 'FlH', (0, 0, 0.7), FLASH, mat('flh', '#FFF6C0', 0.2, '#FFF6C0', 6.0), (0.26, 0.26, 0.12))
CUP = empty('Cup', HIDE); obj_from(CYL, 'CupB', (0, 0, 0.1), CUP, _tw, (0.3, 0.3, 0.1)); obj_from(CYL, 'CupS', (0, 0, 0.45), CUP, GOLDM, (0.08, 0.08, 0.35)); obj_from(SPH, 'CupC', (0, 0, 0.95), CUP, GOLDM, (0.4, 0.4, 0.42))
TROPHYF = empty('TrophyF', HIDE); obj_from(CYL, 'TFB', (0, 0, 0.15), TROPHYF, _tw, (0.35, 0.35, 0.15)); obj_from(SPH, 'TFC', (0, 0, 0.75), TROPHYF, GOLDM, (0.42, 0.42, 0.5))
noshadow(tex_plane('TFPlate', 0.6, 0.2, tex_mat('tfplate', 'p_best.png', 0.4), (0, -0.36, 0.15), parent=TROPHYF))
MOP = empty('Mop', HIDE); obj_from(CYL, 'MopS', (0, 0, 2.5), MOP, mat('mops', '#C8945E', 0.6), (0.1, 0.1, 2.5))
for k in range(10): rbox('MopH', (0.12, 0.12, 1.1), (0.4 * math.cos(k * 0.63), 0.4 * math.sin(k * 0.63), 0.4), mat('moph', '#E8E4D8', 0.9), MOP, 0.04, rot=(math.radians(20 * math.sin(k * 0.63)), math.radians(-20 * math.cos(k * 0.63)), 0))
KEVIN = noshadow(tex_plane('KevinFace', 0.7, 0.5, tex_mat('kevin', 'p_kevin.png', 0.5, alpha=True), (0, -0.55, 0.6), parent=MOP)); KEVIN.hide_render = True
BUCKET = empty('Bucket', HIDE); obj_from(CYL, 'BuB', (0, 0, 0.8), BUCKET, mat('bucket', '#F2C12E', 0.4), (1.0, 1.0, 0.8)); obj_from(CYL, 'BuW', (0, 0, 1.45), BUCKET, mat('bwater', '#7A9AB0', 0.2), (0.92, 0.92, 0.05))
for k in range(4): obj_from(SPH, 'BuWh', (0.9 * math.cos(k * 1.57 + 0.78), 0.9 * math.sin(k * 1.57 + 0.78), 0.15), BUCKET, mat('wheel', '#1E1E24', 0.5), (0.2, 0.2, 0.2))
HELMB = empty('HelmB', HIDE); obj_from(CYL, 'HBB', (0, 0, 0), HELMB, mat('bucket', '#F2C12E', 0.4), (0.82, 0.82, 0.65))
KEYS = empty('Keys', HIDE); obj_from(CYL, 'KRing', (0, 0, 0), KEYS, GREYM, (0.4, 0.4, 0.05), rot=(math.radians(90), 0, 0))
for k in range(9): rbox('KeyK', (0.08, 0.05, 0.5), (0.45 * math.cos(k * 0.7 - 2.6), 0, -0.2 + 0.45 * math.sin(k * 0.7 - 2.6) - 0.25), GOLDM if k % 2 else GREYM, KEYS, 0.02, rot=(0, k * 0.7, 0))
MKEY = empty('MKey', HIDE); obj_from(CYL, 'MKBow', (0, 0, 0), MKEY, GOLDM, (0.45, 0.45, 0.1), rot=(math.radians(90), 0, 0)); rbox('MKShaft', (0.16, 0.12, 1.4), (0, 0, -1.1), GOLDM, MKEY, 0.03)
for z in (-1.5, -1.7): rbox('MKTooth', (0.3, 0.12, 0.12), (0.18, 0, z), GOLDM, MKEY, 0.02)
obj_from(SPH, 'MKGlow', (0, 0, -0.5), MKEY, mat('mkglow', '#FFE88A', 0.3, '#FFE070', 2.0), (0.12, 0.12, 0.12))
MARBLES = [obj_from(SPH, 'Marb%d' % k, HIDE, None, mat('marb%d' % (k % 4), ['#3A9AE0', '#E05A3A', '#7AC850', '#F2C12E'][k % 4], 0.05, ['#3A9AE0', '#E05A3A', '#7AC850', '#F2C12E'][k % 4], 0.3), (0.22, 0.22, 0.22)) for k in range(30)]
TRAYA = [rprop('TrayA%d' % k, (2.0, 1.4, 0.12), mat('tray', '#E8A030', 0.5), 0.04) for k in range(3)]
RAG = rprop('Rag', (0.8, 0.12, 0.6), mat('rag', '#E8E8F0', 0.9), 0.1)
COFFEE = empty('Coffee', HIDE); obj_from(CYL, 'CofC', (0, 0, 0.35), COFFEE, WHITE, (0.3, 0.3, 0.35)); obj_from(CYL, 'CofL', (0, 0, 0.72), COFFEE, mat('cofl', '#6A3A1A', 0.3), (0.28, 0.28, 0.03))
COFSPL = [obj_from(SPH, 'CofS%d' % k, HIDE, None, mat('cofl', '#6A3A1A', 0.3), (0.16, 0.16, 0.16)) for k in range(8)]
PLATES = [obj_from(CYL, 'Plate%d' % k, HIDE, None, mat('plate', '#FAFAFA', 0.3), (0.7, 0.7, 0.06)) for k in range(24)]
FOODP = obj_from(SPH, 'FoodP', HIDE, None, mat('foodp', '#C8673A', 0.7), (0.5, 0.45, 0.2))
CHESS = empty('Chess', HIDE); noshadow(tex_plane('ChessB', 2.0, 2.0, tex_mat('chessb', 'p_chess.png', 0.5), (0, 0, 0), rot=(math.radians(-90), 0, 0), parent=CHESS))
for k in range(8): obj_from(CYL, 'ChP', (-0.7 + 0.4 * (k % 4), -0.6 + 1.2 * (k // 4), 0.2), CHESS, mat('chp%d' % (k // 4), ['#FAFAFA', '#1E1E24'][k // 4], 0.4), (0.1, 0.1, 0.2))
TANK = empty('Tank', HIDE); _gl = mat('tankg', '#BFE6FF', 0.05, '#BFE6FF', 0.3)
rbox('TankW', (3.0, 1.6, 1.8), (0, 0, 0.9), mat('tankw', '#5AA8E0', 0.1, '#7AC0F0', 0.6), TANK, 0.05); rbox('TankLid', (3.1, 1.7, 0.15), (0, 0, 1.85), mat('tankl', '#2A2A30', 0.4), TANK, 0.03)
FISH = [obj_from(SPH, 'Fish%d' % k, (0.8 - 0.8 * k, -0.2, 0.9), TANK, mat('fish', '#F28A1A', 0.4, '#F28A1A', 0.3), (0.28, 0.12, 0.16)) for k in range(3)]
JAW = obj_from(SPH, 'Jaw', HIDE, None, mat('bone', '#F4F0E4', 0.5), (0.45, 0.35, 0.2))
ARMB = rprop('ArmB', (0.9, 0.9, 2.0), mat('bone', '#F4F0E4', 0.5), 0.1)
CHEEKS = [obj_from(SPH, 'Cheek%d' % k, HIDE, None, mat('furham', '#E8B070', 0.75), (1.0, 1.0, 1.0)) for k in range(2)]
BARS = empty('Bars', HIDE)
for k in range(7): obj_from(CYL, 'Bar', (-3.0 + k * 1.0, 0, 0), BARS, GREYM, (0.12, 0.12, 2.8))
PBOX = rprop('PBox', (2.4, 2.4, 0.3), mat('pizzab', '#C8A070', 0.7), 0.04)
WINDOWG = empty('WinG', HIDE)
SMOKE = [obj_from(SPH, 'Smk%d' % k, HIDE, None, mat('smk', '#B8B8C0', 0.9), (0.6, 0.6, 0.6)) for k in range(10)]
CONF = [rbox('Conf%d' % k, (0.25, 0.25, 0.03), HIDE, mat('conf%d' % (k % 5), ['#FF4A7A', '#FFC93A', '#2F8FE0', '#3EB04A', '#FFFFFF'][k % 5], 0.5), None, 0.01) for k in range(30)]
ZZZ = [noshadow(tex_plane('Zz%d' % k, 0.8, 0.8, mat('zzz', '#FFFFFF', 0.4, '#CFE0FF', 2.0), HIDE)) for k in range(8)]
# ---- UI billboards (name, png, height)
UI = {}
_UIL = [('d_bet', 1.05), ('d_quiet', 1.05), ('d_room', 1.05), ('d_slide', 1.05), ('d_attn', 1.05), ('d_illegal', 1.05), ('d_veg', 1.05), ('d_whos', 1.05), ('d_nice', 1.05),
        ('d_kid', 1.05), ('d_name', 1.05), ('d_year', 1.05), ('d_cozy', 1.05), ('d_getout', 1.05), ('d_nocap', 1.0), ('d_nohat', 1.0), ('d_checked', 1.05), ('d_lives', 1.05),
        ('d_nibbles', 1.05), ('d_little', 1.05), ('d_wants', 1.05), ('d_every', 1.05), ('d_promise', 1.05), ('d_socozy', 1.0), ('d_dude', 1.05), ('d_yes', 0.9), ('d_win', 1.05),
        ('d_hello', 0.9), ('d_howday', 1.05),
        ('day1', 1.3), ('day2', 1.3), ('day3', 1.3), ('day8', 1.3), ('day12', 1.3), ('day15', 1.3), ('day16', 1.3), ('day42', 1.3), ('day60', 1.3), ('day91', 1.3), ('day99', 1.3), ('day100', 1.3),
        ('week1', 1.3), ('weeks2', 1.3), ('bat1', 1.2), ('dead', 1.2), ('n10k', 1.4), ('n9k', 1.4), ('n1004', 1.2), ('aplus', 1.3), ('rip', 1.2), ('mkey', 1.1), ('mascot', 1.3), ('n1m', 1.4),
        ('hours6', 1.3), ('pm9', 1.2), ('am3', 1.2), ('am5', 1.2), ('am7', 1.2), ('locked', 1.0), ('locked2', 1.0), ('locked3', 1.0), ('bonk', 1.0), ('hmm', 1.0), ('blub', 1.0),
        ('jingle', 1.0), ('squeak', 1.0), ('click', 1.0), ('bang', 1.2), ('zz', 1.0), ('yr1998', 1.2), ('dg1', 1.6), ('dg500', 1.6), ('dg9000', 1.6), ('heart', 1.0), ('tally', 1.2),
        ('bus', 1.3), ('nine', 1.3), ('opt1', 1.2), ('opt2', 1.2), ('or', 0.8)]
for nm, h in _UIL: UI[nm] = ui_plane('UI_' + nm, 'ui_%s.png' % nm, h)
UIQ = []
def ui_at(nm, pos, k=1.0, face=None):
    UIQ.append((nm, Vector(pos), k, face))
def ui_flush():
    bpy.context.view_layer.update()
    for nm, p, k, face in UIQ:
        o = UI[nm]; c = face if face is not None else CAM.location
        o.location = p; o.rotation_euler = (0, 0, math.atan2(c[0] - p[0], -(c[1] - p[1]))); o.scale = (max(1e-3, k),) * 3
    UIQ.clear()
