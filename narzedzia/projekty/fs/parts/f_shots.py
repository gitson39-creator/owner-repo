# ---------------------------------------------------------------- SHOTS (cut on word onsets from work/cues.json; plan.txt)
def W(k, n): return at(n, k - 1)
V = Vector
H_N = math.pi; H_S = 0.0; H_E = math.pi / 2; H_W = -math.pi / 2
def mix(a, b, k): return a + (b - a) * clamp(k)
def seat_z(k, top=SOFA_TOP): return top - 1.3 * k['s']
def on_sofa(k, dx=0.0, face='neutral', **kw): sit(k, (SX + dx, SOFA_Y - 0.6, seat_z(k)), H_S, face, **kw)
def night(lamp_at=None, e=900.0, moon=True):
    emission_of(LAMPM).default_value = 0.0
    if lamp_at is not None: NL.location = V(lamp_at); NL.data.energy = e
    if moon: NL2.location = V((SX, -14, 26)); NL2.data.energy = 60000.0
def zzz(p, t):
    for k, o in enumerate(ZZZ):
        f = (t * 0.6 + k / 3) % 1.0; o.location = V(p) + V((0.6 + 0.8 * f, -0.2, 0.8 + 2.2 * f)); s_ = 0.4 + 0.6 * f; o.scale = (s_, s_, s_)
def conf(c, t, n=30, r=5.0, top=12.0):
    for k, o in enumerate(CONF[:n]):
        f = (t * 0.45 + k / n) % 1.0; o.location = V(c) + V((r * (((k * 0.37) % 1.0) - 0.5) * 2, -1.5 + 3 * ((k * 0.61) % 1.0), top * (1 - f))); o.rotation_euler = (t * 5 + k, t * 3, k)
def carry(k, o=None):
    o = o or BOXC; in_hand(o, k, 'R', local=(-1.5, -0.2, -2.0), rot=(math.radians(90), 0, 0))
NIGHT.update({'lights', 'house', 'forty', 'slept', 'princess', 'bunk', 'race'})
SOFA_CAM = (V((SX + 2.8, 4.0, 5.2)), V((SX - 0.6, 14.0, 3.0)))
LEAVE_CAM = (V((SX + 8.5, -5.5, 4.6)), V((SX - 14, 1, 3.0)))
# ---- 1-2 hook: alone on the sofa -> ten years later, same sofa
def s01(t, d):
    on_sofa(MAX6, 0.0, 'worried', armL=-30, armR=-30)
    walk(STAFF[2], (SX - 30, -1.5, 0), (SX + 30, -1.5, 0), 3.0, t + 3.0, 'neutral')
    lk(V((SX + 1.5, -4.0, 4.6)), V((SX + 1.1, -1.0, 4.2)), V((SX, 15.0, 2.6)), V((SX, 15.0, 2.6)), 46, t, d)
shot(1, s01, 'hook')
def s02(t, d):
    on_sofa(MAXV, 0.0, 'grin', armL=-30, armR=-150 + 15 * math.sin(t * 10))
    lk(V((SX + 1.1, -1.0, 4.2)), V((SX + 0.9, 0.6, 4.2)), V((SX, 15.0, 3.0)), V((SX, 15.0, 3.0)), 46, t, d)
shot(2, s02, 'tenyrs')
# ---- 3-6 family day out, wait on this sofa, they never came back
def s03(t, d):
    p = walk(DAD, (SX - 26, 1.4, 0), (SX - 8, 1.4, 0), 3.0, t, 'happy', armL=-80, armR=-80)
    CART.location = p + V((2.6, 0, 0)); CART.rotation_euler = (0, 0, math.pi / 2)
    pm = walk(MOM, (SX - 27, -1.4, 0), (SX - 9, -1.4, 0), 3.0, t, 'happy', armR=-20)
    walk(MAX6, (SX - 26, -3.6, 0), (SX - 8, -3.6, 0), 3.0, t, 'grin', ph=1.0, armL=-30)
    look(V(pm) + V((9.5, -5.5, 4.4)), V(pm) + V((0, -1.2, 3.0)), 44)
