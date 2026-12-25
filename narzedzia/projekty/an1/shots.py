# ===================================================================== AN1 shots — Matthew 4:1-11 (NIV wording in the voice-over); times from lines.json / words.json
LN = json.load(open(D + 'lines.json'))['lines']; END = json.load(open(D + 'lines.json'))['end']
def LT(i, k=0): return LN[i]['t0'] if k == 0 else LN[i]['t1']
def WT(i, k): return [w for w in WORDS if w[4] == i][k][1]
JPOS = V(0, 0.25, 0.12)          # Jesus seated on his rock (desert)
def reset(t, s):
    cast_off(); motes_off(); smoke_off(); sparks_off()
    RAY.hide_render = True; RAYS2.location = (0, -500, 0); DOVE.location = (0, -500, 0); STARS.hide_render = True
    HSTONE.location = (0, 0, -500); HBREAD.location = (0, 0, -500)
    SAT.hips.rotation_euler = (0, 0, 0)
    CAM.data.dof.use_dof = False
PRE.append(reset)
def jes_sit(t, expr='weak', head=(8, 0, 0), armL=(25, 12, 70), armR=(10, 10, 40), wind=1.0, yaw=0, p=None):
    JES.pose(p or JPOS, yaw, t, sit=1.0, lean=12, head=head, armL=armL, armR=armR, wind=wind); JES.set_expr(expr)
def fwd_of(c): a = c.root.rotation_euler.z; return V(math.sin(a), -math.cos(a), 0), V(math.cos(a), math.sin(a), 0)
def cu(c, dist, side=0.0, up=0.0, fov=36, dz=-0.06, roll=0, extra=V(0, 0, 0)):
    """camera in front of character c's face; side>0 = character's left as seen... (camera-right)"""
    f, sd = fwd_of(c); h = c.headw(); look(h + f * dist + sd * side + V(0, 0, up) + extra, h + V(0, 0, dz), fov, roll=roll)
def des(sk='dusk'): show_set('DES'); set_sky(sk); STARS.hide_render = True; RAY.hide_render = True

# ---------------------------------------------------------------- hook: "He hadn't eaten in forty days. That's when the devil showed up."
def s_eyes(t, d):
    des(); jes_sit(t, 'weak' if int(t * 1.3) % 4 else 'closed', head=(4, -4, 0))
    motes(t, JPOS + V(0, -1.5, 0.4)); h = JES.headw()
    look(h + V(0.08, -0.95 + 0.15 * t / d, 0.02), h + V(0, 0, -0.02), 26 - 3 * t / d, roll=-3)
shot('eyes', 0.0, 1.75, s_eyes, cut=True)
def s_lonely(t, d):
    des(); jes_sit(t, 'weak', head=(14, 0, 0)); motes(t, JPOS + V(0, -6, 0))
    look(V(-1.2 + 0.4 * t / d, -14.5 + 0.6 * t / d, 1.1), JPOS + V(0, 8, 4.2), 52)
shot('lonely', 1.75, WT(0, 8) - 0.1, s_lonely)
SROCK = V(3.2, 2.6, 0)
rock('srock', 1.2, SROCK + V(0, 0, 0.2), ROCKM, random.Random(3), 0.75, DES, ink=0.03)
def s_devil(t, d):
    des('dusk2'); jes_sit(t, 'weak', head=(10, 0, 30))
    p = SROCK + V(0, 0, 1.15); SAT.pose(p, yaw_to(p, JPOS) - 15, t, head=(-6, 4, 10), armL=(4, 12, 8), armR=(4, 12, 8), wind=1.6); SAT.set_expr('menace')
    h = SAT.headw(); look(SROCK + V(-0.9, -3.6 + 0.5 * t / d, 0.4), h + V(0.1, 0, -0.45), 46 - 6 * t / d, roll=6)
