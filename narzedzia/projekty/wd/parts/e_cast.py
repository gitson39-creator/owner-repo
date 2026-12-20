# ---------------------------------------------------------------- CAST + PROPS (I WOKE UP AS MY DAD)
MAX = kid('Max', '#D92B2F', '#1E1E24', 0.92, front='max', hair='swoop', hairc='#6B4226')
MAXR = kid('MaxR', '#D92B2F', '#1E1E24', 0.92, front='max', hair='swoop', hairc='#6B4226')     # mirror reflection
DAD = kid('Dad', '#EEF0F6', '#2B2F3A', 1.15, front='dadtie', hair='swoop', hairc='#3A2418')
_dsk = mat('skin' + SKIN, SKIN, 0.5); _dst = mat('dstache', '#3A2418', 0.6)
obj_from(SPH, 'BaldSpot', (0, 0.16, HZ + 0.97), DAD['neck'], _dsk, (0.42, 0.42, 0.1))
for sx in (-1, 1): rbox('DStache', (0.42, 0.14, 0.16), (sx * 0.2, -0.67, HZ - 0.1), _dst, DAD['neck'], 0.06, rot=(0, math.radians(sx * -16), 0))
BELLY = obj_from(SPH, 'Belly', (0, -0.45, 0.75), DAD['hip'], mat('shirt#EEF0F6', '#EEF0F6', 0.55), (0.95, 0.55, 0.85))
rbox('BellyTie', (0.3, 0.12, 1.1), (0, -0.98, 0.95), mat('tiered', '#D9262E', 0.5), DAD['hip'], 0.04, rot=(math.radians(-12), 0, 0))
MOM = kid('Mom', '#F5C93A', '#3A4A6A', 1.08, front='mom', sleeve=0.6, hair='bun', hairc='#5A3420')
SIS = kid('Sis', '#FF8FC0', '#F2F2F2', 0.62, front='sis', hair='waves', hairc='#6B4226', extra=('bow',))
WCOLS = [('#EEF0F6', 'office', 'swoop', '#1C1A1A', ()), ('#DCE8F6', 'office2', 'bob', '#F2C45A', ()), ('#EEF0F6', 'office2', 'curly', '#3A2418', ()),
         ('#F6E8EE', 'office', 'bun', '#7A3A1A', ()), ('#DCE8F6', 'office', 'swoop', '#B8B8C0', ('glasses',))]
WORK = [kid('Work%d' % i, c, '#2B2F3A', 1.1, front=f_, hair=h, hairc=hc, extra=ex) for i, (c, f_, h, hc, ex) in enumerate(WCOLS)]
TEACH = kid('Teacher', '#3AB0B0', '#3A3A44', 1.1, front='teacher', hair='bob', hairc='#B8B8C0', extra=('glasses',))
CCOLS = [('#4FB862', '#2B2F3A', 'swoop', '#1C1A1A', 'kid2'), ('#9A5AB8', '#3A3A44', 'waves', '#7A3A1A', 'kid1'), ('#F2C12E', '#2F5FA8', 'curly', '#5A3420', 'kid3'),
         ('#3AB0B0', '#2B2F3A', 'bob', '#2A1A10', 'kid1'), ('#E8E8EE', '#3A3A44', 'swoop', '#8A5530', 'kid2'), ('#FF8FC0', '#3A4A6A', 'bun', '#3A2418', 'kid3')]