shot(3, s03, 'six')
def s04(t, d, mom=None, kid_=None):
    mom = mom or MOM; kid_ = kid_ or MAX6
    on_sofa(kid_, 0.0, 'smile' if kid_ is MAX6 else 'happy')
    stand(mom, (SX - 2.4, 11.8, 0), hto((SX - 2.4, 11.8), (SX, 15)), 'smile', armR=-95 + 6 * math.sin(t * 9), armL=-5)
    if mom is MOMOLD:
        stand(DADB, (SX + 6.0, 9.0, 0), hto((SX + 6, 9), (SX, 15)), 'happy', armL=-70, armR=-70); CART.location = V((SX + 6.4, 6.4, 0)); CART.rotation_euler = (0, 0, 0)
    lk(SOFA_CAM[0], SOFA_CAM[0] + V((0.4, 0.6, -0.1)), SOFA_CAM[1], SOFA_CAM[1], 44, t, d)
shot(4, s04, 'wait')
def s05(t, d):
    on_sofa(MAX6, 0.0, 'neutral' if t < d * 0.5 else 'worried', look=0.3 * math.sin(t * 5))
    CLOCKM.rotation_euler = (0, t * 14, 0); CLOCKH.rotation_euler = (0, math.radians(60) + t * 1.2, 0)
    look(V((SX + 0.6, 8.0, 4.0)), V((SX, 16.5, 4.6)), 46)
shot(5, s05, 'waited')
def s06(t, d, mom=None, dad=None, kid_=None):
    mom = mom or MOM; dad = dad or DAD; kid_ = kid_ or MAX6
    on_sofa(kid_, 0.0, 'worried' if kid_ is MAX6 else 'happy')
    p = walk(dad, (SX - 1, 1.4, 0), (SX - 24, 1.4, 0), 3.2, t + 0.6, 'happy', armL=-80, armR=-80)
    CART.location = p + V((-2.6, 0, 0)); CART.rotation_euler = (0, 0, math.pi / 2)
    walk(mom, (SX + 1, -1.2, 0), (SX - 22, -1.2, 0), 3.2, t + 0.6, 'happy')
    lk(V((SX + 1.5, 18.4, 5.5)), V((SX + 1.2, 18.2, 5.3)), V((SX - 3.5, 0.0, 2.5)), V((SX - 6.0, 0.0, 2.5)), 46, t, d)
shot(6, s06, 'never')
# ---- 7-13 the store at night
def s07(t, d):
    night(V((SX + 3, 9, 6)), 500.0); on_sofa(MAX6, 0.0, 'shock', armL=-20, armR=-20)
    if t < 0.18: emission_of(LAMPM).default_value = 3.0; NL2.data.energy = 0.0; NL.data.energy = 0.0
    lk(V((SX + 0.8, 3.5, 4.4)), V((SX + 0.8, 5.0, 4.2)), V((SX, 15.0, 3.0)), V((SX, 15.0, 3.0)), 44, t, d)
shot(7, s07, 'lights')
def s08(t, d):
    night(V((SX + 5.0, 13, 5.5)), 900.0)
    j = abs(math.sin(t * 7)) * 1.3
    stand(MAX6, (SX, 15.2, SOFA_TOP + j), H_S, 'grin', armL=-165, armR=-165, sideL=15, sideR=15)
    lk(V((SX + 2.0, 6.5, 3.2)), V((SX + 1.6, 7.5, 3.4)), V((SX, 15, 4.0)), V((SX, 15, 4.0)), 50, t, d)
shot(8, s08, 'house')
def s09(t, d):
    night(V((SX - 6, 1, 6)), 1500.0); NL2.location = V((SX, -10, 60)); NL2.data.energy = 400000.0
    walk(MAX6, (SX - 12, 1.0, 0), (SX + 4, 1.0, 0), 3.0, t, 'happy')
    lk(V((SX - 34, -28, 30)), V((SX - 30, -27, 29)), V((SX + 4, 16, 0)), V((SX + 6, 16, 0)), 58, t, d)
