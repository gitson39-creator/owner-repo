# ---------------------------------------------------------------- SHOTS (cut on word onsets from work/cues.json; plan.txt)
def W(k, n): return at(n, k - 1)
V = Vector
H_N = math.pi; H_S = 0.0; H_E = math.pi / 2; H_W = -math.pi / 2
def mix(a, b, k): return a + (b - a) * clamp(k)
WINA = V((WA[0], 1.5, Z2)); WINB = V((WB[0], 1.5, Z2))
WCA = V((WA[0], 0, WA[1] + 0.2)); WCB = V((WB[0], 0, WB[1] + 0.2))
def at_win(k, face, s=None, side='A', **kw):
    if s: k['root'].scale = (s, s, s)
    stand(k, WINA if side == 'A' else WINB, H_S, face, armL=kw.pop('armL', -62), armR=kw.pop('armR', -62), **kw)
    if s: k['root'].scale = (s, s, s)
def inside(): ROOF_A.location = HIDE
def ext_win(t, d, z0=-15.0, z1=-10.5, dz=-1.6, x=0.0, fov=40, side='A'):
    c = WCA if side == 'A' else WCB; u = clamp(t / max(d, 1e-3))
    look(c + V((x, mix(z0, z1, u), dz)), c + V((0, 0, 0.1)), fov)
def string_between(a, b):
    a, b = V(a), V(b); m = (a + b) / 2; dv = b - a; L = dv.length
    STRING.location = m; STRING.scale = (L, 1, 1); STRING.rotation_euler = (0, -math.atan2(dv.z, math.hypot(dv.x, dv.y)), math.atan2(dv.y, dv.x))
def hearts(c, t, n=6, r=2.0):
    for k, o in enumerate(HEARTS[:n]):
        f = (t * 0.7 + k / n) % 1.0; o.location = V(c) + V((r * math.sin(k * 2.1 + t), -0.8, -1.0 + 3.5 * f)); s_ = 0.35 * math.sin(math.pi * f) + 0.05; o.scale = (s_, s_ * 0.6, s_)
LIV = V((LX - 6.6, -7.4, 0))
# ---- 1 window: grounded for 100 years
def s01(t, d):
    at_win(LEO, 'cry', armL=-70, armR=-70, tilt=6 + 3 * math.sin(t * 9)); ext_win(t, d, -19, -12, -1.8)
shot(1, s01, 'win_sad')
# ---- 2-5 living room: the last cookie, mom
def s02(t, d):
    k = clamp((t - W(2, 6)) / 0.5); JAR.location = V((LX - 6.6, -4.5, 2.6))
    stand(LEO, LIV, 0.25, 'burp' if t > W(2, 6) + 0.3 else 'happy', armR=-118 - 8 * math.sin(t * 18), armL=-20)
    in_hand(COOKIE, LEO, 'R', local=(0, -0.8, -1.9), rot=(math.radians(-90), 0, 0)); COOKIE.scale = (1 - 0.6 * k,) * 3
    cam_on(LEO, 8.5, 40, yaw=18, dz=0.4, tdz=-0.6, t=t, d=d, amt=0.06)
shot(2, s02, 'cookie')
MOMP = V((LX - 2.6, -9.6, 0))
def s03(t, d):
    stand(LEO, LIV, hto(LIV, MOMP), 'shock'); stand(MOM, MOMP, hto(MOMP, LIV), 'angry', armR=-90, armL=-10)
    cam_on(MOM, 8.0, 42, yaw=-28, dz=0.4, tdz=-0.8, t=t, d=d, amt=0.08)
shot(3, s03, 'mom_point')
def s04(t, d):
    stand(MOM, MOMP, hto(MOMP, LIV), 'angry', armR=-165 + 6 * math.sin(t * 16), armL=-10, tilt=-4)
    cam_on(MOM, 5.6, 40, yaw=12, dz=0.2, tdz=0.2, t=t, d=d, amt=0.1)
shot(4, s04, 'mom_110')
def s05(t, d):
    stand(LEO, LIV, hto(LIV, MOMP), 'grin', armL=-20, armR=-160 if t < 0.5 else -20, tilt=-8 + 6 * math.sin(t * 22), roll=4 * math.sin(t * 22))
    cam_on(LEO, 6.5, 40, yaw=10, dz=0.3, tdz=-0.2, t=t, d=d, amt=0.06)
