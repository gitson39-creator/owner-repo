# ---------------------------------------------------------------- SHOTS (cut on word onsets from work/cues.json; plan.txt)
def W(k, n): return at(n, k - 1)
V = Vector
H_N = math.pi; H_S = 0.0; H_E = math.pi / 2; H_W = -math.pi / 2
def mix(a, b, k): return a + (b - a) * k
COUCH_Y = -4.2; COUCH_Z = 0.8
def couch(k, x, face, **kw): sit(k, (x, COUCH_Y, COUCH_Z), H_N, face, **kw)
DOORBELL = rbox('Doorbell', (0.5, 0.3, 0.7), (-1.2, 14.3, 3.4), mat('dbell', '#F2C12E', 0.3, '#FFD23A', 0.0), None, 0.08)
DB_E = emission_of(MATS['dbell'])
def bundle_on(k, idx):
    """baby bundle carried in front of the chest; returns its centre"""
    h = k['root'].rotation_euler.z; s = k['s']; c = V(k['root'].location) + fvec(h) * 1.5 * s + V((0, 0, 3.1 * s))
    b = BUNDLES[idx]; b.location = c; b.rotation_euler = (0, 0, h + math.pi / 2); return c, h
def baby_in(c, h): lie(BABY, c + V((0, 0, 0.15)), h - math.pi / 2, 'smile', armL=-20, armR=-20)
def pup_in(c, h, t, jaw=22): dpose(PUPPY, c + V((0, 0, 0.05)), h, 'lie', t, jaw=jaw)
DESK_ME = (CX - 3, 4.0); DESK_BD = (CX + 3, 4.0)
def class_kids(face='neutral', t=0.0, cheer=False):
    for k, kd in enumerate(KIDS[:8]):
        x, y = DESKS[k]; a = -150 if cheer else -40
        sit(kd, (x, y - 2.2, 0.15), H_N, face, armL=a + (8 * math.sin(t * 14 + k) if cheer else 0), armR=a)
def max_desk(face='neutral', **kw): sit(MAX, (DESK_ME[0], DESK_ME[1] - 2.2, 0.15), H_N, face, armL=kw.pop('armL', -40), armR=kw.pop('armR', -40), **kw)
def buddy_desk(t, jaw=0, mode='sit', **kw): dpose(BUDDY, (DESK_BD[0], DESK_BD[1] - 2.2, 2.0), H_N, mode, t, jaw=jaw, **kw)
HOUSE_DOOR = V((-3.0, 14.1, 0.4))
DHD = V((BYX - 5.6, 8.0, 0.3)); DH_H = math.radians(12)
# ---- 1 front lawn: me and my twin, the dog
def s01(t, d):
    stand(MAX, (-6.2, 12.0, 0), H_S + 0.15, 'smile', armR=-20, sideR=40)
    dpose(BUDDY, (-2.0, 11.6, 0), H_S - 0.25, 'sit', t, jaw=24)
    lk(V((-3.6, -3.0, 4.6)), V((-3.8, -1.2, 4.4)), V((-4.0, 12, 2.8)), V((-4.0, 12, 2.8)), 40, t, d)
shot(1, s01, 'max_buddy')
# ---- 2-3 nursery
BABYP = V((HX - 3.2, 2.3, 3.6)); PUPP = V((HX + 3.2, 3.0, 3.3))
def s02(t, d):
    lie(BABY, BABYP, H_S, 'sleep', armL=-30, armR=-30); dpose(PUPPY, PUPP, H_S, 'lie', t, jaw=0, wag=0.3)
    lk(V((HX, -2.6, 14.0)), V((HX, -2.0, 13.4)), V((HX, 3.2, 3.2)), V((HX, 3.2, 3.2)), 60, t, d)