shot(9, s09, 'forty')
def s10(t, d):
    night(V((SX - 44, 4, 6)), 1100.0)
    p = walk(MAX6, (SX - 54, 3.0, 0), (SX - 42, 3.0, 0), 3.6, t, 'happy', armL=-90, armR=-90)
    carry(MAX6, BOXC); BOXC.scale = (0.9, 0.6, 0.5)
    look(V(p) + V((3.0, -6.2, 3.8)), V(p) + V((0, 1.5, 2.4)), 46)
shot(10, s10, 'slept')
def s11(t, d):
    x = RX['princess']; night(V((x + 3.5, 10, 6)), 800.0)
    lie(MAX6, (x, 11.4, 1.7 + 0.5 * MAX6['s']), H_S, 'sleep', armL=-10, armR=-10); zzz((x, 15.0, 2.2), t)
    lk(V((x + 1.4, 5.6, 7.6)), V((x + 1.2, 6.4, 7.4)), V((x, 13.4, 2.0)), V((x, 13.4, 2.0)), 46, t, d)
shot(11, s11, 'princess')
def s12(t, d):
    night(V((BUNK_X + 4, 9, 8)), 900.0)
    lie(MAX6, (BUNK_X, 11.4, 6.15 + 0.5 * MAX6['s']), H_S, 'sleep', armL=-10, armR=-10); zzz((BUNK_X, 15.0, 6.6), t)
    lk(V((BUNK_X + 3.0, 6.0, 10.6)), V((BUNK_X + 2.6, 6.6, 10.4)), V((BUNK_X, 13.2, 6.6)), V((BUNK_X, 13.2, 6.6)), 46, t, d)
shot(12, s12, 'bunk')
def s13(t, d):
    night(V((RC + 3, 9, 6)), 900.0)
    sit(MAX6, (RC, 13.4, 2.3 - 1.3 * MAX6['s']), H_S, 'grin', armL=-80 + 12 * math.sin(t * 9), armR=-80 - 12 * math.sin(t * 9))
    lk(V((RC + 3.0, 5.0, 4.2)), V((RC + 2.5, 6.0, 4.0)), V((RC, 13.6, 2.8)), V((RC, 13.6, 2.8)), 46, t, d)
shot(13, s13, 'race')
# ---- 14-15 meatballs
def s14(t, d):
    stand(MAX6, (CAF, 13.4, 0.0), H_N, 'happy', armR=-100 + 10 * math.sin(t * 12), armL=-20)
    PLATE.location = V((CAF + 0.6, 15.2, 3.55))
    if t < d * 0.5: look(V((CAF - 3.0, 3.0, 5.2)), V((CAF, 17, 5.5)), 48)
    else: look(V((CAF - 5.0, 12.0, 5.0)), V((CAF, 13.6, 4.0)), 44)
shot(14, s14, 'food')
def s15(t, d):
    PX_ = V((CAF - 4.5, 11.8, 0)); PILE.location = PX_
    sit(MAX6, PX_ + V((0, 0, 5.2)), H_S, 'burp' if int(t * 3) % 2 else 'happy', armL=-120, armR=-60 + 20 * math.sin(t * 8))
    lk(V((CAF - 1.5, 0.0, 7.6)), V((CAF - 2.0, 1.6, 7.6)), PX_ + V((0, 0, 6.2)), PX_ + V((0, 0, 6.4)), 50, t, d)
shot(15, s15, 'tenk')
# ---- 16-22 workers, mannequin, price tag, almost bought
def s16(t, d):
    sit(MAX6, (SX + 2.6, 17.9, -0.1), H_S - 0.5, 'smug', look=0.3 * math.sin(t * 3))
    walk(STAFF[0], (SX - 5.0, 8.5, 0), (SX + 14, 8.5, 0), 3.2, t + 0.3, 'neutral')
    walk(STAFF[3], (SX - 9.0, 6.0, 0), (SX + 12, 6.0, 0), 3.2, t + 0.3, 'happy', ph=1.0)
    look(V((SX + 1.0, 0.5, 4.2)), V((SX + 1.8, 17.0, 3.4)), 44)
