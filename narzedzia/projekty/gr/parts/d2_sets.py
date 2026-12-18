# ======================== GROUNDED FOR 100 YEARS sets
def ground(x0, c=None): box('Ground_%d' % int(x0), (300, 300, 1), (x0, 0, -0.52), c or GRASS)
def prop_hide(o): o.location = HIDE; return o
# ---- HOME (x=7000): our house (left) with the bedroom window upstairs, the girl's house (right). Facades face -Y at y=0.
GF = 7000.0
ground(GF)
box('GRoad', (300, 14, 0.06), (GF, -36, 0.03), ASPH)
for xx in range(-140, 141, 12): box('GDash', (4, 0.35, 0.02), (GF + xx, -36, 0.07), mat('ylw', '#F2C12E', 0.7))
box('GWalk', (300, 4.2, 0.36), (GF, -27, 0.18), SIDEW)
box('GPath', (3.4, 24, 0.1), (GF - 12, -13, 0.05), SIDEW)
HWALL = mat('hwallA', '#E8D8C0', 0.8); HWALLB = mat('hwallB', '#C8E0F0', 0.8); TRIM = mat('trimw', '#FAFAFA', 0.5)
def fw(name, x0, x1, z0, z1, m, y=0.0, th=0.5):   # front-wall piece from x0..x1, z0..z1 (no shadow: the sun lights the rooms)
    return wall(name, (x1 - x0, th, z1 - z0), ((x0 + x1) / 2, y, (z0 + z1) / 2), m)
WA = (GF - 6.0, 10.5, 5.0, 4.4)          # window A (cx, cz, w, h)
DA = (GF - 12.0, 3.2, 5.6)               # front door A (cx, w, h)
# house A shell: x GF-16..GF, y 0..14, height 14
fw('FA1', GF - 16, DA[0] - DA[1] / 2, 0, 7, HWALL); fw('FA2', DA[0] + DA[1] / 2, GF, 0, 7, HWALL); fw('FA3', DA[0] - DA[1] / 2, DA[0] + DA[1] / 2, DA[2], 7, HWALL)
fw('FA4', GF - 16, WA[0] - WA[2] / 2, 7, 14, HWALL); fw('FA5', WA[0] + WA[2] / 2, GF, 7, 14, HWALL)
fw('FA6', WA[0] - WA[2] / 2, WA[0] + WA[2] / 2, 7, WA[1] - WA[3] / 2, HWALL); fw('FA7', WA[0] - WA[2] / 2, WA[0] + WA[2] / 2, WA[1] + WA[3] / 2, 14, HWALL)
for s in (-1, 1): wall('SA', (0.5, 14, 14), (GF - 8 + s * 8, 7, 7), HWALL)
wall('BA', (16, 0.5, 14), (GF - 8, 14, 7), HWALL)
box('FloorA2', (15.5, 13.5, 0.4), (GF - 8, 7, 6.8), WOODF)
box('FloorA1', (15.5, 13.5, 0.2), (GF - 8, 7, 0.1), mat('dkfloor', '#5A4030', 0.8))
for (sz, p) in [((WA[2] + 0.6, 0.7, 0.35), (WA[0], -0.1, WA[1] - WA[3] / 2 - 0.1)), ((WA[2] + 0.6, 0.7, 0.35), (WA[0], -0.1, WA[1] + WA[3] / 2 + 0.1)),
                ((0.35, 0.7, WA[3] + 0.5), (WA[0] - WA[2] / 2 - 0.1, -0.1, WA[1])), ((0.35, 0.7, WA[3] + 0.5), (WA[0] + WA[2] / 2 + 0.1, -0.1, WA[1]))]:
    rbox('WAfr', sz, p, TRIM, None, 0.04)