shot(2, s02, 'hosp_wide')
def s03(t, d):
    stand(NURSE, (HX, 6.4, 0), H_S, 'worried' if t < d * 0.5 else 'smile', armL=-82, armR=-82, sideL=-12, sideR=-12)
    u = smooth(clamp(t / (d * 0.9))); x = mix(-2.2, 2.2, u); z = 4.6 + 1.6 * math.sin(math.pi * u)
    lie(BABY, V((HX + x, 4.2, z)), H_S, 'shock', armL=-160, armR=-160)
    dpose(PUPPY, V((HX - x, 4.0, mix(4.2, 4.4, u) + 1.2 * math.sin(math.pi * u))), H_S, 'lie', t, jaw=30, legs={'FL': -70, 'FR': -70})
    lk(V((HX + 1.2, -7.5, 6.4)), V((HX + 1.0, -6.4, 6.2)), V((HX, 4.6, 4.6)), V((HX, 4.6, 4.6)), 42, t, d)
shot(3, s03, 'nurse_mix')
# ---- 4-5 hospital exit
def s04(t, d):
    y = mix(17.0, 11.5, clamp(t / d))
    walk(MOM, (HEX - 2.2, 17.2, 0.1), (HEX - 2.2, 11.0, 0.1), 5.0, t, 'happy', armL=-62, armR=-62)
    walk(DAD, (HEX + 2.4, 17.6, 0.1), (HEX + 2.4, 11.4, 0.1), 5.0, t, 'stars', ph=1.0, armL=-62, armR=-62)
    c, h = bundle_on(MOM, 0); baby_in(c, h); c2, h2 = bundle_on(DAD, 1); pup_in(c2, h2, t)
    lk(V((HEX + 1.5, -1.0, 5.4)), V((HEX + 1.2, 1.0, 5.2)), V((HEX, 14, 3.6)), V((HEX, 13, 3.6)), 42, t, d)
shot(4, s04, 'parents_exit')
def s05(t, d):
    stand(DAD, (HEX + 2.4, 11.0, 0.1), H_S, 'stars', armL=-62, armR=-62)
    c, h = bundle_on(DAD, 1); pup_in(c, h, t, jaw=26)
    k = clamp(t / d); cp = c + V((1.4, -4.6 + 0.8 * k, 1.6 - 0.3 * k))
    look(cp, c + V((0, 0, 0.9)), 38)
shot(5, s05, 'puppy_reveal')
# ---- 6-8 home: nobody noticed
def s06(t, d):
    couch(MOM, LX + 0.2, 'stars', armL=-40, armR=-40); couch(DAD, LX + 3.8, 'stars', armL=-40, armR=-40)
    dpose(PUPPY, (LX + 2.0, COUCH_Y + 0.4, 2.1), H_N + math.pi, 'sit', t, jaw=22)
    lk(V((LX + 2, 6.5, 6.4)), V((LX + 2, 5.6, 6.3)), V((LX + 2, COUCH_Y, 4.9)), V((LX + 2, COUCH_Y, 4.9)), 50, t, d)
shot(6, s06, 'nobody')
def s07(t, d):
    couch(MOM, LX + 1.0, 'smile', armL=-50, armR=-75 + 18 * math.sin(t * 9), sideR=-8, tilt=10)
    dpose(PUPPY, (LX + 1.0, -2.7, 3.15), H_N + math.pi, 'sit', t, jaw=22, tilt=-6 * math.sin(t * 9))
    cam_on(MOM, 7.6, 38, yaw=14, dz=0.6, tdz=-0.9, t=t, d=d, amt=0.05)
shot(7, s07, 'mom_hair')
def s08(t, d):
    dpose(PUPPY, (HX + 3.2, 3.4, 3.35), H_S, 'sit', t, jaw=26 if t > 0.25 else 0)
    lk(V((HX + 4.2, -3.6, 5.2)), V((HX + 4.0, -2.8, 5.0)), V((HX + 3.2, 2.0, 3.9)), V((HX + 3.2, 2.0, 3.9)), 36, t, d)
