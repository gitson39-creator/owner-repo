# ===================================================================== K16 WOJTEK — 19 scenes (appended after shots_base.py)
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
def L_desert(): BOX[0] = None; sky('#FFE8C0', '#6FB8F0', 1.0, 0.45, 3.8, '#FFF1D6', 45, -30, ('#FFFFFF', 0.6)); only_lights([]); charlight(0.34, 8)
def L_tent(): setbox(SB, 3.2, 2.7, 0.35, 2.8); sky('#FFE0B0', '#FFB870', 1.0, 0.3, 0.0); only_lights(['sbL', 'sbF']); charlight(0.42, 11)
def L_shower(): setbox(SCC, 2.7, 2.2, 0.35, 2.8); sky('#2A3A6A', '#101A3A', 1.0, 0.2, 0.0); only_lights(['scL', 'scF']); charlight(0.40, 9)
def L_harbor(): BOX[0] = None; sky('#DDEEFF', '#4F9FE8', 1.0, 0.45, 3.6, '#FFF4E0', 50, -25, ('#FFFFFF', 0.7)); only_lights([]); charlight(0.34, 8)
def L_battle(): BOX[0] = None; sky('#FFB070', '#8A5A6A', 1.0, 0.4, 3.0, '#FFB070', 24, -20, ('#E8D0C0', 0.4)); only_lights([]); charlight(0.36, 9)
def L_zoo(): BOX[0] = None; sky('#E0F0FF', '#5FA8E8', 1.0, 0.45, 3.4, '#FFF6E8', 48, -35, ('#FFFFFF', 0.8)); only_lights([]); charlight(0.34, 8)

CUBK = 0.38
WCAP_S0 = [tuple(o.scale) for o in WCAP]
def pre_all(t):
    DUSTT[0] = t; hide_all()
    WOJ.root.scale = (1, 1, 1)
    for o, s0 in zip(WCAP, WCAP_S0): o.hide_render = True; o.scale = s0
    STRIPE.hide_render = True
    CURTAIN.location = CURT + Vector((0, 0, 1.25)); CURTAIN.scale = (1, 1, 1)
    BADGE2.scale = (1, 1, 1); BAR1.location = (0, -0.1, 1.05); BAR2.location = (0, -0.1, 1.05)
    PLANK.rotation_euler = (0, 0, 0)
    for o in SPARK: o.scale = (0.03, 0.03, 0.03)
    if _crowd_head is not None: set_face(_crowd_head, 'happy')
    for C in ALLC: C.set_expr('neutral')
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
def cub_held(H_, hyaw, t, k=CUBK, ex='happy', raise_=False):
    """baby Wojtek carried in front of holder H_ (sitting in the arms / raised up)"""
    WOJ.root.scale = (k, k, k); hp = hands(H_)
    if raise_:
        WOJ.pose(hp + Vector((0, 0.06, k * WOJ.H * 0.06)), 0, t, armL=(150, 30, 10), armR=(150, 30, 10), legL=(15, 20), legR=(-10, 20))
    else:
        WOJ.pose(hp + fv(hyaw) * 0.1 + Vector((0, 0, -k * 0.189 - 0.02)), hyaw, t, sit=1.0, armL=(40, 20, 50), armR=(40, 20, 50))
    WOJ.set_expr(ex)
def woj_cap(on=True):
    for o in WCAP: o.hide_render = not on
def stand(C, p, yaw, t, **kw): C.pose(p, yaw, t, **kw)

# ===================================================================== S01 1942, Iran: Polish soldiers buy a baby bear from a boy
BOY_P = SA + Vector((1.6, -0.4, 0)); SOL1_P = SA + Vector((-0.6, -0.5, 0)); SOL2_P = SA + Vector((-1.2, 0.3, 0))
def s01(lt, d):
    t = S0('s01') + lt; L_desert(); tg = TP('a group'); tb = TP('bought'); tbb = TP('baby')
    by = yaw_to(BOY_P, SOL1_P)
    BOY.pose(BOY_P, by, t, armL=(70, 5, 60), armR=(70, 5, 60), head=(4, 0, 0)); exseq(BOY, t, [(0, 'happy'), (tb, 'smug')])
    cub_held(BOY, by, t, ex='happy' if t < tbb else 'laugh')
    SOL1.pose(SOL1_P, yaw_to(SOL1_P, BOY_P), t, armR=(70, 10, 30) if t > tb else (20, 10, 20), armL=(20, 10, 20)); exseq(SOL1, t, [(0, 'happy'), (tb, 'grin')])
    SOL2.pose(SOL2_P, yaw_to(SOL2_P, BOY_P), t, armL=(35, -5, 95), armR=(35, -5, 95)); exseq(SOL2, t, [(0, 'neutral'), (tbb, 'happy')])
    crowd_place([SA + Vector((-3.0, 2.6, 0)), SA + Vector((-4.6, 3.6, 0)), SA + Vector((3.6, 4.4, 0))], t, lambda k, p: yaw_to(p, BOY_P))
    a = R_('s01', 'a group', off=-0.12); b = R_('s01', 'baby', off=-0.12)
    camseq(lt, [(0.0, LINE(SA + Vector((-5.5, -9.0, 6.5)), SA + Vector((-4.2, -6.2, 3.0)), SA + Vector((-2.0, 6.0, 2.6)), SIGN_A.location + Vector((0, 0, 1.6)), 0.0, a, 62, 54)),
                (a, ORBIT(lambda: (SOL1.headw() + BOY.headw()) * 0.5 + Vector((0, 0, -0.3)), 3.2, -10, 10, 0.4, 62, 0.08, a)),
                (b, ORBIT(lambda: WOJ.headw(), 1.4, 15, -12, 0.15, 56, 0.12, b, rmin=0.95))])

# ===================================================================== S02 the price: tin of meat, chocolate, pocket knife
ITEMS2 = [(TIN, Vector((-0.24, 0.0, 0.6)), 'tin'), (CHOC, Vector((0.02, -0.06, 0.6)), 'bar'), (KNIFE, Vector((0.26, 0.02, 0.62)), 'pocket')]
def s02(lt, d):
    t = S0('s02') + lt; L_desert(); tp = TP('price')
    by = yaw_to(BOY_P, SOL1_P)
    BOY.pose(BOY_P, by, t, armL=(70, 5, 60), armR=(70, 5, 60), head=(0, 10 * math.sin(t * 2), 0)); exseq(BOY, t, [(0, 'smug'), (TP('pocket'), 'grin')])
    cub_held(BOY, by, t, ex='neutral')
    SOL1.pose(SOL1_P, yaw_to(SOL1_P, BOY_P), t, armR=(150, 20, 120) if t < TP('tin') else (60, 10, 40), armL=(20, 10, 20)); exseq(SOL1, t, [(0, 'worried'), (TP('tin'), 'talk'), (TP('bar'), 'talk2'), (TP('pocket'), 'happy')])
    SOL2.pose(SOL2_P, yaw_to(SOL2_P, BOY_P), t, armL=(35, -5, 95), armR=(35, -5, 95)); SOL2.set_expr('think')
    for o, off, w in ITEMS2:
        tt = TP(w); k = popk(t, tt)
        o.location = TBL_A + off + Vector((0, 0, 0.35 * (1 - smooth((t - tt) / 0.25)))) if t >= tt else PARK; popscale(o, k, (1.6, 1.6, 1.6)); o.rotation_euler = (0, 0, 0.3)
        if t >= tt: burst(TBL_A + off + Vector((0, 0, 0.15)), t, tt, 10, 0.35)
    a = R_('s02', 'tin', off=-0.15)
    camseq(lt, [(0.0, ORBIT(lambda: BOY.headw() + Vector((0, 0, -0.2)), 1.6, -25, 14, 0.1, 58, 0.1, rmin=1.1)),
                (a, LINE(TBL_A + Vector((-0.9, -1.4, 1.35)), TBL_A + Vector((0.6, -1.3, 1.25)), TBL_A + Vector((-0.3, 0, 0.62)), TBL_A + Vector((0.3, 0, 0.62)), a, d, 52, 50))])

