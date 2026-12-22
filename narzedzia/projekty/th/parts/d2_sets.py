# ======================== I WOKE UP AS MY DAD sets (rooms open to the sky; camera mostly looks +Y)
V3 = Vector
TILE = tex_mat('tiles', 'w_tiles.png', 0.5, grain=0.4)
CARPET = noise_mat('carpet', '#8C96A8', '#97A1B2', 6.0, 1.0)
STEEL = mat('steel', '#5A606E', 0.4)
def grp(name): return empty(name, HIDE)
# ---- MIRROR (prop, placed only in the mirror shot): freestanding gold frame facing -Y, opening 3.0 x 6.0, bottom 0.6
MIRROR = grp('Mirror'); _fm = mat('mirfr', '#E8C068', 0.35, metal=0.5)
for dx in (-1.75, 1.75): rbox('MirS', (0.5, 0.5, 7.2), (dx, 0, 3.6), _fm, MIRROR, 0.08)
for z in (0.35, 6.85): rbox('MirT', (4.0, 0.5, 0.5), (0, 0, z), _fm, MIRROR, 0.08)
for dx in (-1.5, 1.5): rbox('MirFoot', (0.6, 2.4, 0.3), (dx, 0, 0.15), _fm, MIRROR, 0.08)

# ---- PARENTS' BEDROOM (x=7000): 24 x 18, double bed against the back wall (head at +Y), mattress top z=2.4
PX = 7000.0
floor_tex('PFloor', 24, 18, WOODF, (PX, 0, 0.01), 4)
PWALL = mat('pwall', '#EFE2CC', 0.85)
room_walls(PX, 24, 18, 12, PWALL, back_open=(7.0, 6.4, 5.0, 5))
window(PX + 7.0, 9.0, 6.4, 5.0, 5)
BEDW = mat('bedwood2', '#8A5A3A', 0.6)
PBED = V3((PX - 2.0, 3.4, 0)); PMATT = 2.4
rbox('PBedF', (9.2, 9.6, 1.4), (PBED.x, 3.6, 0.9), BEDW, None, 0.06)
rbox('PMatt', (8.8, 9.0, 0.9), (PBED.x, 3.4, 1.95), mat('psheet', '#F6F2EA', 0.7), None, 0.12)
rbox('PBlanket', (8.9, 5.6, 0.25), (PBED.x, 1.4, 2.42), mat('pblanket', '#C84A5A', 0.75), None, 0.1)
rbox('PHeadB', (9.4, 0.6, 4.6), (PBED.x, 8.5, 2.3), BEDW, None, 0.08)
for dx in (-2.1, 2.1): rbox('PPillow', (3.4, 1.6, 0.7), (PBED.x + dx, 7.0, 2.75), WHITE, None, 0.25)
for dx in (-6.4, 6.4):
    rbox('PNight', (2.6, 2.4, 2.6), (PBED.x + dx, 7.4, 1.3), BEDW, None, 0.05)
    obj_from(CYL, 'PLampB', (PBED.x + dx, 7.4, 3.1), None, STEEL, (0.15, 0.15, 1.0)); obj_from(CYL, 'PLampS', (PBED.x + dx, 7.4, 4.0), None, mat('shade', '#FFF4D8', 0.6, '#FFE8B0', 1.5), (0.8, 0.8, 1.0))
noshadow(tex_plane('PRug', 10, 4, mat('prug', '#7A8FB8', 0.9), (PBED.x, -3.2, 0.03), rot=(math.radians(-90), 0, 0)))
rbox('PDresser', (5, 2.4, 4.0), (PX + 8.5, 2.0, 2.0), BEDW, None, 0.05)
ceiling_light(PX, 0, 11.9)

