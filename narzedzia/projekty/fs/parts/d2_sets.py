# ======================== LEFT AT THE FURNITURE STORE: one big store at x=9000
# main aisle along X at y=0; display rooms north (open toward -Y, y 7..19) and south (open toward +Y, y -7..-19)
# entrance in the front wall y=-32 at x=SX; racks north of the rooms (y 26..56); cafe east (x SX+64..SX+104)
SX = 9000.0
OR = '#F07A1A'
def prop_hide(o): o.location = HIDE; return o
box('StoreGroundOut', (400, 300, 1), (SX, -180, -0.52), ASPH)
SFLOOR = noise_mat('sfloor', '#D6D6DA', '#E2E2E6', 1.2, 0.35)
box('SFloor', (224, 100, 1), (SX, 17, -0.5), SFLOOR)
box('SAisle', (224, 9, 0.04), (SX, 0, 0.02), mat('aisle', '#C8CCD2', 0.4))
for xx in range(-104, 105, 12):
    noshadow(obj_from(PRISM, 'Arrow', (SX + xx, 0, 0.05), None, mat('arroww', '#FFFFFF', 0.5), (1.6, 1.2, 0.02), (0, math.radians(90), math.radians(90))))
SWALL = mat('swall', '#ECE8E0', 0.85); BAND = mat('band', OR, 0.6)
H_ST = 20.0
wall('SFrontL', (104, 0.6, H_ST), (SX - 58, -32, H_ST / 2), SWALL); wall('SFrontR', (104, 0.6, H_ST), (SX + 58, -32, H_ST / 2), SWALL)
wall('SFrontT', (12, 0.6, H_ST - 8), (SX, -32, 8 + (H_ST - 8) / 2), SWALL)
wall('SBack', (224, 0.6, H_ST), (SX, 67, H_ST / 2), SWALL)
for s in (-1, 1): wall('SSide', (0.6, 100, H_ST), (SX + s * 112, 17, H_ST / 2), SWALL)
for (nm, sz, p) in [('BandF', (224, 0.2, 1.4), (SX, -31.6, 15.0)), ('BandB', (224, 0.2, 1.4), (SX, 66.6, 15.0))]: noshadow(box(nm, sz, p, BAND))
for yy in range(-28, 66, 12): noshadow(box('Beam', (224, 0.8, 1.2), (SX, yy, H_ST - 0.6), mat('beam', '#9AA0AA', 0.5)))
LAMPM = mat('storelamp', '#FFFFFF', 0.3, '#FFFFFF', 3.0)
for yy in range(-24, 66, 12):
    for xx in range(-96, 97, 24): noshadow(rbox('SLamp', (8, 0.8, 0.3), (SX + xx, yy, H_ST - 2.0), LAMPM, None, 0.05))
noshadow(tex_plane('StoreSignB', 32, 6, tex_mat('s_store', 's_store.png', 0.6, emit=0.4), (SX, 66.2, 16.5)))
# entrance: sliding glass doors + parking lot outside
GLASS = mat('sglass', '#BFE4F6', 0.05, '#DFF2FF', 0.25)
DOORL = rbox('DoorL', (6, 0.3, 8), (SX - 3, -32, 4), GLASS, None, 0.04); DOORR = rbox('DoorR', (6, 0.3, 8), (SX + 3, -32, 4), GLASS, None, 0.04)
for dx in (-6.2, 6.2): rbox('DoorPost', (0.6, 0.8, 8.4), (SX + dx, -32, 4.2), mat('steel', '#5A606E', 0.4), None, 0.03)
noshadow(tex_plane('StoreSignIn', 14, 2.6, tex_mat('s_store', 's_store.png', 0.6, emit=0.4), (SX, -31.6, 10.2), rot=(0, 0, math.pi)))
noshadow(tex_plane('Parking', 140, 60, tex_mat('s_parking', 's_parking.png', 0.8, emit=0.6), (SX, -95, 24)))
for k, (xx, yy, c) in enumerate([(-14, -44, '#D9262E'), (12, -46, '#2D63C8'), (-30, -52, '#F2F2F2'), (26, -54, '#F2C12E')]): car(SX + xx, yy, c, math.pi / 2)
# employee-of-the-month wall + posters on the front wall (inside, facing +Y)
noshadow(tex_plane('EOTMf', 3.2, 4.0, tex_mat('p_eotm', 'p_eotm.png', 0.5, emit=0.12), (SX + 12, -31.6, 6.0), rot=(0, 0, math.pi)))
for k, (xx, png) in enumerate([(-20, 's_sale.png'), (-36, 's_half.png'), (24, 's_new.png'), (40, 's_cozy.png')]):
    noshadow(tex_plane('PosterF', 8, 4, tex_mat(png[:-4], png, 0.6, emit=0.15), (SX + xx, -31.6, 9.0), rot=(0, 0, math.pi)))