KIDS = [kid('Kid%d' % i, c, p, 0.9, front=f_, hair=h, hairc=hc) for i, (c, p, h, hc, f_) in enumerate(CCOLS)]
BULLY = kid('Bully', '#26262C', '#3A4A6A', 1.08, front='bully', hair='swoop', hairc='#141414')
LUNCH = kid('Lunch', '#8FC8E8', '#3A3A44', 1.1, front='lunch', sleeve=0.6, hair='bun', hairc='#B8B8C0')
ALLKIDS = [MAX, MAXR, DAD, MOM, SIS, TEACH, BULLY, LUNCH] + WORK + KIDS
ALLDOGS = []
# props
def pgrp(name): return empty(name, HIDE)
CARD = noshadow(tex_plane('Card', 0.9, 0.56, tex_mat('p_card', 'p_card.png', 0.35), HIDE))
MONEY = noshadow(tex_plane('Money', 1.1, 0.55, tex_mat('p_dollar', 'p_dollar.png', 0.6), HIDE))
PHONE = pgrp('Phone'); rbox('PhB', (0.55, 0.1, 1.0), (0, 0, 0), mat('phb', '#1E1E24', 0.3), PHONE, 0.06)
noshadow(tex_plane('PhS', 0.47, 0.9, tex_mat('w_phone', 'w_phone.png', 0.3, emit=0.8), (0, -0.06, 0), parent=PHONE))
BRIEF = pgrp('Brief'); rbox('BrB', (1.8, 0.55, 1.3), (0, 0, -0.75), mat('brief', '#6A3E22', 0.45), BRIEF, 0.1); rbox('BrH', (0.7, 0.18, 0.35), (0, 0, 0.0), mat('brief', '#6A3E22', 0.45), BRIEF, 0.06)
BPACK = pgrp('Backpack'); rbox('BpB', (1.7, 0.9, 2.0), (0, 0, 0), mat('bpack', '#2D63C8', 0.6), BPACK, 0.25); rbox('BpP', (1.2, 0.3, 0.9), (0, -0.55, -0.4), mat('bpack2', '#F2C12E', 0.6), BPACK, 0.15)
PIZZA = pgrp('Pizza'); _cb = mat('cardb', '#C89A5E', 0.85)
for k in range(5): rbox('PzBox', (2.6, 2.6, 0.32), (0.05 * (k % 2), 0.04 * (k % 3), 0.16 + 0.34 * k), _cb, PIZZA, 0.03)
floor_plane('PzTop', 2.3, 2.3, tex_mat('p_pizza', 'p_pizza.png', 0.6), (0.0, 0.0, 1.88), parent=PIZZA)
rbox('PzLid', (2.6, 0.1, 2.6), (0, 1.35, 3.1), _cb, PIZZA, 0.03)
DISHES = pgrp('Dishes'); rr_ = random.Random(3)
for k in range(16): obj_from(CYL, 'Dish', (rr_.uniform(-0.12, 0.12) + 0.02 * k, rr_.uniform(-0.1, 0.1), 0.06 + 0.17 * k), DISHES, WHITE, (0.75, 0.75, 0.07))
for k in range(8): obj_from(CYL, 'Dish2', (2.2 + rr_.uniform(-0.1, 0.1), 0.2, 0.06 + 0.17 * k), DISHES, mat('dishb', '#BFE0F2', 0.3), (0.65, 0.65, 0.07))
BILLS = pgrp('Bills'); _bm = tex_mat('p_bill', 'p_bill.png', 0.6)
for k in range(9): floor_plane('Bill', 1.5, 2.0, _bm, (rr_.uniform(-3.2, 3.2), rr_.uniform(-1.3, 1.3), 0.02 + 0.01 * k), parent=BILLS).rotation_euler = (math.radians(-90), 0, rr_.uniform(-0.6, 0.6))
rbox('Calc', (1.0, 1.4, 0.2), (2.6, -1.0, 0.12), mat('calc', '#3A3F4A', 0.4), BILLS, 0.05)
WRENCH = pgrp('Wrench'); rbox('WrH', (0.25, 0.25, 1.8), (0, 0, -0.9), mat('wrench', '#A8B0BC', 0.25, metal=0.8), WRENCH, 0.05); rbox('WrJ', (0.7, 0.3, 0.4), (0, 0, -1.9), mat('wrench', '#A8B0BC', 0.25, metal=0.8), WRENCH, 0.05)
WATM = mat('waterj', '#7FC4F2', 0.1, '#BFE6FF', 0.6)
WATER = [obj_from(SPH, 'Wat%d' % k, HIDE, None, WATM, (0.3, 0.3, 0.3)) for k in range(40)]
CEREAL = pgrp('Cereal'); rbox('CerB', (1.3, 0.55, 1.8), (0, 0, 0), mat('cerb', '#F08A24', 0.6), CEREAL, 0.04)
noshadow(tex_plane('CerF', 1.28, 1.78, tex_mat('p_cereal', 'p_cereal.png', 0.6), (0, -0.285, 0), parent=CEREAL))
MUG = pgrp('Mug'); obj_from(CYL, 'MugB', (0, 0, 0), MUG, WHITE, (0.32, 0.32, 0.6)); rbox('MugH', (0.12, 0.12, 0.38), (0.38, 0, 0), WHITE, MUG, 0.05)
obj_from(CYL, 'MugC', (0, 0, 0.29), MUG, mat('coffee', '#4A2A18', 0.3), (0.28, 0.28, 0.03))
noshadow(tex_plane('MugL', 0.42, 0.22, tex_mat('p_mug', 'p_mug.png', 0.5), (0, -0.33, 0.02), parent=MUG))
CTRL = pgrp('Ctrl'); rbox('CtB', (1.0, 0.45, 0.25), (0, 0, 0), mat('ctrl', '#1E1E24', 0.35), CTRL, 0.1)
for sx in (-1, 1): rbox('CtG', (0.35, 0.5, 0.3), (sx * 0.45, -0.15, -0.05), mat('ctrl', '#1E1E24', 0.35), CTRL, 0.12)
CONF = [rbox('Conf%d' % k, (0.25, 0.25, 0.03), HIDE, mat('conf%d' % (k % 5), ['#FF4A7A', '#FFC93A', '#2F8FE0', '#3EB04A', '#FFFFFF'][k % 5], 0.5), None, 0.01) for k in range(30)]
ZZZ = [noshadow(tex_plane('Zz%d' % k, 0.8, 0.8, mat('zzz', '#FFFFFF', 0.4, '#CFE0FF', 2.0), HIDE)) for k in range(3)]
STARS = [obj_from(SPH, 'Star%d' % k, HIDE, None, mat('starg', '#FFE04A', 0.3, '#FFD23A', 4.0), (0.22, 0.22, 0.22)) for k in range(6)]
CRUMB = [obj_from(SPH, 'Crumb%d' % k, HIDE, None, mat('crumb', '#F2C12E', 0.7), (0.1, 0.1, 0.08)) for k in range(10)]
SWEAT = [obj_from(SPH, 'Sweat%d' % k, HIDE, None, WATM, (0.12, 0.12, 0.18)) for k in range(4)]
PROPS = [MIRROR, CARD, MONEY, PHONE, BRIEF, BPACK, PIZZA, DISHES, BILLS, WRENCH, CEREAL, MUG, CTRL] + WATER + CONF + ZZZ + STARS + CRUMB + SWEAT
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
