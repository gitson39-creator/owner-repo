# ---------------------------------------------------------------- SHOTS (MY GRANDMA JOINED MY CLASS; cut on word onsets, plan.txt)
def W(k, n): return at(n, k - 1)
_look0 = look
_ROOMS = [(KX, 30, 22), (RX, 24, 18), (CX, 30, 24), (FX, 36, 26), (LX, 28, 22)]
def look(pos, tgt, fov, roll=0.0):
    """keep the camera inside the room (front walls are solid): slide it forward and widen the lens a little"""
    pos = Vector(pos)
    for x0, w, d in _ROOMS:
        if abs(pos.x - x0) < w / 2 and pos.y < -d / 2 + 0.9:
            dy = (-d / 2 + 0.9) - pos.y; fov = min(70, fov + 2.2 * dy); pos.y = -d / 2 + 0.9
    _look0(pos, tgt, fov, roll)
V = Vector
H_N = math.pi; H_S = 0.0; H_E = math.pi / 2; H_W = -math.pi / 2
def mix(a, b, k): return a + (b - a) * clamp(k)
def sitat(k, x, y, top, h=0.0, face=None, **kw): sit(k, (x, y, top - 1.3 * k['s']), h, face, **kw)
def stars(c, t, n=6, r=1.1):
    for k, o in enumerate(STARS[:n]):
        a = t * 6 + k * 2 * math.pi / n; o.location = V(c) + V((r * math.cos(a), r * math.sin(a), 0.15 * math.sin(a * 2)))
def sweat(k, t):
    h = headw(k); s = k['s']
    for j, o in enumerate(SWEAT):
        f = (t * 1.6 + j / 4) % 1.0; o.location = h + V(((0.7 if j % 2 else -0.7) * s, -0.3 * s, (0.5 - 1.2 * f) * s))
def tears(k, t):
    h = headw(k); s = k['s']
    for j, o in enumerate(TEARS):
        f = (t * 2.2 + j / 6) % 1.0; sx = 0.3 if j % 2 else -0.3; o.location = h + V(((sx + sx * 1.6 * f) * s, -0.6 * s, (0.0 + 0.6 * f - 2.2 * f * f) * s))
def sparks(c, t, t0=0.0, r=1.4):
    f = clamp((t - t0) / 0.45)
    if not 0 < f < 1: return
    for k, o in enumerate(SPARK):
        a = k * 2 * math.pi / len(SPARK); o.location = V(c) + V((r * f * math.cos(a), -0.2, r * f * math.sin(a))); s_ = 0.12 * (1 - f) + 0.02; o.scale = (s_,) * 3
def pop(t, t0, dur=0.25): return back(clamp((t - t0) / dur)) if t >= t0 else 0.0
def above(k, dz=1.5): return headw(k) + V((0, 0, dz * k['s']))
def W(k, n): return at(n, k - 1)
def shake(t, amp=6.0, rate=40.0): return amp * math.sin(t * rate)
def gm_reset(): DOOR.rotation_euler = (0, 0, 0)
def zzz(p, t, j=0):
    for k in range(2):
        o = ZZZ[(2 * j + k) % len(ZZZ)]; f = (t * 0.6 + k / 2 + j * 0.13) % 1.0; o.location = V(p) + V((0.6 + 0.8 * f, -0.2, 0.8 + 2.2 * f)); s_ = 0.4 + 0.6 * f; o.scale = (s_,) * 3
def confetti(c, t, r=8.0, top=10.0):
    for k, o in enumerate(CONF):
        f = (t * 0.7 + k * 0.137) % 1.0; o.location = V(c) + V((r * (((k * 0.37) % 1.0) - 0.5) * 2, r * (((k * 0.61) % 1.0) - 0.5), top * (1 - f))); o.rotation_euler = (t * 5 + k, t * 3, k)
def candy_rain(c, t, n=40, r=6.0, top=9.0):
    for k, o in enumerate(CANDY[:n]):
        f = (t * 0.9 + k * 0.113) % 1.0; o.location = V(c) + V((r * (((k * 0.37) % 1.0) - 0.5) * 2, r * (((k * 0.61) % 1.0) - 0.5), top * (1 - f))); o.rotation_euler = (t * 4 + k, k, t * 2)
def candy_throw(src, t, n=14, sp=6.0):
    for k, o in enumerate(CANDY[:n]):
        f = (t * 1.3 + k / n) % 1.0; a = -0.9 + 1.8 * ((k * 0.37) % 1.0)
        o.location = V(src) + V((sp * f * math.sin(a), -sp * f * math.cos(a) * 0.6, 3.0 * f - 4.0 * f * f + 0.5)); o.rotation_euler = (t * 6 + k, k, 0)
