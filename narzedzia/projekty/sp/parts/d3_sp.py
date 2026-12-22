# ======================== I SWALLOWED MY PHONE extras: nurse office (x=9400), wall socket, props, UI billboards
def _asp(png):
    im = bpy.data.images.load(os.path.join(ROOT, 'tex', png), check_existing=True); w, h = im.size; return w / h
def ui_plane(name, png, h, emit=1.2):
    return noshadow(tex_plane(name, h * _asp(png), h, tex_mat('ui_' + name, png, 0.6, emit=emit, alpha=True), HIDE))
# ---- NURSE OFFICE (x=9400): 22 x 18, cot along the back wall (top z=2.4), red-cross sign, cabinet
NX = 9400.0
floor_tex('NFloor', 22, 18, TILE, (NX, 0, 0.01), 3)
NWALL = mat('nwall', '#E4F0F4', 0.85)
room_walls(NX, 22, 18, 12, NWALL)
NCOT = V3((NX - 1.0, 5.6, 0)); NCOT_TOP = 2.4
rbox('NCot', (9.0, 3.6, 0.6), (NCOT.x, NCOT.y, 2.1), mat('ncot', '#F4F4F4', 0.7), None, 0.2)
for dx in (-4.0, 4.0):
    for dy in (-1.5, 1.5): box('NCotLeg', (0.25, 0.25, 1.8), (NCOT.x + dx, NCOT.y + dy, 0.9), STEEL)
rbox('NPillow', (2.4, 2.2, 0.5), (NCOT.x - 3.2, NCOT.y, 2.6), WHITE, None, 0.15)
noshadow(tex_plane('NSign', 8.0, 2.4, tex_mat('s_nurse', 's_nurse.png', 0.5, emit=0.15), (NX, 8.7, 8.6)))
rbox('NCab', (3.6, 2.0, 6.0), (NX + 7.5, 7.6, 3.0), mat('ncab', '#F4F4F8', 0.4), None, 0.05)
for k in range(3): rbox('NBottle', (0.6, 0.6, 1.0), (NX + 6.6 + k * 0.9, 6.5, 6.5), mat('nbot%d' % k, ['#E2382E', '#2D63C8', '#4FB862'][k], 0.3), None, 0.1)
rbox('NScale', (2.0, 2.0, 0.3), (NX - 8.0, 6.0, 0.15), STEEL, None, 0.05); box('NScaleP', (0.3, 0.3, 6.0), (NX - 8.0, 7.0, 3.0), STEEL)
ceiling_light(NX, 0, 11.9)
wall('Front', (22, 0.5, 12), (NX, -9, 6), NWALL)
# ---- wall socket in Max's room (back wall, low) + night lamp glow
SOCKET = V3((RX + 4.0, 8.93, 1.6))
noshadow(tex_plane('Socket', 0.6, 0.8, tex_mat('p_socket', 'p_socket.png', 0.5, emit=0.2), SOCKET))
# ---- props
PHONE = empty('Phone', HIDE); rbox('PhB', (0.62, 0.1, 1.15), (0, 0, 0), mat('phb', '#1E1E24', 0.3), PHONE, 0.06)
noshadow(tex_plane('PhS', 0.54, 1.02, tex_mat('w_phone', 'w_phone.png', 0.3, emit=1.0), (0, -0.056, 0), parent=PHONE))
SANDW = empty('Sandw', HIDE)
for z, c, sz in [(0.0, '#E8C890', (1.1, 1.0, 0.18)), (0.16, '#4FB862', (1.2, 1.05, 0.08)), (0.25, '#E2382E', (1.0, 0.9, 0.1)), (0.38, '#E8C890', (1.1, 1.0, 0.18))]:
    rbox('Sw', sz, (0, 0, z), mat('sw' + c, c, 0.7), SANDW, 0.06)
