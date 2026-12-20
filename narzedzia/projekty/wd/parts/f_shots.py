# ---------------------------------------------------------------- SHOTS (cut on word onsets from work/cues.json; plan.txt)
def W(k, n): return at(n, k - 1)
V = Vector
H_N = math.pi; H_S = 0.0; H_E = math.pi / 2; H_W = -math.pi / 2
def mix(a, b, k): return a + (b - a) * clamp(k)
def sitat(k, x, y, top, h=0.0, face=None, **kw): sit(k, (x, y, top - 1.3 * k['s']), h, face, **kw)
def lieat(k, x, y, top, h=0.0, face=None, **kw): lie(k, (x, y, top + 0.5 * k['s']), h, face, **kw)
def zzz(p, t):
    for k, o in enumerate(ZZZ):
        f = (t * 0.6 + k / 3) % 1.0; o.location = V(p) + V((0.6 + 0.8 * f, -0.2, 0.8 + 2.2 * f)); s_ = 0.4 + 0.6 * f; o.scale = (s_, s_, s_)
def conf(c, t, n=30, r=5.0, top=12.0):
    for k, o in enumerate(CONF[:n]):
        f = (t * 0.45 + k / n) % 1.0; o.location = V(c) + V((r * (((k * 0.37) % 1.0) - 0.5) * 2, -1.5 + 3 * ((k * 0.61) % 1.0), top * (1 - f))); o.rotation_euler = (t * 5 + k, t * 3, k)
def stars(c, t, n=6, r=1.1):
    for k, o in enumerate(STARS[:n]):
        a = t * 6 + k * 2 * math.pi / n; o.location = V(c) + V((r * math.cos(a), r * math.sin(a), 0.15 * math.sin(a * 2)))
def sweat(k, t):
    h = headw(k); s = k['s']
    for j, o in enumerate(SWEAT):
        f = (t * 1.6 + j / 4) % 1.0; o.location = h + V(((0.7 if j % 2 else -0.7) * s, -0.3 * s, (0.5 - 1.2 * f) * s))
def wave(a, t, sp=14, amp=10): return a + amp * math.sin(t * sp)
def runpose(k, p, h, t, face=None, sp=3.2, **kw):
    c = math.sin(2 * math.pi * sp * t); pose(k, V(p), heading=h, legL=50 * c, legR=-50 * c, armL=kw.pop('armL', -55 * c), armR=kw.pop('armR', 55 * c), lean=kw.pop('lean', 8), **kw)
    if face: sf(k, face)
NIGHT.update({'night', 'dadhard', 'kidhard', 'promised'})
def night_stairs():
    NL.location = V((STAIR_X + 6, -8.5, 10)); NL.data.energy = 2600.0; KVIEW.location = HIDE; FILLK[0] = 0.35
# key places
KA = V((KX + 8.0, 2.6, 0)); KB = V((KX + 10.9, 2.6, 0))          # kitchen standing spots (open floor by the fridge)
DADBED = (PX - 4.1, 3.4); MAXBED = (RX - 8.3, 3.9)
STEP2 = (-7.0 + 2 * STEP_D, 3 * STEP_H)                            # (y, top z) of step index 2
MIRP = V((RX + 3.5, 3.0, 0))
DESK_ME = DESKS[5]                                                  # row 1, col 1
TCHR = V((CX - 5.5, 9.6, 0))
COUCH_Y = -4.2; COUCH_Z = 0.8
def class_kids(face='neutral', t=0.0, skip=(5,), look=0.0):
    j = 0
    for i, (x, y) in enumerate(DESKS):
        if i in skip or j >= len(KIDS): continue
        sit(KIDS[j], (x, y - 2.2, 0.15), H_N, face, armL=-40, armR=-40, look=look); j += 1
def max_desk(face='neutral', **kw): sit(MAX, (DESK_ME[0], DESK_ME[1] - 2.2, 0.15), H_N, face, armL=kw.pop('armL', -40), armR=kw.pop('armR', -40), **kw)
def workers_desks(face='neutral', t=0.0, n=5):
    for i, (x, y) in enumerate(ODESKS[:n]):
        sitat(WORK[i], x, y - 2.4, 2.2, H_N, face, armL=-70 + 6 * math.sin(t * 20 + i), armR=-70 - 6 * math.sin(t * 20 + i))
