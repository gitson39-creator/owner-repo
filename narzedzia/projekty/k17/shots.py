# ===================================================================== K17 JULIANE — 20 scenes (appended after shots_base.py)
def R_(sc, ph, n=1, off=0.0): return TP(ph, n) + off - S0(sc)
# keep the camera inside the current set (orbits + whips must never leave the room)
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
for r_ in [C.root for C in ALLC] + [c['root'] for c in CROWD]:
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
def kof(C): return C.root.scale.x
def mouthw(C, yaw): k = kof(C); return C.headw() + fv(yaw) * C.R * k * 1.05 + Vector((0, 0, -C.R * k * 0.32))
def aim(o, tip, away, L=0.27):
    d = Vector(away).normalized(); o.location = Vector(tip) + d * L; o.rotation_euler = (-d).to_track_quat('Z', 'Y').to_euler()
def sweat(C, t):
    h = C.headw(); R = C.R * kof(C)
    for k, o in enumerate(SWEAT[:4]):
        ph = (t * 1.3 + k * 0.25) % 1.0; s = -1 if k % 2 else 1
        o.location = h + Vector((s * R * 0.95, -R * 0.3, R * (0.5 - 1.1 * ph)))
def stars(C, t):
    h = C.headw(); R = C.R * kof(C)
    for k, o in enumerate(STARS):
        a = t * 4 + k * 2 * math.pi / 6; o.location = h + Vector((R * 1.3 * math.cos(a), R * 1.3 * math.sin(a), R * 1.25))
def sparks(c, t, r0=0.15, n=16, up=0.4):
    for k, o in enumerate(SPARK[:n]):
        a_ = k * 0.39 + t * 1.5; r = r0 + 0.25 * ((t * 1.8 + k * 0.1) % 1.0)
        o.location = Vector(c) + Vector((r * math.cos(a_), r * math.sin(a_) * 0.4 - 0.1, -0.05 + up * ((t * 1.6 + k * 0.13) % 1.0)))
def burst(c, t, t0, n=16, r=0.6):
    """one-shot sparkle ring at t0 (0.5 s)"""
    f = (t - t0) / 0.5
    if not 0 <= f <= 1: return
    for k, o in enumerate(SPARK[:n]):
        a_ = k * 2 * math.pi / n; rr = r * ease_out(f); o.location = Vector(c) + Vector((rr * math.cos(a_), -0.1, rr * math.sin(a_))); s = 0.045 * (1 - f); o.scale = (s, s, s)
def confetti(c, t, n=40, r=3.0, top=4.0):
    for k, o in enumerate(CONF[:n]):
        f = (t * 0.5 + k / n) % 1.0; o.location = Vector(c) + Vector((r * (((k * 0.37) % 1.0) - 0.5) * 2, -1.0 + 2.0 * ((k * 0.61) % 1.0), top * (1 - f))); o.rotation_euler = (t * 5 + k, t * 3, k)
def puff(objs, src, t, rate=1.2, rise=1.2, r0=0.05, r1=0.25, drift=(0.2, 0, 0)):
    for k, o in enumerate(objs):
        f = (t * rate + k / len(objs)) % 1.0; o.location = Vector(src) + Vector(drift) * f + Vector((0.08 * math.sin(k * 2.1 + t), 0, rise * f)); s = r0 + (r1 - r0) * f; o.scale = (s, s, s)
def held(o, C, side='R', off=(0, 0, 0.05), rot=None):
    o.location = hand(C, side) + Vector(off)
    if rot is not None: o.rotation_euler = rot
def talkflap(C, t, base='talk', alt='neutral', rate=6.5): C.set_expr(base if int(t * rate) % 2 == 0 else alt)
def chew(C, t, rate=6.0, a='content', b='grin'): C.set_expr(a if int(t * rate) % 2 == 0 else b)
def walkpos(p0, p1, t, t0, dur):
    u = clamp((t - t0) / dur); return Vector(p0).lerp(Vector(p1), u), (0.0 < u < 1.0)
def popk(t, t0, dur=0.3): return back(clamp((t - t0) / dur)) if t >= t0 else 0.0
def popscale(o, k, base=(1, 1, 1)): o.scale = tuple(max(1e-4, b * k) for b in base)
def stand(C, p, yaw, t, **kw): C.pose(p, yaw, t, **kw)
# ===================================================================== K17 lights / state
def L_cabin(): setbox(SA, 1.55, 6.8, 0.4, 2.15); sky('#FFF0D8', '#FFE0B0', 1.0, 0.3, 0.0); only_lights(['saL', 'saF']); charlight(0.42, 10)
def L_storm(): BOX[0] = None; sky('#5A4A7A', '#1E1430', 1.0, 0.35, 1.6, '#C8C0FF', 30, -40); only_lights(['sbFl']); charlight(0.40, 9)
def L_fall(): BOX[0] = None; sky('#DDEEFF', '#4F9FE8', 1.0, 0.45, 3.6, '#FFF4E0', 55, -25, ('#FFFFFF', 0.6)); only_lights([]); charlight(0.34, 8)
def L_jungle(): BOX[0] = None; sky('#D8F0C0', '#6FB0C8', 1.0, 0.42, 3.0, '#FFF0C8', 62, -30); only_lights([]); charlight(0.36, 9)
def L_dusk(): BOX[0] = None; sky('#F8C890', '#B86A6A', 1.0, 0.4, 2.4, '#FFB070', 20, -30); only_lights([]); charlight(0.38, 10)
def L_hut(): setbox(SD, 2.8, 2.3, 0.4, 2.8); sky('#FFE0B0', '#FFB870', 1.0, 0.3, 0.0); only_lights(['sdL', 'sdF']); charlight(0.42, 11)
def L_hosp(): setbox(SH, 2.8, 2.3, 0.4, 2.8); sky('#F4F8FF', '#DDEEFF', 1.0, 0.3, 0.0); only_lights(['shL', 'shF']); charlight(0.42, 10)
AERIAL = bpy.data.objects['aerial']; AER0 = AERIAL.location.copy()
BLANK0 = BLANKET.location.copy()
BELT = rbox('belt', (0.44, 0.05, 0.05), (0, -0.14, 0.6), hexm('beltm', '#3A3A44', 0.5, 0.1), SEATROW, bev=0.01)
rbox('buckle', (0.08, 0.06, 0.06), (0, -0.15, 0.6), METAL, SEATROW, bev=0.01)
def wins(storm):
    for w in WINS: w.data.materials[0] = WIN_M[1 if storm else 0]
def pre_all(t):
    DUSTT[0] = t; hide_all()
    for o in SPARK: o.scale = (0.03, 0.03, 0.03)
    for pr in PROPS_: pr.rotation_euler = (0, 0, 0)
    JUL.root.parent = None
    for o in JUL_GL: o.hide_render = False
    JUL_FOOT[1].data.materials[0] = JUL_SHOE; CUT.hide_render = True
    for C in ALLC: C.set_expr('neutral')
    PLANE.location = SB; PLANE.rotation_euler = (0, 0, 0)
    for o in (PLANE_F, PLANE_B): o.location = (0, 0, 0); o.rotation_euler = (0, 0, 0)
    SEATROW.rotation_euler = (0, 0, 0); AERIAL.location = AER0; BLANKET.location = BLANK0; wins(False)
    for o in CAILIDS: o.scale = (1, 1, 0.5)
    for w in WORMS: w.scale = (1, 1, 1); w.rotation_euler = (0, 0, 0)
    SA_L.data.energy = _E0['saL']
    if _crowd_head is not None: set_face(_crowd_head, 'happy')
