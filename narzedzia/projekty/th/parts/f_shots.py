# ---------------------------------------------------------------- SHOTS (EVERYONE CAN SEE MY THOUGHTS; cut on word onsets, plan.txt)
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
        f = (t * 1.6 + j / 4) % 1.0; o.location = h + V(((1.0 if j % 2 else -1.0) * s, -0.3 * s, (0.5 - 1.2 * f) * s))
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
DOTN = [0]
def th_reset(): DOTN[0] = 0
def bubble(nm, k, t, t0=0.0, side=1.0, dz=2.3, kk=1.0, wob=True):
    """thought bubble UI `nm` above kid k with 2 trail dots; pops in at t0"""
    s = k['root'].scale[0]; hd = headw(k); r = rvec(CAM.rotation_euler.z + 0.0) if False else V((0, 0, 0))
    c = hd + V((0, 0, dz * s)) + rvec(k['root'].rotation_euler.z) * side * s * 0.0
    cx = CAM.location - hd; cx.z = 0; sd = V((-cx.y, cx.x, 0)).normalized() if cx.length > 1e-3 else V((1, 0, 0))
    c = c + sd * side * s
    u = pop(t, t0, 0.3); w = 1.0 + (0.03 * math.sin(t * 5 + side) if wob else 0.0)
    if u <= 0: return c
    ui_at(nm, c, u * kk * w)
    top = hd + V((0, 0, 0.95 * s))
    for j, f in enumerate((0.3, 0.62)):
        if DOTN[0] >= len(DOTS): break
        o = DOTS[DOTN[0]]; DOTN[0] += 1; p = top.lerp(c - V((0, 0, 0.75 * kk)), f); o.location = p; sc = (0.12 + 0.1 * j) * min(1.0, pop(t, t0 + 0.05 * j, 0.2)) * kk; o.scale = (max(1e-3, sc),) * 3
    return c
def cam_bub(c, dist, fov=40, t=0.0, d=1.0, amt=0.0, dz=-0.2):
    f = V((0, -1, 0)); look(c + V((0, -dist * (1 - amt * clamp(t / max(d, 1e-3))), dz)), c, fov)
# ---- places
SEAT_TOP = 2.175; CH_TOP = 2.05
MAXK = (KX + 3.4, KTABLE.y + 3.4); DADK = (KX - 1.4, KTABLE.y + 3.4); MOMK = (KX + 1.0, KTABLE.y - 3.4)
def desk_seat(col, row): return (CX - 9 + col * 6, -6 + row * 5.0 - 2.2)
MAXD = desk_seat(1, 1)
CLK = [desk_seat(0, 1), desk_seat(2, 1), desk_seat(3, 1), desk_seat(1, 0), desk_seat(2, 0), desk_seat(0, 2)]
CLASS = []
def max_desk(face='neutral', **kw): sitat(MAX, MAXD[0], MAXD[1], CH_TOP, kw.pop('h', H_N), face, armL=kw.pop('armL', -80), armR=kw.pop('armR', -80), **kw)
def class_kids(t, face='neutral', turn=0.0, mode='write', tgt=None, who=None):
    tgt = tgt or MAXD; ks = [BFF, CRUSH] + KIDS
    for j, (k, (x, y)) in enumerate(zip(ks, CLK)):
        h = H_N
        if turn > 0: h = H_N + (((hto((x, y), tgt) - H_N + math.pi) % (2 * math.pi)) - math.pi) * turn
        aL, aR = (-80, -80 + 10 * math.sin(t * 12 + j)) if mode == 'write' else ((-80, -150) if mode == 'point' else (-80, -80))
        f = face if isinstance(face, str) else face[j % len(face)]
        sitat(k, x, y, CH_TOP, h, f, armL=aL, armR=aR)
