# ===================================================================== K12 TURTLE HOUSE — shots (KING style: continuous moving camera, whips, push-ins)
W = words(K12 + 'words.json')
import re as _re
from mathutils import Quaternion
_NW = [_re.sub(r"[^a-z0-9']", '', w[0].lower()) for w in W]
def WI(phrase, n=1):
    ws = [_re.sub(r"[^a-z0-9']", '', x) for x in phrase.lower().split()]; c = 0
    for i in range(len(_NW) - len(ws) + 1):
        if _NW[i:i + len(ws)] == ws:
            c += 1
            if c == n: return i
    raise ValueError('phrase not found: ' + phrase)
def TP(phrase, n=1): return W[WI(phrase, n)][1]
def TE(phrase, n=1): i = WI(phrase, n) + len(phrase.split()) - 1; return W[i][2]
END = W[-1][2] + 0.35
_SH = {}
def S0(name): return _SH[name]

def cam(lt, keys, roll_keys=None):
    """keys: [(t, pos, tgt, fov)], positions absolute. smooth piecewise (ease in-out per segment)"""
    if lt <= keys[0][0]: k0 = k1 = keys[0]; u = 0
    elif lt >= keys[-1][0]: k0 = k1 = keys[-1]; u = 0
    else:
        for i in range(len(keys) - 1):
            if keys[i][0] <= lt < keys[i + 1][0]: k0, k1 = keys[i], keys[i + 1]; break
        u = (lt - k0[0]) / max(1e-6, k1[0] - k0[0]); u = u * u * (3 - 2 * u)
    p = Vector(k0[1]).lerp(Vector(k1[1]), u); g = Vector(k0[2]).lerp(Vector(k1[2]), u); f = k0[3] + (k1[3] - k0[3]) * u
    r = 0.0
    if roll_keys:
        for (a, b, ra, rb) in roll_keys:
            if a <= lt <= b: r = ra + (rb - ra) * smooth((lt - a) / max(1e-6, b - a))
            elif lt > b: r = rb
    look(p, g, f, r)
def shake(amp, t, f=13.0):
    CAM.location += Vector((amp * math.sin(t * f * 1.7), amp * 0.6 * math.sin(t * f * 2.3 + 1), amp * math.sin(t * f * 1.3 + 2)))
    CAM.rotation_euler.rotate_axis('Z', math.radians(amp * 6 * math.sin(t * f * 1.9)))
def exseq(C, t, seq, default=None):
    e = default or seq[0][1]
    for (ta, ex) in seq:
        if t >= ta: e = ex
    C.set_expr(e) if hasattr(C, 'set_expr') else set_face(C.headm, e)
def V3(o, x, y, z): return Vector(o) + Vector((x, y, z))
def yaw_to(p, q, off=0.0):
    d = Vector(q) - Vector(p); return math.degrees(math.atan2(d.x, -d.y)) + off

# ---------------------------------------------------------------- round 2 camera: continuous orbits / dollies, a whip every ~1.2 s
RK = float(os.environ.get('RK', '0.85')); RATEK = float(os.environ.get('RATEK', '1.9')); WHIPA = float(os.environ.get('WHIPA', '62'))
RMIN = float(os.environ.get('RMIN', '1.35')); PUSHK = float(os.environ.get('PUSHK', '1.0')); ZOOMK = float(os.environ.get('ZOOMK', '0.0'))
WHIPS = (1.0, 2.2, 3.4, 4.6, 5.8, 7.0)
def ORBIT(c, r, a0, rate, h=0.25, fov=66, push=0.12, t0=0.0, dz=0.0, rmin=None):
    """camera circles subject c (Vector or callable) at radius r; a=0 -> camera on the subject's -Y side (in front of a yaw-0 character)"""
    def f(lt):
        cc = c() if callable(c) else Vector(c); u = lt - t0
        R_ = r * RK; H_ = max(h * RK, 0.30 * R_) if h >= 0 else h * RK      # round 3: close (face 25-45% of width), slightly from above
        sg = 1 if rate >= 0 else -1; wk = sum(smooth((u - tw) / 0.3) for tw in WHIPS if tw < u + 0.01)   # whip arcs every ~1.2 s
        a = math.radians(a0 + rate * RATEK * u + sg * WHIPA * wk); rr = max(R_ * max(0.35, 1 - push * PUSHK * u), RMIN if rmin is None else rmin)      # round 3: push-in never closer than RMIN
        return cc + Vector((rr * math.sin(a), -rr * math.cos(a), H_ * rr / R_)), cc + Vector((0, 0, dz)), math.degrees(2 * math.atan(math.tan(math.radians(fov) / 2) / (1 + ZOOMK * max(0.0, u))))
    return f
def LINE(p0, p1, g0, g1, t0, t1, f0=70, f1=None):
    def f(lt):
        u = clamp((lt - t0) / max(1e-6, t1 - t0)); u = 0.6 * u + 0.4 * smooth(u)
        P0, P1, G0, G1 = [x() if callable(x) else Vector(x) for x in (p0, p1, g0, g1)]
        return P0.lerp(P1, u), G0.lerp(G1, u), f0 + ((f1 if f1 is not None else f0) - f0) * u
    return f
def camseq(lt, segs, whip=0.24, roll=0.0):
    i = 0
    for k, (ts, _) in enumerate(segs):
        if lt >= ts: i = k
    p, g, fv = segs[i][1](lt)
    if i > 0 and lt < segs[i][0] + whip:
        u = smooth((lt - segs[i][0]) / whip); p0, g0, f0 = segs[i - 1][1](lt)
        gb = g0.lerp(g, u); d0 = p0 - gb; d1 = p - gb          # round 3: whip = swing around the subject (never through it)
        if d0.length > 1e-4 and d1.length > 1e-4:
            q = d0.normalized().rotation_difference(d1.normalized()); q = Quaternion().slerp(q, u)
            p = gb + (q @ d0.normalized()) * (d0.length + (d1.length - d0.length) * u)
        else: p = p0.lerp(p, u)
        g = gb; fv = f0 + (fv - f0) * u
    look(p, g, fv, roll)
def HD(C, dz=0.0): return lambda: C.headw() + Vector((0, 0, dz))

