# ===================================================================== K15 MICHEL LOTITO — 16 scenes (appended after shots_base.py)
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
def L_hangar(k=1.0): setbox(SA, 8.6, 6.6, 0.35, 6.6); sky('#FFE2B0', '#FFC880', 1.0, 0.32, 0.0); only_lights(['saL', 'saF']); SA_L.data.energy *= k; charlight(0.42, 12)
def L_kitchen(): setbox(SB, 3.2, 2.7, 0.35, 3.0); sky('#FFE6C0', '#FFC880', 1.0, 0.32, 0.0); only_lights(['sbL', 'sbF']); charlight(0.42, 11)
def L_doc(): setbox(SCC, 3.2, 2.7, 0.35, 3.0); sky('#C8FFE0', '#6AA88A', 1.0, 0.3, 0.0); only_lights(['scL', 'scF']); charlight(0.42, 11)
def L_stage(): setbox(SD + Vector((0, -1.0, 0)), 8.5, 5.6, 0.4, 6.4); sky('#3A1A60', '#1A0848', 1.0, 0.22, 0.0); only_lights(['spot', 'sdF']); charlight(0.46, 12)
def L_yard(): BOX[0] = None; sky('#BFE3FF', '#3F8FE0', 1.0, 0.45, 3.6, '#FFF1D6', 50, -30, ('#FFFFFF', 0.8)); only_lights([]); charlight(0.34, 8)

def pre_all(t):
    DUSTT[0] = t; hide_all()
    texswap(CAL_M, TX + 'cal_1978.png')
    for g in (P_WINGS, P_WHEELS, P_BODY, P_TAIL): g.scale = (1, 1, 1)
    AP.location = SA + Vector((0.6, 3.0, 0)); PROP.rotation_euler = (0, 0, 0); PROP2.rotation_euler = (0, 0, 0)
    PLATE_A.location = TABLE_A + Vector((0, -0.05, 0.64)); FK_A.location = TABLE_A + Vector((0, -0.05, 0.635))
    for o, b in PLQ: o.hide_render = False; b.hide_render = False
    for o in PIECES + CRUMB: o.scale = (1, 1, 1)
    DPLATE.scale = (1, 1, 1); BULB.scale = (1, 1, 1); CLOCHE.rotation_euler = (0, 0, 0); CLOCHE2.rotation_euler = (0, 0, 0)
    MIC.set_sick(0.0); MICS.set_sick(0.0)
    set_face(_crowd_head, 'happy')
    for C in ALLC: C.set_expr('neutral')
def texswap(m, path): m.node_tree.nodes['Image Texture'].image = img(path)
def hand(C, side='R'): bpy.context.view_layer.update(); return C.handw(side)
def hands(C): return (hand(C, 'R') + hand(C, 'L')) * 0.5
def fv(yaw): a = math.radians(yaw); return Vector((math.sin(a), -math.cos(a), 0))
def mouth(C, yaw): return C.headw() + fv(yaw) * C.R * 0.95 + Vector((0, 0, -C.R * 0.35))
def seat_j(C, top=0.35): return top + 0.04 - 0.0945 * C.H
def chew(C, t, rate=6.0, a='content', b='grin'): C.set_expr(a if int(t * rate) % 2 == 0 else b)
def eatarm(t, rate=1.4, ph=0.0):
    """right arm loop: rest -> hand at the mouth (u=1) -> rest"""
    u = 0.5 - 0.5 * math.cos(2 * math.pi * (t * rate + ph)); return (55 + 25 * u, -10 * u, 45 + 95 * u), u
def crumbs(C, yaw, t, k0=1.0, n=14, col=None):
    m = mouth(C, yaw); f0 = fv(yaw); sd = Vector((-f0.y, f0.x, 0))
    for k, o in enumerate(CRUMB[:n]):
        f = (t * 2.4 + k / n) % 1.0; s = ((k * 0.37) % 1.0) - 0.5
        o.location = m + f0 * (0.05 + 0.35 * f) + sd * s * 0.5 * f + Vector((0, 0, 0.15 * f - 0.9 * f * f))
        o.rotation_euler = (t * 9 + k, t * 7, k); sc = k0 * (1 - f * 0.5); o.scale = (sc, sc, sc)
def sweat(C, t):
    h = C.headw()
    for k, o in enumerate(SWEAT[:4]):
        ph = (t * 1.3 + k * 0.25) % 1.0; s = -1 if k % 2 else 1
        o.location = h + Vector((s * C.R * 0.95, -C.R * 0.3, C.R * (0.5 - 1.1 * ph)))
def sparks(c, t, r0=0.15, n=16, up=0.4):
    for k, o in enumerate(SPARK[:n]):
        a_ = k * 0.39 + t * 1.5; r = r0 + 0.25 * ((t * 1.8 + k * 0.1) % 1.0)
        o.location = Vector(c) + Vector((r * math.cos(a_), r * math.sin(a_) * 0.4 - 0.1, -0.05 + up * ((t * 1.6 + k * 0.13) % 1.0)))
def stars(C, t):
    h = C.headw()
    for k, o in enumerate(STARS):
        a = t * 4 + k * 2 * math.pi / 6; o.location = h + Vector((C.R * 1.3 * math.cos(a), C.R * 1.3 * math.sin(a), C.R * 1.25))