# ---- classroom places
CH_TOP = 2.05
def desk_seat(col, row): return (CX - 9 + col * 6, -6 + row * 5.0 - 2.2)
MAXD = desk_seat(1, 1); GMAD = desk_seat(2, 1)
KIDD = [desk_seat(0, 1), desk_seat(3, 1), desk_seat(1, 0), desk_seat(0, 2), desk_seat(3, 2)]
def max_desk(face='neutral', **kw): sitat(MAX, MAXD[0], MAXD[1], CH_TOP, kw.pop('h', H_N), face, armL=kw.pop('armL', -80), armR=kw.pop('armR', -80), **kw)
def gma_desk(face='smile', **kw): sitat(GMA, GMAD[0], GMAD[1], CH_TOP, kw.pop('h', H_N), face, armL=kw.pop('armL', -80), armR=kw.pop('armR', -80), **kw)
def class_kids(t, face='neutral', turn=0.0, mode='write', tgt=None):
    tgt = tgt or GMAD
    for j, (k, (x, y)) in enumerate(zip(KIDS, KIDD)):
        h = H_N
        if turn > 0: h = H_N + (((hto((x, y), tgt) - H_N + math.pi) % (2 * math.pi)) - math.pi) * turn
        if mode == 'write': aL, aR = -80, -80 + 10 * math.sin(t * 12 + j)
        elif mode == 'cheer': aL, aR = -165 + 15 * math.sin(t * 12 + j), -165 - 15 * math.sin(t * 12 + j)
        elif mode == 'sleep': aL, aR = -95, -95
        else: aL, aR = -80, -80
        f = face if isinstance(face, str) else face[j % len(face)]
        sitat(k, x, y, CH_TOP, h, f, armL=aL, armR=aR, lean=(28 if mode == 'sleep' else 0))
        if mode == 'sleep': zzz(headw(k), t, j)
def teacher(face='smile', p=None, h=H_S, **kw): stand(TEACH, p or V((CX + 1.5, 8.2, 0)), h, face, **kw)
def board(png): tex_swap(BOARD_M, png)
def walker_at(k, p, h): WALKER.location = V(p) + fvec(h) * 1.7 * k['s']; WALKER.rotation_euler = (0, 0, h); WALKER.scale = (k['s'],) * 3
def gma_walk(p0, p1, t, sp=2.4, face='smile'):
    p = walk(GMA, p0, p1, sp, t, face, armL=-62, armR=-62, lean=16); walker_at(GMA, p, hto(p0, p1)); return p
def backpack_on(k): attach(BACKP, k['hip'], local=(0, 1.0, 1.1))
def purse_in(k, side='R'): in_hand(PURSE, k, side, local=(0, -0.3, -2.1), rot=(0, 0, 0))
CCAM = V((CX + 1.0, 9.6, 7.2))
# ---- cafeteria places
CAF_TOP = 2.0
GMAC = (FX + 0.0, 0.0); MAXC = (FX - 3.4, 0.0)
def gma_caf(face='happy', **kw): sitat(GMA, GMAC[0], GMAC[1], CAF_TOP, H_S, face, armL=kw.pop('armL', -70), armR=kw.pop('armR', -70), **kw)
def max_caf(face='neutral', **kw): sitat(MAX, MAXC[0], MAXC[1], CAF_TOP, H_S, face, armL=kw.pop('armL', -70), armR=kw.pop('armR', -70), **kw)
CAFK = [(FX + 3.4, 0.0, H_S), (FX + 6.6, 0.0, H_S), (FX - 1.6, -6.0, H_N), (FX + 1.8, -6.0, H_N)]
def caf_kids(t, face='happy', mode='idle', skip_bully=True):
    ks = [k for k in KIDS if not (skip_bully and k is BULLY)]
    for j, (k, (x, y, h)) in enumerate(zip(ks, CAFK)):
        if mode == 'cheer': aL, aR = -165 + 15 * math.sin(t * 12 + j), -165 - 15 * math.sin(t * 12 + j)
        else: aL, aR = -70 + 8 * math.sin(t * 5 + j), -70
        sitat(k, x, y, CAF_TOP, h if mode != 'look' else h + (hto((x, y), GMAC) - h) * 0.0, face, armL=aL, armR=aR)
