# ===================================================================== K14 EINSTEIN BRAIN — 16 scenes (appended after shots_base.py)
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
def L_study(): setbox(SA, 3.7, 2.7, 0.35, 3.3); sky('#FFE2B0', '#FFC880', 1.0, 0.32, 0.0); only_lights(['saL', 'saF']); charlight(0.42, 12)
def L_hosp(dim=1.0): setbox(SB, 3.7, 3.2, 0.35, 3.3); sky('#C8FFE0', '#6AA88A', 1.0, 0.3, 0.0); only_lights(['sbL', 'sbF']); SB_L.data.energy *= dim; charlight(0.42, 11)
def L_son(): setbox(SCC, 3.7, 2.7, 0.35, 3.1); sky('#FFE6C0', '#FFC880', 1.0, 0.3, 0.0); only_lights(['scL', 'scF']); charlight(0.4, 10)
def L_ext(): setbox(SD + Vector((0, -6, 0)), 14, 6.5, 0.4, 10); sky('#BFE3FF', '#3F8FE0', 1.0, 0.45, 3.6, '#FFF1D6', 50, -30); only_lights([]); charlight(0.34, 8)
def L_office(night=False):
    setbox(SE, 3.7, 2.7, 0.35, 2.9); sky('#3B20A1' if night else '#FFE2B0', '#1A0848' if night else '#FFC880', 1.0, 0.25 if night else 0.3, 0.0)
    only_lights(['seL', 'seF', 'seN'] if night else ['seL', 'seF'])
    if night: SE_N.data.energy = 220; SE_F.data.energy = 40; SE_L.data.energy = 0
    charlight(0.45 if night else 0.42, 11)
def L_kids(): setbox(SF, 3.2, 2.7, 0.35, 2.9); sky('#FFF4D8', '#8EC8F0', 1.0, 0.3, 0.0); only_lights(['sfL']); charlight(0.36, 7)
def L_road(): BOX[0] = None; sky('#FFD8A0', '#5A9AE8', 1.0, 0.45, 4.0, '#FFE6C0', 40, -20); only_lights(['sgL']); charlight(0.34, 8)
def L_porch(): setbox(SH_ + Vector((0, -5, 0)), 12, 6, 0.4, 8); sky('#BFE3FF', '#3F8FE0', 1.0, 0.45, 3.6, '#FFF1D6', 50, -30); only_lights([]); charlight(0.34, 8)
def L_lab(): setbox(SI, 3.7, 2.7, 0.35, 3.1); sky('#F0F8FF', '#C8E0F0', 1.0, 0.3, 0.0); only_lights(['siL', 'siF']); charlight(0.36, 8)
def L_museum(): setbox(SJ, 4.7, 3.7, 0.35, 3.7); sky('#3A2A60', '#1A0848', 1.0, 0.25, 0.0); only_lights(['sjL', 'sjF', 'sjP']); charlight(0.46, 12)
def L_stage(): setbox(SK + Vector((0, -1.5, 0)), 7.5, 4.5, 0.4, 6); sky('#3A1A60', '#1A0848', 1.0, 0.22, 0.0); only_lights(['spot', 'skF']); charlight(0.45, 12)

def pre_all(t):
    DUSTT[0] = t; hide_all()
    texswap(CAL_M, TX + 'cal_1955.png'); texswap(CALF_M, TX + 'cal_MON.png')
    BLANKET.location = BED + Vector((0.3, 0, 1.18)); BLANKET.scale = (1, 1, 1.6)
    CR_LID.rotation_euler = (0, 0, 0); TRUNK_LID.rotation_euler = (0, 0, 0); H_DOOR.rotation_euler = (0, 0, 0)
    HD_L.rotation_euler = (0, 0, 0); HD_R.rotation_euler = (0, 0, 0); BEAM.rotation_euler = (0, 0, 0)
    BRAIN.scale = (1, 1, 1); BRAIN.rotation_euler = (0, 0, 0)
    set_face(_crowd_head, 'happy')
    for C in ALLC: C.set_expr('neutral')
def texswap(m, path): m.node_tree.nodes['Image Texture'].image = img(path)
def hand(C, side='R'): bpy.context.view_layer.update(); return C.handw(side)
def hands(C): return (hand(C, 'R') + hand(C, 'L')) * 0.5
def sweat(C, t, on=True):
    if not on: return
    h = C.headw()
    for k, o in enumerate(SWEAT[:4]):
        ph = (t * 1.3 + k * 0.25) % 1.0; s = -1 if k % 2 else 1
        o.location = h + Vector((s * C.R * (0.9 + 0.1 * k % 2), -C.R * 0.3, C.R * (0.5 - 1.1 * ph)))
def sparks(c, t, r0=0.3, n=16, up=0.5):
    for k, o in enumerate(SPARK[:n]):
        a_ = k * 0.39 + t * 1.5; r = r0 + 0.25 * ((t * 0.8 + k * 0.1) % 1.0)
        o.location = Vector(c) + Vector((r * math.cos(a_), r * math.sin(a_), -0.1 + up * ((t * 0.6 + k * 0.13) % 1.0)))
def puffs(C, t, k0=1.0):
    h = C.headw()
    for k, o in enumerate(STEAM[:6]):
        f = (t * 1.6 + k / 6) % 1.0; s = -1 if k % 2 else 1
        o.location = h + Vector((s * C.R * (0.7 + 0.6 * f), 0, C.R * (0.9 + 2.2 * f))); r = C.R * 0.45 * (0.4 + f) * k0; o.scale = (r, r, r)
def talkflap(C, t, base='talk', alt='neutral', rate=6.5):
    C.set_expr(base if int(t * rate) % 2 == 0 else alt)
def mix(a, b, k): return a + (b - a) * clamp(k)
def walkpos(p0, p1, t, t0, dur):
    u = clamp((t - t0) / dur); return Vector(p0).lerp(Vector(p1), u), (0.0 < u < 1.0)