# ---- OFFICE (x=7600): 40 x 30 open plan, boss desk at the back, 6 cubicles in front
OX = 7600.0
floor_tex('OFloor', 40, 30, CARPET, (OX, 0, 0.01), 4)
OWALL = mat('owall', '#D8E0EA', 0.85)
room_walls(OX, 40, 30, 13, OWALL, back_open=(-12.0, 7.0, 9.0, 5.0))
window(OX - 12.0, 15.0, 7.0, 9.0, 5.0)
noshadow(tex_plane('OSign', 12, 3, tex_mat('s_office', 's_office.png', 0.5, emit=0.15), (OX + 4, 14.7, 9.6)))
SCR_M = tex_mat('scr_chart', 'scr_chart.png', 0.3, emit=0.8)
ODESKS = []
def odesk(x, y):
    dm = mat('odesk', '#F2F0EA', 0.5)
    rbox('ODesk', (6, 3, 0.3), (x, y, 3.2), dm, None, 0.04)
    for dx in (-2.7, 2.7): box('ODLeg', (0.3, 2.8, 3.1), (x + dx, y, 1.55), STEEL)
    rbox('OMon', (3.0, 0.25, 2.0), (x, y + 0.8, 4.7), mat('monblk', '#1E1E24', 0.3), None, 0.05)
    noshadow(tex_plane('OScr', 2.7, 1.7, SCR_M, (x, y + 0.66, 4.7)))
    box('OPart', (6.6, 0.3, 5.6), (x, y + 1.75, 2.8), mat('opart', '#7A8698', 0.8))
    rbox('OChair', (2.2, 2.2, 0.4), (x, y - 2.4, 2.0), mat('ochair', '#3A3F4A', 0.5), None, 0.08)
    rbox('OChairB', (2.2, 0.4, 2.4), (x, y - 3.4, 3.4), mat('ochair', '#3A3F4A', 0.5), None, 0.08)
    obj_from(CYL, 'OChairP', (x, y - 2.4, 1.0), None, STEEL, (0.15, 0.15, 1.9))
    rbox('OPaper', (1.6, 1.1, 0.1), (x - 1.8, y - 0.5, 3.4), WHITE, None, 0.02)
    ODESKS.append((x, y))
for row, y in enumerate((-6.0, 1.0)):
    for x in (-12.0, 0.0, 12.0): odesk(OX + x, y)
BDESK = V3((OX + 4.0, 8.6, 0))
rbox('BDesk', (10, 4, 0.5), (BDESK.x, BDESK.y, 3.4), mat('bdesk', '#7A4A2A', 0.45), None, 0.06)
rbox('BDeskF', (10, 0.4, 3.2), (BDESK.x, BDESK.y - 1.8, 1.6), mat('bdesk', '#7A4A2A', 0.45), None, 0.04)
for dx in (-4.6, 4.6): rbox('BDeskS', (0.6, 3.8, 3.2), (BDESK.x + dx, BDESK.y, 1.6), mat('bdesk', '#7A4A2A', 0.45), None, 0.04)
RAISE_M = tex_mat('scr_raise', 'scr_raise.png', 0.3, emit=0.9)
rbox('BMon', (3.4, 0.3, 2.2), (BDESK.x + 2.4, BDESK.y - 0.6, 5.0), mat('monblk', '#1E1E24', 0.3), None, 0.05)
noshadow(tex_plane('BScr', 3.1, 1.9, RAISE_M, (BDESK.x + 2.4, BDESK.y - 0.44, 5.0), rot=(0, 0, math.pi)))
noshadow(tex_plane('BPlate', 2.2, 0.8, tex_mat('s_bossdoor', 's_bossdoor.png', 0.4), (BDESK.x - 2.5, BDESK.y - 2.02, 2.6)))
BCHAIR = empty('BossChair', (BDESK.x, BDESK.y + 3.0, 0))      # rotates in the spin shot; seat top z=2.5
_lm = mat('leather', '#2A1E1A', 0.35)
rbox('BCSeat', (3.0, 3.0, 0.6), (0, 0, 2.2), _lm, BCHAIR, 0.2); rbox('BCBack', (3.0, 0.7, 4.4), (0, 1.4, 4.6), _lm, BCHAIR, 0.25)
for sx in (-1, 1): rbox('BCArm', (0.4, 2.4, 0.4), (sx * 1.6, 0.0, 3.1), _lm, BCHAIR, 0.1)
obj_from(CYL, 'BCPole', (0, 0, 1.0), BCHAIR, STEEL, (0.2, 0.2, 1.9))
for a in range(5): rbox('BCLeg', (1.6, 0.25, 0.2), (0.8 * math.cos(a * 1.257), 0.8 * math.sin(a * 1.257), 0.15), STEEL, BCHAIR, 0.05, rot=(0, 0, a * 1.257))
rbox('Cooler', (1.6, 1.6, 3.6), (OX + 17, 10, 1.8), WHITE, None, 0.1); obj_from(CYL, 'CoolerW', (OX + 17, 10, 4.6), None, mat('water', '#8FC8F0', 0.1, '#BFE4FF', 0.3), (0.7, 0.7, 1.8))
for px_ in (OX - 18, OX + 18):
    rbox('OPot', (1.8, 1.8, 1.8), (px_, -12, 0.9), mat('pot', '#C8673A', 0.6), None, 0.1); obj_from(SPH, 'OPlant', (px_, -12, 3.2), None, LEAF, (1.6, 1.6, 2.2))
