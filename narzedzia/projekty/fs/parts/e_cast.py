# ---------------------------------------------------------------- CAST + PROPS (LEFT AT THE FURNITURE STORE)
MAX6 = kid('Max6', '#D92B2F', '#1E1E24', 0.78, front='max', hair='swoop', hairc='#6B4226')
MAX11 = kid('Max11', '#D92B2F', '#1E1E24', 0.92, front='max', hair='swoop', hairc='#6B4226')
MAX14 = kid('Max14', '#D92B2F', '#1E1E24', 1.02, front='max', hair='swoop', hairc='#6B4226')
MAXV = kid('MaxV', '#D92B2F', '#1E1E24', 1.1, front='staff', hair='swoop', hairc='#6B4226')
MOM = kid('Mom', '#F5C93A', '#3A4A6A', 1.08, front='mom', sleeve=0.6, hair='bun', hairc='#5A3420')
MOMOLD = kid('MomOld', '#F5C93A', '#3A4A6A', 1.08, front='mom', sleeve=0.6, hair='bun', hairc='#B8B8C0', extra=('glasses',))
DAD = kid('Dad', '#2D63C8', '#2B2F3A', 1.15, front='dad', hair='swoop', hairc='#3A2418')
DADB = kid('DadBald', '#2D63C8', '#2B2F3A', 1.15, front='dad', hair=None)
BRO = kid('Bro', '#D92B2F', '#1E1E24', 0.78, front='max', hair='curly', hairc='#6B4226')
BROV = kid('BroV', '#D92B2F', '#1E1E24', 0.78, front='staff', hair='curly', hairc='#6B4226')
SCOLS = [('swoop', '#1C1A1A', ()), ('bun', '#7A3A1A', ()), ('bob', '#F2C45A', ()), ('curly', '#3A2418', ()), ('bob', '#B8B8C0', ('glasses',))]
STAFF = [kid('Staff%d' % i, '#F2F2F2', '#2B2F3A', 1.1, front='staff', sleeve=0.6, hair=h, hairc=hc, extra=ex) for i, (h, hc, ex) in enumerate(SCOLS)]
LADY = STAFF[1]; BOSS = STAFF[4]
CCOLS = [('#4FB862', '#2B2F3A', 'swoop', '#1C1A1A', 'kid2'), ('#9A5AB8', '#3A3A44', 'waves', '#7A3A1A', 'kid1'), ('#F2C12E', '#2F5FA8', 'curly', '#5A3420', 'kid3'),
         ('#3AB0B0', '#2B2F3A', 'bob', '#2A1A10', 'kid1'), ('#E8E8EE', '#3A3A44', 'swoop', '#8A5530', 'kid2'), ('#FF8FC0', '#3A4A6A', 'bun', '#3A2418', 'kid3')]
CUST = [kid('Cust%d' % i, c, p, 1.1, front=f_, sleeve=0.6, hair=h, hairc=hc) for i, (c, p, h, hc, f_) in enumerate(CCOLS)]
BUYD, BUYM, BUYK = CUST[0], CUST[1], kid('BuyKid', '#F08A24', '#1E1E24', 0.75, front='kid1', hair='bob', hairc='#5A3420')
MANQ = [kid('Manq%d' % i, '#C8C8D0', '#A8A8B0', 1.1, hair=None, skin='#E4E4EA') for i in range(2)]
for m_ in MANQ:
    for c_ in m_['neck'].children:
        if c_.name.startswith('Face'): c_.hide_render = True
ALLKIDS = [MAX6, MAX11, MAX14, MAXV, MOM, MOMOLD, DAD, DADB, BRO, BROV, BUYK] + STAFF + CUST + MANQ
ALLDOGS = []
# props
CART = empty('Cart', HIDE); CM_ = mat('cartm', '#C8CCD4', 0.3, metal=0.6)
rbox('CartB', (2.6, 4.0, 0.2), (0, 0, 2.0), CM_, CART, 0.03)
for (sz, p) in [((2.6, 0.12, 1.8), (0, -2.0, 2.9)), ((2.6, 0.12, 1.8), (0, 2.0, 2.9)), ((0.12, 4.0, 1.8), (-1.3, 0, 2.9)), ((0.12, 4.0, 1.8), (1.3, 0, 2.9))]:
    box('CartW', sz, p, mat('cartg', '#B8C0CC', 0.3, metal=0.6), CART)