def tray_on(x=None): TRAY.location = V((MAXC[0] if x is None else x, -2.2, 3.5))
FCAM = V((FX - 0.5, -10.0, 6.0))
def rise(k, x, y, top, h, u, face, **kw):
    """sit (u=0) -> stand (u=1)"""
    z = (top - 1.3 * k['s'] - 0.2 * k['s']) * (1 - u)
    pose(k, V((x, y, z)), heading=h, legL=-90 * (1 - u), legR=-90 * (1 - u), armL=kw.pop('armL', -40), armR=kw.pop('armR', -40), lean=kw.pop('lean', 25 * u), **kw)
    k['hip'].location = (0, 0, 2.0); sf(k, face)
# ===================================================== 1-10 the new student
def s01(t, d):
    board('s_new.png'); class_kids(t); max_desk('worried', h=H_N + 0.5); gma_desk('happy'); backpack_on(GMA)
    ui_at('tag90', above(GMA, 1.6), pop(t, 0.3))
    look(V((CX + 2.4, 5.6, 6.0)) + V((0, -0.8 * t, 0)), V((CX + 2.4, -3.2, 4.6)), 52)
shot(1, s01, 'hook')
def s02(t, d):
    board('s_new.png'); gma_desk('smile', armL=-80, armR=-150 + 20 * math.sin(t * 9)); max_desk('worried', h=H_N + 0.5)
    ui_at('tag90', above(GMA, 1.5), 1.0 + 0.1 * pop(t, 0.0, 0.3))
    cam_on(GMA, 5.0, 42, yaw=0, dz=0.5, tdz=0.2, t=t, d=d, amt=0.15)
shot(2, s02, 'ninety')
def s03(t, d):
    p = gma_walk(V((SCX - 2.0, -6.0, 0)), V((SCX - 2.0, 6.0, 0)), t, 1.6); backpack_on(GMA)
    walk(MAX, V((SCX + 1.2, -6.4, 0)), V((SCX + 1.2, 6.0, 0)), 1.6, t, 'worried')
    look(V((SCX + 6.0, -18.0, 5.0)), V((SCX, 10.0, 7.0)), 56)
shot(3, s03, 'monday')
def s04(t, d):
    board('s_new.png'); class_kids(t); max_desk('neutral')
    teacher('happy', armL=-3, armR=-150 + 10 * math.sin(t * 6)); ui_at('dnew', above(TEACH, 1.8), pop(t, W(4, 4) - 0.1))
    cam_on(TEACH, 7.4, 44, yaw=12, dz=0.3, tdz=0.4)
shot(4, s04, 'teacher')
def s05(t, d):
    board('s_new.png'); u = smooth(t / 0.3); DOOR.rotation_euler = (0, 0, math.radians(95 * u))
    p = gma_walk(V((CX + 15.5, -6.0, 0)), V((CX + 8.0, -5.0, 0)), t, 2.4, 'happy'); backpack_on(GMA)
    look(V((CX + 4.0, 2.0, 5.4)), V((CX + 12.5, -6.0, 3.6)), 52)
shot(5, s05, 'walked')
def s06(t, d):
    DOOR.rotation_euler = (0, 0, math.radians(95)); p = gma_walk(V((CX + 12.0, -5.6, 0)), V((CX + 6.0, -4.6, 0)), t, 2.4, 'happy'); backpack_on(GMA)
    look(p + V((-6.5, 0.8, 4.6)), p + V((0, 0, 2.8)), 50)
shot(6, s06, 'walker')
def s07(t, d):
    p = gma_walk(V((CX + 10.0, -5.0, 0)), V((CX + 5.0, -4.2, 0)), t, 2.4, 'happy'); backpack_on(GMA); class_kids(t, 'shock', turn=1.0, mode='none', tgt=(p.x, p.y))
    look(p + V((4.4, 5.2, 4.4)), p + V((0, 0, 3.6)), 50)
shot(7, s07, 'backpack')
def s08(t, d):
    board('s_new.png'); class_kids(t); max_desk('worried', h=H_N + 0.6 * smooth(t / 0.4)); gma_desk('happy'); backpack_on(GMA)
    look(V((CX + 0.0, 9.0, 6.6)), V((CX + 0.0, -3.2, 4.0)), 52)
shot(8, s08, 'sat')
def s09(t, d):
    board('s_new.png'); max_desk('skeptic', h=H_N + 0.7); gma_desk('happy', h=H_N, armR=-120)
    ui_at('dsnacks', above(GMA, 1.8), pop(t, 0.1))
    cam_on(GMA, 6.2, 46, yaw=14, dz=0.8, tdz=0.7)