def sit_on(C, p, yaw, t, top=0.45, **kw): C.pose(p, yaw, t, sit=1.0, jump=top + 0.04 - 0.0945 * C.H, **kw)
def sit_ground(C, p, yaw, t, top=0.0, **kw):
    C.pose(p, yaw, t, sit=1.0, jump=top + 0.13 - 0.0945 * C.H, legL=kw.pop('legL', (0, -90)), legR=kw.pop('legR', (0, -90)), **kw)
def face_cam(o, p, k=1.0, base=(1, 1, 1)):
    p = Vector(p); c = CAM.location; o.location = p; o.rotation_euler = (math.radians(90), 0, math.atan2(c.x - p.x, -(c.y - p.y))); popscale(o, k, base)
SIGNQ = []
def pop_sign(name, p, t, t0, t1=99.0, s=1.0):
    if t0 <= t < t1: SIGNQ.append((name, Vector(p), popk(t, t0) * s))
def sign_flush():
    for name, p, k in SIGNQ: face_cam(POPS[name], p, k)
    SIGNQ.clear()
def jul_in_seat(t, ex='scared', arms=None, kick=0.0):
    """Juliane strapped in the middle seat of the falling row (row = SEATROW)"""
    JUL.root.parent = SEATROW; JUL.root.matrix_parent_inverse.identity()
    a = arms or ((150 + 15 * math.sin(t * 13), 35, 20), (150 + 15 * math.sin(t * 11 + 1), 35, 20))
    sit_on(JUL, (0, 0.08, 0), 0, t, armL=a[0], armR=a[1], legL=(25 * math.sin(t * 9) * kick, 0), legR=(-25 * math.sin(t * 9) * kick, 0), head=(-10, 0, 0))
    JUL.set_expr(ex)
def plane_x(t): return SB + Vector((-14 + 9.0 * (t - TP('half an hour')), 0, 0.35 * math.sin(t * 1.7)))
def fly_plane(t, shake_=0.0):
    PLANE.location = plane_x(t); PLANE.rotation_euler = (math.radians(4 * math.sin(t * 1.3) + shake_ * 6 * math.sin(t * 23)), math.radians(shake_ * 3 * math.sin(t * 17)), 0)
    for pr in PROPS_: pr.rotation_euler = (t * 45, 0, 0)
def wingtip(): bpy.context.view_layer.update(); return WING_L.matrix_world @ Vector((0.2, 4.4, 0.1))
def gapw(): bpy.context.view_layer.update(); return PLANE.matrix_world @ Vector((-1.4, 0, 0))
def flicker(t, t0, dur=0.6): return 1.0 if t0 <= t < t0 + dur and int((t - t0) * 22) % 3 != 1 else 0.0
def cabin_people(t, scared=0.0):
    crowd_place(PASS_PTS, t, lambda k, p: 0, scared=scared)
    if _crowd_head is not None: set_face(_crowd_head, 'scared' if scared > 0 else 'happy')
def jul_mom_cabin(t, jex, mex, ja=None, ma=None, look_win=0.0, shake_=0.0):
    sh_ = shake_ * 0.02 * math.sin(t * 31)
    sit_on(JUL, JSEAT + Vector((sh_, 0.08, 0)), 0, t, armL=ja[0] if ja else (30, 10, 70), armR=ja[1] if ja else (30, 10, 70), head=(0, 0, -50 * look_win)); JUL.set_expr(jex)
    sit_on(MOM, MSEAT + Vector((sh_, 0.08, 0)), 0, t, armL=ma[0] if ma else (30, 10, 70), armR=ma[1] if ma else (30, 10, 70), head=(0, 0, -20 * look_win)); MOM.set_expr(mex)
def flies(c, t, r=0.18, n=7):
    for k, f in enumerate(FLIES[:n]):
        a = t * (5 + k * 0.7) + k * 0.9; f.location = Vector(c) + Vector((r * math.cos(a), r * math.sin(a) * 0.8, 0.06 * math.sin(a * 3 + k))); f.rotation_euler = (0, 0, a + 1.57)
def worms_on_cut(t, n=8, out=0.0, t_out=None):
    """little worms wiggling on the cut; out>0 -> they fly off one by one (t_out = start time)"""
    bpy.context.view_layer.update(); M = CUT.matrix_world
    for k, w in enumerate(WORMS[:n]):
        base = M @ Vector(((k % 2 - 0.5) * 0.03, -0.02, -0.06 + 0.017 * k))
        if t_out is not None and t > t_out + 0.12 * k:
            f = min(1.0, (t - t_out - 0.12 * k) / 0.6); w.location = base + Vector((0.5 * f * math.cos(k * 1.9), -0.4 * f, 1.0 * f - 1.6 * f * f)); w.rotation_euler = (t * 12, k, t * 9)
            if f >= 1.0: w.location = PARK
        else:
            w.location = base; w.rotation_euler = (math.radians(80 + 25 * math.sin(t * 14 + k)), 0, math.radians(30 * math.sin(t * 11 + k * 2)))

# ===================================================================== S01 Christmas Eve 1971: Juliane and her mom on the plane
def s01(lt, d):
    t = S0('s01') + lt; L_cabin(); tj = TP('juliane'); tm = TP('with her mom')
    cabin_people(t)
    jul_mom_cabin(t, 'happy' if t < tm else 'laugh', 'happy', ja=((40, 10, 80), (90, 20, 100) if t > TP('amazon') - 0.3 else (30, 10, 70)), ma=((30, 10, 70), (80, -40, 60) if t > tm else (30, 10, 70)), look_win=1.0 if TP('plane') < t < tm else 0.0)
    pop_sign('1971', SA + Vector((-1.3, JROW_Y + 0.35, 1.95)), t, TP('1971'), tj, 0.75)
    a = R_('s01', 'juliane', off=-0.12); b = R_('s01', 'with her mom', off=-0.12)
    camseq(lt, [(0.0, LINE(SA + Vector((0.2, JROW_Y - 5.5, 1.9)), SA + Vector((-0.1, JROW_Y - 2.4, 1.6)), SA + Vector((-0.8, JROW_Y + 1, 1.3)), SA + Vector((-1.2, JROW_Y, 1.25)), 0.0, a, 60, 54)),
                (a, LINE(SA + Vector((-0.55, JROW_Y - 1.7, 1.55)), SA + Vector((-0.75, JROW_Y - 1.45, 1.5)), HD(JUL, -0.1), HD(JUL, -0.1), a, b, 58, 54)),
                (b, LINE(SA + Vector((-0.1, JROW_Y - 1.05, 1.5)), SA + Vector((0.0, JROW_Y - 0.9, 1.45)), lambda: (JUL.headw() + MOM.headw()) * 0.5, lambda: (JUL.headw() + MOM.headw()) * 0.5, b, d, 58, 54))])