# ---------------------------------------------------------------- furniture builders
def sofa(x, y, col, h=0.0, w=6.0, name='Sofa'):
    r_ = empty(name, (x, y, 0), rot=(0, 0, h)); m = mat('sofa' + col, col, 0.8)
    rbox('SofaSeat', (w, 2.8, 1.2), (0, -0.2, 1.0), m, r_, 0.2); rbox('SofaBack', (w, 0.9, 2.6), (0, 1.3, 1.9), m, r_, 0.25)
    for s in (-1, 1): rbox('SofaArm', (0.8, 3.4, 2.0), (s * (w / 2 + 0.2), 0, 1.0), m, r_, 0.25)
    for s in (-1, 1): rbox('SofaCush', (w / 2 - 0.2, 0.6, 1.6), (s * w / 4, 0.75, 2.2), mat('cush' + col, col, 0.9), r_, 0.25)
    return r_
def bed(x, y, frame, blanket, h=0.0, w=4.4, l=7.0):
    r_ = empty('Bed', (x, y, 0), rot=(0, 0, h))
    rbox('BedFr', (w, l, 1.0), (0, 0, 0.5), mat('bfr' + frame, frame, 0.6), r_, 0.05); rbox('BedMat', (w - 0.2, l - 0.4, 0.7), (0, 0, 1.35), mat('bbl' + blanket, blanket, 0.8), r_, 0.15)
    rbox('BedPil', (w - 1.2, 1.2, 0.5), (0, l / 2 - 1.0, 1.9), WHITE, r_, 0.2); rbox('BedHead', (w + 0.2, 0.4, 3.0), (0, l / 2, 1.5), mat('bfr' + frame, frame, 0.6), r_, 0.05)
    return r_
def lamp(x, y, z=0.0, col='#FFF4D8'):
    rbox('LampP', (0.3, 0.3, 4.2), (x, y, z + 2.1), mat('steel', '#5A606E', 0.4), None, 0.05)
    obj_from(CYL, 'LampSh', (x, y, z + 4.4), None, mat('shade' + col, col, 0.6, col, 1.2), (0.8, 0.8, 1.0))
def table(x, y, w=3.0, d=2.0, hgt=2.6, col='#E8E0D4'):
    m = mat('tbl' + col, col, 0.5); rbox('Tbl', (w, d, 0.25), (x, y, hgt), m, None, 0.04)
    for dx in (-w / 2 + 0.3, w / 2 - 0.3):
        for dy in (-d / 2 + 0.3, d / 2 - 0.3): box('TblL', (0.25, 0.25, hgt), (x + dx, y + dy, hgt / 2), m)
def plant(x, y, s=1.0):
    rbox('Pot', (1.2 * s, 1.2 * s, 1.2 * s), (x, y, 0.6 * s), mat('pot', '#C8673A', 0.6), None, 0.1); obj_from(SPH, 'Plant', (x, y, 2.2 * s), None, LEAF, (1.1 * s, 1.1 * s, 1.6 * s))