def teacher(face='neutral', p=None, h=H_S, **kw): stand(TEACH, p or V((CX + 1.5, 8.2, 0)), h, face, **kw)
def board(png): tex_swap(BOARD_M, png)
BEDP = (RX - 8.3, 4.4); MATT = 2.3
def max_bed_lie(face='sleep'): lie(MAX, V((RX - 8.3, 6.6, MATT + 0.5)), H_N, face, armL=-10, armR=-10)
def max_bed_sit(face='neutral', **kw): sitat(MAX, BEDP[0], BEDP[1] + 1.2, MATT + 0.1, H_S, face, armL=kw.pop('armL', -30), armR=kw.pop('armR', -30), **kw)
# cafeteria: Max on the bench (y=0) facing the table (-Y); kids along the bench and opposite
MAXC = (FX - 3.0, 0.0); CAF_TOP = 2.0
def max_caf(face='neutral', **kw): sitat(MAX, MAXC[0], MAXC[1], CAF_TOP, kw.pop('h', H_S), face, armL=kw.pop('armL', -70), armR=kw.pop('armR', -70), **kw)
CAFK = [(FX + 0.6, 0.0, H_S), (FX + 4.0, 0.0, H_S), (FX - 6.4, 0.0, H_S), (FX + 6.8, -6.0, H_N), (FX + 2.4, -6.0, H_N), (FX - 5.6, -6.0, H_N)]
def caf_kids(t, face='neutral', turn=0.0, mode='idle', tgt=None, ks=None):
    tgt = tgt or MAXC; ks = ks if ks is not None else [BFF] + KIDS
    out = []
    for j, (k, (x, y, h0)) in enumerate(zip(ks, CAFK)):
        h = h0 + (((hto((x, y), tgt) - h0 + math.pi) % (2 * math.pi)) - math.pi) * turn
        aL, aR = (-70 + 8 * math.sin(t * 5 + j), -70) if mode == 'idle' else ((-70, -150) if mode == 'point' else (-150, -150))
        f = face if isinstance(face, str) else face[j % len(face)]
        sitat(k, x, y, CAF_TOP, h, f, armL=aL, armR=aR); out.append(k)
    return out
FCAM = V((FX - 1.0, -14.5, 6.4))
LADYP = V3((FX - 2.0, 9.2, 0))
# kitchen night lamp
def dinner_light():
    NL.location = V((KTABLE.x, KTABLE.y, 9.5)); NL.data.energy = 2500.0; NL.data.color = (1.0, 0.82, 0.6)
def dinner(t, mf='neutral', df='neutral', xf='happy', dog=True, **kx):
    dinner_light()
    sitat(MAX, MAXK[0], MAXK[1], SEAT_TOP, H_S, xf, armL=kx.pop('armL', -70), armR=kx.pop('armR', -70), **kx)
    sitat(DAD, DADK[0], DADK[1], SEAT_TOP, H_S, df, armL=-70, armR=-70 + 6 * math.sin(t * 6))
    sitat(MOM, MOMK[0], MOMK[1], SEAT_TOP, H_N, mf, armL=-70, armR=-70)
    if dog: dpose(DOG, V((KX + 6.6, -1.4, 0)), hto((KX + 6.6, -1.4), MAXK), 'sit', t, jaw=14)
# ===================================================== 1-2 hook
def s01(t, d):
    board('s_math.png'); max_desk('worried'); class_kids(t, 'grin', turn=1.0, mode='point'); teacher('shock')
    bubble('pizza', MAX, t, 0.1, side=0.0, dz=2.4)
    look(V((CX + 1.0, 6.4, 6.6)) + V((0, -0.8 * t, 0)), above(MAX, 0.9), 54)
shot(1, s01, 'hook')
def s02(t, d):
    max_desk('shock', h=H_N + 0.3); c = bubble('pizza', MAX, t, -1.0, side=0.0, dz=2.4)
    hd = headw(MAX); look(hd + V((0.6, 4.2, 0.2)) + V((0, -0.6 * t, 0.5 * t)), hd.lerp(c, 0.5), 46)