shot(5, s05, 'laugh')
# ---- 6 bedroom door: locks
LKP = [V((GF - 15.25, 4.2, Z2 + 3.6)), V((GF - 15.25, 5.3, Z2 + 2.6)), V((GF - 15.25, 4.6, Z2 + 1.7))]
def s06(t, d):
    inside(); stand(LEO, (GF - 10.5, 4.8, Z2), H_W + 0.5, 'shock' if t > W(6, 2) else 'smile', armL=-20, armR=-20)
    for k, o in enumerate(LOCKS):
        tk = W(6, 2) + 0.15 * k
        if t > tk: o.location = LKP[k]; o.rotation_euler = (0, 0, math.pi / 2); sc = max(1.0, 1.8 - (t - tk) / 0.09 * 0.8); o.scale = (sc,) * 3
    if t > W(6, 2) + 0.45: CHAIN.location = V((GF - 15.2, 5.0, Z2 + 3.1)); CHAIN.rotation_euler = (0, 0, 0)
    lk(V((GF - 9.0, 0.8, Z2 + 5.0)), V((GF - 10.2, 1.8, Z2 + 4.6)), V((GF - 15.2, 5.2, Z2 + 2.8)), V((GF - 15.2, 5.0, Z2 + 2.8)), 46, t, d)
shot(6, s06, 'lock')
# ---- 7-10 years go by at the window
def s07(t, d):
    at_win(LEO, 'worried'); ext_win(t, d, -11.5, -10.5, -1.4)
shot(7, s07, 'day1')
def s08(t, d):
    inside(); at_win(LEO, 'cry', armL=-70, armR=-70)
    pts = [V((GF - 10, -12, 0)), V((GF - 3, -14, 0)), V((GF - 7, -18, 0))]
    for k, kd in enumerate(KIDS[:3]):
        j = abs(math.sin(t * 6 + k)) * 0.8
        stand(kd, pts[k] + V((0, 0, j)), hto(pts[k], V((GF - 6.5, -15, 0))), 'grin', armL=-150 if k == 1 else -40, armR=-150 if k != 1 else -40)
    u = (t * 0.9) % 1.0; a_, b_ = pts[int(t * 0.9) % 3], pts[(int(t * 0.9) + 1) % 3]; BALL.location = a_.lerp(b_, u) + V((0, 0, 4.5 + 4 * math.sin(math.pi * u)))
    lk(V((GF - 2.6, 7.6, Z2 + 5.4)), V((GF - 3.0, 6.4, Z2 + 5.2)), V((GF - 7.2, -15, 3.0)), V((GF - 7.2, -15, 3.2)), 44, t, d)
shot(8, s08, 'friends')
def s09(t, d):
    at_win(LEOPJ, 'cry', s=1.05)
    for k, kd in enumerate(KIDS[:4]):
        p = walk(kd, (GF - 16 + 3.2 * k, -27.4 + 0.8 * (k % 2), 0.36), (GF + 20, -27.4 + 0.8 * (k % 2), 0.36), 3.0, t, 'happy', ph=k)
        kd['root'].scale = (1.15,) * 3
        h = kd['root'].rotation_euler.z; PACKS[k].location = V(kd['root'].location) - fvec(h) * 0.95 * 1.15 + V((0, 0, 3.0 * 1.15)); PACKS[k].rotation_euler = (0, 0, h)
    lk(V((GF + 10, -42, 4.4)), V((GF + 8, -40, 4.8)), V((GF - 6, -24, 5.5)), V((GF - 6, -20, 6.5)), 42, t, d)
shot(9, s09, 'hs')
def s10(t, d):
    at_win(LEOPJ, 'sleep' if t < d * 0.5 else 'skeptic', s=1.1, armR=-150 if t < d * 0.5 else -62, armL=-62); ext_win(t, d, -10.5, -9.2, -1.0)
shot(10, s10, 'pj')
# ---- 11-12 pizza under the door
def s11(t, d):
    inside(); u = smooth(clamp((t - 0.2) / 0.8))
    PIZZA.location = V((GF - 16.2 + 3.0 * u, 5.0, Z2 + 0.06)); PIZZA.rotation_euler = (math.radians(-90), 0, t * 0.5)
    stand(LEOPJ, (GF - 12.0, 2.2, Z2), H_W + 0.5, 'shock' if u > 0.6 else 'skeptic'); LEOPJ['root'].scale = (1.1,) * 3
    lk(V((GF - 7.0, 5.8, Z2 + 4.2)), V((GF - 7.6, 5.6, Z2 + 3.8)), V((GF - 14.0, 4.0, Z2 + 1.4)), V((GF - 13.6, 4.2, Z2 + 1.0)), 46, t, d)