def hang_sign(x, y, png, z=10.0, w=2.4, h=3.0):
    for dx in (-0.8, 0.8): box('SignWire', (0.05, 0.05, H_ST - 1.0 - z - h / 2), (x + dx, y, (H_ST - 1.0 + z + h / 2) / 2), mat('steel', '#5A606E', 0.4))
    noshadow(tex_plane('HSign', w, h, tex_mat(png[:-4], png, 0.6, emit=0.25), (x, y, z)))
ROOMW = {}
def room(cx, side, wallc, floorc, name):
    """display room 14 wide, 12 deep, 8 high; side=+1 north (open to -Y), -1 south (open to +Y)"""
    yb = side * 19.0; yc = side * 13.0
    wm = mat('rw' + wallc, wallc, 0.85)
    wall('RBack', (14, 0.4, 8), (cx, yb, 4), wm)
    for s in (-1, 1): wall('RSide', (0.4, 12, 8), (cx + s * 7, yc, 4), wm)
    noshadow(box('RFloor', (13.6, 11.6, 0.1), (cx, yc, 0.06), mat('rf' + floorc, floorc, 0.8)))
    rbox('RTrim', (14.4, 0.5, 0.5), (cx, yb, 8.1), mat('rtrim', '#FAFAFA', 0.5), None, 0.04)
    ROOMW[name] = (cx, yb, yc, side)
# ---------------------------------------------------------------- north rooms (the story rooms)
RX = {'princess': SX - 48, 'bunk': SX - 32, 'race': SX - 16, 'sofa': SX, 'kitchen': SX + 16, 'bath': SX + 32, 'maxhome': SX + 48}
room(RX['princess'], 1, '#F7C6D8', '#F2E2EA', 'princess')
bp = bed(RX['princess'], 14.0, '#FFFFFF', '#FF8FC0')
for dx in (-2.0, 2.0):
    for dy in (-3.2, 3.2): rbox('CanP', (0.25, 0.25, 6.5), (RX['princess'] + dx, 14.0 + dy, 3.25), mat('canp', '#FFFFFF', 0.5), None, 0.04)
noshadow(rbox('Canopy', (4.6, 7.0, 0.3), (RX['princess'], 14.0, 6.6), mat('canopy', '#FFB8D8', 0.7, '#FFB8D8', 0.3), None, 0.1))
obj_from(PRISM, 'CanTop', (RX['princess'], 14.0, 6.75), None, mat('canopy', '#FFB8D8', 0.7), (4.6, 7.0, 1.4))
lamp(RX['princess'] + 4.6, 17.0, 0, '#FFD6EA')
room(RX['bunk'], 1, '#CFE2F2', '#D8D0C4', 'bunk')
BUNK_X = RX['bunk'] - 1.5
for dz in (0.0, 4.4): rbox('BunkM', (4.2, 7.0, 0.7), (BUNK_X, 14.0, 1.4 + dz), mat('bblue', '#2D63C8', 0.8), None, 0.12); rbox('BunkF', (4.4, 7.2, 0.5), (BUNK_X, 14.0, 0.9 + dz), mat('bwood', '#C8A06A', 0.6), None, 0.05)
for dx in (-2.1, 2.1):
    for dy in (-3.5, 3.5): rbox('BunkP', (0.35, 0.35, 7.6), (BUNK_X + dx, 14.0 + dy, 3.8), mat('bwood', '#C8A06A', 0.6), None, 0.04)
for k in range(5): rbox('BunkR', (0.2, 1.6, 0.2), (BUNK_X + 2.3, 11.0, 1.2 + k * 1.2), mat('bwood', '#C8A06A', 0.6), None, 0.03)
table(RX['bunk'] + 4.0, 16.5, 2.4, 1.6, 2.4, '#F2F0EA')
room(RX['race'], 1, '#F2F2F2', '#5A606E', 'race')
RC = RX['race']
rbox('RaceBody', (4.6, 8.0, 1.6), (RC, 14.0, 1.0), mat('racer', '#E2382E', 0.35), None, 0.5); rbox('RaceMat', (3.6, 5.2, 0.6), (RC, 13.8, 2.0), mat('bblue', '#2D63C8', 0.8), None, 0.15)
rbox('RaceSpoil', (4.8, 0.5, 1.2), (RC, 18.3, 2.6), mat('racer', '#E2382E', 0.35), None, 0.1)
for dx in (-2.4, 2.4):
    for dy in (-2.6, 2.6): obj_from(CYL, 'RaceWh', (RC + dx, 14.0 + dy, 0.9), None, mat('tire', '#16161A', 0.8), (0.9, 0.9, 0.4), (0, math.radians(90), 0))
