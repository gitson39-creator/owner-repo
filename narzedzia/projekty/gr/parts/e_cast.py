# ---------------------------------------------------------------- CAST + PROPS (GROUNDED FOR 100 YEARS)
LEO = kid('Leo', '#D92B2F', '#1E1E24', front='max', hair='swoop', hairc='#6B4226')
LEOPJ = kid('LeoPJ', '#8FC0F0', '#8FC0F0', 1.0, front='pj', hair='swoop', hairc='#6B4226')
LEOTUX = kid('LeoTux', '#1E1E24', '#1E1E24', 1.15, front='tux', hair='swoop', hairc='#6B4226')
LEO50 = kid('Leo50', '#8FC0F0', '#8FC0F0', 1.15, front='pj', hair='swoop', hairc='#9A9AA2', extra=('beard',))
LEO110 = kid('Leo110', '#8FC0F0', '#8FC0F0', 1.05, front='pj', hair='bob', hairc='#F2F2F4', extra=('beard', 'glasses'))
MOM = kid('Mom', '#F5C93A', '#3A4A6A', 1.08, front='mom', sleeve=0.6, hair='bun', hairc='#5A3420')
MOMOLD = kid('MomOld', '#9A5AB8', '#3A4A6A', 1.0, front='mom', sleeve=0.6, hair='bun', hairc='#E8E8EE', extra=('glasses',))
GIRL = kid('Girl', '#FF8FC0', '#3A4A6A', 1.1, front='girl', sleeve=0.6, hair='waves', hairc='#8A4A20', extra=('bow',))
BRIDE = kid('Bride', '#FAFAFA', '#FAFAFA', 1.1, front='bride', sleeve=0.6, hair='waves', hairc='#8A4A20', extra=('bow',))
PRIEST = kid('Priest', '#1E1E24', '#1E1E24', 1.12, front='priest', hair='bob', hairc='#B8B8C0', extra=('glasses',))
MAIL = kid('Mailman', '#2D63C8', '#2B2F3A', 1.1, front='mail', hair='bob', hairc='#5A3420', hat='cap')
PRES = kid('Pres', '#1E2A5A', '#1E2A5A', 1.12, front='pres', hair='swoop', hairc='#3A2418')
BABY = kid('Baby', '#BFE4F6', '#BFE4F6', 0.45, front=None, hair='swoop', hairc='#6B4226')
KCOLS = [('#4FB862', '#2B2F3A', 'swoop', '#1C1A1A', 'kid2'), ('#2D63C8', '#3A3A44', 'waves', '#7A3A1A', 'kid1'), ('#F2C12E', '#2F5FA8', 'curly', '#5A3420', 'kid3'),
         ('#E2382E', '#1E1E24', 'bob', '#1C1A1A', 'kid1'), ('#9A5AB8', '#2B2F3A', 'swoop', '#F2C45A', 'kid2'), ('#FF8FC0', '#3A4A6A', 'bun', '#3A2418', 'kid1'),
         ('#3AB0B0', '#2B2F3A', 'curly', '#2A1A10', 'kid3'), ('#F08A24', '#1E1E24', 'swoop', '#8A5530', 'kid2'), ('#6A8AD8', '#2B2F3A', 'bob', '#6B4226', 'kid3'),
         ('#E8E8EE', '#3A3A44', 'swoop', '#2A1A10', 'kid1'), ('#B8402E', '#2B2F3A', 'waves', '#F2C45A', 'kid2'), ('#5FAE4A', '#3A4A6A', 'curly', '#1C1A1A', 'kid3')]