for x in (OX - 10, OX + 10): ceiling_light(x, 0, 12.9)

# ---- CAFETERIA (x=8200): serving counter along X at y=7, lunch lady behind (y=9.5), tables in front
FX = 8200.0
floor_tex('FFloor', 36, 26, TILE, (FX, 0, 0.01), 3)
FWALL = mat('fwall', '#F4E8C8', 0.85)
room_walls(FX, 36, 26, 13, FWALL)
noshadow(tex_plane('FSign', 12, 3, tex_mat('s_cafe', 's_cafe.png', 0.5, emit=0.15), (FX, 12.7, 9.4)))
rbox('FCounter', (18, 2.6, 3.2), (FX, 7.0, 1.6), mat('fcount', '#C8CCD4', 0.3, metal=0.5), None, 0.05)
rbox('FCTop', (18.4, 3.0, 0.2), (FX, 7.0, 3.3), mat('fctop', '#E8ECF2', 0.2, metal=0.6), None, 0.03)
box('FGuard', (17, 0.1, 1.6), (FX, 6.2, 4.6), mat('fglass', '#CFE8FF', 0.05))
FOODC = ['#F2C12E', '#7AB648', '#C8673A', '#F6F0E0', '#D9262E']
for k in range(6): rbox('FTrayF', (2.2, 1.6, 0.3), (FX - 7.5 + k * 3.0, 7.4, 3.5), mat('ffood%d' % (k % 5), FOODC[k % 5], 0.7), None, 0.1)
REG = V3((FX + 7.0, 5.6, 0))
rbox('FReg', (2.0, 1.6, 1.4), (REG.x, 6.2, 4.1), mat('freg', '#3A3F4A', 0.4), None, 0.1)
rbox('FRegS', (1.4, 0.1, 0.8), (REG.x, 5.4, 4.6), mat('fregs', '#2E9A44', 0.3, '#4FE06A', 0.8), None, 0.02, rot=(math.radians(-20), 0, 0))
for y in (-3.0, -10.0):
    rbox('FTable', (20, 4, 0.4), (FX - 2, y, 3.0), mat('ftable', '#E8D8B8', 0.5), None, 0.05)
    for dx in (-8, 0, 8): box('FTLeg', (0.4, 0.4, 2.8), (FX - 2 + dx, y, 1.4), STEEL)
    for dy in (-3.0, 3.0): rbox('FBench', (20, 1.4, 0.4), (FX - 2, y + dy, 1.8), mat('fbench', '#2D63C8', 0.5), None, 0.05)
for x in (FX - 9, FX + 9): ceiling_light(x, 0, 12.9)

