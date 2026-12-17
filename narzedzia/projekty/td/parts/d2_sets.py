# ======================== MY TWIN IS A DOG sets
def ground(x0, c=None): box('Ground_%d' % int(x0), (300, 300, 1), (x0, 0, -0.52), c or GRASS)
TILES = tex_mat('tiles', 'w_tiles.png', 0.4, grain=0.3)
def prop_hide(o): o.location = HIDE; return o
# ---- HOSPITAL NURSERY (x=4500)
HX = 4500.0
floor_tex('HFloor', 26, 20, TILES, (HX, 0, 0.01), 3)
room_walls(HX, 26, 20, 12, mat('hwallc', '#D8EEF6', 0.85), back_open=(-6, 6.4, 6, 5))
window(HX - 6, 10.0, 6.4, 6, 5)
noshadow(tex_plane('NurSign', 8, 2, tex_mat('s_nursery', 's_nursery.png', 0.6, emit=0.15), (HX + 5, 9.7, 9.0)))
BAS = []
for i, bx in enumerate((-3.2, 3.2)):
    b = empty('Bassinet%d' % i, (HX + bx, 3.0, 0))
    for dx in (-1.1, 1.1):
        for dy in (-1.6, 1.6): box('BLeg', (0.18, 0.18, 2.8), (dx, dy, 1.4), mat('chrome', '#E8E8F0', 0.15, metal=1.0), b)
    rbox('BBase', (2.8, 4.0, 0.3), (0, 0, 2.9), WHITE, b, 0.08)
    for dx in (-1.35, 1.35): rbox('BSide', (0.12, 4.0, 1.0), (dx, 0, 3.5), mat('bplast', '#CFE8F6', 0.2), b, 0.05)
    for dy in (-1.95, 1.95): rbox('BEnd', (2.8, 0.12, 1.0), (0, dy, 3.5), mat('bplast', '#CFE8F6', 0.2), b, 0.05)
    rbox('BBlank', (2.5, 3.6, 0.3), (0, 0, 3.2), mat('blank%d' % i, ['#9CCBF0', '#F7B8CC'][i], 0.9), b, 0.12)
    noshadow(tex_plane('BTag', 1.6, 0.62, tex_mat('btag%d' % i, ['p_tag_baby.png', 'p_tag_buddy.png'][i], 0.6), (0, -2.03, 3.6), parent=b))
    BAS.append(b)
ceiling_light(HX, 0, 11.9); ceiling_light(HX - 6, -4, 11.9)
for k in range(3): rbox('HCab', (3, 1.6, 4), (HX + 8 + 0, 8.8, 2), mat('hcab', '#F2F2F2', 0.5), None, 0.05) if k == 0 else None
# ---- HOSPITAL EXTERIOR (x=4800), facade faces -Y at y=18
HEX = 4800.0
ground(HEX); box('HPlaza', (60, 30, 0.1), (HEX, 4, 0.05), SIDEW)
rbox('HBld', (56, 16, 22), (HEX, 26, 11), mat('hbld', '#F4F4F2', 0.7), None, 0.1)
for wx in range(-24, 25, 8):
    for wz in (12.5, 18.5): rbox('HWin', (5, 0.4, 3.4), (HEX + wx, 17.9, wz), mat('hglass', '#A8D0F0', 0.15, '#CFE8FF', 0.4), None, 0.03)
