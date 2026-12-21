# ===================================================================== K19 YAMAGUCHI — 16 scenes (appended after shots_base.py)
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
def pw(o): bpy.context.view_layer.update(); return o.matrix_world.translation.copy()
# ===================================================================== lights per set
def L_street(white=0.0): BOX[0] = None; sky(mixh('#F4E0C0', '#FFFFFF', white), mixh('#8AC4F0', '#FFF8E0', white), 1.0 + 2.5 * white, 0.42, 3.2, '#FFF0D0', 45, -30); only_lights(['saF']); charlight(0.40 + 0.5 * white, 9)
def L_city(): BOX[0] = None; sky('#E8F0F8', '#6AA8E8', 1.0, 0.5, 3.5, '#FFF0D0', 50, -30); only_lights(['__none']); charlight(0.40, 9)
def L_shelter(): setbox(SC_, 2.8, 1.8, 0.4, 2.2); sky('#2A3040', '#1A1E2A', 1.0, 0.22, 0.0); only_lights(['scL', 'scF']); charlight(0.36, 8)
def L_train(): setbox(SD, 3.8, 1.3, 0.4, 2.4); sky('#FFF0D8', '#BFE0F8', 1.0, 0.35, 2.0); only_lights(['sdL', 'sdF']); charlight(0.42, 10)
def L_office(): setbox(SE, 2.8, 2.3, 0.4, 2.8); sky('#FFF0D8', '#FFE0B0', 1.0, 0.3, 0.0); only_lights(['seL', 'seF']); charlight(0.42, 10)
def L_harbour(): BOX[0] = None; sky('#F4C890', '#7A8AA8', 1.0, 0.40, 2.6, '#FFD0A0', 30, -30); only_lights(['sfF']); charlight(0.40, 9)
def L_road(): BOX[0] = None; sky('#F4E8D0', '#8AC4F0', 1.0, 0.42, 3.2, '#FFF0D0', 45, -30); only_lights(['sgF']); charlight(0.40, 9)
def L_stage(): BOX[0] = None; sky('#E8F4FF', '#7AC0F4', 1.0, 0.45, 3.4, '#FFF4E0', 55, -25); only_lights(['shF']); charlight(0.40, 9)
def L_home(): setbox(SW, 2.8, 2.3, 0.4, 2.6); sky('#FFE8C8', '#FFD8A0', 1.0, 0.3, 0.0); only_lights(['swL', 'swF']); charlight(0.42, 10)
def mixh(a, b, u):
    a = a.lstrip('#'); b = b.lstrip('#'); u = clamp(u)
    return '#' + ''.join('%02X' % int(int(a[i:i + 2], 16) * (1 - u) + int(b[i:i + 2], 16) * u) for i in (0, 2, 4))
def pre_all(t):
    DUSTT[0] = t; hide_all(); whiteout(0.0)
    for o in SPARK: o.scale = (0.03, 0.03, 0.03)
    for C in ALLC: C.set_expr('neutral'); C.root.parent = None
    MUSH.scale = (1, 1, 1); MUSH.rotation_euler = (0, 0, 0); mush_grow(1.0)
    DESK.rotation_euler = (0, 0, 0); DESK.location = SE + Vector((0.8, 0.5, 0)); WINFLASH.scale = (1, 1, 1)
    COUNTRY.location = SD + Vector((0, 4.0, 1.4)); FLASHB.scale = (1, 1, 1)
    for o in (BRIEF, SUIT, HANKO, CERT, BOMBER, BOMB, NAGB): o.rotation_euler = (0, 0, 0); o.scale = (1, 1, 1)
    CERT.rotation_euler = (math.radians(90), 0, 0); NAGB.rotation_euler = (math.radians(90), 0, 0)
def smoke_side(C, t, n=6, side='L'):
    src = hand(C, side); sh = C.root.location + Vector((0, 0, C.H * 0.75))
    for k, o in enumerate(SMOKE[:n]):
        f = (t * 0.9 + k / n) % 1.0; base = src.lerp(sh, (k % 3) / 3.0)
        o.location = base + Vector((0.05 * math.sin(k * 2 + t), 0, 0.6 * f)); s = 0.03 + 0.08 * f; o.scale = (s, s, s)