# ---- 1-2 kitchen: swapped
def s01(t, d):
    stand(DAD, KA, H_E, 'shock', armL=-100, armR=-100, tilt=-6)
    stand(MAX, KB, H_W, 'shock', armL=-100, armR=-100, tilt=-10)
    stars((KA + KB) / 2 + V((0, 0, 7.4)), t, 6, 1.0)
    lk(V((KX + 9.4, -10.4, 6.0)), V((KX + 9.4, -9.6, 5.8)), V((KX + 9.4, 2.6, 3.8)), V((KX + 9.4, 2.6, 3.8)), 60, t, d)
shot(1, s01, 'hook')
def s02(t, d):
    c = V((KX + 9.4, 1.4, 0)); r = 1.9
    for k, ph in ((DAD, 0.0), (MAX, math.pi)):
        a = t * 4.2 + ph; p = c + V((r * math.cos(a), r * math.sin(a), 0)); h = math.atan2(-math.sin(a), -math.cos(a)) + 0.0
        runpose(k, p, a + math.pi, t + ph, 'shock', armL=-160, armR=-160)
    look(V((KX + 9.4, -10.4, 7.4)), V((KX + 9.4, 1.4, 3.2)), 62)
shot(2, s02, 'disaster')
# ---- 3-5 parents' bedroom: I am dad
def s03(t, d):
    x, y = DADBED
    if t < 0.18: lieat(DAD, x, y, PMATT, H_S, 'sleep')
    else: sitat(DAD, x, y + 1.5, PMATT, H_S, 'shock', armL=-122, armR=-122, tilt=-4 + 3 * math.sin(t * 30))
    lk(V((x + 1.3, y - 3.6, 6.6)), V((x + 1.1, y - 3.0, 6.5)), V((x, y + 1.5, 5.9)), V((x, y + 1.5, 5.9)), 40, t, d)
shot(3, s03, 'stache')
def s04(t, d):
    p = V((PX + 3.0, -2.5, 0)); stand(DAD, p, H_S, 'shock', armL=-12, armR=-12, sideL=28, sideR=28, tilt=36)
    w = 1 + 0.08 * math.sin(t * 40); BELLY.scale = (0.95 * w, 0.55 * w, 0.85 / w)
    look(p + V((0.9, -5.6, 3.6)), p + V((0, 0, 4.2)), 44)
shot(4, s04, 'belly')
def s05(t, d):
    p = V((PX + 3.0, -2.5, 0)); stand(DAD, p, H_S, 'shock', armL=-168, armR=-168, sideL=8, sideR=8, tilt=24)
    h = headw(DAD); look(h + V((0.5, -1.6, 4.4)), h + V((0, 0.1, 0.3)), 46)
shot(5, s05, 'bald')
# ---- 6-11 my room: there I was, dad inside me, mirror
def s06(t, d):
    p = walk(DAD, (RX + 9.0, -3.2, 0), (RX + 0.5, 0.8, 0), 12.0, t, 'shock', armL=-60 * math.sin(t * 28), armR=60 * math.sin(t * 28))
    look(V((RX + 3.0, -8.5, 5.6)), p + V((-1.0, 1.5, 3.0)), 60)
shot(6, s06, 'ran')
def s07(t, d):
    lieat(MAX, MAXBED[0], MAXBED[1], 2.3, H_S, 'sleep', armL=-4, armR=-4)
    stand(DAD, (RX - 3.2, -3.0, 0), hto((RX - 3.2, -3.0), (RX - 8.3, 4.6)), 'shock', armL=-20, armR=-20)
    lk(V((RX - 7.0, -8.4, 7.6)), V((RX - 7.4, -8.0, 7.4)), V((RX - 7.6, 4.2, 2.4)), V((RX - 7.6, 4.2, 2.4)), 56, t, d)
shot(7, s07, 'there')
def s08(t, d):
    lieat(MAX, MAXBED[0], MAXBED[1], 2.3, H_S, 'sleep', armL=-4, armR=-4)
    h = headw(MAX); zzz(h, t); look(h + V((0.7, -1.2, 4.2)), h + V((0.3, 0.2, 0.3)), 50)
shot(8, s08, 'sleeping')
def s09(t, d):
    sitat(MAX, MAXBED[0], MAXBED[1] + 1.3, 2.3, H_S, 'skeptic', armL=mix(-172, -20, t / 0.5), armR=mix(-172, -40, t / 0.5) + (8 * math.sin(t * 16) if t > 0.5 else 0), roll=4 * math.sin(t * 3))
    cam_on(MAX, 6.4, 40, yaw=18, dz=0.2, tdz=-0.3, t=t, d=d, amt=0.06)