shot(2, s02, 'literally')
# ===================================================== 3-10 morning
def s03(t, d):
    max_bed_lie('sleep'); look(V((RX - 1.0, -3.0, 7.0)), V((RX - 8.3, 5.4, 2.6)), 52)
shot(3, s03, 'morning')
def s04(t, d):
    max_bed_sit('shock' if t > W(4, 3) else 'neutral', armL=-30, armR=-30, look=math.radians(mix(0, 30, (t - W(4, 3)) / 0.3)))
    bubble('nothing', MAX, t, W(4, 3) - 0.15, side=0.0, dz=2.2)
    cam_on(MAX, 6.4, 46, yaw=-14, dz=0.6, tdz=1.4)
shot(4, s04, 'bubble')
def s05(t, d):
    max_bed_sit('skeptic', armL=-30, armR=-30); bubble('school', MAX, t, W(5, 2) - 0.1, side=0.0, dz=2.2)
    cam_on(MAX, 6.0, 46, yaw=10, dz=0.6, tdz=1.4)
shot(5, s05, 'ugh')
MOMP = V3((KX + 2.0, 7.0, 0))
def s06(t, d):
    u = smooth(t / 0.5); stand(MOM, MOMP, mix(H_N, H_S - 0.5, u), 'skeptic', armL=-60, armR=-60)
    p = walk(MAX, V((KX - 9.0, 0.0, 0)), MAXKS, 5.0, t, 'neutral'); bubble('school', MAX, t, -1.0, side=0.0, dz=2.2)
    look(V((KX - 2.6, -12.0, 7.4)), V((KX - 2.6, 4.6, 4.6)), 62)
shot(6, s06, 'mom')
MAXKS = V3((KX - 5.0, 3.6, 0))
def s07(t, d):
    stand(MOM, MOMP, hto(MOMP, MAXKS), 'angry', armL=-20, armR=-110); ui_at('dexcuse', above(MOM, 1.7), pop(t, 0.05))
    stand(MAX, MAXKS, hto(MAXKS, MOMP), 'worried'); bubble('school', MAX, t, -1.0, side=0.6, dz=2.2)
    cam_on(MOM, 6.8, 44, yaw=-18, dz=0.4, tdz=0.6)
shot(7, s07, 'excuse')
def s08(t, d):
    stand(MAX, MAXKS, hto(MAXKS, MOMP), 'worried'); stand(MOM, MOMP, hto(MOMP, MAXKS), 'angry', armL=-20, armR=-110)
    bubble('oops', MAX, t, W(8, 2) - 0.05, side=0.0, dz=2.2)
    cam_on(MAX, 6.6, 46, yaw=20, dz=0.5, tdz=1.0)
shot(8, s08, 'oops')
def s09(t, d):
    stand(MAX, MAXKS, hto(MAXKS, MOMP), 'worried', armL=-120, armR=-120); stand(MOM, MOMP, hto(MOMP, MAXKS), 'smug', armL=-3, armR=-3)
    bubble('oops', MAX, t, -1.0, side=0.0, dz=2.2, kk=1.0 + 0.15 * pop(t, W(9, 4) - 0.05, 0.2) - 0.15 * (1 if t > W(9, 4) + 0.2 else 0) * 0)
    cam_on(MAX, 6.8, 48, yaw=-25, dz=0.6, tdz=1.1)
shot(9, s09, 'oops2')
def s10(t, d):
    stand(MAX, MAXKS, H_S, 'stars'); nm = ['x3', 'x2', 'x5', 'x1', 'x6'][int(t / 0.22) % 5]
    bubble(nm, MAX, t, -1.0, side=0.0, dz=2.2, kk=1.25)
    cam_on(MAX, 6.6, 44, yaw=0, dz=0.8, tdz=1.6)