shot(16, s16, 'workers')
def s17(t, d):
    stand(MAX6, (KC + 1.6, 12.0, 0), H_S, 'neutral', armL=-90, armR=-90); stand(MANQ[0], (KC - 2.2, 12.6, 0), H_S, None, armL=-90, armR=-90)
    walk(STAFF[2], (KC + 6, 9.0, 0), (KC - 16, 9.0, 0), 3.4, t, 'happy')
    lk(V((KC + 0.6, 2.6, 4.4)), V((KC + 0.4, 3.4, 4.3)), V((KC, 12.4, 3.2)), V((KC, 12.4, 3.2)), 44, t, d)
shot(17, s17, 'froze')
def s18(t, d):
    stand(MAX6, (KC + 1.6, 12.0, 0), H_S, 'neutral', armL=-90, armR=-90); stand(MANQ[0], (KC - 2.2, 12.6, 0), H_S, None, armL=-90, armR=-90)
    stand(STAFF[2], (KC + 3.8, 11.0, 0), hto((KC + 3.8, 11.0), (KC + 1.6, 12.0)), 'skeptic', tilt=-10 + 6 * math.sin(t * 3), lean=6, armL=-10, armR=-10)
    lk(V((KC - 2.0, 1.5, 5.0)), V((KC - 1.7, 2.1, 4.9)), V((KC + 2.2, 11.6, 3.5)), V((KC + 2.2, 11.6, 3.5)), 40, t, d)
shot(18, s18, 'manq')
def tag_on(k): attach(TAG, k['hip'], (0.45, -0.56, 1.25), (0, 0, 0), 0.7)
def s19(t, d):
    stand(MAX6, (KC + 1.6, 12.0, 0), H_S, 'neutral', armL=-90, armR=-90)
    stand(LADY, (KC + 3.6, 11.2, 0), hto((KC + 3.6, 11.2), (KC + 1.6, 12)), 'happy', armR=-90 + 25 * smooth(clamp(t / 0.5)), armL=-10)
    if t > 0.45: tag_on(MAX6)
    lk(V((KC - 1.6, 1.0, 5.0)), V((KC - 1.3, 1.6, 4.9)), V((KC + 2.6, 11.6, 3.6)), V((KC + 2.6, 11.6, 3.6)), 42, t, d)
shot(19, s19, 'tag')
def s20(t, d):
    stand(MAX6, (KC + 1.6, 12.0, 0), H_S, 'worried', armL=-90, armR=-90); tag_on(MAX6)
    bpy.context.view_layer.update(); tp = MAX6['hip'].matrix_world @ V((0.45, -0.56, 1.25))
    lk(tp + V((0.5, -3.4, 1.0)), tp + V((0.4, -2.6, 0.8)), tp + V((0, 0, 0.5)), tp + V((0, 0, 0.5)), 36, t, d)
shot(20, s20, 'price')
BUYP = V((KC + 1.6, 11.0, 0))
def s21(t, d):
    up = smooth(clamp(t / 0.6)) * 1.4
    stand(MAX6, BUYP + V((0, 0, up)), H_S, 'neutral', armL=-90, armR=-90); tag_on(MAX6)
    stand(BUYD, BUYP + V((0, 1.6, 0)), H_S, 'happy', armL=-70, armR=-70)
    stand(BUYM, BUYP + V((-3.2, -0.6, 0)), H_E - 0.3, 'grin', armL=-110 + 30 * math.sin(t * 14), armR=-110 - 30 * math.sin(t * 14))
    stand(BUYK, BUYP + V((3.0, -1.4, 0)), H_W + 0.3, 'grin', armR=-95)
    CART.location = BUYP + V((-2.0, -4.6, 0)); CART.rotation_euler = (0, 0, 0)
    lk(V((KC - 1.8, 3.0, 5.0)), V((KC - 1.4, 3.8, 4.9)), BUYP + V((0, 0, 3.6)), BUYP + V((0, 0, 3.6)), 48, t, d)