# ===================================================================== S03 they named him Wojtek (held up high)
HOLD_P = SA + Vector((-0.4, -1.2, 0))
def s03(lt, d):
    t = S0('s03') + lt; L_desert(); tw = TP('wojtek')
    u = smooth((t - S0('s03')) / 0.4)
    SOL1.pose(HOLD_P, 0, t, armL=(60 + 116 * u, 15, 40 * (1 - u)), armR=(60 + 116 * u, 15, 40 * (1 - u)), head=(-8 * u, 0, 0)); exseq(SOL1, t, [(0, 'happy'), (tw, 'laugh')])
    cub_held(SOL1, 0, t, ex='laugh', raise_=True)
    SOL2.pose(HOLD_P + Vector((-1.3, 0.6, 0)), 20, t, armL=(150, 30, 20), armR=(150, 30, 20) if t > tw else (40, 10, 40)); exseq(SOL2, t, [(0, 'happy'), (tw, 'laugh')])
    SOL3.pose(HOLD_P + Vector((1.3, 0.7, 0)), -20, t, armL=(150, 30, 20) if t > tw else (40, 10, 40), armR=(150, 30, 20)); exseq(SOL3, t, [(0, 'grin'), (tw, 'laugh')])
    crowd_place([HOLD_P + Vector((x, y, 0)) for (x, y) in [(-2.4, 1.6), (-0.8, 2.2), (0.9, 2.3), (2.5, 1.7), (-3.4, 2.8), (3.4, 2.9)]], t, lambda k, p: yaw_to(p, HOLD_P), cheer=1.0 if t > tw else 0.0)
    if t > tw: confetti(HOLD_P + Vector((0, 0.5, 0)), t, 40, 2.6, 4.0)
    camseq(lt, [(0.0, LINE(HOLD_P + Vector((0.6, -3.0, 1.25)), HOLD_P + Vector((0.3, -2.7, 1.1)), HOLD_P + Vector((0, 0, 2.0)), HOLD_P + Vector((0, 0, 2.2)), 0.0, d, 64, 60))])

# ===================================================================== S04 so tiny: milk from an empty vodka bottle (tent)
CUB4 = COT + Vector((-0.25, -0.08, 0)); SOL4 = COT + Vector((0.45, -0.05, 0))
def s04(lt, d):
    t = S0('s04') + lt; L_tent(); tf = TP('fed'); tv = TP('vodka')
    WOJ.root.scale = (CUBK, CUBK, CUBK); cy = 25
    WOJ.pose(CUB4, cy, t, sit=1.0, jump=(0.47 + 0.02) / CUBK - 0.0945 * WOJ.H, armL=(70, 10, 70), armR=(70, 10, 70), head=(-22 if t > tf else 0, 0, 0))
    if t < tf: WOJ.set_expr('happy')
    else: chew(WOJ, t, 4.0, 'content', 'calm')
    SOL2.pose(SOL4, -55, t, sit=1.0, jump=0.47 + 0.04 - 0.0945 * SOL2.H, armR=(70, -25, 45) if t > tf else (30, 10, 30), armL=(30, 10, 60), head=(10, -8, 0)); exseq(SOL2, t, [(0, 'happy'), (tv, 'grin')])
    if t > tf - 0.2:
        m = mouthw(WOJ, cy); aim(BOTTLE, m, fv(cy) * 0.55 + Vector((0, 0, 0.8)), 0.26)
    a = R_('s04', 'they fed', off=-0.12); b = R_('s04', 'vodka', off=-0.15)
    camseq(lt, [(0.0, LINE(SB + Vector((-0.4, -2.4, 1.7)), SB + Vector((-0.9, -1.4, 1.2)), COT + Vector((0, 0, 0.8)), CUB4 + Vector((0, 0, 0.55)), 0.0, a, 64, 56)),
                (a, ORBIT(lambda: WOJ.headw(), 1.0, 25, -10, 0.1, 54, 0.1, a, rmin=0.75)),
                (b, LINE(lambda: BOTTLE.location + Vector((0.15, -0.6, 0.1)), lambda: BOTTLE.location + Vector((0.1, -0.45, 0.08)), lambda: BOTTLE.location + Vector((0, 0, 0.08)), lambda: BOTTLE.location + Vector((0, 0, 0.06)), b, d, 48, 44))])

# ===================================================================== S05 but Wojtek grew. and grew.
def s05(lt, d):
    t = S0('s05') + lt; L_desert(); g1 = TP('grew', 1); g2 = TP('grew', 2)
    k = CUBK + (0.64 - CUBK) * back(clamp((t - g1 + 0.05) / 0.35)) + (1.0 - 0.64) * back(clamp((t - g2 + 0.05) / 0.35))
    WOJ.root.scale = (k, k, k)
    WOJ.pose(GROW_P, 10, t, armL=(20 + 40 * (k > 0.9), 25, 30), armR=(20, 25, 30), head=(-6, 0, 0)); exseq(WOJ, t, [(0, 'happy'), (g1, 'shock'), (g2, 'laugh')])
    SOL1.pose(GROW_P + Vector((1.2, -0.1, 0)), yaw_to(GROW_P + Vector((1.2, -0.1, 0)), GROW_P), t, armL=(35, -5, 95), armR=(35, -5, 95), head=(-30 * smooth((t - g2) / 0.4), 0, 0))
    exseq(SOL1, t, [(0, 'happy'), (g1, 'shock'), (g2, 'scream')])
    for tt in (g1, g2): burst(GROW_P + Vector((0, 0, 1.0)), t, tt, 16, 1.1)
    camseq(lt, [(0.0, LINE(GROW_P + Vector((0.6, -3.0, 0.9)), GROW_P + Vector((0.8, -5.2, 1.4)), GROW_P + Vector((0.4, 0, 0.7)), GROW_P + Vector((0.5, 0, 1.4)), 0.0, d, 60, 64))])

