
# ---------------------------------------------------------------- CAST + PROPS
MAX = kid('Max', '#D92B2F', '#1E1E24', front='max', hair='swoop', hairc='#6B4226')
MAX2 = kid('MaxMirror', '#D92B2F', '#1E1E24', front='max', hair='swoop', hairc='#6B4226')
OLD = kid('OldMax', '#D92B2F', '#1E1E24', front='max', hair='swoop', hairc='#D8D8DC', extra=('beard',))
NOAH = kid('Noah', '#F08A24', '#2F5FA8', front='noah', sleeve=0.45, hair='curly', hairc='#1C1A1A', extra=('phones',))
LILY = kid('Lily', '#FF8FC0', '#FFFFFF', front='lily', sleeve=0.45, hair='waves', hairc='#F2C45A', extra=('bow',))
LILYW = kid('LilyWinter', '#5AB0E8', '#3A4A6A', front='lily', hair='waves', hairc='#F2C45A', extra=('bow',))
MOM = kid('Mom', '#F5C93A', '#3A4A6A', 1.08, front='mom', sleeve=0.6, hair='bun', hairc='#5A3420')
TEA = kid('Teacher', '#7A3FB0', '#3A3A44', 1.08, front='teacher', hair='bob', hairc='#B8B8C0', extra=('glasses',))
TEAB = kid('TeacherBeach', '#F2C12E', '#2D63C8', 1.08, front='kid1', sleeve=0.45, hair='bob', hairc='#B8B8C0', extra=('glasses',))
ICEMAN = kid('IceMan', '#F6F6F6', '#E8E8EE', 1.08, front='iceman', hair='none', hat='cap')
SANTA = kid('Santa', '#D52A2E', '#D52A2E', 1.15, front='santa', hair='swoop', hairc='#F4F4F4', hat='nightcap', extra=('beard',))
BRO = kid('LilyBro', '#2D63C8', '#1E1E24', 0.8, front='kid1', hair='swoop', hairc='#F2C45A')
ALIENS = [kid('Alien%d' % i, '#B8C0CC', '#8A92A0', 1.0, front='alien', hair='none', skin='#7ED860', extra=('antenna',)) for i in range(3)]
KCOLS = [('#4FB862', '#2B2F3A', 'swoop', '#1C1A1A', 'kid2'), ('#2D63C8', '#3A3A44', 'waves', '#7A3A1A', 'kid1'), ('#F2C12E', '#2F5FA8', 'curly', '#5A3420', 'kid3'),
         ('#E2382E', '#1E1E24', 'bob', '#1C1A1A', 'kid1'), ('#9A5AB8', '#2B2F3A', 'swoop', '#F2C45A', 'kid2'), ('#FF8FC0', '#3A4A6A', 'bun', '#3A2418', 'kid1'),
         ('#3AB0B0', '#2B2F3A', 'curly', '#2A1A10', 'kid3'), ('#F08A24', '#1E1E24', 'swoop', '#8A5530', 'kid2')]
KIDS = [kid('Kid%d' % i, c, p, 0.95, front=f, sleeve=0.45, hair=h, hairc=hc) for i, (c, p, h, hc, f) in enumerate(KCOLS)]
ALLKIDS = [MAX, MAX2, OLD, NOAH, LILY, LILYW, MOM, TEA, TEAB, ICEMAN, SANTA, BRO] + ALIENS + KIDS
# grad gown overlay + cap on Max (hidden unless graduating)
GOWN = [rbox('Gown', (2.1, 1.1, 2.3), (0, 0, 0.9), mat('gown', '#1C1C22', 0.5), MAX['hip'], 0.05),
        tex_plane('GownF', 2.1, 2.3, tex_mat('front_gown', 'shirt_gown.png', 0.5, alpha=True), (0, -0.56, 0.9), parent=MAX['hip'])]
for s_ in ('L', 'R'): GOWN.append(rbox('GownSl', (1.1, 1.1, 1.6), (0, 0, -0.4), mat('gown', '#1C1C22', 0.5), MAX['sh'][s_], 0.05))
GCAP = empty('GradCap', (0, 0, HZ + 0.52), MAX['neck']); bk = mat('gradblk', '#1C1C22', 0.5)
obj_from(HEAD, 'GCrown', (0, 0.02, 0.0), GCAP, bk, (1.1, 1.1, 0.32)); rbox('GBoard', (1.8, 1.8, 0.08), (0, 0, 0.24), bk, GCAP, 0.02, rot=(0, 0, math.radians(6)))
rbox('Tassel', (0.06, 0.06, 0.6), (0.75, -0.55, 0.0), mat('gold', '#F2C12E', 0.35), GCAP, 0.02)
GOWN.append(GCAP)
def set_gown(on):
    for o in GOWN: seth(o, not on)
    for c in GCAP.children: seth(c, not on)