# ---------------------------------------------------------------- lighting presets (round 2: warm interiors, purple nights, golden hour)
TENT_LIGHTS = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.name.startswith(('orbL', 'candL', 'lanL'))]
_orb_b = ORB.data.materials[0].node_tree.nodes['Principled BSDF']
ORB.data.materials[0].surface_render_method = 'BLENDED'; _orb_b.inputs['Alpha'].default_value = 0.35
def lights(tent=False, torches=False):
    for o in TENT_LIGHTS: o.data.energy = (18 if o.name.startswith('orbL') else 40 if o.name.startswith('candL') else 45) if tent else 0
    TFILL.data.energy = 600 if tent else 0
    for f, L in TORCHES: L.data.energy = 110 * float(os.environ.get('TORCHK', '1.0')) if torches else 0
    AHL.data.energy = 0
# round 3: faces are the brightest thing in every reference frame -> per-preset character fill + a camera-mounted warm key
def _desc(o):
    out = [o]
    for c in o.children: out += _desc(c)
    return out
_roots = [C.root for C in ALLC + KINGS] + [b.root for b in [EAGLE, GULL] + PIGEONS] + [TURT.root] + [c['root'] for c in CROWD]
CHAR_MATS = {}
for r_ in _roots:
    for o in _desc(r_):
        for ms in getattr(o, 'material_slots', []):
            m = ms.material
            if m and m.use_nodes and m.name not in CHAR_MATS and 'Principled BSDF' in m.node_tree.nodes:
                CHAR_MATS[m.name] = (m, m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value)
_kd = bpy.data.lights.new('camkey', 'AREA'); _kd.shape = 'DISK'; _kd.size = 1.2; _kd.color = lin('#FFE6CC')[:3]
KEYL = bpy.data.objects.new('camkey', _kd); link(KEYL); KEYL.parent = CAM; KEYL.location = (float(os.environ.get('KEYX', '0.35')), float(os.environ.get('KEYY', '0.45')), 0.1); KEYL.rotation_euler = (0, math.atan2(float(os.environ.get('KEYX', '0.35')), 1.5) * float(os.environ.get('KEYROT', '0')), 0)
try: _kd.use_shadow = False
except Exception: pass
FILLK = float(os.environ.get('FILLK', '1.0')); KEYK = float(os.environ.get('KEYK', '1.0'))
def charlight(fill, key):
    for m, b0 in CHAR_MATS.values(): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = b0 / 0.35 * fill * FILLK
    _kd.energy = key * KEYK
def L_tent(): sky('#5A1A60', '#2A0A40', 1.0, 0.9, 0.0, '#B98CFF', 60, -30); lights(tent=True); charlight(0.4, 14)
def L_night(clouds=0.35): sky('#5A1FA8', '#1A0848', 1.0, 0.34, 2.0 * float(os.environ.get('MOONK', '1.0')), '#8A6CFF', 38, 60, cloud=('#7A4AC8', clouds)); lights(torches=True); charlight(0.5, 18)
def L_gold(elev=14, az=-20, e=4.2): sky('#FF8A3A', '#5A2A9A', 1.0, 0.32, e * float(os.environ.get('GOLDK', '1.0')), '#FFA050', elev, az, cloud=('#FFB0B8', 0.85)); lights(); charlight(0.4, 10)
def L_day(): sky('#BFE8FF', '#1FB7F2', 1.0, 0.36, 5.0, '#FFE6C0', 52, 30, cloud=('#FFFFFF', 0.9)); lights(); charlight(0.35, 6)
def L_storm(t, flashes=()):
    fl = max([max(0.0, 1 - abs(t - tf) / 0.07) for tf in flashes] + [0.0])
    sky('#4A2A8A', '#140A36', 1.0 + 2.5 * fl, 0.26 + 1.2 * fl, 1.2 + 14 * fl, '#C8B8FF', 50, 40, cloud=('#5A3A9A', 0.6)); lights(); charlight(0.5, 18)

def pre_all(t):
    DUSTT[0] = t
    hide_all_chars()
    for H_ in HOUSES:
        H_['body'].rotation_euler = (0, 0, 0); H_['roof'].rotation_euler = (0, 0, 0)
        H_['body'].location = H_['c'] + Vector((0, 0, H_['h'] / 2)); H_['roof'].location = H_['c'] + Vector((0, 0, H_['h']))
        H_['door'].data.materials[0] = door_m
    for C in ALLC: C.set_sick(0.0)
    TURT.shell.scale = (0.3, 0.36, 0.22)
    for c in CROWD: c['root'].hide_render = False
    CLAM_TOP.rotation_euler = (0, 0, 0)
    campfire(False); quake_fx(False); kings_pose(t, 'happy'); _LOL.hide_render = False; _LOLT.hide_render = False
    _orb_b.inputs['Emission Color'].default_value = lin('#9F6BFF'); _orb_b.inputs['Base Color'].default_value = lin('#B48CFF')
    set_face(_crowd_head, 'happy')
    for i, c in enumerate(CROWD):
        for k, sh in enumerate(c['arms']): sh.rotation_euler = (math.radians(-10), math.radians((-1 if k == 0 else 1) * 15), 0)

