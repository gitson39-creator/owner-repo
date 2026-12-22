# ---------------------------------------------------------------- CAST + PROPS (I GOT LOCKED IN MY SCHOOL FOR 100 DAYS)
BONE = '#F4F0E4'
MAX = kid('Max', '#D92B2F', '#1E1E24', 0.92, front='max', hair='swoop', hairc='#6B4226')
LEO = kid('Leo', '#2D63C8', '#2B2F3A', 0.9, front='kid1', hair='curly', hairc='#2A1A14')
GARY = kid('Gary', '#5A7A9A', '#3A5A7A', 1.25, front='janitor', hair='swoop', hairc='#3A2A1A', extra=('stache',), shoes='#1E1E24')
GARYB = kid('GaryB', '#5A7A9A', '#3A5A7A', 1.25, front='janitor', hair='swoop', hairc='#8A8A90', extra=('stache', 'beard'), shoes='#1E1E24')
STEVE = kid('Steve', '#1E1E24', '#1E1E24', 0.95, front='skeleton', hair='none', skin=BONE, shoes=BONE)
STEVE2 = kid('Steve2', '#D92B2F', '#1E1E24', 0.95, hair='none', skin=BONE, shoes=BONE, extra=('shades',))
PRINC = kid('Princ', '#3A3A44', '#2B2F3A', 1.15, front='dadtie', hair='swoop', hairc='#8A8A90', extra=('glasses',))
DAD = kid('Dad', '#4A78C8', '#2B2F3A', 1.15, front='dad', hair='swoop', hairc='#3A2418')
MOM = kid('Mom', '#F5C93A', '#3A4A6A', 1.08, front='mom', sleeve=0.6, hair='bun', hairc='#5A3420')
KIDS = [kid('K1', '#F28AB8', '#3A4A6A', 0.88, front='girl', hair='waves', hairc='#C89A4A', extra=('bow',)), kid('K2', '#3A3A44', '#1E1E24', 1.0, front='bully', hair='swoop', hairc='#1A1414'),
        kid('K3', '#F2C12E', '#2B2F3A', 0.86, front='kid3', hair='bob', hairc='#6B4226'), kid('K4', '#9A5AB8', '#3A4A6A', 0.9, front='mia', hair='waves', hairc='#1A1414'),
        kid('K5', '#3EB04A', '#2B2F3A', 0.9, hair='curly', hairc='#E8C060')]
ALLKIDS = [MAX, LEO, GARY, GARYB, STEVE, STEVE2, PRINC, DAD, MOM] + KIDS
NIB = dog('Nibbles', '#E8B070', 2.8, ear='#F2A0A0', collar='#E2382E')
NIBS = dog('NibS', '#E8B070', 0.4, ear='#F2A0A0')
DOG = dog('Dog', '#E8A84A', 1.0, collar='#2D63C8')
FATDOG = dog('FatDog', '#E8A84A', 2.4, collar='#2D63C8')
ALLDOGS = [NIB, NIBS, DOG, FATDOG]
WATM = mat('waterj', '#7FC4F2', 0.1, '#BFE6FF', 0.6)
STARS = [obj_from(SPH, 'Star%d' % k, HIDE, None, mat('starg', '#FFE04A', 0.3, '#FFD23A', 4.0), (0.22, 0.22, 0.22)) for k in range(6)]
SWEAT = [obj_from(SPH, 'Sweat%d' % k, HIDE, None, WATM, (0.12, 0.12, 0.18)) for k in range(4)]
SPARK = [obj_from(SPH, 'Spark%d' % k, HIDE, None, mat('sparkc', '#FFE04A', 0.3, '#FFD23A', 5.0), (0.12, 0.12, 0.12)) for k in range(12)]
TEARS = [obj_from(SPH, 'Tear%d' % k, HIDE, None, WATM, (0.1, 0.1, 0.16)) for k in range(6)]
PROPS = ([PHONE, RULER, FLASH, CUP, TROPHYF, MOP, BUCKET, HELMB, KEYS, MKEY, RAG, COFFEE, FOODP, CHESS, TANK, JAW, ARMB, BARS, PBOX, NUGBIG, CHAIN, MIC, FORT]
         + NUGS + JBOX + DROPS + MARBLES + TRAYA + COFSPL + PLATES + CHEEKS + SMOKE + CONF + ZZZ + list(UI.values()) + STARS + SWEAT + SPARK + TEARS)
PROP_HOME = {o.name: (tuple(o.location), tuple(o.rotation_euler), tuple(o.scale)) for o in PROPS}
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
        l, r_, s_ = PROP_HOME[o.name]; o.location = HIDE; o.rotation_euler = r_; o.scale = s_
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
SKIES['night'] = ('#2A3866', '#141E44', '#A8BCFF', 1.4, (50, 0, -30), 0.85)
def world_state(s):
    sky('night' if s['name'] in NIGHT else 'day')