# ===================================================================== S02 half an hour later: into a giant storm (outside -> cabin shaking)
def s02(lt, d):
    t = S0('s02') + lt; tg = TP('a giant'); inside = t >= tg - 0.04
    if not inside:
        L_storm(); fly_plane(t, 0.3); SB_FLASH.data.energy = 2500 * flicker(t, TP('flew'), 0.4)
        camseq(lt, [(0.0, LINE(lambda: PLANE.location + Vector((-9, -10, 3.0)), lambda: PLANE.location + Vector((-2, -8.5, 1.2)), lambda: PLANE.location, lambda: PLANE.location + Vector((1.5, 0, 0)), 0.0, tg - S0('s02'), 52, 48))])
    else:
        L_cabin(); wins(True); cabin_people(t, 1.0); SA_L.data.energy = _E0['saL'] * (0.35 + 0.65 * (int(t * 9) % 3 != 0))
        jul_mom_cabin(t, 'scared', 'worried', ja=((150, 30, 30), (150, 30, 30)), ma=((60, -30, 80), (60, -30, 80)), shake_=1.0)
        camseq(lt, [(0.0, LINE(SA + Vector((0.1, JROW_Y - 1.5, 1.6)), SA + Vector((0.0, JROW_Y - 1.1, 1.5)), lambda: (JUL.headw() + MOM.headw()) * 0.5, lambda: (JUL.headw() + MOM.headw()) * 0.5, 0.0, d, 60, 56))])
        shake(0.035, t, 15)

# ===================================================================== S03 and lightning hit the wing
def s03(lt, d):
    t = S0('s03') + lt; L_storm(); th = TP('hit'); tl = TP('lightning')
    fly_plane(t, 0.6 if t > th else 0.2); w = wingtip()
    if tl - 0.05 <= t < th + 0.35 and flicker(t, tl - 0.05, th + 0.4 - tl):
        BOLT.location = w; BOLT.rotation_euler = (0, math.radians(8), 0); SB_FLASH.data.energy = 4000
        for k, o in enumerate(FLASH): o.location = w + Vector((0, 0, 0.2 * k)); s = 0.6 + 0.4 * k; o.scale = (s, s, s)
    if t > th:
        for k, o in enumerate(FIRE):
            f = (t * 2.0 + k / len(FIRE)) % 1.0; o.location = w + Vector((-1.2 * f - 0.3, -0.4 + 0.08 * k % 0.5, 0.2 + 0.5 * f)); s = 0.35 * (1 - f) + 0.08; o.scale = (s, s, s)
        puff(SMOKE, w + Vector((-0.6, -0.4, 0.3)), t, 1.4, 0.6, 0.2, 0.7, (-4.0, 0, 0))
    camseq(lt, [(0.0, LINE(lambda: wingtip() + Vector((-4.0, 3.2, 2.2)), lambda: wingtip() + Vector((-3.0, 2.4, 1.6)), lambda: wingtip() + Vector((-1.5, -2.0, 0.6)), lambda: wingtip(), 0.0, d, 58, 50))])
    if t > th: shake(0.06, t, 18)

# ===================================================================== S04 the plane broke apart in the sky
def s04(lt, d):
    t = S0('s04') + lt; L_storm(); tb = TP('broke'); u = smooth((t - tb + 0.05) / 0.9)
    fly_plane(t, 0.8); SB_FLASH.data.energy = 3000 * flicker(t, tb, 0.35)
    PLANE_B.location = (-3.2 * u, -0.6 * u, -2.4 * u); PLANE_B.rotation_euler = (math.radians(30 * u), math.radians(-35 * u), math.radians(20 * u))
    PLANE_F.rotation_euler = (math.radians(-10 * u), math.radians(18 * u), 0); PLANE_F.location = (0.8 * u, 0, -0.6 * u)
    g = gapw()
    if t > tb:
        for k, o in enumerate(DEBRIS):
            f = min(1.0, (t - tb) / 1.2); a = k * 2.4; o.location = g + Vector((-1.5 * f + 2.5 * f * math.cos(a), 2.5 * f * math.sin(a), 1.5 * f - 3.0 * f * f)); o.rotation_euler = (t * 7 + k, t * 5, k)
        puff(SMOKE, g, t, 1.2, 1.0, 0.3, 1.2, (-3.0, 0, 0.5))
        for k, o in enumerate(FIRE):
            f = (t * 2.2 + k / len(FIRE)) % 1.0; o.location = g + Vector((-0.8 * f, 0.6 * math.sin(k), 0.4 * math.cos(k) + 0.6 * f)); s = 0.5 * (1 - f) + 0.1; o.scale = (s, s, s)
    if t > TP('sky') - 0.2:
        f = t - TP('sky') + 0.2; SEATROW.location = g + Vector((-0.6 * f, -0.4 * f, -2.6 * f * f - 0.4)); SEATROW.rotation_euler = (t * 3, t * 2, t)
        jul_in_seat(t, 'scream')
    camseq(lt, [(0.0, LINE(lambda: PLANE.location + Vector((2.0, -17, 4.5)), lambda: PLANE.location + Vector((0.5, -14, 2.0)), lambda: PLANE.location + Vector((0.4, 0, 0)), lambda: PLANE.location + Vector((-1.0, 0, -1.4)), 0.0, d, 54, 58))])
    if t > tb: shake(0.08, t, 16)

# ===================================================================== S05 strapped to her seat, 3 km above the jungle
def fall_clouds(t, speed=14.0, r0=4.0, r1=14.0):
    for k, e in enumerate(FCLOUDS):
        rd = random.Random(k); a = rd.uniform(0, 6.28); rr = rd.uniform(r0, r1)
        e.location = SF2 + Vector((rr * math.cos(a), rr * math.sin(a), -24 + ((t * speed + k * 3.4) % 44))); s = rd.uniform(0.8, 1.6); e.scale = (s, s, s)
def seat_c(): return SEATROW.location + Vector((0, 0, 0.9))
def s05(lt, d):
    t = S0('s05') + lt; L_fall(); t3 = TP('three'); u = (t - S0('s05')) / 7.2
    AERIAL.location = AER0 + Vector((0, 0, 30 * u)); fall_clouds(t)
    SEATROW.location = SF2; SEATROW.rotation_euler = (math.radians(12 * math.sin(t * 1.3)), math.radians(10 * math.sin(t * 0.9)), t * 0.7)
    jul_in_seat(t, 'scared' if t < t3 else 'scream', kick=1.0)
    for o in JUL_GL: o.hide_render = True
    a = R_('s05', 'three', off=-0.12)
    camseq(lt, [(0.0, ORBIT(seat_c, 2.6, -20, 16, 0.2, 56, 0.05, rmin=1.6)),
                (a, LINE(lambda: seat_c() + Vector((0.6, -3.6, 1.8)), lambda: seat_c() + Vector((1.2, -6.8, 4.6)), seat_c, lambda: seat_c() + Vector((0, 0, -3.0)), a, d, 58, 64))])
    pop_sign('3km', SEATROW.location + Vector((0, 0, 2.2)), t, t3)

# ===================================================================== S06 she fell. and fell. her seat spun like a helicopter
def s06(lt, d):
    t = S0('s06') + lt; L_fall(); ts = TP('spun'); u = (t - S0('s05')) / 7.2
    AERIAL.location = AER0 + Vector((0, 0, 30 * min(u, 1.0) + 8 * max(0.0, u - 1.0))); fall_clouds(t, 18.0)
    spin = t * 0.9 + (0.0 if t < ts else (t - ts) * 9.0 + 2.0 * (t - ts) ** 2)
    SEATROW.location = SF2; SEATROW.rotation_euler = (math.radians(10 * math.sin(t * 1.5)), math.radians(8 * math.sin(t * 1.1)), spin)
    jul_in_seat(t, 'scream' if t < ts else 'dizzy', kick=1.0)
    for o in JUL_GL: o.hide_render = True
    a = R_('s06', 'and fell', off=-0.12); b = R_('s06', 'her seat', 2, off=-0.12)
    camseq(lt, [(0.0, LINE(lambda: seat_c() + Vector((0.8, -1.6, -3.2)), lambda: seat_c() + Vector((0.4, -1.4, -2.6)), seat_c, seat_c, 0.0, a, 62, 60)),
                (a, LINE(lambda: seat_c() + Vector((0.5, -0.6, 4.5)), lambda: seat_c() + Vector((0.3, -0.5, 3.6)), lambda: seat_c() + Vector((0, 0, -6)), lambda: seat_c() + Vector((0, 0, -5)), a, b, 60, 62)),
                (b, ORBIT(seat_c, 3.0, 10, -30, 0.35, 58, 0.04, b, rmin=1.8))])