# ===================================================================== S06 as much as three soldiers (seesaw)
SSB = math.radians(12.0)
def seat_pt(x): return SEESAW_P + Vector((x * math.cos(SSB), 0, 0.55 - x * math.sin(SSB) + 0.05))
def s06(lt, d):
    t = S0('s06') + lt; L_desert(); t3 = TP('three')
    SEESAW.location = SEESAW_P; wob = 0.03 * math.sin((t - t3) * 18) * math.exp(-(t - t3) * 3) if t > t3 else 0.0
    PLANK.rotation_euler = (0, SSB + wob, 0)
    p = seat_pt(1.9); WOJ.pose(Vector((p.x, p.y, p.z - 0.0945 * WOJ.H - 0.02)), -90, t, sit=1.0, armL=(40, 20, 40), armR=(40, 20, 40), lean=-6); exseq(WOJ, t, [(0, 'happy'), (t3, 'smug')])
    for i, (C, x) in enumerate([(SOL1, -1.15), (SOL2, -1.7), (SOL3, -2.25)]):
        ti = t3 + 0.14 * i; u = smooth((t - ti) / 0.25)
        if t < ti - 0.3: C.root.location = PARK; continue
        q = seat_pt(x); kick = 25 * math.sin(t * 12 + i)
        C.pose(Vector((q.x, q.y, q.z - 0.0945 * C.H + 0.9 * (1 - u))), 90, t, sit=1.0, armL=(60, 30, 40), armR=(60, 30, 40), legL=(kick, 0), legR=(-kick, 0), lean=8)
        C.set_expr('scared' if i != 1 else 'shock')
    a = R_('s06', 'three', off=-0.15)
    camseq(lt, [(0.0, LINE(SEESAW_P + Vector((1.6, -4.0, 1.2)), SEESAW_P + Vector((0.8, -4.6, 1.3)), SEESAW_P + Vector((1.4, 0, 0.6)), SEESAW_P + Vector((0.2, 0, 0.8)), 0.0, a, 60, 62)),
                (a, LINE(SEESAW_P + Vector((-0.6, -5.6, 1.6)), SEESAW_P + Vector((-0.4, -6.0, 1.7)), SEESAW_P + Vector((-0.3, 0, 0.9)), SEESAW_P + Vector((-0.2, 0, 0.9)), a, d, 62, 64))])

# ===================================================================== S07 he drank beer. he ate cigarettes. (tent)
W7 = SB + Vector((-0.3, 0.2, 0)); Y7 = -15
def s07(lt, d):
    t = S0('s07') + lt; L_tent(); tb = TP('beer'); ta = TP('ate', 1); tc = TP('cigarettes')
    if t < ta - 0.1:
        u = smooth((t - S0('s07') - 0.1) / 0.35)
        WOJ.pose(W7, Y7, t, sit=1.0, jump=0.13 - 0.0945 * WOJ.H, legL=(0, -90), legR=(0, -90), armR=(80 + 40 * u, -10, 110), armL=(40, 20, 40), head=(-28 * u, 0, 0), lean=-8 * u)
        chew(WOJ, t, 3.0, 'content', 'calm') if t > tb - 0.2 else WOJ.set_expr('happy')
        m = mouthw(WOJ, Y7); aim(BEER, m, fv(Y7) * 0.4 + Vector((0, 0, 0.9)) * u + Vector((0, 0, -0.6)) * (1 - u) + Vector((0.3, 0, 0)), 0.26)
    else:
        u = smooth((t - ta + 0.1) / 0.3)
        WOJ.pose(W7, Y7, t, sit=1.0, jump=0.13 - 0.0945 * WOJ.H, legL=(0, -90), legR=(0, -90), armR=(60 + 55 * u, -10, 60 + 70 * u), armL=(40, 20, 40), head=(-8, 0, 0))
        if t < tc + 0.25: WOJ.set_expr('grin'); held(CIG, WOJ, 'R', (0, -0.05, 0.02), (0, 0, math.radians(Y7 + 90)))
        else: chew(WOJ, t, 6.0); puff(SMOKE[:6], mouthw(WOJ, Y7) + Vector((0, -0.05, 0.05)), t, 1.0, 0.8, 0.04, 0.16)
        BEER.location = W7 + Vector((0.7, -0.4, 0)); BEER.rotation_euler = (0, math.radians(90), 0.4)
    SOL3.pose(SB + Vector((1.3, -0.3, 0)), yaw_to(SB + Vector((1.3, -0.3, 0)), W7), t, armL=(35, -5, 95), armR=(35, -5, 95), lean=-8 * (t > tc)); exseq(SOL3, t, [(0, 'happy'), (tc, 'laugh')])
    a = R_('s07', 'he ate', off=-0.12)
    camseq(lt, [(0.0, ORBIT(lambda: WOJ.headw() + Vector((0, 0, -0.1)), 1.9, -20, 14, 0.1, 60, 0.1, rmin=1.3)),
                (a, ORBIT(lambda: WOJ.headw() + Vector((0, 0, -0.1)), 1.5, 22, -14, 0.05, 58, 0.12, a, rmin=1.1))])

# ===================================================================== S08 every morning he wrestled the men; never lost
def s08(lt, d):
    t = S0('s08') + lt; L_desert(); tn = TP('never', 1); tl = TP('lost')
    wp = WREST_P + Vector((0.5, 0, 0)); sp = WREST_P + Vector((-0.45, 0, 0))
    sway = math.sin(t * 5) * 0.12
    if t < tn - 0.1:
        WOJ.pose(wp + Vector((sway, 0, 0)), -90, t, armL=(80, -15, 40), armR=(80, -15, 40), lean=12, head=(4, 0, 0)); WOJ.set_expr('grin')
        SOL3.pose(sp + Vector((sway, 0, 0)), 90, t, armL=(90, -10, 30), armR=(90, -10, 30), lean=18, legL=(20, 10), legR=(-15, 10)); SOL3.set_expr('squint')
    else:
        f = clamp((t - tn + 0.1) / 0.45)
        WOJ.pose(wp, -90 + 60 * smooth(f), t, armL=(160, 25, 10), armR=(160, 25, 10), jump=0.15 * math.sin(math.pi * clamp((t - tl) / 0.4)), head=(-10, 0, 0)); WOJ.set_expr('laugh')
        SOL3.pose(sp + Vector((-0.6 * f, 0, 0)), 90, t, lie=smooth(f), jump=0.9 * math.sin(math.pi * f), armL=(150, 40, 0), armR=(150, 40, 0)); SOL3.set_expr('dizzy')
        if f >= 1: stars(SOL3, t)
    ring = [WREST_P + 2.8 * Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), 0)) for a in (12, 45, 75, 105, 135, 168, 195, 345)]
    crowd_place(ring, t, lambda k, p: yaw_to(p, WREST_P), cheer=1.0)
    SOL1.pose(WREST_P + Vector((2.2, -1.4, 0)), yaw_to(WREST_P + Vector((2.2, -1.4, 0)), WREST_P), t, armL=(150, 30, 20), armR=(150, 30, 20)); SOL1.set_expr('laugh')
    a = R_('s08', 'never', off=-0.12)
    camseq(lt, [(0.0, ORBIT(WREST_P + Vector((0, 0, 1.2)), 3.4, -15, 16, 0.25, 62, 0.08)),
                (a, ORBIT(WREST_P + Vector((0.2, 0, 1.0)), 3.0, 20, -12, 0.2, 62, 0.06, a))])