shot(10, s10, 'every')
def s11(t, d):
    dinner_light(); NL.data.energy = 0.0; sitat(MAX, MAXK[0], MAXK[1], SEAT_TOP, H_S, 'happy', armL=-70, armR=-140, look=math.radians(20))
    bubble('nothing', MAX, t, 0.0, side=0.0, dz=2.2)
    cam_on(MAX, 6.0, 44, yaw=-16, dz=0.4, tdz=1.4)
shot(11, s11, 'pizza')
def s12(t, d):
    sitat(MAX, MAXK[0], MAXK[1], SEAT_TOP, H_S, 'hearts', armL=-70, armR=-140, look=math.radians(20)); bubble('pizza', MAX, t, W(12, 3) - 0.1, side=0.0, dz=2.2)
    cam_on(MAX, 6.0, 44, yaw=-16, dz=0.4, tdz=1.4)
shot(12, s12, 'pizza2')
def s13(t, d):
    sitat(MAX, MAXK[0], MAXK[1], SEAT_TOP, H_S, 'hearts', armL=-70, armR=-140, look=math.radians(20)); c = bubble('pizza', MAX, t, -1.0, side=0.0, dz=2.2, kk=1.0 + 0.1 * t)
    stand(MOM, V((KX + 7.0, -1.0, 0)), hto((KX + 7.0, -1.0), MAXK), 'skeptic', armL=-40, armR=-40)
    look(c + V((-1.2, -6.0, -1.2)), c + V((0, 0, -1.1)), 44)
shot(13, s13, 'cheese')
def s14(t, d):
    stand(MAX, MAXKS, H_S, 'shock', armL=-170, armR=-170, sideL=-40, sideR=-40); bubble('x5', MAX, t, -1.0, side=0.0, dz=2.2)
    cam_on(MAX, 4.6, 42, yaw=0, dz=0.2, tdz=0.6)
shot(14, s14, 'loud')
def s15(t, d):
    stand(MAX, MAXKS, H_S, 'skeptic', armL=-3, armR=-160); c = bubble('x5', MAX, t, -1.0, side=0.0, dz=2.2)
    hd = headw(MAX); u = smooth(t / d); look(hd + V((0.8, -6.4, 0.4)), hd.lerp(c, 0.2 + 0.6 * u), 50)
shot(15, s15, 'above')
# ===================================================== 16-22 school, homework, detention
def s16(t, d):
    p = walk(MAX, V((SCX - 1.0, -8.0, 0)), V((SCX - 1.0, 6.0, 0)), 3.6, t, 'skeptic'); bubble('x3', MAX, t, -1.0, side=0.0, dz=2.2)
    for j, k in enumerate(KIDS[:3]):
        q = V((SCX + 3.5 + 2.2 * j, -2.0 + 1.6 * j, 0)); stand(k, q, hto(q, p), ['grin', 'shock', 'grin'][j], armL=-3, armR=-150 if j != 1 else -3)
    look(V((SCX + 5.0, -18.0, 5.4)), V((SCX + 0.5, 0.0, 5.6)), 54)
shot(16, s16, 'school')
def s17(t, d):
    board('s_hw.png'); class_kids(t); max_desk('neutral'); teacher('skeptic', armL=-3, armR=-120); ui_at('dhw', above(TEACH, 1.8), pop(t, W(17, 3) - 0.1))
    cam_on(TEACH, 7.4, 44, yaw=12, dz=0.3, tdz=0.5)
shot(17, s17, 'teacher')
def s18(t, d):
    board('s_hw.png'); class_kids(t); max_desk('smug', armR=-175 + 5 * math.sin(t * 9)); ui_at('dyes', above(MAX, 1.45) + V((-1.0, 0, 0)), pop(t, W(18, 2) - 0.1))
    cam_on(MAX, 7.8, 50, yaw=-12, dz=1.2, tdz=1.6)