# ===================================================================== S07 then the trees caught her
def s07(lt, d):
    t = S0('s07') + lt; L_jungle(); tc = TP('caught')
    z = 17.0 - 6.5 * (t - S0('s07')) / max(0.1, tc - S0('s07')) if t < tc else 10.5 - 0.5 * ease_out((t - tc) / 0.7)
    SEATROW.location = CRASH + Vector((0, 0, z)); SEATROW.rotation_euler = (math.radians(15 * math.sin(t * 5)), 0, t * 6 if t < tc else tc * 6 + (t - tc) * 1.5)
    jul_in_seat(t, 'scream' if t < tc else 'shock', kick=1.0 if t < tc else 0.3)
    for o in JUL_GL: o.hide_render = True
    if t > tc - 0.05:
        for k, o in enumerate(LEAVES):
            f = min(1.0, (t - tc + 0.05) / 1.0); a = k * 2.1; o.location = CRASH + Vector((2.2 * f * math.cos(a), 2.2 * f * math.sin(a), 10.5 + 1.6 * f - 3.0 * f * f + 0.3 * (k % 3))); o.rotation_euler = (t * 6 + k, t * 4, k)
    camseq(lt, [(0.0, LINE(CRASH + Vector((3.4, -6.4, 13.6)), CRASH + Vector((2.6, -5.6, 12.0)), lambda: SEATROW.location + Vector((0, 0, 0.6)), lambda: SEATROW.location + Vector((0, 0, 0.6)), 0.0, d, 60, 58))])
    if t > tc: shake(0.05, t, 15)

# ===================================================================== S08 woke up on the jungle floor: collarbone, cut, one shoe, no glasses
JWAKE = CRASH + Vector((-0.4, -0.5, 0)); JYAW = -25
def s08(lt, d):
    t = S0('s08') + lt; L_jungle(); tw = TP('woke'); tbc = TP('broken'); tcu = TP('deep'); tsh = TP('one shoe'); tng = TP('no glasses')
    SEATROW.location = CRASH + Vector((1.0, 0.6, 0.3)); SEATROW.rotation_euler = (math.radians(-75), 0, math.radians(30))
    for o in JUL_GL: o.hide_render = True
    BROKEN_GL.location = JWAKE + Vector((0.55, -0.55, 0.0)); BROKEN_GL.rotation_euler = (0, 0, 0.6)
    CUT.hide_render = False; JUL_FOOT[1].data.materials[0] = JUL_SKIN
    if t < tw + 0.35:
        JUL.pose(JWAKE + Vector((0, 0, 0.24)), JYAW, t, lie=1.0, armL=(10, 40, 10), armR=(10, 40, 10)); JUL.set_expr('sleep' if t < tw + 0.1 else 'dizzy')
    else:
        arm_l = (60, 10, 80) if tcu - 0.1 < t < tsh else (-30, 25, 10); arm_r = (95, -45, 120) if tbc - 0.1 < t < tcu else (-30, 25, 10)
        if t > tng - 0.1: arm_r = (120, -10, 140)
        sit_ground(JUL, JWAKE, JYAW, t, armL=arm_l, armR=arm_r, head=(10 if tsh < t < tng else -5, 0, 0), lean=-8)
        exseq(JUL, t, [(0, 'dizzy'), (tbc - 0.1, 'shiver'), (tcu - 0.1, 'scared'), (tsh, 'worried'), (tng - 0.1, 'squint')])
    if tbc - 0.05 <= t < tcu: bpy.context.view_layer.update(); burst(JUL.neck.matrix_world.translation + Vector((0.08, -0.12, 0.0)), t, tbc - 0.05, 10, 0.25)
    a = R_('s08', 'broken', off=-0.12); b = R_('s08', 'deep', off=-0.12); c = R_('s08', 'one shoe', off=-0.12); e = R_('s08', 'no glasses', off=-0.12)
    def neckw(): bpy.context.view_layer.update(); return JUL.neck.matrix_world.translation.copy()
    def cutw(): bpy.context.view_layer.update(); return CUT.matrix_world.translation.copy()
    def footw(): bpy.context.view_layer.update(); return JUL_FOOT[1].matrix_world.translation.copy()
    camseq(lt, [(0.0, LINE(lambda: JUL.headw() + Vector((0.6, -1.6, 4.4)), lambda: JUL.headw() + Vector((0.4, -1.1, 1.9)), lambda: JUL.headw() + Vector((0, 0.3, -0.1)), lambda: JUL.headw() + Vector((0, 0.25, -0.05)), 0.0, a, 60, 56)),
                (a, LINE(lambda: neckw() + Vector((0.5, -1.3, 0.4)), lambda: neckw() + Vector((0.4, -1.1, 0.3)), neckw, neckw, a, b, 54, 50)),
                (b, LINE(lambda: cutw() + Vector((-0.2, -0.8, 0.25)), lambda: cutw() + Vector((-0.15, -0.65, 0.2)), cutw, cutw, b, c, 50, 46)),
                (c, LINE(lambda: footw() + Vector((-0.6, -1.5, 0.6)), lambda: footw() + Vector((-0.5, -1.3, 0.55)), lambda: footw() + Vector((0, 0, 0.15)), lambda: footw() + Vector((0, 0, 0.15)), c, e, 52, 50)),
                (e, LINE(lambda: JUL.headw() + Vector((0.3, -1.2, 0.1)), lambda: JUL.headw() + Vector((0.2, -1.0, 0.05)), HD(JUL), HD(JUL), e, d, 50, 48))])

# ===================================================================== S09 she called for her mom. nobody answered.
JCALL = CRASH + Vector((-0.6, -1.4, 0))
def s09(lt, d):
    t = S0('s09') + lt; L_jungle(); tn = TP('nobody')
    for o in JUL_GL: o.hide_render = True
    CUT.hide_render = False; JUL_FOOT[1].data.materials[0] = JUL_SKIN
    SEATROW.location = CRASH + Vector((1.0, 0.6, 0.3)); SEATROW.rotation_euler = (math.radians(-75), 0, math.radians(30))
    if t < tn:
        JUL.pose(JCALL, -15, t, armL=(120, -25, 125), armR=(120, -25, 125), head=(-12, 0, 0), lean=-4); JUL.set_expr('scream')
    else:
        JUL.pose(JCALL, -15, t, armL=(5, 8, 10), armR=(5, 8, 10), head=(14, 0, 0)); JUL.set_expr('teary')
    camseq(lt, [(0.0, LINE(JCALL + Vector((0.4, -1.8, 1.6)), JCALL + Vector((1.2, -6.5, 7.5)), HD(JUL), lambda: JUL.headw() + Vector((0, 0, -0.6)), 0.0, d, 54, 62))])