_LOL = bpy.data.objects['lolc.012']; _LOLT = bpy.data.objects['lolt.012']
FTP, FTY = Vector((0, 1.3, 0.24)), 22
AYP, AYY = Vector((0, -0.62, 0.02)), 142
# ===================================================================== S01 TENT: prophecy + hook (vision in the orb at ~2.4 s)
def s01(lt, d):
    t = S0('s01') + lt; L_tent()
    FT.pose(FTP, FTY, t, sit=1.0, armL=(60, 25, 40), armR=(60, 25, 40), head=(10, 0, 0))
    AESY.pose(AYP, AYY, t, sit=1.0, armL=(20, 15, 50), armR=(20, 15, 50), head=(-5, 0, 0))
    th = TP('house would')
    exseq(FT, t, [(0, 'mystic'), (th - 0.2, 'smug'), (TP('fall on'), 'mystic')])
    exseq(AESY, t, [(0, 'neutral'), (TP('most famous'), 'smug'), (th + 0.2, 'shock'), (TP('his head'), 'scream')])
    v = smooth((t - th + 0.5) / 0.4)
    _orb_b.inputs['Emission Strength'].default_value = 0.35 + 0.55 * v   # round 4: no blown-out orb blobs
    _orb_b.inputs['Emission Color'].default_value = lin(mix_hex('#9F6BFF', '#3CFF6A', v))
    if t > th - 0.6:      # vision: a tiny house drops onto a tiny head inside the orb
        u = smooth((t - th + 0.1) / 0.35)
        VISION.location = ORB.location + Vector((0, 0, 0.08 - 0.1 * u)); VISION.rotation_euler = (0, 0, t * 0.8)
    fh, ah = HD(FT, -0.05), HD(AESY, -0.04)
    camseq(lt, [(0.0, LINE((1.7, -1.1, 1.4), (-0.55, -0.95, 1.3), (0, 0.35, 1.04), (0, 0.7, 1.2), 0.0, 1.2, 72, 66)),     # orb + fortune teller behind it (round 4: orb no longer fills the frame)
                (1.2, ORBIT(fh, 1.5, FTY + 30, -40, 0.35, 66, 0.15, 1.2)),                                                     # arc onto the fortune teller
                (th - 0.45 - S0('s01'), ORBIT(fh, 1.05, FTY + 85, -15, 0.05, 60, 0.25, th - 0.45 - S0('s01'))),              # round 6: her face lit by the vision (orb stays low in frame, never blown out)
                (TP('his head') - 0.2 - S0('s01'), ORBIT(ah, 0.8, AYY - 30, 45, 0.25, 68, 0.2, TP('his head') - 0.2 - S0('s01')))])  # whip to his scream

# ===================================================================== S02 STREET NIGHT: never walks into a house again
DOORX = AH['c'].x + 2.5
def s02(lt, d):
    t = S0('s02') + lt; L_night()
    AH['door'].data.materials[0] = doorglow_m; AHL.data.energy = 160
    x = DOORX + 0.9 + 0.9 * smooth(lt / 1.0)
    p = Vector((x, AH['c'].y, 0)); yw = yaw_to(p, (DOORX + 3.5, AH['c'].y - 1.2, 0))
    AESY.pose(p, yw, t, armL=(40, 60, 90), armR=(40, 60, 90), head=(0, 0, 20 * math.sin(t * 9) if lt > 0.6 else 0), lean=-10)
    exseq(AESY, t, [(0, 'scared'), (TP('house again') - 0.2, 'angry')])
    ah = HD(AESY)
    camseq(lt, [(0.0, ORBIT(ah, 1.9, yw + 70, -55, 0.45, 72, 0.18)), (1.05, ORBIT(ah, 0.85, yw + 15, -35, 0.2, 64, 0.2, 1.05))])

# ===================================================================== S03 THEATRE NIGHT: biggest plays, kings, crowds cried
STAGE = SK0 + Vector((0, 1.0, 1.0))
CRW = TH0 + Vector((-3.57, 9.82, 2.9))
def crowd_react(t, cry, cheer):
    set_face(_crowd_head, 'cry' if cry else ('laugh' if cheer else 'happy'))
    for i, c in enumerate(CROWD):
        for k, sh in enumerate(c['arms']):
            s = -1 if k == 0 else 1
            sh.rotation_euler = (math.radians(-150 if cry else (-160 + 25 * math.sin(t * 8 + i)) if cheer else -10), math.radians(s * (20 if cry else 15)), 0)
def s03(lt, d):
    t = S0('s03') + lt; L_night()
    ap = STAGE + Vector((0, 1.3, 0))
    AESY.pose(ap, 180, t, lean=(-10 * smooth((t - TP('biggest')) / 0.3) if TP('biggest') <= t < TP('athens') + 0.3 else 0),
              armL=(130, 25, 10) if t >= TP('athens') + 0.3 else (20, 30, 40), armR=(130, 25, 10) if t >= TP('athens') + 0.3 else (60, 20, 30))
    exseq(AESY, t, [(0, 'happy'), (TP('biggest'), 'laugh'), (TP('crowds'), 'grin')])
    cry = t >= TP('crowds') - 0.05
    crowd_react(t, cry, t > TP('plays'))
    kings_pose(t, 'cry' if cry else ('laugh' if t > TP('biggest') else 'happy'))
    tc = TP('crowds') - 0.2 - S0('s03')
    camseq(lt, [(0.0, LINE(V3(TH0, 1.0, 15, 8.5), V3(TH0, 0.0, 3.5, 3.2), V3(TH0, 0, 0, 0.5), V3(STAGE, 0, 1.3, 1.0), 0.0, 1.6, 74, 68)),   # fly low over the crowd
                (1.55, ORBIT(HD(AESY), 1.2, 180 + 40, -50, 0.3, 66, 0.15, 1.55)),                                                     # the playwright on stage
                (2.9, ORBIT(HD(KINGS[1], -0.15), 1.5, -35, 45, 0.35, 68, 0.12, 2.9)),  # kings on golden thrones
                (tc, ORBIT(CRW, 2.3, 40, -35, 0.6, 70, 0.12, tc))])                                                                # crying crowd

# ===================================================================== S04 TENT: grabs his hand, turns pale
def s04(lt, d):
    t = S0('s04') + lt; L_tent()
    g = smooth((t - TP('grabbed')) / 0.25)
    FT.pose(FTP, FTY, t, sit=1.0, lean=12 * g, armL=(55 + 30 * g, 10, 40 - 30 * g), armR=(55 + 30 * g, 10, 40 - 30 * g))
    AESY.pose(AYP, AYY - 4, t, sit=1.0, lean=8 * g, armL=(20, 15, 50), armR=(20 + 55 * g, 5, 50 - 40 * g))
    pale = smooth((t - TP('turned pale')) / 0.5)
    set_skin(FT.headm, mix_hex(FT.skin, '#F2D8A0', 0.5 * pale))
    exseq(FT, t, [(0, 'mystic'), (TP('grabbed'), 'think'), (TP('turned pale'), 'shock'), (TP('he believed') - 0.1, 'scared')])
    exseq(AESY, t, [(0, 'think'), (TP('turned pale'), 'worried'), (TP('he believed'), 'scared')])
    hands = lambda: (FT.handw('R') + AESY.handw('R')) * 0.5
    camseq(lt, [(0.0, ORBIT(hands, 1.15, 90, -15, 0.95, 64, 0.08, rmin=0.8)),                                     # macro on the hands
                (1.1, ORBIT(HD(FT, -0.05), 1.35, FTY + 70, -30, 0.3, 62, 0.3, 1.1)),                     # punch in: she turns pale
                (2.35, ORBIT(HD(AESY, -0.03), 1.6, AYY - 10, -25, 0.7, 66, 0.2, 2.35))])                  # whip to him