# ===================================================================== S09 night: shower tent; a spy; surrendered
SPY_P = CURT + Vector((0, 0.45, 0)); WOJ9 = CURT + Vector((-1.25, -0.75, 0))
def s09(lt, d):
    t = S0('s09') + lt; L_shower(); tw = TP('walked'); tf = TP('found'); ts = TP('the spy', 1); tsc = TP('scared'); tsu = TP('surrendered')
    p0 = SCC + Vector((-2.6, -1.4, 0))
    p, mv = walkpos(p0, WOJ9, t, tw - 0.1, tf - tw - 0.15)
    wy = yaw_to(WOJ9, SPY_P)
    if t < tsc:
        WOJ.pose(p, (-110 if mv else wy), t, walk=1.6 if mv else 0.0, armL=(20, 20, 20), armR=(20, 20, 20) if t < tf else (70, 30, 10)); exseq(WOJ, t, [(0, 'calm'), (tf, 'shock')])
    else:
        u = smooth((t - tsc) / 0.3)
        WOJ.pose(WOJ9, wy, t, armL=(60 + 100 * u, 40, 40), armR=(60 + 100 * u, 40, 40), lean=-6 * u, jump=0.05 * math.sin(t * 20) * (t < tsc + 0.5)); WOJ.set_expr('angry' if t < tsu else 'smug')
    o = smooth((t - tf) / 0.35); CURTAIN.location = CURT + Vector((0.65 * o, 0, 1.25)); CURTAIN.scale = (1 - 0.75 * o, 1, 1)
    if t < tsu:
        SPY.pose(SPY_P, -10, t, sit=0.55, jump=-0.25, armL=(70, 20, 120), armR=(70, 20, 120), lean=15, head=(10, 0, 0)); exseq(SPY, t, [(0, 'worried'), (tf + 0.2, 'shock'), (ts, 'scared'), (tsc, 'scream')])
    else:
        u = smooth((t - tsu) / 0.3)
        SPY.pose(SPY_P, -10, t, sit=0.55 * (1 - u), jump=-0.25 * (1 - u), armL=(70 + 100 * u, 20, 120 * (1 - u)), armR=(70 + 100 * u, 20, 120 * (1 - u)), head=(0, 6 * math.sin(t * 25), 0)); SPY.set_expr('scared')
    if t > ts: sweat(SPY, t)
    for k, o_ in enumerate(DROPS):
        sp = SHOWERS[k % 3]; f = (t * 1.6 + k * 0.137) % 1.0
        o_.location = sp + Vector((0.18 * math.sin(k * 2.3), 0.18 * math.cos(k * 1.7), -2.3 * f))
    a = R_('s09', 'found', off=-0.15); b = R_('s09', 'the spy', 1, off=-0.12); c_ = R_('s09', 'surrendered', off=-0.12)
    camseq(lt, [(0.0, LINE(SCC + Vector((-1.2, -2.0, 1.9)), SCC + Vector((-0.4, -2.0, 1.7)), SCC + Vector((-1.6, 0.6, 1.2)), WOJ9 + Vector((0, 0, 1.5)), 0.0, a, 66, 62)),
                (a, LINE(CURT + Vector((-0.6, -2.0, 1.4)), CURT + Vector((-0.3, -1.6, 1.3)), CURT + Vector((0, 0.3, 1.0)), CURT + Vector((0, 0.4, 1.0)), a, b, 60, 56)),
                (b, ORBIT(HD(SPY), 1.3, -15, 14, 0.05, 56, 0.12, b, rmin=1.0)),
                (c_, LINE(SCC + Vector((0.2, -2.0, 1.4)), SCC + Vector((0.5, -1.9, 1.3)), CURT + Vector((-0.6, 0, 1.3)), CURT + Vector((-0.5, 0, 1.3)), c_, d, 64, 62))])

# ===================================================================== S10 harbour: orders to sail to Italy; the British: no animals on the ship
OFF_P = SD + Vector((-4.4, 0.5, 0)); COL_Y = 0.5
def s10(lt, d):
    t = S0('s10') + lt; L_harbor(); tbr = TP('british'); tn = TP('no animals'); tsh = TP('ship')
    stop = tbr - 0.2; x0, x1 = -13.0, -6.0
    def col(i):    # column position: Wojtek leads, soldiers behind
        u = clamp((t - S0('s10')) / max(0.3, stop - S0('s10'))); x = x0 + (x1 - x0) * u - 1.4 * i
        return SD + Vector((x, COL_Y + (0.35 if i % 2 else -0.15), 0)), u < 1.0
    p, mv = col(0); woj_cap(False)
    WOJ.pose(p, 90 if mv else 80, t, walk=1.5 if mv else 0.0, armL=(20, 15, 20), armR=(20, 15, 20)); exseq(WOJ, t, [(0, 'happy'), (tn + 0.15, 'sad'), (tsh, 'teary')])
    for i, C in enumerate([SOL1, SOL2]):
        q, mv2 = col(i + 1); C.pose(q, 90, t, walk=1.8 if mv2 else 0.0, armL=(20, 10, 20), armR=(20, 10, 20)); exseq(C, t, [(0, 'happy'), (tn + 0.2, 'shock')])
    crowd_place([col(i + 3)[0] for i in range(5)], t, lambda k, p: 90 if t < stop else 80)
    u = smooth((t - tbr + 0.25) / 0.35); hold = smooth((t - tn + 0.15) / 0.3)
    OFF.pose(OFF_P + Vector((-0.9 * u, 0, 0)), -90 if u > 0.05 else -30, t, armR=(90 * u + 70 * hold, 0, 0) if hold < 0.05 else (165, 15, 15), armL=(20, 10, 20) if hold < 0.05 else (165, 15, 15))
    exseq(OFF, t, [(0, 'neutral'), (tbr, 'angry'), (tn, 'talk'), (tn + 0.3, 'angry')])
    if hold > 0.02:
        bpy.context.view_layer.update(); NOSIGN.location = hands(OFF) + Vector((0, 0, 0.42)); NOSIGN.rotation_euler = (0, 0, 0); popscale(NOSIGN, popk(t, tn - 0.15, 0.3))
    a = R_('s10', 'british', off=-0.12); b = R_('s10', 'no animals', off=-0.12); c_ = R_('s10', 'ship', off=-0.12)
    camseq(lt, [(0.0, LINE(SD + Vector((-14.0, -7.5, 3.2)), SD + Vector((-9.0, -8.0, 2.6)), SD + Vector((-9.0, 4.0, 2.4)), SD + Vector((-5.0, 4.0, 2.2)), 0.0, a, 62, 60)),
                (a, ORBIT(HD(OFF), 2.0, -25, 14, 0.15, 60, 0.1, a, rmin=1.4)),
                (b, LINE(OFF_P + Vector((-0.6, -3.4, 1.9)), OFF_P + Vector((-0.8, -3.0, 2.0)), OFF_P + Vector((-0.9, 0, 2.1)), OFF_P + Vector((-1.1, 0, 2.2)), b, c_, 60, 58)),
                (c_, ORBIT(HD(WOJ), 1.6, 70, 12, 0.05, 56, 0.12, c_, rmin=1.2))])