shot(9, s09, 'snacks')
def s10(t, d):
    class_kids(t, 'shock', turn=smooth(t / 0.3), mode='none'); max_desk('worried'); gma_desk('smile')
    look(V((CX + 7.0, 8.4, 7.6)), V((CX + 0.5, -3.0, 3.0)), 58)
shot(10, s10, 'stared')
# ===================================================== 11-15 every question
def s11(t, d):
    board('s_test.png'); class_kids(t); max_desk('shock', h=H_N + 0.5); u = smooth(t / 0.4)
    gma_desk('happy', armR=mix(-80, -175, u) + 6 * math.sin(t * 10)); teacher('shock')
    look(V((CX + 6.0, 6.2, 5.6)), above(GMA, -0.4), 50)
shot(11, s11, 'raised')
def quiz(t, png, n):
    board(png); gma_desk('smug', armR=-175); teacher('shock', p=V((CX - 4.0, 9.0, 0)))
    for j in range(n): ui_at(['correct', 'correct2', 'correct3'][j], V((CX - 4.5 + 4.5 * j, 10.6, 10.6)), pop(t, 0.0, 0.12) if j == n - 1 else 1.0)
    look(V((CX + 0.0, -1.0, 6.4)), V((CX + 0.0, 11.0, 7.6)), 56)
def s12(t, d): quiz(t, 's_math.png', 1)
shot(12, s12, 'math')
def s13(t, d): quiz(t, 's_test.png', 2)
shot(13, s13, 'science')
def s14(t, d): quiz(t, 's_hist.png', 3)
shot(14, s14, 'history')
def s15(t, d):
    board('s_hist.png'); gma_desk('smug', armR=-120, armL=-80); max_desk('shock', h=H_N + 0.6)
    ui_at('dthere', above(GMA, 1.8), pop(t, W(15, 3) - 0.1))
    cam_on(GMA, 5.8, 44, yaw=-14, dz=0.7, tdz=0.5)
shot(15, s15, 'there')
# ===================================================== 16-20 most popular, candy
def s16(t, d):
    gma_caf('happy'); max_caf('skeptic'); caf_kids(t, 'hearts')
    stand(KIDS[2], V((FX + 9.5, 3.2, 0)), hto((FX + 9.5, 3.2), GMAC), 'skeptic')
    ui_at('popular', above(GMA, 1.9), pop(t, 0.3))
    look(FCAM + V((0.6 * t, 0, 0)), V((FX + 0.5, 0.0, 3.6)), 54)
shot(16, s16, 'lunch')
def s17(t, d):
    gma_caf('happy'); max_caf('worried'); caf_kids(t, 'hearts')
    for j, k in enumerate([KIDS[0], KIDS[3]]):
        p = V((FX + 1.6 + 1.8 * j, 2.6, 0)); stand(k, p, hto(p, GMAC), 'hearts', armL=-60, armR=-60)
    look(V((FX + 0.2, -9.6, 7.2)), V((FX + 1.0, 0.6, 3.8)), 48)
shot(17, s17, 'everybody')
def s18(t, d):
    gma_caf('happy', armR=-130 + 30 * math.sin(t * 8)); max_caf('happy'); caf_kids(t, 'happy', 'cheer'); purse_in(GMA, 'L')
    candy_throw(handw(GMA, 'R'), t)
    look(V((FX + 0.2, -9.4, 7.2)), V((FX + 0.4, 0.0, 4.0)), 50)
shot(18, s18, 'candy')
def s19(t, d):
    gma_caf('grin', armR=-160, armL=-160); caf_kids(t, 'stars', 'cheer'); max_caf('happy', armL=-160, armR=-160)
    candy_rain(V((FX + 0.5, -1.0, 0)), t); ui_at('unlimited', above(GMA, 2.0), pop(t, 0.0))
    look(V((FX + 0.0, -9.2, 6.0)), V((FX + 0.6, 0.0, 5.0)), 54)
shot(19, s19, 'unlimited')
def s20(t, d):
    gma_caf('smug'); max_caf('shock'); caf_kids(t, 'shock')
    p = V((FX + 1.2, -2.6, 0)); stand(PRINC, p, hto(p, GMAC), 'happy', armL=-3, armR=-95)
    in_hand(PAPER, PRINC, 'R', local=(0, -0.9, -2.0), rot=(math.radians(-70), 0, 0)); ui_at('autograph', above(PRINC, 1.5), pop(t, W(20, 5) - 0.1))
    look(V((FX - 5.0, -7.0, 5.6)), V((FX + 0.8, -1.0, 4.6)), 46)