shot(8, s08, 'named')
# ---- 9-16 school
def s09(t, d):
    walk(MAX, (SCX - 3, 4, 0.06), (SCX - 3, 22, 0.06), 6.0, t, 'happy'); dpose(BUDDY, (SCX + 0.2, 4.6 + 6.0 * t, 0.06), H_N, 'walk', t, jaw=20)
    lk(V((SCX + 6, -18, 6)), V((SCX + 6, -15, 6.2)), V((SCX, 20, 6)), V((SCX, 20, 6.4)), 40, t, d)
shot(9, s09, 'school_ext')
def s10(t, d):
    class_kids('neutral'); max_desk('smile', look=0.35 * smooth(t / 0.4)); buddy_desk(t, jaw=22, look=-0.3)
    lk(V((CX + 8.0, 10.6, 7.0)), V((CX + 7.4, 10.0, 6.8)), V((CX - 0.6, 1.8, 3.8)), V((CX - 0.6, 1.8, 3.8)), 46, t, d)
shot(10, s10, 'desk_sit')
TEACHP = V((CX + 1.4, 7.2, 0))
def s11(t, d):
    class_kids('neutral'); max_desk('skeptic', look=0.5)
    u = smooth(clamp(t / 0.5)); stand(TEACH, TEACHP, hto(TEACHP, (DESK_BD[0], 2)), 'smile', armR=mix(-10, -80, u), armL=-5)
    in_hand(PENCIL, TEACH, 'R', local=(0, -0.3, -2.1), rot=(0, math.radians(90), 0))
    buddy_desk(t, jaw=20 + 10 * u, look=0.4)
    lk(V((CX + 7.5, 9.8, 6.6)), V((CX + 7.1, 9.2, 6.4)), V((CX + 2.4, 3.0, 4.2)), V((CX + 2.4, 3.0, 4.2)), 44, t, d)
shot(11, s11, 'pencil')
def s12(t, d):
    ch = abs(math.sin(t * 16)); buddy_desk(t, jaw=8 + 24 * ch)
    attach(PENCIL, BUDDY['jaw'], local=(0, -0.45, 0.3), rot=(0, math.radians(90), 0)); bpy.context.view_layer.update()
    sc = max(0.15, 1 - 1.4 * clamp(t / d)); PENCIL.scale = (1, 1, sc)
    cam_dog(BUDDY, 4.6, 38, yaw=-18, dz=0.4, tdz=-0.4, t=t, amt=0.08)
shot(12, s12, 'eat')
shot(13, None, 'ui_aplus', True)
shot(14, None, 'ui_tests', True)
def s15(t, d):
    class_kids('neutral'); max_desk('skeptic', look=0.5)
    stand(TEACH, (DESK_BD[0] + 1.8, 3.2, 0), H_W - 0.5, 'happy', armL=-95 + 12 * math.sin(t * 12), armR=-10, tilt=8)
    buddy_desk(t, jaw=28, wag=2.0, tilt=-8)
    lk(V((CX + 0.2, 9.6, 6.4)), V((CX + 0.5, 9.0, 6.2)), V((CX + 3.8, 2.4, 4.4)), V((CX + 3.8, 2.4, 4.4)), 42, t, d)
shot(15, s15, 'good_boy')
shot(16, None, 'ui_c', True)
# ---- 17-21 election
PODP = V((CX, 8.0, 0))
def election(t, face='neutral', cheer=False):
    tex_swap(BOARD_M, 's_elect.png'); PODIUM.location = PODP; PODIUM.rotation_euler = (0, 0, 0)
    for k, p_ in enumerate([(CX - 14.7, 2), (CX + 14.7, -3), (CX + 8, 11.7)]):
        POSTERS[k].location = V((p_[0], p_[1], 7)); POSTERS[k].rotation_euler = (0, 0, math.radians(-90 if p_[0] < CX - 10 else (90 if p_[0] > CX + 10 else 0)))
    class_kids(face, t, cheer)