shot(11, s11, 'pizza')
def s12(t, d):
    inside(); stand(LEOPJ, (GF - 7.5, 4.0, Z2), H_N - 0.3, 'skeptic', armR=-120, armL=-20); LEOPJ['root'].scale = (1.1,) * 3
    in_hand(PIZZA, LEOPJ, 'R', local=(0, -0.9, -2.6), rot=(0, math.radians(8 * math.sin(t * 10)), math.radians(90)))
    cam_on(LEOPJ, 7.4, 46, yaw=-20, dz=0.0, tdz=-1.6, t=t, d=d, amt=0.05)
shot(12, s12, 'flat')
# ---- 13-15 job: lemonade stand
def s13(t, d):
    inside(); stand(LEOPJ, (GF - 7, 3.6, Z2), H_N, 'worried', armR=-150, armL=-30, tilt=8, roll=-6); LEOPJ['root'].scale = (1.15,) * 3
    cam_on(LEOPJ, 6.6, 42, yaw=15, dz=0.3, tdz=-0.4, t=t, d=d, amt=0.06)
shot(13, s13, 'job')
def lemon_on():
    LEMSIGN.location = V((WA[0], -0.85, Z2 + 0.25)); LEMSIGN.rotation_euler = (0, 0, 0)
def s14(t, d):
    lemon_on(); at_win(LEOPJ, 'grin', s=1.15, armR=-95, armL=-62); in_hand(PITCHER, LEOPJ, 'R', local=(0, -0.9, -1.9), rot=(0, 0, 0))
    k = back(clamp(t / 0.3)); LEMSIGN.scale = (k, k, k)
    ext_win(t, d, -22, -15, -3.0, fov=42)
shot(14, s14, 'lemon')
LAD0 = V((WA[0] - 3.9, -3.6, 0)); LAD_T = math.radians(-15)
def ladder_at(base):
    LADDER.location = base; LADDER.rotation_euler = (LAD_T, 0, 0)
def on_ladder(base, z): return V(base) + V((0, -z * math.tan(LAD_T), z))
def s15(t, d):
    lemon_on(); ladder_at(LAD0); at_win(LEOPJ, 'happy', s=1.15, armR=-95); in_hand(PITCHER, LEOPJ, 'R', local=(0, -0.9, -1.9), rot=(0, 0, 0))
    p = on_ladder(LAD0, 5.6) + V((0, -1.0, 0)); stand(MAIL, p, -0.35, 'happy' if t > 0.5 else 'smile', armR=-160 if t > 0.4 else -90, armL=-90)
    in_hand(CUPS[2], MAIL, 'R', local=(0, -0.7, -1.9), rot=(0, 0, 0))
    lk(V((WA[0] - 1.0, -17, 9.0)), V((WA[0] - 1.6, -13.5, 9.6)), V((WA[0] - 2.0, 0, 10.0)), V((WA[0] - 2.2, 0, 10.2)), 42, t, d)
shot(15, s15, 'mailman')
# ---- 16-19 the girl next door, cups, wedding, priest
OBL0 = V((GF - 21, -9, 11.6)); OBL1 = V((GF - 18, -7.5, 11.4))
def s16(t, d):
    at_win(LEOPJ, 'hearts', s=1.15); at_win(GIRL, 'smile' if t < d * 0.4 else 'hearts', side='B', armR=-150 + 20 * math.sin(t * 12) if t < d * 0.6 else -62)
    hearts(V((WA[0] + 1, -1.0, WA[1])), t, 4, 1.4); hearts(V((WB[0], -1.0, WB[1])), t + 0.3, 8, 1.4) if False else None
    lk(OBL0, OBL1, V((GF + 1, 0, 10.4)), V((GF + 2, 0, 10.4)), 40, t, d)
shot(16, s16, 'love')
def cups_on(boy, girl):
    in_hand(CUPS[0], boy, 'R', local=(0, -0.3, -2.0), rot=(0, math.radians(90), 0)); in_hand(CUPS[1], girl, 'L', local=(0, -0.3, -2.0), rot=(0, math.radians(-90), 0))
    string_between(CUPS[0].location, CUPS[1].location)
