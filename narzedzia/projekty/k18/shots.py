# ===================================================================== K18 PILECKI — 20 scenes (appended after shots_base.py)
def R_(sc, ph, n=1, off=0.0): return TP(ph, n) + off - S0(sc)
_look0 = look; BOX = [None]
def look(pos, tgt, fov=50, roll=0.0):
    pos = Vector(pos)
    if BOX[0]:
        x0, y0, z0, x1, y1, z1 = BOX[0]; pos = Vector((clamp(pos.x, x0, x1), clamp(pos.y, y0, y1), clamp(pos.z, z0, z1)))
    _look0(pos, tgt, fov, roll)
def setbox(c, hw, hd, z0, z1): c = Vector(c); BOX[0] = (c.x - hw, c.y - hd, c.z + z0, c.x + hw, c.y + hd, c.z + z1)
# ---------------------------------------------------------------- character light: fill (emission) + camera-mounted warm key
def _desc(o):
    out = [o]
    for c in o.children: out += _desc(c)
    return out
CHAR_MATS = {}
for r_ in [C.root for C in ALLC] + [c['root'] for c in ALLCROWD]:
    for o in _desc(r_):
        for ms in getattr(o, 'material_slots', []):
            m = ms.material
            if m and m.use_nodes and m.name not in CHAR_MATS and 'Principled BSDF' in m.node_tree.nodes:
                CHAR_MATS[m.name] = (m, m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value)
_kd = bpy.data.lights.new('camkey', 'AREA'); _kd.shape = 'DISK'; _kd.size = 1.2; _kd.color = lin('#FFE6CC')[:3]
KEYL = bpy.data.objects.new('camkey', _kd); link(KEYL); KEYL.parent = CAM; KEYL.location = (0.35, 0.45, 0.1)
try: _kd.use_shadow = False
except Exception: pass
FILLK = float(os.environ.get('FILLK', '1.0')); KEYK = float(os.environ.get('KEYK', '1.0'))
def charlight(fill, key):
    for m, b0 in CHAR_MATS.values(): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = b0 / 0.35 * fill * FILLK
    _kd.energy = key * KEYK
SET_LIGHTS = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.name != 'Sun' and o.name != 'camkey']
_E0 = {o.name: o.data.energy for o in SET_LIGHTS}
def only_lights(prefixes):
    for o in SET_LIGHTS: o.data.energy = _E0[o.name] if o.name.startswith(tuple(prefixes)) else 0.0
def hand(C, side='R'): bpy.context.view_layer.update(); return C.handw(side)
def hands(C): return (hand(C, 'R') + hand(C, 'L')) * 0.5
def fv(yaw): a = math.radians(yaw); return Vector((math.sin(a), -math.cos(a), 0))
def sweat(C, t):
    h = C.headw(); R = C.R
    for k, o in enumerate(SWEAT[:4]):
        ph = (t * 1.3 + k * 0.25) % 1.0; s = -1 if k % 2 else 1
        o.location = h + Vector((s * R * 0.95, -R * 0.3, R * (0.5 - 1.1 * ph)))
def stars(C, t):
    h = C.headw(); R = C.R
    for k, o in enumerate(STARS):
        a = t * 4 + k * 2 * math.pi / 6; o.location = h + Vector((R * 1.3 * math.cos(a), R * 1.3 * math.sin(a), R * 1.25))
def sparks(c, t, r0=0.15, n=16, up=0.4):
    for k, o in enumerate(SPARK[:n]):
        a_ = k * 0.39 + t * 1.5; r = r0 + 0.25 * ((t * 1.8 + k * 0.1) % 1.0)
        o.location = Vector(c) + Vector((r * math.cos(a_), r * math.sin(a_) * 0.4 - 0.1, -0.05 + up * ((t * 1.6 + k * 0.13) % 1.0)))
def burst(c, t, t0, n=16, r=0.6):
    f = (t - t0) / 0.5
    if not 0 <= f <= 1: return
    for k, o in enumerate(SPARK[:n]):
        a_ = k * 2 * math.pi / n; rr = r * ease_out(f); o.location = Vector(c) + Vector((rr * math.cos(a_), -0.1, rr * math.sin(a_))); s = 0.045 * (1 - f); o.scale = (s, s, s)
def puff(objs, src, t, rate=1.2, rise=1.2, r0=0.05, r1=0.25, drift=(0.2, 0, 0)):
    for k, o in enumerate(objs):
        f = (t * rate + k / len(objs)) % 1.0; o.location = Vector(src) + Vector(drift) * f + Vector((0.08 * math.sin(k * 2.1 + t), 0, rise * f)); s = r0 + (r1 - r0) * f; o.scale = (s, s, s)
def held(o, C, side='R', off=(0, 0, 0.05), rot=None):
    o.location = hand(C, side) + Vector(off)
    if rot is not None: o.rotation_euler = rot
def talkflap(C, t, base='talk', alt='neutral', rate=6.5): C.set_expr(base if int(t * rate) % 2 == 0 else alt)
def walkpos(p0, p1, t, t0, dur):
    u = clamp((t - t0) / dur); return Vector(p0).lerp(Vector(p1), u), (0.0 < u < 1.0)
def popk(t, t0, dur=0.3): return back(clamp((t - t0) / dur)) if t >= t0 else 0.0
def popscale(o, k, base=(1, 1, 1)): o.scale = tuple(max(1e-4, b * k) for b in base)
def sit_on(C, p, yaw, t, top=0.45, **kw): C.pose(p, yaw, t, sit=1.0, jump=top + 0.04 - 0.0945 * C.H, **kw)
def face_cam(o, p, k=1.0, base=(1, 1, 1)):
    p = Vector(p); c = CAM.location; o.location = p; o.rotation_euler = (math.radians(90), 0, math.atan2(c.x - p.x, -(c.y - p.y))); popscale(o, k, base)
SIGNQ = []
def pop_sign(name, p, t, t0, t1=99.0, s=1.0):
    if t0 <= t < t1: SIGNQ.append((name, Vector(p), popk(t, t0) * s))
def sign_flush():
    for name, p, k in SIGNQ: face_cam(POPS[name], p, k)
    SIGNQ.clear()
def rain(c, t, n=60, w=6.0, d=4.0, h=4.0):
    for k, o in enumerate(DROPS[:n]):
        rd = random.Random(k); f = (t * 1.6 + rd.random()) % 1.0
        o.location = Vector(c) + Vector((rd.uniform(-w / 2, w / 2), rd.uniform(-d / 2, d / 2), h * (1 - f)))
def searchlight(t, a0=0.0):
    SB_SO.rotation_euler = (math.radians(38), 0, math.radians(150 + 35 * math.sin(t * 0.8 + a0)))