rbox('WAsill', (WA[2] + 1.2, 1.4, 0.3), (WA[0], -0.4, WA[1] - WA[3] / 2 - 0.25), TRIM, None, 0.05)
for s in (-1, 1): rbox('Shutter', (1.6, 0.3, WA[3] + 0.2), (WA[0] + s * (WA[2] / 2 + 1.2), -0.3, WA[1]), mat('shutter', '#2D63C8', 0.5), None, 0.04)
ROOF_A = obj_from(PRISM, 'RoofA', (GF - 8, 7, 14), None, mat('roofA', '#7A4A3A', 0.8), (17.4, 15.4, 5.0))
rbox('ChimA', (1.6, 1.6, 4), (GF - 3.5, 9, 17), mat('brick2', '#A8543A', 0.8), ROOF_A if False else None, 0.04)
# interior lining (bedroom upstairs): pale blue walls, bed, desk, posters, door on the left wall
RIN = mat('rin', '#CFE2F2', 0.85)
wall('RinB', (15.4, 0.2, 7), (GF - 8, 13.6, 10.5), RIN); wall('RinL', (0.2, 13.4, 7), (GF - 15.6, 7, 10.5), RIN); wall('RinR', (0.2, 13.4, 7), (GF - 0.4, 7, 10.5), RIN)
wall('RinF1', (WA[0] - WA[2] / 2 - (GF - 15.7), 0.2, 7), ((GF - 15.7 + WA[0] - WA[2] / 2) / 2, 0.36, 10.5), RIN)
wall('RinF2', (GF - 0.3 - (WA[0] + WA[2] / 2), 0.2, 7), ((GF - 0.3 + WA[0] + WA[2] / 2) / 2, 0.36, 10.5), RIN)
Z2 = 7.0
rbox('BedF', (4.6, 7.0, 1.2), (GF - 12.7, 10.1, Z2 + 0.6), mat('bedwood', '#E8E0D4', 0.6), None, 0.05)
rbox('BedM', (4.4, 6.6, 0.8), (GF - 12.7, 10.1, Z2 + 1.5), mat('blanket', '#3E78D8', 0.7), None, 0.1)
rbox('BedP', (3.2, 1.4, 0.6), (GF - 12.7, 12.6, Z2 + 2.1), WHITE, None, 0.2)
rbox('Desk2', (5, 2.6, 0.3), (GF - 3.2, 11.8, Z2 + 3.2), mat('deskw', '#F2F0EA', 0.5), None, 0.04)
for dx in (-2.2, 2.2): box('DLeg2', (0.3, 2.4, 3.1), (GF - 3.2 + dx, 11.8, Z2 + 1.55), mat('deskw', '#F2F0EA', 0.5))
for i, (px, png) in enumerate([(GF - 9.5, 'w_poster1.png'), (GF - 5.5, 'w_poster3.png')]): noshadow(tex_plane('PosterG', 2.4, 3.2, tex_mat('gposter%d' % i, png, 0.6), (px, 13.45, Z2 + 4.6)))
RDOOR_P = V3 = Vector((GF - 15.45, 5.0, Z2))
RDOOR = rbox('RDoor', (0.3, 3.4, 5.4), RDOOR_P + Vector((0, 0, 2.9)), mat('rdoor', '#A86A3A', 0.5), None, 0.04)
rbox('RKnob', (0.3, 0.3, 0.3), RDOOR_P + Vector((0.25, -1.1, 2.7)), mat('brass', '#E0B040', 0.3, metal=0.8), None, 0.05)
noshadow(tex_plane('RugG', 6, 4.5, mat('rug', '#F2C12E', 0.9), (GF - 7, 6, Z2 + 0.03), rot=(math.radians(-90), 0, 0)))
SCRIB = noshadow(tex_plane('Scribble', 5.0, 3.75, tex_mat('p_scribble', 'p_scribble.png', 0.7, alpha=True), (GF - 7.5, 13.45, Z2 + 2.6)))
# ground floor seen through the open front door: dark hall
noshadow(tex_plane('HallDark', DA[1], DA[2], mat('halldk', '#3A2A20', 0.9), (DA[0], 1.5, DA[2] / 2)))
FDOOR = empty('FDoor', (DA[0] - DA[1] / 2, 0.0, 0))
rbox('FDoorW', (DA[1], 0.35, DA[2]), (DA[1] / 2, 0, DA[2] / 2), mat('hdoor', '#D9262E', 0.45), FDOOR, 0.04)
rbox('FDoorK', (0.3, 0.3, 0.3), (DA[1] - 0.5, -0.3, DA[2] * 0.48), mat('brass', '#E0B040', 0.3, metal=0.8), FDOOR, 0.05)
rbox('FStep', (5, 1.6, 0.4), (DA[0], -1.0, 0.2), SIDEW, None, 0.03)
# house B (the girl next door): x GF+3..GF+17, window B close to house A
WB = (GF + 6.0, 10.5, 4.4, 4.4)
fw('FB1', GF + 3, GF + 17, 0, 7, HWALLB); fw('FB2', GF + 3, WB[0] - WB[2] / 2, 7, 14, HWALLB); fw('FB3', WB[0] + WB[2] / 2, GF + 17, 7, 14, HWALLB)
fw('FB4', WB[0] - WB[2] / 2, WB[0] + WB[2] / 2, 7, WB[1] - WB[3] / 2, HWALLB); fw('FB5', WB[0] - WB[2] / 2, WB[0] + WB[2] / 2, WB[1] + WB[3] / 2, 14, HWALLB)
for s in (-1, 1): wall('SB', (0.5, 14, 14), (GF + 10 + s * 7, 7, 7), HWALLB)
wall('BB', (14, 0.5, 14), (GF + 10, 14, 7), HWALLB)
box('FloorB2', (13.5, 13.5, 0.4), (GF + 10, 7, 6.8), WOODF)
wall('BinB', (6, 0.2, 7), (WB[0], 5.0, 10.5), mat('binb', '#F7C6D8', 0.85))
for (sz, p) in [((WB[2] + 0.6, 0.7, 0.35), (WB[0], -0.1, WB[1] - WB[3] / 2 - 0.1)), ((WB[2] + 0.6, 0.7, 0.35), (WB[0], -0.1, WB[1] + WB[3] / 2 + 0.1)),
                ((0.35, 0.7, WB[3] + 0.5), (WB[0] - WB[2] / 2 - 0.1, -0.1, WB[1])), ((0.35, 0.7, WB[3] + 0.5), (WB[0] + WB[2] / 2 + 0.1, -0.1, WB[1]))]:
    rbox('WBfr', sz, p, TRIM, None, 0.04)