def debris_fly(c, t, t0, dirv=(0, -1, 0), spread=2.0, n=14, sp=4.0):
    f = t - t0
    if f < 0: return
    for k, o in enumerate(DEBRIS[:n]):
        rd = random.Random(k); v = Vector(dirv) * sp * rd.uniform(0.6, 1.3) + Vector((rd.uniform(-1, 1) * spread, 0, rd.uniform(0.5, 2.5)))
        p = Vector(c) + Vector((rd.uniform(-2, 2), rd.uniform(-0.5, 0.5), rd.uniform(0.2, 1.5))) + v * f + Vector((0, 0, -4.9 * f * f))
        p.z = max(0.08, p.z); o.location = p; s = rd.uniform(0.05, 0.14); o.scale = (s * 1.3, s, s * 0.7); o.rotation_euler = (f * 5 + k, f * 3, k)

# ===================================================================== S01 On August 6th, 1945, an engineer named Tsutomu was on a business trip in Hiroshima.
def civ_walk(t, y=2.4):
    return [SA + Vector(((-6 + 3.0 * k + (0.6 if k % 2 else -0.6) * t) % 16 - 8, y + 0.5 * (k % 2), 0)) for k in range(5)]
def s01(lt, d):
    t = S0('s01') + lt; L_street()
    crowd_place(CIV, civ_walk(t), t, lambda k, p: 90 if k % 2 else -90)
    p, mv = walkpos(SA + Vector((-3.4, 0.4, 0)), SA + Vector((1.4, 0.4, 0)), t, 0.0, 6.0)
    TSU.pose(p, 90, t, walk=1.1, armR=(10, 8, 15), armL=(20, 10, 20)); exseq(TSU, t, [(0, 'happy'), (TP('engineer'), 'smug'), (TP('hiroshima'), 'happy')])
    held(BRIEF, TSU, 'R', (0, 0, 0.0))
    pop_sign('aug6', SA + Vector((-1.6 + 0.4 * lt, 1.8, 2.75)), t, TP('1945'), 99.0, 0.85)
    a = R_('s01', 'in hiroshima', off=-0.1)
    camseq(lt, [(0.0, LINE(lambda: TSU.root.location + Vector((0.6, -3.4, 1.5)), lambda: TSU.root.location + Vector((0.4, -2.8, 1.45)), lambda: TSU.root.location + Vector((0.1, 0, 1.5)), lambda: TSU.root.location + Vector((0.1, 0, 1.35)), 0.0, a, 56, 52)),
                (a, LINE(lambda: TSU.root.location + Vector((0.4, -4.6, 2.2)), lambda: TSU.root.location + Vector((0.0, -6.0, 3.0)), lambda: TSU.root.location + Vector((0, 2.0, 1.8)), lambda: TSU.root.location + Vector((0, 3.0, 2.4)), a, d, 52, 56))])

# ===================================================================== S02 It was his last day. He was finally going home.
T02 = SA + Vector((2.0, 0.3, 0)); C02 = SA + Vector((3.1, 0.9, 0))
def s02(lt, d):
    t = S0('s02') + lt; L_street(); tg = TP('going home')
    crowd_place(CIV, civ_walk(t, 2.6), t, lambda k, p: 90 if k % 2 else -90)
    wave = 30 * math.sin(t * 9)
    TSU.pose(T02, -20 if t < tg else 0, t, armR=(10, 8, 15), armL=(150, 20 + wave, 30) if t < tg else (20, 10, 20), head=(0, 0, 30 if t < tg else 0)); exseq(TSU, t, [(0, 'grin'), (tg, 'content')])
    held(SUIT, TSU, 'R', (0, 0, 0.0))
    COLL.pose(C02, yaw_to(C02, T02), t, armR=(150, 25 - wave, 30), armL=(10, 8, 15)); COLL.set_expr('happy')
    a = R_('s02', 'going home', off=-0.3)
    camseq(lt, [(0.0, LINE(SA + Vector((2.0, -2.6, 1.5)), SA + Vector((2.3, -2.3, 1.5)), lambda: (TSU.headw() + COLL.headw()) * 0.5, lambda: (TSU.headw() + COLL.headw()) * 0.5, 0.0, a, 56, 54)),
                (a, LINE(lambda: TSU.headw() + Vector((-0.2, -1.4, 0.0)), lambda: TSU.headw() + Vector((-0.15, -1.1, 0.0)), HD(TSU), HD(TSU), a, d, 50, 48))])