shot(18, s18, 'yes')
def s19(t, d):
    board('s_hw.png'); max_desk('shock' if t > W(19, 3) else 'smug', armR=-175); class_kids(t, 'shock', turn=smooth((t - W(19, 3)) / 0.3), mode='none')
    teacher('angry' if t > W(19, 4) else 'skeptic', armL=-3, armR=-90)
    bubble('hw', MAX, t, W(19, 3) - 0.1, side=0.0, dz=2.4)
    look(V((CX + 2.4, 7.0, 7.6)), above(MAX, 1.3), 54)
shot(19, s19, 'hw')
def s20(t, d):
    board('s_detention.png'); max_desk('worried', lean=10); teacher('angry', p=V((CX + 6.0, 8.6, 0)), h=H_S - 0.4, armL=-80, armR=-80)
    ui_at('detention', V((CX - 3.0, 4.0, 9.0)), pop(t, 0.05))
    look(V((CX - 6.0, -12.0, 7.4)), V((CX - 1.6, 2.0, 5.0)), 56)
shot(20, s20, 'detention')
def s21(t, d):
    board('s_detention.png'); max_desk('cry', lean=10); tears(MAX, t); bubble('unfair', MAX, t, W(21, 3) - 0.1, side=0.0, dz=2.3)
    cam_on(MAX, 6.6, 46, yaw=-10, dz=0.9, tdz=1.4)
shot(21, s21, 'unfair')
def s22(t, d):
    board('s_detention.png'); sitat(TEACH, CX + 6.0, 9.6, 2.4, H_S, 'sleep', armL=-80, armR=-80, lean=8); bubble('same', TEACH, t, W(22, 4) - 0.1, side=0.0, dz=2.2)
    cam_on(TEACH, 6.8, 44, yaw=8, dz=0.6, tdz=1.2)
shot(22, s22, 'same')
# ===================================================== 23-31 crush, heart, finally
CR0 = V((FX + 6.0, -2.6, 0)); CR1 = V((FX - 12.0, -2.6, 0)); CRS = V3((FX - 1.0, -2.6, 0))
def crush_walk(t, t0, face='neutral'):
    return walk(CRUSH, CR0, CRS, 3.0, t + t0, face, armL=-30, armR=-30)
def s23(t, d):
    max_caf('worried', h=H_S - 0.7); caf_kids(t, ks=[BFF] + KIDS[:2]); p = crush_walk(t, 0.0)
    look(V((FX + 2.0, -13.0, 8.0)), V((FX + 2.0, -1.6, 4.0)), 64)
shot(23, s23, 'crush')
def s24(t, d):
    max_caf('skeptic', h=H_S - 0.5, armL=-170, armR=-170, sideL=-30, sideR=-30); crush_walk(t, 1.1)
    cam_on(MAX, 5.8, 44, yaw=-20, dz=0.3, tdz=0.4)
shot(24, s24, 'tried')
def s25(t, d):
    max_caf('skeptic', h=H_S - 0.5, armL=-170, armR=-170, sideL=-30, sideR=-30, roll=shake(t, 3, 30))
    bubble('nothing', MAX, t, 0.0, side=0.0, dz=2.2, kk=1.0 + 0.05 * math.sin(t * 20))
    cam_on(MAX, 6.0, 44, yaw=-14, dz=0.8, tdz=1.4)
shot(25, s25, 'nothing')
def s26(t, d):
    max_caf('shock', h=H_S - 0.5, armL=-60, armR=-60); bubble('heart', MAX, t, W(26, 3) - 0.1, side=0.0, dz=2.5, kk=1.0 + 0.06 * math.sin(t * 12))
    cam_on(MAX, 7.6, 46, yaw=-10, dz=1.0, tdz=1.8)
shot(26, s26, 'heart')
def s27(t, d):
    max_caf('worried', h=H_S - 0.5); c = bubble('heart', MAX, t, -1.0, side=0.0, dz=2.5, kk=1.0 + 0.06 * math.sin(t * 12))
    look(c + V((1.6, -5.4 + 0.8 * t, -0.4)), c, 40)