noshadow(tex_plane('RaceNum', 1.8, 1.0, tex_mat('a_3', 'a_3.png', 0.5), (RC + 2.32, 14.0, 1.0), rot=(0, 0, math.radians(90))))
noshadow(box('RaceFlag', (13.6, 0.1, 0.6), (RC, 18.75, 6.5), mat('chk', '#1E1E24', 0.5)))
room(RX['sofa'], 1, '#F0E8DA', '#E8C8A0', 'sofa')
THE_SOFA = sofa(RX['sofa'], 15.6, '#C8302E', name='TheSofa')
SOFA_Y = 15.6; SOFA_TOP = 1.6
lamp(RX['sofa'] + 5.0, 17.0); plant(RX['sofa'] - 5.4, 17.0)
table(RX['sofa'], 11.2, 3.2, 1.8, 1.2, '#A86A3A')
noshadow(tex_plane('RugS', 9, 6, mat('rugs', '#F2C12E', 0.9), (RX['sofa'], 12.6, 0.13), rot=(math.radians(-90), 0, 0)))
CLOCK = empty('Clock', (RX['sofa'], 18.75, 6.0))
obj_from(CYL, 'ClockF', (0, 0, 0), CLOCK, mat('clockf', '#FAFAFA', 0.4), (0.9, 0.9, 0.12), (math.radians(90), 0, 0))
CLOCKH = empty('ClockH', (0, -0.15, 0), CLOCK); box('ClockHb', (0.1, 0.05, 0.5), (0, 0, 0.25), mat('clockh', '#1E1E24', 0.4), CLOCKH)
CLOCKM = empty('ClockM', (0, -0.17, 0), CLOCK); box('ClockMb', (0.07, 0.05, 0.75), (0, 0, 0.37), mat('clockh', '#1E1E24', 0.4), CLOCKM)
room(RX['kitchen'], 1, '#FFF4D8', '#E8E8EE', 'kitchen')
KC = RX['kitchen']
for k in range(4): rbox('KCab', (2.6, 2.4, 3.0), (KC - 4.2 + k * 2.8, 17.6, 1.5), mat('kcab', '#FFFFFF', 0.4), None, 0.05)
rbox('KTop', (11.6, 2.6, 0.3), (KC, 17.6, 3.1), mat('ktop', '#5A606E', 0.3), None, 0.03)
for k in range(3): rbox('KUpper', (3.4, 1.4, 2.2), (KC - 3.8 + k * 3.8, 18.2, 6.0), mat('kcab', '#FFFFFF', 0.4), None, 0.05)
rbox('Fridge', (2.6, 2.4, 6.4), (KC + 5.2, 15.6, 3.2), mat('fridge', '#C8CCD4', 0.25, metal=0.4), None, 0.1)
table(KC - 1.0, 12.6, 3.6, 2.4, 2.4, '#C8A06A')
hang_sign(KC, 6.0, 'a_6.png')
room(RX['bath'], 1, '#BFE4F6', '#F2F2F2', 'bath')
BC = RX['bath']
noshadow(tex_plane('BathTile', 13.6, 4.0, tex_mat('wtiles', 'w_tiles.png', 0.4), (BC, 18.75, 2.0)))
rbox('Tub', (6.0, 3.0, 2.2), (BC - 3.0, 17.2, 1.1), WHITE, None, 0.5); rbox('TubIn', (5.2, 2.2, 0.3), (BC - 3.0, 17.2, 2.1), mat('water', '#8FD0F0', 0.1), None, 0.3)
TOI = empty('Toilet', (BC + 3.6, 17.4, 0))
rbox('ToiB', (1.6, 2.0, 1.8), (0, 0, 0.9), WHITE, TOI, 0.4); rbox('ToiT', (1.8, 0.8, 2.2), (0, 1.0, 2.0), WHITE, TOI, 0.2)
rbox('Sink', (2.2, 1.4, 0.6), (BC + 0.6, 18.0, 3.0), WHITE, None, 0.3); rbox('Mirror', (2.2, 0.1, 2.6), (BC + 0.6, 18.7, 5.4), mat('mirror', '#DDEEFF', 0.05, metal=0.8), None, 0.04)
hang_sign(BC, 6.0, 'a_9.png')
room(RX['maxhome'], 1, '#DCE8F2', '#D8C8A8', 'maxhome')
MC = RX['maxhome']
MAX_SOFA = sofa(MC + 1.0, 16.0, '#5A7FB8', name='MaxSofa')
CTV = noshadow(tex_plane('CardTV', 3.6, 2.7, tex_mat('p_tv', 'p_tv.png', 0.8), (MC + 1.0, 10.0, 3.4), rot=(0, 0, math.pi)))
rbox('CTVbox', (3.8, 0.6, 2.9), (MC + 1.0, 9.65, 3.4), mat('cardb', '#C89A5E', 0.9), None, 0.03)
table(MC + 1.0, 9.6, 3.0, 1.2, 1.9, '#8A5A30')
noshadow(tex_plane('MaxHouse', 4.5, 2.0, tex_mat('p_maxhouse', 'p_maxhouse.png', 0.8), (MC, 7.0, 9.4)))
rbox('MiniFridge', (1.8, 1.8, 2.6), (MC - 5.4, 17.6, 1.3), WHITE, None, 0.1); rbox('MToilet', (1.5, 1.8, 1.7), (MC + 5.6, 17.8, 0.85), WHITE, None, 0.35)
lamp(MC - 5.2, 13.0, 0, '#FFE8B0'); plant(MC + 5.4, 12.0, 0.8)
# extra north/south rooms for the wide shots (generic furniture)
ROOMCOLS = [('#E8D8C0', '#C8A06A'), ('#D8E8D0', '#E8E2D0'), ('#F2E0C8', '#B8C8D8'), ('#E0D8F0', '#E8D8C0'), ('#F0E0E0', '#C8C8C8'), ('#D0E4F0', '#E8C8A0')]
for k, xx in enumerate([-96, -80, -64, 64]):
    wc, fc = ROOMCOLS[k % 6]; room(SX + xx, 1, wc, fc, 'n%d' % k)
    if k % 2: sofa(SX + xx, 15.6, ['#2E9A44', '#9A5AB8', '#F08A24'][k % 3])
    else: bed(SX + xx, 14.0, '#E8E0D4', ['#4FB862', '#F2C12E', '#9A5AB8'][k % 3])
    lamp(SX + xx + 5, 17.0)