# ===================================================================== S05 STREET NIGHT: moves out that night
def s05(lt, d):
    t = S0('s05') + lt; L_night()
    AH['door'].data.materials[0] = doorglow_m; AHL.data.energy = 160
    MOON.location = A0 + Vector((-60, 120, 55)); STARS.location = A0
    p = Vector((DOORX + 0.4, AH['c'].y, 0)) + Vector((1.2, 0.9, 0)) * (lt / d) * 1.8
    yw = yaw_to(p, p + Vector((1.2, 0.9, 0)))
    AESY.pose(p, yw, t, walk=1.6, armR=(150, 10, 20), armL=(-10, 10, 20))
    BUNDLE.location = AESY.headw() + Vector((-math.sin(math.radians(yw)) * 0.32, math.cos(math.radians(yw)) * 0.32, 0.12))
    exseq(AESY, t, [(0, 'angry'), (TP('same night'), 'squint')])
    camseq(lt, [(0.0, ORBIT(HD(AESY), 1.7, yw + 50, -45, 0.4, 72, 0.2))])

# ===================================================================== S06 FIELD NIGHT: slept in the fields (moon, stars, campfire)
def s06(lt, d):
    t = S0('s06') + lt; L_night(0.2); MOON.location = F0 + Vector((40, 140, 50)); STARS.location = F0; campfire(True, t)
    BEDROLL.location = F0 + Vector((-0.4, 0.85, 0.06)); BEDROLL.rotation_euler = (0, 0, 0)
    AESY.pose(F0 + Vector((-0.4, 0.2, 0.18)), 0, t, lie=1.0, bob=0.4, armL=(170, 20, 30), armR=(10, 20, 20))
    exseq(AESY, t, [(0, 'sleep')])
    ah = HD(AESY)
    camseq(lt, [(0.0, LINE(V3(F0, 2.5, -5.0, 3.2), V3(F0, 0.4, -1.6, 1.6), V3(F0, -2, 30, 12), V3(F0, -0.4, 0.4, 0.3), 0.0, 0.8, 72, 66)),   # tilt down from the moon
                (0.75, ORBIT(ah, 1.7, 20, 40, 0.8, 66, 0.25, 0.75))])

# ===================================================================== S07 STREET NIGHT: ate in the street (lanterns, stall)
def s07(lt, d):
    t = S0('s07') + lt; L_night()
    p = A0 + Vector((1.2, 2.0, 0)); yw = yaw_to(p, V3(p, -1.6, -1.6, 0))
    AESY.pose(p, yw, t, sit=1.0, armL=(80, 10, 100), armR=(60 + 20 * math.sin(t * 9), 10, 110))
    OLIVE_BOWL.location = AESY.handw('L') + Vector((0, -0.08, -0.06))
    exseq(AESY, t, [(0, 'content'), (TP('street') - 0.1, 'grin')])
    camseq(lt, [(0.0, ORBIT(HD(AESY), 1.5, yw - 40, 50, 0.7, 72, 0.25))])

# ===================================================================== S08 OLIVE TREE, GOLDEN HOUR: writes plays
SEAT = TREE0 + Vector((-0.2, -0.75, 0))
def s08(lt, d):
    t = S0('s08') + lt; L_gold(12, -40)
    yw = yaw_to(SEAT, V3(SEAT, 1.2, -2.0, 0))
    AESY.pose(SEAT, yw, t, sit=1.0, armL=(60, 10, 70), armR=(45, 10, 80 + 15 * math.sin(t * 14)), head=(14, 0, 0))
    SCROLL.location = AESY.handw('L') + Vector((0.12, -0.15, 0.05)); SCROLL.rotation_euler = (math.radians(-60), 0, math.radians(20))
    QUILL.location = AESY.handw('R') + Vector((0, -0.05, 0)); QUILL.rotation_euler = (math.radians(20), math.radians(-30), 0)
    exseq(AESY, t, [(0, 'think'), (TP('wrote his plays'), 'happy')])
    camseq(lt, [(0.0, LINE(V3(SEAT, 2.4, -3.0, 2.2), V3(SEAT, 1.0, -1.4, 1.3), V3(TREE0, 0, 0, 2.6), HD(AESY, -0.1), 0.0, 0.8, 72, 66)),
                (0.8, ORBIT(HD(AESY, -0.08), 0.85, yw + 30, -40, 0.25, 62, 0.2, 0.8))])

# ===================================================================== S09 NIGHT STORM: rain then snow
def s09(lt, d):
    t = S0('s09') + lt; ts = TP('when it snowed') - 0.12; snow = t >= ts
    L_storm(t, (S0('s09') + 0.35, S0('s09') + 1.4, ts + 0.05))
    MOON.location = PARK
    yw = 8
    AESY.pose(SEAT + Vector((0.3, -0.5, 0)), yw, t, sit=1.0, armL=(80, 30, 120) if snow else (10, 15, 20), armR=(80, 30, 120) if snow else (10, 15, 20),
              head=(-8, 4 * math.sin(t * 30) if snow else 0, 0), side=(2.5 * math.sin(t * 40) if snow else 0))
    precip('snow' if snow else 'rain', t, SEAT + Vector((0.3, -1.0, 0)), 1.0, (6, 5), 5.0)
    if snow:
        SNOWCAP.location = AESY.headw() + Vector((0, 0, AESY.R * 0.92)); SNOWCAP.scale = (AESY.R * 0.75, AESY.R * 0.75, AESY.R * 0.32 * smooth((t - TP('wetter')) / 0.5) + 0.01)
        set_skin(AESY.headm, mix_hex(AESY.skin, '#BFD8F0', 0.5))
    exseq(AESY, t, [(0, 'sad'), (TP('got wet'), 'teary'), (ts, 'shiver'), (TP('wetter'), 'cry')])
    ah = HD(AESY); l1 = ts - S0('s09')
    camseq(lt, [(0.0, ORBIT(ah, 1.8, yw - 50, 40, 0.8, 72, 0.25)), (1.4, ORBIT(ah, 0.9, yw + 20, -30, 0.15, 62, 0.2, 1.4)),
                (l1, ORBIT(ah, 1.2, yw - 35, 35, 0.35, 68, 0.25, l1)), (l1 + 1.2, ORBIT(ah, 0.7, yw + 10, -25, 0.1, 58, 0.2, l1 + 1.2))])