shot(27, s27, 'name')
def s28(t, d):
    max_caf('worried', h=H_S - 0.5); caf_kids(t, ['shock', 'grin', 'shock', 'grin', 'shock', 'grin'], turn=1.0, mode='point'); bubble('heart', MAX, t, -1.0, side=0.0, dz=2.5)
    stand(CRUSH, CRS, hto(CRS, MAXC), 'shock' if t > W(28, 6) - 0.1 else 'neutral', armL=-30, armR=-30)
    look(FCAM + V((0.0, 0.0, 4.0)), V((FX - 1.6, -1.0, 4.4)), 58)
shot(28, s28, 'cafeteria')
def s29(t, d):
    stand(CRUSH, CRS, hto(CRS, MAXC), 'smile', armL=-30, armR=-30); max_caf('worried', h=H_S - 0.5)
    cam_on(CRUSH, 6.0, 42, yaw=45, dz=0.3, tdz=0.2)
shot(29, s29, 'smiled')
def s30(t, d):
    stand(CRUSH, CRS, hto(CRS, MAXC), 'happy', armL=-30, armR=-30); max_caf('shock', h=H_S - 0.5)
    bubble('x5', CRUSH, t, W(30, 3) - 0.1, side=0.0, dz=2.2)
    cam_on(CRUSH, 7.4, 48, yaw=40, dz=0.8, tdz=1.4)
shot(30, s30, 'popped')
def s31(t, d):
    stand(CRUSH, CRS, hto(CRS, MAXC), 'hearts', armL=-30, armR=-30); max_caf('hearts', h=H_S - 0.5)
    bubble('finally', CRUSH, t, W(31, 2) - 0.1, side=0.8, dz=2.2); bubble('heart', MAX, t, -1.0, side=-0.8, dz=2.4, kk=0.8)
    look(V((FX - 1.8, -10.4, 5.2)), V((FX - 2.0, -1.0, 4.8)), 50)
shot(31, s31, 'finally')
# ===================================================== 32-38 everyone gets bubbles
def s32(t, d):
    ks = caf_kids(t, 'shock', mode='idle'); max_caf('shock', h=H_S)
    for j, (k, nm) in enumerate(zip(ks, ['x1', 'x2', 'x3', 'x4', 'x6'])): bubble(nm, k, t, 0.15 + 0.22 * j, side=0.0, dz=2.0, kk=0.85)
    look(FCAM + V((0.6 * t, 0, 4.4)), V((FX - 1.0, -2.6, 5.6)), 60)
shot(32, s32, 'everyone')
def s33(t, d):
    p = V((FX + 8.0, -2.0, 0)); stand(PRINC, p, H_S - 0.4, 'angry', armL=-60, armR=-60); bubble('monday', PRINC, t, W(33, 3) - 0.1, side=0.0, dz=2.2)
    cam_on(PRINC, 7.0, 44, yaw=-10, dz=0.8, tdz=1.4)
shot(33, s33, 'principal')
def s34(t, d):
    stand(LADY, LADYP, H_S, 'smug', armL=-85, armR=-85); in_hand(MEAT, LADY, 'R', local=(0.9, -1.2, -1.8), rot=(math.radians(90), 0, 0))
    for o in MEAT.children:
        if o.name.startswith('Fly'):
            pass
    bubble('meat', LADY, t, W(34, 4) - 0.1, side=0.0, dz=2.2)
    cam_on(LADY, 7.4, 44, yaw=-8, dz=0.6, tdz=1.2)