def pw(o): bpy.context.view_layer.update(); return o.matrix_world.translation.copy()
# ===================================================================== lights per set
def L_street(): BOX[0] = None; sky('#F4E0C0', '#8AC4F0', 1.0, 0.42, 3.2, '#FFF0D0', 45, -30); only_lights(['saF']); charlight(0.40, 9)
def L_camp(): BOX[0] = None; sky('#B8B4AC', '#6A7078', 1.0, 0.40, 1.4, '#E8ECF4', 35, -40, ('#9A9EA4', 0.5)); only_lights(['sbF', 'sbS']); charlight(0.40, 9)
def L_barrack(): setbox(SC_, 3.8, 2.8, 0.4, 2.8); sky('#2A3040', '#1A1E2A', 1.0, 0.25, 0.0); only_lights(['scL', 'scF']); charlight(0.40, 10)
def L_bakery(): setbox(SD, 3.3, 2.3, 0.4, 2.8); sky('#2A2030', '#1A1420', 1.0, 0.25, 0.0); only_lights(['sdL', 'sdO', 'sdF']); charlight(0.42, 10)
def L_night(): BOX[0] = None; sky('#2A3A6A', '#0E1430', 1.0, 0.30, 0.8, '#AABBFF', 30, -30); only_lights(['sxL', 'sxF']); charlight(0.36, 9)
def L_office(): setbox(SE, 2.8, 2.3, 0.4, 2.8); sky('#FFF0D8', '#FFE0B0', 1.0, 0.3, 0.0); only_lights(['seL', 'seF']); charlight(0.42, 10)
def L_ruins(): BOX[0] = None; sky('#F0A050', '#5A3A3A', 1.0, 0.38, 2.2, '#FFB070', 20, -30); only_lights(['sfF', 'sfG']); charlight(0.40, 10)
def L_prison(): setbox(SG, 2.8, 2.3, 0.4, 2.8); sky('#3A3A44', '#2A2A30', 1.0, 0.22, 0.0); only_lights(['sgL', 'sgF']); charlight(0.38, 9)
def L_memorial(): BOX[0] = None; sky('#E8F4FF', '#7AC0F4', 1.0, 0.45, 3.4, '#FFF4E0', 55, -25); only_lights(['shF']); charlight(0.40, 9)
def L_apt(night=False):
    setbox(SW, 2.8, 2.3, 0.4, 2.8); sky('#FFE0B0', '#FFB870', 1.0, 0.18 if night else 0.3, 0.0); only_lights(['swL', 'swF'])
    if night: SW_F.data.energy = 30; SW_L.data.energy = 180
    charlight(0.30 if night else 0.42, 7 if night else 10)
_BULB = bpy.data.objects['lbulb']
def pre_all(t):
    DUSTT[0] = t; hide_all()
    for o in SPARK: o.scale = (0.03, 0.03, 0.03)
    for C in ALLC: C.set_expr('neutral'); C.root.parent = None
    DOOR.rotation_euler = (0, 0, 0); DOORW.rotation_euler = (0, 0, 0)
    WIRE_BOT.location = WIRE_CUT; WIRE_BOT.rotation_euler = (0, 0, 0)
    LAMPH.rotation_euler = (0, 0, 0); _BULB.scale = (0.06, 0.06, 0.06)
    STAMPF.scale = (1, 1, 1); NEWS.rotation_euler = (math.radians(90), 0, 0); NEWS.scale = (1, 1, 1)
    for o in CALS: o.scale = (1, 1, 1); o.rotation_euler = (math.radians(90), 0, 0)
    for o in (TEA, KEY, PAPER, ROLL, PENCIL, PLIERS, BREAD, BOWL, BATON, MAGN, RIFLE): o.rotation_euler = (0, 0, 0); o.scale = (1, 1, 1)
    searchlight(t)

# ===================================================================== S01 In 1940, one man broke into Auschwitz. On purpose.
W01 = SB + Vector((0.6, -0.4, 0))
def s01(lt, d):
    t = S0('s01') + lt; L_camp(); to = TP('on purpose')
    crowd_place(PRIS, ROLL_P[:10], t, lambda k, p: 0, 'droop')
    G1.pose(SB + Vector((-2.5 + 0.6 * math.sin(t * 0.5), 3.1, 0)), 90, t, walk=0.8, armL=(10, 10, 15), armR=(10, 10, 15))
    if t < to - 0.4:
        WIT.pose(W01, 180, t, armL=(10, 10, 15), armR=(10, 10, 15)); WIT.set_expr('neutral')
    else:
        u = smooth((t - to + 0.4) / 0.3); WIT.pose(W01, mix(180, 10, u), t, armR=(mix(10, 60, u), -10, mix(15, 120, u)), armL=(10, 10, 15), head=(0, 6, 0)); WIT.set_expr('smug')
    pop_sign('1940', SB + Vector((-1.3, 1.0, 2.7)), t, TP('1940'), to, 0.9)
    a = R_('s01', 'on purpose', off=-0.15)
    camseq(lt, [(0.0, LINE(SB + Vector((2.2, -4.6, 1.8)), SB + Vector((1.3, -3.0, 1.7)), SB + Vector((-0.6, 5.0, 2.0)), SB + Vector((0.2, 4.0, 1.8)), 0.0, a, 58, 54)),
                (a, LINE(lambda: WIT.headw() + Vector((0.5, -1.5, 0.05)), lambda: WIT.headw() + Vector((0.35, -1.15, 0.0)), HD(WIT, -0.05), HD(WIT, -0.05), a, d, 52, 48))])

# ===================================================================== S02 His name was Witold, a Polish soldier.
WU02 = SW + Vector((-1.5, 1.55, 0))
def s02(lt, d):
    t = S0('s02') + lt; L_apt(); ts = TP('soldier')
    u = smooth((t - ts + 0.15) / 0.3)
    WITU.pose(WU02, 0, t, armR=(mix(10, 105, u), mix(10, 45, u), mix(15, 145, u)), armL=(10, 10, 15), head=(-4 * u, 0, 0)); WITU.set_expr('smug' if t < ts else 'neutral')
    camseq(lt, [(0.0, LINE(SW + Vector((-0.4, -1.9, 1.5)), SW + Vector((-1.1, -0.6, 1.62)), HD(WITU, -0.25), HD(WITU, -0.05), 0.0, d, 56, 50))])

# ===================================================================== S03 the Germans had opened a new prison camp, nobody knew what was happening inside
def s03(lt, d):
    t = S0('s03') + lt; L_camp(); tn = TP('nobody')
    crowd_place(PRIS, ROLL_P, t, lambda k, p: 0, 'droop')
    G1.pose(SB + Vector((-5.0 + 0.8 * (t - S0('s03')), 3.0, 0)), 90, t, walk=1.0)
    crowd_place(GUARDS, [SB + Vector((4.0, 3.4, 0)), SB + Vector((-7.0, 6.0, 0))], t, lambda k, p: 180)
    pop_sign('q', SB + Vector((-0.6, 3.4, 2.5)), t, tn, 99.0, 1.1)
    camseq(lt, [(0.0, LINE(SB + Vector((-6.0, -1.4, 1.6)), SB + Vector((-0.8, -1.4, 1.9)), SB + Vector((-4.0, 6.0, 2.2)), SB + Vector((0.4, 5.0, 2.2)), 0.0, d, 56, 52))])