KIDS = [kid('Kid%d' % i, c, p, 0.95, front=f, sleeve=0.45, hair=h, hairc=hc) for i, (c, p, h, hc, f) in enumerate(KCOLS)]
REPS = [kid('Rep%d' % i, c, '#2B2F3A', 1.08, front='press', sleeve=0.6, hair='bob', hairc=hc, hat='cap') for i, (c, hc) in enumerate([('#5A606E', '#3A2418'), ('#8A5A30', '#1C1A1A'), ('#3A4A6A', '#7A3A1A')])]
ALLKIDS = [LEO, LEOPJ, LEOTUX, LEO50, LEO110, MOM, MOMOLD, GIRL, BRIDE, PRIEST, MAIL, PRES, BABY] + KIDS + REPS
DOG = dog('Dog', '#E8A84A', 1.0, collar='#2D63C8')
PUPS = [dog('Pup%d' % k, ['#E8A84A', '#D08A3A', '#F2C27A', '#E8A84A', '#C8803A'][k], [0.55, 0.55, 0.55, 0.36, 0.36][k]) for k in range(5)]
ALLDOGS = [DOG] + PUPS
# props
BRN = mat('cookie', '#B8763A', 0.7); CHIP = mat('chip', '#3A2418', 0.6)
COOKIE = empty('Cookie', HIDE); obj_from(CYL, 'CkBody', (0, 0, 0), COOKIE, BRN, (0.6, 0.6, 0.16))
for k in range(5): obj_from(SPH, 'CkChip', (0.35 * math.cos(k * 1.3), 0.35 * math.sin(k * 1.3), 0.17), COOKIE, CHIP, (0.1, 0.1, 0.06))
JAR = empty('CookieJar', HIDE); obj_from(CYL, 'JarG', (0, 0, 0.9), JAR, mat('jarg', '#BFE4F6', 0.1), (1.0, 1.0, 1.8)); obj_from(CYL, 'JarL', (0, 0, 1.9), JAR, mat('jarl', '#D9262E', 0.4), (1.05, 1.05, 0.25))
LOCKS = []
for k in range(3):
    l_ = empty('Lock%d' % k, HIDE); rbox('LkBody', (0.9, 0.4, 0.8), (0, 0, 0), mat('mgoldb', '#E8B830', 0.3, metal=0.8), l_, 0.08)
    for sx in (-1, 1): box('LkSh', (0.12, 0.12, 0.6), (sx * 0.28, 0, 0.6), mat('chrome', '#E8E8F0', 0.15, metal=1.0), l_)
    box('LkShT', (0.68, 0.12, 0.12), (0, 0, 0.9), mat('chrome', '#E8E8F0', 0.15, metal=1.0), l_); LOCKS.append(l_)
CHAIN = empty('Chain', HIDE)
for k in range(9): rbox('Link', (0.18, 0.5, 0.3), (0, -2.0 + k * 0.5, 0.25 * (k % 2)), mat('chrome', '#E8E8F0', 0.15, metal=1.0), CHAIN, 0.06)
PIZZA = noshadow(tex_plane('Pizza', 2.2, 2.2, tex_mat('p_pizza', 'p_pizza.png', 0.6), HIDE))
LEMSIGN = noshadow(tex_plane('LemSign', 4.6, 1.6, tex_mat('p_lemon', 'p_lemon.png', 0.6, emit=0.15), HIDE))
PITCHER = empty('Pitcher', HIDE); obj_from(CYL, 'PitG', (0, 0, 0.6), PITCHER, mat('lemon', '#FFE04A', 0.2, '#FFE04A', 0.3), (0.5, 0.5, 1.2))
CUPS = [obj_from(CYL, 'Cup%d' % k, HIDE, None, mat('cupc', ['#D9262E', '#2D63C8', '#F2F2F2'][k], 0.4), (0.3, 0.3, 0.55)) for k in range(3)]
STRING = box('String', (1, 0.05, 0.05), HIDE, mat('strg', '#F2F2F2', 0.6))
LADDER = empty('Ladder', HIDE); LW_ = mat('ladw', '#C8A06A', 0.6)
for sx in (-1, 1): rbox('LRail', (0.3, 0.3, 12), (sx * 1.1, 0, 6), LW_, LADDER, 0.05)
for k in range(11): rbox('LRung', (2.2, 0.25, 0.25), (0, 0, 0.8 + k * 1.05), LW_, LADDER, 0.04)
CRAYON = empty('Crayon', HIDE); obj_from(CYL, 'CrB', (0, 0, 0), CRAYON, mat('cray', '#D9262E', 0.5), (0.12, 0.12, 0.8)); obj_from(SPIKE, 'CrT', (0, 0, 0.8), CRAYON, mat('cray', '#D9262E', 0.5), (0.12, 0.12, 0.25))
BALL = obj_from(SPH, 'Ball', HIDE, None, mat('ballr', '#E2382E', 0.35), (0.45, 0.45, 0.45))
PACKS = [rbox('Pack%d' % k, (1.4, 0.7, 1.7), HIDE, mat('pack%d' % k, ['#D9262E', '#2D63C8', '#F2C12E', '#4FB862'][k], 0.6), None, 0.2) for k in range(4)]
HEARTS = [obj_from(SPH, 'Heart%d' % k, HIDE, None, mat('heartm', '#FF3A6A', 0.3, '#FF3A6A', 1.2), (0.35, 0.2, 0.32)) for k in range(8)]
RING = obj_from(CYL, 'Ring', HIDE, None, mat('mgoldb', '#E8B830', 0.3, metal=0.8), (0.35, 0.35, 0.1))
BOOKP = rbox('PBook', (1.0, 0.3, 1.3), HIDE, mat('pbook', '#1E1E24', 0.5), None, 0.05)
VEIL = rbox('Veil', (1.6, 0.2, 1.4), HIDE, mat('veil', '#FFFFFF', 0.5, '#FFFFFF', 0.4), None, 0.2)
CRIB = empty('Crib', HIDE); rbox('CribB', (3.4, 2.2, 0.3), (0, 0, 1.6), mat('cribw', '#F7C6D8', 0.6), CRIB, 0.05)
for dx in (-1.6, 1.6):
    for dy in (-1.0, 1.0): box('CribL', (0.2, 0.2, 2.8), (dx, dy, 1.4), mat('cribw', '#F7C6D8', 0.6), CRIB)