def buddy_podium(t, jaw=0, **kw): dpose(BUDDY, PODP + V((0, 1.9, 0)), H_S, 'up', t, jaw=jaw, **kw)
def s17(t, d):
    election(t); buddy_podium(t, jaw=18)
    lk(V((CX + 1, -3.0, 6.2)), V((CX + 0.8, -1.0, 6.0)), V((CX, 8.5, 4.8)), V((CX, 8.5, 4.8)), 44, t, d)
shot(17, s17, 'president')
def s18(t, d):
    election(t); buddy_podium(t, jaw=0); stand(TEACH, (CX - 7, 8.0, 0), H_S + 0.4, 'smile', armL=-20, armR=-20)
    lk(V((CX - 5, -12.5, 10)), V((CX - 4, -11.5, 9.6)), V((CX, 6, 4.4)), V((CX, 6, 4.4)), 48, t, d)
shot(18, s18, 'speech')
def s19(t, d):
    election(t); buddy_podium(t, jaw=42, ears=25)
    cam_dog(BUDDY, 4.4, 40, yaw=10, dz=-0.2, tdz=0.0, t=t, amt=0.25)
shot(19, s19, 'woof')
shot(20, None, 'ui_votes', True)
def s21(t, d):
    election(t, 'happy'); BBOX.location = V((CX + 6, 7.0, 3.6))
    stand(MAX, (CX + 6, 4.6, 0), H_N, 'grin', armR=-120, armL=-10)
    u = clamp((t - 0.3) / 0.35); in_hand(BALLOT, MAX, 'R', local=(0, -0.4, -2.0 - 0.8 * u), rot=(0, 0, 0))
    if u >= 1: BALLOT.location = HIDE
    lk(V((CX + 8.0, 11.0, 7.8)), V((CX + 7.8, 10.8, 7.6)), V((CX + 6.4, 4.6, 4.4)), V((CX + 6.4, 4.6, 4.4)), 42, t, d)
shot(21, s21, 'max_vote')
# ---- 22-27 home, doghouse, park
def s22(t, d): lk(V((6, -18, 6.5)), V((5, -15, 6.5)), V((0, 19, 5)), V((0, 19, 5)), 40, t, d)
shot(22, s22, 'home_ext')
def s23(t, d):
    dpose(BUDDY, (RX - 8.3, 4.6, 1.5), H_S + 0.1, 'lie', t, jaw=26, wag=1.5)
    lk(V((RX - 3.0, -6.0, 7.6)), V((RX - 3.6, -5.0, 7.2)), V((RX - 8.3, 3.6, 3.0)), V((RX - 8.3, 3.6, 3.0)), 40, t, d)
shot(23, s23, 'buddy_bed')
def s24(t, d):
    crawl(MAX, DHD, DH_H, t, 'worried')
    lk(V((BYX - 3.6, -3.5, 3.6)), V((BYX - 4.0, -1.8, 3.4)), V((BYX - 5.4, 7.0, 3.0)), V((BYX - 5.4, 7.0, 3.0)), 40, t, d)
shot(24, s24, 'doghouse')
def s25(t, d):
    p = walk(DAD, (BYX + 12, 2.5, 0), (BYX - 6, 2.5, 0), 4.6, t, 'happy', armR=-40, armL=-10)
    dpose(BUDDY, p + V((-1.6, -2.4, 0)), H_W, 'walk', t, jaw=24, wag=2)
    lk(V((p.x + 2, -16, 5.2)), V((p.x + 1, -15, 5.2)), p + V((0, 0, 2.8)), p + V((-1, 0, 2.8)), 42, t, d)
shot(25, s25, 'park')
def s26(t, d):
    stand(MAX, (BYX + 2, 0, 0), H_S + 0.2, 'skeptic', armL=-10, armR=-10, roll=0.12)
    cam_on(MAX, 7.4, 36, yaw=-6, dz=0.3, tdz=-0.5, t=t, d=d, amt=0.08)
