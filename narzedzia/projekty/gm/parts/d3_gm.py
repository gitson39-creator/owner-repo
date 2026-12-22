# ======================== MY GRANDMA JOINED MY CLASS extras: classroom door, podium, posters, props, UI billboards
def _asp(png):
    im = bpy.data.images.load(os.path.join(ROOT, 'tex', png), check_existing=True); w, h = im.size; return w / h
def ui_plane(name, png, h, emit=1.2):
    return noshadow(tex_plane(name, h * _asp(png), h, tex_mat('ui_' + name, png, 0.6, emit=emit, alpha=True), HIDE))
# ---- classroom door (right wall x=CX+15, hinge at y=-8, opens inward), bright hallway behind
DOORH = V3((CX + 14.75, -8.0, 0))
noshadow(tex_plane('Hall', 4.0, 8.0, mat('hall', '#FFF6E0', 0.5, '#FFF6E0', 1.5), (CX + 14.98, -6.0, 4.0), rot=(0, 0, math.radians(-90))))
DOOR = empty('DoorG', DOORH); rbox('DoorP', (0.3, 4.0, 8.0), (0, 2.0, 4.0), mat('doorw', '#A86A3A', 0.6), DOOR, 0.05)
obj_from(SPH, 'Knob', (-0.25, 3.5, 4.0), DOOR, mat('knob', '#E8B830', 0.3, metal=0.8), (0.18, 0.18, 0.18))
PODIUM = rbox('Podium', (3.0, 2.0, 4.2), (CX - 3.0, 6.0, 2.1), mat('podium', '#2D63C8', 0.5), None, 0.06); PODIUM_P = V3((CX - 3.0, 6.0, 0)); PODIUM.location.z = -500
for i, px in enumerate((CX - 11.0, CX + 9.0)): noshadow(tex_plane('VPoster', 2.4, 3.2, tex_mat('votegma', 'p_votegma.png', 0.6, emit=0.2), (px, 11.65, 7.4)))
# ---- props
WALKER = empty('Walker', HIDE); _wm = mat('walker', '#C8CCD4', 0.25, metal=0.7)
for sx in (-1, 1):
    for sy in (-1, 1): box('WLeg', (0.14, 0.14, 3.2), (sx * 1.1, sy * 0.7, 1.6), _wm, WALKER)
    box('WSide', (0.14, 1.5, 0.14), (sx * 1.1, 0, 3.2), _wm, WALKER)
box('WFront', (2.3, 0.14, 0.14), (0, -0.7, 3.2), _wm, WALKER)
for sx in (-1, 1):
    for sy in (-1, 1): obj_from(SPH, 'WFoot', (sx * 1.1, sy * 0.7, 0.08), WALKER, mat('wfoot', '#3EB04A', 0.6), (0.22, 0.22, 0.12))
