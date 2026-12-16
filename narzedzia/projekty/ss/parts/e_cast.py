
# ---------------------------------------------------------------- CAST + PROPS (MY SISTER SOLD ME ONLINE)
MAX = kid('Max', '#D92B2F', '#1E1E24', front='max', hair='swoop', hairc='#6B4226')
MIA = kid('Mia', '#9A5AB8', '#2B2F3A', 1.05, front='mia', sleeve=0.45, hair='waves', hairc='#3A2418', extra=('bow',))
MOM = kid('Mom', '#F5C93A', '#3A4A6A', 1.08, front='mom', sleeve=0.6, hair='bun', hairc='#5A3420')
RICHIE = kid('Richie', '#E8B830', '#E8B830', 1.15, front='richie', hair='swoop', hairc='#1C1A1A', hat='top', extra=('shades',), shoes='#141418')
STEVE = kid('Steve', '#141418', '#141418', 1.12, front='tux', hair='bob', hairc='#B8B8C0', extra=('stache',), shoes='#141418')
HOST = kid('Host', '#2D63C8', '#1E1E24', 1.1, front='host', hair='swoop', hairc='#F2C45A')
KCOLS = [('#4FB862', '#2B2F3A', 'swoop', '#1C1A1A', 'kid2'), ('#2D63C8', '#3A3A44', 'waves', '#7A3A1A', 'kid1'), ('#F2C12E', '#2F5FA8', 'curly', '#5A3420', 'kid3'),
         ('#E2382E', '#1E1E24', 'bob', '#1C1A1A', 'kid1'), ('#9A5AB8', '#2B2F3A', 'swoop', '#F2C45A', 'kid2'), ('#FF8FC0', '#3A4A6A', 'bun', '#3A2418', 'kid1'),
         ('#3AB0B0', '#2B2F3A', 'curly', '#2A1A10', 'kid3'), ('#F08A24', '#1E1E24', 'swoop', '#8A5530', 'kid2')]
KIDS = [kid('Kid%d' % i, c, p, 0.95, front=f, sleeve=0.45, hair=h, hairc=hc) for i, (c, p, h, hc, f) in enumerate(KCOLS)]
ALLKIDS = [MAX, MIA, MOM, RICHIE, STEVE, HOST] + KIDS
# phone (screen swapped), dollar bill, golden envelope, camera flash
PHONE = empty('Phone', HIDE); rbox('PhB', (0.9, 0.12, 1.7), (0, 0, 0), mat('phblk', '#1E1E24', 0.3), PHONE, 0.08)
PH_M = tex_mat('phscr', 'w_phone.png', 0.3, emit=0.9); noshadow(tex_plane('PhScr', 0.8, 1.56, PH_M, (0, -0.07, 0), parent=PHONE))
def phone_scr(png): tex_swap(PH_M, png)
FLASH = obj_from(SPH, 'Flash', HIDE, None, mat('flash', '#FFFFFF', 0.3, '#FFFFFF', 40.0, grain=0), (0.25, 0.25, 0.25))
DOLLAR = noshadow(tex_plane('Dollar', 2.0, 0.9, tex_mat('dollar', 'p_dollar.png', 0.7), HIDE))
ENVEL = noshadow(tex_plane('Envelope', 2.4, 1.56, tex_mat('envelope', 'p_envelope.png', 0.3, emit=0.15), HIDE))
SOLDS = noshadow(tex_plane('SoldSign', 4.0, 2.0, tex_mat('soldsign', 'p_sold.png', 0.5, emit=0.2), HIDE))
# laundry trucks (collection instances)
TRK_COL = bpy.data.collections.new('TruckCol')
_before = set(bpy.data.objects)
TRK = empty('TruckProto', (0, 0, 0))
rbox('TCab', (3.6, 4.4, 4.2), (5.4, 0, 2.8), mat('tcab', '#2D63C8', 0.4), TRK, 0.15); rbox('TCabW', (0.3, 3.8, 1.6), (7.25, 0, 3.6), mat('cglass', '#2A3A4C', 0.1), TRK, 0.04)
rbox('TBed', (9, 4.6, 1.0), (-1.2, 0, 1.6), mat('tbed', '#5A606E', 0.4), TRK, 0.06)
for s in (-1, 1): rbox('TSide', (9, 0.3, 1.8), (-1.2, s * 2.2, 2.9), mat('tbed', '#5A606E', 0.4), TRK, 0.04)
LAUN = tex_mat('laundry', 'w_laundry.png', 0.9)
rbox('LaunBase', (8.6, 4.2, 1.4), (-1.2, 0, 2.6), LAUN, TRK, 0.3)
rr = random.Random(8)
for k in range(46):
    c = rr.choice(['#E2382E', '#2D63C8', '#F2F2F2', '#F2C12E', '#4FB862', '#FF8FC0'])
    rbox('Sock', (rr.uniform(0.8, 1.8), rr.uniform(0.6, 1.2), rr.uniform(0.3, 0.6)), (-5 + rr.uniform(0, 7.6), rr.uniform(-1.7, 1.7), 3.3 + rr.uniform(0, 1.6)), mat('cl' + c, c, 0.8), TRK, 0.12, rot=(rr.uniform(0, 1), rr.uniform(0, 1), rr.uniform(0, 3)))