# ===================================================================== S03 That morning, he realized he had forgotten his personal stamp. So he turned back to get it.
T03 = SA + Vector((2.2, 0.3, 0))
def s03(lt, d):
    t = S0('s03') + lt; L_street(); tf = TP('forgotten'); ts = TP('stamp'); tb = TP('so he turned')
    crowd_place(CIV, civ_walk(t, 2.6), t, lambda k, p: 90 if k % 2 else -90)
    if t < tb:
        pat = math.sin(t * 10) * 10
        TSU.pose(T03, 0, t, armR=(10, 8, 15), armL=(20 + pat, 25, 60) if t < tf else (40, 30, 110), head=(15 if t < tf else -5, 0, 0)); exseq(TSU, t, [(0, 'think'), (tf, 'shock'), (ts + 0.2, 'worried')])
        held(SUIT, TSU, 'R', (0, 0, 0.0))
    else:
        u = smooth((t - tb) / 0.35); p, mv = walkpos(T03, T03 + Vector((-3.2, 0.0, 0)), t, tb + 0.3, 1.6)
        TSU.pose(p, mix(0, -90, u), t, walk=1.6 if mv else 0, armR=(10, 8, 15), armL=(30, 10, 30), lean=8 if mv else 0); TSU.set_expr('angry')
        held(SUIT, TSU, 'R', (0, 0, 0.0))
    pop_sign('hanko', TSU.headw() + Vector((0.45, -0.1, 0.5)), t, ts - 0.05, tb, 0.85)
    a = R_('s03', 'so he turned', off=-0.12)
    camseq(lt, [(0.0, LINE(lambda: TSU.headw() + Vector((0.5, -1.5, -0.05)), lambda: TSU.headw() + Vector((0.35, -1.2, -0.02)), HD(TSU, 0.15), HD(TSU, 0.15), 0.0, a, 52, 50)),
                (a, LINE(SA + Vector((1.2, -3.6, 1.4)), SA + Vector((0.4, -3.4, 1.4)), lambda: TSU.root.location + Vector((0, 0, 1.0)), lambda: TSU.root.location + Vector((0, 0, 1.0)), a, d, 56, 56))])

# ===================================================================== S04 At 8:15, a single plane flew over the city. And dropped one bomb.
BOMB_Z = 12.0
def bomber_x(t): return -24.0 + 14.0 * (t - S0('s04'))
def s04(lt, d):
    t = S0('s04') + lt; L_city(); tdr = TP('dropped'); t8 = TP('815')
    BOMBER.location = SB + Vector((bomber_x(t), 2.0, BOMB_Z)); BOMBER.rotation_euler = (math.radians(2 * math.sin(t * 2)), 0, 0)
    if t < tdr: BOMB.location = BOMBER.location + Vector((0, 0, -0.3)); BOMB.scale = (0.001,) * 3
    else:
        f = t - tdr; x0 = bomber_x(tdr); BOMB.location = SB + Vector((x0 + 10.0 * f, 2.0, BOMB_Z - 0.6 - 3.5 * f * f)); BOMB.scale = (1, 1, 1); BOMB.rotation_euler = (0, math.radians(-25 + 20 * f), 0)
    a = R_('s04', 'a single', off=-0.15); b = R_('s04', 'dropped', off=-0.2)
    CP = SB + Vector((2.0, -16.0, 17.0))
    pop_sign('clock', CP + Vector((0, 4.5, -1.2)), t, t8 - 0.1, S0('s04') + a, 1.0)
    pop_sign('815', CP + Vector((0, 4.5, -2.1)), t, t8, S0('s04') + a, 0.55)
    camseq(lt, [(0.0, LINE(CP, CP + Vector((0, 0.3, 0)), CP + Vector((0, 4.5, -1.5)), CP + Vector((0, 4.5, -1.6)), 0.0, a, 52, 50)),
                (a, LINE(SB + Vector((-6.0, -12.0, 16.0)), SB + Vector((-3.0, -11.0, 15.0)), lambda: BOMBER.location, lambda: BOMBER.location, a, b, 56, 54)),
                (b, LINE(lambda: BOMB.location + Vector((3.0, -6.0, 3.0)), lambda: BOMB.location + Vector((2.6, -5.0, 2.4)), lambda: BOMB.location + Vector((0, 0, -2.0)), lambda: BOMB.location + Vector((0, 0, -3.0)), b, d, 56, 58))])