shot(20, s20, 'principal')
# ===================================================== 21-31 the bully
BUL0 = V((FX + 12.0, -2.0, 0)); BUL1 = V((FX - 3.4, -2.4, 0))
def s21(t, d):
    gma_caf('neutral'); caf_kids(t, 'worried'); took = t > W(21, 6) - 0.1
    max_caf('shock' if took else 'worried', armL=-70, armR=-70)
    p = walk(BULLY, BUL0, BUL1 + V((1.6, -0.6, 0)), 9.0, t, 'evil')
    if took:
        stand(BULLY, BUL1 + V((1.6, -0.6, 0)), hto(BUL1, BUL0) - 0.6, 'evil', armL=-90, armR=-90); in_hand(TRAY, BULLY, 'R', local=(-0.8, -1.2, -1.9), rot=(math.radians(90), 0, 0))
    else: tray_on()
    look(V((FX - 0.5, -10.4, 5.4)), V((FX + 0.0, -1.0, 3.8)), 54)
shot(21, s21, 'bully')
def bully_hold(face='evil'):
    stand(BULLY, BUL1 + V((1.6, -0.6, 0)), hto(BUL1 + V((1.6, -0.6, 0)), GMAC) + 0.3, face, armL=-90, armR=-90); in_hand(TRAY, BULLY, 'R', local=(-0.8, -1.2, -1.9), rot=(math.radians(90), 0, 0))
def s22(t, d):
    bully_hold('smug'); max_caf('cry'); u = 0.15 * clamp(t / d)
    rise(GMA, GMAC[0], GMAC[1], CAF_TOP, H_S - 0.5, u, 'angry', armL=-40, armR=-40)
    look(V((FX + 2.5, -9.6, 7.0)), headw(GMA) + V((0, 0, -0.6)), 44)
shot(22, s22, 'stood')
def s23(t, d):
    bully_hold('skeptic'); u = 0.15 + 0.15 * clamp(t / d)
    rise(GMA, GMAC[0], GMAC[1], CAF_TOP, H_S - 0.5, u, 'angry', armL=-40, armR=-40)
    cam_on(GMA, 3.4, 38, yaw=12, dz=-0.1, tdz=-0.2)
shot(23, s23, 'slowly')
def s24(t, d):
    bully_hold('skeptic'); u = 0.3 + 0.15 * clamp(t / d)
    rise(GMA, GMAC[0], GMAC[1], CAF_TOP, H_S - 0.5, u, 'angry', armL=-40, armR=-40); sweat(GMA, t)
    look(V((FX + 3.6, -4.6, 3.9)), V((FX + 0.0, 0.0, 5.0)), 46)
shot(24, s24, 'very')
def s25(t, d):
    stand(BULLY, BUL1 + V((1.6, -0.6, 0)), hto(BUL1 + V((1.6, -0.6, 0)), GMAC) + 0.3, 'sleep', armL=-90, armR=-90); in_hand(TRAY, BULLY, 'R', local=(-0.8, -1.2, -1.9), rot=(math.radians(90), 0, 0))
    rise(GMA, GMAC[0], GMAC[1], CAF_TOP, H_S - 0.5, 0.5 + 0.5 * clamp(t / d), 'angry', armL=-40, armR=-40); caf_kids(t, 'sleep')
    ui_at('min2', V((FX - 0.8, -1.6, 9.4)), pop(t, 0.0)); look(V((FX - 1.0, -10.0, 6.0)), V((FX - 0.4, -0.6, 5.0)), 54)
shot(25, s25, 'twomin')
GSTAND = V((FX + 0.0, -0.4, 0))
def s26(t, d):
    bully_hold('shock'); u = clamp(t / 0.5); purse_in(GMA, 'R')
    stand(GMA, GSTAND, hto(GSTAND, BUL1 + V((1.6, -0.6, 0))), 'angry', armL=-40, armR=mix(-40, 60, u) if t < 0.6 else mix(60, -120, clamp((t - 0.6) / 0.2)), lean=10)
    look(V((FX + 5.5, -6.5, 6.8)), V((FX - 0.9, -1.7, 4.2)), 46)
shot(26, s26, 'hit')
def s27(t, d):
    purse_in(GMA, 'R'); stand(GMA, GSTAND, hto(GSTAND, BUL1 + V((1.6, -0.6, 0))), 'angry', armL=-40, armR=-120, lean=16)
    stand(BULLY, BUL1 + V((1.6, -0.6, 0)), hto(BUL1 + V((1.6, -0.6, 0)), GMAC) + 0.3, 'shock', armL=-160, armR=-160, roll=shake(t, 10)); stars(headw(BULLY) + V((0, 0, 0.8)), t)
    sparks(headw(BULLY), t, 0.0, 2.4); h = headw(BULLY); look(h + V((0.6, 5.2, 1.0)), h + V((0, 0, -0.3)), 46)