set_gown(False)
# winter jacket hood for LilyW is the colour; ice cream cone prop
CONE = empty('IceCone', HIDE); obj_from(SPIKE, 'ConeB', (0, 0, 0), CONE, mat('cone', '#E0A050', 0.6), (0.5, 0.5, -1.0)); obj_from(SPH, 'Scoop', (0, 0, 0.25), CONE, mat('scoop', '#FF8FC0', 0.5), (0.4, 0.4, 0.38))
obj_from(SPH, 'Scoop2', (0, 0, 0.7), CONE, mat('scoop2', '#8A5A30', 0.5), (0.36, 0.36, 0.34))
# ---- THE REMOTE (gold, big red SKIP button, little screen, LED, hourglass back). Local: long axis Z, front -Y
REM = empty('Remote', HIDE)
GOLD = mat('remgold', '#E8B830', 0.25, metal=0.85)
rbox('RBody', (0.9, 0.36, 2.2), (0, 0, 0), GOLD, REM, 0.12)
BTN = empty('RBtn', (0, -0.18, 0.15), REM)
obj_from(CYL, 'RBtnC', (0, 0, 0), BTN, mat('rbtnred', '#E2382E', 0.35), (0.34, 0.34, 0.14), (math.radians(90), 0, 0))
noshadow(obj_from(plane_me('RBtnTop', 0.5, 0.5), 'RBtnTop', (0, -0.072, 0), BTN, tex_mat('rbtnlbl', 'r_btn.png', 0.35, emit=0.2)))
SCR_M = tex_mat('remscr', 'r_scr0.png', 0.3, emit=1.2)
noshadow(tex_plane('RScr', 0.62, 0.31, SCR_M, (0, -0.185, 0.72), parent=REM))
LED_M = mat('remled', '#FF2A2A', 0.3, '#FF2A2A', 0.0, grain=0); LED = obj_from(SPH, 'RLed', (0.3, -0.17, 0.98), REM, LED_M, (0.06, 0.06, 0.06))
noshadow(tex_plane('RBack', 0.84, 2.1, tex_mat('remback', 'r_back.png', 0.4), (0, 0.185, 0), rot=(0, 0, math.pi), parent=REM))
def led(on): setv(emission_of(LED_M), 12.0 if on else 0.0)
def scr(png): tex_swap(SCR_M, png)
THUMB = empty('Thumb', HIDE); rbox('ThumbB', (0.4, 0.4, 1.2), (0, 0, 0.6), mat('skin' + SKIN, SKIN, 0.5), THUMB, 0.12)
PHONE = empty('Phone', HIDE); rbox('PhB', (0.9, 0.12, 1.7), (0, 0, 0), mat('phblk', '#1E1E24', 0.3), PHONE, 0.08)
noshadow(tex_plane('PhScr', 0.8, 1.56, tex_mat('phscr', 'w_phone.png', 0.3, emit=0.8), (0, -0.07, 0), parent=PHONE))
DIPLOMA = noshadow(tex_plane('Diploma', 3.0, 2.25, tex_mat('diploma', 'p_diploma.png', 0.7), HIDE))
HWPAPER = noshadow(tex_plane('HWPaper', 1.6, 2.0, tex_mat('hw', 's_homework.png', 0.7), HIDE))
CONTROLLER = empty('Pad', HIDE); rbox('PadB', (1.4, 0.7, 0.5), (0, 0, 0), mat('pad', '#2B2B33', 0.4), CONTROLLER, 0.15)
# UFO
UFO = empty('UFO', HIDE); obj_from(SPH, 'UDisc', (0, 0, 0), UFO, mat('ufo', '#C8CCD8', 0.2, metal=0.7), (6, 6, 1.1)); obj_from(SPH, 'UDome', (0, 0, 0.9), UFO, mat('udome', '#8FE3FF', 0.1, '#8FE3FF', 0.6), (2.6, 2.6, 2.0))
for k in range(8): a = k * math.pi / 4; obj_from(SPH, 'ULight', (5.2 * math.cos(a), 5.2 * math.sin(a), -0.3), UFO, mat('ulight', '#F7EB6B', 0.3, '#F7EB6B', 6.0), (0.35, 0.35, 0.35))
obj_from(CYL, 'UBeam', (0, 0, -6), UFO, mat('ubeam', '#BFFFD8', 0.5, '#BFFFD8', 1.2), (2.4, 2.4, 11))
try:
    bmm = MATS['ubeam']; bmm.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = 0.22; bmm.surface_render_method = 'BLENDED'