shot(26, s26, 'me_q')
def s27(t, d):
    tf = W(27, 5); tt = W(27, 1)
    u = clamp((t - tt) / 0.3); stand(DAD, (BYX + 6, 2, 0), H_W - 0.3, 'grin', armR=mix(-160, -30, u), armL=-10)
    if t < tt + 0.15: in_hand(BALL, DAD, 'R', local=(0, -0.2, -2.2))
    else:
        k = clamp((t - tt - 0.15) / 0.9); BALL.location = V((BYX + 4 - 22 * k, 1.5, 4.8 + 6 * math.sin(math.pi * k) - 4 * k))
    if t < tf: stand(MAX, (BYX + 1, -1.5, 0), H_E, 'skeptic', armL=-5, armR=-5)
    else: crawl(MAX, V((BYX + 1 - 9 * (t - tf), -1.5, 0)), H_W, t, 'worried', speed=1)
    lk(V((BYX + 2, -19, 6)), V((BYX + 1, -18, 6)), V((BYX + 3, 0, 3)), V((BYX + 1, 0, 3)), 46, t, d)
shot(27, s27, 'throw')
# ---- 28-30 birthday
PT = V((LX - 3, 3.0, 0))
def party(t, buddy_jaw=26):
    PTABLE.location = PT; CAKE.location = PT + V((1.2, 0, 3.2)); CAKE.scale = (0.8, 0.8, 0.8)
    stand(MOM, PT + V((-3.5, 4.4, 0)), H_S, 'happy', armL=-150, armR=-150, sideL=12, sideR=12)
    stand(DAD, PT + V((0.5, 4.6, 0)), H_S, 'stars', armL=-150, armR=-150, sideL=12, sideR=12)
    dpose(BUDDY, PT + V((3.6, -0.4, 0)), H_S - 0.7, 'beg', t, jaw=buddy_jaw, wag=2.4)
    attach(HATS[0], BUDDY['head'], local=(0, -0.4, 1.0), s_mul=0.9); attach(HATS[1], MAX['neck'], local=(0, 0, HZ + 0.85), s_mul=0.9)
def s28(t, d):
    party(t); stand(MAX, PT + V((-4.6, -1.8, 0)), H_S + 0.4, 'worried', armL=-10, armR=-10)
    lk(V((LX + 1.0, -6.2, 7.6)), V((LX + 0.8, -5.4, 7.4)), V((LX - 1.4, 3.0, 4.4)), V((LX - 1.4, 3.0, 4.4)), 52, t, d)
shot(28, s28, 'bday')
def s29(t, d):
    party(t, 30 + 12 * math.sin(t * 14)); stand(MAX, PT + V((-4.6, -1.8, 0)), H_S + 0.4, 'worried')
    hd = dhead(BUDDY); k = clamp(t / d)
    look(hd + V((1.2 - 0.3 * k, -6.4 + 1.0 * k, 0.6)), hd + V((-1.2, 0.4, -0.8)), 42)
shot(29, s29, 'cake')
def s30(t, d):
    stand(MAX, PT + V((-4.6, -1.8, 0)), H_S + 0.15, 'cry', armR=-115, armL=-10, tilt=6)
    attach(HATS[1], MAX['neck'], local=(0, 0, HZ + 0.85), s_mul=0.9)
    h = MAX['root'].rotation_euler.z; SQK.location = headw(MAX) + fvec(h) * 1.6 + rvec(h) * 0.9 + V((0, 0, -1.5)); SQK.rotation_euler = (0, 0, h + 0.6); sq = 1 - 0.35 * max(0, math.sin(t * 9)); SQK.scale = (1, 1, sq)
    cam_on(MAX, 7.6, 38, yaw=-8, dz=-0.4, tdz=-1.1, t=t, d=d, amt=0.05)