def s17(t, d):
    at_win(LEOPJ, 'happy', s=1.15, armR=-30, sideR=80, armL=-62); at_win(GIRL, 'grin', side='B', armL=-30, sideL=80, armR=-62)
    cups_on(LEOPJ, GIRL)
    u = clamp(t / d); look(V((GF, -24 + 3 * u, 10.8)), V((GF, 0, 10.6)), 44)
shot(17, s17, 'cups')
def s18(t, d):
    at_win(LEOTUX, 'hearts', armR=-30, sideR=80); at_win(BRIDE, 'hearts', side='B', armL=-30, sideL=80)
    cups_on(LEOTUX, BRIDE); attach(VEIL, BRIDE['neck'], (0, 0.45, HZ + 0.45), (math.radians(-20), 0, 0))
    u = smooth(clamp(t / (d * 0.8))); a, b = CUPS[0].location.copy(), CUPS[1].location.copy(); RING.location = a.lerp(b, u) + V((0, 0, -0.25)); RING.rotation_euler = (math.radians(90), 0, t * 4)
    hearts(RING.location + V((0, 0, -0.5)), t, 6, 1.0)
    lk(V((GF, -20, 10.6)), V((GF, -18, 10.6)), V((GF, 0, 10.6)), V((GF, 0, 10.6)), 44, t, d)
shot(18, s18, 'married')
LADP = V((GF + 1.5, -3.6, 0))
def s19(t, d):
    at_win(LEOTUX, 'happy'); at_win(BRIDE, 'happy', side='B'); attach(VEIL, BRIDE['neck'], (0, 0.45, HZ + 0.45), (math.radians(-20), 0, 0))
    ladder_at(LADP); stand(PRIEST, on_ladder(LADP, 5.6) + V((0, -1.0, 0)), 0.0, 'smile', armL=-95, armR=-95 + 20 * math.sin(t * 6))
    in_hand(BOOKP, PRIEST, 'L', local=(0.6, -0.8, -1.9), rot=(0, 0, 0))
    lk(V((GF + 1.5, -22, 8.5)), V((GF + 1.5, -18, 9.0)), V((GF + 1.5, 0, 9.4)), V((GF + 1.5, 0, 9.6)), 46, t, d)
shot(19, s19, 'priest')
def s20(t, d):
    at_win(LEOTUX, 'worried'); stand(MOM, (WA[0] + 1, -9.0, 0), H_N + 0.15, 'angry', armL=-150 + 10 * math.sin(t * 14), armR=-150 - 10 * math.sin(t * 14), tilt=-18)
    lk(V((WA[0] + 4.0, -18.5, 4.2)), V((WA[0] + 3.4, -16.5, 4.4)), V((WA[0] + 0.5, 0, 8.6)), V((WA[0] + 0.5, 0, 8.8)), 42, t, d)
shot(20, s20, 'still_gr')
# ---- 21-23 the baby
CRIBP = V((GF - 4.0, 7.0, Z2))
def s21(t, d):
    inside(); CRIB.location = CRIBP; lie(BABY, CRIBP + V((0, 0, 2.0)), H_S + math.pi / 2, 'smile', armL=-120 + 20 * math.sin(t * 9), armR=-60)
    stand(LEOTUX, CRIBP + V((-3.2, 0.6, 0)), H_E + 0.4, 'hearts'); stand(BRIDE, CRIBP + V((3.2, 0.8, 0)), H_W - 0.4, 'hearts')
    lk(V((GF - 4.0, 1.0, Z2 + 6.4)), V((GF - 4.0, 1.6, Z2 + 6.0)), CRIBP + V((0, 0, 2.4)), CRIBP + V((0, 0, 2.4)), 64, t, d)
shot(21, s21, 'baby')
def s22(t, d):
    inside(); SCRIB.location = PROP_HOME['Scribble'][0]; k = clamp(t / 0.8); SCRIB.scale = (max(0.05, k), 1, max(0.05, k))
    stand(BABY, (GF - 7.5, 12.4, Z2), H_N, 'evil', armR=-150 + 40 * math.sin(t * 14), armL=-30, look=0.0)
    in_hand(CRAYON, BABY, 'R', local=(0, -0.6, -1.9), rot=(math.radians(-90), 0, 0))
    lk(V((GF - 6.0, 6.0, Z2 + 3.0)), V((GF - 6.5, 7.0, Z2 + 2.8)), V((GF - 7.5, 13.0, Z2 + 2.2)), V((GF - 7.5, 13.0, Z2 + 2.2)), 44, t, d)