# ===================================================================== S10 STREET NIGHT, TAVERN: friends laugh, birds land on his head
SEATS = A0 + Vector((-0.4, 4.4, 0))
def s10(lt, d):
    t = S0('s10') + lt; L_night()
    p0 = A0 + Vector((1.0, 3.4, 0)); p1 = A0 + Vector((1.6, 4.5, 0))
    FR1.pose(p0, yaw_to(p0, SEATS), t, armR=(95, 10, 10), armL=(30, 40, 110), lean=-10 + 8 * math.sin(t * 12), side=6 * math.sin(t * 10))
    FR2.pose(p1, yaw_to(p1, SEATS), t, armL=(60, 40, 120), armR=(40, 50, 130), lean=-14 + 10 * math.sin(t * 11 + 1), squash=0.04 * math.sin(t * 22))
    exseq(FR1, t, [(0, 'laugh')]); exseq(FR2, t, [(0, 'laugh'), (TP('birds') + 0.4, 'grin')])
    ay = yaw_to(SEATS, A0 + Vector((0.6, 2.4, 0)))
    AESY.pose(SEATS, ay, t, sit=1.0, armL=(40, 10, 60), armR=(40, 10, 60))
    exseq(AESY, t, [(0, 'sad'), (TP('birds'), 'worried'), (TP('bald head') - 0.1, 'calm')])
    hc = AESY.headw()
    for k, B_ in enumerate(PIGEONS):
        tl = TP('landing') + 0.25 * k - 0.2; u = smooth((t - tl) / 0.7)
        top = hc + Vector((-0.12 + 0.12 * k, 0.03 * k, AESY.R * 1.0 + 0.04)); start = top + Vector((2.5 - k, -2.0, 2.2))
        B_.pose(start.lerp(top, u) if t > tl else start, 160 + 30 * k, t + k, flap=4.0, amp=(45 if u < 1 else 0), expr='calm' if u >= 1 else 'happy')
    mid = lambda: (FR1.headw() + FR2.headw()) * 0.5
    tb = TP('birds') - S0('s10') - 0.25
    camseq(lt, [(0.0, ORBIT(mid, 1.6, yaw_to(p0, SEATS) - 20, 45, 0.35, 70, 0.2)), (1.3, ORBIT(HD(AESY), 1.0, ay + 30, -35, 0.3, 66, 0.15, 1.3)),
                (tb, ORBIT(HD(AESY, 0.12), 1.2, ay - 20, 40, 0.5, 66, 0.25, tb))])

# ===================================================================== S11 EARTHQUAKE AT NIGHT: houses fall, fires; he is outside eating olives
def s11(lt, d):
    t = S0('s11') + lt; L_night(0.25)
    tq = TP('earthquake'); q = smooth((t - tq) / 0.3) if t > tq else 0.0
    for i, H_ in enumerate(HOUSES):
        if i in (1, 4, 6, 10, 12, 15):
            u = smooth((t - tq - 0.3 - 0.25 * (i % 4)) / 1.1)
            H_['roof'].location = H_['c'] + Vector((0, 0, H_['h'] - 4.0 * u * u)); H_['roof'].rotation_euler = (math.radians(25 * u * H_['side']), math.radians(18 * u), 0)
            H_['body'].rotation_euler = (math.radians(10 * u * H_['side']), 0, 0); H_['body'].location = H_['c'] + Vector((0, 0, H_['h'] / 2 - 1.2 * u))
    quake_fx(True, t, tq)
    for k, C in enumerate((FR1, FR2)):
        p = A0 + Vector((-1.5 + 3 * k, 6 - 7.5 * max(0, (t - tq - 0.6)) / 3.0, 0))
        C.pose(p, 0, t + k, walk=3.2, armL=(150, 30, 10), armR=(150, 30, 10), lean=12)
        if p.y < A0.y - 2.5: C.root.location = PARK
        exseq(C, t, [(0, 'scream')])
    seat = A0 + Vector((-2.2, -6.0, 0))
    AESY.pose(seat, 45, t, sit=1.0, armL=(70, 10, 95), armR=(25 + 18 * max(0, math.sin(t * 7)), 15, 128))
    OLIVE_BOWL.location = AESY.handw('L') + Vector((0, -0.08, -0.06))
    exseq(AESY, t, [(0, 'content'), (TP('olives') - 0.2, 'happy'), (TP('olives') + 0.35, 'content')])
    ts = TP('except') - S0('s11') - 0.2; l0 = tq - S0('s11')
    camseq(lt, [(0.0, LINE(V3(A0, -1.5, -3.5, 2.4), V3(A0, 1.2, -1.0, 1.8), V3(A0, -1, 8, 2.6), V3(A0, 1, 8, 2.4), 0.0, l0, 76, 74)),
                (l0 + 0.5, LINE(V3(A0, 0.8, -1.0, 2.6), V3(A0, -0.6, 3.0, 3.4), V3(A0, -5, 6, 1.5), V3(A0, 5, 10, 2.5), l0 + 0.5, l0 + 2.2, 78, 74)),     # sweep over falling houses
                (l0 + 2.2, LINE(V3(A0, 3.0, 1.0, 1.4), V3(A0, 1.0, -2.0, 1.6), V3(A0, 1.5, 6, 1.0), V3(A0, -0.5, -4, 1.0), l0 + 2.2, ts, 74, 70)),     # runners screaming
                (ts, ORBIT(HD(AESY, -0.1), 1.2, 45 + 40, -40, 0.25, 66, 0.15, ts)), (ts + 1.6, ORBIT(HD(AESY, -0.1), 0.7, 45 - 10, 30, 0.1, 60, 0.2, ts + 1.6))])
    if t > tq: shake((0.06 if lt < ts else 0.015) * q, t)