rbox('CartH', (2.8, 0.3, 0.3), (0, 2.4, 3.9), mat('carth', OR, 0.5), CART, 0.08)
for dx in (-1.1, 1.1):
    for dy in (-1.6, 1.6): obj_from(CYL, 'CartWh', (dx, dy, 0.35), CART, mat('tire', '#16161A', 0.8), (0.35, 0.35, 0.2), (0, math.radians(90), 0))
for dy in (-1.6, 1.6): box('CartLeg', (0.12, 0.12, 1.8), (0, dy, 1.1), CM_, CART)
rbox('CartBox', (2.0, 2.4, 1.2), (0, -0.6, 2.7), mat('cbox', '#C89A5E', 0.85), CART, 0.05)
TAG = noshadow(tex_plane('PriceTag', 1.5, 0.9, tex_mat('p_tag', 'p_tag.png', 0.5, alpha=True), HIDE))
PLATE = empty('Plate', HIDE); obj_from(CYL, 'PlateB', (0, 0, 0), PLATE, WHITE, (0.9, 0.9, 0.08))
MBM = mat('meatball', '#7A3E1E', 0.7)
for k in range(7): obj_from(SPH, 'MBall', (0.45 * math.cos(k * 0.9) * (k > 0), 0.45 * math.sin(k * 0.9) * (k > 0), 0.25), PLATE, MBM, (0.25, 0.25, 0.22))
PILE = empty('MeatPile', HIDE); rr_ = random.Random(4)
for k in range(140):
    a = rr_.uniform(0, 6.28); h_ = rr_.uniform(0, 1) ** 1.6; r_ = (1 - h_) * 4.2 * rr_.uniform(0.3, 1.0)
    obj_from(SPH, 'PBall', (r_ * math.cos(a), r_ * math.sin(a), 0.35 + h_ * 5.0), PILE, MBM, (0.5, 0.5, 0.45))
VEST = rbox('VestP', (1.6, 0.4, 1.9), HIDE, mat('vestp', OR, 0.6), None, 0.1)
POP = empty('Popcorn', HIDE); obj_from(CYL, 'PopB', (0, 0, 0.5), POP, mat('popb', '#D9262E', 0.5), (0.6, 0.6, 1.0))
for k in range(8): obj_from(SPH, 'PopK', (0.3 * math.cos(k), 0.3 * math.sin(k), 1.1 + 0.1 * (k % 3)), POP, mat('popk', '#FFF6D8', 0.8), (0.18, 0.18, 0.16))
SNZ = [obj_from(SPH, 'Snz%d' % k, HIDE, None, mat('snz', '#EAF6FF', 0.3, '#EAF6FF', 0.6), (0.15, 0.15, 0.15)) for k in range(14)]
GLINT = empty('Glint', HIDE)
for rz in (0, 90): noshadow(box('GlintB', (0.12, 0.05, 1.4), (0, 0, 0), mat('glint', '#FFFFFF', 0.3, '#FFFFFF', 15.0), GLINT, (0, math.radians(rz), 0)))
ZZZ = [noshadow(tex_plane('Zz%d' % k, 0.8, 0.8, mat('zzz', '#FFFFFF', 0.4, '#CFE0FF', 2.0), HIDE)) for k in range(3)]
CONF = [rbox('Conf%d' % k, (0.25, 0.25, 0.03), HIDE, mat('conf%d' % (k % 5), ['#FF4A7A', '#FFC93A', '#2F8FE0', '#3EB04A', '#FFFFFF'][k % 5], 0.5), None, 0.01) for k in range(30)]
STARS = [obj_from(SPH, 'Star%d' % k, HIDE, None, mat('starg', '#FFE04A', 0.3, '#FFD23A', 4.0), (0.25, 0.25, 0.25)) for k in range(6)]
QM = noshadow(tex_plane('QMark', 1.2, 1.2, mat('qmk', '#FFFFFF', 0.4, '#FFFFFF', 1.0), HIDE))
BOXC = rbox('CarryBox', (2.0, 1.6, 1.6), HIDE, mat('cbox', '#C89A5E', 0.85), None, 0.05)
PROPS = [BOXC, CART, TAG, PLATE, PILE, VEST, POP, GLINT, QM] + SNZ + ZZZ + CONF + STARS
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
def world_state(s):
    sky('night' if s['name'] in NIGHT else 'day')