def growl(C, yaw, t):
    c = C.root.location + Vector((0, 0, C.H * 0.42)) + fv(yaw) * C.R * 1.4; sd = Vector((-fv(yaw).y, fv(yaw).x, 0))
    for k, o in enumerate(GROWL):
        s = -1 if k % 2 else 1; f = (t * 3 + k * 0.33) % 1.0
        o.location = c + sd * s * (C.R * (1.1 + 0.6 * f)) + Vector((0, 0, (k // 2 - 1) * 0.09)); o.rotation_euler = (0, math.radians(s * 20 * (k // 2 - 1)), math.radians(yaw)); sc = 0.6 + f; o.scale = (sc, 1, 1)
def confetti(c, t, n=40, r=3.0, top=4.0):
    for k, o in enumerate(CONF[:n]):
        f = (t * 0.5 + k / n) % 1.0; o.location = Vector(c) + Vector((r * (((k * 0.37) % 1.0) - 0.5) * 2, -1.0 + 2.0 * ((k * 0.61) % 1.0), top * (1 - f))); o.rotation_euler = (t * 5 + k, t * 3, k)
def held(o, C, side='R', off=(0, 0, 0.05), rot=None):
    o.location = hand(C, side) + Vector(off)
    if rot is not None: o.rotation_euler = rot
def talkflap(C, t, base='talk', alt='neutral', rate=6.5): C.set_expr(base if int(t * rate) % 2 == 0 else alt)
def walkpos(p0, p1, t, t0, dur):
    u = clamp((t - t0) / dur); return Vector(p0).lerp(Vector(p1), u), (0.0 < u < 1.0)
CHAIR_A = TABLE_A + Vector((0, 0.75, 0)); YAW_A = 0
def mic_at_table(t, eat=True, rate=1.4, item=None, C=None):
    C = C or MIC; arm, u = eatarm(t, rate)
    C.pose(CHAIR_A, YAW_A, t, sit=1.0, jump=seat_j(C), armR=arm if eat else (55, 10, 50), armL=(50, 15, 40), head=(-4, 0, 0))
    if eat:
        chew(C, t)
        o = item or PIECES[0]; held(o, C, 'R', (0, -0.04, 0.03), (math.radians(80), 0, t * 0.5))
        if u > 0.7: crumbs(C, YAW_A, t, 0.8)
    return u

# ===================================================================== S01 1978: a Frenchman sat down at a table and started eating an airplane
def s01(lt, d):
    t = S0('s01') + lt; L_hangar(); tsat = TP('sat'); te = TP('eating')
    p0 = CHAIR_A + Vector((-2.8, -0.3, 0))
    if t < tsat + 0.25:
        p, mv = walkpos(p0, CHAIR_A + Vector((-0.55, 0, 0)), t, 0.35, tsat - 0.2)
        MIC.pose(p, 90 if mv else 30, t, walk=2.0 if mv else 0.0, armL=(20, 10, 20), armR=(20, 10, 20)); MIC.set_expr('happy')
    elif t < te:
        u = smooth((t - tsat - 0.25) / 0.4)
        MIC.pose(CHAIR_A + Vector((-0.55 * (1 - u), 0, 0)), 30 * (1 - u), t, sit=u, jump=seat_j(MIC) * u, armL=(50 * u, 15, 40), armR=(50 * u + 40 * math.sin(t * 6) * u, 10, 60))
        exseq(MIC, t, [(0, 'happy'), (tsat + 0.5, 'grin'), (TP('table'), 'smug')])
        bpy.context.view_layer.update(); FK_A.location = hand(MIC) + Vector((-0.2, -0.05, 0.0))
    else:
        mic_at_table(t - te + 0.62, True, 1.6, PIECES[0])
    for k in range(4): PIECES[2 + k].location = PLATE_A.location + Vector((-0.08 + 0.06 * k, 0.02 * (k % 2), 0.03 + 0.01 * k)); PIECES[2 + k].rotation_euler = (0, 0, 0.7 * k)
    a = R_('s01', 'sat', off=-0.1); b = R_('s01', 'eating', off=-0.1)
    camseq(lt, [(0.0, LINE(SA + Vector((4.2, -6.2, 3.4)), SA + Vector((2.6, -6.0, 2.4)), AP.location + Vector((-0.8, 0, 2.0)), CHAIR_A + Vector((-0.4, 0, 1.2)), 0.0, a, 62, 58)),
                (a, ORBIT(HD(MIC), 2.2, -18, 14, 0.3, 62, 0.12, a)),
                (b, LINE(CHAIR_A + Vector((-1.8, -3.8, 0.9)), CHAIR_A + Vector((-1.4, -3.4, 1.1)), CHAIR_A + Vector((0.4, 1.8, 1.6)), CHAIR_A + Vector((0.2, 1.2, 1.4)), b, b + 1.2, 68, 64))])

# ===================================================================== S02 his name was Michel Lotito
def s02(lt, d):
    t = S0('s02') + lt; L_hangar(); tm = TP('michel')
    if t < tm:
        MIC.pose(CHAIR_A, YAW_A, t, sit=1.0, jump=seat_j(MIC), armR=(95, 5, 120), armL=(50, 15, 40), head=(0, 8, 0)); MIC.set_expr('smug')
        held(PIECES[0], MIC, 'R', (0, -0.04, 0.05), (math.radians(80), 0, 0.3))
    else:
        mic_at_table(t - tm + 0.5, True, 2.0, PIECES[0])
    for k in range(3): PIECES[2 + k].location = PLATE_A.location + Vector((-0.06 + 0.06 * k, 0.02 * (k % 2), 0.03 + 0.01 * k))
    a = R_('s02', 'michel', off=-0.1)
    camseq(lt, [(0.0, ORBIT(HD(MIC), 1.5, 25, -18, 0.15, 60, 0.15)), (a, ORBIT(HD(MIC, -0.1), 1.25, -15, 14, 0.05, 58, 0.12, a, rmin=1.05))])

# ===================================================================== S03 age nine: broke a glass... and ate it
KP = SB + Vector((0.4, -0.9, 0))
def s03(lt, d):
    t = S0('s03') + lt; L_kitchen(); tb = TP('broke'); tg = TP('glass'); ti = TP('instead'); ta = TP('ate', 1)
    if t < tb:
        MICK.pose(KP, -15, t, armR=(60, 10, 70), armL=(15, 15, 20), head=(0, 6, 0)); MICK.set_expr('happy'); held(CUP, MICK, 'R', (0, -0.03, 0.0), (0, 0, 0))
    elif t < ta:
        MICK.pose(KP, -15, t, armR=(30, 25, 20), armL=(25, 25, 30), head=(18, 0, 0)); exseq(MICK, t, [(tb, 'shock'), (ti, 'think'), (TP('cleaning'), 'mystic')])
        f = clamp((t - tb) / 0.28)
        if f < 1.0: CUP.location = hand(MICK) + Vector((0, -0.05, -0.55 * f * f)); CUP.rotation_euler = (f * 2.5, 0, 0)
        else: CUP.location = PARK
    else:
        u = smooth((t - ta) / 0.3)
        MICK.pose(KP, -15, t, armR=(100 * u + 20, -10 * u, 125 * u), armL=(30, 25, 30), head=(10 - 10 * u, 0, 0)); chew(MICK, t, 7)
        bpy.context.view_layer.update(); SHARDS[0].location = hand(MICK) + Vector((0, -0.03, 0.04))
        if u > 0.8: crumbs(MICK, -15, t, 0.6, 8)
    if t >= tb + 0.28:
        for k, o in enumerate(SHARDS[1 if t >= ta else 0:]):
            a_ = k * 0.55 + 0.3; r = 0.12 + 0.05 * (k % 4) * clamp((t - tb - 0.28) / 0.2) * 2
            o.location = KP + Vector((0.12 + r * math.cos(a_), -0.22 + r * math.sin(a_) * 0.7, 0.006)); o.rotation_euler = (0, 0, k * 1.1)
    if t >= ti:   # mom with the broom
        p, mv = walkpos(SB + Vector((2.8, -1.0, 0)), SB + Vector((1.35, -0.75, 0)), t, ti, 0.6)
        MOM.pose(p, -90 if mv else -70, t, walk=2.2 if mv else 0.0, armR=(60, 10, 60), armL=(50, 10, 70) if t < ta else (150, 30, 20), head=(0, 0, 0))
        exseq(MOM, t, [(ti, 'angry'), (ta, 'shock'), (ta + 0.35, 'scream')])
        bpy.context.view_layer.update(); BROOM.location = hand(MOM) + Vector((0, -0.05, -0.2)); BROOM.rotation_euler = (0, math.radians(-15), 0)
    a = R_('s03', 'broke', off=-0.15); b = R_('s03', 'instead', off=-0.12); c_ = R_('s03', 'ate', off=-0.12)
    camseq(lt, [(0.0, ORBIT(HD(MICK), 1.4, 20, -15, 0.2, 62, 0.1, rmin=1.0)),
                (a, LINE(KP + Vector((-0.6, -1.5, 0.5)), KP + Vector((-0.4, -1.3, 0.45)), KP + Vector((0.1, -0.2, 0.25)), KP + Vector((0.1, -0.2, 0.25)), a, a + 1.0, 64, 60)),
                (b, LINE(KP + Vector((-0.4, -2.6, 1.3)), KP + Vector((-0.2, -2.3, 1.2)), KP + Vector((0.6, 0.0, 0.8)), KP + Vector((0.5, 0, 0.8)), b, b + 1.2, 66, 62)),
                (c_, ORBIT(HD(MICK), 1.15, -20, 16, 0.05, 58, 0.15, c_, rmin=0.9))])

# ===================================================================== S04 doctors: stomach walls twice as thick
DOCP = SCC + Vector((-1.5, 2.15, 0)); MICP4 = EXAM + Vector((0, -0.75, 0))
def s04(lt, d):
    t = S0('s04') + lt; L_doc(); tw = TP('the walls'); tt = TP('twice'); tn = TP('normal')
    MIC.pose(MICP4, -20, t, sit=1.0, jump=0.56 + 0.04 - 0.0945 * MIC.H, armR=eatarm(t, 1.2)[0], armL=(40, 20, 40)); chew(MIC, t, 5)
    held(PIECES[1], MIC, 'R', (0, -0.04, 0.03), (math.radians(80), 0, 0.2))
    if eatarm(t, 1.2)[1] > 0.7: crumbs(MIC, -20, t, 0.6)
    ptr_tgt = XRAY_P + Vector((0.75, -0.05, 0.1)) if t < tn else XRAY_P + Vector((-0.7, -0.05, 0.1))
    if t < tw:
        DOC.pose(DOCP, 160, t, armR=(20, 10, 20), armL=(150, 20, 110), head=(-10, 10, 0)); DOC.set_expr('think')
    else:
        DOC.pose(DOCP, 120 if t < tn else 150, t, armR=(100, 20, 15), armL=(20, 10, 20), head=(0, 0, 0))
        exseq(DOC, t, [(tw, 'talk'), (tt, 'shock'), (tn, 'talk2'), (tn + 0.4, 'grin')])
        bpy.context.view_layer.update(); hp = hand(DOC); dv = (ptr_tgt - hp).normalized()
        POINTER.location = hp; POINTER.rotation_euler = dv.to_track_quat('Z', 'Y').to_euler()
    a = R_('s04', 'the walls', off=-0.12); b = R_('s04', 'twice', off=-0.1); c_ = R_('s04', 'normal', off=-0.12)
    camseq(lt, [(0.0, LINE(SCC + Vector((1.2, -2.5, 1.9)), SCC + Vector((0.6, -2.2, 1.7)), SCC + Vector((0.0, 1.2, 1.3)), SCC + Vector((0.2, 1.0, 1.3)), 0.0, a, 70, 66)),
                (a, LINE(XRAY_P + Vector((0.3, -2.4, -0.2)), XRAY_P + Vector((0.6, -1.7, -0.1)), XRAY_P + Vector((0.2, 0, 0)), XRAY_P + Vector((0.7, 0, 0)), a, b + 0.3, 62, 56)),
                (c_, ORBIT(HD(DOC), 1.4, -20, 18, 0.15, 62, 0.1, c_, rmin=1.1))])

# ===================================================================== S05 so he turned it into a job (poster)
MSP = POSTER_P + Vector((1.25, -0.35, 0))
def s05(lt, d):
    t = S0('s05') + lt; L_stage(); tj = TP('job')
    u = smooth((t - tj + 0.2) / 0.3)
    MICS.pose(MSP, -20, t, armL=(90 * u + 20, 40 + 40 * u, 20), armR=(90 * u + 20, 40 + 40 * u, 20), head=(0, -8 * u, 0), jump=0.08 * math.sin(clamp((t - tj + 0.2) / 0.3) * math.pi))
    exseq(MICS, t, [(0, 'smug'), (tj - 0.2, 'laugh')])
    camseq(lt, [(0.0, LINE(POSTER_P + Vector((0.4, -2.6, 1.6)), POSTER_P + Vector((0.8, -3.3, 1.5)), POSTER_P + Vector((0.4, 0, 1.5)), POSTER_P + Vector((0.75, -0.2, 1.3)), 0.0, d, 60, 66))])

# ===================================================================== S06 the show: razor blades, light bulbs, dinner plates; people paid
SHOWP = STG + Vector((0, -0.7, 0))
AUD = [(SD.x + x + 0.3 * (r % 2), SD.y + y) for r, y in enumerate((-0.9, -2.0, -3.1)) for x in (-4.2, -3.0, -1.8, -0.6, 0.6, 1.8, 3.0, 4.2)]
def s06(lt, d):
    t = S0('s06') + lt; L_stage(); tr = TP('razor'); tl = TP('light'); tdp = TP('dinner'); tc = TP('like'); tp = TP('people')
    arm, u = eatarm(t, 1.8)
    if t < tr: MICS.pose(SHOWP, 0, t, armL=(140, 40, 10), armR=(140, 40, 10)); MICS.set_expr('laugh')
    else:
        MICS.pose(SHOWP, 0, t, armR=arm, armL=(40, 30, 40) if t < tp else (150, 35, 15)); chew(MICS, t, 7)
        it = BLADES[0] if t < tl else (BULB if t < tdp else DPLATE)
        held(it, MICS, 'R', (0, -0.05, 0.04), (math.radians(80), 0, 0) if it is not BULB else (0, 0, 0))
        if it is DPLATE: k = 1 - 0.25 * int((t - tdp) * 1.8); DPLATE.scale = (max(0.25, k), max(0.25, k), 1)
        if u > 0.7: crumbs(MICS, 0, t, 0.8)
    crowd_place(AUD, t, cheer=1.0 if t > tp else 0.0)
    if t > tp:
        for k, o in enumerate(COINS):
            f = ((t - tp) * 1.2 + k / 18) % 1.0; src = Vector((AUD[k % len(AUD)][0], AUD[k % len(AUD)][1], 1.4))
            o.location = src.lerp(SD + Vector((5.4, -2.0, 2.0)), f) + Vector((0, 0, 1.6 * math.sin(f * math.pi))); o.rotation_euler = (t * 8 + k, 0, 0)
    a = R_('s06', 'razor', off=-0.12); b = R_('s06', 'light', off=-0.12); c_ = R_('s06', 'dinner', off=-0.12); e = R_('s06', 'like', off=-0.12); f_ = R_('s06', 'people', off=-0.12)
    camseq(lt, [(0.0, LINE(SD + Vector((1.5, -4.6, 2.4)), SD + Vector((0.8, -3.2, 2.0)), SHOWP + Vector((0, 0, 1.2)), SHOWP + Vector((0, 0, 1.3)), 0.0, a, 70, 62)),
                (a, ORBIT(HD(MICS), 1.5, -25, 20, 0.1, 60, 0.1, a, rmin=1.1)),
                (b, ORBIT(HD(MICS), 1.3, 25, -20, 0.05, 58, 0.1, b, rmin=1.05)),
                (c_, ORBIT(HD(MICS), 1.5, -15, 15, 0.1, 60, 0.1, c_, rmin=1.1)),
                (e, ORBIT(HD(MICS), 2.0, 20, -15, 0.2, 64, 0.1, e)),
                (f_, LINE(SD + Vector((-3.0, -4.4, 2.6)), SD + Vector((-2.2, -4.2, 2.4)), SHOWP + Vector((1.0, -2.0, 1.2)), SHOWP + Vector((0.8, -1.6, 1.3)), f_, f_ + 1.4, 72, 68))])

# ===================================================================== S07 then he got hungrier
HUNGP = item_spot(0) + Vector((2.2, -1.6, 0))
def s07(lt, d):
    t = S0('s07') + lt; L_yard(); th = TP('hungrier')
    MIC.pose(HUNGP, -25, t, armL=(35, -5, 95), armR=(35, -5, 95), head=(-6, 0, 12 * math.sin(t * 6)), lean=6)
    exseq(MIC, t, [(0, 'worried'), (th, 'grin')]); growl(MIC, -25, t)
    if t > th: sweat(MIC, t)
    camseq(lt, [(0.0, ORBIT(lambda: MIC.headw() + Vector((0, 0, -0.35)), 1.9, -10, 16, 0.1, 62, 0.15, rmin=1.4))])

# ===================================================================== S08 the list: 18 bicycles ... a coffin. with the handles
def s08(lt, d):
    t = S0('s08') + lt; L_yard()
    ts = [S0('s08'), TP('fifteen') - 0.12, TP('seven') - 0.12, TP('six') - 0.12, TP('two') - 0.12, TP('a pair') - 0.12, TP('and a coffin') - 0.12]
    i = max(k for k in range(7) if t >= ts[k]); th = TP('handles')
    p = item_spot(i) + Vector((1.6, -1.3, 0)); yaw = -30
    arm, u = eatarm(t, 1.7)
    if i == 6 and t > th - 0.1:
        MIC.pose(p, yaw, t, armR=arm, armL=(30, 20, 30)); chew(MIC, t, 7); held(HANDLE, MIC, 'R', (0, -0.04, 0.03), (0, math.radians(90), math.radians(yaw)))
    else:
        MIC.pose(p, yaw, t, armR=arm, armL=(30, 20, 30) if i % 2 else (60, 30, 80)); chew(MIC, t, 7)
        held(PIECES[(i % 2)], MIC, 'R', (0, -0.04, 0.03), (math.radians(80), 0, t))
        if i == 6 and t > TP('coffin'): MIC.set_expr('mystic')
    if u > 0.7: crumbs(MIC, yaw, t, 0.8)
    segs = []
    for k in range(7):
        c = item_spot(k) + Vector((0.8, -0.6, 1.0)); a0 = 18 if k % 2 else -18
        segs.append((ts[k] - S0('s08'), ORBIT(c, 4.0, a0, -10 if k % 2 else 10, 0.5, 64, 0.08, ts[k] - S0('s08'), 0.1, 3.0)))
    if t > th - 0.1: segs.append((th - 0.1 - S0('s08'), ORBIT(HD(MIC, -0.1), 1.3, -20, 15, 0.05, 58, 0.1, th - 0.1 - S0('s08'), rmin=1.05)))
    camseq(lt, segs)

# ===================================================================== S09 then came the big one. a real airplane
BIGP = SA + Vector((1.6, -3.4, 0))
def s09(lt, d):
    t = S0('s09') + lt; L_hangar(); tb = TP('big'); tr = TP('real')
    MIC.pose(BIGP, 180 if t < tr + 0.3 else 180 - 150 * smooth((t - tr - 0.3) / 0.35), t, armL=(60, -10, 100), armR=(60, -10, 100 + 15 * math.sin(t * 14)), head=(-12, 0, 0))
    exseq(MIC, t, [(0, 'shock'), (tb, 'mystic'), (tr + 0.3, 'laugh')])
    PROP.rotation_euler = (t * 3.0, 0, 0)
    a = R_('s09', 'real', off=-0.12)
    camseq(lt, [(0.0, LINE(BIGP + Vector((0.6, -1.8, 0.5)), BIGP + Vector((0.4, -2.6, 1.0)), AP.location + Vector((-0.5, 0, 1.5)), AP.location + Vector((-0.3, 0, 1.9)), 0.0, a, 72, 74)),
                (a, LINE(BIGP + Vector((3.4, -3.6, 1.2)), BIGP + Vector((2.6, -4.6, 3.2)), AP.location + Vector((-0.6, -1.0, 1.4)), AP.location + Vector((-0.6, -1.2, 1.6)), a, d, 74, 78))])

# ===================================================================== S10 cut into tiny pieces; a kilo a day; mineral oil; lots of water
WSP = BENCH + Vector((0.0, 0.75, 0)); YAW10 = 0
def s10(lt, d):
    t = S0('s10') + lt; L_hangar(); te = TP('every'); tk = TP('kilo'); tw = TP('washed'); tl = TP('lots')
    if t < te:   # sawing
        s = math.sin(t * 14)
        MIC.pose(WSP, YAW10, t, armR=(75 + 10 * s, -15, 70 - 15 * s), armL=(55, -5, 60), lean=10); MIC.set_expr('squint')
        bpy.context.view_layer.update(); SAW.location = hand(MIC) + Vector((-0.3, -0.05, -0.12)); SAW.rotation_euler = (0, 0, 0)
        sparks(BENCH + Vector((-0.25, -0.05, 0.95)), t)
        for k in range(6): PIECES[6 + k].location = BENCH + Vector((-0.5 + 0.09 * k, -0.15 + 0.05 * (k % 2), 0.92)); PIECES[6 + k].rotation_euler = (0, 0, k)
    elif t < tw:   # a kilo a day
        arm, u = eatarm(t, 1.8)
        MIC.pose(WSP + Vector((0.5, 0, 0)), YAW10, t, armR=arm, armL=(60, 0, 60)); chew(MIC, t, 7)
        held(PIECES[0], MIC, 'R', (0, -0.04, 0.03), (math.radians(80), 0, t))
        if u > 0.7: crumbs(MIC, YAW10, t, 0.8)
    else:   # oil, then water
        drink = OIL if t < tl else WATER; other = WATER if t < tl else OIL; t0 = tw if t < tl else tl
        u = smooth((t - t0) / 0.35)
        MIC.pose(WSP + Vector((-0.4, 0, 0)), YAW10, t, armR=(60 + 90 * u, -12 * u, 60 + 40 * u), armL=(40, 10, 40), head=(-30 * u, 0, 0), lean=-10 * u)
        MIC.set_expr('content' if u > 0.5 else 'happy')
        bpy.context.view_layer.update(); drink.location = hand(MIC) + Vector((0, -0.08, -0.05)); drink.rotation_euler = (math.radians(-120 * u), 0, 0)
        other.location = (BENCH + Vector((-0.9, 0.15, 0.9))) if other is WATER else (BENCH + Vector((-0.4, 0.1, 0.9)))
        if drink is OIL: WATER.location = BENCH + Vector((-0.9, 0.15, 0.9))
    if t < tw: OIL.location = BENCH + Vector((-0.4, 0.1, 0.9)); WATER.location = BENCH + Vector((-0.9, 0.15, 0.9))
    a = R_('s10', 'every', off=-0.12); b = R_('s10', 'kilo', off=-0.12); c_ = R_('s10', 'washed', off=-0.12); e = R_('s10', 'lots', off=-0.12)
    camseq(lt, [(0.0, ORBIT(lambda: BENCH + Vector((-0.1, 0.2, 1.3)), 2.0, -15, 15, 0.3, 64, 0.12, rmin=1.5)),
                (a, ORBIT(HD(MIC), 1.5, 20, -15, 0.1, 60, 0.1, a)),
                (b, LINE(SCALE_P + Vector((0.3, -1.1, 0.5)), SCALE_P + Vector((0.2, -0.8, 0.4)), SCALE_P + Vector((0, 0, 0.1)), SCALE_P + Vector((0, 0, 0.1)), b, b + 1.0, 56, 50)),
                (b + 1.15, ORBIT(HD(MIC), 1.4, -20, 15, 0.1, 60, 0.1, b + 1.15)),
                (c_, ORBIT(HD(MIC, -0.1), 1.35, 15, -12, 0.05, 60, 0.1, c_, rmin=1.05)),
                (e, ORBIT(HD(MIC, -0.1), 1.6, -20, 15, 0.1, 62, 0.1, e, rmin=1.2))])

# ===================================================================== S11 two years: wings, wheels, seats... everything
def s11(lt, d):
    t = S0('s11') + lt; L_hangar(); ty = TP('two', 2); tw = TP('wings'); twh = TP('wheels'); tse = TP('seats'); tev = TP('everything')
    yrs = 'cal_1978.png' if t < ty else ('cal_1979.png' if t < ty + 0.35 else 'cal_1980.png'); texswap(CAL_M, TX + yrs)
    for k, o in enumerate(CALPAGES[:4]):
        f = (t - ty - k * 0.12) / 0.7
        if 0 < f < 1: o.location = CAL.location + Vector((0.4 * f + 0.2 * k, -0.1 - 0.6 * f, -2.0 * f * f)); o.rotation_euler = (math.radians(90 + 70 * f), f * 2, 0)
    def pop(g, tt):
        k = 1 - smooth((t - tt) / 0.25); g.scale = (k, k, k) if k > 0.001 else (0, 0, 0)
    pop(P_WINGS, tw); pop(P_WHEELS, twh); pop(P_BODY, tev); pop(P_TAIL, tev)
    AP.location.z = -0.3 * smooth((t - twh) / 0.25)
    SEATS.location = TABLE_A + Vector((1.8, 0.4, 0)); ks = 1 - smooth((t - tse) / 0.25); SEATS.scale = (ks, ks, ks) if ks > 0.001 else (0, 0, 0)
    if t < tev: mic_at_table(t, True, 1.8, PIECES[0])
    else:
        u = smooth((t - tev) / 0.4)
        MIC.pose(CHAIR_A, YAW_A, t, sit=1.0, jump=seat_j(MIC), armL=(30, 10, 90 * u), armR=(30, 10, 90 * u), lean=-12 * u, head=(-14 * u, 0, 0)); MIC.set_expr('calm' if u > 0.5 else 'laugh')
    for g, tt in [(P_WINGS, tw), (P_WHEELS, twh), (SEATS, tse), (P_BODY, tev)]:
        if 0 < t - tt < 0.45:
            c = (AP.location + Vector((-1.4, 0, 2.4))) if g is P_WINGS else ((AP.location + Vector((-1.0, -1.0, 0.4))) if g is P_WHEELS else (SEATS.location + Vector((0, 0, 0.6)) if g is SEATS else AP.location + Vector((0, 0, 1.3))))
            sparks(c, t, 0.3, 16, 0.8); break
    camseq(lt, [(0.0, LINE(SA + Vector((-3.6, -6.2, 3.0)), SA + Vector((-2.2, -6.2, 2.8)), SA + Vector((-1.4, 2.0, 1.8)), SA + Vector((-0.6, 1.6, 1.6)), 0.0, d, 74, 70))])

# ===================================================================== S12 like finishing your vegetables... with a propeller
KIDP = TABLE_B + Vector((0, 0.75, 0)); MOMP = SB + Vector((1.25, -0.2, 0))
def s12(lt, d):
    t = S0('s12') + lt; L_kitchen(); tv = TP('vegetables'); te = TP('except'); tp = TP('propeller')
    KID2.pose(KIDP, 0, t, sit=1.0, jump=seat_j(KID2), armL=(60, 10, 50), armR=(60, 10, 50) if t < te else (70, 20, 20), head=(8, 0, 0) if t < te else (-6, 0, 0))
    exseq(KID2, t, [(0, 'worried'), (te, 'scared'), (tp, 'shock')])
    MOM.pose(MOMP, yaw_to(MOMP, KIDP), t, armR=(95, 10, 10) if t < te else (40, 10, 30), armL=(35, -5, 95)); exseq(MOM, t, [(0, 'angry'), (tv, 'talk'), (te, 'neutral'), (tp, 'shock')])
    pp = TABLE_B + Vector((0, 0.15, 0.645)); PLATE_B.location = pp
    lift = smooth((t - tp) / 0.6) * 1.0
    BROC.location = pp + Vector((0.05 * math.sin(t * 9) * (lift > 0), 0, 0.01 + lift + 0.03 * abs(math.sin(t * 12)) * (t > te)))
    PROP2.rotation_euler = (0, 0, t * (40 if t > te else 0))
    a = R_('s12', 'except', off=-0.12); b = R_('s12', 'propeller', off=-0.12)
    camseq(lt, [(0.0, LINE(SB + Vector((-0.6, -2.4, 1.6)), SB + Vector((-0.3, -1.9, 1.5)), TABLE_B + Vector((0.4, 0.4, 0.9)), TABLE_B + Vector((0.3, 0.4, 0.95)), 0.0, a, 66, 62)),
                (a, LINE(pp + Vector((0.4, -0.9, 0.35)), pp + Vector((0.25, -0.7, 0.3)), pp + Vector((0, 0, 0.18)), pp + Vector((0, 0, 0.22)), a, b, 52, 48)),
                (b, LINE(SB + Vector((-0.8, -2.2, 1.0)), SB + Vector((-0.6, -2.0, 1.1)), pp + Vector((0, 0, 0.7)), pp + Vector((0, 0, 1.0)), b, b + 1.0, 66, 66))])

# ===================================================================== S13 the record book gave him a brass plaque
OFFP = STG + Vector((1.3, -0.6, 0)); MP13 = STG + Vector((-0.5, -0.7, 0))
def s13(lt, d):
    t = S0('s13') + lt; L_stage(); tg = TP('gave'); tf = TP('for the'); ts = TP('strangest'); tw = TP('world')
    p, mv = walkpos(STG + Vector((4.0, -0.4, 0)), OFFP, t, S0('s13'), max(0.4, tg - S0('s13')))
    OFF.pose(p, yaw_to(OFFP, MP13) if not mv else -90, t, walk=2.0 if mv else 0.0, armL=(70, -5, 70), armR=(70, -5, 70) if t < tf else (30, 10, 20)); exseq(OFF, t, [(0, 'happy'), (tg, 'talk'), (tf, 'grin')])
    if t < tf:
        MICS.pose(MP13, yaw_to(MP13, OFFP), t, armL=(30, 20, 30), armR=(30, 20, 30)); MICS.set_expr('shock' if t > tg else 'happy')
        bpy.context.view_layer.update(); PLAQUE.location = hands(OFF) + fv(yaw_to(OFFP, MP13)) * 0.12 + Vector((0, 0, 0.12)); PLAQUE.rotation_euler = (0, 0, math.radians(yaw_to(OFFP, MP13)))
    else:
        u = smooth((t - tf) / 0.4); up = smooth((t - tw) / 0.3)
        MICS.pose(MP13, yaw_to(MP13, OFFP) * (1 - u), t, armL=(80 + 70 * up, -5, 80 - 60 * up), armR=(80 + 70 * up, -5, 80 - 60 * up)); exseq(MICS, t, [(tf, 'happy'), (ts, 'laugh')])
        bpy.context.view_layer.update(); PLAQUE.location = hands(MICS) + fv(0) * 0.1 + Vector((0, 0, 0.1 + 0.15 * up)); PLAQUE.rotation_euler = (0, 0, 0)
    if t > ts: confetti(STG + Vector((0, -0.6, 0)), t, 40, 3.0, 4.2)
    crowd_place(AUD, t, cheer=1.0 if t > ts else 0.0)
    a = R_('s13', 'gave', off=-0.12); b = R_('s13', 'strangest', off=-0.12)
    camseq(lt, [(0.0, LINE(SD + Vector((2.6, -3.2, 2.2)), SD + Vector((1.6, -2.6, 2.0)), STG + Vector((0.6, -0.6, 1.2)), STG + Vector((0.4, -0.6, 1.2)), 0.0, a, 66, 62)),
                (a, ORBIT(lambda: PLAQUE.location.copy(), 1.4, 20, -15, 0.05, 56, 0.1, a, rmin=1.1)),
                (b, ORBIT(HD(MICS, -0.15), 1.9, -15, 15, 0.1, 62, 0.1, b, rmin=1.4))])

# ===================================================================== S14 so he ate the plaque
def s14(lt, d):
    t = S0('s14') + lt; L_stage(); tb = [TP('ate', 4), TP('plaque', 2), TP('plaque', 2) + 0.35]
    OFF.pose(OFFP, yaw_to(OFFP, MP13), t, armL=(35, -5, 95), armR=(35, -5, 95)); OFF.set_expr('shock' if t > tb[0] else 'happy')
    MICS.pose(MP13, 0, t, armL=(85, -5, 90), armR=(85, -5, 90), head=(8, 0, 0)); chew(MICS, t, 7)
    bpy.context.view_layer.update(); PLAQUE.location = mouth(MICS, 0) + Vector((0.15, -0.12, -0.05)); PLAQUE.rotation_euler = (0, 0, 0)
    for k, (o, b) in enumerate(PLQ):
        gone = t > tb[k]; o.hide_render = gone; b.hide_render = gone
    if t > tb[0]: crumbs(MICS, 0, t, 1.0)
    crowd_place(AUD, t)
    camseq(lt, [(0.0, ORBIT(HD(MICS, -0.12), 1.25, 15, -15, 0.0, 56, 0.12, rmin=1.0))])

# ===================================================================== S15 the craziest part: only two foods made him sick
CHAIR_B = TABLE_B + Vector((0, 0.75, 0)); CL1 = TABLE_B + Vector((-0.3, 0.05, 0.645)); CL2 = TABLE_B + Vector((0.3, 0.05, 0.645))
def s15(lt, d):
    t = S0('s15') + lt; L_kitchen(); tc = TP('craziest'); t2 = TP('two', 3); ts = TP('sick')
    PLATE_B.location = CL1; DPLATE.location = CL2; CLOCHE.location = CL1 + Vector((0, 0, 0.02)); CLOCHE2.location = CL2 + Vector((0, 0, 0.02))
    u2 = smooth((t - t2) / 0.3)
    MIC.pose(CHAIR_B, 0, t, sit=1.0, jump=seat_j(MIC), armL=(50, 15, 40), armR=(55 + 95 * u2, 15, 40 - 30 * u2), head=(0, 6 * math.sin(t * 3), 0))
    exseq(MIC, t, [(0, 'happy'), (tc, 'mystic'), (t2, 'smug'), (ts - 0.1, 'worried')])
    for k, o in enumerate(QMARK[:2]):
        if t > t2: f = smooth((t - t2 - 0.15 * k) / 0.3); o.location = (CL1 if k == 0 else CL2) + Vector((0, 0.15, 0.85 + 0.1 * f + 0.03 * math.sin(t * 5 + k))); o.scale = (0.2 * 0.8 * f + 1e-4, 0.25 * 0.8 * f + 1e-4, 1)
    a = R_('s15', 'craziest', off=-0.12); b = R_('s15', 'two', 3, off=-0.12)
    camseq(lt, [(0.0, LINE(SB + Vector((1.6, -2.4, 1.8)), SB + Vector((0.9, -1.9, 1.5)), TABLE_B + Vector((0, 0.4, 0.9)), TABLE_B + Vector((0, 0.5, 1.0)), 0.0, a, 66, 60)),
                (a, ORBIT(HD(MIC), 1.5, 20, -15, 0.1, 60, 0.1, a, rmin=1.15)),
                (b, LINE(TABLE_B + Vector((0.2, -1.6, 1.2)), TABLE_B + Vector((0.1, -1.4, 1.15)), TABLE_B + Vector((0, 0.3, 0.9)), TABLE_B + Vector((0, 0.35, 0.95)), b, b + 1.5, 62, 58))])

# ===================================================================== S16 bananas. and hard boiled eggs (turns green)
def s16(lt, d):
    t = S0('s16') + lt; L_kitchen(); tb = TP('bananas'); te = TP('hard')
    PLATE_B.location = CL1; DPLATE.location = CL2
    l1 = smooth((t - tb + 0.05) / 0.25); l2 = smooth((t - te + 0.05) / 0.25)
    CLOCHE.location = CL1 + Vector((-0.15 * l1, 0.1 * l1, 0.02 + 0.45 * l1)); CLOCHE.rotation_euler = (math.radians(-25 * l1), 0, 0)
    CLOCHE2.location = CL2 + Vector((0.15 * l2, 0.1 * l2, 0.02 + 0.45 * l2)); CLOCHE2.rotation_euler = (math.radians(-25 * l2), 0, 0)
    BANANA.location = CL1 + Vector((-0.08, 0, 0.03)); BANANA.rotation_euler = (math.radians(90), 0, 0.2); EGGS.location = CL2 + Vector((0, 0.02, 0.02))
    g = 0.55 * smooth((t - tb - 0.1) / 0.35) + 0.45 * smooth((t - te - 0.1) / 0.35); MIC.set_sick(g)
    sway = math.sin(t * 5) * 10 * smooth((t - te) / 0.3)
    MIC.pose(CHAIR_B, 0, t, sit=1.0, jump=seat_j(MIC), armL=(40, 20, 100 * l1), armR=(40, 20, 100 * l1), head=(10 * l2, sway, 0), lean=-10 * l2)
    exseq(MIC, t, [(0, 'worried'), (tb + 0.1, 'scared'), (te + 0.1, 'dizzy')])
    if t > tb + 0.2: sweat(MIC, t)
    if t > te + 0.2: stars(MIC, t)
    a = R_('s16', 'hard', off=-0.12)
    camseq(lt, [(0.0, ORBIT(lambda: (MIC.headw() * 0.55 + CL1 * 0.45), 1.6, -15, 12, 0.1, 62, 0.12, rmin=1.25)),
                (a, ORBIT(HD(MIC, -0.08), 1.3, 18, -14, 0.05, 58, 0.15, a, rmin=1.0))])

PLAN = [('s01', s01, 0.0), ('s02', s02, TP('his name') - 0.12), ('s03', s03, TP('when he was') - 0.12), ('s04', s04, TP('doctors') - 0.12),
        ('s05', s05, TP('so he turned') - 0.12), ('s06', s06, TP('on stage') - 0.12), ('s07', s07, TP('then he got') - 0.12), ('s08', s08, TP('he ate eighteen') - 0.12),
        ('s09', s09, TP('then came') - 0.12), ('s10', s10, TP('he cut') - 0.12), ('s11', s11, TP('it took') - 0.12), ('s12', s12, TP('you see') - 0.12),
        ('s13', s13, TP('the guinness') - 0.12), ('s14', s14, TP('so he ate') - 0.12), ('s15', s15, TP("but here's") - 0.12), ('s16', s16, TP('bananas') - 0.12)]
for i, (n, fn, t0) in enumerate(PLAN):
    t1 = PLAN[i + 1][2] if i + 1 < len(PLAN) else END
    _SH[n] = t0; shot(n, t0, t1, fn)