def brain_glow(p, e=60): BRAIN_GLOW.location = Vector(p) + Vector((0, -0.3, 0.3)); BRAIN_GLOW.data.energy = e
def jar_brain(p):
    """the big jar with the whole brain inside, standing at p"""
    BIGJAR.location = p; BRAIN.location = Vector(p) + Vector((0, 0, 0.2)); BRAIN.rotation_euler = (0, 0, 0)
def in_bed():
    EINB.pose(BED + Vector((0.62, 0, 1.3)), 90, 0.0, lie=1.0, armL=(0, 8, 0), armR=(0, 8, 0), bob=0.0); EINB.set_expr('sleep')

# ===================================================================== S01 HOOK: the smartest man -> died -> a doctor stole his brain
EP = SA + Vector((0.3, 1.9, 0))        # Einstein at the chalkboard
def s01(lt, d):
    t = S0('s01') + lt; ts = TP('smartest'); td = TP('died'); tdoc = TP('a doctor'); tst = TP('stole')
    if t < td:
        L_study(); tu = smooth((t - ts) / 0.35)
        EIN.pose(EP, 180 + 160 * tu, t, armR=(135 - 60 * tu + 6 * math.sin(t * 14) * (1 - tu), 10, 25), armL=(15, 15, 20) if tu < 0.5 else (60, 30, 70), head=(0, 0, -20 * (1 - tu)))
        exseq(EIN, t, [(0, 'think'), (ts, 'grin'), (TP('world'), 'laugh')])
        bpy.context.view_layer.update(); CHALK.location = hand(EIN) + Vector((0, 0.03, 0.02))
        a = R_('s01', 'smartest', off=-0.15)
        camseq(lt, [(0.0, LINE(SA + Vector((1.6, -0.9, 2.0)), SA + Vector((1.0, 0.3, 1.8)), BOARD_P + Vector((-0.6, 0, -0.1)), BOARD_P + Vector((-0.2, 0, -0.2)), 0.0, a, 66, 60)),
                    (a, ORBIT(HD(EIN), 1.5, -20, 25, 0.25, 64, 0.15, a))])
        return
    L_hosp(); in_bed()
    for k, o in enumerate(MON_LINE): o.location = MON + Vector((-0.22 + 0.05 * k, -0.18, 1.5))
    if t >= tdoc:
        p, mv = walkpos(BED + Vector((-1.3, -0.7, 0)), BED + Vector((-3.4, -2.0, 0)), t, tst + 0.15, 1.0)
        HAR.pose(p, 60 if not mv else yaw_to(BED + Vector((-1.3, -0.7, 0)), BED + Vector((-3.4, -2.0, 0))), t, walk=2.2 if mv else 0.0, armR=(165, 15, 10), armL=(40, 30, 40) if mv else (60, 20, 60), lean=8 if mv else 0)
        exseq(HAR, t, [(tdoc, 'smug'), (tst, 'laugh')])
        bpy.context.view_layer.update(); BRAIN.location = hand(HAR) + Vector((0, 0, 0.14)); BRAIN.rotation_euler = (0, 0, t * 2.0)
        sparks(BRAIN.location, t, 0.28); brain_glow(BRAIN.location, 80)
        BLANKET.location = BED + Vector((0.3, 0, 1.18))
    a = R_('s01', 'died', off=-0.12); b = R_('s01', 'a doctor', off=-0.12)
    camseq(lt, [(a, ORBIT(HD(EINB), 1.4, -60, 18, 0.5, 64, 0.1, a, rmin=1.1)),
                (b, ORBIT(lambda: hand(HAR) + Vector((0, 0, -0.2)), 1.9, -20, -35, 0.3, 70, 0.08, b, rmin=1.4))])

# ===================================================================== S02 Einstein: cremate me. no museum, no shrine, nothing
def s02(lt, d):
    t = S0('s02') + lt; L_study()
    tc = TP('he asked'); tn = TP('no museum'); tx = TP('nothing')
    P = SA + Vector((-0.4, 0.9, 0))
    if t < tn:
        EIN.pose(P, -10, t, armL=(30, 20, 40), armR=(60 + 20 * math.sin(t * 5), 25, 70), head=(0, 6, 0)); talkflap(EIN, t, 'talk', 'happy')
        if t > tc: talkflap(EIN, t, 'talk2', 'calm')
    elif t < tx:
        EIN.pose(P, -10, t, armL=(25, 20, 40), armR=(150, 20, 30 + 25 * math.sin(t * 16)), head=(0, 0, 22 * math.sin(t * 13))); exseq(EIN, t, [(tn, 'squint'), (TP('shrine') - 0.1, 'angry')])
    else:
        EIN.pose(P, -10, t, armL=(75, -5, 115), armR=(75, -5, 115), head=(-6, 0, 18)); EIN.set_expr('smug')
    a = R_('s02', 'he asked', off=-0.15); b = R_('s02', 'no museum', off=-0.15); c_ = R_('s02', 'nothing', off=-0.12)
    camseq(lt, [(0.0, ORBIT(HD(EIN), 1.6, 25, -20, 0.3, 66, 0.1)),
                (a, ORBIT(HD(EIN), 1.4, -30, 18, 0.2, 64, 0.12, a)),
                (b, ORBIT(HD(EIN, -0.15), 1.9, 10, -15, 0.3, 66, 0.1, b)),
                (c_, ORBIT(HD(EIN), 1.2, -15, 10, 0.1, 60, 0.15, c_))])

# ===================================================================== S03 autopsy: Thomas Harvey had other plans
HP = BED + Vector((-0.2, -0.95, 0))
def s03(lt, d):
    t = S0('s03') + lt; L_hosp(0.85); SHEET.location = BED + Vector((0.05, 0, 0.96)); BLANKET.location = PARK
    tt = TP('thomas'); to = TP('had other')
    rub = math.sin(t * 18)
    HAR.pose(HP, 0 if t > tt else 30, t, armL=(70 + 4 * rub, 30, 80), armR=(70 - 4 * rub, 30, 80), lean=(6 if t > to else 0), head=(4 if t > to else 0, 0, 0))
    exseq(HAR, t, [(0, 'neutral'), (tt, 'smug'), (to, 'mystic'), (TP('plans') + 0.1, 'grin')])
    a = R_('s03', 'thomas', off=-0.15); b = R_('s03', 'had other', off=-0.15)
    camseq(lt, [(0.0, LINE(SB + Vector((-3.0, -2.6, 2.4)), SB + Vector((-1.8, -2.0, 2.0)), BED + Vector((0, 0, 1.0)), HP + Vector((0, 0, 1.2)), 0.0, a, 70, 66)),
                (a, ORBIT(HD(HAR), 1.6, -25, 20, 0.25, 64, 0.12, a)),
                (b, ORBIT(HD(HAR, -0.03), 1.1, 15, -12, -0.05, 58, 0.18, b, rmin=0.95))])