shot('devil', WT(0, 8) - 0.1, LT(1) - 0.05, s_devil, cut=True, fx='speed')
# ---------------------------------------------------------------- Mt 4:1-2
def s_walk(t, d):
    des('gold'); x = -3 + 1.25 * t
    p = V(x, -6.0, fz_des(x, -6.0)); JES.pose(p, -90, t, walk=0.9, head=(-6, 0, 0), armL=(0, 8, 10), armR=(0, 8, 10)); JES.set_expr('calm')
    RAY.hide_render = False; RAY.location = V(x + 0.4, -6.0, 60.5)
    look(p + V(0.6, -6.2, 1.3), p + V(1.0, 0, 1.6), 46)
shot('walk', LT(1) - 0.05, WT(1, 9) - 0.1, s_walk, cut=True)
def s_days(t, d):
    show_set('DES'); k = t / d
    ph = (k * 2.0) % 1.0
    sk = 'night' if 0.35 < ph < 0.75 else ('dusk' if ph < 0.35 else 'dawn'); set_sky(sk); STARS.hide_render = sk != 'night'; RAY.hide_render = True
    jes_sit(t, 'closed', head=(16, 0, 0), armL=(30, 10, 90), armR=(30, 10, 90))
    SUNO.location = V(0, 560, 30 + 120 * math.sin(ph * math.pi * 2))
    a = math.radians(-20 + 40 * k); look(JPOS + V(math.sin(a) * 7, -math.cos(a) * 7, 2.0), JPOS + V(0, 0, 1.1), 50)
shot('days', WT(1, 9) - 0.1, WT(1, 16) - 0.1, s_days, title='40 DAYS AND 40 NIGHTS')
def s_hungry(t, d):
    des(); jes_sit(t, 'weak', head=(12, -6, 0), armL=(35, 10, 95), armR=(20, 14, 60)); motes(t, JPOS + V(0, -2, 0))
    h = JES.headw(); look(V(0.55, -2.6 + 0.35 * t / d, 0.32), h + V(0, 0, -0.55), 50)
    dof((h - CAM.location).length, 2.2)
shot('hungry', WT(1, 16) - 0.1, LT(2) - 0.05, s_hungry)
# ---------------------------------------------------------------- Mt 4:3-4 (the stones are never turned into bread)
SPOS = V(1.6, -0.8, 0)
def sat_stand(t, expr, armL=(4, 12, 8), armR=(4, 12, 8), head=(0, 0, 0), wind=1.2, yaw_off=0, p=None):
    p = p or SPOS; SAT.pose(p, yaw_to(p, JPOS) + yaw_off, t, head=head, armL=armL, armR=armR, wind=wind); SAT.set_expr(expr)
def s_satcu(t, d):
    T0 = LT(2) - 0.05; des('dusk2'); jes_sit(t, 'weak', head=(-6, 0, 0)); sat_stand(t, mouth('S', t + T0, 'smirk', 'smirk_t', 'smirk_t2'), head=(10, 8, 0), armR=(40, 10, 70))
    cu(SAT, 0.95, 0.35, -0.08, 36, roll=-12)
shot('satcu', LT(2) - 0.05, WT(2, 7) - 0.1, s_satcu, cut=True)
def s_stone(t, d):
    T0 = WT(2, 7) - 0.1; des('dusk2'); jes_sit(t, 'weak', head=(-10, 0, 0))
    sat_stand(t, mouth('S', t + T0, 'smirk', 'smirk_t', 'smirk_t2'), armR=(70, 6, 35), head=(15, 0, 0))
    hp = SAT.handw('R') + V(0, 0, 0.05); HSTONE.location = hp; HSTONE.rotation_euler = (0, 0, t * 0.4)
    f, sd = fwd_of(SAT); look(hp + f * 0.9 - sd * 0.5 + V(0, 0, 0.35), (hp + SAT.headw()) / 2 + V(0, 0, -0.1), 44); dof((hp - CAM.location).length, 2.5)