shot(30, s30, 'squeaky')
# ---- 31-33 the letter
def s31(t, d):
    stand(MOM, HOUSE_DOOR + V((0, -0.3, 0)), H_S, 'smile' if t < d * 0.6 else 'shock', armR=-70, armL=-5)
    u = smooth(clamp(t / (d * 0.55))); stand(MAIL, (-3.0, 10.2, 0.36), H_N, 'smile', armR=-80 * (1 - 0.3 * u), armL=-10)
    MAILBAG.location = V((-4.6, 10.2, 2.4))
    in_hand(LETTER, MAIL if u < 1 else MOM, 'R', local=(0, -0.6, -2.1), rot=(math.radians(90), 0, 0), s_mul=0.6)
    lk(V((9.0, 1.0, 7.4)), V((8.4, 1.6, 7.2)), V((-3, 11.5, 3.4)), V((-3, 11.5, 3.4)), 46, t, d)
shot(31, s31, 'letter')
shot(32, None, 'ui_letter', True)
def s33(t, d):
    crawl(REX, (DGX - 0.6, 0.6, 0), H_S + 0.25, t, 'happy', tilt=-60 + 25 * abs(math.sin(t * 8)))
    dpose(DMOM, (DGX - 3.6, 1.6, 0), H_S + 0.3, 'sit', t, jaw=20); dpose(DDAD, (DGX + 2.6, 1.8, 0), H_S - 0.3, 'sit', t, jaw=14)
    lk(V((DGX - 0.4, -11.5, 6.6)), V((DGX - 0.4, -10.2, 6.3)), V((DGX - 0.5, 1, 2.6)), V((DGX - 0.5, 1, 2.6)), 44, t, d)
shot(33, s33, 'dogfam')
# ---- 34-38 the doorbell, Rex
def s34(t, d): lk(V((-12, -14, 4)), V((-11, -12, 4.2)), V((-2, 18, 7)), V((-2, 18, 7.2)), 42, t, d)
shot(34, s34, 'morning')
def s35(t, d):
    on = int(t * 7) % 2 == 0; DB_E.default_value = 6.0 if on else 0.0
    look(V((-0.4 + 0.08 * math.sin(t * 50), 10.8, 4.0)), V((-2.2, 14.3, 3.2)), 36)
shot(35, s35, 'doorbell')
def s36(t, d):
    stand(MAX, HOUSE_DOOR, H_S, 'shock' if t > 0.3 else 'neutral', armL=-10, armR=-10)
    crawl(REX, (-1.6, 12.0, 0.36), hto((-1.6, 12.0), (-8, 5)), t, 'grin')
    lk(V((-9.5, 4.5, 5.0)), V((-9.0, 5.2, 4.8)), V((-2.8, 12.6, 3.0)), V((-2.8, 12.6, 3.0)), 42, t, d)
shot(36, s36, 'porch')
def s37(t, d):
    h = hto((-1.6, 12.0), (-8, 5)); crawl(REX, (-1.6, 12.0, 0.36), h, t, 'happy', tilt=-75, scratch=1.0)
    hd = headw(REX); k = clamp(t / d); look(hd + fvec(h + 0.5) * (6.4 - 0.6 * k) + V((0, 0, 0.6)), hd + V((0, 0, -0.9)) + rvec(h) * 0.6, 42)
shot(37, s37, 'scratch')
def s38(t, d):
    stand(MAX, (-5.0, 11.6, 0), H_S, 'shock', armL=-10, armR=-10)
    crawl(REX, (-1.2, 12.4, 0), H_S + 0.1, t, 'grin')
    lk(V((-3.2, -0.5, 4.2)), V((-3.2, 0.8, 4.0)), V((-3.2, 11.4, 3.0)), V((-3.2, 11.4, 3.0)), 40, t, d)