# ===================================================================== S04 took out the brain and kept it. nobody asked him. not even the family
HP4 = BED + Vector((-1.45, -0.5, 0))
def s04(lt, d):
    t = S0('s04') + lt; L_hosp(0.85); SHEET.location = BED + Vector((0.05, 0, 0.96)); BLANKET.location = PARK
    to = TP('took out'); tk = TP('and just'); tn = TP('nobody')
    if t < to:
        HAR.pose(HP4, 60, t, armL=(85, 15, 40), armR=(85 + 10 * math.sin(t * 9), 15, 40), lean=22); exseq(HAR, t, [(0, 'squint'), (TP('head'), 'grin')])
    elif t < tn:
        u = smooth((t - to) / 0.35)
        HAR.pose(HP4, 60 - 50 * u, t, armL=(40, 25, 40), armR=(85 + 85 * u, 15, 10), lean=22 * (1 - u)); exseq(HAR, t, [(to, 'shock'), (to + 0.3, 'laugh'), (tk, 'happy')])
        bpy.context.view_layer.update(); BRAIN.location = hand(HAR) + Vector((0, 0, 0.14)); BRAIN.rotation_euler = (0, 0, t * 1.5)
        sparks(BRAIN.location, t, 0.3); brain_glow(BRAIN.location, 120 * u)
        if t > tk:   # hugs it close
            k = smooth((t - tk) / 0.35); HAR.pose(HP4, 10, t, armL=(70, -5, 100 * k), armR=(170 - 100 * k, 15, 10 + 90 * k))
            bpy.context.view_layer.update(); BRAIN.location = hands(HAR) + Vector((0, -0.16, 0.05)); BRAIN.rotation_euler = (0, 0, 0)
    else:
        HAR.pose(HP4, 10, t, armL=(70, -5, 100), armR=(70, -5, 100), head=(0, 0, 40 * math.sin((t - tn) * 5.0)))
        exseq(HAR, t, [(tn, 'worried'), (TP('family') - 0.1, 'scared')]); sweat(HAR, t)
        bpy.context.view_layer.update(); BRAIN.location = hands(HAR) + Vector((0, -0.16, 0.05)); brain_glow(BRAIN.location, 40)
    a = R_('s04', 'took out', off=-0.15); b = R_('s04', 'and just', off=-0.12); c_ = R_('s04', 'nobody', off=-0.12)
    camseq(lt, [(0.0, ORBIT(lambda: BED + Vector((-0.9, 0, 1.2)), 2.0, -40, 20, 0.6, 66, 0.1, 0.0, rmin=1.6)),
                (a, ORBIT(lambda: HAR.headw() + Vector((0, 0, 0.25)), 1.9, -10, 25, -0.15, 70, 0.08, a, rmin=1.5)),
                (b, ORBIT(HD(HAR, -0.1), 1.3, 20, -20, 0.1, 62, 0.14, b)),
                (c_, ORBIT(HD(HAR, -0.05), 1.15, -10, 12, 0.05, 60, 0.12, c_, rmin=0.95))])
    if t > to and t < to + 0.4: shake(0.02, t, 20)

# ===================================================================== S05 newspapers; the son is furious
SONP = ARM + Vector((0, -0.15, 0))
def s05(lt, d):
    t = S0('s05') + lt; L_son(); tn = TP('newspapers'); tf = TP("and einstein's"); tu = TP('furious')
    for k, o in enumerate(NEWS):
        f = ((t - S0('s05')) * 0.5 + k / 14) % 1.0; a_ = k * 2.4 + t * 1.2
        o.location = SONP + Vector((1.4 * math.cos(a_), 0.1 + 0.9 * math.sin(a_), 0.4 + 2.2 * f)); o.rotation_euler = (math.radians(80 + 30 * math.sin(t * 3 + k)), t * 2 + k, a_)
    if t < tu:
        SON.pose(SONP, 0, t, sit=1.0, armL=(80, 15, 60), armR=(80, 15, 60))
        bpy.context.view_layer.update(); NEWSBIG.location = hands(SON) + Vector((0, -0.12, 0.25)); NEWSBIG.rotation_euler = (math.radians(90), 0, 0)
        SON.set_expr('neutral')
        if t > tf:
            k = smooth((t - tf) / 0.3); NEWSBIG.location.z -= 0.45 * k; SON.set_expr('squint')
    else:
        j = smooth((t - tu) / 0.25)
        SON.pose(SONP + Vector((0, -0.5 * j, 0)), 0, t, sit=1 - j, armL=(150, 30, 20), armR=(150, 30, 20 + 40 * math.sin(t * 20)), jump=0.15 * abs(math.sin(t * 10)) * j)
        SON.set_expr('angry' if int(t * 6) % 2 else 'scream'); puffs(SON, t)
        bpy.context.view_layer.update(); NEWSBIG.location = hand(SON) + Vector((0, -0.05, 0.3)); NEWSBIG.rotation_euler = (math.radians(90), math.radians(20 * math.sin(t * 20)), 0)
    a = R_('s05', "and einstein's", off=-0.15); b = R_('s05', 'furious', off=-0.12)
    camseq(lt, [(0.0, LINE(SCC + Vector((0.5, -1.6, 1.6)), SCC + Vector((0.2, -0.6, 1.25)), SONP + Vector((0, 0, 1.2)), SONP + Vector((0, 0, 1.1)), 0.0, a, 72, 60)),
                (a, ORBIT(HD(SON), 1.5, 20, -15, 0.2, 64, 0.1, a)),
                (b, ORBIT(HD(SON), 1.9, -10, 20, 0.3, 68, 0.1, b, rmin=1.5))])