shot(27, s27, 'onehit')
def s28(t, d):
    caf_kids(t, 'shock'); max_caf('shock'); stand(GMA, GSTAND, H_S + 0.8, 'smug', armL=-40, armR=-60); purse_in(GMA, 'R')
    u = clamp(t / d); p0 = BUL1 + V((1.6, -0.6, 0)); p = p0.lerp(V((FX + 16.0, -9.0, 0)), u) + V((0, 0, 9.0 * 4 * u * (1 - u)))
    pose(BULLY, p, heading=t * 12, armL=-170, armR=-170, legL=30, legR=-30, roll=t * 400); sf(BULLY, 'shock')
    look(V((FX - 6.0, -11.0, 7.4)), V((FX + 6.0, -4.0, 5.0)), 64)
shot(28, s28, 'flew')
def s29(t, d):
    caf_kids(t, 'grin', 'cheer'); max_caf('grin', armL=-165 + 15 * math.sin(t * 12), armR=-165 - 15 * math.sin(t * 12))
    stand(GMA, GSTAND, H_S, 'smug', armL=-40, armR=-170); purse_in(GMA, 'R'); confetti(V((FX, -1.0, 0)), t)
    look(V((FX - 0.6, -10.2, 5.6)), V((FX + 0.0, -0.6, 4.4)), 56)
shot(29, s29, 'cheered')
def s30(t, d):
    stand(GMA, GSTAND, H_S + 0.4, 'smug', armL=-40, armR=-95); purse_in(GMA, 'R')
    bp = GSTAND + V((1.4, -3.4, 0)); stand(BULLY, bp, hto(bp, GSTAND), 'cry', armL=-20, armR=-20, lean=40 + 8 * math.sin(t * 6)); tears(BULLY, t)
    look(V((FX + 7.0, -8.6, 4.4)), V((FX + 0.8, -1.6, 3.4)), 48)
shot(30, s30, 'apologized')
def s31(t, d):
    caf_kids(t, 'grin', 'cheer'); max_caf('grin', armL=-165 + 15 * math.sin(t * 12), armR=-165); stand(GMA, GSTAND, H_S, 'happy', armL=-170, armR=-170); confetti(V((FX, -1.0, 0)), t)
    a = above(GMA, 2.0)
    for j in range(3): ui_at('chant%d' % j, a + V((-2.6 + 2.6 * j, 0, 0.5 * (j % 2))), pop(t, W(31, j + 1) - 0.05, 0.15))
    look(V((FX + 0.0, -9.6, 6.4)), a + V((0, 0, -1.6)), 54)
shot(31, s31, 'chant')
# ===================================================== 32-37 class president
PODIUM_TOP = V3((CX - 3.0, 7.4, 0))
def podium_on(): PODIUM.location = V((CX - 3.0, 6.0, 2.1))
def s32(t, d):
    board('s_elect.png'); class_kids(t, 'happy', mode='none'); max_desk('happy')
    walk(GMA, V((CX + 4.0, 7.6, 0)), PODIUM_TOP, 2.0, t, 'happy', armL=-60, armR=-60, lean=10); podium_on()
    look(V((CX + 2.0, -10.6, 6.6)), V((CX - 1.0, 6.0, 5.0)), 54)
shot(32, s32, 'president')
def s33(t, d):
    board('s_elect.png'); podium_on(); stand(GMA, PODIUM_TOP, H_S, 'smug', armL=-90, armR=-90); class_kids(t, 'neutral', mode='none')
    cam_on(GMA, 7.6, 42, yaw=-8, dz=0.0, tdz=-0.2, t=t, d=d, amt=0.15)
shot(33, s33, 'speech')
def s34(t, d):
    board('s_elect.png'); podium_on(); stand(GMA, PODIUM_TOP, H_S, 'grin', armL=-90, armR=-160 + 10 * math.sin(t * 10))
    ui_at('dspeech', above(GMA, 1.9), pop(t, 0.05))
    cam_on(GMA, 6.4, 42, yaw=10, dz=0.3, tdz=0.6)
shot(34, s34, 'bedtime')
def s35(t, d):
    board('s_elect.png'); podium_on(); stand(GMA, PODIUM_TOP, H_S, 'happy', armL=-170, armR=-170); class_kids(t, 'grin', mode='cheer'); max_desk('grin', armL=-165, armR=-165)
    confetti(V((CX - 2.0, 2.0, 0)), t, 10.0, 12.0); ui_at('p100', above(GMA, 2.2), pop(t, W(35, 3) - 0.1))
    look(V((CX + 3.0, -10.4, 7.6)), V((CX - 2.0, 4.0, 5.6)), 58)