# ===================================================================== S05 The flash was brighter than the sun. Tsutomu was three kilometers away.
FL_P = SA + Vector((3.0, 15.0, 3.5))
def flash_k(t, t0): return 0.0 if t < t0 else smooth((t - t0) / 0.25)
def s05(lt, d):
    t = S0('s05') + lt; tfl = TP('flash'); tt = TP('tsutomu', 2); t3 = TP('three')
    k = flash_k(t, tfl); L_street(0.8 * k)
    FLASHB.location = FL_P; s = 6.5 * k * (1 + 0.04 * math.sin(t * 30)); FLASHB.scale = (max(s, 1e-3),) * 3
    whiteout(0.0 if t < tfl else 0.85 * math.exp(-(t - tfl) / 0.5))
    p, mv = walkpos(SA + Vector((0.8, 0.4, 0)), SA + Vector((-1.0, 0.4, 0)), t, S0('s05'), tfl - S0('s05') + 0.1)
    u = smooth((t - tfl - 0.1) / 0.3)
    TSU.pose(p, mix(-90, 150, u), t, walk=1.1 if mv else 0, armR=(mix(10, 70, u), 8, mix(15, 90, u)), armL=(mix(20, 70, u), 10, mix(20, 90, u))); exseq(TSU, t, [(0, 'neutral'), (tfl + 0.1, 'shock')])
    held(SUIT, TSU, 'R', (0, 0, 0.0)) if t < tfl + 0.1 else None
    a = tt - 0.12 - S0('s05')
    pop_sign('3km', SA + Vector((0.6, 3.0, 4.6)), t, t3, 99.0, 1.1)
    camseq(lt, [(0.0, LINE(SA + Vector((-0.4, -4.2, 1.5)), SA + Vector((-0.6, -3.8, 1.6)), SA + Vector((0.6, 2.0, 2.3)), SA + Vector((0.8, 3.0, 2.6)), 0.0, a, 60, 60)),
                (a, LINE(SA + Vector((-3.0, -9.0, 4.0)), SA + Vector((-3.6, -11.0, 5.4)), SA + Vector((0.5, 3.0, 2.8)), SA + Vector((0.8, 4.0, 3.4)), a, d, 60, 62))])

# ===================================================================== S06 The blast blinded him. His eardrums burst. The left side of his body was burned.
T06 = SA + Vector((-1.0, 0.4, 0))
def s06(lt, d):
    t = S0('s06') + lt; tb = TP('blast'); te = TP('his eardrums'); tl = TP('the left')
    a = te - 0.12 - S0('s06'); c = tl - 0.12 - S0('s06')
    L_street(0.35 if lt < a else 0.15); FLASHB.location = FL_P; FLASHB.scale = (5.5,) * 3
    if lt < a:
        f = clamp((t - tb) / 0.45); TSU.pose(T06 + Vector((0, -1.4 * ease_out(f), 0)), 160, t, lie=0.92 * ease_out(f), jump=0.4 * math.sin(f * math.pi), armR=(120, 40, 20), armL=(120, 40, 20)); TSU.set_expr('scream')
        debris_fly(T06 + Vector((0, 2.5, 0)), t, tb - 0.1, (0, -1, 0), 1.5, 14, 5.0)
        puff(SMOKE, T06 + Vector((0, 1.2, 0.2)), t, 1.4, 1.6, 0.15, 0.7, (0, -1.5, 0))
        whiteout(0.0 if t < TP('blinded') else 1.0 - smooth((t - TP('blinded') - 0.25) / 0.6))
        camseq(lt, [(0.0, LINE(SA + Vector((-2.6, -3.2, 0.7)), SA + Vector((-2.4, -3.0, 0.65)), T06 + Vector((0, -0.6, 0.7)), T06 + Vector((0, -0.8, 0.5)), 0.0, a, 58, 58))])
    elif lt < c:
        sit_on(TSU, T06 + Vector((0, -1.2, 0)), 0, t, top=0.05, armR=(150, 40, 150), armL=(150, 40, 150), head=(0, 10 * math.sin(t * 5), 0)); TSU.set_expr('dizzy'); stars(TSU, t)
        camseq(lt, [(a, LINE(lambda: TSU.headw() + Vector((0.4, -1.3, 0.1)), lambda: TSU.headw() + Vector((0.3, -1.0, 0.05)), HD(TSU), HD(TSU), a, c, 50, 48))])
    else:
        P = T06 + Vector((0, -1.0, 0)); TSU.pose(P, 0, t, lean=12, armR=(25, 10, 40), armL=(5, 5, 5), head=(10, 0, 0)); TSU.set_expr('shiver')
        smoke_side(TSU, t, 8, 'L')
        camseq(lt, [(c, LINE(P + Vector((-0.9, -2.0, 1.4)), P + Vector((-0.7, -1.6, 1.35)), P + Vector((-0.1, 0, 1.05)), P + Vector((-0.1, 0, 1.1)), c, d, 54, 52))])