# ===================================================================== S12 TALLY WALL BY THE FIRE: "for years no roof could touch him" -> ages
SEATW = F0 + Vector((-0.15, 0.45, 0))
def s12(lt, d):
    t = S0('s12') + lt; L_night(0.2); MOON.location = F0 + Vector((40, 140, 50)); STARS.location = F0; campfire(True, t)
    sw = TP('touch him') - 0.05
    C = AESY if t < sw else AESO; yw = yaw_to(SEATW, CF0)
    C.pose(SEATW, yw, t, sit=1.0, armL=(40, 10, 60), armR=(40, 10, 60), head=(6, 0, 0))
    exseq(C, t, [(0, 'smug'), (sw, 'calm')])
    camseq(lt, [(0.0, LINE(V3(F0, -5.2, 1.5, 1.6), V3(F0, -1.2, 1.3, 1.5), V3(F0, -4.0, 2.7, 1.4), V3(F0, -0.3, 2.7, 1.3), 0.0, 1.0, 70, 66)),   # fly along the tally wall
                (1.0, ORBIT(HD(C), 1.0, yw + 40, -70, 0.25, 64, 0.15, 1.0))])

# ===================================================================== S13 SICILY HILL, GOLDEN HOUR
SEATH = Vector((H0.x + 0.9, H0.y + 0.3, ROCKS[0].location.z + 0.28))
def s13(lt, d):
    t = S0('s13') + lt; L_gold()
    AESO.pose(SEATH, -28, t, sit=1.0, armL=(50, 10, 70), armR=(50, 10, 70), head=(-4, 0, 0))
    OLIVE_BOWL.location = SEATH + Vector((0.35, -0.3, 0.15))
    exseq(AESO, t, [(0, 'calm'), (TP('quiet hill'), 'content'), (TP('far from'), 'calm'), (TP('world'), 'smug')])
    c = SEATH + Vector((0, 0, 0.75)); ah = HD(AESO)
    tf = TP('far from') - S0('s13')
    camseq(lt, [(0.0, LINE(V3(c, -7, -16, 3.5), V3(c, -1.4, -2.6, 1.4), V3(c, 0, 0, -0.4), V3(c, 0, 0, -0.1), 0.0, 1.8, 74, 66)),     # round 8: descend onto the hill (ground and dressing fill the frame, not the sky)
                (1.8, ORBIT(ah, 1.3, -28 - 40, 35, 0.9, 64, 0.2, 1.8)), (3.0, ORBIT(ah, 0.75, -28 + 20, -30, 0.5, 58, 0.15, 3.0)),
                (tf + 0.3, LINE(V3(c, 2.0, -3.5, 1.8), V3(c, 5.0, -10.0, 5.5), c, V3(c, 0, 6, -3.0), tf + 0.3, d, 70, 76))])      # pull back looking down: far from every house

# ===================================================================== S14 SUNSET SKY: eagle with turtle
SKY0 = H0 + Vector((0, 0, 13))
def s14(lt, d):
    t = S0('s14') + lt; L_gold(28, -20, 4.8)
    p = SKY0 + Vector((-6 + 4.0 * lt, 2.0, 0.4 * math.sin(t * 2)))
    EAGLE.pose(p, 90, t, flap=2.2, amp=38, expr='angry' if t < TP('holding') else 'smug')
    TURT.pose(p + Vector((0, 0, -0.55)), (0, 0, 90), t, wiggle=1.0, expr='worried' if t < TP('turtle') else 'scared')
    ep = lambda: EAGLE.root.location + Vector((0, 0, -0.2)); tp = lambda: TURT.root.location.copy()
    camseq(lt, [(0.0, ORBIT(ep, 5.0, 40, -40, 1.6, 72, 0.15)), (1.25, ORBIT(tp, 3.0, -100, -45, 0.9, 64, 0.1, 1.25))])

# ===================================================================== S15 can't bite the shell -> drop on a rock (golden)
DROCK = ROCKS[4]
def s15(lt, d):
    t = S0('s15') + lt; L_gold()
    _LOL.hide_render = True; _LOLT.hide_render = True
    rk = DROCK.location + Vector((0, 0, 0.72))
    tdrop = TP('drop the turtle') - 0.1; tcrack = TP('cracks')
    if t < TP('so they'):
        EAGLE.pose(rk + Vector((0.45, 0.25, 0.3)), -35, t, glide=True, pitch=-25 + 18 * max(0, math.sin(t * 12)), expr='angry')
        TURT.pose(rk + Vector((0.05, -0.35, 0.02)), (0, 0, -30), t, tuck=0.8, expr='smug')
    else:
        u = (t - tdrop)
        ep = rk + Vector((0, 0, min(9.0, 2 + 6 * max(0, (t - TP('so they')) / 1.2))))
        EAGLE.pose(ep, -60, t, flap=2.6, amp=40, expr='angry')
        if t < tdrop: TURT.pose(ep + Vector((0, 0, -0.55)), (0, 0, 0), t, wiggle=1.0, expr='scared')
        else:
            z = max(0.0, ep.z - 0.55 - rk.z - 0.5 * 9.8 * u * u * 1.6)
            TURT.pose(rk + Vector((0, 0, z)), (u * 500, 0, 0) if z > 0 else (0, 0, -30), t, tuck=1.0 if z > 0 else 0.4, expr='scream' if z > 0 else 'dizzy')
            if z <= 0 and t >= tcrack - 0.05:
                k = t - tcrack + 0.05
                for i, o in enumerate(SHARDS):
                    a = i * 0.785; o.location = rk + Vector((math.cos(a) * 1.4 * k, math.sin(a) * 1.4 * k, 0.15 + 2.2 * k - 4.9 * k * k))
                for i, s_ in enumerate(STARHIT):
                    a = t * 5 + i * 1.256; s_.location = TURT.root.location + Vector((0.35 * math.cos(a), 0.35 * math.sin(a), 0.4)); s_.rotation_euler = (0, 0, a)
    tz = TP('so they') - S0('s15'); tdz = tdrop - S0('s15'); tcz = tcrack - S0('s15')
    tt = lambda: TURT.root.location + Vector((0, 0, 0.1))
    camseq(lt, [(0.0, ORBIT(rk + Vector((0.2, -0.1, 0.3)), 1.9, 150, 40, 0.6, 66, 0.12)),
                (1.3, ORBIT(tt, 1.6, -60, -45, 0.35, 62, 0.12, 1.3, rmin=0.85)),
                (tz, LINE(V3(rk, -1.4, -2.0, 0.3), V3(rk, -1.8, -3.2, 0.8), V3(rk, 0, 0, 1.6), V3(rk, 0, 0, 3.0), tz, tdz + 0.1, 72, 74)),
                (tdz + 0.1, LINE(V3(rk, -1.8, -3.2, 0.8), V3(rk, -1.1, -1.8, 0.4), tt, rk, tdz + 0.1, tcz, 74, 66)),
                (tcz, ORBIT(rk, 1.6, -40, 45, 0.45, 60, 0.15, tcz, rmin=0.85))], whip=0.2)
    if 0 <= t - tcrack < 0.4: shake(0.04 * (1 - (t - tcrack) / 0.4), t, 20)