shot(9, s09, 'inside')
def s10(t, d):
    MIRROR.location = MIRP
    stand(MAX, MIRP + V((0, -2.6, 0)), H_N, 'skeptic', armL=-6, armR=-30)
    stand(MAXR, MIRP + V((0, 2.6, 0)), H_S, 'skeptic' if t < 0.3 else 'shock', armL=-30, armR=-6)
    lk(V((RX + 5.3, -5.6, 6.0)), V((RX + 5.0, -4.9, 5.9)), MIRP + V((-0.1, 2.6, 4.0)), MIRP + V((-0.1, 2.6, 4.0)), 40, t, d)
shot(10, s10, 'mirror')
def s11(t, d):
    MIRROR.location = MIRP
    stand(MAX, MIRP + V((0, -2.6, 0)), H_N, 'shock', armL=-140, armR=-140, sideL=-12, sideR=-12, roll=5 * math.sin(t * 40), tilt=-12)
    cam_on(MAX, 4.0, 56, yaw=0, dz=0.2, tdz=-1.0, t=t, d=d, amt=0.04)
shot(11, s11, 'scream')
# ---- 12-14 the deal: his job, my school
def s12(t, d):
    sitat(DAD, KTABLE.x - 2.0, KTABLE.y + 3.4, 2.175, H_S, 'worried', armL=-12, armR=-12, sideL=24, sideR=24, tilt=-8 + 4 * math.sin(t * 6))
    sitat(MAX, KTABLE.x + 2.2, KTABLE.y + 3.4, 2.175, H_S, 'worried', armL=-12, armR=-12, sideL=22, sideR=22, roll=-6)
    look(V((KX + 8.6, -7.6, 6.8)), V((KTABLE.x + 0.4, KTABLE.y + 3.4, 4.6)), 44)
shot(12, s12, 'nochoice')
def s13(t, d):
    p = walk(DAD, (-27.0, 9.4, 0.36), (-15.0, 9.4, 0.36), 4.2, t, 'worried', armR=-8)
    in_hand(BRIEF, DAD, 'R', local=(0, 0, -2.05), rot=(0, 0, 0))
    look(V((p.x + 1.5, -3.6, 4.8)), p + V((0.6, 0, 3.4)), 54)
shot(13, s13, 'job')
def s14(t, d):
    p = walk(MAX, (SCX - 1.0, 4.0, 0.0), (SCX - 1.0, 18.0, 0.0), 3.0, t, 'angry', look=-1.6 if t > 0.35 else 0.0, tilt=10)
    attach(BPACK, MAX['hip'], local=(0, 0.95, 1.1))
    look(V((SCX + 5.2, -1.2, 4.6)), p + V((-0.4, 2.0, 3.4)), 44)
shot(14, s14, 'school')
# ---- 15-21 the office
def s15(t, d):
    workers_desks('neutral', t)
    p = walk(DAD, (OX + 2.0, -13.0, 0), (OX + 4.0, -9.0, 0), 3.0, t, 'smile', armR=-8)
    in_hand(BRIEF, DAD, 'R', local=(0, 0, -2.05), rot=(0, 0, 0))
    lk(V((OX - 9.0, -14.0, 13.0)), V((OX - 8.0, -13.6, 12.6)), V((OX + 2.0, 2.0, 2.0)), V((OX + 2.0, 2.0, 2.0)), 52, t, d)
shot(15, s15, 'office')
BOSSP = V((OX + 4.0, 3.6, 0))
def s16(t, d):
    stand(DAD, BOSSP, H_S, 'smug', armL=-10, armR=-10, tilt=-8)
    for i, off in enumerate([(-3.4, -2.6), (3.4, -2.6), (-5.6, 0.4), (5.6, 0.4)]):
        q = BOSSP + V((off[0], off[1], 0)); b = 25 + 15 * math.sin(t * 7 + i)
        stand(WORK[i], q, hto(q, BOSSP), 'happy', armL=-10, armR=-10, lean=b)
    lk(V((BOSSP.x + 0.6, BOSSP.y - 11.0, 5.6)), V((BOSSP.x + 0.5, BOSSP.y - 9.6, 5.4)), BOSSP + V((0, 0, 3.6)), BOSSP + V((0, 0, 3.6)), 46, t, d)
shot(16, s16, 'boss')
def s17(t, d):
    x, y = ODESKS[1]; sitat(DAD, x, y - 2.4, 2.2, H_N, 'worried', armL=-72, armR=-72, roll=8 * math.sin(t * 5), tilt=-6)
    look(V((x + 2.4, y + 0.3, 6.4)), V((x - 0.1, y - 2.4, 5.4)), 50)