# ===================================================================== S07 He spent the night in a shelter.
def s07(lt, d):
    t = S0('s07') + lt; L_shelter()
    sit_on(TSUB, BENCH_C + Vector((0.3, 0, 0)), 0, t, armL=(50, 10, 70), armR=(50, 10, 70), head=(15, 0, 0)); TSUB.set_expr('sad')
    crowd_place(CIV, [SC_ + Vector((x, y, -0.35)) for x, y in [(-1.6, 1.0), (-0.6, 1.3), (1.6, 1.1), (2.3, 0.6), (-2.2, 0.4)]], t, lambda k, p: yaw_to(p, CANDLE_C), 'droop')
    camseq(lt, [(0.0, LINE(SC_ + Vector((0.8, -1.4, 1.2)), SC_ + Vector((0.6, -1.0, 1.15)), HD(TSUB, -0.2), HD(TSUB, -0.15), 0.0, d, 56, 52))])

# ===================================================================== S08 The next day, he got on a train home. To Nagasaki.
def s08(lt, d):
    t = S0('s08') + lt; L_train(); tn = TP('to nagasaki')
    COUNTRY.location = SD + Vector((-((t * 3.0) % 12.0), 4.0, 1.4))
    P = BENCH_D + Vector((0.3, -0.05, 0))
    sit_on(TSUB, P, 0, t, armL=(50, 10, 70), armR=(50, 10, 70), head=(0, 4 * math.sin(t * 3), 0 if t < tn + 0.2 else 60)); exseq(TSUB, t, [(0, 'sad'), (TP('home', 2), 'content'), (tn + 0.3, 'neutral')])
    if t > tn - 0.6:
        u = ease_out(clamp((t - tn + 0.6) / 1.0)); NAGB.location = SD + Vector((mix(7.0, 1.6, u), 2.3, 1.55)); NAGB.rotation_euler = (math.radians(90), 0, 0)
    a = R_('s08', 'to nagasaki', off=-0.3)
    camseq(lt, [(0.0, LINE(SD + Vector((0.9, -1.15, 1.3)), SD + Vector((0.6, -1.15, 1.3)), HD(TSUB, -0.1), HD(TSUB, -0.05), 0.0, a, 56, 54)),
                (a, LINE(SD + Vector((-0.6, -1.1, 1.45)), SD + Vector((-0.4, -1.1, 1.45)), lambda: (TSUB.headw() + SD + Vector((1.6, 1.4, 1.55))) * 0.5, lambda: (TSUB.headw() + SD + Vector((1.6, 1.4, 1.55))) * 0.5, a, d, 58, 56))])

# ===================================================================== S09 On August 9th, covered in bandages, he went back to work, and told his boss what happened.
BOSS_P = SE + Vector((0.8, 1.15, 0)); TB_P = SE + Vector((0.1, -0.55, 0))
def boss_sit(t, **kw): sit_on(BOSS, BOSS_P, 0, t, **kw)
def s09(lt, d):
    t = S0('s09') + lt; L_office(); tw = TP('went back'); tt = TP('told')
    boss_sit(t, armL=(60, 0, 80), armR=(60, 0, 80), head=(10 if t < tw else 0, 0, 0)); exseq(BOSS, t, [(0, 'neutral'), (tt, 'squint')])
    p, mv = walkpos(SE + Vector((-2.4, -0.9, 0)), TB_P, t, tw - 0.2, 1.3)
    if t < tt:
        TSUB.pose(p, yaw_to(SE + Vector((-2.4, -0.9, 0)), TB_P) if mv else yaw_to(TB_P, BOSS_P), t, walk=1.1 if mv else 0); TSUB.set_expr('neutral')
    else:
        g = math.sin(t * 7); TSUB.pose(TB_P, yaw_to(TB_P, BOSS_P), t, armL=(120 + 30 * g, 50, 30), armR=(120 - 30 * g, 50, 30), lean=6); talkflap(TSUB, t, 'scream', 'shock', 5.0)
    pop_sign('aug9', SE + Vector((-1.0, 1.6, 2.4)), t, TP('9th'), tt, 0.85)
    a = R_('s09', 'told', off=-0.15)
    camseq(lt, [(0.0, LINE(SE + Vector((-0.2, -2.2, 1.7)), SE + Vector((-0.6, -2.0, 1.65)), SE + Vector((-0.6, 0.6, 1.5)), SE + Vector((-0.2, 0.2, 1.4)), 0.0, a, 58, 56)),
                (a, LINE(SE + Vector((-1.2, -1.6, 1.55)), SE + Vector((-1.0, -1.4, 1.55)), lambda: (TSUB.headw() + BOSS.headw()) * 0.5, lambda: (TSUB.headw() + BOSS.headw()) * 0.5, a, d, 56, 54))])