shot(22, s22, 'drew')
def s23(t, d):
    inside(); SCRIB.location = PROP_HOME['Scribble'][0]
    sit(BABY, (GF - 7.5, 12.0, Z2 + 0.1), H_S - 0.5, 'cry', armL=-30, armR=-30)
    stand(LEOTUX, (GF - 9.8, 8.6, Z2), hto((GF - 9.8, 8.6), (GF - 7.5, 12.0)), 'angry', armR=-150 + 15 * math.sin(t * 16), armL=-20)
    lk(V((GF - 3.8, 3.2, Z2 + 5.0)), V((GF - 4.2, 4.0, Z2 + 4.8)), V((GF - 8.4, 10.6, Z2 + 2.4)), V((GF - 8.4, 10.6, Z2 + 2.2)), 50, t, d)
shot(23, s23, 'baby_gr')
# ---- 24-28 year fifty: beard, dogs, president, letter
def s24(t, d):
    at_win(LEO50, 'skeptic', armR=-145 + 8 * math.sin(t * 8), armL=-62); ext_win(t, d, -12.5, -10.5, -1.2)
shot(24, s24, 'beard')
DOGP = V((GF - 7, -11, 0))
def s25(t, d):
    at_win(LEO50, 'smile')
    dpose(DOG, DOGP, 0.15, 'sit', t, jaw=20)
    for k, pg in enumerate(PUPS):
        a = -1.2 + k * 0.6; p = DOGP + V((5.0 * math.sin(a), -3.5 - 1.5 * math.cos(a) * 0 - (k % 2), 0))
        dpose(pg, p, 0.5 * math.sin(t * 3 + k), 'run' if k >= 3 else 'sit', t * (1.3 + 0.1 * k), jaw=24)
    lk(V((GF - 6, -26, 3.2)), V((GF - 6.2, -23, 3.0)), V((GF - 7, -10, 2.4)), V((GF - 7, -10, 2.6)), 42, t, d)
shot(25, s25, 'dogs')
def s26(t, d):
    PODIUM.location = V((PX, 4.0, 0.8)); stand(PRES, (PX, 5.6, 0.8), H_S, 'grin', armR=-160 + 25 * math.sin(t * 9), armL=-20)
    lk(V((PX + 3, -16, 5.2)), V((PX + 2, -13, 5.6)), V((PX, 5, 5.6)), V((PX, 5, 6.0)), 42, t, d)
shot(26, s26, 'pres')
shot(27, None, 'ui_letter', ui=True)
def s28(t, d):
    stand(MOMOLD, MAILBOX + V((-2.6, -0.8, 0)), H_E + 0.3, 'angry', armR=-100, armL=-10)
    LETTER.location = MAILBOX + V((0.0, -1.1, 4.0)); LETTER.rotation_euler = (0, 0, 0); LETTER.scale = (0.7, 0.7, 0.7)
    if t > 0.25:
        STAMP.location = MAILBOX + V((0.0, -1.25, 4.0)); sc = max(0.7, 1.4 - (t - 0.25) / 0.09 * 0.7) * 0.75; STAMP.scale = (sc, sc, sc); STAMP.rotation_euler = (0, math.radians(-12), 0)
    look(MAILBOX + V((1.2, -8.5, 4.6)), MAILBOX + V((-0.9, -0.8, 3.8)), 44)