shot(35, s35, 'won')
def s36(t, d):
    board('s_elect.png'); stand(TEACH, V((CX + 5.0, 6.2, 0)), H_S - 0.3, 'grin', armL=-3, armR=-165 + 10 * math.sin(t * 10))
    stand(PRINC, V((CX + 9.0, 6.6, 0)), H_S - 0.5, 'grin', armL=-165, armR=-3)
    in_hand(BALLOT, TEACH, 'R', local=(0, -0.2, -2.2), rot=(0, 0, 0)); confetti(V((CX + 6.0, 4.0, 0)), t)
    look(V((CX + 6.6, -3.0, 5.4)), V((CX + 6.8, 6.4, 5.2)), 48)
shot(36, s36, 'teachers')
def s37(t, d):
    board('s_elect.png'); class_kids(t, 'sleep', mode='sleep'); max_desk('sleep', lean=28); zzz(headw(MAX), t, 5)
    sitat(TEACH, CX + 6.0, 4.2, 2.4, H_S, 'sleep', armL=-95, armR=-95, lean=20); zzz(headw(TEACH), t, 6)
    ui_at('nap', V((CX - 1.0, 4.0, 9.4)), pop(t, W(37, 3) - 0.1))
    look(V((CX + 6.0, -10.4, 8.4)), V((CX + 0.0, 0.0, 4.0)), 58)
shot(37, s37, 'nap')
# ===================================================== 38-49 parent-teacher meeting
def meeting(t, mom_face='neutral', dad_face='neutral'):
    board('s_meet.png'); gma_desk('smile')
    sitat(MOM, CX - 9.0, -3.2, CH_TOP, H_N, mom_face, armL=-80, armR=-80); sitat(DAD, CX + 9.0, -3.2, CH_TOP, H_N, dad_face, armL=-80, armR=-80)
def s38(t, d):
    meeting(t); teacher('neutral'); stand(MAX, V((CX - 3.6, -0.6, 0)), H_N + 0.4, 'neutral')
    look(V((CX - 2.0, -10.6, 7.4)) + V((0.8 * t, 0, 0)), V((CX + 0.0, 4.0, 5.0)), 58)
shot(38, s38, 'meeting')
def s39(t, d):
    meeting(t); teacher('worried', armL=-3, armR=-100); ui_at('dparents', above(TEACH, 1.8), pop(t, W(39, 4) - 0.1))
    cam_on(TEACH, 7.4, 44, yaw=-12, dz=0.3, tdz=0.5)
shot(39, s39, 'parents')
def s40(t, d):
    meeting(t); stand(MAX, V((CX - 3.6, -0.6, 0)), H_S + 0.3, 'grin', armL=-60, armR=-60, roll=shake(t, 4, 30))
    cam_on(MAX, 4.0, 40, yaw=0, dz=0.1, tdz=0.0)
shot(40, s40, 'laughed')
def s41(t, d):
    meeting(t); stand(MAX, V((CX - 3.6, -0.6, 0)), H_S + 0.3, 'smug', armL=-3, armR=-130 + 6 * math.sin(t * 8))
    cam_on(MAX, 5.2, 42, yaw=14, dz=0.2, tdz=0.0, t=t, d=d, amt=0.12)
shot(41, s41, 'ninety2')
def s42(t, d):
    meeting(t, 'shock', 'shock'); u = smooth(t / 0.5); DOOR.rotation_euler = (0, 0, math.radians(95 * u)); smoke_puff(V((CX + 15.5, -6.0, 0.6)), t)
    look(V((CX + 4.0, 0.6, 5.6)), V((CX + 14.5, -6.0, 4.0)), 50)
shot(42, s42, 'door')
GGP = V((CX + 12.0, -6.0, 0))
MOTO_SEAT = 3.15
def ggma_moto(p, t, face='angry', wheelie=0.0, helmet=False):
    MOTO.location = V(p); MOTO.rotation_euler = (math.radians(wheelie), 0, -math.pi / 2)
    sitat(GGMA, p.x + 0.8, p.y, MOTO_SEAT + 0.4 * wheelie / 30.0, H_W, face, armL=-80, armR=-80)
    if helmet: attach(HELMET, GGMA['neck'], local=(0, 0, HZ + 0.15))