# ===================================================================== S10 but Juliane had a secret: her parents were jungle scientists (flashback hut)
DADP = SD + Vector((1.6, 1.5, 0)); KIDP = SD + Vector((0.2, 1.0, 0)); MOMP = SD + Vector((-2.2, 0.0, 0))
def hut_family(t, point=False, nod=False):
    DAD.pose(DADP, yaw_to(DADP, MAPB_P) if point else -30, t, armR=(100, 30, 10) if point else (20, 10, 20), armL=(20, 10, 20)); DAD.set_expr('happy' if not point else 'grin')
    KID.pose(KIDP, 20, t, armL=(20, 10, 20), armR=(20, 10, 20), head=((-15 + 15 * math.sin(t * 9)) if nod else -15, 0, 0)); KID.set_expr('happy')
    MOM.pose(MOMP, -90, t, armL=(100, 0, 140), armR=(100, 0, 140)); MOM.set_expr('smug'); held(BINOC, MOM, 'R', (0.03, 0, 0.06), (0, 0, math.radians(90)))
def s10(lt, d):
    t = S0('s10') + lt; tp = TP('her parents'); tr = TP('her dad')
    if t < tp - 0.04:
        L_jungle(); CUT.hide_render = False; JUL_FOOT[1].data.materials[0] = JUL_SKIN
        for o in JUL_GL: o.hide_render = True
        JUL.pose(JCALL, -15, t, armL=(5, 8, 10), armR=(60, -20, 140) if t < TP('secret') else (5, 8, 10), head=(0, 0, 0)); exseq(JUL, t, [(0, 'teary'), (TP('secret'), 'smug')])
        camseq(lt, [(0.0, ORBIT(HD(JUL), 1.3, 20, -10, 0.05, 50, 0.08, rmin=1.0))])
    else:
        L_hut(); hut_family(t, point=t > tr, nod=t > tr + 0.4)
        a = tp - S0('s10'); b = R_('s10', 'her dad', off=-0.12)
        camseq(lt, [(a, LINE(SD + Vector((-1.8, -2.0, 1.8)), SD + Vector((-0.8, -2.0, 1.7)), MOMP + Vector((0, 0, 1.4)), SD + Vector((0.3, 1.0, 1.2)), a, b, 62, 60)),
                    (b, LINE(SD + Vector((0.6, -1.6, 1.5)), SD + Vector((0.8, -1.2, 1.45)), lambda: (DAD.headw() + KID.headw()) * 0.5, lambda: (DAD.headw() + KID.headw()) * 0.5, b, d, 58, 54))])

# ===================================================================== S11 if you are lost, find water. water leads to people. (the map)
def mpt(x, z): return MAPB_P + Vector((x, -0.02, z))
def s11(lt, d):
    t = S0('s11') + lt; L_hut(); hut_family(t, point=True, nod=t > TP('people'))
    a = R_('s11', 'find water', off=-0.12); b = R_('s11', 'water leads', off=-0.12)
    camseq(lt, [(0.0, LINE(mpt(-0.6, -0.3) + Vector((0, -1.3, 0.1)), mpt(-0.5, -0.25) + Vector((0, -1.1, 0.1)), mpt(-0.68, -0.45), mpt(-0.6, -0.4), 0.0, a, 54, 50)),
                (a, LINE(mpt(-0.35, 0.3) + Vector((0, -1.2, 0)), mpt(-0.3, 0.3) + Vector((0, -1.05, 0)), mpt(-0.37, 0.36), mpt(-0.3, 0.3), a, b, 52, 50)),
                (b, LINE(mpt(-0.4, -0.3) + Vector((0, -1.5, 0.1)), mpt(0.6, 0.15) + Vector((0, -1.5, 0.1)), mpt(-0.4, -0.3), mpt(0.65, 0.16), b, d, 54, 52))])

# ===================================================================== S12 she found a tiny stream and followed it
J12A = SE + Vector((-7.0, -3.4, 0)); J12B = SE + Vector((-6.4, -1.3, 0)); J12C = SE + Vector((-5.8, 0.0, -0.3))
def jungle_girl(): CUT.hide_render = False; JUL_FOOT[1].data.materials[0] = JUL_SKIN; [setattr(o, 'hide_render', True) for o in JUL_GL]
def s12(lt, d):
    t = S0('s12') + lt; L_jungle(); jungle_girl(); tt = TP('tiny'); tf = TP('followed')
    if t < tt:
        p, mv = walkpos(J12A, J12B, t, S0('s12'), tt - S0('s12')); JUL.pose(p, yaw_to(J12A, J12B), t, walk=1.4 if mv else 0, armL=(20, 10, 20), armR=(20, 10, 20)); JUL.set_expr('worried')
    elif t < tf:
        JUL.pose(J12B, 180, t, armL=(30, 20, 30), armR=(30, 20, 30), head=(12, 0, 0)); JUL.set_expr('happy')
    else:
        p, mv = walkpos(J12B, J12C, t, tf, 0.6); JUL.pose(p, mix(180, 90, smooth((t - tf) / 0.5)), t, walk=1.4, armL=(20, 10, 20), armR=(20, 10, 20)); JUL.set_expr('smug')
    a = R_('s12', 'tiny', off=-0.12)
    camseq(lt, [(0.0, LINE(J12A + Vector((-0.8, -2.2, 1.7)), J12B + Vector((-0.9, -2.0, 1.7)), HD(JUL, -0.2), SE + Vector((-6.0, 0.4, 0.0)), 0.0, a, 58, 54)),
                (a, LINE(SE + Vector((-4.6, -2.8, 1.2)), SE + Vector((-4.2, -3.0, 1.1)), HD(JUL, -0.15), HD(JUL, -0.25), a, d, 54, 56))])

# ===================================================================== S13 through the water, past snakes, spiders, crocodiles
X13A = SE.x - 5.5; X13B = SE.x + 5.5
def jx(t): u = clamp((t - TP('she walked')) / (TP('all she had') - TP('she walked'))); return X13A + (X13B - X13A) * u
def snake(t):
    for k, o in enumerate(SNAKE):
        x = SNAKE_P.x - 0.8 + 0.09 * k; o.location = Vector((x, SNAKE_P.y + 0.3 + 0.06 * math.sin(t * 4 + k * 0.7), SNAKE_P.z - 0.02))
    dz = 0.5 + 0.12 * math.sin(t * 5); SNHEAD.location = Vector((SNAKE_P.x + 0.75, SNAKE_P.y + 0.1, SNAKE_P.z - dz)); SNHEAD.rotation_euler = (math.radians(-30), 0, math.radians(15 * math.sin(t * 3)))
def spider(t):
    for lg, sx, i in SPLEGS: lg.rotation_euler = (math.radians(-40 + 25 * i + 12 * math.sin(t * 12 + i)), 0, math.radians(sx * 10))
def caiman(t, wake=0.0):
    CAIJAW.rotation_euler = (0, math.radians(-12 * wake), 0)
    for o in CAILIDS: o.scale = (1, 1, 0.5 + 0.5 * (1 - wake))