# ===================================================================== S06 Harvey: it's only for science
def s06(lt, d):
    t = S0('s06') + lt; L_son(); tp = TP('promised'); ts = TP('science')
    HP6 = SCC + Vector((0.9, -0.2, 0)); SP6 = SCC + Vector((-0.8, -0.1, 0))
    HAR.pose(HP6, -75, t, armL=(60, -5, 110) if t > tp else (50, 10, 80), armR=(55, 10, 70) if t < ts else (155, 25, 20), head=(0, 10, 0)); exseq(HAR, t, [(0, 'happy'), (tp, 'calm'), (ts, 'grin')])
    if t < ts:
        bpy.context.view_layer.update(); jar_brain(hand(HAR) + Vector((0, 0, -0.12)))
    else:
        bpy.context.view_layer.update(); jar_brain(hand(HAR) + Vector((0, 0, 0.05))); sparks(BRAIN.location, t, 0.32)
    SON.pose(SP6, 75, t, armL=(75, -5, 115), armR=(75, -5, 115), head=(0, -6, 0)); exseq(SON, t, [(0, 'angry'), (tp, 'squint'), (ts + 0.2, 'think')])
    a = R_('s06', 'promised', off=-0.15); b = R_('s06', 'science', off=-0.15)
    camseq(lt, [(0.0, ORBIT(lambda: (HAR.headw() + SON.headw()) * 0.5, 2.6, 0, 15, 0.1, 70, 0.06)),
                (a, ORBIT(HD(HAR), 1.3, 40, 20, 0.15, 62, 0.15, a)),
                (b, ORBIT(lambda: HAR.headw() + Vector((0, 0, 0.2)), 1.6, 20, -20, -0.1, 66, 0.1, b))])

# ===================================================================== S07 hospital fires him; the brain goes with him
def s07(lt, d):
    t = S0('s07') + lt; L_ext(); tf = TP('fired'); tb = TP('and the brain', 1) if False else TP('went')
    o = smooth((t - TP('hospital') + 0.2) / 0.3); HD_L.rotation_euler = (0, 0, math.radians(-100 * o)); HD_R.rotation_euler = (0, 0, math.radians(100 * o))
    BOSS.pose(HDOOR + Vector((0, -0.9, 0)), -20, t, armR=(95, 30, 5) if t > tf - 0.1 else (30, 20, 50), armL=(20, 25, 40), lean=-4); exseq(BOSS, t, [(0, 'squint'), (tf - 0.1, 'angry'), (tf + 0.5, 'scream')])
    if t > tf - 0.1:
        k = back(clamp((t - tf + 0.1) / 0.3)); bpy.context.view_layer.update(); FIRED.location = BOSS.headw() + Vector((0.9, -0.3, 0.7)); FIRED.scale = (k, k, k)
    p, mv = walkpos(HDOOR + Vector((0.6, -1.0, 0)), HDOOR + Vector((3.5, -6.0, 0)), t, tf, 1.9)
    HAR.pose(p, yaw_to(HDOOR, HDOOR + Vector((3.5, -6.0, 0)), 0) if mv else 10, t, walk=1.5 if mv else 0, armL=(75, 10, 60), armR=(75, 10, 60))
    exseq(HAR, t, [(0, 'shock'), (tf, 'sad'), (tb, 'smug')])
    bpy.context.view_layer.update(); BOX_H.location = hands(HAR) + Vector((0, 0, -0.05)); BOX_H.rotation_euler = (0, 0, HAR.root.rotation_euler.z)
    jar_brain(BOX_H.location + Vector((0, 0, 0.17)))
    if t > tb: sparks(BRAIN.location, t, 0.3)
    a = R_('s07', 'fired', off=-0.1); b = R_('s07', 'went', off=-0.15)
    camseq(lt, [(0.0, LINE(HDOOR + Vector((2.5, -9.0, 2.6)), HDOOR + Vector((1.5, -6.5, 2.2)), HDOOR + Vector((0, 0, 2.0)), HDOOR + Vector((0, -0.8, 1.6)), 0.0, a, 70, 64)),
                (a, ORBIT(lambda: (BOSS.headw() + HAR.headw()) * 0.5 + Vector((0.3, 0, 0.2)), 3.0, -15, 20, 0.2, 70, 0.08, a, rmin=2.2)),
                (b, ORBIT(lambda: HAR.headw() + Vector((0, 0, -0.3)), 1.7, 10, -20, 0.15, 66, 0.12, b, rmin=1.4))])