def smoke_puff(c, t):
    for k, o in enumerate(SMOKE):
        f = (t * 1.2 + k / len(SMOKE)) % 1.0; o.location = V(c) + V((1.2 * f + 0.2 * math.sin(k), -0.6 + 0.12 * k, 0.6 + 2.0 * f)); s_ = 0.4 + 1.0 * f; o.scale = (s_,) * 3
def s43(t, d):
    DOOR.rotation_euler = (0, 0, math.radians(95)); ggma_moto(GGP, t, 'angry')
    h = headw(GGMA); look(h + V((-4.6, -1.8, 0.0)), h + V((0, 0, -0.4)), 40)
shot(43, s43, 'mom')
def s44(t, d):
    DOOR.rotation_euler = (0, 0, math.radians(95)); ggma_moto(GGP, t, 'evil'); ui_at('tag120', above(GGMA, 1.6), pop(t, 0.1))
    h = headw(GGMA); look(h + V((-5.2, -2.4, 0.4)), h + V((0, 0, 0.3)), 42)
shot(44, s44, 'age')
def s45(t, d):
    DOOR.rotation_euler = (0, 0, math.radians(95)); u = clamp(t / d); p = GGP.lerp(V((CX + 6.0, -6.0, 0)), u)
    ggma_moto(p, t, 'grin', wheelie=-18 * math.sin(math.pi * u)); smoke_puff(p + V((1.8, 0, 0)), t); meeting(t, 'shock', 'shock')
    look(V((CX + 1.0, 1.0, 5.0)), V((CX + 9.0, -6.0, 3.4)), 56)
shot(45, s45, 'moto')
GGS = V((CX + 6.0, -5.2, 0))
def s46(t, d):
    meeting(t, 'shock', 'shock'); gma_desk('worried', h=H_N + 1.4)
    stand(GGMA, GGS, hto(GGS, (CX + 6.0, 2.5)), 'angry', armL=-3, armR=-100 + 8 * math.sin(t * 10), lean=6)
    MOTO.location = V((CX + 8.0, -7.0, 0)); MOTO.rotation_euler = (0, 0, -math.pi / 2)
    if t > W(46, 6) - 0.1: ui_at('dgrades', above(GGMA, 1.9) + V((-1.2, 0, 0)), pop(t, W(46, 6) - 0.1))
    look(V((CX + 6.0, 2.5, 6.2)), headw(GGMA) + V((-0.6, 0, -0.4)), 46)
shot(46, s46, 'looked')
def s47(t, d):
    gma_desk('cry', h=H_N, armL=-150, armR=-150); tears(GMA, t); board('s_meet.png')
    stand(GGMA, GGS, hto(GGS, GMAD), 'angry', armL=-3, armR=-100)
    ui_at('grounded', above(GMA, 1.9), pop(t, 0.05))
    look(V((CX + 3.6, 3.0, 5.6)), headw(GMA) + V((0, 0, -0.4)), 46)
shot(47, s47, 'grounded')
def s48(t, d):
    gma_desk('cry', h=H_N, armL=-150, armR=-150); tears(GMA, t)
    ui_at('grounded', above(GMA, 1.9), 1.0 + 0.08 * math.sin(t * 12))
    look(V((CX + 3.3, 1.6 - 0.4 * t, 5.2)), headw(GMA) + V((0, 0, 0.2)), 42)
shot(48, s48, 'notv')
def s49(t, d):
    p = V((CX - 13.0, 9.6, 0)); stand(GMA, p, H_N + 0.6, 'cry', armL=-20, armR=-20, lean=8); board('s_meet.png')
    ui_at('y80', above(GMA, 2.0) + V((1.0, -1.0, 0)), pop(t, 0.05))
    look(V((CX - 6.0, 2.0, 6.4)), V((CX - 12.0, 9.0, 4.6)), 46)
shot(49, s49, 'firsttime')
def s50(t, d):
    board('s_meet.png'); m = V((CX + 0.0, 2.0, 0)); stand(MAX, m, H_S, 'smug')
    stand(GMA, m + V((-4.0, 0.6, 0)), H_S + 0.3, 'happy'); stand(GGMA, m + V((4.0, 0.6, 0)), H_S - 0.3, 'evil')
    a = above(MAX, 1.3)
    ui_at('opt1', a + V((0, 0, 2.4)), pop(t, 0.1)); ui_at('or', a + V((0, 0, 1.45)), pop(t, 0.6)); ui_at('opt2', a + V((0, 0, 0.5)), pop(t, 1.1))
    look(V((CX + 0.0, -9.0, 7.6)), a + V((0, 0, -0.4)), 58)
shot(50, s50, 'cta')