for k in range(9): box('CribBar', (0.1, 0.1, 1.2), (-1.6 + k * 0.4, -1.0, 2.4), mat('cribw', '#F7C6D8', 0.6), CRIB)
LETTER = noshadow(tex_plane('LetterF', 1.8, 2.4, tex_mat('p_free', 'p_free.png', 0.6, emit=0.1), HIDE))
STAMP = noshadow(tex_plane('Stamp', 3.0, 0.75, tex_mat('p_return', 'p_return.png', 0.6, emit=0.2), HIDE))
CAKE = empty('Cake90', HIDE); CW = mat('icing', '#FAF4F0', 0.5)
for k, (r_, h_, z_) in enumerate([(3.2, 1.6, 0.8), (2.4, 1.4, 2.3), (1.6, 1.2, 3.6)]): obj_from(CYL, 'CakeT', (0, 0, z_), CAKE, CW if k != 1 else mat('icingp', '#F7B8CC', 0.5), (r_, r_, h_))
FLAMES = []
for k in range(36):
    ring_ = k % 3; r_ = [2.9, 2.1, 1.3][ring_]; a = k * 2.399; z0 = [1.6, 3.0, 4.2][ring_]
    box('Candle', (0.12, 0.12, 0.7), (r_ * math.cos(a), r_ * math.sin(a), z0 + 0.35), mat('candle', '#5FC8E8', 0.5), CAKE)
    FLAMES.append(obj_from(SPH, 'Flame', (r_ * math.cos(a), r_ * math.sin(a), z0 + 0.85), CAKE, mat('flame', '#FFD23A', 0.3, '#FFB020', 6.0), (0.1, 0.1, 0.17)))
SMOKE = [obj_from(SPH, 'Smoke%d' % k, HIDE, None, mat('smoke', '#B8B8C0', 0.9), (1, 1, 1)) for k in range(10)]
CAMS = []
for k in range(3):
    c_ = empty('Cam%d' % k, HIDE); rbox('CamB', (1.0, 1.4, 0.9), (0, 0, 0), mat('camb', '#2A2A30', 0.4), c_, 0.1)
    obj_from(CYL, 'CamL', (0, -0.8, 0), c_, mat('camb', '#2A2A30', 0.4), (0.35, 0.35, 0.5), (math.radians(90), 0, 0))
    CAMS.append(c_)