for wx in (-4, 0, 5):
    for wy in (-2.2, 2.2): obj_from(CYL, 'Wheel', (wx, wy, 0.9), TRK, mat('tire', '#16161A', 0.8), (0.9, 0.9, 0.45), (math.radians(90), 0, 0))
for o in set(bpy.data.objects) - _before:
    for c in list(o.users_collection): c.objects.unlink(o)
    TRK_COL.objects.link(o)
TRUCKS = []
for k in range(20):
    e = bpy.data.objects.new('TruckInst%d' % k, None); e.instance_type = 'COLLECTION'; e.instance_collection = TRK_COL; COL.objects.link(e); e.location = HIDE; TRUCKS.append(e)
# small pizza fountains for the town (one per house)
TOWNF = []
for k in range(8): fountain(0, 0, 0.42, 6, TOWNF)
TOWN_FR = [f[0] for f in TOWNF]
for f in TOWN_FR: f.location = HIDE
PROPS = [PHONE, FLASH, DOLLAR, ENVEL, SOLDS, LAPTOP, LIMO, NETP, SPLASH, PZB, KNIFE] + TRUCKS + TOWN_FR + LEAVES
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
    for (o, (x, y)) in PZSQ: o.location = (x, y, 0.4)
    lap('lap_list.png'); phone_scr('w_phone.png'); tex_swap(TV_M, 'tv_off.png'); tex_swap(BOARD_M, 's_math.png'); tex_swap(SCHOOL_SM, 's_school.png'); tex_swap(MATS['sign_town'], 's_town.png')
    FILLK[0] = 1.0; TVGLOW.data.energy = 0.0
def stand(k, p, h=0.0, face=None, **kw):
    pose(k, Vector(p), heading=h, armL=kw.pop('armL', -3), armR=kw.pop('armR', -3), **kw)
    if face: sf(k, face)
def sit(k, p, h=0.0, face=None, **kw):
    pose(k, Vector(p) + Vector((0, 0, -0.2 * k['s'])), heading=h, legL=-90, legR=-90, armL=kw.pop('armL', -40), armR=kw.pop('armR', -40), **kw)
    k['hip'].location = (0, 0, 2.0)
    if face: sf(k, face)
def lie(k, p, h=0.0, face=None, **kw):
    """on the back, head toward +Y of its heading frame; p = pelvis-ish position on the mattress"""
    pose(k, Vector(p), heading=h, lean=-90, armL=kw.pop('armL', -10), armR=kw.pop('armR', -10), **kw)
    k['hip'].location = (0, 0, 0)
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
SH = []
def shot(i, fn, name, ui=False): SH.append({'i': i, 'fn': fn, 'name': name, 'ui': ui})
CUES = json.load(open(os.path.join(ROOT, 'work/cues.json')))
def T0(i): return 0.0 if i == 0 else max(0.0, WD[CUES[i]]['t0'] - 0.04)
def at(word_idx_in_shot, i): return WD[CUES[i] + word_idx_in_shot]['t0'] - T0(i)
NIGHT = set()
def world_state(s):
    sky('night' if s['name'] in NIGHT else 'day')
