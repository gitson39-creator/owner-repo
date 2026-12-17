# ---------------------------------------------------------------- CAST + PROPS (MY TWIN IS A DOG)
MAX = kid('Max', '#D92B2F', '#1E1E24', front='max', hair='swoop', hairc='#6B4226')
REX = kid('Rex', '#D92B2F', '#1E1E24', front='rex', hair='swoop', hairc='#6B4226')
MOM = kid('Mom', '#F5C93A', '#3A4A6A', 1.08, front='mom', sleeve=0.6, hair='bun', hairc='#5A3420')
DAD = kid('Dad', '#4FB862', '#2B2F3A', 1.14, front='dad', hair='swoop', hairc='#3A2418', extra=('stache',))
TEACH = kid('Teacher', '#7A3FB0', '#3A3A44', 1.08, front='teacher', hair='bob', hairc='#B8B8C0', extra=('glasses',))
NURSE = kid('Nurse', '#5FC8C0', '#5FC8C0', 1.06, front='nurse', sleeve=0.45, hair='bun', hairc='#2A1A10')
MAIL = kid('Mailman', '#2D63C8', '#2B2F3A', 1.1, front='mail', hair='bob', hairc='#5A3420', hat='cap')
BABY = kid('Baby', '#BFE4F6', '#BFE4F6', 0.42, front=None, hair='swoop', hairc='#6B4226')
KCOLS = [('#4FB862', '#2B2F3A', 'swoop', '#1C1A1A', 'kid2'), ('#2D63C8', '#3A3A44', 'waves', '#7A3A1A', 'kid1'), ('#F2C12E', '#2F5FA8', 'curly', '#5A3420', 'kid3'),
         ('#E2382E', '#1E1E24', 'bob', '#1C1A1A', 'kid1'), ('#9A5AB8', '#2B2F3A', 'swoop', '#F2C45A', 'kid2'), ('#FF8FC0', '#3A4A6A', 'bun', '#3A2418', 'kid1'),
         ('#3AB0B0', '#2B2F3A', 'curly', '#2A1A10', 'kid3'), ('#F08A24', '#1E1E24', 'swoop', '#8A5530', 'kid2')]
KIDS = [kid('Kid%d' % i, c, p, 0.95, front=f, sleeve=0.45, hair=h, hairc=hc) for i, (c, p, h, hc, f) in enumerate(KCOLS)]
ALLKIDS = [MAX, REX, MOM, DAD, TEACH, NURSE, MAIL, BABY] + KIDS
BUDDY = dog('Buddy', '#E8A84A', 1.0, collar='#2D63C8')
PUPPY = dog('Puppy', '#E8A84A', 0.42)
DMOM = dog('DogMom', '#D08A3A', 1.12, collar='#FF6FAE')
DDAD = dog('DogDad', '#9A6434', 1.3, collar='#1E1E24')
ALLDOGS = [BUDDY, PUPPY, DMOM, DDAD]
# props
PENCIL = empty('Pencil', HIDE); rbox('PenBody', (0.22, 0.22, 2.2), (0, 0, 0), mat('penc', '#F2C12E', 0.5), PENCIL, 0.04)
obj_from(SPIKE, 'PenTip', (0, 0, 1.1), PENCIL, mat('pentip', '#E8C8A0', 0.6), (0.22, 0.22, 0.4)); rbox('PenEr', (0.24, 0.24, 0.3), (0, 0, -1.2), mat('eraser', '#FF8FC0', 0.6), PENCIL, 0.04)
PAPER = noshadow(tex_plane('Paper', 1.8, 2.4, tex_mat('p_aplus', 'p_aplus.png', 0.7), HIDE))
LETTER = noshadow(tex_plane('Letter', 2.4, 1.56, tex_mat('p_letter', 'p_letter.png', 0.6, emit=0.1), HIDE))
BALL = obj_from(SPH, 'Ball', HIDE, None, mat('ballr', '#E2382E', 0.35), (0.45, 0.45, 0.45))
SQK = empty('Squeaky', HIDE); YM = mat('squeak', '#F2D22E', 0.35)
obj_from(SPH, 'SqBody', (0, 0, 0), SQK, YM, (0.55, 0.75, 0.45)); obj_from(SPH, 'SqHead', (0, -0.6, 0.5), SQK, YM, (0.35, 0.35, 0.35)); rbox('SqBeak', (0.3, 0.3, 0.12), (0, -0.95, 0.45), mat('beak', '#F08A24', 0.4), SQK, 0.05)
for sx in (-1, 1): obj_from(SPH, 'SqEye', (sx * 0.14, -0.88, 0.62), SQK, mat('dogblk', '#16161A', 0.3), (0.05, 0.03, 0.06))
CAKE = empty('Cake', HIDE); BAC = tex_mat('p_bacon', 'p_bacon.png', 0.5)
for k, (r_, h_) in enumerate([(2.6, 1.4), (1.9, 1.2), (1.2, 1.0)]): obj_from(CYL, 'CakeT', (0, 0, 0.7 + sum(x[1] for x in [(2.6, 1.4), (1.9, 1.2), (1.2, 1.0)][:k]) - 0.0), CAKE, BAC, (r_, r_, h_))
for k in range(8):
    a = k * math.pi / 4; rbox('Strip', (0.55, 0.2, 1.3), (2.62 * math.cos(a), 2.62 * math.sin(a), 0.75), mat('bacs', '#B8402E', 0.5), CAKE, 0.06, rot=(0, 0, a + math.pi / 2))