def s13(lt, d):
    t = S0('s13') + lt; L_jungle(); jungle_girl(); ts = TP('snakes'); tsp = TP('spiders'); tc = TP('crocodiles')
    x = jx(t); tip = tc - 0.2 < t
    JUL.pose(Vector((x, 0, -0.3)), 90, t, walk=1.5 if not tip else 0.9, armL=(60, 30, 60) if tip else (25, 15, 20), armR=(60, 30, 60) if tip else (25, 15, 20), lean=10 if tip else 0)
    exseq(JUL, t, [(0, 'worried'), (ts, 'scared'), (tsp, 'shiver'), (tc, 'scared')])
    snake(t); spider(t); caiman(t)
    for k, o in enumerate(DROPS[:10]):
        f = (t * 3 + k * 0.1) % 1.0; o.location = Vector((x - 0.2 + 0.05 * k % 0.4, 0.15 * math.sin(k), -0.18 + 0.25 * math.sin(math.pi * f)))
    a = R_('s13', 'snakes', off=-0.2); b = R_('s13', 'spiders', off=-0.2); c = R_('s13', 'crocodiles', off=-0.2)
    camseq(lt, [(0.0, LINE(lambda: Vector((jx(S0('s13') + lt) - 1.2, -3.4, 1.3)), lambda: Vector((jx(S0('s13') + lt) - 1.0, -3.2, 1.2)), lambda: Vector((jx(S0('s13') + lt) + 0.6, 0.3, 0.9)), lambda: Vector((jx(S0('s13') + lt) + 0.6, 0.3, 0.9)), 0.0, a, 56, 56)),
                (a, LINE(SNHEAD.location + Vector((0.4, -2.0, -0.1)) if False else SNAKE_P + Vector((1.2, -2.4, -0.6)), SNAKE_P + Vector((1.0, -2.0, -0.55)), SNAKE_P + Vector((0.6, -0.2, -0.6)), SNAKE_P + Vector((0.6, -0.4, -0.8)), a, b, 54, 52)),
                (b, LINE(SPIDER_P + Vector((0.5, -1.3, 0.2)), SPIDER_P + Vector((0.4, -1.1, 0.15)), SPIDER_P, SPIDER_P, b, c, 50, 48)),
                (c, LINE(lambda: (Vector((jx(S0('s13') + lt), 0, 0.5)) + CAIMAN_P) * 0.5 + Vector((0.6, -4.2, 1.3)), lambda: (Vector((jx(S0('s13') + lt), 0, 0.5)) + CAIMAN_P) * 0.5 + Vector((0.4, -3.8, 1.2)), lambda: (Vector((jx(S0('s13') + lt), 0, 0.5)) + CAIMAN_P) * 0.5, lambda: (Vector((jx(S0('s13') + lt), 0, 0.5)) + CAIMAN_P) * 0.5, c, d, 56, 56))])
    if a <= lt < b: snake(t)

# ===================================================================== S14 all she had to eat: a bag of Christmas candy
J14 = SE + Vector((7.0, -1.6, 0))
def s14(lt, d):
    t = S0('s14') + lt; L_jungle(); jungle_girl(); te = TP('eat'); tb = TP('bag')
    eat_u = smooth((t - te + 0.1) / 0.35) * (1 - smooth((t - te - 0.45) / 0.3))
    sit_ground(JUL, J14, 0, t, armL=(70, 10, 80) if t < tb else (110, 10, 60), armR=(30 + 90 * eat_u, -10, 50 + 70 * eat_u), lean=4)
    if t < te: JUL.set_expr('sad')
    elif t < te + 0.5: JUL.set_expr('grin')
    else: chew(JUL, t, 6.0)
    held(BAG, JUL, 'L', (0.02, -0.05, -0.08)); k = 1.0 + 0.5 * popk(t, tb) * (1 if t > tb else 0); BAG.scale = (k, k, k)
    held(CANDIES[0], JUL, 'R', (0, -0.04, 0.03)) if te - 0.1 < t < te + 0.45 else None
    if t > tb: burst(BAG.location + Vector((0, -0.1, 0.25)), t, tb, 10, 0.3)
    a = R_('s14', 'bag', off=-0.12)
    camseq(lt, [(0.0, ORBIT(lambda: JUL.headw() + Vector((0, 0, -0.25)), 1.5, -18, 10, 0.1, 52, 0.08, rmin=1.1)),
                (a, LINE(lambda: BAG.location + Vector((0.2, -0.9, 0.25)), lambda: BAG.location + Vector((0.15, -0.75, 0.2)), lambda: BAG.location + Vector((0, 0, 0.1)), lambda: BAG.location + Vector((0, 0, 0.12)), a, d, 50, 48))])

# ===================================================================== S15 day five. day seven. flies... worms in her arm
J15A = SE + Vector((8.0, -1.9, 0)); J15B = SE + Vector((11.5, -1.9, 0))
def s15(lt, d):
    t = S0('s15') + lt; L_dusk(); jungle_girl(); tf = TP('flies'); tw = TP('worms')
    if t < tf - 0.05:
        p, mv = walkpos(J15A, J15B, t, S0('s15'), tf - S0('s15')); JUL.pose(p, 90, t, walk=0.9, armL=(15, 10, 20), armR=(15, 10, 20), lean=10, head=(15, 0, 0)); JUL.set_expr('sad')
        pop_sign('day5', p + Vector((0.15, -0.3, 2.45)), t, TP('day five'), TP('day seven'), 0.7); pop_sign('day7', p + Vector((0.15, -0.3, 2.45)), t, TP('day seven'), 99.0, 0.7)
    else:
        JUL.pose(J15B, 20, t, armL=(75, 5, 70), armR=(15, 10, 20), head=(22, 0, -10)); exseq(JUL, t, [(0, 'worried'), (tw, 'cry')])
        bpy.context.view_layer.update(); flies(CUT.matrix_world.translation, t)
        if t > tw - 0.1: worms_on_cut(t)
    a = R_('s15', 'flies', off=-0.12); b = R_('s15', 'worms', off=-0.12)
    def cutw(): bpy.context.view_layer.update(); return CUT.matrix_world.translation.copy()
    camseq(lt, [(0.0, LINE(lambda: JUL.root.location + Vector((1.6, -3.0, 1.8)), lambda: JUL.root.location + Vector((1.4, -2.6, 1.7)), HD(JUL, -0.1), HD(JUL, -0.1), 0.0, a, 56, 54)),
                (a, LINE(lambda: cutw() + Vector((0.5, -0.9, 0.4)), lambda: cutw() + Vector((0.35, -0.7, 0.3)), cutw, cutw, a, b, 50, 46)),
                (b, LINE(lambda: cutw() + Vector((0.3, -0.75, 0.6)), lambda: (cutw() + JUL.headw()) * 0.5 + Vector((0.4, -1.4, 0.2)), cutw, lambda: (cutw() + JUL.headw()) * 0.5, b, d, 48, 52))])