# ===================================================================== S08 240 pieces -> jars -> cider box -> behind a beer cooler
def s08(lt, d):
    t = S0('s08') + lt; L_office(); tc = TP('cut'); tj = TP('put them'); th = TP('hid'); tb = TP('behind')
    HPE = DESK_E + Vector((0, 0.75, 0)); top = DESK_E + Vector((0, 0, 0.86))
    CRATE.location = CRATE_E; CRATE.rotation_euler = (0, 0, 0)
    if t < th:
        chop = abs(math.sin((t - tc) * 9)) if t < tj else 0.0
        HAR.pose(HPE, 0, t, armR=(70 + 60 * chop, 15, 40), armL=(60, 20, 70), lean=10); exseq(HAR, t, [(0, 'squint'), (tc + 0.3, 'grin'), (tj, 'happy')])
        if t < tj:
            bpy.context.view_layer.update(); KNIFE.location = hand(HAR); KNIFE.rotation_euler = (math.radians(-60 - 50 * chop), 0, 0)
            BRAIN.location = top + Vector((-0.35, -0.05, 0.14)); BRAIN.scale = (1, 1, 1 - 0.35 * clamp((t - tc) / 1.5))
            for k, o in enumerate(SPARK[:8]): f = (t * 3 + k * 0.13) % 1.0; o.location = BRAIN.location + Vector((0.3 * math.sin(k * 2.3) * f, -0.2 * f, 0.4 * f - 0.6 * f * f))
        else:
            n = int(clamp((t - tj) / (th - tj - 0.1)) * 12)
            for k in range(n): JARS[k].location = top + Vector((-0.75 + 0.15 * (k % 6), 0.1 - 0.2 * (k // 6), 0)); JARS[k].rotation_euler = (0, 0, 0)
            HAR.pose(HPE, 0, t, armR=(90, 10, 40 + 30 * math.sin(t * 12)), armL=(70, 20, 60), lean=10)
    else:
        u = smooth((t - th) / 0.6); P0 = HPE; P1 = CRATE_E + Vector((0.9, -0.5, 0))
        p, mv = walkpos(P0, P1, t, th, 0.6)
        HAR.pose(p, yaw_to(P0, P1) if mv else 270, t, walk=1.8 if mv else 0, armL=(80, 5, 70), armR=(80, 5, 70)); exseq(HAR, t, [(th, 'mystic'), (tb, 'smug'), (tb + 0.6, 'laugh')])
        for k in range(12):
            if t < th + 0.7 + 0.05 * k:
                bpy.context.view_layer.update(); JARS[k].location = hands(HAR) + Vector((-0.08 + 0.08 * (k % 3), -0.05 * (k // 3) - 0.1, -0.08))
            else: JARS[k].location = CRATE_E + Vector((-0.33 + 0.165 * (k % 5), -0.18 + 0.18 * (k // 5), 0.04))
        c = smooth((t - tb) / 0.5); COOLER.location = COOL_E + Vector((1.6 * (1 - c), 0, 0)); COOLER.rotation_euler = (0, 0, 0)
    a = R_('s08', 'put them', off=-0.15); b = R_('s08', 'hid', off=-0.15); c_ = R_('s08', 'behind', off=-0.15)
    camseq(lt, [(0.0, ORBIT(lambda: top + Vector((-0.2, 0, 0.35)), 1.6, -30, 25, 0.5, 66, 0.12, 0.0, rmin=1.1)),
                (a, ORBIT(lambda: top + Vector((-0.4, 0, 0.15)), 1.3, 20, -20, 0.55, 64, 0.1, a, rmin=1.0)),
                (b, ORBIT(lambda: CRATE_E + Vector((0.4, -0.3, 0.9)), 2.4, 35, -15, 0.35, 68, 0.08, b, rmin=1.8)),
                (c_, ORBIT(lambda: COOL_E + Vector((0.2, 0, 0.7)), 2.3, 25, 15, 0.3, 66, 0.1, c_, rmin=1.8))])

# ===================================================================== S09 twenty years, nobody knew (night, dust, cobwebs, calendar years)
def s09(lt, d):
    t = S0('s09') + lt; L_office(True); CRATE.location = CRATE_E; COOLER.location = COOL_E
    for k in range(12): JARS[k].location = CRATE_E + Vector((-0.33 + 0.165 * (k % 5), -0.18 + 0.18 * (k // 5), 0.04))
    yrs = ['1955', '1960', '1965', '1970', '1975', '1978']; i = min(5, int(clamp((t - S0('s09') - 0.2) / 2.4) * 6)); texswap(CAL_M, TX + 'cal_%s.png' % yrs[i])
    for k, o in enumerate(DUSTP): o.location = COOL_E + Vector((0.8 * math.sin(k * 2.1), -0.5 + 0.4 * math.cos(k * 1.7), 0.4 + 1.4 * ((t * 0.12 + k * 0.06) % 1.0)))
    a = R_('s09', 'nobody knew', off=-0.15)
    calp = SE + Vector((-0.6, 2.88, 1.9))
    camseq(lt, [(0.0, LINE(calp + Vector((0.6, -1.6, 0.2)), calp + Vector((0.3, -0.95, 0.05)), calp, calp, 0.0, a, 64, 56)),
                (a, LINE(COOL_E + Vector((1.6, -2.6, 1.5)), COOL_E + Vector((0.9, -1.7, 1.2)), COOL_E + Vector((0, 0.4, 0.6)), COOL_E + Vector((0, 0.6, 0.6)), a, d, 68, 62))])

# ===================================================================== S10 a reporter finds Harvey in Kansas; he points at the cider box
def s10(lt, d):
    t = S0('s10') + lt; L_office(); tk = TP('kansas'); tp = TP('pointed'); tt = TP('and there it')
    texswap(CAL_M, TX + 'cal_1978.png'); CRATE.location = CRATE_E
    for k in range(12): JARS[k].location = CRATE_E + Vector((-0.33 + 0.165 * (k % 5), -0.18 + 0.18 * (k // 5), 0.04))
    cmv = smooth((t - tp - 0.3) / 0.5); COOLER.location = COOL_E + Vector((1.3 * cmv, -0.3 * cmv, 0))
    HPP = DESK_E + Vector((-0.6, -0.9, 0))
    p, mv = walkpos(SE + Vector((3.2, -2.4, 0)), SE + Vector((0.6, -1.2, 0)), t, S0('s10'), 1.3)
    REP.pose(p, yaw_to(SE + Vector((3.2, -2.4, 0)), SE + Vector((0.6, -1.2, 0))) if mv else yaw_to(p, HPP), t, walk=1.6 if mv else 0, armL=(70, 10, 80), armR=(55, 20, 70))
    exseq(REP, t, [(0, 'grin'), (tk, 'smug'), (tt, 'shock'), (tt + 0.5, 'scream')])
    if t < tp:
        HARO.pose(HPP, 300, t, armL=(20, 15, 30), armR=(20, 15, 30), jump=0.1 * smooth((t - TP('tracked')) / 0.2) * (1 - smooth((t - TP('tracked') - 0.3) / 0.2))); exseq(HARO, t, [(0, 'happy'), (TP('tracked'), 'shock'), (tk, 'worried')]); sweat(HARO, t, t > tk)
    else:
        HARO.pose(HPP, yaw_to(HPP, CRATE_E), t, armR=(100, 10, 0), armL=(20, 15, 30)); exseq(HARO, t, [(tp, 'think'), (tt, 'grin')])
    if t > tt:
        CR_LID.location = CRATE_E + Vector((0, 0.32, 0.62)); CR_LID.rotation_euler = (math.radians(-110 * smooth((t - tt) / 0.3)), 0, 0)
        sparks(CRATE_E + Vector((0, 0, 0.6)), t, 0.4); brain_glow(CRATE_E + Vector((0, 0, 0.8)), 160)
    else: CR_LID.location = CRATE_E + Vector((0, 0, 0.52))
    a = R_('s10', 'harvey pointed', off=-0.12); b = R_('s10', 'and there it', off=-0.15)
    camseq(lt, [(0.0, ORBIT(HD(REP), 1.6, 50, -25, 0.25, 66, 0.1)),
                (R_('s10', 'kansas', off=-0.2), ORBIT(HD(HARO), 1.3, 40, 20, 0.15, 62, 0.15, R_('s10', 'kansas', off=-0.2))),
                (a, ORBIT(lambda: (HARO.headw() + CRATE_E + Vector((0, 0, 0.8))) * 0.5, 2.4, 60, -15, 0.3, 70, 0.08, a, rmin=1.8)),
                (b, ORBIT(lambda: CRATE_E + Vector((0, 0, 0.55)), 1.3, 20, 25, 0.7, 62, 0.15, b, rmin=1.0))])

# ===================================================================== S11 borrowing your friend's pencil ... forty years
def s11(lt, d):
    t = S0('s11') + lt; L_kids(); tb = TP('borrowing'); tk = TP('you keep'); tw = TP('then a week'); ts = TP('suddenly')
    FP = TABLE_F + Vector((0.9, -0.9, 0)); KP0 = TABLE_F + Vector((-0.5, -0.9, 0))
    sp = 0.3 if t < tk else (2.0 if t < tw else 12.0)
    HAND_M.rotation_euler = (0, math.radians(-360 * sp * (t - S0('s11'))), 0); HAND_H.rotation_euler = (0, math.radians(-30 * sp * (t - S0('s11'))), 0)
    if t > tw:
        texswap(CALF_M, TX + 'cal_WEEK.png')
        for k, o in enumerate(CALPAGES):
            f = ((t - tw) * 1.2 + k / 8) % 1.0; o.location = SF + Vector((1.4 + 1.5 * f * math.sin(k * 1.7), 2.7 - 2.0 * f, 2.0 - 1.8 * f)); o.rotation_euler = (math.radians(90 + 200 * f), 0, k)
    old = t > ts
    F = FRIENDO if old else FRIEND
    if t < tk:
        g = smooth((t - tb - 0.2) / 0.4)
        F.pose(FP, 290, t, armR=(60 + 30 * g, 10, 30), armL=(20, 15, 30)); exseq(F, t, [(0, 'happy'), (tb, 'grin')])
        KID.pose(KP0, 70, t, armR=(40 + 50 * g, 15, 30), armL=(20, 15, 30)); exseq(KID, t, [(0, 'talk'), (tb + 0.3, 'happy')])
        bpy.context.view_layer.update(); PENCIL.location = (hand(F) if g < 0.5 else hand(KID)) + Vector((0, 0, 0.0)); PENCIL.rotation_euler = (math.radians(90), 0, math.radians(70))
    else:
        p, mv = walkpos(KP0, KP0 + Vector((-1.4, 0.2, 0)), t, tk, 0.8)
        KID.pose(p, 20 if not mv else 270, t, walk=1.6 if mv else 0, armL=(80, -5, 110), armR=(80, -5, 110)); exseq(KID, t, [(tk, 'smug'), (tw, 'calm'), (ts, 'shock'), (ts + 0.5, 'scared')])
        bpy.context.view_layer.update(); PENCIL.location = hands(KID) + Vector((0, -0.08, 0.04)); PENCIL.rotation_euler = (math.radians(20), 0, 0)
        tap = abs(math.sin(t * 9)) if t > tw else 0
        F.pose(FP, 290, t, armL=(75, -5, 115), armR=(75, -5, 115), legR=(-12 * tap, 0), head=(0, 0, -20)); exseq(F, t, [(tk, 'think'), (tw, 'squint'), (ts, 'angry')])
        if old: puffs(F, t, 0.8)
    a = R_('s11', 'you keep', off=-0.15); b = R_('s11', 'then a week', off=-0.15); c_ = R_('s11', 'suddenly', off=-0.12)
    camseq(lt, [(0.0, ORBIT(lambda: (KID.headw() + F.headw()) * 0.5, 1.9, 0, 15, 0.15, 68, 0.1)),
                (a, ORBIT(HD(KID), 1.2, -25, 20, 0.1, 62, 0.15, a)),
                (b, LINE(CLOCK + Vector((0.8, -1.8, -0.3)), CLOCK + Vector((0.4, -1.1, -0.2)), CLOCK + Vector((1.2, 0, -0.2)), CLOCK + Vector((1.5, 0, -0.3)), b, c_, 66, 60)),
                (c_, ORBIT(HD(FRIENDO, -0.08), 1.2, 30, -20, 0.1, 62, 0.15, c_))])

# ===================================================================== S12 age 84: brain in the trunk, drive across America
ROAD0 = SG + Vector((0, 0, 0))
def car_at(y): return ROAD0 + Vector((1.9, y, 0))
def s12(lt, d):
    t = S0('s12') + lt; L_road(); tt = TP('trunk'); td = TP('drove')
    y = 0.0 if t < td else 12.0 * (t - td) + 4 * (t - td) ** 2
    CAR.location = car_at(y); CAR.rotation_euler = (0, 0, math.radians(180)); SG_L.location = CAR.location + Vector((0, -3, 4)); SG_L.data.energy = 300
    if y > 0:
        for k, o in enumerate(STEAM[:6]):
            f = (t * 2.2 + k / 6) % 1.0; o.location = CAR.location + Vector((0.5, -2.4 - 2.5 * f, 0.4 + 0.5 * f)); r = 0.15 + 0.35 * f; o.scale = (r, r, r)
    if t < td:
        lid = smooth((t - S0('s12') - 0.1) / 0.4) * (1 - smooth((t - TP('of his') - 0.2) / 0.3)); TRUNK_LID.rotation_euler = (math.radians(75 * lid), 0, 0)
        HP_ = car_at(0) + Vector((0.3, -3.2, 0))
        HARO.pose(HP_, 180 + 0, t, armL=(80 - 30 * smooth((t - tt) / 0.4), 10, 60), armR=(80 - 30 * smooth((t - tt) / 0.4), 10, 60), lean=15); exseq(HARO, t, [(0, 'happy'), (tt, 'grin'), (TP('car'), 'laugh')])
        bpy.context.view_layer.update()
        if t < tt + 0.3: jar_brain(hands(HARO) + Vector((0, 0, -0.2)))
        else: jar_brain(car_at(0) + Vector((0, -1.9, 0.75))); BIGJAR.hide_render = False
        if t > TP('of his') + 0.4: BIGJAR.location = PARK; BRAIN.location = PARK
        if t < tt + 0.5: sparks(BRAIN.location, t, 0.3)
    else:
        HARO.pose(CAR.location + Vector((-0.38, 0.2, 0.5)), 180, t, sit=1.0, armL=(80, 10, 30), armR=(80 + 10 * math.sin(t * 6), 10, 30))
        exseq(HARO, t, [(td, 'laugh'), (TP('to meet'), 'happy')])
    a = R_('s12', 'trunk', off=-0.15); b = R_('s12', 'drove', off=-0.1); c_ = R_('s12', 'to meet', off=-0.15)
    cp = lambda: CAR.location + Vector((0, 0, 1.2))
    camseq(lt, [(0.0, ORBIT(lambda: car_at(0) + Vector((0.2, -2.3, 1.3)), 2.6, 100, 15, 0.6, 68, 0.06, 0.0, rmin=2.0)),
                (a, ORBIT(lambda: car_at(0) + Vector((0, -2.0, 0.9)), 1.6, 60, -20, 0.6, 64, 0.1, a, rmin=1.3)),
                (b, lambda lt_: (CAR.location + Vector((-4.5, -3.5 + 1.2 * (lt_ - b), 1.4)), CAR.location + Vector((0, 0.5, 1.0)), 64)),
                (c_, lambda lt_: (CAR.location + Vector((-2.2, 4.5 - 0.5 * (lt_ - c_), 1.8)), CAR.location + Vector((-0.4, 0.2, 1.3)), 62))])

# ===================================================================== S13 the granddaughter doesn't want it; he takes it back
def s13(lt, d):
    t = S0('s13') + lt; L_porch(); tb = TP('so he took')
    CAR.location = CAR_H; CAR.rotation_euler = (0, 0, math.radians(90))
    H_DOOR.rotation_euler = (0, 0, math.radians(100))
    GP = HDOOR_H + Vector((0, -0.55, 0)); HP_ = HDOOR_H + Vector((0.2, -1.5, 0))
    GRAND.pose(GP, 0, t, armL=(90, 20, 10), armR=(90, 20, 10), head=(0, 0, 25 * math.sin(t * 12)), lean=-6); exseq(GRAND, t, [(0, 'squint'), (TP('want') + 0.05, 'angry')])
    if t < tb:
        HARO.pose(HP_, 180, t, armL=(80, 5, 60), armR=(80, 5, 60)); exseq(HARO, t, [(0, 'grin'), (TP('want'), 'shock')])
    else:
        u = smooth((t - tb) / 0.35); HARO.pose(HP_ + Vector((0.3 * u, -0.6 * u, 0)), 180 - 180 * u, t, walk=1.2 * u, armL=(80, 5, 60), armR=(80, 5, 60)); exseq(HARO, t, [(tb, 'sad')])
    bpy.context.view_layer.update(); jar_brain(hands(HARO) + Vector((0, 0, -0.2)))
    camseq(lt, [(0.0, ORBIT(lambda: (GRAND.headw() + HARO.headw()) * 0.5 + Vector((0, 0, -0.1)), 2.6, 60, -20, 0.25, 70, 0.08, rmin=2.0)),
                (R_('s13', 'so he took', off=-0.12), ORBIT(HD(HARO), 1.4, 20, 25, 0.2, 64, 0.12, R_('s13', 'so he took', off=-0.12)))])

# ===================================================================== S14 scientists: shocking — smaller than normal
def s14(lt, d):
    t = S0('s14') + lt; L_lab(); tf = TP('found'); ts = TP('shocking'); te = TP('einsteins', 3) if False else TP('actually') - 0.6
    sh_ = smooth((t - ts) / 0.2)
    SCI.pose(MICRO + Vector((0, -0.65, -0.94)), 0, t, lean=28 * (1 - sh_), armL=(70, 10, 60), armR=(70 + 80 * sh_, 20, 30), jump=0.12 * sh_ * (1 - smooth((t - ts - 0.4) / 0.3)))
    exseq(SCI, t, [(0, 'think'), (tf, 'squint'), (ts, 'shock'), (ts + 0.5, 'scream'), (te, 'shock')])
    SCI2.pose(BENCH + Vector((1.6, -0.9, 0)), -30, t, armL=(60, 10, 70), armR=(60, 10, 70)); exseq(SCI2, t, [(0, 'neutral'), (ts, 'shock'), (te, 'laugh')])
    SCALE.location = BENCH + Vector((0.4, 0, 0.94))
    tilt = smooth((t - te - 0.2) / 0.5) * 14 + 2 * math.sin(t * 6) * (1 - smooth((t - te - 0.6) / 0.6))
    BEAM.rotation_euler = (0, math.radians(tilt), 0)
    for pe in PANS: pe.rotation_euler = (0, math.radians(-tilt), 0)
    bpy.context.view_layer.update()
    BRAIN_SM.location = PANS[0].matrix_world @ Vector((0, 0, -0.31)); BRAIN_N.location = PANS[1].matrix_world @ Vector((0, 0, -0.29))
    BRAIN_SM.rotation_euler = (0, 0, 0); BRAIN_N.rotation_euler = (0, 0, 0)
    LABS[0].location = SCALE.location + Vector((-0.6, -0.35, 0.12)); LABS[1].location = SCALE.location + Vector((0.6, -0.35, 0.12))
    if t > te: sparks(BRAIN_SM.location, t, 0.25, 10, 0.4)
    a = R_('s14', 'found', off=-0.15); b = R_('s14', 'actually', off=-0.75)
    sc_c = lambda: SCALE.location + Vector((0, 0, 0.5))
    camseq(lt, [(0.0, ORBIT(HD(SCI), 1.4, -35, 20, 0.3, 64, 0.1)),
                (a, ORBIT(lambda: (SCI.headw() + SCI2.headw()) * 0.5, 2.6, 15, -15, 0.15, 70, 0.08, a, rmin=2.0)),
                (b, ORBIT(sc_c, 1.6, -15, 15, 0.25, 62, 0.12, b, rmin=1.2))])

# ===================================================================== S15 today: museum in Philadelphia, anyone can see them
def s15(lt, d):
    t = S0('s15') + lt; L_museum(); tw = TP('where anyone')
    pts = [(CASE.x - 2.6 + 0.75 * (k % 8), CASE.y - 1.2 - 0.7 * (k // 8)) for k in range(16)] if t > tw - 0.1 else [(CASE.x - 2.0 + 1.6 * k, CASE.y - 1.3 - 0.3 * (k % 2)) for k in range(3)]
    crowd_place(pts, t, lambda k, p: 180 + 10 * math.sin(k), phones=t > tw - 0.1); set_face(_crowd_head, 'happy' if int(t * 2) % 2 else 'grin')
    a = R_('s15', 'museum', 2, off=-0.2); b = R_('s15', 'where anyone', off=-0.15)
    cc = CASE + Vector((0, 0, 1.0))
    camseq(lt, [(0.0, LINE(cc + Vector((0.4, -0.9, 0.5)), cc + Vector((0.1, -0.55, 0.3)), cc + Vector((0, 0, -0.08)), cc + Vector((0, 0, -0.08)), 0.0, a, 60, 52)),
                (a, LINE(SJ + Vector((-3.5, -3.2, 2.6)), SJ + Vector((-2.2, -2.2, 2.2)), SJ + Vector((0, 3.0, 2.4)), SJ + Vector((0, 3.0, 2.6)), a, b, 70, 64)),
                (b, ORBIT(lambda: cc + Vector((0, -1.0, 0.4)), 3.0, -20, 18, 0.6, 72, 0.06, b, rmin=2.4))])

# ===================================================================== S16 finale: Einstein famous for his brain, Harvey for stealing it
def s16(lt, d):
    t = S0('s16') + lt; L_stage(); th = TP('and harvey', 1) if False else TP('stealing') - 0.95
    pts = [(SK.x - 4.5 + 0.9 * (k % 11), SK.y - 1.4 - 0.9 * (k // 11)) for k in range(22)]
    crowd_place(pts, t, lambda k, p: 180, cheer=1.0); set_face(_crowd_head, 'laugh' if int(t * 4) % 2 else 'grin')
    EIN.pose(PODS[0] + Vector((0, 0.6, 0)), 0 if t < th else -35, t, armR=(160, 25, 20) if t < th else (95, 10, 0), armL=(30, 20, 40), jump=0.06 * abs(math.sin(t * 8)) if t < th else 0)
    exseq(EIN, t, [(0, 'laugh'), (th, 'angry')])
    HARO.pose(PODS[1] + Vector((0, 0.6, 0)), 0, t, armR=(165, 15, 10), armL=(40, 20, 40), jump=0.08 * abs(math.sin(t * 8)) if t > th else 0)
    exseq(HARO, t, [(0, 'worried'), (th, 'laugh')])
    bpy.context.view_layer.update(); jar_brain(hand(HARO) + Vector((0, 0, 0.02)))
    if t > th: sparks(BRAIN.location, t, 0.32); brain_glow(BRAIN.location, 100)
    SPOTS[0].data.energy = 900 if t < th else 120; SPOTS[1].data.energy = 120 if t < th else 900
    for k, o in enumerate(CONF):
        f = ((t - S0('s16')) * 0.4 + k / 40) % 1.0; o.location = SK + Vector((-4 + 8 * ((k * 0.37) % 1.0) + 0.3 * math.sin(t * 3 + k), 1.0 + 1.5 * ((k * 0.61) % 1.0), 5.5 - 5 * f)); o.rotation_euler = (t * 5 + k, t * 3, k)
    a = R_('s16', 'stealing', off=-1.1)
    camseq(lt, [(0.0, ORBIT(HD(EIN), 1.6, -25, 20, 0.2, 64, 0.12)),
                (a, ORBIT(lambda: HARO.headw() + Vector((0, 0, 0.15)), 1.7, 20, -20, 0.1, 64, 0.12, a, rmin=1.3))])

PLAN = [('s01', s01, 0.0), ('s02', s02, TP('the man was') - 0.12), ('s03', s03, TP('but the doctor') - 0.12), ('s04', s04, TP('he opened') - 0.12),
        ('s05', s05, TP('the next day') - 0.12), ('s06', s06, TP('so harvey') - 0.12), ('s07', s07, TP('then the hospital') - 0.12), ('s08', s08, TP('he cut') - 0.12),
        ('s09', s09, TP('for over') - 0.12), ('s10', s10, TP('then a reporter') - 0.12), ('s11', s11, TP('you see') - 0.12), ('s12', s12, TP('at age') - 0.12),
        ('s13', s13, TP("she didn't") - 0.12), ('s14', s14, TP('scientists') - 0.12), ('s15', s15, TP('today') - 0.12), ('s16', s16, TP('einstein got') - 0.12)]
for i, (n, fn, t0) in enumerate(PLAN):
    t1 = PLAN[i + 1][2] if i + 1 < len(PLAN) else END
    _SH[n] = t0; shot(n, t0, t1, fn)