shot(21, s21, 'buyers')
def s22(t, d):
    sn = clamp((t - 0.3) / 0.5)
    if t < 0.75:
        stand(MAX6, BUYP + V((0, 0, 1.4)), H_S, 'skeptic' if t < 0.3 else 'burp', armL=-90, armR=-90, tilt=(-14 if t < 0.3 else 18)); tag_on(MAX6)
    else:
        walk(MAX6, BUYP + V((0, -1.0, 0)), BUYP + V((12, -6, 0)), 9.0, t - 0.75, 'grin'); tag_on(MAX6)
    jb = 0.9 * smooth(sn)
    stand(BUYD, BUYP + V((0, 1.6 + jb, 0)), H_S, 'shock' if sn > 0 else 'happy', armL=-160 * smooth(sn) - 70 * (1 - smooth(sn)), armR=-160 * smooth(sn) - 70 * (1 - smooth(sn)), lean=-12 * sn)
    stand(BUYM, BUYP + V((-3.2 - jb, -0.6, 0)), H_E - 0.3, 'shock' if sn > 0 else 'grin', armL=-150, armR=-150, lean=-10 * sn)
    stand(BUYK, BUYP + V((3.0 + jb, -1.4, 0)), H_W + 0.3, 'shock' if sn > 0 else 'grin', armR=-150, armL=-150)
    CART.location = BUYP + V((-2.0, -4.6, 0)); CART.rotation_euler = (0, 0, 0)
    if 0 < sn < 1:
        bpy.context.view_layer.update(); hp = headw(MAX6)
        for k, o in enumerate(SNZ):
            a = k * 0.45 - 3.0; r_ = 0.6 + 4.0 * sn * (0.6 + 0.4 * ((k * 0.37) % 1)); o.location = hp + V((r_ * math.sin(a) * 0.6, -r_, -0.3 + 0.8 * math.cos(a)))
    lk(V((KC - 2.4, 2.4, 5.0)), V((KC - 2.0, 2.0, 5.0)), BUYP + V((0.5, 0, 3.4)), BUYP + V((1.5, 0, 3.4)), 50, t, d)
shot(22, s22, 'sneeze')
# ---- 23-27 year five: my own apartment
def s23(t, d):
    walk(MAX11, (MC - 5, 2.0, 0), (MC - 1.0, 10.0, 0), 3.0, t, 'grin', armL=-90, armR=-90); carry(MAX11)
    lk(V((MC + 1.0, -4.0, 6.4)), V((MC + 0.6, -2.6, 6.2)), V((MC - 1.5, 9, 4.0)), V((MC - 1.5, 9, 4.0)), 54, t, d)
shot(23, s23, 'y5')
def s24(t, d):
    stand(MAX11, (KC - 1.2, 12.6, 0), H_S + 0.3, 'grin', armR=-150 + 10 * math.sin(t * 8), armL=-30)
    lk(V((KC - 3.0, -1.0, 6.0)), V((KC - 2.6, 0.0, 6.0)), V((KC - 0.5, 10, 6.4)), V((KC - 0.5, 10, 6.6)), 50, t, d)
shot(24, s24, 'kitchen')
def s25(t, d):
    sit(MAX11, (BC + 3.6, 16.8, 1.8 - 1.3 * MAX11['s']), H_S, 'smug', armR=-150, armL=-40)
    lk(V((BC + 1.2, 1.5, 7.0)), V((BC + 1.4, 2.5, 6.8)), V((BC + 2.4, 11, 6.2)), V((BC + 2.4, 11, 6.2)), 50, t, d)
shot(25, s25, 'bath')
def s26(t, d):
    lk(V((MC + 1.8, 15.0, 3.9)), V((MC + 1.6, 14.0, 3.7)), V((MC + 1.0, 10.0, 3.4)), V((MC + 1.0, 10.0, 3.4)), 40, t, d)