# ===================================================================== S10 His boss didn't believe him. One bomb can't destroy a whole city, he said.
def s10(lt, d):
    t = S0('s10') + lt; L_office(); to = TP('one bomb'); tw = TP('whole city')
    if t < to: boss_sit(t, armL=(60, 0, 80), armR=(110, -20, 140), head=(-10, 0, 0)); BOSS.set_expr('laugh')
    elif t < tw: boss_sit(t, armL=(60, 0, 80), armR=(130, -10, 150)); talkflap(BOSS, t, 'smug', 'talk', 5.0)
    else: boss_sit(t, armL=(90, 60, 30), armR=(90, 60, 30)); talkflap(BOSS, t, 'laugh', 'smug', 5.0)
    TSUB.pose(TB_P, yaw_to(TB_P, BOSS_P), t, armL=(10, 8, 15), armR=(10, 8, 15)); TSUB.set_expr('worried')
    a = R_('s10', 'one bomb', off=-0.12)
    camseq(lt, [(0.0, LINE(lambda: BOSS.headw() + Vector((-0.5, -1.5, 0.1)), lambda: BOSS.headw() + Vector((-0.4, -1.2, 0.08)), HD(BOSS), HD(BOSS), 0.0, a, 52, 50)),
                (a, LINE(lambda: TSUB.headw() + Vector((-0.7, -0.6, 0.15)), lambda: TSUB.headw() + Vector((-0.6, -0.45, 0.12)), lambda: BOSS.headw() + Vector((0, 0, -0.1)), lambda: BOSS.headw() + Vector((0, 0, -0.1)), a, d, 54, 52))])

# ===================================================================== S11 And right at that moment, the window flashed white.
def s11(lt, d):
    t = S0('s11') + lt; L_office(); tf = TP('flashed'); twh = TP('white')
    k = flash_k(t, tf)
    boss_sit(t, armL=(60, 0, 80), armR=(60, 0, 80), head=(0, 0, 60 * smooth((t - tf) / 0.3))); exseq(BOSS, t, [(0, 'smug'), (tf + 0.05, 'shock')])
    TSUB.pose(TB_P, yaw_to(TB_P, BOSS_P), t, head=(0, 0, 40 * smooth((t - tf) / 0.3))); exseq(TSUB, t, [(0, 'worried'), (tf + 0.05, 'scared')])
    WINFLASH.location = WIN_E + Vector((0, -0.04, 0)); WINFLASH.scale = (max(1e-3, k),) * 3
    SE_W.data.energy = 4000 * k; charlight(0.42 + 0.6 * k, 10)
    whiteout(0.0 if t < twh else smooth((t - twh) / (END_OF('s11') - twh)))
    camseq(lt, [(0.0, LINE(SE + Vector((-0.4, -2.2, 1.6)), SE + Vector((-0.6, -0.6, 1.62)), WIN_E + Vector((0.6, 0, -0.3)), WIN_E, 0.0, d, 58, 52))])

# ===================================================================== S12 The second atomic bomb had just hit Nagasaki. Three kilometers away. Again.
MUSH_P = SF + Vector((2.5, 15.0, 0))
def s12(lt, d):
    t = S0('s12') + lt; L_harbour(); t0 = S0('s12')
    whiteout(1.0 - smooth(lt / 0.6))
    MUSH.location = MUSH_P; mush_grow(ease_out(clamp((t - t0) / 3.6))); MUSH.rotation_euler = (0, 0, t * 0.1)
    crowd_place(CIV, [SF + Vector((x, y, 0)) for x, y in [(-1.4, 0.6), (-0.6, 0.9), (1.2, 0.5)]], t, lambda k, p: 180, 'scared')
    pop_sign('3km', SF + Vector((-1.5, 3.0, 3.2)), t, TP('three', 2), 99.0, 0.9)
    pop_sign('again', SF + Vector((1.3, 2.0, 2.3)), t, TP('again'), 99.0, 0.9)
    camseq(lt, [(0.0, LINE(SF + Vector((0.2, -5.0, 1.2)), SF + Vector((0.0, -4.0, 1.4)), SF + Vector((1.5, 10.0, 6.0)), SF + Vector((1.5, 10.0, 6.5)), 0.0, d, 62, 58))])