for k in range(5): box('Candle', (0.14, 0.14, 0.8), (0.6 * math.cos(k * 1.26), 0.6 * math.sin(k * 1.26), 4.0), mat('candle', '#5FC8E8', 0.5), CAKE); obj_from(SPH, 'Flame', (0.6 * math.cos(k * 1.26), 0.6 * math.sin(k * 1.26), 4.55), CAKE, mat('flame', '#FFD23A', 0.3, '#FFB020', 6.0), (0.1, 0.1, 0.17))
PTABLE = empty('PartyTable', HIDE); rbox('PTTop', (12, 6, 0.4), (0, 0, 3.0), mat('ptcloth', '#F2F2F2', 0.8), PTABLE, 0.05)
for dx in (-5, 5):
    for dy in (-2.4, 2.4): box('PTLeg', (0.3, 0.3, 3), (dx, dy, 1.5), mat('steel', '#5A606E', 0.4), PTABLE)
for k, c in enumerate(['#E2382E', '#2D63C8', '#F2C12E', '#4FB862', '#FF8FC0']):
    bx, by = -6 + k * 3, 4.5 + (k % 2); box('BString', (0.04, 0.04, 6), (bx, by, 3), mat('strg', '#F2F2F2', 0.6), PTABLE); obj_from(SPH, 'Balloon', (bx, by, 7.0), PTABLE, mat('bal' + c, c, 0.25), (0.9, 0.9, 1.1))
HATS = []
for k, c in enumerate(['#2D63C8', '#E2382E', '#9A5AB8']):
    h = empty('PHat%d' % k, HIDE); obj_from(SPIKE, 'PHCone', (0, 0, 0), h, mat('phat' + c, c, 0.5), (0.75, 0.75, 1.3)); obj_from(SPH, 'PHPom', (0, 0, 1.32), h, mat('fur', '#FAFAFA', 0.9), (0.15, 0.15, 0.15)); HATS.append(h)
SASH = noshadow(tex_plane('Sash', 0.6, 3.3, tex_mat('p_sash', 'p_sash.png', 0.6), HIDE))
CROWN = empty('Crown', HIDE); CG = mat('mgoldb', '#E8B830', 0.3, metal=0.8)
obj_from(CYL, 'CrBand', (0, 0, 0), CROWN, CG, (0.6, 0.6, 0.3))
for k in range(5): obj_from(SPIKE, 'CrSp', (0.5 * math.cos(k * 1.256), 0.5 * math.sin(k * 1.256), 0.15), CROWN, CG, (0.25, 0.25, 0.45))
PODIUM = empty('Podium', HIDE); rbox('PodBody', (3.6, 2.2, 3.6), (0, 0, 1.8), mat('podw', '#A86A3A', 0.5), PODIUM, 0.08); rbox('PodTop', (4.0, 2.6, 0.3), (0, 0, 3.7), mat('podw', '#A86A3A', 0.5), PODIUM, 0.05)
noshadow(tex_plane('PodPoster', 2.6, 3.4, tex_mat('p_vote', 'p_vote.png', 0.6), (0, -1.13, 1.85), parent=PODIUM))
POSTERS = [noshadow(tex_plane('VotePoster%d' % k, 3.0, 4.0, MATS['p_vote'], HIDE)) for k in range(3)]
BBOX = empty('BallotBox', HIDE); rbox('BBody', (2.4, 2.4, 2.4), (0, 0, 1.2), mat('bbox', '#F2F2F2', 0.5), BBOX, 0.08); box('BSlot', (1.2, 0.3, 0.06), (0, 0, 2.42), mat('dogblk', '#16161A', 0.3), BBOX)
noshadow(tex_plane('BBLabel', 1.8, 0.7, tex_mat('s_vote_lbl', 'p_vote.png', 0.6), (0, -1.22, 1.4), parent=BBOX))
BALLOT = noshadow(box('Ballot', (0.9, 0.02, 1.2), HIDE, mat('ballot', '#FAFAF4', 0.6)))
CARP = car(0, 0, '#F2C12E'); CARP.location = HIDE
CAR2 = car(0, 0, '#2D63C8'); CAR2.location = HIDE
BUNDLES = [rbox('Bundle%d' % k, (1.5, 2.2, 1.2), HIDE, mat('blank%d' % k, ['#9CCBF0', '#F7B8CC'][k], 0.9), None, 0.45) for k in range(2)]
MAILBAG = rbox('MailBag', (1.4, 0.8, 1.6), HIDE, mat('mbag', '#8A5A30', 0.7), None, 0.2)
PROPS = [PENCIL, PAPER, LETTER, BALL, SQK, CAKE, PTABLE, SASH, CROWN, PODIUM, BBOX, BALLOT, CARP, CAR2, MAILBAG] + HATS + POSTERS + BUNDLES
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
    tex_swap(BOARD_M, 's_test.png'); FILLK[0] = 1.0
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