shot(28, s28, 'sent_back')
# ---- 29-32 year ninety/hundred: town, cake, alarm, news
CAKEP = V((WA[0], -9.0, 0))
TOWN = [V((GF - 16 + 2.8 * (k % 6) + 1.2 * (k // 6), -13.5 - 3.2 * (k // 6), 0)) for k in range(12)]
def town(t, face='grin', cheer=True):
    for k, kd in enumerate(KIDS):
        j = abs(math.sin(t * 7 + k)) * 0.6 if cheer else 0
        stand(kd, TOWN[k] + V((0, 0, j)), hto(TOWN[k], V((WA[0], 0, 0))), face, armL=-160 if cheer else -20, armR=-160 if cheer else -20)
def s29(t, d):
    at_win(LEO110, 'stars'); town(t); CAKE.location = CAKEP; CAKE.scale = (1.3,) * 3
    u = clamp(t / d); look(V((WA[0] + 2, mix(-46, -38, u), 9.0)), V((WA[0], -4, 7.0)), 44)
shot(29, s29, 'town')
def s30(t, d):
    at_win(LEO110, 'shock'); town(t, 'shock', cheer=False); CAKE.location = CAKEP; CAKE.scale = (1.3,) * 3
    on = int(t * 6) % 2 == 0; ALARM_E.default_value = 8.0 if on else 0.5; ALARML.data.energy = 6000.0 if on else 0.0
    for k, o in enumerate(SMOKE):
        f = (t * 0.8 + k / 10) % 1.0; o.location = CAKEP + V((1.5 * math.sin(k * 1.7), 1.0 * math.cos(k), 6.5 + 7 * f)); s_ = 1.0 + 2.0 * f; o.scale = (s_, s_, s_)
    u = clamp(t / d); look(V((WA[0] + 5, -28, 7.5)), V((WA[0] + 1, -2, mix(8.0, 10.5, u))), 46)
shot(30, s30, 'alarm')
def s31(t, d):
    at_win(LEO110, 'sleep' if t < 1.0 else 'smile', armR=-100, armL=-62, tilt=10, roll=6 * math.sin(t * 3)); in_hand(CANE, LEO110, 'R', local=(0, -0.6, -1.9), rot=(0, 0, 0))
    ext_win(t, d, -12.5, -9.6, -0.8, fov=38)
shot(31, s31, 'y100')
REPP = [V((GF - 16, -10, 0)), V((GF - 9, -11.5, 0)), V((GF - 5, -9.5, 0))]
def s32(t, d):
    at_win(LEO110, 'shock')
    for k, r_ in enumerate(REPS):
        stand(r_, REPP[k], hto(REPP[k], V((DA[0], 0, 0))) if k == 0 else hto(REPP[k], V((WA[0], 0, 6))), 'grin', armL=-100, armR=-100)
        in_hand(CAMS[k], r_, 'R', local=(-1.5, -0.9, -1.9), rot=(0, 0, 0))
        if int(t * 9 + k * 3) % 4 == 0: FLASHES[k].location = CAMS[k].matrix_world @ V((0, -1.1, 0))
    lk(V((GF - 22, -24, 6.5)), V((GF - 20, -21, 6.8)), V((GF - 8, -6, 6.0)), V((GF - 8, -6, 6.4)), 42, t, d)
shot(32, s32, 'news')
# ---- 33-38 mom opens the door; she is super old; outside; the sun; the mess
DOORP = V((GF - 13.8, 5.0, Z2))
HALL2 = noshadow(tex_plane('Hall2', 3.2, 5.4, mat('halldk', '#3A2A20', 0.9), HIDE)); PROPS.append(HALL2); PROP_HOME['Hall2'] = (tuple(HIDE), (0, 0, math.radians(90)), (1, 1, 1))
def door_open(u):
    RDOOR.location = RDOOR_P + V((0, 3.4 * u, 2.9)); HALL2.location = RDOOR_P + V((0.12, 0, 2.7)); HALL2.rotation_euler = (0, 0, math.radians(-90))
def s33(t, d):
    inside(); u = smooth(clamp((t - 0.3) / 0.4)); door_open(u)
    for k, o in enumerate(LOCKS):
        f = clamp(t / 0.35); o.location = LKP[k] + V((0.3, 0, -1.8 * f * f * (k + 1) / 1.5)); o.rotation_euler = (0, f * 2, math.pi / 2)
    stand(MOMOLD, DOORP, H_E, 'angry' if u > 0.5 else 'neutral', armR=-90, armL=-10)
    stand(LEO110, (GF - 8.5, 5.5, Z2), H_W, 'shock', armL=-20, armR=-20)
    look(V((GF - 6.8, 1.2, Z2 + 4.2)), V((GF - 14.0, 5.2, Z2 + 3.0)), 44)
shot(33, s33, 'door')
def s34(t, d):
    inside(); door_open(1.0); stand(MOMOLD, DOORP, H_E - 0.1, 'angry', armR=-40, armL=-10, tilt=8, roll=3 * math.sin(t * 2))
    in_hand(CANE, MOMOLD, 'R', local=(0, -0.6, -1.9), rot=(0, 0, 0))
    cam_on(MOMOLD, 7.5, 40, yaw=10, dz=0.2, tdz=-0.4, t=t, d=d, amt=0.12)
shot(34, s34, 'old_mom')
def s35(t, d):
    FDOOR.rotation_euler = (0, 0, math.radians(-100))
    p = walk(LEO110, (DA[0], 1.0, 0), (DA[0] + 0.5, -9.0, 0), 3.2, t, 'happy', armR=-60)
    in_hand(CANE, LEO110, 'R', local=(0, -0.6, -1.9), rot=(0, 0, 0))
    for k, kd in enumerate(KIDS):
        q = V((DA[0] + [-9, -6.5, -4, 4.5, 7, 9.5][k % 6], -12 - 3 * (k // 6), 0)); j = abs(math.sin(t * 7 + k)) * 0.6
        stand(kd, q + V((0, 0, j)), hto(q, p), 'stars', armL=-160, armR=-160)
    for k, o in enumerate(CONF):
        f = (t * 0.5 + k / 30) % 1.0; o.location = V((DA[0] - 8 + 16 * ((k * 0.37) % 1.0), -12 + 8 * ((k * 0.61) % 1.0), 14 - 13 * f)); o.rotation_euler = (t * 5 + k, t * 3, k)
    lk(V((DA[0] + 1.5, -27, 7.0)), V((DA[0] + 1.2, -24, 6.6)), V((DA[0], -4, 3.6)), V((DA[0], -6, 3.6)), 46, t, d)
shot(35, s35, 'walkout')
SUNP = V((DA[0] + 30, -110, 70))
def s36(t, d):
    p = V((DA[0] + 0.5, -9.0, 0)); stand(LEO110, p, hto(p, SUNP) * 0 + 0.25, 'stars', armL=-20, armR=-60, tilt=-28)
    in_hand(CANE, LEO110, 'R', local=(0, -0.6, -1.9), rot=(0, 0, 0)); SUNB.location = SUNP
    if t < d * 0.5: look(p + V((-3.0, 6.0, 3.0)), p + V((4, -30, 14)), 60)
    else: cam_on(LEO110, 6.0, 40, yaw=-15, dz=-2.0, tdz=0.6, t=t, d=d, amt=0.03)
shot(36, s36, 'sun')
def s37(t, d):
    inside(); door_open(1.0)
    for k, o in enumerate(MESS):
        rr = random.Random(k); o.location = V((GF - 13 + rr.uniform(0, 11), rr.uniform(2, 12), Z2 + 0.3)); o.rotation_euler = (0, 0, rr.uniform(0, 3))
    PIZZA.location = V((GF - 9, 9, Z2 + 0.08)); PIZZA.rotation_euler = (math.radians(-90), 0, 0.4)
    stand(MOMOLD, (GF - 11.5, 4.5, Z2), H_N + 0.6 * math.sin(t * 2.2), 'shock' if t < d * 0.6 else 'angry', armL=-60, armR=-60)
    stand(LEO110, (GF - 2.8, 8.5, Z2), H_W - 0.3, 'worried')
    lk(V((GF - 2.0, 1.2, Z2 + 7.6)), V((GF - 2.4, 1.6, Z2 + 7.2)), V((GF - 9, 7.5, Z2 + 1.0)), V((GF - 10, 6.5, Z2 + 2.0)), 54, t, d)
shot(37, s37, 'mess')
def s38(t, d):
    inside(); door_open(1.0); stand(MOMOLD, (GF - 11.5, 4.5, Z2), H_E + 0.5, 'angry', armR=-90 + 6 * math.sin(t * 20), armL=-10)
    cam_on(MOMOLD, 5.2, 40, yaw=-8, dz=0.0, tdz=0.0, t=t, d=d, amt=0.15)
    CAM.location += V((0.08 * math.sin(t * 50), 0, 0.08 * math.cos(t * 43)))
shot(38, s38, 'youre_gr')
def s39(t, d):
    at_win(LEO110, 'cry', armL=-70, armR=-70)
    for k, o in enumerate(LOCKS): o.location = V((WA[0] - 1.6 + 1.6 * k, -0.45, Z2 + 1.0)); o.rotation_euler = (0, 0, 0); o.scale = (1.4,) * 3
    u = smooth(clamp(t / d)); look(WCA + V((0, mix(-10.5, -40, u), mix(-1.2, -2.5, u))), WCA + V((0, 0, mix(0.0, -1.5, u))), 40)
shot(39, s39, 'cta')