# ===================================================================== S04 So Witold came up with the craziest plan of the war. He would get arrested.
def s04(lt, d):
    t = S0('s04') + lt; L_apt(); tc = TP('craziest'); ta = TP('arrested'); th = TP('he would')
    pw_ = TABLE_W + Vector((-0.95, 0, 0)); pf = TABLE_W + Vector((0.95, 0, 0))
    if t < ta - 0.1:
        sit_on(WIT, pw_, 90, t, armL=(60, 0, 80), armR=(60, 0, 80) if t < tc else (100, -10, 130), head=(0, 0, 0)); WIT.set_expr('think' if t < tc else 'grin')
    else:
        sit_on(WIT, pw_, 90, t, armL=(85, -25, 25), armR=(85, 25, 25)); WIT.set_expr('laugh')
    if tc - 0.05 < t < ta: sparks(WIT.headw() + Vector((0, 0, 0.32)), t, 0.12, 12, 0.3)
    sit_on(FRIEND, pf, -90, t, armL=(60, 0, 80), armR=(70, -10, 110), head=(0, 0, 0)); FRIEND.set_expr('happy' if t < ta else 'shock')
    if t < ta: held(TEA, FRIEND, 'R', (0, 0, 0.02))
    else:
        f = min(1.0, (t - ta) / 0.5); TEA.location = hand(FRIEND, 'R') + Vector((0.1 * f, -0.1 * f, 0.15 * f)); TEA.rotation_euler = (0, math.radians(-120 * f), 0)
        for k, o in enumerate(TEADROPS):
            g = min(1.0, (t - ta) / 0.7); o.location = hand(FRIEND, 'R') + Vector((-0.4 * g * (0.5 + 0.1 * k), -0.1 + 0.05 * (k % 3), 0.2 + 0.5 * g - 0.9 * g * g + 0.02 * k))
    a = R_('s04', 'craziest', off=-0.15); b = R_('s04', 'he would', off=-0.12)
    mid = lambda: (WIT.headw() + FRIEND.headw()) * 0.5
    camseq(lt, [(0.0, LINE(lambda: mid() + Vector((2.0, -1.85, 0.35)), lambda: mid() + Vector((1.8, -1.65, 0.3)), mid, mid, 0.0, a, 58, 56)),
                (a, LINE(lambda: WIT.headw() + Vector((0.9, -1.0, 0.1)), lambda: WIT.headw() + Vector((0.75, -0.85, 0.08)), HD(WIT, 0.05), HD(WIT, 0.05), a, b, 52, 50)),
                (b, LINE(lambda: mid() + Vector((-1.9, -1.8, 0.35)), lambda: mid() + Vector((-1.7, -1.6, 0.3)), mid, mid, b, d, 58, 56))])