for k, xx in enumerate([-96, -80, -64, -48, -32, -16, 16, 32, 48, 64, 80, 96]):
    wc, fc = ROOMCOLS[(k + 3) % 6]; room(SX + xx, -1, wc, fc, 's%d' % k)
    if k % 3 == 0: sofa(SX + xx, -15.6, ['#C8302E', '#2D63C8', '#2E9A44', '#F2C12E'][k % 4], math.pi)
    elif k % 3 == 1: bed(SX + xx, -14.0, '#FFFFFF', ['#FF8FC0', '#3EB0B0', '#F08A24'][k % 3], math.pi)
    else: table(SX + xx, -13.0, 4.0, 2.6, 2.4, '#C8A06A'); plant(SX + xx + 4.5, -16.5)
    lamp(SX + xx - 5, -17.0)
hang_sign(SX - 32, 6.0, 'a_2.png'); hang_sign(SX + 0, 6.0, 'a_11.png'); hang_sign(SX + 48, 6.0, 'a_4.png'); hang_sign(SX - 64, -6.0, 'a_3.png')
# ---------------------------------------------------------------- racks (warehouse) north of the rooms: aisles at y=30.5, 41.5, 52.5
RACK_YS = [25.0, 36.0, 47.0, 58.0]
BOXM = [mat('cbox', '#C89A5E', 0.85), mat('cbox2', '#B8884E', 0.85), mat('cboxw', '#E8E2D0', 0.85)]
RACKM = mat('rack', '#2D63C8', 0.5); BEAMO = mat('rackb', OR, 0.5)
for ry in RACK_YS:
    for xx in range(-100, 101, 10): rbox('RackUp', (0.4, 3.0, 15), (SX + xx, ry, 7.5), RACKM, None, 0.03)
    for z in (0.3, 4.6, 8.9, 13.2): rbox('RackBeam', (200, 3.2, 0.35), (SX, ry, z), BEAMO, None, 0.03)
    rr = random.Random(int(ry))
    for z in (0.5, 4.8, 9.1, 13.4):
        x = -99.0
        while x < 98:
            w = rr.uniform(2.0, 4.0); hh = rr.uniform(1.6, 3.6)
            if rr.random() < 0.85: rbox('CBox', (w - 0.3, 2.6, hh), (SX + x + w / 2, ry, z + hh / 2), BOXM[rr.randrange(3)], None, 0.05)
            x += w