shot(17, s17, 'didnt')
def s18(t, d):
    tp = W(18, 3)
    stand(DAD, BOSSP, H_S, 'grin' if t > tp else 'smile', armL=-10, armR=-172 if t > tp - 0.1 else -40)
    PIZZA.location = V((BDESK.x - 2.4, BDESK.y - 0.4, 3.65 + max(0.0, 6.0 * (1 - clamp((t - tp) / 0.25)))))
    for i, off in enumerate([(-4.6, -4.0), (4.8, -3.4)]):
        q = BOSSP + V((off[0], off[1], 0)); ch = t > tp + 0.2
        stand(WORK[i], q, hto(q, BOSSP), 'happy' if ch else 'neutral', armL=-160 if ch else -10, armR=-160 if ch else -10)
    lk(V((BOSSP.x - 0.4, BOSSP.y - 12.4, 6.0)), V((BOSSP.x - 0.6, BOSSP.y - 11.0, 6.0)), BOSSP + V((-1.2, 2.0, 4.0)), BOSSP + V((-1.2, 2.0, 4.0)), 60, t, d)
shot(18, s18, 'pizza')
def s19(t, d):
    stand(DAD, BOSSP, H_S, 'smug', armL=-10, armR=-10)
    PIZZA.location = V((BDESK.x - 2.4, BDESK.y - 0.4, 3.65))
    for i, off in enumerate([(-4.2, -2.6), (4.2, -2.6), (-6.6, 0.6), (6.6, 0.6), (-1.6, 3.4)]):
        q = BOSSP + V((off[0], off[1], 0)); c = 20 + 22 * math.sin(t * 32 + i)
        stand(WORK[i], q, hto(q, BOSSP), 'happy', armL=-82, armR=-82, sideL=-c, sideR=-c)
    conf(BOSSP + V((0, -1.5, 0)), t, 30, 6.0, 11.0)
    look(V((BOSSP.x + 0.6, BOSSP.y - 16.4, 9.0)), BOSSP + V((0, 0.0, 3.2)), 62)
shot(19, s19, 'clapped')
def bosschair(face, t=0.0, spin=0.0, **kw):
    c = V(BCHAIR.location); BCHAIR.rotation_euler = (0, 0, spin)
    sitat(DAD, c.x, c.y, 2.5, H_S + spin, face, **kw)
def s20(t, d):
    bosschair('money', t, armL=-70, armR=-70)
    sc = V((BDESK.x + 2.4, BDESK.y - 0.44, 5.0))
    lk(sc + V((2.0, 6.4, 1.6)), sc + V((1.2, 4.2, 0.8)), sc, sc, 40, t, d)
shot(20, s20, 'raise')
def s21(t, d):
    bosschair('stars' if t > 0.4 else 'happy', t, spin=t * 9.0, armL=-150, armR=-150, sideL=30, sideR=30)
    look(V((BDESK.x + 1.4, BDESK.y - 6.6, 7.0)), V((BDESK.x, BDESK.y + 3.0, 5.0)), 44)
shot(21, s21, 'spun')
# ---- 22-26 dad at my school
def s22(t, d):
    p = V((SCX, 19.5, 0)); stand(MAX, p, H_S, 'skeptic', armR=-128 if (t % 1.0) < 0.6 else -60, armL=-8)
    in_hand(MUG, MAX, 'R', local=(0, -0.6, -2.0), rot=(math.radians(-90), 0, 0))
    for i in range(3): walk(KIDS[i], (SCX - 8.0 + 3.2 * i, 8.0 - 2.0 * i, 0), (SCX - 1.5 + 1.5 * i, 24.0, 0), 3.4, t + 1.0 + 0.5 * i, 'shock', look=-1.2)
    lk(V((SCX + 2.2, 8.2, 4.4)), V((SCX + 2.0, 9.6, 4.3)), p + V((0, 0, 3.4)), p + V((0, 0, 3.4)), 42, t, d)
shot(22, s22, 'meanwhile')
def s23(t, d):
    class_kids('skeptic', t, look=0.0); max_desk('grin', armR=-176 + 6 * math.sin(t * 22), armL=-40)
    stand(TEACH, TCHR, H_S, 'neutral', armL=-10, armR=-60)
    x, y = DESK_ME; look(V((x + 2.6, 6.5, 6.4)), V((x - 0.2, y - 2.2, 4.0)), 44)
shot(23, s23, 'raised')
def s24(t, d):
    tex_swap(BOARD_M, 's_wrong.png'); class_kids('neutral', t); max_desk('grin', armR=-176, armL=-40)
    stand(TEACH, TCHR, H_S, 'angry', armL=-10, armR=-162, tilt=14)
    lk(V((CX + 3.6, -8.6, 7.0)), V((CX + 3.2, -7.6, 7.0)), V((CX - 1.4, 11.0, 6.0)), V((CX - 1.4, 11.0, 6.0)), 44, t, d)