BACKP = empty('Backp', HIDE); rbox('BpB', (1.6, 0.8, 1.8), (0, 0, 0), mat('backp', '#E0508A', 0.6), BACKP, 0.2); rbox('BpP', (1.2, 0.3, 0.8), (0, 0.5, -0.4), mat('backp2', '#F28AB8', 0.6), BACKP, 0.12)
PURSE = empty('Purse', HIDE); rbox('PuB', (1.1, 0.5, 0.8), (0, 0, -0.5), mat('purse', '#8A3A6A', 0.4), PURSE, 0.12); rbox('PuH', (0.8, 0.1, 0.5), (0, 0, 0.1), mat('purse', '#8A3A6A', 0.4), PURSE, 0.04)
rbox('PuC', (0.3, 0.1, 0.2), (0, -0.28, -0.25), mat('pgold', '#E8B830', 0.3, metal=0.8), PURSE, 0.03)
TRAY = empty('Tray', HIDE); rbox('TrB', (2.4, 1.6, 0.12), (0, 0, 0), mat('tray', '#E8A030', 0.5), TRAY, 0.04)
obj_from(SPH, 'TrF1', (-0.5, 0, 0.2), TRAY, mat('food', '#C8673A', 0.7), (0.5, 0.45, 0.2)); obj_from(SPH, 'TrF2', (0.6, 0.1, 0.2), TRAY, mat('foodg', '#7AB648', 0.7), (0.4, 0.35, 0.2))
CANDY = [obj_from(SPH, 'Candy%d' % k, HIDE, None, mat('candy%d' % (k % 5), ['#FF4A7A', '#FFC93A', '#2F8FE0', '#3EB04A', '#B85AE0'][k % 5], 0.3, ['#FF4A7A', '#FFC93A', '#2F8FE0', '#3EB04A', '#B85AE0'][k % 5], 0.4), (0.3, 0.18, 0.18)) for k in range(40)]
CONF = [rbox('Conf%d' % k, (0.25, 0.25, 0.03), HIDE, mat('conf%d' % (k % 5), ['#FF4A7A', '#FFC93A', '#2F8FE0', '#3EB04A', '#FFFFFF'][k % 5], 0.5), None, 0.01) for k in range(30)]
PAPER = noshadow(tex_plane('APaper', 1.0, 1.3, mat('apaper', '#FAFAF4', 0.8), HIDE))
BALLOT = rbox('Ballot', (0.9, 0.05, 0.6), HIDE, mat('ballot', '#FAFAF4', 0.8), None, 0.02)
MOTO = empty('Moto', HIDE); _mr = mat('motor', '#D9262E', 0.3, metal=0.4); _mb = mat('motob', '#1E1E24', 0.5)
for y in (-2.4, 2.4): obj_from(CYL, 'MWheel', (0, y, 1.1), MOTO, _mb, (1.1, 1.1, 0.5), rot=(0, math.radians(90), 0))
rbox('MBody', (1.2, 3.6, 1.2), (0, 0, 2.2), _mr, MOTO, 0.3); rbox('MSeat', (1.1, 2.0, 0.4), (0, 0.8, 2.9), _mb, MOTO, 0.15)
rbox('MFork', (0.2, 0.2, 2.4), (0, -2.2, 2.2), mat('chrome', '#D8DCE4', 0.15, metal=0.9), MOTO, 0.05, rot=(math.radians(-20), 0, 0))
rbox('MBar', (2.6, 0.2, 0.2), (0, -2.6, 3.4), mat('chrome', '#D8DCE4', 0.15, metal=0.9), MOTO, 0.05)
obj_from(SPH, 'MLamp', (0, -2.9, 3.0), MOTO, mat('mlamp', '#FFF6C0', 0.2, '#FFF6C0', 4.0), (0.35, 0.2, 0.35))
SMOKE = [obj_from(SPH, 'Smk%d' % k, HIDE, None, mat('smk', '#B8B8C0', 0.9), (0.6, 0.6, 0.6)) for k in range(10)]
HELMET = empty('Helmet', HIDE); obj_from(SPH, 'HelB', (0, 0, 0), HELMET, mat('helm', '#1E1E24', 0.25), (0.82, 0.86, 0.75)); rbox('HelV', (1.2, 0.2, 0.4), (0, -0.75, -0.1), mat('visor', '#3A3A44', 0.1), HELMET, 0.1)
# ---- UI billboards
UI = {}
for nm, png, h in [('tag90', 'ui_tag90.png', 1.2), ('tag120', 'ui_tag120.png', 1.2), ('dnew', 'ui_d_new.png', 1.05), ('dsnacks', 'ui_d_snacks.png', 1.05), ('dthere', 'ui_d_there.png', 1.05),
                   ('dspeech', 'ui_d_speech.png', 1.05), ('dparents', 'ui_d_parents.png', 1.05), ('dgrades', 'ui_d_grades.png', 1.05), ('correct', 'ui_correct.png', 1.0), ('correct2', 'ui_correct.png', 1.0),
                   ('correct3', 'ui_correct.png', 1.0), ('min2', 'ui_2min.png', 1.4), ('p100', 'ui_100.png', 1.6), ('popular', 'ui_popular.png', 1.4), ('nap', 'ui_nap.png', 1.4),
                   ('grounded', 'ui_grounded.png', 1.6), ('y80', 'ui_80.png', 1.4), ('chant0', 'ui_chant.png', 0.9), ('chant1', 'ui_chant.png', 0.9), ('chant2', 'ui_chant.png', 0.9),
                   ('unlimited', 'ui_unlimited.png', 1.4), ('autograph', 'ui_autograph.png', 1.0), ('opt1', 'ui_opt1.png', 1.2), ('opt2', 'ui_opt2.png', 1.2), ('or', 'ui_or.png', 0.8)]:
    UI[nm] = ui_plane('UI_' + nm, png, h)
ZZZ = [noshadow(tex_plane('Zz%d' % k, 0.8, 0.8, mat('zzz', '#FFFFFF', 0.4, '#CFE0FF', 2.0), HIDE)) for k in range(8)]
UIQ = []
def ui_at(nm, pos, k=1.0, face=None):
    UIQ.append((nm, Vector(pos), k, face))
def ui_flush():
    bpy.context.view_layer.update()
    for nm, p, k, face in UIQ:
        o = UI[nm]; c = face if face is not None else CAM.location
        o.location = p; o.rotation_euler = (0, 0, math.atan2(c[0] - p[0], -(c[1] - p[1]))); o.scale = (max(1e-3, k),) * 3
    UIQ.clear()