# ===================================================================== S16 PARKING LOT (only full-day scene): seagull + clam, colourful bar
def s16(lt, d):
    t = S0('s16') + lt; L_day()
    for i, c in enumerate(PKIDS):     # round 4: kids watching (faces in the animal shot)
        c['root'].location = c['home']
        for k, sh in enumerate(c['arms']): sh.rotation_euler = (math.radians(-20 - 60 * max(0, math.sin(t * 4 + i))), math.radians((-1 if k == 0 else 1) * 20), 0)
    g0 = P0 + Vector((0, -1.0, 0))
    drops = [TP('parking lot') - 0.35, TP('again and') - 0.1, TP('again', 2) - 0.05, TP('until it opens') - 0.05]
    h = 1.9; CLAM.scale = (1.9, 1.9, 1.9)
    gz = h + 0.4 * math.sin(t * 3)
    GULL.pose(g0 + Vector((0.3 * math.sin(t * 2), 0, gz)), 35 + 15 * math.sin(t), t, flap=3.2, amp=42, expr='happy' if t < drops[-1] + 0.4 else 'grin')
    cz = h - 0.35; opened = 0.0
    for i, td in enumerate(drops):
        if t >= td:
            u = t - td; fall = h - 0.35 - 0.5 * 9.8 * u * u
            cz = max(0.08, fall)
            if fall < 0.08:
                b = max(0, u - math.sqrt(2 * (h - 0.4) / 9.8)); cz = 0.08 + max(0, 0.5 * b * 8 - 4.9 * b * b * 4)
            if i == 3 and cz <= 0.09: opened = smooth((t - td - 0.75) / 0.3)
    CLAM.location = g0 + Vector((0, 0, cz)); CLAM_TOP.location = (0, 0.0, 0.035); CLAM_TOP.rotation_euler = (math.radians(-70 * opened), 0, 0)
    gl = lambda: GULL.root.location.copy(); cl = lambda: CLAM.location + Vector((0, 0, 0.1))
    camseq(lt, [(0.0, ORBIT(gl, 2.2, 20, -40, -0.3, 70, 0.15)), (1.3, ORBIT(cl, 1.5, -20, 40, -0.05, 70, 0.15, 1.3, rmin=0.8)),
                (2.6, ORBIT(gl, 1.6, 40, -35, -0.3, 66, 0.15, 2.6)), (3.9, ORBIT(cl, 1.3, 10, 35, -0.05, 64, 0.2, 3.9, rmin=0.8))])

# ===================================================================== S17 EAGLE POV: shiny bald head looks like a rock (golden)
def s17(lt, d):
    t = S0('s17') + lt; L_gold()
    AESO.pose(SEATH, 40, t, sit=1.0, armL=(50, 10, 70), armR=(50, 10, 70), head=(-12, 0, 0))
    exseq(AESO, t, [(0, 'calm'), (TP('looks exactly'), 'worried')])
    hp = AESO.headw(); ep = hp + Vector((0.5, 1.0, 9.0 - 1.5 * lt / d))
    EAGLE.pose(ep, 50, t, pitch=-25, glide=True, expr='squint' if t > TP('looks exactly') else 'think')
    TURT.pose(ep + Vector((0, 0, -0.55)), (0, 0, 50), t, wiggle=0.5, expr='worried')
    tl = TP('shiny') - S0('s17')
    camseq(lt, [(0.0, ORBIT(EAGLE.root.location.copy(), 2.0, 140, 40, 0.5, 66, 0.1)),
                (tl - 0.2, LINE(V3(ep, 1.4, -1.2, 0.3), V3(hp, 0.15, -0.3, 3.0), hp, hp, tl - 0.2, tl + 0.5, 60, 36)),     # dive down past the talons
                (tl + 0.5, LINE(V3(hp, 0.15, -0.3, 3.0), V3(hp, 0.1, -0.2, 1.4), hp, hp, tl + 0.5, d, 36, 40))], roll=8 * math.sin(lt * 1.5))