noshadow(tex_plane('HSign', 18, 4.5, tex_mat('s_hosp', 's_hosp.png', 0.6, emit=0.2), (HEX, 17.7, 8.6)))
rbox('HDoors', (10, 0.4, 6), (HEX, 17.9, 3), mat('hglass', '#A8D0F0', 0.15, '#CFE8FF', 0.4), None, 0.04); box('HDoorL', (0.3, 0.6, 6), (HEX, 17.8, 3), WHITEP)
rbox('HCanopy', (16, 5, 0.6), (HEX, 15.6, 6.6), mat('hcan', '#E2382E', 0.5), None, 0.1)
for k in range(6): tree(HEX - 40 + k * 16 if k != 2 and k != 3 else HEX + 70, 9 if k % 2 else -14, 1.4)
car(HEX + 14, -6, '#2471A3'); car(HEX - 16, -6, '#F2F2F2')
# ---- BACKYARD / PARK (x=5200): lawn, white fence, house back, doghouse
BYX = 5200.0
ground(BYX)
house(BYX + 6, 34, -1, 2)
for xx in range(-40, 41, 2): rbox('Picket', (1.2, 0.3, 3.4), (BYX + xx, 24, 1.7), WHITEP, None, 0.06)
for zz in (1.2, 2.6): box('Rail', (82, 0.25, 0.3), (BYX, 24.3, zz), WHITEP)
for k, (tx, ty, ts) in enumerate([(-30, 14, 1.5), (-22, 30, 1.8), (26, 16, 1.4), (34, 4, 1.7), (-36, -4, 1.6), (40, -20, 1.8), (-44, -24, 1.7), (14, 40, 2.0)]): tree(BYX + tx, ty, ts)
DH = empty('Doghouse', (BYX - 6, 10, 0), rot=(0, 0, math.radians(12)))
DHW = mat('dhred', '#C83A2E', 0.7)
rbox('DHBack', (7, 0.5, 5), (0, 3.5, 2.5), DHW, DH, 0.08)
for sx in (-1, 1): rbox('DHSide', (0.5, 7, 5), (sx * 3.25, 0, 2.5), DHW, DH, 0.08)
rbox('DHFL', (2.2, 0.5, 5), (-2.4, -3.5, 2.5), DHW, DH, 0.08); rbox('DHFR', (2.2, 0.5, 5), (2.4, -3.5, 2.5), DHW, DH, 0.08); rbox('DHFT', (7, 0.5, 1.0), (0, -3.5, 4.5), DHW, DH, 0.08)
box('DHFloor', (6.6, 7, 0.3), (0, 0, 0.15), mat('dhfl', '#8A5A30', 0.8), DH)
obj_from(PRISM, 'DHRoof', (0, 0, 5.0), DH, mat('dhroof', '#F2F2F2', 0.6), (7.8, 8.4, 2.6)); obj_from(PRISM, 'DHRoof', (0, 0, 5.0), DH, mat('dhroof', '#F2F2F2', 0.6), (7.8, 8.4, 2.6), rot=(0, 0, math.radians(90))) if False else None
noshadow(tex_plane('DHSign', 2.4, 1.2, tex_mat('p_me', 'p_me.png', 0.7), (0, -3.8, 5.8), parent=DH))
DHDOOR = DH.matrix_world if False else None
BOWLM = mat('bowl', '#2D63C8', 0.3)
def bowl(p, parent=None, c=None): b = obj_from(CYL, 'Bowl', p, parent, mat('bowl' + (c or '#2D63C8'), c or '#2D63C8', 0.3), (0.9, 0.9, 0.35)); obj_from(CYL, 'Food', (p[0], p[1], p[2] + 0.2), parent, mat('kibble', '#8A5A30', 0.9), (0.75, 0.75, 0.1)); return b
bowl((BYX - 1.5, 5.2, 0.18))
# ---- BATHROOM (x=5600)
BAX = 5600.0
floor_tex('BaFloor', 18, 14, TILES, (BAX, 0, 0.01), 2.5)
room_walls(BAX, 18, 14, 11, mat('bawall', '#BFE6E0', 0.6))
wall_tex('BaTile', 18, 5, TILES, (BAX, 6.7, 2.5), 2.5)
TOIL = empty('Toilet', (BAX - 1, 4.4, 0))
rbox('TBase', (2.0, 2.4, 2.0), (0, 0, 1.0), WHITE, TOIL, 0.3); rbox('TBowl', (2.6, 3.2, 0.5), (0, -0.2, 2.2), WHITE, TOIL, 0.2)
box('TWater', (1.9, 2.4, 0.1), (0, -0.25, 2.42), mat('twater', '#5FB8E8', 0.05, '#7FD0FF', 0.5), TOIL)
rbox('TTank', (2.8, 1.1, 2.6), (0, 1.7, 3.2), WHITE, TOIL, 0.2); rbox('TLid', (2.5, 0.2, 2.9), (0, 1.0, 3.8), WHITE, TOIL, 0.1)
rbox('TFlush', (0.5, 0.2, 0.2), (0.9, 1.1, 4.2), mat('chrome', '#E8E8F0', 0.15, metal=1.0), TOIL, 0.05)
rbox('Sink', (3.2, 2.2, 0.8), (BAX + 5, 5.4, 3.6), WHITE, None, 0.2); box('SinkPed', (1.0, 1.0, 3.2), (BAX + 5, 5.6, 1.6), WHITE)
rbox('Mirror', (3.4, 0.2, 3.6), (BAX + 5, 6.6, 7.2), mat('mirror', '#CFE4F0', 0.05, metal=0.9), None, 0.06)
rbox('Towel', (2.2, 0.3, 3.0), (BAX - 6, 6.6, 6.0), mat('towel', '#F2C12E', 0.9), None, 0.2)
ceiling_light(BAX, 0, 10.9)
# ---- DOG FAMILY HOME (x=6000)
DGX = 6000.0
floor_tex('DgFloor', 26, 20, WOODF, (DGX, 0, 0.01), 4)
room_walls(DGX, 26, 20, 12, mat('dgwall', '#F2D8A8', 0.85), back_open=(5, 6.4, 6, 5))
window(DGX + 5, 10.0, 6.4, 6, 5)
noshadow(tex_plane('DgSign', 7, 1.75, tex_mat('p_dogs', 'p_dogs.png', 0.7), (DGX - 6, 9.7, 8.4)))
for k, (bx, c) in enumerate([(-8, '#C0392B'), (-2, '#2D63C8'), (8, '#4FB862')]):
    obj_from(CYL, 'DogBed', (DGX + bx, 4.5, 0.4), None, mat('dbed' + c, c, 0.9), (2.4, 2.0, 0.8)); obj_from(CYL, 'DogBedIn', (DGX + bx, 4.5, 0.6), None, mat('dbedin', '#F2E6D0', 0.9), (2.0, 1.6, 0.7))
for k, c in enumerate(['#E2382E', '#2D63C8', '#F2C12E']): bowl((DGX - 3 + k * 2.2, -1.5, 0.18), c=c)
for k in range(7): rbox('Bone', (1.2, 0.35, 0.3), (DGX - 10 + k * 3.1, -5 + (k % 3) * 1.4, 0.15), mat('bone', '#F6F0E0', 0.6), None, 0.12, rot=(0, 0, k * 0.9))
ceiling_light(DGX, 0, 11.9)
bpy.ops.object.light_add(type='POINT', location=(BYX - 2.0, 2.0, 6.5)); DHL = bpy.context.object; DHL.data.energy = 0.0; DHL.data.color = (1.0, 0.85, 0.6); DHL.data.shadow_soft_size = 1.0