shot(24, s24, 'wrong')
def s25(t, d):
    class_kids('neutral', t); sit(MAX, (DESK_ME[0], DESK_ME[1] - 2.2, 0.15), H_N, 'sleep', armL=-70, armR=-70, lean=18, tilt=20, roll=12)
    h = headw(MAX); zzz(h, t)
    look(h + V((2.4, 3.4, 0.2)), h + V((0, 0, -0.4)), 50)
shot(25, s25, 'asleep')
def s26(t, d):
    tex_swap(BOARD_M, 's_detention.png')
    x, y = DESKS[9]; sit(MAX, (x, y - 2.2, 0.15), H_N, 'cry', armL=-40, armR=-40, tilt=10)
    stand(TEACH, (CX + 7.6, 9.2, 0), hto((CX + 7.6, 9.2), (x, y)), 'angry', armR=-90, armL=-10)
    look(V((x + 7.0, y - 10.0, 6.4)), V((x + 1.0, y + 0.6, 4.4)), 56)
shot(26, s26, 'detention')
# ---- 27-31 cafeteria: credit card, the bully
def s27(t, d):
    mp = V((REG.x - 0.6, 3.2, 0)); stand(MAX, mp, H_N + 0.2, 'smug', armR=-88, armL=-10)
    in_hand(CARD, MAX, 'R', local=(0, -0.45, -2.05), rot=(math.radians(-90), 0, 0))
    stand(LUNCH, (REG.x + 0.4, 9.6, 0), H_S, 'skeptic' if t > W(27, 3) else 'neutral', armL=-10, armR=-10, tilt=-6)
    look(V((REG.x - 8.4, -1.8, 6.6)), V((REG.x - 0.2, 6.4, 4.8)), 54)
shot(27, s27, 'lunch')
MAXC = V((FX - 4.2, 1.2, 0)); BULC = V((FX - 0.6, 1.2, 0))
def s28(t, d):
    tg = W(28, 3)
    stand(MAX, MAXC, H_E, 'shock' if t > tg else 'smile', armR=-80 if t < tg else -20, armL=-10)
    bp = BULC + V((-0.6 * clamp((t - tg + 0.3) / 0.3), 0, 0)); stand(BULLY, bp, H_W, 'evil', armL=-82 if t > tg - 0.3 else -10, armR=-10)
    if t < tg: in_hand(MONEY, MAX, 'R', local=(0, -0.5, -2.05), rot=(math.radians(-90), 0, 0))
    else: in_hand(MONEY, BULLY, 'L', local=(0, -0.5, -2.05), rot=(math.radians(-90), 0, 0))
    look(V((FX - 2.4, -12.2, 5.6)), V((FX - 2.4, 1.2, 3.8)), 56)
shot(28, s28, 'bully')
def s29(t, d):
    stand(MAX, MAXC, H_E, 'angry', armR=wave(-100, t, 22, 14), armL=-10, tilt=-10)
    stand(BULLY, BULC + V((-0.6, 0, 0)), H_W, 'evil', armL=-82, armR=-10)
    in_hand(MONEY, BULLY, 'L', local=(0, -0.5, -2.05), rot=(math.radians(-90), 0, 0))
    cam_on(MAX, 5.6, 40, yaw=-55, dz=0.3, tdz=-0.4, t=t, d=d, amt=0.06)
shot(29, s29, 'youngman')
def s30(t, d):
    stand(MAX, MAXC, H_E, 'angry', armR=-95, armL=-10, tilt=-10)
    stand(BULLY, BULC + V((-0.6, 0, 0)), H_W, 'skeptic' if t < 0.6 else 'grin', armL=-82, armR=-10)
    in_hand(MONEY, BULLY, 'L', local=(0, -0.5, -2.05), rot=(math.radians(-90), 0, 0))
    cam_on(BULLY, 5.8, 40, yaw=50, dz=0.3, tdz=-0.4, t=t, d=d, amt=0.05)