# ===================================================================== S13 And Tsutomu survived. Again.
TS13 = SE + Vector((-0.3, -0.4, 0))
def s13(lt, d):
    t = S0('s13') + lt; L_office(); ts = TP('survived'); ta = TP('again', 2)
    DESK.location = SE + Vector((1.0, 0.8, 0)); DESK.rotation_euler = (math.radians(-8), math.radians(10), math.radians(28))
    for k, o in enumerate(DEBRIS):
        rd = random.Random(k); o.location = SE + Vector((rd.uniform(-2.4, 2.4), rd.uniform(-1.4, 2.0), 0.08)); s = rd.uniform(0.08, 0.2); o.scale = (s * 1.3, s, s * 0.7)
    for k, o in enumerate(PAPERS):
        rd = random.Random(30 + k); f = (lt * 0.25 + rd.random()) % 1.0
        o.location = SE + Vector((rd.uniform(-2, 2) + 0.2 * math.sin(t * 3 + k), rd.uniform(-1.5, 1.5), 2.6 - 2.5 * f)); o.rotation_euler = (math.radians(90 + 40 * math.sin(t * 4 + k)), 0, t + k)
    puff(SMOKE[:6], SE + Vector((0, 0.5, 0.2)), t, 0.4, 1.2, 0.3, 0.9, (0.5, 0, 0))
    u = ease_out(clamp((t - ts + 0.15) / 0.45))
    TSUB.pose(TS13, 0, t, jump=-0.9 * (1 - u), armL=(160, 30, 20) if t > ta else (30, 20, 40 + 30 * math.sin(t * 12)), armR=(160, 30, 20) if t > ta else (30, 20, 40 - 30 * math.sin(t * 12))); exseq(TSUB, t, [(0, 'dizzy'), (ts + 0.3, 'grin'), (ta, 'laugh')])
    BOSS.pose(SE + Vector((1.3, 0.2, 0)), -30, t, jump=-0.55, armL=(150, 30, 40), armR=(150, 30, 40)); BOSS.set_expr('shock')
    pop_sign('again', TSUB.headw() + Vector((0.2, -0.1, 0.65)), t, ta, 99.0, 0.6)
    camseq(lt, [(0.0, LINE(SE + Vector((0.3, -2.2, 1.4)), SE + Vector((0.2, -1.9, 1.45)), TS13 + Vector((0.4, 0, 1.2)), TS13 + Vector((0.3, 0, 1.45)), 0.0, d, 58, 56))])

# ===================================================================== S14 He later said: I thought the mushroom cloud had followed me from Hiroshima.
def s14(lt, d):
    t = S0('s14') + lt; L_road(); tf = TP('followed')
    p = SG + Vector((0, 5.5 - 0.9 * lt, 0))
    TSUB.pose(p, 0, t, walk=0.9, head=(0, 0, 0 if t < tf else -70 * smooth((t - tf) / 0.3))); exseq(TSUB, t, [(0, 'sad'), (TP('mushroom'), 'worried'), (tf + 0.2, 'scared')])
    if t > tf: sweat(TSUB, t)
    MUSH.location = p + Vector((0.9 + 0.2 * math.sin(t * 1.3), 2.4, 0.5 + 0.15 * math.sin(t * 2.1))); MUSH.scale = (0.2, 0.2, 0.2); mush_grow(1.0)
    camseq(lt, [(0.0, LINE(lambda: TSUB.root.location + Vector((-0.6, -3.0, 1.6)), lambda: TSUB.root.location + Vector((-0.5, -2.5, 1.55)), lambda: TSUB.root.location + Vector((0.3, 1.0, 1.6)), lambda: TSUB.root.location + Vector((0.3, 0.8, 1.5)), 0.0, d, 56, 54))])