# ===================================================================== S16 day ten: a boat, a hut, gasoline, 35 worms out one by one
J16A = SFH + Vector((-6.0, -1.8, 0)); J16B = SFH + Vector((-1.6, -1.6, 0)); J16H = HUT + Vector((0.1, -0.3, 0.375))
def s16(lt, d):
    t = S0('s16') + lt; L_jungle(); jungle_girl(); tb = TP('boat'); th = TP('little hut'); ti = TP('inside'); tg = TP('gasoline'); tp = TP('poured'); to = TP('pulled'); t1 = TP('one by one')
    GASCAN.location = GAS_P; GASCAN.rotation_euler = (0, 0, 0.3)
    if t < ti:
        p, mv = walkpos(J16A, J16B, t, S0('s16'), th - S0('s16')); JUL.pose(p, yaw_to(J16A, J16B) if mv else 30, t, walk=1.0 if mv else 0, armL=(15, 10, 20), armR=(15, 10, 20), head=(0, 0, -40 if tb < t < th else 0))
        exseq(JUL, t, [(0, 'sad'), (tb, 'shock'), (th, 'happy')]); pop_sign('day10', p + Vector((0.3, -0.6, 2.2)), t, TP('day ten'), tb)
    elif t < tp - 0.15:
        JUL.pose(J16H, 30, t, armL=(15, 10, 20), armR=(15, 10, 20), head=(20, 0, 0)); exseq(JUL, t, [(0, 'think'), (tg, 'grin')])
        if t > tg - 0.1: burst(GAS_P + Vector((0, -0.1, 0.3)), t, tg - 0.1, 12, 0.35)
    else:
        JUL.pose(J16H, 0, t, armL=(80, 0, 40), armR=(100, -20, 70) if t < to else (95, -10, 95), lean=4)
        exseq(JUL, t, [(0, 'squint'), (to, 'angry'), (t1, 'squint'), (t1 + 0.5, 'happy')])
        if t < to:
            held(GASCAN, JUL, 'R', (0, 0, -0.1), (0, math.radians(-75), 0)); bpy.context.view_layer.update(); src = GASCAN.matrix_world @ Vector((0.15, 0, 0.36)); dst = CUT.matrix_world.translation
            for k, o in enumerate(GASDROPS):
                f = (t * 3 + k / len(GASDROPS)) % 1.0; o.location = src.lerp(dst, f) + Vector((0, 0, -0.1 * math.sin(math.pi * f)))
        else:
            GASCAN.location = J16H + Vector((0.5, -0.2, 0)); worms_on_cut(t, 12, t_out=to)
        pop_sign('35', JUL.headw() + Vector((-0.4, -0.1, 0.55)), t, TP('thirtyfive'), 99.0, 0.5)
    a = R_('s16', 'boat', off=-0.12); b = R_('s16', 'little hut', off=-0.12); c = R_('s16', 'inside', off=-0.12); e = R_('s16', 'poured', off=-0.12); f_ = R_('s16', 'pulled', off=-0.12)
    def cutw(): bpy.context.view_layer.update(); return CUT.matrix_world.translation.copy()
    camseq(lt, [(0.0, LINE(lambda: JUL.root.location + Vector((-1.0, -3.0, 1.7)), lambda: JUL.root.location + Vector((-0.6, -2.8, 1.6)), HD(JUL, -0.2), HD(JUL, -0.2), 0.0, a, 56, 56)),
                (a, LINE(BOAT.location + Vector((-2.6, -4.2, 1.6)), BOAT.location + Vector((-2.0, -3.6, 1.4)), BOAT.location, BOAT.location + Vector((0.3, 0, 0.2)), a, b, 56, 52)),
                (b, LINE(HUT + Vector((-1.2, -5.6, 2.2)), HUT + Vector((-0.8, -4.8, 2.0)), HUT + Vector((0, 0, 1.4)), HUT + Vector((0, 0, 1.2)), b, c, 58, 56)),
                (c, LINE(GAS_P + Vector((-0.6, -1.3, 0.5)), GAS_P + Vector((-0.5, -1.0, 0.4)), GAS_P + Vector((0, 0, 0.2)), GAS_P + Vector((0, 0, 0.2)), c, e, 50, 48)),
                (e, LINE(lambda: cutw() + Vector((0.5, -1.1, 0.3)), lambda: cutw() + Vector((0.4, -0.95, 0.25)), cutw, cutw, e, f_, 50, 48)),
                (f_, LINE(lambda: JUL.headw() + Vector((0.4, -1.7, -0.1)), lambda: JUL.headw() + Vector((0.3, -1.5, -0.1)), lambda: (JUL.headw() + cutw()) * 0.5, lambda: (JUL.headw() + cutw()) * 0.5, f_, d, 56, 54))])

# ===================================================================== S17 three woodcutters: a water spirit! they almost ran away
WCP = [HUT + Vector((-2.4, -2.2, 0)), HUT + Vector((-1.3, -2.8, 0)), HUT + Vector((-0.2, -3.0, 0))]
def s17(lt, d):
    t = S0('s17') + lt; L_jungle(); jungle_girl(); tw = TP('three woodcutters'); tsp = TP('water spirit'); tr = TP('almost'); tth = TP('they thought')
    GASCAN.location = J16H + Vector((0.5, -0.2, 0))
    sit_ground(JUL, HUT + Vector((0.1, -0.5, 0)), 0, t, top=0.375, armL=(30, 20, 30), armR=(30, 20, 30) if t < tsp else (60, 30, 60), head=(5, 0, 0))
    exseq(JUL, t, [(0, 'sleep'), (tw + 0.3, 'shock'), (tsp, 'happy')])
    if t > tsp - 0.1: sparks(JUL.headw() + Vector((0, 0, -0.5)), t, 0.35, 16, 1.0); [(setattr(o, 'location', JUL.headw() + Vector((0.5 * math.cos(t * 3 + k * 0.785), 0.5 * math.sin(t * 3 + k * 0.785), -0.7 + 0.09 * k))), setattr(o, 'scale', (0.022, 0.022, 0.022))) for k, o in enumerate(GLOWB[:8])]
    for i, C in enumerate([WC1, WC2, WC3]):
        st = WCP[i] + Vector((-6.5, -0.6, 0)); p, mv = walkpos(st, WCP[i], t, tw - 0.5 + 0.15 * i, 1.4)
        if t < tr:
            C.pose(p, yaw_to(p, WCP[i]) if mv else yaw_to(WCP[i], HUT), t, walk=1.4 if mv else 0, armR=(150, 10, 40) if not mv and t > tsp else (40, 10, 60), armL=(20, 10, 20))
            C.set_expr('happy' if t < tth else ('shock' if t < tsp else 'scared'))
        else:
            q = WCP[i] + Vector((-1.6 * smooth((t - tr) / 0.5), 0, 0)); back_ = t > tr + 0.6
            C.pose(q, yaw_to(WCP[i], HUT) if back_ else -90 - 20, t, walk=0 if back_ else 2.2, armL=(150, 30, 20), armR=(150, 30, 20) if not back_ else (40, 10, 60), lean=10); C.set_expr('scream' if not back_ else 'shock')
        held(AXES[i], C, 'R', (0, 0, 0.1), (0, math.radians(-30), 0))
    a = R_('s17', 'they thought', off=-0.12); b = R_('s17', 'water spirit', off=-0.12); c = R_('s17', 'almost', off=-0.12)
    camseq(lt, [(0.0, LINE(HUT + Vector((2.6, -6.0, 2.0)), HUT + Vector((1.4, -6.4, 1.8)), HUT + Vector((-1.6, -1.6, 1.2)), HUT + Vector((-2.2, -2.4, 1.3)), 0.0, a, 60, 58)),
                (a, LINE(HUT + Vector((0.4, -1.0, 1.4)), HUT + Vector((0.5, -0.8, 1.35)), lambda: (WC1.headw() + WC3.headw()) * 0.5, lambda: (WC1.headw() + WC3.headw()) * 0.5, a, b, 60, 56)),
                (b, LINE(lambda: JUL.headw() + Vector((-0.9, -1.6, 0.1)), lambda: JUL.headw() + Vector((-0.7, -1.3, 0.05)), HD(JUL, -0.15), HD(JUL, -0.15), b, c, 52, 50)),
                (c, LINE(HUT + Vector((1.0, -7.0, 2.2)), HUT + Vector((0.4, -7.4, 2.0)), HUT + Vector((-2.4, -2.6, 1.0)), HUT + Vector((-2.8, -2.6, 1.0)), c, d, 60, 60))])