shot('stone', WT(2, 7) - 0.1, LT(3) - 0.25, s_stone)
def s_jesup(t, d):
    T0 = LT(3) - 0.25; des('dusk2')
    jes_sit(t, mouth('J', t + T0, 'calm', 'calm_t', 'stern_t') if t > 0.3 else 'weak', head=(-14, 0, 8), armL=(20, 10, 60), armR=(15, 10, 40))
    sat_stand(t, 'smirk', armR=(60, 6, 40)); HSTONE.location = SAT.handw('R') + V(0, 0, 0.05)
    h = JES.headw(); look(h + V(0.55, -0.95, 0.42), h + V(0, 0, -0.05), 38, roll=4)
shot('jesup', LT(3) - 0.25, WT(3, 7) - 0.1, s_jesup, cut=True)
def s_rise(t, d):
    T0 = WT(3, 7) - 0.1; des('dusk'); k = smooth(t / 1.8)
    JES.pose(JPOS + V(0, -0.2 * k, 0), 0, t, sit=1 - k, lean=12 * (1 - k), head=(-8, 0, 0), armL=(8, 14, 20), armR=(8, 14, 20), wind=1.6)
    JES.set_expr(mouth('J', t + T0, 'stern', 'stern_t', 'stern_t2'))
    sat_stand(t, 'smirk'); HSTONE.location = SAT.handw('R') + V(0, 0, 0.05)
    h = JES.headw(); look(JPOS + V(-0.4, -2.6, 0.25), h + V(0, 0, 0.1), 54, roll=-4)
    SUNO.location = V(0, 560, 30)
shot('rise', WT(3, 7) - 0.1, LT(3, 1), s_rise, fx='speed_soft')
def s_swirl(t, d):   # transition: "the devil took him" — wind, cape swirl
    des('dusk2'); JES.pose(JPOS + V(0, -0.2, 0), 0, t, head=(-4, 0, 20), wind=2.0); JES.set_expr('stern')
    k = t / d; sat_stand(t, 'grin', armL=(80, 60, 20), armR=(80, 60, 20), wind=3.0)
    cu(SAT, 1.9 - 1.0 * k, -0.4, -0.2, 40 - 10 * k, dz=-0.15)
shot('swirl', LT(3, 1), LT(4) - 0.05, s_swirl, cut=True, fx='speed')
# ---------------------------------------------------------------- Mt 4:5-7 holy city, highest point of the temple
def tem(): show_set('TEM'); set_sky('twilight')
PJ = V(PIN.x - 0.9, PIN.y - 0.9, PINZ)
PS = V(PIN.x + 0.9, PIN.y + 1.1, PINZ)
def pin_cast(t, jexpr='stern', sexpr='smirk', jhead=(0, 0, 0), shead=(0, 0, 0), sarmR=(4, 12, 8), wind=1.6, sp=None):
    JES.pose(PJ, yaw_to(PJ, PS) - 70, t, head=jhead, wind=wind); JES.set_expr(jexpr)
    p = sp or PS; SAT.pose(p, yaw_to(p, PJ), t, head=shead, armR=sarmR, wind=wind); SAT.set_expr(sexpr)
def s_city(t, d):
    tem(); pin_cast(t); k = t / d
    look(V(TX0 - 120 + 30 * k, -190, 70 - 6 * k), V(TX0 + 10, 25, 22), 50)
shot('city', LT(4) - 0.05, WT(4, 9) - 0.05, s_city, cut=True)
def s_up(t, d):
    tem(); pin_cast(t, 'stern', 'smirk'); k = smooth(t / d)
    look(V(PIN.x - 14, PIN.y - 24, 18 + 30 * k), V(PIN.x, PIN.y, 30 + 15 * k), 50)
shot('up', WT(4, 9) - 0.05, LT(5) - 0.05, s_up)
def s_down(t, d):
    T0 = LT(5) - 0.05; tem(); pin_cast(t, 'stern', mouth('S', t + T0, 'grin', 'smirk_t', 'smirk_t2')); k = t / d
    look(V(PIN.x + 4.6, PIN.y - 4.6, PINZ + 1.2), V(PIN.x + 7, PIN.y - 7, 0), 64 - 16 * k, roll=6 * k)