# ===================================================================== S11 made Wojtek a real soldier: a name, a rank, a number, a paybook
W11 = DESK + Vector((-1.25, -0.55, 0)); Y11 = 35; CLERK = DESK + Vector((0, 0.75, 0)); DOCP = DESK + Vector((0, -0.05, 0.795))
def s11(lt, d):
    t = S0('s11') + lt; L_tent(); tna = TP('name'); tra = TP('rank'); tnu = TP('number'); tpb = TP('paybook'); trs = TP('real')
    pb = smooth((t - tpb + 0.05) / 0.3)
    WOJ.pose(W11, Y11 if t < tpb else Y11 - 25 * pb, t, armL=(40 + 50 * pb, 15, 30 + 60 * pb), armR=(40 + 50 * pb, 15, 30 + 60 * pb), head=(0, 6 * math.sin(t * 3), 0))
    exseq(WOJ, t, [(0, 'shock'), (trs, 'happy'), (tna, 'grin'), (tra, 'smug'), (tnu, 'happy'), (tpb, 'laugh')])
    if t > tra:
        woj_cap(True); k = popk(t, tra, 0.3)
        for o, s0 in zip(WCAP, WCAP_S0): o.scale = tuple(v * max(1e-3, k) for v in s0)
    SOL1.pose(CLERK, 0, t, sit=1.0, jump=0.45 + 0.04 - 0.0945 * SOL1.H, armR=(60, 10, 50), armL=(55, 10, 50)); exseq(SOL1, t, [(0, 'think'), (tna, 'talk'), (tna + 0.4, 'happy')])
    DOC.location = DOCP; DOC.rotation_euler = (0, 0, 0.1)
    sk = clamp((t - tna + 0.25) / 0.25); slam = math.sin(math.pi * sk)
    STAMP.location = DOCP + Vector((0.05, 0, 0.32 - 0.3 * slam if t < tna + 0.05 else 0.3)) if sk < 1 else DOCP + Vector((0.55, 0.15, 0.0))
    if t > tna - 0.05: INKMARK.location = DOCP + Vector((0.05, 0, 0.003)); burst(DOCP + Vector((0.05, 0, 0.1)), t, tna, 10, 0.3)
    SOL2.pose(W11 + Vector((-0.9, 0.5, 0)), yaw_to(W11 + Vector((-0.9, 0.5, 0)), W11), t, armR=(80, -10, 20) if t < tna else (35, -5, 95), armL=(35, -5, 95)); exseq(SOL2, t, [(0, 'talk'), (trs + 0.3, 'grin'), (tna, 'happy')])
    if t > tnu - 0.05:
        bpy.context.view_layer.update(); TAG.location = WOJ.neck.matrix_world @ Vector((0, -WOJ.R * 0.8, -WOJ.R * 0.25)); TAG.rotation_euler = (0, 0, math.radians(Y11)); popscale(TAG, popk(t, tnu - 0.05, 0.25), (1.6, 1.6, 1.6))
        burst(TAG.location, t, tnu, 10, 0.3)
    if t > tpb - 0.1:
        bpy.context.view_layer.update(); PAYBOOK.location = hands(WOJ) + fv(Y11 - 25 * pb) * 0.08 + Vector((0, 0, 0.12)); PAYBOOK.rotation_euler = (math.radians(-10), 0, math.radians(Y11 - 25 * pb)); popscale(PAYBOOK, popk(t, tpb - 0.1, 0.3), (1.5, 1.5, 1.5))
    a = R_('s11', 'he got', off=-0.12); b = R_('s11', 'a rank', off=-0.12); c_ = R_('s11', 'a number', off=-0.12); e = R_('s11', 'paybook', off=-0.15)
    camseq(lt, [(0.0, ORBIT(lambda: (WOJ.headw() + SOL2.headw()) * 0.5 + Vector((0, 0, -0.3)), 2.6, 10, -10, 0.2, 62, 0.08)),
                (a, LINE(DESK + Vector((-0.2, -1.5, 1.6)), DESK + Vector((0.0, -1.2, 1.4)), DOCP + Vector((0, 0.1, 0.2)), DOCP + Vector((0, 0, 0.05)), a, b, 56, 52)),
                (b, ORBIT(HD(WOJ), 1.6, 30, -12, 0.1, 58, 0.1, b, rmin=1.25)),
                (c_, ORBIT(lambda: WOJ.neck.matrix_world.translation.copy(), 1.4, 20, 10, 0.0, 56, 0.1, c_, rmin=1.1)),
                (e, ORBIT(lambda: (WOJ.headw() + PAYBOOK.location) * 0.5, 1.8, 15, -10, 0.0, 58, 0.1, e, rmin=1.35))])

# ===================================================================== S12 Private Wojtek (salute, flag)
W12 = SB + Vector((1.6, 1.6, 0))
def s12(lt, d):
    t = S0('s12') + lt; L_tent(); woj_cap(True); tp = TP('private')
    u = smooth((t - tp) / 0.25)
    WOJ.pose(W12, 0, t, armR=(40 + 70 * u, 70 * u, 30 + 110 * u), armL=(10, 10, 10), head=(-6, 0, 0)); WOJ.set_expr('smug' if t < tp + 0.3 else 'happy')
    PRIVSIGN.location = PRIV_P + Vector((0, -0.05, 0)); popscale(PRIVSIGN, popk(t, tp, 0.3))
    burst(PRIV_P + Vector((0, -0.1, 0)), t, tp, 16, 1.0)
    camseq(lt, [(0.0, LINE(W12 + Vector((0.7, -2.2, 0.6)), W12 + Vector((0.4, -2.6, 0.7)), W12 + Vector((0.1, 0, 2.0)), W12 + Vector((0.0, 0, 2.2)), 0.0, d, 66, 70))])

# ===================================================================== S13 1944, Monte Cassino: the big guns run out of shells
GUNNERS = [SE + Vector((x, y, 0)) for (x, y) in [(-3.2, 2.6), (-1.2, 2.4), (1.6, 3.4), (3.6, 3.4), (-4.0, 4.2)]]
def gun_fire(t, times, bar, src_y=-2.15):
    for i, tf in enumerate(times):
        f = (t - tf)
        if 0 <= f < 0.9:
            bar.location = (0, -0.1 + 0.35 * math.exp(-f * 8) * (f > 0), 1.05)
            bpy.context.view_layer.update(); m = bar.matrix_world @ Vector((0, src_y, 0))
            for k, o in enumerate(FLASH[:1]):
                if f < 0.12: o.location = m; s = 0.5 + 2.0 * f; o.scale = (s, s, s)
            for k, o in enumerate(BIGSMOKE[:7] if bar is BAR1 else BIGSMOKE[7:]):
                g = clamp(f / 0.9 + k * 0.02); o.location = m + Vector((0.3 * math.sin(k * 1.9), -0.4 * g * k * 0.3, 0.6 * g * k * 0.25)); s = 0.3 + 0.9 * g; o.scale = (s, s, s)