shot(34, s34, 'lunch')
def s35(t, d):
    sitat(BFF, FX + 0.6, 0.0, CAF_TOP, H_S - 0.5, 'grin', armL=-70, armR=-110); max_caf('angry', h=H_S + 0.5)
    m = mouthw(BFF) if 'mouthw' in globals() else headw(BFF) + V((0, -0.5, -0.3))
    for k, o in enumerate(CRUMB): o.location = headw(BFF) + fvec(BFF['root'].rotation_euler.z) * 0.5 + V((0.15 * math.sin(k * 2), 0, -0.35 - 0.06 * k))
    bubble('cookies', BFF, t, W(35, 4) - 0.1, side=0.0, dz=2.2)
    look(V((FX - 1.2, -7.6, 5.6)), V((FX - 1.2, 0.0, 4.8)), 48)
shot(35, s35, 'friend')
def s36(t, d):
    ks = caf_kids(t, 'shock', mode='idle'); max_caf('shock', h=H_S); stand(PRINC, V((FX + 8.0, -2.0, 0)), H_S - 0.4, 'shock'); stand(LADY, LADYP, H_S, 'shock', armL=-3, armR=-3)
    ui_at('silent', V((FX - 1.0, -2.0, 9.4)), pop(t, W(36, 4) - 0.1))
    look(FCAM + V((0, -1.0, 4.6)), V((FX - 0.5, -1.0, 4.4)), 62)
shot(36, s36, 'silent')
def s37(t, d):
    ks = caf_kids(t, 'worried', mode='idle'); max_caf('worried', h=H_S)
    for j, (k, nm) in enumerate(zip(ks, ['x1', 'x2', 'x3', 'x4', 'x6'])): bubble(nm, k, t, -1.0, side=0.0, dz=2.0, kk=0.85)
    look(V((FX - 8.0, -12.0, 9.0)), V((FX - 1.0, -2.6, 4.8)), 54)
shot(37, s37, 'lie')
def s38(t, d):
    board('s_math.png'); max_desk('cry'); in_hand(CARD, MAX, 'R', local=(0, -0.9, -2.0), rot=(math.radians(-75), 0, 0))
    teacher('smug', p=V((CX - 0.6, -0.6, 0)), h=hto((CX - 0.6, -0.6), MAXD)); bubble('card', TEACH, t, W(38, 2) - 0.1, side=0.0, dz=2.0)
    ui_at('report', above(MAX, 1.6) + V((-1.6, 0, 0)), pop(t, 0.05))
    look(V((CX - 6.0, 4.4, 6.6)), V((CX - 2.0, -2.4, 4.4)), 52)
shot(38, s38, 'report')
# ===================================================== 39-49 dinner, dad, mom, dog
DNIGHT = {'dinner', 'dad', 'tv', 'looked', 'mombub', 'fav', 'pic', 'reveal', 'dogl', 'wag', 'sorry'}
NIGHT.update(DNIGHT)
def s39(t, d):
    dinner(t, 'smile', 'smile', 'happy')
    look(V((KX + 7.5, -10.0, 9.6)) + V((0, 0.6 * t, 0)), V((KX + 0.5, 0.5, 4.0)), 56)
shot(39, s39, 'dinner')
def s40(t, d):
    dinner(t, 'smile', 'worried', 'happy'); bubble('x5', DAD, t, W(40, 3) - 0.1, side=0.0, dz=2.2)
    cam_on(DAD, 7.0, 44, yaw=-12, dz=0.6, tdz=1.4)
shot(40, s40, 'dad')
def s41(t, d):
    dinner(t, 'angry', 'worried', 'shock'); sweat(DAD, t); bubble('tv', DAD, t, W(41, 2) - 0.1, side=0.0, dz=2.2)
    cam_on(DAD, 7.6, 46, yaw=8, dz=0.6, tdz=1.4)
shot(41, s41, 'tv')
def s42(t, d):
    dinner(t, 'neutral', 'worried', 'smug', look=math.radians(mix(0, -25, t / 0.4)))
    cam_on(MAX, 5.6, 42, yaw=-18, dz=0.3, tdz=0.2)