shot(38, s38, 'rex_name')
# ---- 39-43 Rex at home
def s39(t, d):
    p = walk(MAIL, (6, 9.4, 0.36), (-30, 9.4, 0.36), 10.0, t, 'shock', armL=-150, armR=-150)
    MAILBAG.location = HIDE
    crawl(REX, V((9 - 9.5 * t, 9.0, 0.36)), H_W, t, 'angry', speed=1)
    lk(V((p.x + 2, -6, 4.6)), V((p.x + 1.5, -6, 4.6)), p + V((3, 0, 2.4)), p + V((3, 0, 2.4)), 44, t, d)
shot(39, s39, 'mailman')
def s40(t, d):
    crawl(REX, (BAX - 1, 0.9, 0), H_N, t, 'happy', tilt=-30 + 10 * math.sin(t * 18))
    lk(V((BAX + 5.0, -1.6, 5.8)), V((BAX + 4.6, -1.2, 5.6)), V((BAX - 1, 3.0, 2.6)), V((BAX - 1, 3.0, 2.6)), 44, t, d)
shot(40, s40, 'toilet')
def s41(t, d):
    CARP.location = V((10 - 14 * t, -3.6, 0)); CARP.rotation_euler = (0, 0, math.pi)
    crawl(REX, V((13 - 12 * t, -3.6, 0.03)), H_W, t, 'angry', speed=1)
    lk(V((12, -17, 5)), V((7, -16, 5)), V((8, -3, 2.2)), V((-2, -3, 2.2)), 46, t, d)
shot(41, s41, 'cars')
def s42(t, d):
    stand(MOM, (LX + 4, 1.0, 0), H_S, 'smile', armL=-20, armR=-20, roll=0.1)
    crawl(REX, (LX + 4.4, -4.6, 0), H_N, t, 'happy')
    cam_on(MOM, 7.6, 38, yaw=-12, dz=0.5, tdz=-0.8, t=t, d=d, amt=0.05)
shot(42, s42, 'mom_polite')
def s43(t, d):
    stand(MOM, (LX + 4, 1.0, 0), H_S, 'shock', armL=-30, armR=-30, lean=-6)
    lk_ = 1.2 * abs(math.sin(t * 11)); stand(REX, (LX + 4, -1.4, 0), H_N, 'stars', armL=-140, armR=-140, sideL=10, sideR=10, lean=16 + 6 * lk_)
    lk(V((LX + 7.0, -5.0, 6.4)), V((LX + 6.7, -4.6, 6.3)), V((LX + 4, 1.0, 5.0)), V((LX + 4, 1.0, 5.0)), 42, t, d)
shot(43, s43, 'lick')
# ---- 44-46 the dog family, the hug
def s44(t, d):
    u = smooth(clamp(t / 0.6)); CAR2.location = V((14 - 12 * u, 4.0, 0)); CAR2.rotation_euler = (0, 0, math.pi)
    w = clamp((t - 0.5) / (d - 0.5))
    dpose(DMOM, V((-1.0 - 0.6 * w, 6.6 + 1.6 * w, 0.36 * (1 if w > 0.1 else 0))), H_N, 'walk' if 0 < w < 1 else 'stand', t, jaw=14)
    dpose(DDAD, V((1.8 - 0.6 * w, 6.0 + 1.6 * w, 0.36 * (1 if w > 0.1 else 0))), H_N, 'walk' if 0 < w < 1 else 'stand', t + 0.2, jaw=10)
    lk(V((-17.0, 3.0, 6.0)), V((-16.4, 3.4, 5.8)), V((0.4, 7.0, 2.8)), V((0.2, 7.6, 2.8)), 46, t, d)
shot(44, s44, 'dogs_arrive')
HUG_M = V((-5.2, 11.6, 0)); HUG_B = V((-3.4, 11.4, 0))
def s45(t, d):
    stand(MAX, HUG_M, hto(HUG_M, HUG_B), 'cry', armL=-80, armR=-80, sideL=-25, sideR=-25)
    dpose(BUDDY, HUG_B, hto(HUG_B, HUG_M), 'up', t, jaw=18, wag=2.2)
    dpose(DMOM, (2.6, 9.6, 0.36), H_W - 0.5, 'sit', t, jaw=0, ears=20); dpose(DDAD, (5.2, 9.4, 0.36), H_W - 0.5, 'sit', t, jaw=0, ears=20)
    lk(V((-4.3, 2.0, 5.2)), V((-4.3, 3.2, 5.0)), V((-4.3, 11.5, 3.8)), V((-4.3, 11.5, 3.8)), 44, t, d)