def s13(lt, d):
    t = S0('s13') + lt; L_battle(); tg = TP('big'); tr = TP('running'); to = TP('shells')
    gun_fire(t, [S0('s13') + 0.2, S0('s13') + 1.5, S0('s13') + 2.7], BAR1); gun_fire(t, [S0('s13') + 0.8, S0('s13') + 2.1], BAR2)
    crowd_place(GUNNERS, t, lambda k, p: 160)
    SOL1.pose(EMPTYCR.location + Vector((0.2, -0.75, 0)), 10, t, armL=(60, 20, 40), armR=(60, 20, 40), lean=25 if t < tr else 5, head=(20 if t < tr else -5, 0, 0)); exseq(SOL1, t, [(0, 'think'), (tr, 'worried'), (to, 'scared')])
    SOL2.pose(EMPTYCR.location + Vector((1.2, -0.5, 0)), -30, t, armL=(30, 40, 100) if t > to else (20, 10, 20), armR=(30, 40, 100) if t > to else (20, 10, 20)); exseq(SOL2, t, [(0, 'worried'), (to, 'sad')])
    a = R_('s13', 'the big', off=-0.12)
    camseq(lt, [(0.0, LINE(SE + Vector((6.0, -9.0, 3.6)), SE + Vector((1.0, -8.0, 2.6)), SE + Vector((0.0, 10.0, 4.0)), SE + Vector((-0.5, 4.0, 2.0)), 0.0, a, 64, 62)),
                (a, ORBIT(lambda: EMPTYCR.location + Vector((0.5, -0.4, 1.0)), 2.6, -58, 12, 0.3, 62, 0.1, a, rmin=1.8))])

# ===================================================================== S14 the bear walked to the truck, picked up a heavy crate, carried it to the guns
TRUCK_TAIL = SE + Vector((-6.05, -1.0, 0)); W14A = SE + Vector((-5.2, -1.0, 0)); W14B = SE + Vector((-1.4, 0.9, 0))
CR_TRUCK = SE + Vector((-6.25, -1.0, 1.13))
def carry(C, yaw, crt, up=0.0):
    bpy.context.view_layer.update(); crt.location = hands(C) + fv(yaw) * 0.18 + Vector((0, 0, -0.18 + up)); crt.rotation_euler = (0, 0, math.radians(yaw))
def s14(lt, d):
    t = S0('s14') + lt; L_battle(); woj_cap(True); tw = TP('walked'); tp = TP('picked'); th = TP('heavy'); tc = TP('carried')
    crt = CRATES[0]
    if t < tp:
        p, mv = walkpos(SE + Vector((-2.2, -2.4, 0)), W14A, t, S0('s14') + 0.1, tp - S0('s14') - 0.3)
        WOJ.pose(p, yaw_to(p, TRUCK_TAIL) if mv else -90, t, walk=1.5 if mv else 0.0, armL=(20, 15, 20), armR=(20, 15, 20)); WOJ.set_expr('happy')
        crt.location = CR_TRUCK
    elif t < tc:
        u = smooth((t - tp) / 0.45)
        WOJ.pose(W14A, -90 + 0 * u, t, armL=(50 + 30 * u, 8, 40 - 20 * u), armR=(50 + 30 * u, 8, 40 - 20 * u), lean=18 * (1 - u), head=(-6, 0, 0)); exseq(WOJ, t, [(tp, 'squint'), (th + 0.2, 'smug')])
        if u < 0.05: crt.location = CR_TRUCK
        else:
            bpy.context.view_layer.update(); tgt = hands(WOJ) + fv(-90) * 0.25 + Vector((0, 0, -0.15)); crt.location = CR_TRUCK.lerp(tgt, smooth((t - tp - 0.1) / 0.3)); crt.rotation_euler = (0, 0, math.radians(-90))
    else:
        p, mv = walkpos(W14A, W14B, t, tc, max(0.5, d + S0('s14') - tc))
        yw = yaw_to(W14A, W14B)
        WOJ.pose(p, yw, t, walk=1.4, armL=(80, 8, 20), armR=(80, 8, 20), head=(-4, 0, 0)); WOJ.set_expr('smug')
        carry(WOJ, yw, crt, 0.0)
    crowd_place(GUNNERS[:3], t, lambda k, p: yaw_to(p, WOJ.root.location))
    a = R_('s14', 'picked', off=-0.15); b = R_('s14', 'carried', off=-0.12)
    camseq(lt, [(0.0, LINE(SE + Vector((-1.0, -6.6, 2.0)), SE + Vector((-2.4, -6.2, 1.9)), SE + Vector((-4.0, 0.0, 1.4)), TRUCK_TAIL + Vector((0, 0, 1.3)), 0.0, a, 62, 60)),
                (a, ORBIT(lambda: WOJ.headw() + Vector((-0.4, 0, -0.4)), 2.4, -40, 10, 0.1, 60, 0.08, a, rmin=1.7)),
                (b, ORBIT(lambda: WOJ.headw() + Vector((0, 0, -0.3)), 2.4, 100, -10, 0.15, 60, 0.04, b, rmin=1.8))])