shot(26, s26, 'tv')
def s27(t, d):
    sit(MAX11, (MC + 1.0, 15.4, SOFA_TOP - 1.3 * MAX11['s']), H_S, 'happy', armR=-60 - 30 * abs(math.sin(t * 6)), armL=-40)
    in_hand(POP, MAX11, 'L', local=(0.3, -0.6, -1.6), rot=(math.radians(50), 0, 0))
    lk(V((MC + 4.2, 10.4, 4.6)), V((MC + 3.8, 10.8, 4.5)), V((MC + 1.0, 15.4, 3.0)), V((MC + 1.0, 15.4, 3.0)), 44, t, d)
shot(27, s27, 'watched')
# ---- 28-31 year eight: knows every shelf, helps customers, gets a vest
def s28(t, d):
    walk(MAX14, (SX - 46, 30.5, 0), (SX - 34, 30.5, 0), 3.0, t, 'smug', armL=-20 * math.sin(t * 13.8), armR=20 * math.sin(t * 13.8))
    cam_on(MAX14, 7.0, 46, yaw=35, dz=0.6, tdz=-0.6, t=t, d=d)
shot(28, s28, 'y8')
LOSTP = V((SX - 30, 0.0, 0))
def s29(t, d):
    stand(CUST[2], LOSTP, H_S + 0.5 * math.sin(t * 2), 'worried', armL=-10, armR=-10, look=0.5 * math.sin(t * 3))
    stand(CUST[3], LOSTP + V((-3.0, 1.0, 0)), H_S - 0.4, 'worried', armL=-30, armR=-30)
    QM.location = LOSTP + V((0, 0, 7.4 + 0.2 * math.sin(t * 6)))
    stand(MAX14, LOSTP + V((4.2, -1.6, 0)), hto(LOSTP + V((4.2, -1.6, 0)), LOSTP), 'grin', armR=-90, sideR=40 * smooth(t / 0.5))
    lk(V((SX - 28.0, -10.0, 4.8)), V((SX - 27.6, -9.0, 4.7)), LOSTP + V((1.5, 0, 3.6)), LOSTP + V((1.5, 0, 3.6)), 48, t, d)
shot(29, s29, 'lost')
def s30(t, d):
    stand(MAX14, LOSTP + V((4.2, -1.6, 0)), hto(LOSTP + V((4.2, -1.6, 0)), LOSTP), 'grin', armR=-150 + 20 * math.sin(t * 12))
    walk(CUST[2], LOSTP, LOSTP + V((-10, 1.5, 0)), 2.6, t, 'happy'); walk(CUST[3], LOSTP + V((-3, 1, 0)), LOSTP + V((-13, 2, 0)), 2.6, t, 'happy', ph=1.0)
    cam_on(MAX14, 6.0, 42, yaw=-30, dz=0.3, tdz=-0.3, t=t, d=d)
shot(30, s30, 'nobody')
def s31(t, d):
    mp = LOSTP + V((4.2, 2.0, 0)); bp = LOSTP + V((4.6, -1.8, 0))
    stand(MAX14, mp, hto(mp, bp), 'stars' if t > 0.5 else 'shock', armR=-80 if t > 0.5 else -10, armL=-80 if t > 0.5 else -10)
    stand(BOSS, bp, hto(bp, mp), 'smile', armR=-80 if t <= 0.5 else -10)
    if t <= 0.5: in_hand(VEST, BOSS, 'R', local=(0, -0.2, -2.1), rot=(math.radians(90), 0, 0))
    else: carry(MAX14, VEST)
    look((mp + bp) / 2 + V((11.0, 0.4, 5.2)), (mp + bp) / 2 + V((0, 0, 3.2)), 46)