shot('down', LT(5) - 0.05, WT(5, 10) - 0.1, s_down, cut=True, fx='vertigo')
def s_whisper(t, d):
    T0 = WT(5, 10) - 0.1; tem(); sp = PJ + V(0.6, 0.55, 0)
    pin_cast(t, 'stern', mouth('S', t + T0, 'grin', 'smirk_t', 'smirk_t2'), jhead=(6, 0, -10), sp=sp)
    SAT.pose(sp, yaw_to(sp, PJ + V(-0.6, -2, 0)), t, head=(16, -10, 0), armR=(65, 25, 15), wind=1.6)
    h = SAT.headw(); hj = JES.headw()
    look(hj + V(0.2, -1.55, 0.1), (h + hj) / 2 + V(0, 0, -0.05), 40, roll=-6)
shot('whisper', WT(5, 10) - 0.1, WT(5, 21) - 0.1, s_whisper)
def s_satcu2(t, d):
    T0 = WT(5, 21) - 0.1; tem(); pin_cast(t, 'stern', mouth('S', t + T0, 'grin', 'smirk_t', 'smirk_t2'), shead=(8, 10, 0), sarmR=(60, 30, 30))
    cu(SAT, 0.95, -0.35, 0.02, 36, roll=10)
shot('satcu2', WT(5, 21) - 0.1, WT(5, 30) - 0.1, s_satcu2, cut=True)
def s_feet(t, d):
    tem(); pin_cast(t, 'stern', 'smirk'); k = t / d
    look(V(PIN.x + 6.5 - 0.8 * k, PIN.y - 9.5, PINZ + 2.4), V((PJ.x + PS.x) / 2, (PJ.y + PS.y) / 2, PINZ + 0.9), 32)
shot('feet', WT(5, 30) - 0.1, LT(6) - 0.2, s_feet)
def s_jprof(t, d):
    T0 = LT(6) - 0.2; tem(); pin_cast(t, mouth('J', t + T0, 'stern', 'stern_t', 'stern_t2'), 'smirk')
    hj = JES.headw(); a = JES.root.rotation_euler.z
    fwd = V(math.sin(a), -math.cos(a), 0); side = V(math.cos(a), math.sin(a), 0)
    look(hj + fwd * 0.75 + side * 0.7 + V(0, 0, -0.03), hj + V(0, 0, -0.03), 34)
    dof((hj - CAM.location).length, 1.8)
shot('jprof', LT(6) - 0.2, WT(6, 4) - 0.1, s_jprof, cut=True)
def s_two(t, d):
    T0 = WT(6, 4) - 0.1; tem(); k = smooth(t / 0.8)
    JES.pose(PJ, yaw_to(PJ, PS) - 70 * (1 - k), t, wind=1.6); JES.set_expr(mouth('J', t + T0, 'stern', 'stern_t', 'stern_t2'))
    SAT.pose(PS, yaw_to(PS, PJ), t, wind=1.6); SAT.set_expr('smirk' if t < 1.4 else 'shock')
    mid = (PJ + PS) / 2; look(mid + V(-3.3, -2.2, 1.9), mid + V(0, 0, 1.55), 40)
shot('two', WT(6, 4) - 0.1, LT(6, 1), s_two)
# ---------------------------------------------------------------- Mt 4:8-11 very high mountain, angels
def mtn(sk='gold'): show_set('MTN'); set_sky(sk)
MJ = TOP + V(-0.8, -0.4, -0.25); MS = TOP + V(0.9, 0.3, -0.25)
def m_cast(t, jexpr='stern', sexpr='smirk', sarmL=(4, 12, 8), sarmR=(4, 12, 8), shead=(0, 0, 0), jhead=(0, 0, 0), wind=1.8, sp=None, syaw=None):
    JES.pose(MJ, yaw_to(MJ, MS) - 40, t, head=jhead, wind=wind); JES.set_expr(jexpr)
    p = sp or MS; SAT.pose(p, syaw if syaw is not None else yaw_to(p, MJ), t, head=shead, armL=sarmL, armR=sarmR, wind=wind); SAT.set_expr(sexpr)