shot(30, s30, 'father')
def s31(t, d):
    tf = W(31, 6); k = clamp((t - tf) / 0.3)
    stand(MAX, MAXC, H_E, 'worried', armR=-20, armL=-20)
    bp = BULC + V((-0.6, 0, 0)); pose(BULLY, bp + V((0.6 * k, 0, 0)), heading=H_W, lean=-90 * back(k, 1.2) - 8 * math.sin(t * 30) * (1 - k), armL=-150, armR=-150, legL=-20 * k, legR=-20 * k, tilt=-20)
    sf(BULLY, 'grin')
    for i in range(3): stand(KIDS[i], (FX + 4.2 + 2.6 * i, 4.2 - 0.6 * i, 0), H_S - 0.5, 'grin', armL=-30, armR=-30, tilt=-12 + 8 * math.sin(t * 20 + i))
    look(V((FX + 0.4, -12.2, 6.4)), V((FX + 1.2, 1.8, 3.0)), 58)
shot(31, s31, 'laughed')
# ---- 32-34 living room: mom grounds "dad"
MOMP = V((LX - 1.4, 3.6, 0)); MAXL = V((LX + 2.4, 1.2, 0))
def s32(t, d):
    stand(MOM, MOMP, hto(MOMP, MAXL), 'angry', armL=-62, armR=-62, sideL=-30, sideR=-30)
    p = walk(MAX, (LX + 5.6, -1.4, 0), MAXL, 3.6, t, 'smile')
    look(V((LX + 0.6, -10.4, 7.0)), V((LX + 0.6, 2.4, 3.6)), 58)
shot(32, s32, 'home')
def s33(t, d):
    stand(MOM, MOMP, hto(MOMP, MAXL), 'angry', armR=wave(-90, t, 18, 8), armL=-10)
    stand(MAX, MAXL, hto(MAXL, MOMP), 'cry', armL=-12, armR=-12, tilt=12)
    cam_on(MAX, 6.6, 40, yaw=-28, dz=0.4, tdz=-0.6, t=t, d=d, amt=0.05)
shot(33, s33, 'grounded')
def s34(t, d):
    tg = 0.25
    stand(MOM, MOMP, hto(MOMP, MAXL), 'angry', armR=-80 if t > tg else -60, armL=-10)
    stand(MAX, MAXL, hto(MAXL, MOMP), 'shock' if t > tg else 'worried', armR=-70 if t < tg else -20, armL=-12)
    if t < tg: in_hand(PHONE, MAX, 'R', local=(0, -0.4, -2.0), rot=(math.radians(-60), 0, 0))
    else: in_hand(PHONE, MOM, 'R', local=(0, -0.4, -2.0), rot=(math.radians(-60), 0, 0))
    m = (MOMP + MAXL) / 2; look(m + V((2.4, -9.4, 6.4)), m + V((0, 0, 3.4)), 54)
shot(34, s34, 'phone')
# ---- 35-38 kitchen: dishes, bills, sink
def s35(t, d):
    p = V((SINK.x, 6.6, 0)); stand(DAD, p, H_E + 0.3, 'cry', armL=-75, armR=wave(-80, t, 24, 14))
    DISHES.location = V((SINK.x - 3.4, 9.2, 3.7))
    look(V((SINK.x + 6.0, 4.0, 7.2)), V((SINK.x - 1.0, 7.4, 5.0)), 52)
shot(35, s35, 'andme')
def s36(t, d):
    sitat(DAD, KTABLE.x, KTABLE.y + 3.4, 2.175, H_S, 'shock', armL=-80, armR=-80)
    BILLS.location = V((KTABLE.x, KTABLE.y, 3.42))
    look(V((KTABLE.x + 0.6, KTABLE.y - 6.0, 8.6)), V((KTABLE.x, KTABLE.y + 1.4, 4.2)), 44)
shot(36, s36, 'bills')
def s37(t, d):
    p = V((SINK.x + 0.4, 5.6, 0)); sit(DAD, p + V((0, 0, -1.3 * DAD['s'] + 0.58)), H_E + 0.5, 'angry', armR=wave(-100, t, 20, 25), armL=-60)
    in_hand(WRENCH, DAD, 'R', local=(0, 0, -2.1), rot=(0, 0, 0))
    look(V((SINK.x + 6.4, 4.0, 5.0)), V((SINK.x + 0.2, 6.6, 2.8)), 54)
shot(37, s37, 'sink')
def s38(t, d):
    k = clamp(t / 0.2); p = V((SINK.x, 6.6 - 0.8 * k, 0))
    stand(DAD, p, H_E + 0.3, 'shock', armL=mix(-75, -160, k), armR=mix(-80, -160, k), lean=-14 * k, tilt=-14 * k)
    O = V((SINK.x, SINK.y + 0.55, 5.1))
    for j, o in enumerate(WATER):
        f = (t * 1.7 + j / len(WATER)) % 1.0; a = j * 2.39; r = 2.6 * f
        o.location = O + V((r * math.cos(a), -1.2 * f + r * 0.5 * math.sin(a), 9.0 * f - 8.0 * f * f)); s_ = 0.25 + 0.3 * f; o.scale = (s_, s_, s_)
    sweat(DAD, t)
    look(V((SINK.x + 6.0, 3.6, 7.6)), V((SINK.x - 0.6, 7.0, 5.6)), 56)