shot(42, s42, 'looked')
def s43(t, d):
    dinner(t, 'smile', 'worried', 'smug'); bubble('x5', MOM, t, W(43, 3) - 0.1, side=0.0, dz=2.2)
    cam_on(MOM, 7.0, 44, yaw=10, dz=0.6, tdz=1.4)
shot(43, s43, 'mombub')
def s44(t, d):
    dinner(t, 'hearts', 'worried', 'happy'); c = bubble('fav', MOM, t, 0.0, side=0.0, dz=2.6)
    look(c + V((0.0, 7.4, 0.7)), c + V((0, 0, 0.6)), 40)
shot(44, s44, 'fav')
def s45(t, d):
    dinner(t, 'hearts', 'worried', 'happy'); c = bubble('fav', MOM, t, -1.0, side=0.0, dz=2.6)
    u = smooth(t / d); look(c + V((0.0, 5.0 - 1.2 * u, 0.7 - 0.8 * u)), c + V((0, 0, 0.75 - 0.95 * u)), 34)
shot(45, s45, 'pic')
def s46(t, d):
    dinner(t, 'hearts', 'shock', 'shock', armL=-160, armR=-160); bubble('fav', MOM, t, -1.0, side=0.0, dz=2.6)
    cam_on(MAX, 5.2, 42, yaw=-24, dz=0.3, tdz=0.4, t=t, d=d, amt=0.3)
shot(46, s46, 'reveal')
def s47(t, d):
    dinner(t, 'hearts', 'shock', 'shock', dog=False); dp = V((KX + 7.0, -5.0, 0)); dpose(DOG, dp, H_S + 0.35, 'sit', t, jaw=4, tongue=False)
    hd = dhead(DOG); look(dp + V((-2.2, -5.4, 2.4)), hd + V((0, 0, 0.0)), 42)
shot(47, s47, 'dogl')
def s48(t, d):
    dinner(t, 'hearts', 'shock', 'cry', dog=False); dp = V((KX + 7.0, -5.0, 0)); dpose(DOG, dp, H_S + 0.35, 'sit', t, jaw=22, wag=3.0)
    hd = dhead(DOG); look(dp + V((-4.6, -4.2, 2.6)), hd + V((0, 0, -0.5)), 48)
shot(48, s48, 'wag')
def s49(t, d):
    dinner(t, 'hearts', 'shock', 'cry', dog=False); tears(MAX, t); dp = V((KX + 7.0, -5.0, 0)); dpose(DOG, dp, H_S + 0.35, 'sit', t, jaw=10, wag=2.0, tilt=12)
    c = dhead(DOG) + V((0, 0, 2.2)); ui_at('sorry', c, pop(t, W(49, 3) - 0.1))
    for j, f in enumerate((0.35, 0.68)):
        o = DOTS[DOTN[0]]; DOTN[0] += 1; o.location = (dhead(DOG) + V((0, 0, 0.7))).lerp(c - V((0, 0, 0.7)), f); s_ = (0.12 + 0.1 * j) * pop(t, W(49, 3) - 0.05, 0.2); o.scale = (max(1e-3, s_),) * 3
    hd = dhead(DOG); look(dp + V((-2.0, -6.6, 2.8)), hd + V((0, 0, 1.0)), 46)
shot(49, s49, 'sorry')
def s50(t, d):
    board('s_math.png'); m = V((CX + 0.0, 2.0, 0)); stand(MAX, m, H_S, 'smug'); bubble('x6', MAX, t, 0.0, side=-2.6, dz=1.4, kk=0.7)
    a = above(MAX, 1.3)
    ui_at('opt1', a + V((0, 0, 2.4)), pop(t, 0.1)); ui_at('or', a + V((0, 0, 1.45)), pop(t, 0.6)); ui_at('opt2', a + V((0, 0, 0.5)), pop(t, 1.1))
    look(V((CX + 0.0, -9.0, 7.6)), a + V((0, 0, -0.4)), 58)
shot(50, s50, 'cta')