def s_fly(t, d):
    mtn(); m_cast(t); k = smooth(t / d)
    look(V(MX0 - 60 + 30 * k, -120 + 40 * k, 30 + 60 * k), TOP + V(0, 0, 10 * (1 - k)), 60, roll=-15 * (1 - k))
shot('fly', LT(6, 1), LT(7) - 0.05, s_fly, cut=True, fx='speed')
def s_peak(t, d):
    mtn(); m_cast(t); k = t / d
    look(TOP + V(-22 + 4 * k, -30, -6 + 2 * k), TOP + V(0, 0, 4), 46)
shot('peak', LT(7) - 0.05, WT(7, 10) - 0.05, s_peak)
def s_pano(t, d):
    mtn(); m_cast(t, 'stern', 'grin', sarmR=(85, 40, 10)); k = t / d
    sparks(TOP + V(0, 260, -60), (420, 120, 140), t, 1.6)
    hj = JES.headw(); look(hj + V(-0.3 - 0.1 * k, -1.5, 0.25), hj + V(-30 + 60 * k, 300, -40), 52)
shot('pano', WT(7, 10) - 0.05, LT(8) - 0.05, s_pano)
def s_offer(t, d):
    T0 = LT(8) - 0.05; mtn(); k = smooth(t / 0.6)
    m_cast(t, 'stern', mouth('S', t + T0, 'grin', 'smirk_t2', 'grin'), sarmL=(20 + 60 * k, 10 + 70 * k, 10), sarmR=(20 + 60 * k, 10 + 70 * k, 10), shead=(-10, 0, 0), syaw=yaw_to(MS, MS + V(0, -5, 0)) + 20)
    sparks(TOP + V(0, 260, -60), (420, 120, 140), t, 1.6)
    h = SAT.headw(); look(MS + V(0.6, -3.6, 0.4), h + V(0, 0, -0.5), 52, roll=5)
shot('offer', LT(8) - 0.05, WT(8, 6) - 0.1, s_offer, cut=True)
def s_hand(t, d):
    T0 = WT(8, 6) - 0.1; mtn()
    m_cast(t, 'stern', mouth('S', t + T0, 'menace', 'smirk_t', 'smirk_t2'), sarmR=(75, 8, 10), shead=(14, 0, 0))
    h = SAT.headw(); look(MJ + V(0.1, 0, 1.1), h + V(0, 0, -0.2), 50, roll=-8)
shot('hand', WT(8, 6) - 0.1, LT(9) - 0.08, s_hand)
def s_shout(t, d):
    T0 = LT(9) - 0.08; mtn()
    m_cast(t, mouth('J', t + T0, 'shout', 'shout', 'stern_t2'), 'shock', jhead=(-6, 0, 0), wind=3.5)
    hj = JES.headw(); a = JES.root.rotation_euler.z; fwd = V(math.sin(a), -math.cos(a), 0)
    look(hj + fwd * 0.75 + V(0, 0, -0.05) + shake(t, 0.015 * (1 - t / d)), hj + V(0, 0, -0.03), 34)
shot('shout', LT(9) - 0.08, WT(9, 4) - 0.1, s_shout, cut=True, fx='impact')
def s_satface(t, d):
    T0 = WT(9, 4) - 0.1; mtn(); m_cast(t, mouth('J', t + T0, 'stern', 'stern_t', 'stern_t2'), 'shock' if t < 0.6 else 'rage', shead=(-6, 0, 0), wind=3.0)
    cu(SAT, 0.95, 0.3, -0.05, 36, roll=-6, extra=shake(t, 0.01))
shot('satface', WT(9, 4) - 0.1, WT(9, 8) - 0.1, s_satface)
def s_calm(t, d):
    T0 = WT(9, 8) - 0.1; mtn(); m_cast(t, mouth('J', t + T0, 'stern', 'stern_t', 'calm_t'), 'rage', wind=2.0)
    cu(JES, 1.4, 0.4, -0.3, 40, dz=-0.14)