# ===================================================================== S15 then another. and another. never dropped a single one
def stack_pos(i): return STACK_P + Vector((0.75 * (i % 2) - 0.35, 0.0, 0.45 * (i // 2)))
W15 = STACK_P + Vector((0.4, -1.1, 0))
def s15(lt, d):
    t = S0('s15') + lt; L_battle(); woj_cap(True); ta1 = TP('another', 1); ta2 = TP('another', 2); tn = TP('never', 2); ts = TP('single')
    n = 1 + (t >= ta1) + (t >= ta2) + int(clamp((t - ta2 - 0.3) / 0.25, 0, 3))
    for i in range(min(n, 6)): CRATES[1 + i].location = stack_pos(i); CRATES[1 + i].rotation_euler = (0, 0, 0.04 * i)
    if t < tn:
        ph = ((t - S0('s15')) % 0.7) / 0.7; yaw = yaw_to(W15, STACK_P)
        WOJ.pose(W15 + fv(yaw) * (-0.3 * math.sin(math.pi * ph)), yaw, t, walk=1.0, armL=(80, 8, 20), armR=(80, 8, 20)); WOJ.set_expr('happy' if int(t * 3) % 2 else 'grin')
        carry(WOJ, yaw, CRATES[0])
    else:
        p, mv = walkpos(STACK_P + Vector((1.6, 0.2, 0)), STACK_P + Vector((1.2, -2.2, 0)), t, tn, d + S0('s15') - tn)
        sw = 6 * math.sin(t * 7)
        WOJ.pose(p, 0, t, walk=1.2, armL=(150, 25, 40), armR=(150, 25, 40), side=sw, head=(-10, sw, 0)); exseq(WOJ, t, [(tn, 'smug'), (ts, 'mystic')])
        bpy.context.view_layer.update(); top = WOJ.headw() + Vector((0, 0, WOJ.R * 1.15))
        for j in range(3):
            c_ = CRATES[6 + j]; c_.location = top + Vector((0.05 * math.sin(t * 7 + j) * j, 0, 0.45 * j)); c_.rotation_euler = (0, math.radians(sw * 0.6 * (j + 1)), 0.1 * j)
    crowd_place(GUNNERS + [STACK_P + Vector((x, y, 0)) for (x, y) in [(-2.2, -0.6), (3.0, -0.4), (-1.6, 1.6)]], t, lambda k, p: yaw_to(p, WOJ.root.location), cheer=1.0 if t > tn else 0.0)
    a = R_('s15', 'another', 1, off=-0.1); b = R_('s15', 'another', 2, off=-0.1); c_ = R_('s15', 'never', 2, off=-0.12)
    camseq(lt, [(0.0, LINE(STACK_P + Vector((3.4, -0.4, 1.5)), STACK_P + Vector((3.0, -0.9, 1.4)), STACK_P + Vector((0.3, -0.7, 1.0)), STACK_P + Vector((0.3, -0.7, 1.0)), 0.0, a, 58, 56)),
                (a, LINE(STACK_P + Vector((-3.0, -0.2, 1.6)), STACK_P + Vector((-2.6, -0.7, 1.5)), STACK_P + Vector((0.2, -0.7, 1.1)), STACK_P + Vector((0.2, -0.7, 1.1)), a, b, 58, 56)),
                (b, LINE(STACK_P + Vector((2.8, 0.2, 2.0)), STACK_P + Vector((2.4, -0.4, 1.8)), STACK_P + Vector((0.2, -0.6, 1.3)), STACK_P + Vector((0.2, -0.6, 1.4)), b, c_, 60, 58)),
                (c_, LINE(STACK_P + Vector((0.6, -5.2, 1.4)), STACK_P + Vector((0.9, -5.4, 1.6)), STACK_P + Vector((1.3, -1.0, 2.2)), STACK_P + Vector((1.2, -1.8, 2.6)), c_, d, 62, 64))])

# ===================================================================== S16 they made him a corporal
W16 = STACK_P + Vector((1.4, -1.6, 0))
def s16(lt, d):
    t = S0('s16') + lt; L_battle(); woj_cap(True); tc = TP('corporal')
    STRIPE.hide_render = False; popscale(STRIPE, max(1e-3, popk(t, tc - 0.2, 0.3)))
    u = smooth((t - tc) / 0.25)
    WOJ.pose(W16, 0, t, armR=(40 + 70 * u, 70 * u, 30 + 110 * u), armL=(15, 30, 10), head=(-6, 0, 0)); exseq(WOJ, t, [(0, 'shock'), (tc, 'laugh')])
    SOL1.pose(W16 + Vector((-1.2, 0.75, 0)), yaw_to(W16 + Vector((-1.2, 0.75, 0)), W16), t, armR=(110, 60, 140), armL=(10, 10, 10)); SOL1.set_expr('happy')
    crowd_place([W16 + Vector((x, y, 0)) for (x, y) in [(-2.4, 1.0), (-1.0, 1.6), (1.0, 1.6), (2.4, 1.0), (1.6, -0.6)]], t, lambda k, p: yaw_to(p, W16), salute=True)
    bpy.context.view_layer.update(); burst(STRIPE.matrix_world.translation, t, tc - 0.15, 12, 0.35)
    if t > tc: confetti(W16 + Vector((0, 0.4, 0)), t, 40, 2.4, 3.8)
    camseq(lt, [(0.0, ORBIT(lambda: STRIPE.matrix_world.translation.copy() + Vector((0, 0, 0.25)), 2.0, -60, 14, 0.1, 56, 0.06, rmin=1.6)),
                (R_('s16', 'corporal', off=-0.05), ORBIT(lambda: WOJ.headw() + Vector((0, 0, -0.3)), 2.2, -15, 10, 0.1, 60, 0.08, R_('s16', 'corporal', off=-0.05)))])

# ===================================================================== S17 painted him on their trucks: a bear carrying a shell
BADGE2_P = TRUCK2.location + Vector((-2.2, -1.065, 1.2)); PAINTER = BADGE2_P + Vector((0.95, -0.7, -1.2)); W17 = BADGE2_P + Vector((-1.4, -0.9, -1.2))
def s17(lt, d):
    t = S0('s17') + lt; L_battle(); woj_cap(True); STRIPE.hide_render = False; tp = TP('painted'); tb = TP('a bear'); tc = TP('carrying')
    r = smooth((t - tp + 0.2) / 1.4); BADGE2.scale = (max(1e-3, r), max(1e-3, r), 1)
    br = math.sin(t * 14)
    SOL2.pose(PAINTER, yaw_to(PAINTER, BADGE2_P + Vector((0, 0.5, 0))), t, armR=(95 + 12 * br * (r < 1), 25, 30), armL=(20, 10, 20)); exseq(SOL2, t, [(0, 'think'), (tp + 1.2, 'happy')])
    held(BRUSH, SOL2, 'R', (-0.05 - 0.05 * br, 0, 0.12), (math.radians(60), 0, 0))
    if t < tc:
        WOJ.pose(W17, 15, t, armL=(35, -5, 95), armR=(35, -5, 95), head=(0, 8, 0)); exseq(WOJ, t, [(0, 'think'), (tp + 1.2, 'shock'), (tb, 'laugh')])
    else:
        u = smooth((t - tc) / 0.3)
        WOJ.pose(W17, 15 - 15 * u, t, armR=(60 + 60 * u, 10, 120), armL=(35 + 30 * u, 20, 70), head=(0, -10 * u, 0)); WOJ.set_expr('smug')
        held(SHELL, WOJ, 'R', (0.02, -0.06, -0.12), (math.radians(8), 0, 0))
    a = R_('s17', 'a bear', off=-0.15); b = R_('s17', 'carrying', off=-0.1)
    camseq(lt, [(0.0, LINE(BADGE2_P + Vector((-1.0, -3.4, 0.2)), BADGE2_P + Vector((0.3, -2.8, 0.1)), BADGE2_P + Vector((-0.6, 0, -0.3)), BADGE2_P + Vector((0.1, 0, 0.0)), 0.0, a, 62, 58)),
                (a, LINE(BADGE2_P + Vector((0.1, -1.7, 0.0)), BADGE2_P + Vector((0.05, -1.3, 0.0)), BADGE2_P, BADGE2_P, a, b, 50, 46)),
                (b, LINE(BADGE2_P + Vector((-0.7, -3.6, 0.3)), BADGE2_P + Vector((-0.8, -3.2, 0.35)), BADGE2_P + Vector((-0.75, 0, 0.1)), BADGE2_P + Vector((-0.8, 0, 0.15)), b, d, 60, 58))])

# ===================================================================== S18 retired to a zoo in Scotland; old soldiers came to visit, shouted in Polish
def s18(lt, d):
    t = S0('s18') + lt; L_zoo(); tz = TP('zoo'); tw = TP('when'); tsh = TP('shouted'); tpo = TP('polish', 2)
    up = smooth((t - tsh - 0.2) / 0.5)
    WOJ.pose(WOJ_PEN, 0, t, sit=1.0 - up, jump=(0.13 - 0.0945 * WOJ.H) * (1 - up), legL=(0, -90 * (1 - up)), legR=(0, -90 * (1 - up)), armL=(30, 20, 30), armR=(30, 20, 30), lean=-10 * (1 - up), head=(0, 10 * math.sin(t * 1.5) * (1 - up), 0))
    exseq(WOJ, t, [(0, 'calm'), (tsh + 0.1, 'shock'), (tpo, 'happy')])
    for i, (C, P) in enumerate([(OLD1, VIS_A), (OLD2, VIS_B)]):
        p, mv = walkpos(P + Vector((-3.6 + 0.4 * i, -2.2, 0)), P, t, tw - 0.2 + 0.2 * i, 1.4)
        if t < tsh:
            C.pose(p, yaw_to(p, P) if mv else 180, t, walk=1.4 if mv else 0.0, armL=(20, 10, 20), armR=(20, 10, 20)); C.set_expr('happy')
        else:
            C.pose(P, 180, t, armL=(100, -25, 140), armR=(100, -25, 140), head=(-10, 0, 0), lean=-6); talkflap(C, t + i * 0.1, 'grin', 'talk', 7)
    a = R_('s18', 'when', off=-0.12); b = R_('s18', 'shouted', off=-0.12)
    camseq(lt, [(0.0, LINE(SF + Vector((-6.5, -7.0, 2.6)), SF + Vector((-3.0, -6.6, 2.2)), SIGN_F.location + Vector((0, 0, 2.0)), WOJ_PEN + Vector((0, 0, 1.0)), 0.0, a, 62, 60)),
                (a, LINE(SF + Vector((0.3, -6.0, 2.0)), SF + Vector((0.2, -4.8, 2.0)), WOJ_PEN + Vector((0, 0, 1.0)), WOJ_PEN + Vector((0, 0, 1.2)), a, b, 60, 58)),
                (b, LINE(SF + Vector((-0.4, -0.95, 1.35)), SF + Vector((0.1, -0.85, 1.4)), VIS_A + Vector((0.6, 0, 1.4)), VIS_A + Vector((0.8, 0, 1.4)), b, b + 1.0, 64, 62)),
                (b + 1.05, LINE(VIS_A + Vector((0.5, -2.6, 1.6)), VIS_A + Vector((0.6, -2.4, 1.7)), WOJ_PEN + Vector((0, 0, 1.4)), WOJ_PEN + Vector((0, 0, 1.6)), b + 1.05, d, 58, 54))])

# ===================================================================== S19 and threw him a cigarette. he ate it.
def s19(lt, d):
    t = S0('s19') + lt; L_zoo(); tt = TP('threw'); ta = TP('ate', 2); tc = tt + 0.75
    th = smooth((t - tt + 0.15) / 0.25)
    OLD1.pose(VIS_A, 180, t, armR=(60 + 120 * th if t < tt + 0.1 else 160 - 100 * smooth((t - tt - 0.1) / 0.3), 15, 60 * (1 - th)), armL=(20, 10, 20)); exseq(OLD1, t, [(0, 'grin'), (tt, 'happy'), (tc + 0.2, 'laugh')])
    OLD2.pose(VIS_B, 180, t, armL=(150, 30, 20) if t > tc else (20, 10, 20), armR=(150, 30, 20) if t > tc else (20, 10, 20)); exseq(OLD2, t, [(0, 'happy'), (tc + 0.1, 'laugh')])
    jump = 0.25 * math.sin(math.pi * clamp((t - tc + 0.2) / 0.4))
    WOJ.pose(WOJ_PEN, 0, t, armL=(30, 20, 30), armR=(30, 20, 30), jump=jump, head=(-15 * (tt < t < tc), 0, 0))
    if t < tc - 0.25: WOJ.set_expr('happy')
    elif t < tc + 0.05: WOJ.set_expr('grin')
    elif t < ta + 0.5: chew(WOJ, t, 6.0)
    else: WOJ.set_expr('smug')
    if tt <= t < tc:
        bpy.context.view_layer.update(); f = (t - tt) / (tc - tt); src = VIS_A + Vector((0.3, 0.0, 1.9)); dst = mouthw(WOJ, 0)
        CIG2.location = src.lerp(dst, f) + Vector((0, 0, 1.2 * math.sin(math.pi * f))); CIG2.rotation_euler = (0, t * 14, t * 5)
    elif t < tt: held(CIG2, OLD1, 'R', (0, 0, 0.03), (0, 0, 0))
    if t > tc: puff(SMOKE[:3], mouthw(WOJ, 0) + Vector((0.12, -0.1, 0.12)), t, 0.7, 0.9, 0.015, 0.06, (0.25, 0, 0))
    a = R_('s19', 'threw', off=-0.12)
    camseq(lt, [(0.0, LINE(VIS_A + Vector((-1.2, -2.0, 1.7)), VIS_A + Vector((-0.4, -2.2, 1.9)), VIS_A + Vector((0.4, 2.0, 1.8)), WOJ_PEN + Vector((0, 0, 1.7)), 0.0, tc - S0('s19'), 60, 56)),
                (tc - S0('s19'), ORBIT(lambda: WOJ.headw() + Vector((0, 0, -0.05)), 1.6, 10, -10, 0.05, 54, 0.12, tc - S0('s19'), rmin=1.2))])

PLAN = [('s01', s01, 0.0), ('s02', s02, TP('the price') - 0.12), ('s03', s03, TP('they named') - 0.12), ('s04', s04, TP('he was so') - 0.12),
        ('s05', s05, TP('but wojtek') - 0.12), ('s06', s06, TP('soon') - 0.12), ('s07', s07, TP('he drank') - 0.12), ('s08', s08, TP('every') - 0.12),
        ('s09', s09, TP('one night') - 0.12), ('s10', s10, TP('then the army') - 0.12), ('s11', s11, TP('so the poles') - 0.12), ('s12', s12, TP('private wojtek') - 0.12),
        ('s13', s13, TP('in 1944') - 0.12), ('s14', s14, TP('so the bear') - 0.12), ('s15', s15, TP('then another') - 0.12), ('s16', s16, TP('they made him') - 0.12),
        ('s17', s17, TP('his company') - 0.12), ('s18', s18, TP('after the war') - 0.12), ('s19', s19, TP('and threw') - 0.12)]
for i, (n, fn, t0) in enumerate(PLAN):
    t1 = PLAN[i + 1][2] if i + 1 < len(PLAN) else END
    _SH[n] = t0; shot(n, t0, t1, fn)