FLASHES = [obj_from(SPH, 'Flash%d' % k, HIDE, None, mat('flashm', '#FFFFFF', 0.3, '#FFFFFF', 12.0), (0.5, 0.5, 0.5)) for k in range(3)]
CANE = empty('Cane', HIDE); rbox('CaneS', (0.18, 0.18, 3.0), (0, 0, -1.5), mat('canew', '#6A4A2E', 0.5), CANE, 0.04); rbox('CaneH', (0.18, 0.7, 0.18), (0, -0.3, 0), mat('canew', '#6A4A2E', 0.5), CANE, 0.04)
SUNB = obj_from(SPH, 'SunBall', HIDE, None, mat('sunb', '#FFF2B0', 0.3, '#FFE680', 25.0), (5, 5, 5))
CONF = [rbox('Conf%d' % k, (0.25, 0.25, 0.03), HIDE, mat('conf%d' % (k % 5), ['#FF4A7A', '#FFC93A', '#2F8FE0', '#3EB04A', '#FFFFFF'][k % 5], 0.5), None, 0.01) for k in range(30)]
MESS = []
for k in range(14):
    rr = random.Random(k + 7); c = ['#D9262E', '#2D63C8', '#F2C12E', '#4FB862', '#9A5AB8', '#F2F2F2'][k % 6]
    MESS.append(rbox('Mess%d' % k, (rr.uniform(0.8, 2.0), rr.uniform(0.8, 2.0), rr.uniform(0.15, 0.6)), HIDE, mat('mess' + c, c, 0.7), None, 0.1, rot=(0, 0, rr.uniform(0, 3))))
PODIUM = empty('Podium', HIDE); rbox('PodBody', (3.6, 2.2, 3.6), (0, 0, 1.8), mat('podw', '#A86A3A', 0.5), PODIUM, 0.08); rbox('PodTop', (4.0, 2.6, 0.3), (0, 0, 3.7), mat('podw', '#A86A3A', 0.5), PODIUM, 0.05)
noshadow(tex_plane('PodPoster', 2.8, 1.9, tex_mat('p_pres', 'p_pres.png', 0.6), (0, -1.13, 2.0), parent=PODIUM))
PROPS = [COOKIE, JAR, CHAIN, PIZZA, LEMSIGN, PITCHER, STRING, LADDER, CRAYON, BALL, RING, BOOKP, VEIL, CRIB, LETTER, STAMP, CAKE, CANE, SUNB, PODIUM, ROOF_A, SCRIB] + LOCKS + CUPS + PACKS + HEARTS + SMOKE + CAMS + FLASHES + CONF + MESS
PROP_HOME = {o.name: (tuple(o.location), tuple(o.rotation_euler), tuple(o.scale)) for o in PROPS}
PROP_HOME['RoofA'] = (tuple(ROOF_A.location), tuple(ROOF_A.rotation_euler), tuple(ROOF_A.scale))
PROP_HOME['Scribble'] = (tuple(SCRIB.location), tuple(SCRIB.rotation_euler), tuple(SCRIB.scale))

# ---------------------------------------------------------------- shot helpers
FACE_NOW = {}
def sf(k, name): FACE_NOW[k['name']] = name; set_face(k, name)
def headw(k):
    bpy.context.view_layer.update(); return k['neck'].matrix_world @ Vector((0, 0, HZ))
def handw(k, side='R'):
    bpy.context.view_layer.update(); return k['sh'][side].matrix_world @ Vector((0, 0, -1.3))
def fvec(h): return Vector((math.sin(h), -math.cos(h), 0))
def rvec(h): return Vector((math.cos(h), math.sin(h), 0))
def hto(a, b): a = Vector(a); b = Vector(b); return math.atan2(b[0] - a[0], -(b[1] - a[1]))
def in_hand(o, k, side='R', local=(0, -0.9, -1.75), rot=(math.radians(-90), 0, 0), s_mul=1.0):
    bpy.context.view_layer.update(); m = k['sh'][side].matrix_world @ Matrix.Translation(Vector(local)) @ Euler(rot).to_matrix().to_4x4()
    o.matrix_world = m @ Matrix.Diagonal((s_mul, s_mul, s_mul, 1.0))