for k, (xx, png) in enumerate([(-60, 'a_14.png'), (-20, 'a_15.png'), (20, 'a_16.png')]): hang_sign(SX + xx, 30.5, png, 15.5, 3.2, 4.0)
# ---------------------------------------------------------------- cafe (north-east, x SX+72..SX+104, y 6..20): counter along X at y=16, tables in front
CAF = SX + 88.0
noshadow(box('CafeBack', (32, 0.4, 12), (CAF, 20.0, 6), mat('cafew', '#F4F0E0', 0.85)))
for s_ in (-1, 1): wall('CafeSide', (0.4, 14, 8), (CAF + s_ * 16, 13.0, 4), mat('cafew', '#F4F0E0', 0.85))
noshadow(box('CafeFloor', (31.6, 13.6, 0.1), (CAF, 13.0, 0.06), mat('cafef', '#E8D8B8', 0.8)))
rbox('CafeCounter', (22, 2.6, 3.2), (CAF, 16.0, 1.6), mat('cafec', '#2E9A44', 0.5), None, 0.05)
rbox('CafeTop', (22.4, 3.0, 0.3), (CAF, 16.0, 3.35), mat('ktop', '#5A606E', 0.3), None, 0.03)
noshadow(tex_plane('CafeSign', 12, 4, tex_mat('s_cafe', 's_cafe.png', 0.6, emit=0.3), (CAF, 19.7, 9.0)))
for k in range(4): obj_from(CYL, 'CafePot', (CAF - 6 + k * 4, 16.0, 4.1), None, mat('pot2', '#C8CCD4', 0.3, metal=0.6), (1.0, 1.0, 1.2))
for k in range(3):
    tx_ = CAF - 9 + k * 9; table(tx_, 10.0, 3.6, 2.4, 2.6, '#FAFAFA')
    for dx in (-2.4, 2.4): rbox('CafeStool', (1.4, 1.4, 1.6), (tx_ + dx, 10.0, 0.8), mat('stool', OR, 0.5), None, 0.2)
NL = None
bpy.ops.object.light_add(type='POINT', location=HIDE); NL = bpy.context.object; NL.data.energy = 0.0; NL.data.color = (1.0, 0.85, 0.6); NL.data.shadow_soft_size = 1.0
bpy.ops.object.light_add(type='POINT', location=HIDE); NL2 = bpy.context.object; NL2.data.energy = 0.0; NL2.data.color = (0.6, 0.7, 1.0); NL2.data.shadow_soft_size = 2.0