shot(31, s31, 'vest')
# ---- 32-33 year ten: employee of the month
EOP = V((SX + 12, -27.5, 0))
def s32(t, d):
    stand(MAXV, EOP, H_N, 'grin', armL=-165, armR=-165, sideL=15, sideR=15)
    for k, st in enumerate(STAFF[:4]):
        p = EOP + V(([-5.5, -3.0, 3.0, 5.5][k], -0.8 - 0.6 * (k % 2), 0))
        stand(st, p, hto(p, EOP), 'happy', armL=-100 + 20 * math.sin(t * 16 + k), armR=-100 - 20 * math.sin(t * 16 + k))
    conf(EOP + V((0, 0, 0)), t, 30, 6.0, 12.0)
    lk(V((SX + 12.3, -19.8, 6.0)), V((SX + 12.2, -20.4, 5.9)), V((SX + 12, -30, 4.4)), V((SX + 12, -30, 4.4)), 56, t, d)
shot(32, s32, 'y10')
def s33(t, d):
    lk(V((SX + 12.2, -25.8, 6.2)), V((SX + 12.1, -27.0, 6.1)), V((SX + 12, -31.6, 6.0)), V((SX + 12, -31.6, 6.0)), 40, t, d)
shot(33, s33, 'photo')
# ---- 34-40 the family walks in
FAMP = [V((SX - 1.8, -25.4, 0)), V((SX + 1.8, -25.6, 0)), V((SX + 0.0, -24.4, 0))]
MAXE = V((SX + 6.0, -23.0, 0))
def fam_stand(face='neutral', look_at=None):
    la = look_at or MAXE
    stand(MOMOLD, FAMP[0], hto(FAMP[0], la), face, armR=-20); stand(DADB, FAMP[1], hto(FAMP[1], la), face, armL=-10)
    stand(BRO, FAMP[2], hto(FAMP[2], la), 'smile' if face == 'neutral' else face, armL=-20)
def s34(t, d):
    u = smooth(clamp(t / 0.6)); DOORL.location = (SX - 3 - 5.6 * u, -32, 4); DOORR.location = (SX + 3 + 5.6 * u, -32, 4)
    for k, (kd, ph) in enumerate([(MOMOLD, 0.0), (DADB, 0.8), (BRO, 1.6)]):
        walk(kd, FAMP[k] + V((0, -16, 0)), FAMP[k], 4.2, max(0.0, t - 0.4), 'neutral', ph=ph)
    stand(MAXV, MAXE, hto(MAXE, FAMP[2]), 'smile', armL=-10, armR=-10)
    look(V((SX + 3.2, -14.0, 4.6)), V((SX + 0.0, -30.0, 4.0)), 50)
shot(34, s34, 'oneday')
def s35(t, d):
    fam_stand(); stand(MAXV, MAXE, hto(MAXE, FAMP[2]), 'shock', armL=-10, armR=-10)
    cam_on(MAXV, 4.4, 40, yaw=15, dz=0.2, tdz=0.0, t=t, d=d, amt=0.15)
shot(35, s35, 'myfam')
def s36(t, d):
    fam_stand(); stand(MAXV, MAXE, hto(MAXE, FAMP[2]), 'shock')
    cam_on(MOMOLD, 4.2, 40, yaw=-12, dz=0.2, t=t, d=d, amt=0.08)
shot(36, s36, 'older')
def s37(t, d):
    fam_stand('happy'); stand(MAXV, MAXE, hto(MAXE, FAMP[2]), 'shock')
    bpy.context.view_layer.update(); hp = headw(DADB)
    GLINT.location = hp + V((0.35, -0.3, 1.0)); g = 0.2 + 0.3 * abs(math.sin(t * 9)); GLINT.scale = (g, g, g); GLINT.rotation_euler = (0, t * 3, 0)
    cam_on(DADB, 4.2, 40, yaw=15, dz=0.9, tdz=0.3, t=t, d=d, amt=0.08)
shot(37, s37, 'bald')
def s38(t, d):
    fam_stand(); stand(MAXV, MAXE, hto(MAXE, FAMP[2]), 'shock')
    stand(MOMOLD, FAMP[0], hto(FAMP[0], MAXE), 'neutral', armR=-20, sideR=25)
    lk(V((SX + 1.8, -19.9, 4.4)), V((SX + 1.4, -20.3, 4.2)), V((SX + 0.1, -24.4, 3.0)), V((SX + 0.1, -24.4, 3.0)), 44, t, d)
