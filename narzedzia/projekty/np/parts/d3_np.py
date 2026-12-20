# ======================== MY PARENTS ARE NPCs extras: kitchen clock / gear button / wall hole, backyard pool (x=9400), game UI planes
def _asp(png):
    im = bpy.data.images.load(os.path.join(ROOT, 'tex', png), check_existing=True); w, h = im.size; return w / h
def ui_plane(name, png, h, emit=1.2):
    return noshadow(tex_plane(name, h * _asp(png), h, tex_mat('ui_' + name, png, 0.6, emit=emit, alpha=True), HIDE))
CLOCK = noshadow(tex_plane('Clock', 2.4, 2.4, tex_mat('p_clock', 'p_clock.png', 0.5, emit=0.3, alpha=True), (KX + 7.5, 10.7, 9.0)))
GEAR = noshadow(tex_plane('Gear', 0.9, 0.9, tex_mat('ui_gear', 'ui_gear.png', 0.4, emit=4.0, alpha=True), (KX + 13.5, 10.72, 4.0)))
HOLE = noshadow(tex_plane('Hole', 3.4, 5.1, tex_mat('p_hole', 'p_hole.png', 0.9, alpha=True), HIDE, rot=(0, 0, math.radians(-90))))
HOLE_P = Vector((KX + 14.72, -3.0, 2.75))
# backyard with pool (x=9400): grass, fence at y=14, neighbour house, pool centre (YX+2, 1), water top z=0.3
YX = 9400.0
box('YGround', (200, 200, 1), (YX, 0, -0.52), GRASS)
FENCEW = mat('fence', '#C89A64', 0.7)
for xx in range(-40, 41, 2): rbox('FenceP', (1.6, 0.3, 4.0), (YX + xx, 14, 2.0), FENCEW, None, 0.05)
box('FenceRail', (82, 0.3, 0.3), (YX, 13.8, 3.2), mat('fence2', '#A87A48', 0.7))
house(YX + 10, 28, -1, 2); house(YX - 10, 28, -1, 4)
for xx in (-22, 22, 30): tree(YX + xx, 20, 1.4)
POOLC = Vector((YX + 2.0, 1.0, 0)); POOL_W, POOL_D, POOL_Z = 18.0, 9.0, 0.3
floor_plane('PoolWater', POOL_W, POOL_D, tex_mat('w_pool', 'w_pool.png', 0.1, emit=0.25), (POOLC.x, POOLC.y, POOL_Z), (2, 1))
_rim = mat('rim', '#F2F2F2', 0.6)
for sy in (-1, 1): rbox('Rim', (POOL_W + 1.6, 0.8, 0.5), (POOLC.x, POOLC.y + sy * (POOL_D / 2 + 0.4), 0.25), _rim, None, 0.06)
for sx in (-1, 1): rbox('Rim', (0.8, POOL_D, 0.5), (POOLC.x + sx * (POOL_W / 2 + 0.4), POOLC.y, 0.25), _rim, None, 0.06)
floor_tex('Deck', 8, 12, WOODF, (YX - 11.5, 1.0, 0.02), 4)
for k in range(2): rbox('Lounger', (2.2, 5.0, 0.6), (YX - 13 + 3.2 * k, 1.5, 0.9), mat('loung', '#2D63C8', 0.6), None, 0.1)
obj_from(CYL, 'Umbrella', (YX - 11.5, 5.5, 3.0), None, STEEL, (0.12, 0.12, 6.0)); obj_from(SPH, 'UmbTop', (YX - 11.5, 5.5, 6.0), None, mat('umb', '#E8323A', 0.6), (3.2, 3.2, 0.8))
for xx in (-30, 30, -38): tree(YX + xx, -18, 1.6)
# game UI planes (billboards, parked)
UI = {}
for nm, png, h in [('presse', 'ui_presse.png', 1.3), ('presse2', 'ui_presse2.png', 1.3), ('dmorning', 'ui_dlg_morning.png', 1.5), ('dweather', 'ui_dlg_weather.png', 1.5),
                   ('dfinally', 'ui_dlg_finally.png', 1.5), ('menu', 'ui_menu.png', 6.0), ('mom', 'ui_mom.png', 6.0), ('mom2', 'ui_mom2.png', 6.0), ('dad', 'ui_dad.png', 6.0),
                   ('dad2', 'ui_dad2.png', 6.0), ('tagmax', 'ui_tag_max.png', 1.4), ('tagp1', 'ui_tag_p1.png', 1.4), ('tagp2', 'ui_tag_p2.png', 1.4), ('quest', 'ui_quest.png', 1.8),
                   ('x47', 'ui_x47.png', 1.6), ('h3', 'ui_3h.png', 1.6)]:
    UI[nm] = ui_plane('UI_' + nm, png, h)