shot(45, s45, 'hug')
def trio(t, face='smile'):
    stand(MAX, (-3.6, 11.6, 0), H_S, face, armL=-10, armR=-10)
    crawl(REX, (-6.2, 12.6, 0), H_S + 0.2, t, 'grin'); dpose(BUDDY, (-1.0, 11.4, 0), H_S - 0.2, 'sit', t, jaw=24)
def s46(t, d):
    trio(t, 'happy')
    lk(V((-3.6, -3.0, 4.8)), V((-3.6, -1.6, 4.6)), V((-3.6, 11.4, 2.8)), V((-3.6, 11.4, 2.8)), 50, t, d)
shot(46, s46, 'two_twins')
def s47(t, d):
    tex_swap(BOARD_M, 's_pres.png'); class_kids('happy', t, True)
    dpose(BUDDY, (CX + 6, 8.6, 3.6), H_S, 'sit', t, jaw=24, wag=2)
    attach(CROWN, BUDDY['head'], local=(0, -0.35, 1.05), s_mul=1.0)
    attach(SASH, BUDDY['body'], local=(0, -1.55, 0.1), rot=(math.radians(-10), math.radians(30), 0))
    lk(V((CX + 6.6, -1.5, 8.2)), V((CX + 6.4, -0.4, 8.0)), V((CX + 6, 8.4, 6.8)), V((CX + 6, 8.4, 6.8)), 44, t, d)
shot(47, s47, 'pres_now')
def s48(t, d):
    tex_swap(BOARD_M, 's_pres.png'); class_kids('happy')
    crawl(REX, (CX - 6, -3.0, 0), H_S, t, 'stars')
    for kd, x in ((KIDS[4], -9), (KIDS[5], -3)): kd['root'].rotation_euler.z = hto((CX + x, -3.2), (CX - 6, -4.4)); kd['sh']['R'].rotation_euler = (math.radians(-60 + 15 * math.sin(t * 10)), 0, 0); kd['sh']['L'].rotation_euler = (math.radians(-60 - 15 * math.sin(t * 10)), 0, 0)
    lk(V((CX - 6, -14.0, 6.0)), V((CX - 6, -13.0, 5.8)), V((CX - 6, -3.0, 2.6)), V((CX - 6, -3.0, 2.6)), 44, t, d)
shot(48, s48, 'class_dog')
# ---- 49-51 me, still in the doghouse
NIGHT.update({'and_me', 'dh_night'})
def s49(t, d):
    DHL.data.energy = 2500.0; FILLK[0] = 3.0; crawl(MAX, DHD, DH_H, t, 'skeptic')
    cam_on(MAX, 5.4, 36, yaw=12, dz=0.2, tdz=-0.2, t=t, d=d, amt=0.06)
shot(49, s49, 'and_me')
def s50(t, d):
    DHL.data.energy = 2500.0; FILLK[0] = 3.0; crawl(MAX, DHD, DH_H, t, 'cry')
    k = clamp(t / d); lk(V((BYX - 4.4, -0.5, 3.4)), V((BYX - 2.0, -8.0, 6.0)), V((BYX - 5.4, 7.5, 2.8)), V((BYX - 4.6, 10, 4.0)), 40, t, d)
shot(50, s50, 'dh_night')
def s51(t, d):
    trio(t, 'grin')
    lk(V((-1.6, -2.6, 6.0)), V((-2.0, -1.0, 5.6)), V((-3.6, 11.4, 3.0)), V((-3.6, 11.4, 3.0)), 50, t, d)
shot(51, s51, 'cta')