CHARGER = empty('Charger', HIDE); rbox('ChB', (0.55, 0.4, 0.6), (0, 0, 0), WHITE, CHARGER, 0.08)
for sx in (-0.12, 0.12): rbox('ChP', (0.06, 0.04, 0.3), (sx, 0, 0.42), STEEL, CHARGER, 0.01)
CABM = mat('cable', '#F4F4F4', 0.5)
CABLE = [rbox('Cab%d' % k, (0.12, 0.12, 0.5), HIDE, CABM, None, 0.04) for k in range(16)]
def cable(p0, p1, sag=1.0, n=16):
    """white cable from p0 to p1 hanging by sag (z dip at the middle)"""
    p0, p1 = Vector(p0), Vector(p1); pts = []
    for k in range(n + 1):
        u = k / n; p = p0.lerp(p1, u); p.z -= sag * 4 * u * (1 - u); pts.append(p)
    for k, o in enumerate(CABLE[:n]):
        a, b = pts[k], pts[k + 1]; m = (a + b) * 0.5; dv = b - a; L = max(dv.length, 1e-4)
        o.location = m; o.rotation_euler = dv.to_track_quat('Z', 'Y').to_euler(); o.scale = (1, 1, L / 0.5)
STETH = empty('Steth', HIDE); obj_from(CYL, 'StD', (0, 0, 0), STETH, STEEL, (0.3, 0.3, 0.12))
STM = mat('steth', '#2A2A32', 0.5)
STUBE = [rbox('Stt%d' % k, (0.08, 0.08, 0.5), HIDE, STM, None, 0.03) for k in range(10)]
def tube(p0, p1, sag=0.6):
    p0, p1 = Vector(p0), Vector(p1); n = len(STUBE); pts = []
    for k in range(n + 1):
        u = k / n; p = p0.lerp(p1, u); p.z -= sag * 4 * u * (1 - u); pts.append(p)
    for k, o in enumerate(STUBE):
        a, b = pts[k], pts[k + 1]; dv = b - a; o.location = (a + b) * 0.5; o.rotation_euler = dv.to_track_quat('Z', 'Y').to_euler(); o.scale = (1, 1, max(dv.length, 1e-4) / 0.5)
LAPTOP = empty('Laptop', HIDE); rbox('LapB', (2.0, 1.4, 0.12), (0, 0, 0), mat('lapb', '#B8BCC8', 0.3, metal=0.5), LAPTOP, 0.04)
rbox('LapL', (2.0, 0.1, 1.3), (0, 0.72, 0.62), mat('lapb', '#B8BCC8', 0.3, metal=0.5), LAPTOP, 0.04)
noshadow(tex_plane('LapS', 1.8, 1.1, tex_mat('lap_line', 'lap_line.png', 0.3, emit=1.0), (0, 0.66, 0.62), parent=LAPTOP))
KPHONES = [empty('KPh%d' % k, HIDE) for k in range(6)]
for k, g in enumerate(KPHONES):
    rbox('KPhB', (0.5, 0.08, 0.9), (0, 0, 0), mat('phb', '#1E1E24', 0.3), g, 0.05); noshadow(tex_plane('KPhS', 0.44, 0.8, tex_mat('w_phone', 'w_phone.png', 0.3, emit=1.0), (0, -0.045, 0), parent=g))
# ---- UI billboards
UI = {}
for nm, png, h in [('wifi', 'ui_wifi.png', 1.4), ('ring', 'ui_ring.png', 1.6), ('ring2', 'ui_ring.png', 1.6), ('ding0', 'ui_ding.png', 1.0), ('ding1', 'ui_ding.png', 1.0), ('ding2', 'ui_ding.png', 1.0),
                   ('ding3', 'ui_ding.png', 1.0), ('ding4', 'ui_ding.png', 1.0), ('m47', 'ui_m47.png', 1.6), ('whose', 'ui_whose.png', 1.05), ('mystomach', 'ui_mystomach.png', 1.05),
                   ('dmom', 'ui_dlg_mom.png', 1.05), ('dbelly', 'ui_dlg_belly.png', 1.05), ('ddare', 'ui_dlg_dare.png', 1.05), ('dmissed', 'ui_dlg_missed.png', 1.05),
                   ('note0', 'ui_note.png', 0.8), ('note1', 'ui_note.png', 0.8), ('note2', 'ui_note.png', 0.8), ('note3', 'ui_note.png', 0.8),
                   ('photos', 'ui_photos.png', 2.2), ('games', 'ui_games.png', 2.2), ('streak', 'ui_streak.png', 2.2), ('hotspot', 'ui_hotspot.png', 1.8),
                   ('opt1', 'ui_opt1.png', 1.2), ('opt2', 'ui_opt2.png', 1.2), ('or', 'ui_or.png', 0.8)]:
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