shot('calm', WT(9, 8) - 0.1, LT(9, 1) + 0.15, s_calm, cut=True)
def s_stand(t, d):
    mtn(); m_cast(t, 'stern', 'rage', wind=1.6)
    mid = (MJ + MS) / 2; look(mid + V(0.6, -5.2, 1.5), mid + V(0, 0, 1.2), 42)
shot('stand', LT(9, 1) + 0.15, LT(10) - 0.05, s_stand)
AWAY = V(0.55, 0.85, 0).normalized()
def s_leave(t, d):   # "Then the devil left him" — he turns and walks away down the slope
    mtn(); sp = MS + AWAY * (1.3 * t) + V(0, 0, -0.45 * t)
    JES.pose(MJ, yaw_to(MJ, sp), t, wind=1.4); JES.set_expr('calm')
    SAT.pose(sp, yaw_to(sp, sp + AWAY), t, walk=0.8, wind=1.6); SAT.set_expr('rage')
    look(MJ + V(-0.9, -2.2, 1.7), MJ + V(1.0, 0.8, 1.2), 46)
shot('leave', LT(10) - 0.05, WT(10, 5) - 0.05, s_leave, cut=True)
A1 = MJ + V(-1.3, -0.5, 0); A2 = MJ + V(0.9, -0.9, 0)
def s_angels(t, d):
    mtn('dawn'); k = smooth(t / d)
    JES.pose(MJ, -10, t, head=(-20, 0, 0), wind=1.0); JES.set_expr('calm')
    for A, p, ph in ((ANG1, A1, 0), (ANG2, A2, 1.3)):
        z = 5.0 * (1 - k) + 0.1 * math.sin(t * 2 + ph); A.pose(p + V(0, 0, z), yaw_to(p, MJ), t, head=(10, 0, 0), armL=(20, 30, 20), armR=(20, 30, 20), wind=0.6)
        A.set_expr('calm'); wings_flap(A, t + ph, 14, 10)
    look(MJ + V(0.5, -7.5, 1.6), MJ + V(0, 0, 2.2 + 1.5 * (1 - k)), 54)
shot('angels', WT(10, 5) - 0.05, WT(10, 9) + 0.25, s_angels, cut=True)
def s_serve(t, d):   # "and attended him"
    mtn('dawn'); k = t / d
    JES.pose(MJ, -10, t, sit=0.0, head=(-4, 0, 0), wind=1.0); JES.set_expr('smile' if t > 0.8 else 'calm')
    for A, p, ph in ((ANG1, MJ + V(-0.85, -0.45, 0), 0), (ANG2, MJ + V(0.8, -0.5, 0), 1.3)):
        A.pose(p, yaw_to(p, MJ), t, kneel=1.0, head=(14, 0, 0), armL=(55, 10, 30), armR=(55, 10, 30), wind=0.6); A.set_expr('smile'); wings_flap(A, t + ph, 6, 10)
    look(MJ + V(0.3, -3.2 - 9.0 * smooth(k), 1.2 + 2.6 * smooth(k)), MJ + V(0, 0, 0.9 + 0.8 * smooth(k)), 50)
shot('serve', WT(10, 9) + 0.25, END, s_serve)

if os.environ.get('CHART'):          # character design check
    SHOTS.clear()
    def ct(c, ang, dist, fov, up=0.0):
        def f(t, d):
            des('day'); cast_off(); c.pose(V(0, -20, fz_des(0, -20)), 0, t); c.set_expr(os.environ.get('EXPR', 'neutral'))
            if hasattr(c, 'wings'): wings_flap(c, t, 0, 10)
            h = c.headw() if up else c.root.location + V(0, 0, c.H * 0.55)
            a = math.radians(ang); look(h + V(math.sin(a) * dist, -math.cos(a) * dist, 0.1), h, fov)
        return f
    for c in (JES, SAT, ANG1):
        for ang, dist, fov, up in ((0, 4.2, 40, 0), (35, 4.2, 40, 0), (90, 4.2, 40, 0), (180, 4.2, 40, 0), (0, 1.0, 34, 1), (30, 1.0, 34, 1)):
            shot('%s_%d_%d' % (c.key, ang, up), 0, 1, ct(c, ang, dist, fov, up))