shot(38, s38, 'exploded')
# ---- 39-42 the stairs at night
def stairs_pair(fd='worried', fm='worried', armD=(-30, -30), armM=(-30, -30)):
    y, top = STEP2
    sitat(DAD, STAIR_X - 1.5, y, top, H_S, fd, armL=armD[0], armR=armD[1])
    sitat(MAX, STAIR_X + 1.7, y, top, H_S, fm, armL=armM[0], armR=armM[1])
def s39(t, d):
    night_stairs(); stairs_pair('worried', 'worried', armD=(-40, -40), armM=(-40, -40))
    y, top = STEP2; lk(V((STAIR_X + 6.4, -10.4, 7.2)), V((STAIR_X + 6.0, -10.2, 6.9)), V((STAIR_X + 0.2, y, 5.2)), V((STAIR_X + 0.2, y, 5.2)), 46, t, d)
shot(39, s39, 'night')
def s40(t, d):
    night_stairs(); stairs_pair('cry', 'worried', armD=(-40, -40), armM=(-40, -40))
    cam_on(DAD, 5.2, 44, yaw=24, dz=0.3, tdz=-0.4, t=t, d=d, amt=0.05)
shot(40, s40, 'dadhard')
def s41(t, d):
    night_stairs(); stairs_pair('worried', 'cry', armD=(-40, -40), armM=(-40, -40))
    cam_on(MAX, 5.6, 40, yaw=26, dz=0.3, tdz=-0.4, t=t, d=d, amt=0.05)
shot(41, s41, 'kidhard')
def s42(t, d):
    night_stairs(); k = clamp((t - 0.3) / 0.4)
    y, top = STEP2
    sitat(DAD, STAIR_X - 1.5, y, top, H_S + 0.35, 'smile', armL=-40, armR=-40 - 40 * k, sideR=-30 * k)
    sitat(MAX, STAIR_X + 1.7, y, top, H_S - 0.35, 'smile', armR=-40, armL=-40 - 40 * k, sideL=-30 * k)
    look(V((STAIR_X + 5.6, -10.2, 6.6)), V((STAIR_X + 0.2, y - 0.4, 5.2)), 52)
shot(42, s42, 'promised')
# ---- 43-44 morning: me again
def s43(t, d):
    if t < 0.55: lieat(MAX, MAXBED[0], MAXBED[1], 2.3, H_S, 'sleep' if t < 0.3 else 'neutral')
    else: sitat(MAX, MAXBED[0], MAXBED[1] + 1.3, 2.3, H_S, 'shock', armL=-20, armR=-20)
    look(V((RX - 5.4, -6.4, 6.6)), V((RX - 8.0, 4.4, 3.6)), 44)
shot(43, s43, 'morning')
def s44(t, d):
    j = abs(math.sin(t * 7.5)) * 1.6
    stand(MAX, (MAXBED[0], MAXBED[1] - 0.6, 2.3 + j), H_S + 0.2, 'grin', armL=-170, armR=-170, legL=-20 * (j > 0.3), legR=20 * (j > 0.3))
    conf(V((MAXBED[0], MAXBED[1] - 1.5, 0)), t, 24, 4.0, 11.0)
    cam_on(MAX, 7.4, 44, yaw=-14, dz=-0.2, tdz=-1.0)
shot(44, s44, 'me')
# ---- 45-50 the next morning: dad back, mom weird, sister
def s45(t, d):
    th = W(45, 4); k = clamp((t - th) / 0.25)
    stand(DAD, KA + V((0.9 * k, 0, 0)), H_E, 'happy', armL=mix(-20, -88, k), armR=mix(-20, -88, k), sideL=-35 * k, sideR=-35 * k)
    stand(MAX, KB + V((-0.9 * k, 0, 0)), H_W, 'happy', armL=mix(-20, -88, k), armR=mix(-20, -88, k), sideL=-35 * k, sideR=-35 * k)
    lk(V((KX + 9.4, -8.4, 5.6)), V((KX + 9.4, -6.6, 5.4)), V((KX + 9.4, 2.6, 4.2)), V((KX + 9.4, 2.6, 4.2)), 44, t, d)