# ===================================================================== S05 One morning in Warsaw, German soldiers were grabbing people off the street.
CIV0 = [SA + Vector((2.8 + 0.7 * (k % 4), -0.6 + 0.8 * (k // 4) - 0.2 * (k % 2), 0)) for k in range(8)]
def civ_flow(t, t0, rate=0.35):
    pts = []
    for k, p0 in enumerate(CIV0):
        u = clamp((t - t0) * rate - 0.08 * k); pts.append(p0.lerp(TRUCK_BACK + Vector((0.4 + 0.3 * (k % 3), -0.5 + 0.3 * (k // 3), 0)), u))
    return pts
def s05(lt, d):
    t = S0('s05') + lt; L_street()
    crowd_place(CIV, civ_flow(t, S0('s05')), t, lambda k, p: yaw_to(p, TRUCK_BACK), 'scared')
    G1.pose(SA + Vector((2.3, -1.2, 0)), yaw_to(SA + Vector((2.3, -1.2, 0)), TRUCK_BACK), t, armL=(80, 10, 20), armR=(80, -10, 20), lean=8); G1.set_expr('angry')
    G2.pose(SA + Vector((0.8, 1.0, 0)), -60, t, armR=(100, 30, 10), armL=(10, 10, 15)); talkflap(G2, t, 'angry', 'squint')
    pop_sign('warsaw', SA + Vector((-1.6, 0.6, 2.9)), t, TP('warsaw'), 99.0, 0.9)
    camseq(lt, [(0.0, LINE(SA + Vector((5.0, -6.0, 2.4)), SA + Vector((3.0, -4.6, 1.9)), SA + Vector((1.0, 1.6, 1.3)), SA + Vector((1.4, 1.2, 1.3)), 0.0, d, 58, 54))])

# ===================================================================== S06 Witold walked straight into the roundup, and let them take him.
W06A = SA + Vector((-3.4, -1.6, 0)); W06B = SA + Vector((1.5, -0.9, 0)); G06 = SA + Vector((2.3, -0.4, 0))
def s06(lt, d):
    t = S0('s06') + lt; L_street(); tl = TP('let them'); tk = TP('take')
    crowd_place(CIV, civ_flow(t, S0('s05')), t, lambda k, p: yaw_to(p, TRUCK_BACK), 'scared')
    p, mv = walkpos(W06A, W06B, t, S0('s06'), tl - 0.3 - S0('s06'))
    if t < tl - 0.1:
        WIT.pose(p, yaw_to(W06A, W06B) if mv else yaw_to(W06B, G06), t, walk=1.2 if mv else 0, armL=(15, 10, 20), armR=(15, 10, 20)); WIT.set_expr('smug')
    else:
        u = smooth((t - tl + 0.1) / 0.3); WIT.pose(W06B, yaw_to(W06B, G06), t, armL=(mix(15, 165, u), 30, 20), armR=(mix(15, 165, u), 30, 20)); WIT.set_expr('calm')
    gy = yaw_to(G06, W06B) if t > tl - 1.0 else yaw_to(G06, TRUCK_BACK)
    G1.pose(G06, gy, t, armR=(95, -15, 10) if t > tk else (80, 10, 20), armL=(80, 10, 20) if t < tk else (20, 10, 15), lean=6); exseq(G1, t, [(0, 'angry'), (tl, 'shock'), (tk + 0.3, 'squint')])
    G2.pose(SA + Vector((0.8, 1.0, 0)), -60, t, armR=(100, 30, 10)); G2.set_expr('angry')
    a = R_('s06', 'let them', off=-0.15)
    camseq(lt, [(0.0, LINE(lambda: WIT.root.location + Vector((-0.8, -3.0, 1.6)), lambda: WIT.root.location + Vector((-0.4, -2.6, 1.6)), HD(WIT, -0.1), lambda: (G06 + W06B) * 0.5 + Vector((0, 0, 1.5)), 0.0, a, 56, 54)),
                (a, LINE(lambda: (G06 + W06B) * 0.5 + Vector((-0.2, -2.3, 1.7)), lambda: (G06 + W06B) * 0.5 + Vector((0.2, -1.9, 1.65)), lambda: (G1.headw() + WIT.headw()) * 0.5, lambda: (G1.headw() + WIT.headw()) * 0.5, a, d, 54, 52))])

# ===================================================================== S07 Two days later, he was behind the wire.
WP07 = SB + Vector((0.35, 2.7, 0))
def s07(lt, d):
    t = S0('s07') + lt; L_camp(); tb = TP('behind')
    crowd_place(PRIS, ROLL_P, t, lambda k, p: 0, 'droop')
    WITP.pose(WP07, 0, t, armL=(10, 8, 15), armR=(10, 8, 15), head=(6, 0, 0)); WITP.set_expr('sad' if t < tb else 'neutral')
    camseq(lt, [(0.0, LINE(SB + Vector((0.9, -1.8, 1.75)), SB + Vector((0.4, 0.95, 1.68)), HD(WITP, -0.1), HD(WITP, -0.05), 0.0, d, 56, 46))])

# ===================================================================== S08 Prisoner number 4859.
WP08 = SB + Vector((0.3, 4.4, 0))
def s08(lt, d):
    t = S0('s08') + lt; L_camp(); tn = TP('number')
    crowd_place(PRIS, ROLL_P[8:], t, lambda k, p: 0, 'droop')
    WITP.pose(WP08, 0, t, armL=(10, 8, 15), armR=(10, 8, 15), head=(22, 0, 0)); WITP.set_expr('sad')
    pc = lambda: pw(PATCH)
    pop_sign('4859', pw(PATCH) + Vector((0.62, -0.25, 0.62)), t, tn, 99.0, 0.24)
    camseq(lt, [(0.0, LINE(lambda: pc() + Vector((0.35, -1.9, 0.45)), lambda: pc() + Vector((0.25, -1.5, 0.4)), lambda: pc() + Vector((0.3, 0, 0.35)), lambda: pc() + Vector((0.3, 0, 0.4)), 0.0, d, 52, 50))])

# ===================================================================== S09 worse than anyone imagined. hunger. beatings. disease. people dying every day.
def s09(lt, d):
    t = S0('s09') + lt; th = TP('hunger'); tb = TP('beatings'); tdi = TP('disease')
    a = th - 0.1 - S0('s09'); b = tb - 0.1 - S0('s09'); c = tdi - 0.1 - S0('s09')
    if lt < c:
        L_camp(); rain(SB + Vector((0.5, 4.6, 0)), t, 60, 8.0, 5.0, 4.0)
        crowd_place(PRIS, ROLL_P, t, lambda k, p: 0, 'droop')
        if lt < b:
            WITP.pose(SB + Vector((0.4, 3.0, 0)), 0, t, armL=(60, 0, 80), armR=(60, 0, 80), head=(18, 0, 0)); WITP.set_expr('sad' if lt < a else 'teary')
            BOWL.location = hands(WITP) + Vector((0, -0.08, 0.0))
            G1.pose(SB + Vector((-2.2 + 0.7 * lt, 2.6, 0)), 90, t, walk=0.8)
        else:
            u = smooth((lt - b) / 0.3)
            WITP.pose(SB + Vector((0.4, 3.0, 0)), 0, t, armL=(130, 40, 120), armR=(130, 40, 120), head=(15, 0, 0), lean=-10 * u); WITP.set_expr('scared')
            G2.pose(SB + Vector((1.2, 2.5, 0)), yaw_to(SB + Vector((1.2, 2.5, 0)), SB + Vector((0.4, 3.0, 0))), t, armR=(mix(60, 170, u), -10, 30), armL=(10, 10, 15)); G2.set_expr('angry')
            held(BATON, G2, 'R', (0, 0, 0.05), (math.radians(-30), 0, 0))
            if lt > b + 0.3: stars(WITP, t)
        camseq(lt, [(0.0, LINE(SB + Vector((3.2, 0.8, 4.0)), SB + Vector((2.4, 0.9, 3.6)), SB + Vector((-0.3, 4.6, 0.9)), SB + Vector((0.2, 4.0, 1.0)), 0.0, a, 58, 56)),
                    (a, LINE(lambda: BOWL.location + Vector((0.35, -0.9, 0.5)), lambda: BOWL.location + Vector((0.28, -0.75, 0.45)), lambda: (BOWL.location + WITP.headw()) * 0.5, lambda: (BOWL.location + WITP.headw()) * 0.5, a, b, 52, 50)),
                    (b, LINE(SB + Vector((1.4, 0.9, 1.6)), SB + Vector((1.2, 1.1, 1.55)), lambda: (WITP.headw() + G2.headw()) * 0.5, lambda: (WITP.headw() + G2.headw()) * 0.5, b, c, 56, 54))])
    else:
        L_barrack(); EDEK.pose(SICK_P + Vector((0, 0, 0.12)), 90, t, lie=1.0, armL=(10, 20, 20), armR=(10, 20, 20)); EDEK.set_expr('shiver'); sweat(EDEK, t)
        crowd_place(PRIS, [SC_ + Vector((-2.4, 1.6, 0)), SC_ + Vector((2.2, 1.7, 0)), SC_ + Vector((-1.0, 0.8, 0)), SC_ + Vector((1.4, 0.5, 0))], t, lambda k, p: 0, 'droop')
        WITP.pose(SC_ + Vector((0.9, 1.4, 0)), yaw_to(SC_ + Vector((0.9, 1.4, 0)), SICK_P), t, armL=(10, 8, 15), armR=(10, 8, 15), head=(15, 0, 0)); WITP.set_expr('sad')
        camseq(lt, [(c, LINE(lambda: EDEK.headw() + Vector((0.5, -1.0, 0.45)), SC_ + Vector((0.6, -2.4, 2.0)), HD(EDEK), lambda: SC_ + Vector((0.2, 1.6, 0.9)), c, d, 52, 60))])

# ===================================================================== S10 But Witold didn't come to survive. He came to fight.
WP10 = SC_ + Vector((0.2, 0.3, 0))
def s10(lt, d):
    t = S0('s10') + lt; L_barrack(); tf = TP('fight'); tc = TP('he came')
    u = smooth((t - tc) / 0.4)
    WITP.pose(WP10, 0, t, armR=(mix(10, 150, u), mix(8, 10, u), mix(15, 150, u)), armL=(10, 8, 15), head=(-8 * u, 0, 0)); exseq(WITP, t, [(0, 'neutral'), (TP('survive'), 'smug'), (tf - 0.1, 'angry')])
    if t > tf - 0.1: burst(hand(WITP, 'R') + Vector((0, 0, 0.1)), t, tf - 0.1, 14, 0.4)
    crowd_place(PRIS, [SC_ + Vector((-2.2, 1.4, 0)), SC_ + Vector((2.0, 1.5, 0))], t, lambda k, p: yaw_to(p, WP10), 'droop')
    camseq(lt, [(0.0, LINE(SC_ + Vector((0.6, -2.3, 0.7)), SC_ + Vector((0.3, -1.2, 0.95)), HD(WITP, -0.25), HD(WITP, 0.1), 0.0, d, 58, 54))])

# ===================================================================== S11 secret army: oath, bread for the starving, safer jobs, the plan
def s11(lt, d):
    t = S0('s11') + lt; L_barrack(); ts = TP('they smuggled'); tm = TP('moved friends'); tp = TP('and planned')
    a = ts - 0.12 - S0('s11'); b = tm - 0.12 - S0('s11'); c = tp - 0.12 - S0('s11')
    if lt < a:
        ps = [(WITP, TABLE_C + Vector((0.0, 0.75, 0))), (JAN, TABLE_C + Vector((0.95, 0.1, 0))), (EDEK, TABLE_C + Vector((-0.95, 0.1, 0)))]
        for C, p in ps: C.pose(p, yaw_to(p, TABLE_C), t, armR=(85, 0, 10), armL=(10, 8, 15), lean=8); C.set_expr('smug' if C is WITP else 'grin')
    elif lt < b:
        EDEK.pose(SICK_P + Vector((0, 0, 0.12)), 90, t, lie=1.0, armL=(10, 20, 20), armR=(10, 20, 20) if t < ts + 0.6 else (60, 10, 40)); EDEK.set_expr('sad' if t < ts + 0.6 else 'happy')
        JP = SC_ + Vector((0.5, 1.6, 0)); JAN.pose(JP, yaw_to(JP, SICK_P), t, armR=(70, -10, 20), armL=(10, 8, 15), lean=12); JAN.set_expr('happy')
        held(BREAD, JAN, 'R', (0, 0, 0.0))
        WITP.pose(SC_ + Vector((1.2, 1.4, 0)), yaw_to(SC_ + Vector((1.2, 1.4, 0)), SICK_P), t); WITP.set_expr('smug')
    elif lt < c:
        JP = SC_ + Vector((0.4, 0.2, 0)); JAN.pose(JP, 0, t, armR=(95, -10, 120), armL=(10, 8, 15)); JAN.set_expr('laugh')
        WITP.pose(SC_ + Vector((-0.6, 0.4, 0)), 20, t, armR=(20, 10, 20)); WITP.set_expr('smug')
        pop_sign('kitchen', JAN.headw() + Vector((0.0, 0.0, 0.62)), t, tm, 99.0, 0.55)
    else:
        BP = MAPB_P + Vector((-0.85, -0.25, -1.55)); WITP.pose(BP, 90, t, armR=(100, 10, 10), armL=(10, 8, 15)); WITP.set_expr('smug')
        JAN.pose(BP + Vector((-0.6, 0.7, 0)), yaw_to(BP + Vector((-0.6, 0.7, 0)), MAPB_P), t, lean=10); JAN.set_expr('grin')
        EDEK.pose(BP + Vector((-0.7, -0.8, 0)), yaw_to(BP + Vector((-0.7, -0.8, 0)), MAPB_P), t, lean=10); EDEK.set_expr('happy')
    camseq(lt, [(0.0, ORBIT(TABLE_C + Vector((0, -0.1, 1.15)), 2.0, -25, 18, 0.5, 58, 0.05, rmin=1.5)),
                (a, LINE(SC_ + Vector((-1.7, 0.9, 1.4)), SC_ + Vector((-1.5, 1.1, 1.35)), SICK_P + Vector((0.4, -0.5, 0.5)), SICK_P + Vector((0.35, -0.5, 0.5)), a, b, 56, 54)),
                (b, LINE(SC_ + Vector((0.0, -1.9, 1.5)), SC_ + Vector((0.0, -1.6, 1.5)), lambda: JAN.headw() + Vector((-0.3, 0, 0.1)), lambda: JAN.headw() + Vector((-0.3, 0, 0.15)), b, c, 56, 54)),
                (c, LINE(MAPB_P + Vector((-0.4, 2.0, -0.2)), MAPB_P + Vector((-0.45, 1.75, -0.2)), MAPB_P + Vector((-0.8, -0.45, -0.3)), MAPB_P + Vector((-0.7, -0.4, -0.25)), c, d, 60, 58))])

# ===================================================================== S12 he wrote reports; smuggled out to London; telling the world
def mapxy(px, py): return EMAP_P + Vector(((px / 1536 - 0.5) * 2.0, -0.04, (0.5 - py / 1152) * 1.5))
ROUTE = [(1130, 560), (1180, 430), (900, 360), (600, 380), (300, 440), (200, 520)]
def route(u):
    n = len(ROUTE) - 1; x = clamp(u) * n; i = min(n - 1, int(x)); f = x - i
    a, b = mapxy(*ROUTE[i]), mapxy(*ROUTE[i + 1]); return a.lerp(b, f)
def s12(lt, d):
    t = S0('s12') + lt; ts = TP('they were smuggled'); tl = TP('all the way'); tw = TP('witold was telling')
    a = ts - 0.12 - S0('s12'); b = tl - 0.12 - S0('s12'); c = tw - 0.12 - S0('s12')
    if lt < a:
        L_barrack(); sit_on(WITP, STOOL_C, 180, t, armR=(70, -10, 60 + 8 * math.sin(t * 9)), armL=(60, 10, 70), head=(20, 0, 0)); WITP.set_expr('think')
        PAPER.location = TABLE_C + Vector((0.0, -0.12, 0.8)); PAPER.rotation_euler = (math.radians(-90), 0, math.radians(180))
        held(PENCIL, WITP, 'R', (0, 0, 0.02), (math.radians(30), 0, 0))
        camseq(lt, [(0.0, LINE(TABLE_C + Vector((0.7, 0.9, 1.6)), TABLE_C + Vector((0.55, 0.75, 1.5)), lambda: (PAPER.location + WITP.headw()) * 0.5, lambda: (PAPER.location + WITP.headw()) * 0.5, 0.0, a, 54, 52))])
    elif lt < b:
        L_barrack(); WP = SC_ + Vector((-0.3, 0.2, 0)); JP = SC_ + Vector((0.4, 0.2, 0))
        WITP.pose(WP, yaw_to(WP, JP), t, armR=(70, -10, 30)); WITP.set_expr('smug'); JAN.pose(JP, yaw_to(JP, WP), t, armL=(70, 10, 30), armR=(70, -10, 30)); JAN.set_expr('grin')
        u = smooth((t - ts) / 0.6); BREAD.location = hand(JAN, 'L') + Vector((0, 0, 0.04)); ROLL.location = hand(WITP, 'R').lerp(BREAD.location, u)
        if u >= 1.0: ROLL.location = PARK
        mid = lambda: (hand(WITP, 'R') + hand(JAN, 'L')) * 0.5
        camseq(lt, [(a, LINE(lambda: mid() + Vector((0.3, -1.7, 0.55)), lambda: mid() + Vector((0.2, -1.45, 0.5)), lambda: mid() + Vector((0, 0, 0.3)), lambda: mid() + Vector((0, 0, 0.3)), a, b, 54, 52))])
    elif lt < c:
        L_office(); u = smooth((t - tl) / (tw - tl - 0.1))
        PAPER.location = route(u) + Vector((0, -0.02, 0)); PAPER.rotation_euler = (0, math.radians(15 * math.sin(t * 8)), 0); PAPER.scale = (0.55, 0.55, 0.55)
        camseq(lt, [(b, LINE(EMAP_P + Vector((0.2, -2.0, 0.0)), EMAP_P + Vector((-0.1, -1.8, 0.0)), EMAP_P + Vector((0.15, 0, 0)), EMAP_P + Vector((-0.1, 0, 0)), b, c, 52, 50))])
    else:
        L_office(); sit_on(LON, TABLE_E + Vector((0, 0.75, 0)), 0, t, armL=(80, 10, 60), armR=(80, -10, 60), head=(10, 0, 0)); exseq(LON, t, [(0, 'shock'), (tw + 0.5, 'scared')])
        held(PAPER, LON, 'R', (-0.1, -0.05, 0.12), (0, 0, 0))
        camseq(lt, [(c, LINE(lambda: LON.headw() + Vector((0.6, -1.5, 0.0)), lambda: LON.headw() + Vector((0.45, -1.2, -0.02)), HD(LON, -0.1), HD(LON, -0.08), c, d, 54, 52))])

# ===================================================================== S13 two and a half years. the Germans got suspicious. time to go.
WP13 = SB + Vector((0.3, 4.0, 0))
def s13(lt, d):
    t = S0('s13') + lt; L_camp(); tg = TP('then the germans'); tt = TP('it was time')
    a = tg - 0.12 - S0('s13'); b = tt - 0.12 - S0('s13')
    crowd_place(PRIS, ROLL_P[8:], t, lambda k, p: 0, 'droop')
    if lt < a:
        WITP.pose(WP13, 0, t, head=(-10, 0, 0)); WITP.set_expr('neutral')
        for k, o in enumerate(CALS):
            f = clamp((t - S0('s13') - 0.35 * k) / 0.9); ang = t * 2.2 + k * 1.57
            o.location = WP13 + Vector((0.9 * math.cos(ang), -0.5 + 0.5 * math.sin(ang), 1.2 + 0.9 * f)); o.rotation_euler = (math.radians(90), math.radians(20 * math.sin(t * 5 + k)), ang * 0.3); popscale(o, popk(t, S0('s13') + 0.35 * k) * 0.8)
        pop_sign('years', WP13 + Vector((0.0, -0.3, 2.65)), t, TP('two and a half'), 99.0, 0.6)
        camseq(lt, [(0.0, LINE(WP13 + Vector((0.4, -3.4, 1.9)), WP13 + Vector((0.3, -2.8, 1.9)), WP13 + Vector((0, 0, 1.6)), WP13 + Vector((0, 0, 1.7)), 0.0, a, 58, 56))])
    elif lt < b:
        WITP.pose(WP13, 0, t, head=(0, 0, 25)); WITP.set_expr('worried'); sweat(WITP, t)
        GP = WP13 + Vector((0.75, -0.35, 0)); G1.pose(GP, yaw_to(GP, WP13), t, armR=(110, -20, 140), lean=12); G1.set_expr('squint')
        held(MAGN, G1, 'R', (0, 0, 0.08), (0, 0, math.radians(yaw_to(GP, WP13))))
        camseq(lt, [(a, LINE(WP13 + Vector((-0.9, -1.8, 1.7)), WP13 + Vector((-0.7, -1.5, 1.68)), lambda: (WITP.headw() + G1.headw()) * 0.5, lambda: (WITP.headw() + G1.headw()) * 0.5, a, b, 54, 52))])
    else:
        u = smooth((t - tt) / 0.4); WITP.pose(WP13, 0, t, head=(10 * math.sin(clamp((t - tt - 0.3) / 0.5) * math.pi), 0, 0)); WITP.set_expr('smug')
        camseq(lt, [(b, LINE(lambda: WITP.headw() + Vector((0.3, -1.4, 0.0)), lambda: WITP.headw() + Vector((0.2, -1.1, 0.0)), HD(WITP), HD(WITP), b, d, 50, 48))])

# ===================================================================== S14 one night in 1943: the camp bakery, outside the fence
BK = [(WITP, TABLE_D + Vector((-0.55, -0.75, 0))), (JAN, TABLE_D + Vector((0.45, -0.72, 0))), (EDEK, TABLE_D + Vector((1.25, -0.4, 0)))]
def s14(lt, d):
    t = S0('s14') + lt; to = TP('outside'); a = to - 0.12 - S0('s14')
    if lt < a:
        L_bakery()
        for i, (C, p) in enumerate(BK):
            k_ = math.sin(t * 6 + i * 1.3); C.pose(p, yaw_to(p, TABLE_D + Vector((0, 0.1, 0))), t, armL=(75 + 12 * k_, 10, 50), armR=(75 - 12 * k_, -10, 50), lean=10); C.set_expr('neutral' if i else 'think')
        for k, o in enumerate(DOUGHS): o.scale = (0.12 * (1.2 + 0.1 * math.sin(t * 6 + k)), 0.12, 0.12 * (0.6 - 0.05 * math.sin(t * 6 + k)))
        pop_sign('1943', SD + Vector((-1.0, 0.6, 2.35)), t, TP('1943'), 99.0, 0.8)
        camseq(lt, [(0.0, LINE(SD + Vector((1.8, -2.1, 1.9)), SD + Vector((1.2, -1.8, 1.7)), TABLE_D + Vector((0, -0.4, 1.2)), TABLE_D + Vector((-0.2, -0.5, 1.25)), 0.0, a, 58, 54))])
    else:
        L_night()
        camseq(lt, [(a, LINE(SX + Vector((-5.5, -5.5, 4.6)), SX + Vector((-4.6, -4.8, 4.2)), SX + Vector((0.5, 5.0, 1.8)), SX + Vector((0.5, 5.0, 2.0)), a, d, 58, 56))])

# ===================================================================== S15 cut the phone line, opened the back door with a copied key, and ran
def s15(lt, d):
    t = S0('s15') + lt; tc = TP('cut'); to = TP('opened the back'); tk = TP('key'); tr = TP('and ran')
    a = to - 0.12 - S0('s15'); c = tr - 0.12 - S0('s15')
    if lt < c:
        L_bakery()
        if lt < a:
            EP = PHONE_P + Vector((-0.7, -0.45, -1.5)); EDEK.pose(EP, yaw_to(EP, PHONE_P + Vector((0, 0, -1.5))), t, armR=(150, -10, 30), armL=(10, 8, 15)); EDEK.set_expr('squint')
            PLIERS.location = WIRE_CUT + Vector((-0.06, -0.02, 0)); PLIERS.rotation_euler = (0, math.radians(-90), 0)
            if t > tc + 0.1:
                f = min(1.0, (t - tc - 0.1) / 0.4); WIRE_BOT.location = WIRE_CUT + Vector((0, 0, -0.05 * f)); WIRE_BOT.rotation_euler = (math.radians(25 * f), 0, 0)
                burst(WIRE_CUT, t, tc + 0.1, 12, 0.18)
            camseq(lt, [(0.0, LINE(WIRE_CUT + Vector((-0.9, -0.7, -0.15)), WIRE_CUT + Vector((-0.75, -0.55, -0.12)), WIRE_CUT, WIRE_CUT, 0.0, a, 50, 48))])
        else:
            WP = DOOR_P + Vector((1.45, -0.3, 0)); WITP.pose(WP, -90, t, armR=(85, 5, 40), armL=(10, 8, 15), lean=6); WITP.set_expr('squint' if t < tk else 'grin')
            KEY.location = KEYHOLE + Vector((0, -0.03, 0)); KEY.rotation_euler = (0, math.radians(-90 * smooth((t - to - 0.2) / 0.4)), math.radians(90))
            u = smooth((t - tk) / 0.5); DOOR.rotation_euler = (0, 0, math.radians(-100 * u))
            JAN.pose(WP + Vector((-0.25, -0.75, 0)), yaw_to(WP + Vector((-0.25, -0.75, 0)), KEYHOLE), t, head=(0, 0, 0)); JAN.set_expr('worried')
            camseq(lt, [(a, LINE(DOOR_P + Vector((0.1, -1.3, 1.45)), DOOR_P + Vector((-0.3, -2.1, 1.5)), KEYHOLE + Vector((0.3, -0.1, 0.15)), DOOR_P + Vector((0.8, -0.5, 1.2)), a, c, 52, 58))])
    else:
        L_night()
        for i, C in enumerate([WITP, JAN, EDEK]):
            p0 = XDOOR_P + Vector((0.2 * i - 0.2, -0.4, 0)); p1 = SX + Vector((-6.0 + 0.8 * i, -3.5 - 0.6 * i, 0)); u = clamp((t - tr - 0.15 * i) / 1.6)
            C.pose(p0.lerp(p1, u), yaw_to(p0, p1), t, walk=2.4, armL=(60, 10, 60), armR=(60, 10, 60), lean=14); C.set_expr('scream' if i else 'grin')
        camseq(lt, [(c, LINE(SX + Vector((-2.8, -4.6, 1.0)), SX + Vector((-3.6, -5.2, 1.1)), lambda: WITP.headw() + Vector((0, 0, -0.4)), lambda: WITP.headw() + Vector((0, 0, -0.4)), c, d, 58, 60))])

# ===================================================================== S16 he was free. straight back to fighting (Warsaw 1944)
def s16(lt, d):
    t = S0('s16') + lt; tw = TP('and he went'); a = tw - 0.12 - S0('s16')
    if lt < a:
        L_night(); FP = SX + Vector((-6.0, -5.0, 0))
        u = smooth(lt / 0.5); WIT.pose(FP, 0, t, armL=(mix(20, 160, u), 50, 10), armR=(mix(20, 160, u), 50, 10), head=(-15 * u, 0, 0)); WIT.set_expr('laugh')
        burst(WIT.headw() + Vector((0, 0, 0.2)), t, S0('s16') + 0.2, 16, 0.7)
        camseq(lt, [(0.0, LINE(FP + Vector((0.4, -2.2, 0.7)), FP + Vector((0.6, -3.4, 2.4)), HD(WIT), HD(WIT, -0.3), 0.0, a, 56, 60))])
    else:
        L_ruins(); p0 = BARR + Vector((-3.2, -1.0, 0)); p1 = BARR + Vector((-0.2, -0.75, 0)); p, mv = walkpos(p0, p1, t, tw, 0.9)
        WITA.pose(p, yaw_to(p0, p1) if mv else 180, t, walk=2.2 if mv else 0, armR=(80, -10, 60), armL=(80, 10, 60), lean=16 if mv else 6); WITA.set_expr('angry')
        held(RIFLE, WITA, 'R', (0, 0, 0.1), (math.radians(70), 0, math.radians(yaw_to(p0, p1))))
        for k, o in enumerate(FIRE):
            f = (t * 2.0 + k / len(FIRE)) % 1.0; o.location = SF + Vector((3.0 + 0.3 * math.sin(k), 4.0, 0.3 + 1.2 * f)); s = 0.4 * (1 - f) + 0.1; o.scale = (s, s, s)
        puff(SMOKE, SF + Vector((3.0, 4.2, 1.2)), t, 0.6, 2.5, 0.3, 1.2, (0.6, 0, 0))
        camseq(lt, [(a, LINE(lambda: WITA.root.location + Vector((1.7, 2.0, 2.4)), lambda: WITA.root.location + Vector((1.4, 1.7, 2.2)), HD(WITA, -0.15), HD(WITA, -0.15), a, d, 56, 54))])

# ===================================================================== S17 the dark twist: the communists arrest him as a spy
def s17(lt, d):
    t = S0('s17') + lt; ta = TP('after the war'); tr = TP('arrested', 2); tsp = TP('spy')
    a = ta - 0.12 - S0('s17'); L_apt(night=True)
    pw_ = TABLE_W + Vector((-0.95, 0, 0))
    if t < tr - 0.2:
        sit_on(WIT, pw_, 90, t, armL=(70, 10, 60), armR=(70, -10, 60), head=(10 if t < ta + 0.8 else -5, 0, -40 if t > ta + 0.8 else 0)); WIT.set_expr('neutral' if t < ta + 0.8 else 'worried')
        u = smooth((t - ta - 0.6) / 0.4); DOORW.rotation_euler = (0, 0, math.radians(-95 * u))
        CP = DOORW_P + Vector((0.6, 0.45, 0)); p, mv = walkpos(DOORW_P + Vector((-0.6, 0.45, 0)), CP, t, ta + 0.8, 0.8)
        if t > ta + 0.8: COMM.pose(p, yaw_to(p, pw_), t, walk=1.3 if mv else 0); COMM.set_expr('angry')
    else:
        DOORW.rotation_euler = (0, 0, math.radians(-95)); CP = pw_ + Vector((-0.55, -0.45, 0)); u = smooth((t - tr + 0.2) / 0.4)
        WIT.pose(pw_ + Vector((0.0, -0.15, 0)), yaw_to(pw_, CP), t, armL=(mix(70, 20, u), 10, 30), armR=(70, -10, 60), lean=-6); WIT.set_expr('shock')
        COMM.pose(CP, yaw_to(CP, pw_), t, armR=(85, -20, 10), armL=(100, 30, 10) if t > tsp - 0.1 else (20, 10, 15), lean=8); talkflap(COMM, t, 'angry', 'squint')
    camseq(lt, [(0.0, LINE(SW + Vector((0.9, -2.0, 1.4)), SW + Vector((0.6, -1.6, 1.35)), HD(WIT, -0.1), HD(WIT, -0.05), 0.0, a, 56, 50)),
                (a, LINE(SW + Vector((0.8, -2.1, 1.7)), SW + Vector((0.5, -1.8, 1.6)), lambda: (WIT.headw() + DOORW_P + Vector((0.6, 0.45, 1.5))) * 0.5, lambda: (WIT.headw() + COMM.headw()) * 0.5 if COMM.root.location.z > -100 else WIT.headw(), a, d, 60, 56))])

# ===================================================================== S18 tortured for months; in 1948 they executed him (the light goes out)
def s18(lt, d):
    t = S0('s18') + lt; L_prison(); t48 = TP('1948'); te = TP('executed')
    LAMPH.rotation_euler = (math.radians(14 * math.sin(t * 2.2)), math.radians(6 * math.sin(t * 1.7)), 0)
    sit_on(WITJ, CHAIR_G, 0, t, armL=(20, 10, 30), armR=(20, 10, 30), head=(18 if t < te else 30, 0, 0)); exseq(WITJ, t, [(0, 'shiver'), (t48, 'sad'), (te, 'calm')])
    if t < t48:
        CP = CHAIR_G + Vector((0.6, -0.5, 0)); COMM.pose(CP, yaw_to(CP, CHAIR_G), t, armR=(70, -10, 20), lean=14); talkflap(COMM, t, 'angry', 'squint', 5.0)
    pop_sign('1948', CHAIR_G + Vector((-0.9, 0.3, 2.2)), t, t48, 99.0, 0.6)
    if t > te: k = 1 - smooth((t - te) / 0.6); SG_L.data.energy = _E0['sgL'] * k; SG_F.data.energy = _E0['sgF'] * (0.3 + 0.7 * k); _BULB.scale = (0.06 * max(0.02, k),) * 3; charlight(0.38 * (0.35 + 0.65 * k), 9 * k)
    a = R_('s18', '1948', off=-0.15)
    camseq(lt, [(0.0, LINE(CHAIR_G + Vector((-1.3, -1.9, 1.9)), CHAIR_G + Vector((-1.0, -1.6, 1.7)), lambda: (WITJ.headw() + COMM.headw()) * 0.5 if COMM.root.location.z > -100 else WITJ.headw(), HD(WITJ), 0.0, a, 56, 54)),
                (a, LINE(lambda: WITJ.headw() + Vector((-0.3, -1.4, 0.1)), lambda: WITJ.headw() + Vector((-0.2, -1.1, 0.05)), HD(WITJ, -0.05), HD(WITJ, -0.05), a, d, 52, 50))])

# ===================================================================== S19 he told his wife: Auschwitz was just a game compared to this
WFP = SG + Vector((-0.65, 0.2, 0)); WJP = SG + Vector((0.65, 0.2, 0))
def s19(lt, d):
    t = S0('s19') + lt; L_prison(); ta = TP('auschwitz', 2); a = ta - 0.12 - S0('s19')
    WIFE.pose(WFP, 90, t, armR=(85, -5, 40), armL=(30, 10, 60)); WIFE.set_expr('teary')
    WITJ.pose(WJP, -90, t, armL=(85, 5, 40), armR=(10, 8, 15), head=(6, 0, 0)); exseq(WITJ, t, [(0, 'sad'), (TP('told'), 'talk'), (ta, 'calm')])
    if TP('told') < t < ta: talkflap(WITJ, t, 'talk', 'sad', 5.0)
    camseq(lt, [(0.0, LINE(SG + Vector((0.4, -2.3, 1.6)), SG + Vector((0.35, -2.0, 1.55)), SG + Vector((0, 0.2, 1.45)), SG + Vector((0, 0.2, 1.45)), 0.0, a, 56, 52)),
                (a, LINE(lambda: WITJ.headw() + Vector((-0.6, -1.2, 0.08)), lambda: WITJ.headw() + Vector((-0.58, -1.05, 0.06)), HD(WITJ, -0.12), HD(WITJ, -0.12), a, d, 58, 56))])

# ===================================================================== S20 forty years forbidden. today Poland calls him a hero.
NEWS_P = SG + Vector((-1.6, -0.4, 1.5))
def s20(lt, d):
    t = S0('s20') + lt; tt = TP('today'); tf = TP('forbidden'); th = TP('hero'); a = tt - 0.12 - S0('s20')
    if lt < a:
        L_prison(); NEWS.location = NEWS_P; NEWS.rotation_euler = (math.radians(90), 0, 0)
        if t > tf - 0.1: STAMPF.location = NEWS_P + Vector((0, -0.03, 0.2)); STAMPF.rotation_euler = (math.radians(90), math.radians(-12), 0); k = mix(2.2, 1.0, smooth((t - tf + 0.1) / 0.2)); STAMPF.scale = (k, k, k)
        pop_sign('40', NEWS_P + Vector((0, -0.1, 0.78)), t, TP('forty'), 99.0, 0.5)
        camseq(lt, [(0.0, LINE(NEWS_P + Vector((0.15, -1.8, 0.1)), NEWS_P + Vector((0.0, -1.5, 0.15)), NEWS_P + Vector((0, 0, 0.1)), NEWS_P + Vector((0, 0, 0.15)), 0.0, a, 54, 52))])
    else:
        L_memorial(); KP = SH + Vector((-0.5, 0.6, 0)); KID.pose(KP, 180, t, armR=(105, 45, 145) if t > tt + 0.5 else (10, 8, 15)); KID.set_expr('happy')
        crowd_place(CIV, [SH + Vector((x, y, 0)) for x, y in [(-2.2, 0.3), (2.0, 0.4), (-1.4, -0.4), (1.3, -0.3), (-2.8, 1.2), (2.7, 1.3)]], t, lambda k, p: 180, 'salute' if t > th - 0.3 else 'idle')
        pop_sign('hero', PORT_P + Vector((0, -0.2, 1.1)), t, th, 99.0, 0.7)
        camseq(lt, [(a, LINE(SH + Vector((0.6, -2.4, 0.8)), SH + Vector((0.2, -1.4, 2.2)), lambda: KID.headw(), PORT_P + Vector((0, 0, 0.1)), a, d, 58, 50))])

PLAN = [('s01', s01, 0.0), ('s02', s02, TP('his name') - 0.12), ('s03', s03, TP('the germans had') - 0.12), ('s04', s04, TP('so witold') - 0.12),
        ('s05', s05, TP('one morning') - 0.12), ('s06', s06, TP('witold walked') - 0.12), ('s07', s07, TP('two days') - 0.12), ('s08', s08, TP('prisoner number') - 0.12),
        ('s09', s09, TP('it was worse') - 0.12), ('s10', s10, TP("but witold") - 0.12), ('s11', s11, TP('he built') - 0.12), ('s12', s12, TP('and he wrote') - 0.12),
        ('s13', s13, TP('he stayed') - 0.12), ('s14', s14, TP('one night') - 0.12), ('s15', s15, TP('they cut') - 0.12), ('s16', s16, TP('he was free') - 0.12),
        ('s17', s17, TP("but here's") - 0.12), ('s18', s18, TP('they tortured') - 0.12), ('s19', s19, TP('before he died') - 0.12), ('s20', s20, TP('for forty') - 0.12)]
for i, (n, fn, t0) in enumerate(PLAN):
    t1 = PLAN[i + 1][2] if i + 1 < len(PLAN) else END
    def _wrap(fn):
        def g(lt, d): SIGNQ.clear(); fn(lt, d); sign_flush()
        return g
    _SH[n] = t0; shot(n, t0, t1, _wrap(fn))