def attach(o, parent, local=(0, 0, 0), rot=(0, 0, 0), s_mul=1.0):
    bpy.context.view_layer.update(); m = parent.matrix_world @ Matrix.Translation(Vector(local)) @ Euler(rot).to_matrix().to_4x4()
    o.matrix_world = m @ Matrix.Diagonal((s_mul, s_mul, s_mul, 1.0))
def park_all():
    for k in ALLKIDS:
        k['root'].location = HIDE; k['root'].rotation_euler = (0, 0, 0); k['root'].scale = (k['s'],) * 3
        k['hip'].location = (0, 0, 2); k['hip'].rotation_euler = (0, 0, 0); k['neck'].rotation_euler = (0, 0, 0)
    for dg in ALLDOGS:
        dg['root'].location = HIDE; dg['root'].scale = (dg['s'],) * 3
    for o in PROPS:
        l, r_, s_ = PROP_HOME[o.name]; o.location = Vector(l) if o.name == 'RoofA' else HIDE; o.rotation_euler = r_; o.scale = s_
    FILLK[0] = 1.0
def stand(k, p, h=0.0, face=None, **kw):
    pose(k, Vector(p), heading=h, armL=kw.pop('armL', -3), armR=kw.pop('armR', -3), **kw)
    if face: sf(k, face)
def sit(k, p, h=0.0, face=None, **kw):
    pose(k, Vector(p) + Vector((0, 0, -0.2 * k['s'])), heading=h, legL=-90, legR=-90, armL=kw.pop('armL', -40), armR=kw.pop('armR', -40), **kw)
    k['hip'].location = (0, 0, 2.0)
    if face: sf(k, face)
def lie(k, p, h=0.0, face=None, **kw):
    pose(k, Vector(p), heading=h, lean=-90, armL=kw.pop('armL', -10), armR=kw.pop('armR', -10), **kw)
    k['hip'].location = (0, 0, 0)
    if face: sf(k, face)
def walk(k, p0, p1, speed, t, face=None, ph=0.0, **kw):
    p0, p1 = Vector(p0), Vector(p1); L = (p1 - p0).length; u = min(1.0, speed * t / max(L, 1e-6)); p = p0.lerp(p1, u)
    c = math.sin(2 * math.pi * 2.2 * t + ph) * (1 if u < 1 else 0)
    pose(k, p, heading=hto(p0, p1), legL=40 * c, legR=-40 * c, armL=kw.pop('armL', -40 * c), armR=kw.pop('armR', 40 * c), **kw)
    if face: sf(k, face)
    return p
def lk(p0, p1, t0, t1, fov, t, d, roll=0.0):
    u = clamp(t / max(d, 1e-3)); look(vlerp(p0, p1, u), vlerp(t0, t1, u), fov, roll)
def cam_on(k, dist, fov=42, yaw=0.0, dz=0.0, tdz=0.0, side=0.0, t=0.0, d=1.0, amt=0.0):
    hd = headw(k); s = k['root'].scale[0]; h = k['root'].rotation_euler.z + math.radians(yaw); f = fvec(h); rt = rvec(h)
    dd = dist * s * (1 - min(0.5, amt * t))
    look(hd + f * dd + Vector((0, 0, dz * s)) + rt * side * s, hd + Vector((0, 0, tdz * s)) + rt * side * s * 0.5, fov)
def cam_dog(dg, dist, fov=40, yaw=0.0, dz=0.0, tdz=0.0, t=0.0, amt=0.0):
    hd = dhead(dg); h = dg['root'].rotation_euler.z + math.radians(yaw); dd = dist * dg['s'] * (1 - min(0.5, amt * t))
    look(hd + fvec(h) * dd + Vector((0, 0, dz)), hd + Vector((0, 0, tdz)), fov)
SH = []
def shot(i, fn, name, ui=False): SH.append({'i': i, 'fn': fn, 'name': name, 'ui': ui})
CUES = json.load(open(os.path.join(ROOT, 'work/cues.json')))
def T0(i): return 0.0 if i == 0 else max(0.0, WD[CUES[i]]['t0'] - 0.04)
def at(word_idx_in_shot, i): return WD[CUES[i] + word_idx_in_shot]['t0'] - T0(i)
NIGHT = set()
def world_state(s):
    sky('night' if s['name'] in NIGHT else 'day')