shot(45, s45, 'dadback')
def mom_couch(face, t, eat=False):
    sit(MOM, (LX + 2.0, COUCH_Y, COUCH_Z), H_N, face, armL=-70 if not eat else -20, armR=-70 if not eat else -128 + 10 * math.sin(t * 14), roll=10 * math.sin(t * 6), lean=0)
def s46(t, d):
    TV_M.node_tree.nodes[TV_M['tex']].image = tex_img('tv_game.png'); TVGLOW.data.energy = 900.0
    mom_couch('grin', t)
    if t < 0.45 * d:
        in_hand(CTRL, MOM, 'R', local=(0.75, -0.5, -2.0), rot=(math.radians(-20), 0, 0))
        look(V((LX + 2.8, -9.4, 6.6)), V((LX + 2.0, 9.0, 5.4)), 40)
    else:
        in_hand(CTRL, MOM, 'R', local=(0.75, -0.5, -2.0), rot=(math.radians(-20), 0, 0))
        look(V((LX + 5.2, 5.6, 5.4)), V((LX + 2.0, COUCH_Y, 4.0)), 42)
shot(46, s46, 'weird')
def s47(t, d):
    TV_M.node_tree.nodes[TV_M['tex']].image = tex_img('tv_game.png'); TVGLOW.data.energy = 900.0
    mom_couch('happy', t, eat=True)
    in_hand(CEREAL, MOM, 'R', local=(0, -0.6, -1.7), rot=(math.radians(-140), 0, 0))
    h = headw(MOM)
    for j, o in enumerate(CRUMB):
        f = (t * 1.5 + j / len(CRUMB)) % 1.0; o.location = h + V((((j * 0.41) % 1.0 - 0.5) * 2.0 * f, 1.2 * f + 0.6, -0.2 - 2.4 * f * f))
    stand(DAD, (LX + 8.4, -0.4, 0), hto((LX + 8.4, -0.4), (LX + 2, COUCH_Y)), 'shock', armL=-10, armR=-10)
    stand(MAX, (LX + 10.4, 2.0, 0), hto((LX + 10.4, 2.0), (LX + 2, COUCH_Y)), 'shock', armL=-10, armR=-10)
    look(V((LX + 4.2, 6.4, 5.6)), V((LX + 3.4, COUCH_Y, 4.0)), 44)
shot(47, s47, 'cereal')
SISP0 = V((KX + 11.6, 6.0, 0)); SISP1 = V((KX + 9.6, -2.4, 0))
def sis_hold(sip=False):
    in_hand(MUG, SIS, 'R', local=(0, -0.6, -2.0), rot=(math.radians(-90), 0, 0))
    in_hand(BRIEF, SIS, 'L', local=(0, 0, -2.05), rot=(0, 0, 0), s_mul=0.6)
def s48(t, d):
    p = walk(SIS, SISP0, SISP1, 4.2, t, 'skeptic', armR=-110 if (t % 1.2) < 0.5 else -80, armL=-6)
    sis_hold()
    stand(DAD, KA + V((-0.4, 1.4, 0)), hto(KA, p), 'shock', armL=-10, armR=-10)
    stand(MAX, V((KX + 6.0, 0.6, 0)), hto((KX + 6.0, 0.6), p), 'shock', armL=-10, armR=-10)
    look(V((KX + 9.0, -10.4, 3.8)), p + V((0.0, 0.0, 2.4)), 52)
shot(48, s48, 'sister')
def s49(t, d):
    stand(SIS, SISP1, hto(SISP1, KA + V((-0.4, 1.4, 0))), 'smug', armR=-110 if t > 1.0 else -80, armL=-6, tilt=-16)
    sis_hold()
    stand(DAD, KA + V((-0.4, 1.4, 0)), hto(KA + V((-0.4, 1.4, 0)), SISP1), 'shock', armL=-10, armR=-10)
    cam_on(SIS, 5.0, 42, yaw=-30, dz=0.2, tdz=-0.2, t=t, d=d, amt=0.06)
shot(49, s49, 'honey')
def s50(t, d):
    stand(DAD, KA + V((0.4, 0.4, 0)), H_S + 0.25, 'shock', armL=-12, armR=-12, sideL=26, sideR=26)
    stand(MAX, KB + V((-0.2, -1.4, 0)), H_S - 0.25, 'worried', armL=-12, armR=-12, sideL=24, sideR=24)
    lk(V((KX + 9.4, -9.6, 5.6)), V((KX + 9.4, -8.6, 5.4)), V((KX + 9.4, 1.6, 4.2)), V((KX + 9.4, 1.6, 4.2)), 46, t, d)
shot(50, s50, 'cta')