# ===================================================================== S18 lets go -> falls -> hits the head (golden)
def s18(lt, d):
    t = S0('s18') + lt; L_gold()
    AESO.pose(SEATH, 40, t, sit=1.0, armL=(50, 10, 70), armR=(50, 10, 70), head=(-12, 0, 0))
    hp = AESO.headw(); top = hp + Vector((0, 0, AESO.R * 1.0 + 0.2))
    ep = hp + Vector((0.5, 1.0, 7.5))
    tgo = TP('lets go'); thit = TE('right on the head') - 0.25
    EAGLE.pose(ep + Vector((0, 0, 1.2 * max(0, t - tgo))), 38, t, pitch=-15, flap=2.4, amp=40 if t > tgo else 10, expr='smug' if t > tgo else 'angry')
    if t < tgo: tp = ep + Vector((0, 0, -0.55))
    else:
        u = (t - tgo) / (thit - tgo); tp = (ep + Vector((0, 0, -0.55))).lerp(top, u * u) if u < 1 else top
    TURT.pose(tp, (min(1, (t - tgo) / (thit - tgo)) * 900 if t > tgo else 0, 0, 0) if t < thit else (0, 0, 20), t, wiggle=1.0, tuck=0.0 if t < thit else 0.2,
              expr='scared' if t < tgo + 0.3 else 'scream' if t < thit else 'dizzy')
    exseq(AESO, t, [(0, 'calm'), (thit, 'dead')])
    if t >= thit:
        k = t - thit; AESO.pose(SEATH, 40, t, sit=1.0, lie=min(1.0, k * 2.5) * 0.6, armL=(150, 40, 10), armR=(150, 40, 10))
        TURT.root.location = AESO.headw() + Vector((0, 0, AESO.R + 0.18))
        for i, s_ in enumerate(STARHIT):
            a = t * 6 + i * 1.256; s_.location = AESO.headw() + Vector((0.4 * math.cos(a), 0.4 * math.sin(a), AESO.R + 0.25)); s_.rotation_euler = (0, 0, a)
    tt = TP('the turtle falls') - S0('s18'); th = thit - S0('s18')
    tf = lambda: TURT.root.location.copy()
    if lt < tt:
        camseq(lt, [(0.0, ORBIT(ep + Vector((0, 0, -0.4)), 1.5, 160, 45, 0.5, 60, 0.15))])
    elif lt < th:
        p = tp + Vector((0.9, -1.1, 0.6)); look(p, tp + Vector((0, 0, -0.4)), 68, 15 * math.sin(t * 4))
    else:
        c = hp + Vector((0, 0, 0.1))
        camseq(lt, [(th, ORBIT(c, 1.6, 120, -50, 0.5, 66, 0.25, th))]); shake(0.05 * max(0, 1 - (t - thit) * 3), t, 20)

# ===================================================================== S19 THEATRE AT NIGHT: the greatest writer killed instantly (mourning)
def s19(lt, d):
    t = S0('s19') + lt; L_night()
    crowd_react(t, True, False); kings_pose(t, ['cry', 'teary', 'cry'])
    camseq(lt, [(0.0, LINE(V3(TH0, 0.0, -4.5, 6.5), V3(TH0, 0.0, 4.0, 4.0), V3(TH0, 0, 10, 2.0), V3(TH0, -2.5, 10, 2.6), 0.0, 1.3, 74, 70)),
                (1.0, ORBIT(CRW, 2.0, 30, -40, 0.5, 68, 0.15, 1.0)),
                (1.7, ORBIT(HD(KINGS[1], -0.05), 1.4, 35, -45, 0.35, 66, 0.15, 1.7))])

# ===================================================================== S20 TENT: the fortune teller was right
def s20(lt, d):
    t = S0('s20') + lt; L_tent()
    FT.pose(FTP, FTY, t, sit=1.0, armL=(55, 18, 40), armR=(55, 18, 40), head=(6 * math.sin(t * 8) if t > TP('was right') else 0, 0, 0))
    exseq(FT, t, [(0, 'smug'), (TP('house did'), 'mystic'), (TP('fall on his head', 2), 'grin')])
    _orb_b.inputs['Emission Color'].default_value = lin('#3CFF6A'); _orb_b.inputs['Emission Strength'].default_value = 0.7
    fh = HD(FT, -0.05)
    camseq(lt, [(0.0, ORBIT(fh, 1.8, FTY + 75, -20, 0.45, 68, 0.2)), (1.4, ORBIT(fh, 1.15, FTY + 85, -20, 0.4, 62, 0.2, 1.4))])   # round 5: always her face, never the back of the hood

# ===================================================================== S21 TENT: it was just the turtle's house (turtle on the table by the orb)
def s21(lt, d):
    t = S0('s21') + lt; L_tent()
    FT.pose(FTP, FTY, t, sit=1.0, armL=(55, 18, 40), armR=(55, 18, 40)); exseq(FT, t, [(0, 'grin')])
    p = Vector((0.33, 0.2, 0.84))
    TURT.pose(p, (0, 0, 15), t, wiggle=0.0, expr='smug' if t < TP("turtle's") else 'grin')
    TURT.headr.location = (0, -0.4 - 0.05 * math.sin(t * 6), 0.06)
    c = p + Vector((0, 0, 0.12))
    fh = HD(FT, -0.05)
    camseq(lt, [(0.0, LINE(Vector((1.55, -1.15, 1.5)), Vector((1.05, -0.7, 1.25)), lambda: c.lerp(fh(), 0.35), lambda: c.lerp(fh(), 0.2), 0.0, d, 60, 56))])   # round 4: turtle + grinning fortune teller, orb out of the line of sight

PLAN = [('s01', s01, 0.0), ('s02', s02, 4.60), ('s03', s03, TP('you see') - 0.1), ('s04', s04, TP('so when') - 0.15), ('s05', s05, TP('he moved') - 0.12),
        ('s06', s06, TP('he slept') - 0.12), ('s07', s07, TP('he ate') - 0.14), ('s08', s08, TP('he wrote') - 0.1), ('s09', s09, TP('when it rained') - 0.12),
        ('s10', s10, TP('his friends') - 0.08), ('s11', s11, TP('one day') - 0.12), ('s12', s12, TP('for years') - 0.12), ('s13', s13, TP('then as') - 0.1),
        ('s14', s14, TP('and high') - 0.1), ('s15', s15, TP('you see', 2) - 0.1), ('s16', s16, TP("it's like") - 0.15), ('s17', s17, TP('and from') - 0.15),
        ('s18', s18, TP('the bird') - 0.12), ('s19', s19, TP('the greatest') - 0.15), ('s20', s20, TP('the fortune teller was') - 0.2), ('s21', s21, TP('it was just') - 0.15)]
for i, (n, fn, t0) in enumerate(PLAN):
    t1 = PLAN[i + 1][2] if i + 1 < len(PLAN) else END
    _SH[n] = t0; shot(n, t0, t1, fn)