# ===================================================================== S18 down the river to a doctor (canoe)
def canoe_p(t): return SG + Vector((-2.0 + 2.2 * (t - TP('then they took')), 0, 0.0))
def s18(lt, d):
    t = S0('s18') + lt; L_dusk(); jungle_girl()
    cp = canoe_p(t); CANOE.location = cp + Vector((0, 0, 0.03 * math.sin(t * 3))); CANOE.rotation_euler = (math.radians(2 * math.sin(t * 2.4)), 0, 0)
    sit_ground(JUL, cp + Vector((0.0, 0.05, 0)), 90, t, top=0.29, armL=(40, 10, 60), armR=(40, 10, 60)); JUL.set_expr('calm')
    for i, (C, dx) in enumerate([(WC1, 1.25), (WC2, -1.25)]):
        st = math.sin(t * 4.5 + i * 1.3)
        sit_ground(C, cp + Vector((dx, 0.0, 0)), 90, t, top=0.29, armL=(70 + 30 * st, 30, 40), armR=(70 - 30 * st, 30, 40), lean=8 * st); C.set_expr('happy')
        held(PADDLES[i], C, 'R', (0, -0.15, 0.1), (math.radians(20 * st), math.radians(30), 0))
    camseq(lt, [(0.0, LINE(lambda: canoe_p(S0('s18') + lt) + Vector((-2.2, -5.2, 1.8)), lambda: canoe_p(S0('s18') + lt) + Vector((0.8, -4.4, 1.3)), lambda: canoe_p(S0('s18') + lt) + Vector((0, 0, 0.7)), lambda: canoe_p(S0('s18') + lt) + Vector((0.3, 0, 0.7)), 0.0, d, 56, 52))])

# ===================================================================== S19 out of 92 people, the only one who survived (hospital)
def s19(lt, d):
    t = S0('s19') + lt; L_hosp(); CUT.hide_render = True; [setattr(o, 'hide_render', True) for o in JUL_GL]
    tj = TP('juliane', 4); tn = TP('ninetytwo')
    JUL.pose(BED + Vector((0, -0.72, 0.96)), 0, t, lie=1.0, armL=(10, 20, 20), armR=(10, 20, 20) if t < tj else (40, -10, 40), head=(-18, 0, 0)); exseq(JUL, t, [(0, 'calm'), (tj, 'happy')])
    BLANKET.location = BED + Vector((0, -0.25, 1.0))
    DP = BED + Vector((-0.95, 0.1, 0)); DAD.pose(DP, 90, t, armR=(70, -20, 30), armL=(20, 10, 20), lean=10, head=(15, 0, 0)); exseq(DAD, t, [(0, 'teary'), (tj, 'happy')])
    pop_sign('92', BED + Vector((0.9, 0.9, 2.3)), t, tn, 0.75)
    a = R_('s19', 'juliane', 4, off=-0.12)
    camseq(lt, [(0.0, LINE(SH + Vector((1.4, -2.2, 1.9)), SH + Vector((0.9, -1.6, 1.75)), BED + Vector((0, 0.0, 1.4)), BED + Vector((0, 0.2, 1.5)), 0.0, a, 62, 58)),
                (a, LINE(lambda: JUL.headw() + Vector((0.9, -1.0, 1.1)), lambda: JUL.headw() + Vector((0.7, -0.8, 0.9)), HD(JUL), HD(JUL), a, d, 54, 50))])

# ===================================================================== S20 years later: she became a jungle scientist, like her dad
J20 = SC_ + Vector((0.2, -1.6, 0))
def s20(lt, d):
    t = S0('s20') + lt; L_jungle(); tb = TP('became'); ts = TP('scientist'); tl = TP('just like')
    sw = smooth((t - ts + 0.15) / 0.35)
    if t < tb:
        JUL2.pose(J20, 30, t, armL=(110, 5, 140), armR=(110, 5, 140)); JUL2.set_expr('smug'); held(BINOC, JUL2, 'R', (0.03, -0.02, 0.05), (0, 0, math.radians(90)))
    else:
        JUL2.pose(J20, mix(30, -20, sw), t, armR=(mix(140, 60, sw), -20, 30), armL=(20, 10, 20) if t < tl else (150, 30, 20), lean=6 * sw); exseq(JUL2, t, [(0, 'grin'), (ts, 'happy'), (tl, 'laugh')])
        held(NET, JUL2, 'R', (0, 0, 0.02), (math.radians(mix(-20, 70, sw)), 0, math.radians(-20)))
    bpy.context.view_layer.update()
    if t < ts:
        BFLY.location = J20 + Vector((0.9 + 0.5 * math.cos(t * 2.2), -0.9 + 0.3 * math.sin(t * 3.1), 1.7 + 0.25 * math.sin(t * 4.0)))
    else: BFLY.location = NET.matrix_world @ Vector((0, 0.12, 0.62))
    for i, w in enumerate(BWING): w.rotation_euler = (0, math.radians((1 if i else -1) * 50 * math.sin(t * 30)), 0)
    if t > ts: burst(BFLY.location, t, ts, 12, 0.4)
    a = R_('s20', 'became', off=-0.12); b = R_('s20', 'just like', off=-0.12)
    camseq(lt, [(0.0, LINE(J20 + Vector((1.6, -2.6, 1.9)), J20 + Vector((1.2, -2.2, 1.8)), HD(JUL2), HD(JUL2), 0.0, a, 56, 52)),
                (a, ORBIT(lambda: JUL2.headw() + Vector((0.15, 0, -0.2)), 1.9, -15, 14, 0.15, 58, 0.05, a, rmin=1.4)),
                (b, LINE(lambda: JUL2.headw() + Vector((0.3, -1.6, 0.0)), lambda: JUL2.headw() + Vector((0.2, -1.3, 0.0)), HD(JUL2, -0.1), HD(JUL2, -0.1), b, d, 54, 52))])

PLAN = [('s01', s01, 0.0), ('s02', s02, TP('half an hour') - 0.12), ('s03', s03, TP('and lightning') - 0.12), ('s04', s04, TP('the plane broke') - 0.12),
        ('s05', s05, TP('juliane was still') - 0.12), ('s06', s06, TP('she fell') - 0.12), ('s07', s07, TP('then the trees') - 0.12), ('s08', s08, TP('she woke') - 0.12),
        ('s09', s09, TP('she called') - 0.12), ('s10', s10, TP('but juliane') - 0.12), ('s11', s11, TP('if you are') - 0.12), ('s12', s12, TP('so she found') - 0.12),
        ('s13', s13, TP('she walked') - 0.12), ('s14', s14, TP('all she had') - 0.12), ('s15', s15, TP('day five') - 0.12), ('s16', s16, TP('on day ten') - 0.12),
        ('s17', s17, TP('the next day') - 0.12), ('s18', s18, TP('then they took') - 0.12), ('s19', s19, TP('out of') - 0.12), ('s20', s20, TP('and years') - 0.12)]
for i, (n, fn, t0) in enumerate(PLAN):
    t1 = PLAN[i + 1][2] if i + 1 < len(PLAN) else END
    def _wrap(fn):
        def g(lt, d): SIGNQ.clear(); fn(lt, d); sign_flush()
        return g
    _SH[n] = t0; shot(n, t0, t1, _wrap(fn))