shot(38, s38, 'kidnew')
def s39(t, d):
    fam_stand(); stand(BRO, FAMP[2], hto(FAMP[2], MAXE), 'happy', armL=-20, armR=-150 + 15 * math.sin(t * 10))
    lk(V((SX + 1.0, -21.0, 3.7)), V((SX + 0.8, -21.4, 3.6)), V((SX, -24.4, 3.1)), V((SX, -24.4, 3.1)), 40, t, d)
shot(39, s39, 'brother')
def s40(t, d):
    fam_stand(); stand(MAXV, MAXE, hto(MAXE, FAMP[2]), 'worried')
    bpy.context.view_layer.update(); hm = headw(MAXV); c = (FAMP[0] + FAMP[1]) / 2 + V((0, 0, 4.8))
    dv = (hm - c); dv.z = 0; dv.normalize()
    pp = V((-dv.y, dv.x, 0))
    lk(hm + dv * 5.0 + pp * 2.2 + V((0, 0, 1.0)), hm + dv * 4.6 + pp * 2.1 + V((0, 0, 0.9)), c, c, 46, t, d)
shot(40, s40, 'recog')
def s41(t, d):
    fam_stand(); stand(MAXV, MAXE, hto(MAXE, FAMP[2]), 'grin', armL=-40, armR=-40, sideL=55 * smooth(t / 0.4), sideR=55 * smooth(t / 0.4))
    cam_on(MAXV, 5.0, 42, yaw=-15, dz=0.2, t=t, d=d, amt=0.06)
shot(41, s41, 'smiled')
def s42(t, d):
    mp = V((SX + 4.6, 12.0, 0)); stand(MAXV, mp, H_S - 0.5, 'grin', armL=-10, armR=-80, sideR=-30)
    for k, kd in enumerate([MOMOLD, DADB, BRO]):
        p = V((SX - 2.6 + 2.6 * k, 6.0 - 0.8 * (k == 1), 0)); stand(kd, p, H_N + 0.2 * (k - 1), 'neutral')
    lk(V((SX + 1.6, -3.0, 9.0)), V((SX + 1.7, -2.4, 8.8)), V((SX + 2.4, 11.0, 2.6)), V((SX + 2.4, 11.0, 2.6)), 50, t, d)
shot(42, s42, 'perfect')
def s43(t, d):
    lk(V((SX, 5.5, 3.6)), V((SX, 8.0, 3.4)), V((SX, 15.6, 2.4)), V((SX, 15.6, 2.4)), 44, t, d)
shot(43, s43, 'same')
def s44(t, d): s04(t, d, MOMOLD, BRO)
shot(44, s44, 'sat')
def s45(t, d): s06(t, d, MOMOLD, DADB, BRO)
shot(45, s45, 'walked')
def s46(t, d):
    on_sofa(BROV, 0.0, 'stars', armL=-30, armR=-30)
    stand(MAXV, (SX + 2.4, 13.0, 0), hto((SX + 2.4, 13.0), (SX, 15.0)), 'grin', armR=-70, armL=-20)
    lk(V((SX - 2.6, 7.0, 4.6)), V((SX - 2.2, 7.8, 4.5)), V((SX + 0.9, 14.4, 3.0)), V((SX + 0.9, 14.4, 3.0)), 44, t, d)
shot(46, s46, 'vestbro')
def s47(t, d):
    on_sofa(MAXV, 1.5, 'grin', armL=-30, armR=-150 + 20 * math.sin(t * 8)); on_sofa(BROV, -1.5, 'grin', armL=-150 - 20 * math.sin(t * 8), armR=-30)
    u = smooth(clamp(t / d))
    look(vlerp(V((SX + 0.5, 5.0, 4.2)), V((SX + 0.5, -10.0, 8.0)), u), V((SX, 15.0, 2.6)), 46)
shot(47, s47, 'cta')