rbox('WBsill', (WB[2] + 1.2, 1.4, 0.3), (WB[0], -0.4, WB[1] - WB[3] / 2 - 0.25), TRIM, None, 0.05)
for s in (-1, 1): rbox('ShutterB', (1.4, 0.3, WB[3] + 0.2), (WB[0] + s * (WB[2] / 2 + 1.1), -0.3, WB[1]), mat('shutterB', '#FF6FAE', 0.5), None, 0.04)
obj_from(PRISM, 'RoofB', (GF + 10, 7, 14), None, mat('roofB', '#4A5A6E', 0.8), (15.4, 15.4, 4.6))
for wx in (GF + 13, GF + 9): rbox('WinB1', (2.6, 0.4, 2.6), (wx, -0.2, 3.6), mat('hglass', '#A8D0F0', 0.15, '#CFE8FF', 0.4), None, 0.03)
rbox('WinA1', (3.0, 0.4, 2.6), (GF - 5, -0.2, 3.6), mat('hglass', '#A8D0F0', 0.15, '#CFE8FF', 0.4), None, 0.03)
# yard: bushes, trees, mailbox, fence
for bx in (GF - 15, GF - 8.5, GF - 2.5, GF + 5, GF + 15): obj_from(SPH, 'BushG', (bx, -1.4, 0.8), None, mat('bush', '#4E9A42', 0.9), (1.5, 1.0, 1.1))
for tx_ in (GF - 24, GF + 24): tree(tx_, -4, 1.4)
for k in range(20):
    rr = random.Random(k + 40); tree(GF + rr.uniform(-80, 80), rr.uniform(26, 60), rr.uniform(1.2, 1.8))
MAILBOX = Vector((GF - 4, -22, 0))
box('MBPost', (0.4, 0.4, 3.4), MAILBOX + Vector((0, 0, 1.7)), mat('mbp', '#6A4A2E', 0.7))
rbox('MBBox', (1.0, 2.0, 1.1), MAILBOX + Vector((0, 0, 3.9)), mat('mbb', '#2D63C8', 0.4), None, 0.3)
MBFLAG = rbox('MBFlag', (0.12, 0.2, 1.0), MAILBOX + Vector((0.6, 0.4, 4.3)), mat('mbf', '#D9262E', 0.5), None, 0.03)
for x in range(-40, 41, 3):
    if abs(x + 12) > 3: box('Picket', (0.4, 0.3, 2.4), (GF + x, -24.0, 1.2), WHITEP)
box('FenceRail', (80, 0.2, 0.3), (GF, -24.0, 1.7), WHITEP)
# fire alarm (red light on the facade)
ALARM = rbox('Alarm', (1.0, 0.4, 1.0), (GF - 1.6, -0.35, 12.6), mat('alarm', '#D9262E', 0.3, '#FF2020', 0.0), None, 0.2)
ALARM_E = emission_of(MATS['alarm'])
bpy.ops.object.light_add(type='POINT', location=(GF - 1.6, -2.0, 12.6)); ALARML = bpy.context.object; ALARML.data.energy = 0.0; ALARML.data.color = (1, 0.15, 0.1); ALARML.data.shadow_soft_size = 0.5
# ---- WHITE HOUSE (x=7600): backdrop + podium + flags
PX = 7600.0
ground(PX)
noshadow(tex_plane('WHBack', 64, 36, tex_mat('s_wh', 's_wh.png', 0.8, emit=0.55), (PX, 30, 14)))
box('WHStage', (24, 10, 0.8), (PX, 4, 0.4), mat('stagec', '#D9262E', 0.7))
for fx in (-7, 7):
    box('FPole', (0.3, 0.3, 12), (PX + fx, 6, 6), mat('chrome', '#E8E8F0', 0.15, metal=1.0))
    noshadow(tex_plane('Flag', 4.2, 2.6, tex_mat('usflag', 'p_flag.png', 0.7), (PX + fx + 2.2, 6, 10.4)))