# ===================================================================== S15 He became the only person ever officially recognized as a survivor of both bombs.
TO15 = SW + Vector((0.0, 0.0, 0))
def s15(lt, d):
    t = S0('s15') + lt; L_home(); tb = TP('both')
    TSUO.pose(TO15, 0, t, armL=(80, -5, 70), armR=(80, -5, 70), head=(8, 0, 0)); exseq(TSUO, t, [(0, 'calm'), (TP('officially'), 'content'), (tb, 'happy')])
    CERT.location = hands(TSUO) + Vector((0, -0.06, 0.18)); CERT.rotation_euler = (math.radians(90 + 8), 0, 0)
    pop_sign('both', TSUO.headw() + Vector((0.0, -0.1, 0.62)), t, tb, 99.0, 0.6)
    a = R_('s15', 'officially', off=-0.15)
    camseq(lt, [(0.0, LINE(SW + Vector((0.6, -2.8, 1.6)), SW + Vector((0.4, -2.2, 1.55)), lambda: TSUO.headw() + Vector((0, 0, -0.35)), lambda: TSUO.headw() + Vector((0, 0, -0.3)), 0.0, a, 56, 54)),
                (a, LINE(lambda: CERT.location + Vector((0.3, -1.4, 0.35)), lambda: CERT.location + Vector((0.2, -1.2, 0.3)), lambda: (CERT.location + TSUO.headw()) * 0.5, lambda: (CERT.location + TSUO.headw()) * 0.5 + Vector((0, 0, 0.08)), a, d, 52, 50))])

# ===================================================================== S16 He spent his last years speaking against nuclear weapons, and lived to ninety-three.
TO16 = POD + Vector((0, 0.45, 0))
AUD = [SH + Vector((x, y, 0)) for y in (-1.4, -2.3, -3.2) for x in (-2.0, -1.0, 0.0, 1.0, 2.0)]
def s16(lt, d):
    t = S0('s16') + lt; L_stage(); tl = TP('lived'); t93 = TP('ninetythree')
    g = math.sin(t * 5)
    TSUO.pose(TO16, 0, t, armR=(80 + 25 * g, 10, 60) if t < tl else (150, 30, 30), armL=(30, 10, 40) if t < tl else (150, 30, 30)); talkflap(TSUO, t, 'talk', 'calm', 4.5) if t < tl else TSUO.set_expr('happy')
    crowd_place(CIV, [p + Vector((0.2 * ((i * 7) % 3 - 1), 0, 0)) for i, p in enumerate(AUD[:14])], t, lambda k, p: 180, 'clap' if t > tl else 'idle')
    pop_sign('93', TSUO.headw() + Vector((0.55, -0.2, 0.35)), t, t93, 99.0, 0.75)
    camseq(lt, [(0.0, LINE(SH + Vector((0.9, -5.6, 1.3)), SH + Vector((0.5, -3.0, 1.9)), lambda: TSUO.headw() + Vector((0, 0, 0.2)), lambda: TSUO.headw() + Vector((0, 0, 0.05)), 0.0, d, 56, 50))])

PLAN = [('s01', s01, 0.0), ('s02', s02, TP('it was his') - 0.12), ('s03', s03, TP('that morning') - 0.12), ('s04', s04, TP('at 815') - 0.12),
        ('s05', s05, TP('the flash') - 0.12), ('s06', s06, TP('the blast') - 0.12), ('s07', s07, TP('he spent the night') - 0.12), ('s08', s08, TP('the next day') - 0.12),
        ('s09', s09, TP('on august', 2) - 0.12), ('s10', s10, TP("his boss didn't") - 0.12), ('s11', s11, TP('and right at') - 0.12), ('s12', s12, TP('the second') - 0.12),
        ('s13', s13, TP('and tsutomu survived') - 0.12), ('s14', s14, TP('he later') - 0.12), ('s15', s15, TP('he became') - 0.12), ('s16', s16, TP('he spent his last') - 0.12)]
_ENDS = {}
for i, (n, fn, t0) in enumerate(PLAN): _ENDS[n] = PLAN[i + 1][2] if i + 1 < len(PLAN) else END
def END_OF(n): return _ENDS[n]
for i, (n, fn, t0) in enumerate(PLAN):
    t1 = _ENDS[n]
    def _wrap(fn):
        def g(lt, d): SIGNQ.clear(); fn(lt, d); sign_flush()
        return g
    _SH[n] = t0; shot(n, t0, t1, _wrap(fn))