except Exception as e: print('BEAMERR', e)
# broccoli trucks (collection instances)
TRK_COL = bpy.data.collections.new('TruckCol')
_before = set(bpy.data.objects)
TRK = empty('TruckProto', (0, 0, 0))
rbox('TCab', (3.6, 4.4, 4.2), (5.4, 0, 2.8), mat('tcab', '#2E8A4A', 0.4), TRK, 0.15); rbox('TCabW', (0.3, 3.8, 1.6), (7.25, 0, 3.6), mat('cglass', '#2A3A4C', 0.1), TRK, 0.04)
rbox('TBed', (9, 4.6, 1.0), (-1.2, 0, 1.6), mat('tbed', '#5A606E', 0.4), TRK, 0.06)
for s in (-1, 1): rbox('TSide', (9, 0.3, 1.8), (-1.2, s * 2.2, 2.9), mat('tbed', '#5A606E', 0.4), TRK, 0.04)
rr = random.Random(8)
for k in range(22): broccoli('TB', (-5.2 + (k % 6) * 1.6 + rr.uniform(-0.2, 0.2), -1.5 + (k // 6) * 1.0, 2.0 + rr.uniform(0, 0.6)), rr.uniform(0.9, 1.25), TRK)
for wx in (-4, 0, 5):
    for wy in (-2.2, 2.2): obj_from(CYL, 'Wheel', (wx, wy, 0.9), TRK, mat('tire', '#16161A', 0.8), (0.9, 0.9, 0.45), (math.radians(90), 0, 0))
for o in set(bpy.data.objects) - _before:
    for c in list(o.users_collection): c.objects.unlink(o)
    TRK_COL.objects.link(o)
TRUCKS = []
for k in range(20):
    e = bpy.data.objects.new('TruckInst%d' % k, None); e.instance_type = 'COLLECTION'; e.instance_collection = TRK_COL; COL.objects.link(e); e.location = HIDE; TRUCKS.append(e)
BIGTRUCK = bpy.data.objects.new('TruckBig', None); BIGTRUCK.instance_type = 'COLLECTION'; BIGTRUCK.instance_collection = TRK_COL; COL.objects.link(BIGTRUCK); BIGTRUCK.location = HIDE
PROPS = [REM, THUMB, PHONE, DIPLOMA, HWPAPER, CONTROLLER, UFO, CONE, PLATE, BMOUNT, NAMEPLATE, RETSIGN, STAMP_B, PAPER, BIGTRUCK, SKIPFX] + TRUCKS + TESTS + TESTS_SK + SIGNS + FCARS + SNOWF
PROP_HOME = {o.name: (tuple(o.location), tuple(o.rotation_euler), tuple(o.scale)) for o in PROPS}

# ---------------------------------------------------------------- shot helpers
FACE_NOW = {}
def sf(k, name): FACE_NOW[k['name']] = name; set_face(k, name)
def headw(k):
    bpy.context.view_layer.update(); return k['neck'].matrix_world @ Vector((0, 0, HZ))
def chestw(k):
    bpy.context.view_layer.update(); return k['hip'].matrix_world @ Vector((0, -0.5, 1.2))
def handw(k, side='R'):
    bpy.context.view_layer.update(); return k['sh'][side].matrix_world @ Vector((0, 0, -1.3))
def fvec(h): return Vector((math.sin(h), -math.cos(h), 0))
def rvec(h): return Vector((math.cos(h), math.sin(h), 0))
def hto(a, b): d = Vector(b) - Vector(a); return math.atan2(d.x, -d.y)
def in_hand(o, k, side='R', local=(0, -0.9, -1.75), rot=(math.radians(-90), 0, 0), s_mul=1.0):
    bpy.context.view_layer.update(); m = k['sh'][side].matrix_world @ Matrix.Translation(Vector(local)) @ Euler(rot).to_matrix().to_4x4()
    o.matrix_world = m @ Matrix.Diagonal((s_mul, s_mul, s_mul, 1.0))
def park_all():
    for k in ALLKIDS:
        k['root'].location = HIDE; k['root'].rotation_euler = (0, 0, 0); k['root'].scale = (k['s'],) * 3
        k['hip'].location = (0, 0, 2); k['hip'].rotation_euler = (0, 0, 0); k['neck'].rotation_euler = (0, 0, 0)
    for o in PROPS:
        l, r_, s_ = PROP_HOME[o.name]; o.location = HIDE; o.rotation_euler = r_; o.scale = s_
    for o in MESS: seth(o, False)
    set_gown(False); led(False); scr('r_scr0.png'); tex_swap(TV_M, 'tv_level.png'); tex_swap(BOARD_M, 's_math.png'); tex_swap(MAP_M, 'p_usmap.png'); tex_swap(REC_M, 's_recital.png'); tex_swap(MATS['kcal'], 'p_cal.png')
    BANNER.rotation_euler = (0, 0, 0); FILLK[0] = 1.0; TVGLOW.data.energy = 0.0
def stand(k, p, h=0.0, face=None, **kw):
    pose(k, Vector(p), heading=h, armL=kw.pop('armL', -3), armR=kw.pop('armR', -3), **kw)
    if face: sf(k, face)
def sit(k, p, h=0.0, face=None, **kw):
    pose(k, Vector(p) + Vector((0, 0, -0.2 * k['s'])), heading=h, legL=-90, legR=-90, armL=kw.pop('armL', -40), armR=kw.pop('armR', -40), **kw)
    k['hip'].location = (0, 0, 2.0)
    if face: sf(k, face)
def walk(k, p0, p1, speed, t, face=None, ph=0.0):
    p0, p1 = Vector(p0), Vector(p1); L = (p1 - p0).length; u = min(1.0, speed * t / max(L, 1e-6)); p = p0.lerp(p1, u)
    c = math.sin(2 * math.pi * 2.2 * t + ph) * (1 if u < 1 else 0)
    pose(k, p, heading=hto(p0, p1), legL=40 * c, legR=-40 * c, armL=-40 * c, armR=40 * c)
    if face: sf(k, face)
    return p
def lk(p0, p1, t0, t1, fov, t, d, roll=0.0):
    """linear camera move (RAINBOW pushes are linear)"""
    u = clamp(t / max(d, 1e-3)); look(vlerp(p0, p1, u), vlerp(t0, t1, u), fov, roll)
def push(pos, tgt, fov, t, d, amt=0.08):
    """slow linear push-in: about amt of the distance per second (analysis: ~8%/s)"""
    pos = Vector(pos); tgt = Vector(tgt); u = min(0.6, amt * t); look(pos.lerp(tgt, u * 0.5), tgt, fov)
def cam_on(k, dist, fov=42, yaw=0.0, dz=0.0, tdz=0.0, side=0.0, t=0.0, d=1.0, amt=0.0):
    hd = headw(k); s = k['root'].scale[0]; h = k['root'].rotation_euler.z + math.radians(yaw); f = fvec(h); rt = rvec(h)
    dd = dist * s * (1 - min(0.5, amt * t))
    look(hd + f * dd + Vector((0, 0, dz * s)) + rt * side * s, hd + Vector((0, 0, tdz * s)) + rt * side * s * 0.5, fov)
def press(k, t, t0, side='R'):
    """arm raises the remote then a small press dip at t0"""
    dip = 6 * math.exp(-((t - t0) / 0.06) ** 2) if t >= t0 - 0.2 else 0.0
    return -80 - dip
SH = []
def shot(i, fn, name, ui=False): SH.append({'i': i, 'fn': fn, 'name': name, 'ui': ui})
CUES = json.load(open(os.path.join(ROOT, 'work/cues.json')))
def T0(i): return 0.0 if i == 0 else max(0.0, WD[CUES[i]]['t0'] - 0.04)
def at(word_idx_in_shot, i): return WD[CUES[i] + word_idx_in_shot]['t0'] - T0(i)
NIGHT = set(); SPACE = set(); SNOW = set(); FUT = set()
def world_state(s):
    nm = s['name']; sky('night' if nm in NIGHT else 'space' if nm in SPACE else 'snow' if nm in SNOW else 'future' if nm in FUT else 'day')