# ---- KITCHEN (x=8800): counters + sink on the back wall (y=11), fridge right, table centre, stairs up along the left wall
KX = 8800.0
floor_tex('KFloor', 30, 22, TILE, (KX, 0, 0.01), 3)
KWALL = mat('kwall', '#F6EEDD', 0.85)
room_walls(KX, 30, 22, 13, KWALL, back_open=(2.0, 7.4, 6.0, 4.0))
window(KX + 2.0, 11.0, 7.4, 6.0, 4.0, view=False)
KVIEW = noshadow(tex_plane('KView', 13.2, 8.8, VIEW, (KX + 2.0, 17.0, 8.0)))
KCAB = mat('kcab', '#5E8FC8', 0.5); KTOP = mat('ktop', '#F4F2EE', 0.3)
rbox('KBase', (20, 2.8, 3.4), (KX + 1.0, 9.4, 1.7), KCAB, None, 0.05)
rbox('KTop', (20.4, 3.2, 0.3), (KX + 1.0, 9.3, 3.55), KTOP, None, 0.04)
SINK = V3((KX + 2.0, 9.2, 3.6))
box('KSink', (3.6, 2.0, 0.2), (SINK.x, SINK.y, 3.62), mat('sinkm', '#9AA0AC', 0.2, metal=0.8))
obj_from(CYL, 'KTap', (SINK.x, SINK.y + 1.0, 4.4), None, mat('chrome', '#D8DCE4', 0.15, metal=0.9), (0.15, 0.15, 1.6))
rbox('KSpout', (0.3, 1.1, 0.3), (SINK.x, SINK.y + 0.55, 5.1), mat('chrome', '#D8DCE4', 0.15, metal=0.9), None, 0.1)
for dx in (-1.0, 1.0): rbox('KSinkDoor', (1.9, 0.15, 2.8), (SINK.x + dx, 7.95, 1.75), mat('kcabd', '#6E9ED6', 0.5), None, 0.04)
for k in range(4): rbox('KUpper', (4.4, 1.6, 3.0), (KX - 7.0 + k * 5.0 + (8 if k > 1 else 0), 10.2, 9.6), KCAB, None, 0.05)
rbox('KFridge', (4.6, 3.2, 8.4), (KX + 13.5, 8.8, 4.2), mat('fridge', '#E8ECF2', 0.25, metal=0.2), None, 0.15)
box('KFridgeL', (4.4, 0.1, 0.08), (KX + 13.5, 7.15, 5.8), mat('fridgel', '#B8C0CC', 0.4))
KTABLE = V3((KX + 1.0, -1.5, 0))
rbox('KTable', (9, 5, 0.4), (KTABLE.x, KTABLE.y, 3.2), mat('ktable', '#C8945E', 0.5), None, 0.05)
for dx in (-4.0, 4.0):
    for dy in (-2.0, 2.0): box('KTLeg', (0.35, 0.35, 3.0), (KTABLE.x + dx, KTABLE.y + dy, 1.5), mat('ktable', '#C8945E', 0.5))
for dx in (-2.4, 2.4):
    rbox('KChair', (2.2, 2.2, 0.35), (KTABLE.x + dx, KTABLE.y + 3.4, 2.0), mat('kchair', '#E2382E', 0.5), None, 0.06)
    rbox('KChairB', (2.2, 0.35, 2.6), (KTABLE.x + dx, KTABLE.y + 4.4, 3.4), mat('kchair', '#E2382E', 0.5), None, 0.06)
STAIR_X = KX - 11.5; STEP_D = 1.5; STEP_H = 1.0     # step k: top at z (k+1)*1.0, centre y = -7 + k*1.5 (rises toward +Y)
for k in range(9):
    rbox('Step', (6.0, STEP_D, (k + 1) * STEP_H), (STAIR_X, -7.0 + k * STEP_D, (k + 1) * STEP_H / 2), mat('stairw', '#A86A3A', 0.6), None, 0.03)
    rbox('StepNose', (6.1, 0.3, 0.12), (STAIR_X, -7.0 + k * STEP_D - STEP_D / 2 + 0.15, (k + 1) * STEP_H + 0.02), mat('stairn', '#8A5232', 0.6), None, 0.02)
for k in range(9): box('Baluster', (0.15, 0.15, 3.0), (STAIR_X + 3.0, -7.0 + k * STEP_D, (k + 1) * STEP_H + 1.5), WHITE)
box('Rail', (0.35, 9 * STEP_D * 1.25, 0.3), (STAIR_X + 3.0, -7.0 + 4 * STEP_D, 5 * STEP_H + 3.0), mat('railw', '#8A5232', 0.6), rot=(math.atan2(STEP_H, STEP_D), 0, 0))
for i, png in enumerate(['w_poster1.png', 'w_poster3.png']): noshadow(tex_plane('KFrame', 2.6, 2.0, tex_mat('kframe%d' % i, png, 0.6), (KX - 14.7, -4.0 + i * 5.5, 8.0 + i * 2.5), rot=(0, 0, math.radians(-90))))
ceiling_light(KX, 0, 12.9)
bpy.ops.object.light_add(type='POINT', location=HIDE); NL = bpy.context.object; NL.data.energy = 0.0; NL.data.color = (0.65, 0.75, 1.0); NL.data.shadow_soft_size = 2.0
# ---- front walls (cameras stay inside the rooms; walls cast no shadow)
for x0, w, d, h, m in [(RX, 24, 18, 12, RWALL), (CX, 30, 24, 13, CWALL), (LX, 28, 22, 12, LWALL), (PX, 24, 18, 12, PWALL), (OX, 40, 30, 13, OWALL), (FX, 36, 26, 13, FWALL), (KX, 30, 22, 13, KWALL)]:
    wall('Front', (w, 0.5, h), (x0, -d / 2, h / 2), m)
KVIEW_HOME = Vector(KVIEW.location)