UIQ = []
def ui_at(nm, pos, k=1.0, face=None):
    """queue a UI billboard; placed facing the final camera after the shot function (ui_flush)"""
    UIQ.append((nm, Vector(pos), k, face))
def ui_flush():
    bpy.context.view_layer.update()
    for nm, p, k, face in UIQ:
        o = UI[nm]; c = face if face is not None else CAM.location
        o.location = p; o.rotation_euler = (0, 0, math.atan2(c[0] - p[0], -(c[1] - p[1]))); o.scale = (max(1e-3, k),) * 3
    UIQ.clear()
# VR headsets + controllers + broom + debris + mess
def headset(name):
    g = empty(name, HIDE); rbox(name + 'B', (1.35, 0.7, 0.7), (0, 0, 0), mat('hset', '#F4F4F8', 0.35), g, 0.18)
    rbox(name + 'L', (1.15, 0.12, 0.5), (0, -0.36, 0), mat('hlens', '#1E1E28', 0.15, '#3AA0FF', 0.6), g, 0.08)
    rbox(name + 'S', (1.45, 0.9, 0.2), (0, 0.3, 0.05), mat('hstrap', '#2A2A32', 0.6), g, 0.06)
    return g
HS1 = headset('HSetD'); HS2 = headset('HSetM')
def ctrl(name):
    g = empty(name, HIDE); rbox(name + 'B', (1.0, 0.45, 0.25), (0, 0, 0), mat('ctrl', '#1E1E24', 0.35), g, 0.1)
    for sx in (-1, 1): rbox(name + 'G', (0.35, 0.5, 0.3), (sx * 0.45, -0.15, -0.05), mat('ctrl', '#1E1E24', 0.35), g, 0.12)
    for k, c in enumerate(['#4FE06A', '#E8323A', '#3AA0FF', '#FFD23A']): rbox(name + 'Bt', (0.1, 0.1, 0.06), (0.25 + 0.1 * (k % 2), -0.05 + 0.1 * (k // 2), 0.14), mat('btn' + c, c, 0.3, c, 1.5), g, 0.02)
    return g
CTL1 = ctrl('CtlD'); CTL2 = ctrl('CtlM')
BROOM = empty('Broom', HIDE); rbox('BrSt', (0.18, 0.18, 4.6), (0, 0, 0), mat('broomst', '#C89A64', 0.6), BROOM, 0.05)
rbox('BrHd', (1.6, 0.5, 0.9), (0, 0, -2.5), mat('broomhd', '#E8C040', 0.8), BROOM, 0.1)
DEBRIS = [rbox('Deb%d' % k, (0.5, 0.35, 0.3), HIDE, KWALL, None, 0.03) for k in range(14)]
MESSI = []
for k, (x, y, c) in enumerate([(-3, -2, '#E2382E'), (2.5, -3, '#2D63C8'), (5, 1.5, '#4FB862'), (-6, 0.5, '#F2C12E'), (0.5, 2.5, '#9A5AB8'), (-1.5, -4.5, '#F28AB8')]):
    MESSI.append(rbox('Mess%d' % k, (1.4, 1.0, 0.35), HIDE, mat('mess' + c, c, 0.7), None, 0.15))
MESS_P = [Vector((RX + x, y, 0.2)) for (x, y, c) in [(-3, -2, 0), (2.5, -3, 0), (5, 1.5, 0), (-6, 0.5, 0), (0.5, 2.5, 0), (-1.5, -4.5, 0)]]
