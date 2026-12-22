# ---------------------------------------------------------------- SHOTS (I SWALLOWED MY PHONE; cut on word onsets, plan.txt)
def W(k, n): return at(n, k - 1)
_look0 = look
_ROOMS = [(KX, 30, 22), (RX, 24, 18), (CX, 30, 24), (FX, 36, 26), (LX, 28, 22), (NX, 22, 18)]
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
def bellyw(dy=-0.6):
    bpy.context.view_layer.update(); return MAX['hip'].matrix_world @ V((0, dy, 0.95))
def mouthw(k=None):
    k = k or MAX; bpy.context.view_layer.update(); return k['neck'].matrix_world @ V((0, -0.7, HZ - 0.3))
BCOL = {'blue': (0.4, 0.6, 1.0), 'green': (0.4, 1.0, 0.5), 'red': (1.0, 0.35, 0.3), 'yellow': (1.0, 0.85, 0.4), 'white': (1.0, 1.0, 1.0)}
def belly(png, e=0.0, col='blue'):
    tex_swap(BELLY_M, png); BLIGHT.data.energy = e; BLIGHT.data.color = BCOL[col]
def shake(t, amp=6.0, rate=40.0): return amp * math.sin(t * rate)
def sp_reset():
    tex_swap(BELLY_M, 'b_off.png'); BLIGHT.data.energy = 0.0
def W(k, n): return at(n, k - 1)
# ---- places
MAXCAF = (FX + 0.0, 0.0); CAF_TOP = 2.0; CAFT_Z = 3.4
def max_caf(face='neutral', **kw): sitat(MAX, MAXCAF[0], MAXCAF[1], CAF_TOP, H_S, face, armL=kw.pop('armL', -70), armR=kw.pop('armR', -70), **kw)
def caf_kids(t, face='happy'):
    for k, (x, y, h) in zip(KIDS, [(FX - 3.6, 0.0, H_S), (FX + 3.8, 0.0, H_S), (FX - 1.8, -6.0, H_N), (FX + 2.2, -6.0, H_N), (FX + 7.0, 0.0, H_S)]):
        sitat(k, x, y, CAF_TOP, h, face, armL=-70 + 8 * math.sin(t * 5 + x), armR=-70)
CH_TOP = 2.05
def desk_seat(col, row): return (CX - 9 + col * 6, -6 + row * 5.0 - 2.2)
MAXD = desk_seat(1, 1)
KIDD = [desk_seat(0, 1), desk_seat(2, 1), desk_seat(2, 2), desk_seat(0, 2), desk_seat(3, 1)]
def max_desk(face='neutral', t=0.0, sh=0.0, **kw):
    sitat(MAX, MAXD[0], MAXD[1], CH_TOP, H_N + math.radians(sh * math.sin(t * 40)), face, armL=kw.pop('armL', -80), armR=kw.pop('armR', -80), **kw)
def class_kids(t, face='neutral', turn=0.0, mode='write'):
    for j, (k, (x, y)) in enumerate(zip(KIDS, KIDD)):
        h = H_N
        if turn > 0: h = H_N + (hto((x, y), (MAXD[0], MAXD[1])) - H_N) * turn
        if mode == 'write': aL, aR = -80, -80 + 10 * math.sin(t * 12 + j)
        elif mode == 'phone': aL, aR = -100, -100 + 6 * math.sin(t * 14 + j)
        elif mode == 'dance': aL, aR = -160 + 20 * math.sin(t * 8 + j), -160 - 20 * math.sin(t * 8 + j)
        elif mode == 'laugh': aL, aR = -60 + 10 * math.sin(t * 16 + j), -60
        else: aL, aR = -80, -80
        sitat(k, x, y, CH_TOP, h, face if isinstance(face, str) else face[j % len(face)], armL=aL, armR=aR, tilt=(8 * math.sin(t * 8 + j) if mode == 'dance' else 0))
        if mode == 'phone': in_hand(KPHONES[j], k, 'R', local=(0, -0.9, -1.9), rot=(math.radians(-60), 0, 0), s_mul=1.0)
def teacher(face='angry', h=None, **kw): stand(TEACH, V((CX + 1.5, 8.2, 0)), H_S if h is None else h, face, **kw)
MOMK = V((KX + 2.0, 7.0, 0))
KTAB_TOP = 3.4
MAXK = V((KX - 3.0, -5.6, 0))
MAXN = (NX - 0.4, 4.2); NURSEP = V((NX + 2.4, 1.8, 0))
MAXR = V((RX + 2.0, 7.0, 0))
COUCH_TOP = 2.1
def cable_bz(p0, pc, p1, n=16):
    p0, pc, p1 = V(p0), V(pc), V(p1); pts = [p0 * (1 - u) ** 2 + pc * 2 * u * (1 - u) + p1 * u * u for u in [k / n for k in range(n + 1)]]
    for k, o in enumerate(CABLE[:n]):
        a, b = pts[k], pts[k + 1]; dv = b - a; o.location = (a + b) * 0.5; o.rotation_euler = dv.to_track_quat('Z', 'Y').to_euler(); o.scale = (1, 1, max(dv.length, 1e-4) / 0.5)
FCAM = V((FX + 1.5, -9.5, 5.6))
# ===================================================== 1-10 lunch: I swallowed my phone
def s01(t, d):
    stand(MAX, V((FX + 0.0, 2.6, 0)), H_S, 'shock', armL=-60, armR=-60, roll=shake(t, 3))
    belly('b_notif.png', 260, 'blue'); bw = bellyw()
    cam_on(MAX, 5.2, 44, dz=-0.6, tdz=-1.2, t=t, d=d, amt=0.25)
shot(1, s01, 'hook')
def s02(t, d):
    stand(MAX, V((FX + 0.0, 2.6, 0)), H_S, 'smug', armL=-20, armR=-140 + 10 * math.sin(t * 6))
    belly('b_blue.png', 260, 'blue'); ui_at('wifi', bellyw(-1.2) + V((1.6, 0, 0.6)), pop(t, W(2, 5) - 0.05))
    cam_on(MAX, 6.4, 46, yaw=10, dz=-0.4, tdz=-0.9)
shot(2, s02, 'wifi')
def s03(t, d):
    caf_kids(t); max_caf('happy')
    look(FCAM + V((-6.0, -1.5, 4.0)) + V((1.4 * t, 0, 0)), V((FX - 1.0, 1.0, 3.0)), 60)
shot(3, s03, 'lunch')
def s04(t, d):
    caf_kids(t); max_caf('happy', armL=-100, armR=-115 + 6 * math.sin(t * 10), look=-0.15)
    in_hand(SANDW, MAX, 'L', local=(0, -0.9, -1.8), rot=(0, 0, 0)); in_hand(PHONE, MAX, 'R', local=(0, -0.9, -1.9), rot=(math.radians(-70), 0, 0))
    cam_on(MAX, 5.4, 44, yaw=-6, dz=-0.2, tdz=-1.2)
shot(4, s04, 'sandwich')
def s05(t, d):
    caf_kids(t); max_caf('smile', armL=-110, armR=-125 + 6 * math.sin(t * 10), look=-0.3)
    in_hand(SANDW, MAX, 'L', local=(0, -0.9, -1.8), rot=(0, 0, 0)); in_hand(PHONE, MAX, 'R', local=(0, -0.9, -1.9), rot=(math.radians(-70), 0, 0))
    m = (handw(MAX, 'L') + handw(MAX, 'R')) * 0.5; look(m + V((1.6, -4.2, 1.4)), m + V((0, 0, 0.4)), 40)
shot(5, s05, 'sametime')
def s06(t, d):
    caf_kids(t); max_caf('smug', armL=-110, armR=-125, look=-0.3)
    in_hand(SANDW, MAX, 'L', local=(0, -0.9, -1.8), rot=(0, 0, 0)); in_hand(PHONE, MAX, 'R', local=(0, -0.9, -1.9), rot=(math.radians(-70), 0, 0))
    cam_on(MAX, 3.6, 38, yaw=8, dz=0.0, tdz=0.0, t=t, d=d, amt=0.3)
shot(6, s06, 'mistake')
def s07(t, d):
    caf_kids(t); u = clamp(t / 0.35)
    max_caf('happy' if u < 1 else 'shock', armL=-110, armR=mix(-125, -165, u), look=0.0)
    in_hand(SANDW, MAX, 'L', local=(0, -0.9, -1.8), rot=(0, 0, 0))
    if t < 0.45: in_hand(PHONE, MAX, 'R', local=(0, -0.9, -1.9), rot=(math.radians(-90), 0, 0), s_mul=1.0 - 0.6 * u)
    cam_on(MAX, 4.0, 40, yaw=-20, dz=-0.3, tdz=-0.4)
shot(7, s07, 'bite')
def s08(t, d):
    caf_kids(t, 'shock'); max_caf('shock', armL=-110, armR=-150 + 10 * math.sin(t * 12), tilt=6 * math.sin(t * 20))
    in_hand(SANDW, MAX, 'L', local=(0, -0.9, -1.8), rot=(0, 0, 0))
    cam_on(MAX, 4.6, 42, yaw=6, dz=-0.2, tdz=-0.3)
shot(8, s08, 'gone')
def s09(t, d):
    max_caf('worried', armL=-30, armR=-30, look=-0.5); belly('b_off.png', 120 * (0.5 + 0.5 * math.sin(t * 8)), 'blue')
    b = bellyw(); look(b + V((1.0, -3.6, 0.6)), b, 34 - 6 * t)
shot(9, s09, 'inside')
def s10(t, d):
    caf_kids(t); max_caf('smile', armL=-110 if t > 0.5 else -60, armR=-60, roll=4 * math.sin(t * 4))
    in_hand(SANDW, MAX, 'L', local=(0, -0.9, -1.8), rot=(0, 0, 0))
    cam_on(MAX, 6.0, 44, yaw=-8, dz=-0.2, tdz=-0.8)
shot(10, s10, 'nothing')
# ===================================================== 11-20 math test: ringing, notifications
CCAM = V((CX + 3.0, 9.6, 7.2))
def s11(t, d):
    class_kids(t, 'neutral'); max_desk('neutral', armL=-80, armR=-80 + 8 * math.sin(t * 12)); teacher('neutral', armL=-3, armR=-3)
    look(CCAM + V((-0.6 * t, 0, 0)), V((CX - 2.0, -3.0, 3.0)), 60)
shot(11, s11, 'test')
def s12(t, d):
    class_kids(t, 'neutral'); r = t > W(12, 3) - 0.1
    max_desk('shock' if r else 'neutral', t, 4 if r else 0, armL=-80, armR=-80)
    if r: belly('b_ring.png', 220 * (0.6 + 0.4 * math.sin(t * 30)), 'white'); ui_at('ring', bellyw(-1.4) + V((1.4, 0, 1.0)), pop(t, W(12, 3) - 0.1) * (1 + 0.06 * math.sin(t * 40)))
    h = headw(MAX); look(V((MAXD[0] + 1.5, MAXD[1] + 7.0, 4.6)), h + V((0, 0, -1.4)), 44)
shot(12, s12, 'ringing')
def s13(t, d):
    class_kids(t, 'shock'); max_desk('shock', t, 8, armL=-150, armR=-150)
    belly('b_ring.png', 260 * (0.6 + 0.4 * math.sin(t * 30)), 'white')
    ui_at('ring', bellyw(-1.4) + V((1.6, 0, 1.2)), (1.2 if t > W(13, 2) else 0.9) * (1 + 0.08 * math.sin(t * 40))); ui_at('ring2', bellyw(-1.4) + V((-1.8, 0, 0.6)), pop(t, W(13, 2), 0.2) * 1.3)
    look(V((MAXD[0] + 1.0, MAXD[1] + 6.4 - 0.6 * t, 4.6)), headw(MAX) + V((0, 0, -1.0)), 48)
shot(13, s13, 'loud')
def s14(t, d):
    u = smooth(t / 0.4); class_kids(t, 'shock', turn=u, mode='none'); max_desk('worried', t, 3, armL=-100, armR=-100)
    belly('b_ring.png', 200, 'white'); teacher('skeptic')
    look(V((CX + 6.0, 7.6, 7.8)), V((CX - 2.0, -2.0, 3.0)), 58)
shot(14, s14, 'class')
def s15(t, d):
    class_kids(t, 'shock', turn=1.0, mode='none'); teacher('angry', armL=-3, armR=-100)
    ui_at('whose', above(TEACH, 1.8), pop(t, W(15, 3) - 0.1))
    cam_on(TEACH, 5.6, 48, yaw=8, dz=0.9, tdz=0.6)
shot(15, s15, 'teacher')
def s16(t, d):
    class_kids(t, 'shock', turn=1.0, mode='none'); max_desk('worried' if t < W(16, 5) else 'grin', armL=-40, armR=-60 if t < W(16, 5) else -35)
    belly('b_ring.png', 160, 'white'); ui_at('mystomach', above(MAX, 1.7), pop(t, W(16, 5) - 0.1))
    look(V((MAXD[0] + 1.2, MAXD[1] + 7.4, 5.0)), headw(MAX) + V((0, 0, -0.9)), 48)
shot(16, s16, 'notphone')
def s17(t, d):
    class_kids(t, 'shock', turn=1.0, mode='none'); max_desk('worried', armL=-60, armR=-60)
    belly('b_notif.png', 200, 'blue')
    for j in range(2): ui_at('ding%d' % j, bellyw(-1.2) + V((-1.6 + 3.2 * j, 0, 0.4 + 0.8 * j)), pop(t, 0.35 + 0.4 * j) * 0.9)
    look(V((MAXD[0] - 1.0, MAXD[1] + 6.0, 4.0)), bellyw() + V((0, 0, 0.6)), 42)
shot(17, s17, 'notif')
def s18(t, d):
    max_desk('shock', t, 3, armL=-60, armR=-60); belly('b_notif.png', 220, 'blue'); b = bellyw(-1.2)
    for j in range(3): ui_at('ding%d' % (j + 2), b + V((-1.5 + 1.5 * j, 0, 0.2 + 0.7 * j)), pop(t, W(18, j + 1) - 0.05, 0.15) * 0.9)
    look(b + V((0.6, 4.6, 0.6)), b + V((0, 0, 0.6)), 44)
shot(18, s18, 'ding')
def s19(t, d):
    class_kids(t, 'shock', turn=1.0, mode='none'); max_desk('shock', t, 2, armL=-150, armR=-150); belly('b_notif.png', 220, 'blue')
    ui_at('m47', above(MAX, 2.2), pop(t, 0.05) * (1 + 0.05 * math.sin(t * 20)))
    look(V((MAXD[0] + 2.0, MAXD[1] + 8.6, 6.0)), above(MAX, 0.6), 50)
shot(19, s19, 'm47')
def s20(t, d):
    class_kids(t, 'stars', turn=1.0, mode='none'); max_desk('shock', armL=-60, armR=-60); belly('b_blue.png', 900, 'blue')
    look(V((MAXD[0] + 5.0, MAXD[1] + 6.0, 5.4)), V((MAXD[0] + 1.0, MAXD[1] + 1.0, 3.2)), 54)
shot(20, s20, 'blue')
# ===================================================== 21-27 mom calls, stomach answers
def s21(t, d):
    stand(MOM, MOMK, H_S, 'happy', armL=-3, armR=-160 if t > 0.25 else -3, tilt=-10)
    if t > 0.25: in_hand(PHONE, MOM, 'R', local=(0.3, -0.5, -1.9), rot=(math.radians(-90), 0, math.radians(20)))
    cam_on(MOM, 6.4, 44, yaw=-14, dz=0.2, tdz=0.2)
shot(21, s21, 'momcall')
def s22(t, d):
    class_kids(t, 'shock', turn=1.0, mode='none'); a = t > W(22, 3) - 0.1
    max_desk('shock' if a else 'worried', t, 2, armL=-50, armR=-50); belly('b_speaker.png' if a else 'b_call.png', 240, 'green' if a else 'white')
    look(V((MAXD[0] + 0.8, MAXD[1] + 5.2, 3.8)), bellyw() + V((0, 0, 0.8)), 46)
shot(22, s22, 'answered')
def s23(t, d):
    max_desk('shock', armL=-50, armR=-50); belly('b_speaker.png', 260, 'green')
    b = bellyw(); look(b + V((0.6, 3.2, 0.3)), b, 34)
shot(23, s23, 'speaker')
def s24(t, d):
    stand(MOM, MOMK, H_S, 'happy', armL=-3, armR=-160, tilt=-10); in_hand(PHONE, MOM, 'R', local=(0.3, -0.5, -1.9), rot=(math.radians(-90), 0, math.radians(20)))
    ui_at('dmom', above(MOM, 1.8), pop(t, 0.05))
    cam_on(MOM, 5.4, 50, yaw=10, dz=1.0, tdz=0.8)
shot(24, s24, 'sweetie')
def s25(t, d):
    class_kids(t, 'shock', turn=1.0, mode='none'); max_desk('shock', armL=-165, armR=-165, tilt=0); belly('b_speaker.png', 260, 'green')
    ui_at('dbelly', headw(MAX) + V((0, 0.8, 1.7)), pop(t, W(25, 4) - 0.1))
    look(V((MAXD[0] + 1.2, MAXD[1] + 8.4, 5.0)), headw(MAX) + V((0, 0, -0.5)), 54)
shot(25, s25, 'stomachsaid')
def s26(t, d):
    class_kids(t, 'grin', turn=1.0, mode='laugh'); max_desk('cry', armL=-80, armR=-80); teacher('shock')
    look(V((CX + 6.0, 7.6, 7.8)), V((CX - 2.0, -2.0, 3.0)), 58)
shot(26, s26, 'heard')
def s27(t, d):
    class_kids(t, 'grin', turn=0.0, mode='phone'); max_desk('worried', armL=-60, armR=-60); belly('b_notif.png', 220, 'blue'); b = bellyw(-1.2)
    for j in range(5): ui_at('ding%d' % j, b + V((-2.4 + 1.2 * j, 0, 0.3 + 0.5 * (j % 3))), pop(t, 0.5 + 0.32 * j, 0.15) * 0.85)
    look(V((MAXD[0] + 7.0, MAXD[1] + 6.4, 6.4)) + V((-1.2 * t, 0, 0)), V((MAXD[0] + 1.6, MAXD[1] + 0.6, 3.0)), 58)
shot(27, s27, 'texting')
# ===================================================== 28-33 music, video, ad
def s28(t, d):
    max_desk('worried', armL=-60, armR=-60); sweat(MAX, t); belly('b_off.png', 0)
    look(V((MAXD[0] + 0.6, MAXD[1] + 5.8 - 0.5 * t, 4.6)), headw(MAX) + V((0, 0, -0.5)), 40)
shot(28, s28, 'worse')
def s29(t, d):
    class_kids(t, 'happy', turn=1.0, mode='dance'); max_desk('shock', t, 0, armL=-70, armR=-70, tilt=6 * math.sin(t * 8)); belly('b_music.png', 300, 'yellow')
    b = bellyw(-1.4)
    for j in range(4):
        f = (t * 0.8 + j / 4) % 1.0; ui_at('note%d' % j, b + V((-1.6 + 1.1 * j + 0.3 * math.sin(t * 3 + j), 0, 0.2 + 2.6 * f)), 0.9 * min(1, 4 * f, 4 * (1 - f)) + 1e-3)
    look(V((MAXD[0] + 2.6, MAXD[1] + 8.0, 5.0)), headw(MAX) + V((0, 0, -1.0)), 54)
shot(29, s29, 'music')
def s30(t, d):
    max_desk('shock', armL=-60, armR=-60); belly('b_video.png', 260, 'blue')
    b = bellyw(); look(b + V((-0.4, 3.4, 0.3)), b, 34)
shot(30, s30, 'video')
def s31(t, d):
    max_desk('skeptic', armL=-60, armR=-60); belly('b_ad5.png', 260, 'yellow')
    b = bellyw(); look(b + V((0.5, 4.4, 0.9)), b + V((0, 0, 0.6)), 40)
shot(31, s31, 'ad')
def ad_n(t_abs, t0_abs): return 'b_ad%d.png' % max(1, 5 - int((t_abs - t0_abs) / 0.55))
AD0 = [0.0]
def s32(t, d):
    max_desk('angry', armL=-60, armR=-110 + 12 * math.sin(t * 25)); tt = CUR_T[0]; belly(ad_n(tt, T0(30)), 260, 'yellow')
    b = bellyw(); look(b + V((0.3, 3.4, 0.4)), b, 36)
shot(32, s32, 'skip')
def s33(t, d):
    max_desk('angry', t, 2, armL=-115 + 14 * math.sin(t * 30), armR=-115 - 14 * math.sin(t * 30)); belly(ad_n(CUR_T[0], T0(30)), 260, 'yellow')
    look(V((MAXD[0] - 1.2, MAXD[1] + 6.4, 4.4)), headw(MAX) + V((0, 0, -1.0)), 46)
shot(33, s33, 'couldnt')
# ===================================================== 34-42 nurse, battery low
def nurse_steth(t):
    nh = headw(NURSE); stand(NURSE, NURSEP, hto(NURSEP, (MAXN[0], MAXN[1])), 'skeptic', armL=-3, armR=-95, lean=14)
    b = bellyw(-0.62); STETH.location = b; STETH.rotation_euler = (math.radians(90), 0, 0); tube(handw(NURSE, 'R'), b, 0.4)
def max_cot(face='neutral', **kw): sitat(MAX, MAXN[0], MAXN[1], NCOT_TOP, H_S, face, armL=kw.pop('armL', -20), armR=kw.pop('armR', -20), **kw)
def s34(t, d):
    max_cot('worried'); nurse_steth(t); belly('b_off.png', 60, 'blue')
    look(V((NX - 3.8, -5.6, 5.6)) + V((0.8 * t, 0, 0)), V((NX + 0.8, 3.0, 3.6)), 54)
shot(34, s34, 'nurse')
def s35(t, d):
    max_cot('shock'); stand(NURSE, NURSEP, H_S - 0.35, 'skeptic', armL=-3, armR=-120)
    ui_at('dmissed', above(NURSE, 1.8) + V((-1.7, 0, 0)), pop(t, 0.05))
    look(NURSEP + V((-1.6, -8.0, 4.4)), headw(NURSE) + V((-1.2, 0, -0.9)), 46)
shot(35, s35, 'missed')
def s36(t, d):
    max_cot('worried', armL=-30, armR=-30, look=0.0); MAX['neck'].rotation_euler = (math.radians(-28), 0, 0); belly('b_off.png', 80, 'red')
    cam_on(MAX, 4.4, 40, yaw=0, dz=0.4, tdz=-0.8, t=t, d=d, amt=0.2)
shot(36, s36, 'tiny')
def s37(t, d):
    max_cot('worried'); on = int(t * 4) % 2 == 0; belly('b_bat.png', 300 if on else 60, 'red')
    b = bellyw(); look(b + V((0.3, -3.2, 0.3)), b, 32)
shot(37, s37, 'battery')
def s38(t, d):
    max_cot('shock', armL=-160, armR=-160, roll=shake(t, 2)); belly('b_bat.png', 200, 'red'); sweat(MAX, t)
    cam_on(MAX, 3.6, 38, yaw=0, dz=0.1, tdz=0.0, t=t, d=d, amt=0.25)
shot(38, s38, 'died')
def tile_shot(t, nm, k_i):
    max_cot('cry', armL=-40, armR=-40); belly('b_bat.png', 200, 'red'); tears(MAX, t)
    for j, n in enumerate(['photos', 'games', 'streak'][:k_i + 1]):
        ui_at(n, above(MAX, 1.0) + V((-2.6 + 2.6 * j, 0, 0.6)), pop(t, 0.02, 0.18) if j == k_i else 1.0)
    look(V((MAXN[0] + 0.0, MAXN[1] - 10.0, 6.4)), above(MAX, 0.0), 52)
def s39(t, d): tile_shot(t, 'photos', 0)
shot(39, s39, 'photos')
def s40(t, d): tile_shot(t, 'games', 1)
shot(40, s40, 'games')
def s41(t, d): tile_shot(t, 'streak', 2)
shot(41, s41, 'streak')
def s42(t, d):
    max_cot('cry', armL=-150, armR=-150); belly('b_bat.png', 200, 'red'); tears(MAX, t)
    cam_on(MAX, 4.0, 40, yaw=10, dz=0.2, tdz=0.0, t=t, d=d, amt=0.2)
shot(42, s42, 'days')
# ===================================================== 43-47 the charger
CHG_P = V((KX + 1.0, -1.5, KTAB_TOP + 0.3))
def charger_on_table(): CHARGER.location = CHG_P; CHARGER.rotation_euler = (0, 0, 0.3); cable_bz(CHG_P + V((0.2, 0.2, -0.1)), CHG_P + V((2.4, 0.6, -0.4)), CHG_P + V((3.6, -1.0, -0.2)), 10)
def s43(t, d):
    stand(MAX, MAXK, H_N + 0.25, 'evil', armL=-10, armR=-10); stand(MOM, MOMK, H_S, 'smile'); charger_on_table(); belly('b_bat.png', 160, 'red')
    h = headw(MAX); look(h + V((-1.0, 3.6 - 1.0 * t, -0.2)), h + V((0, 0, -0.4)), 40)
shot(43, s43, 'onething')
def s44(t, d):
    charger_on_table(); stand(MAX, MAXK, H_N + 0.25, 'evil')
    look(CHG_P + V((-1.6, -3.4, 1.6)), CHG_P, 32 - 4 * t)
shot(44, s44, 'charger')
def s45(t, d):
    charger_on_table(); u = smooth(t / 0.3); stand(MOM, MOMK, H_S + (1 - u) * 1.2, 'skeptic', armL=-3, armR=-3)
    cam_on(MOM, 6.0, 42, yaw=-10, dz=0.3, tdz=0.3)
shot(45, s45, 'lookmom')
def s46(t, d):
    charger_on_table(); stand(MOM, MOMK, H_S, 'angry', armL=-3, armR=-95 + 6 * math.sin(t * 14), lean=6)
    ui_at('ddare', above(MOM, 1.8), pop(t, W(46, 3) - 0.1))
    cam_on(MOM, 6.4, 48, yaw=8, dz=0.8, tdz=0.8, t=t, d=d, amt=0.12)
shot(46, s46, 'dare')
def s47(t, d):
    u = clamp(t / 0.4); stand(MOM, MOMK, H_S, 'shock', armL=-150, armR=-150)
    p = MAXK + V((2.2, 2.6, 0)); stand(MAX, p, hto(p, MOMK), 'burp' if t > 0.5 else 'grin', armL=-3, armR=mix(-100, -160, u))
    m = mouthw(); CHARGER.location = m.lerp(m + V((0, 0, -0.2)), u) if u < 1 else HIDE; CHARGER.scale = (max(1e-3, 1 - u),) * 3
    cable_bz(m, m + V((0.3, -0.6, -2.0)), CHG_P + V((2.0, 0.0, -0.3)), 12); belly('b_charge.png', 300 * u, 'green')
    look(V((KX + 3.6, -10.2, 6.4)), V((KX + 0.6, 2.0, 4.4)), 54)
shot(47, s47, 'ate')
# ===================================================== 48-50 charging at night
NIGHT.update({'night', 'plugged', 'lamp'})
def max_plugged(t, face='happy'):
    stand(MAX, MAXR, H_S, face, armL=-3, armR=-3); m = mouthw()
    cable_bz(m, m + V((1.4, -1.2, -3.6)), SOCKET + V((0, -0.05, 0)), 16); belly('b_charge.png', 900, 'green')
def s48(t, d):
    max_plugged(t, 'happy'); look(V((RX + 0.5, -6.6, 5.0)), V((RX + 2.6, 6.4, 3.0)), 54)
shot(48, s48, 'night')
def s49(t, d):
    max_plugged(t, 'happy'); look(MAXR + V((-2.5, -6.0, 4.5)), headw(MAX) + V((0.8, 0, -1.2)), 46)
shot(49, s49, 'plugged')
def s50(t, d):
    max_plugged(t, 'sleep'); look(V((RX - 4.0, -7.0, 7.0)), V((RX + 1.5, 5.0, 3.0)), 60)
shot(50, s50, 'lamp')
# ===================================================== 51-54 hotspot, brother, update, CTA
def couch_scene(t, face_max='skeptic'):
    sitat(DAD, LX + 0.5, -4.0, COUCH_TOP, H_N + math.pi, 'happy', armL=-80, armR=-80 + 6 * math.sin(t * 14))
    LAPTOP.location = V((LX + 0.5, -5.4, 3.6)); LAPTOP.rotation_euler = (0, 0, math.pi)
def s51(t, d):
    sitat(DAD, LX + 0.5, -4.0, COUCH_TOP, H_S, 'happy', armL=-80, armR=-80 + 6 * math.sin(t * 14))
    LAPTOP.location = V((LX + 0.5, -2.6, 3.55)); LAPTOP.rotation_euler = (0, 0, math.pi)
    p = V((LX + 4.4, -1.2, 0)); stand(MAX, p, hto(p, (LX + 0.5, -4.0)), 'skeptic'); belly('b_blue.png', 260, 'blue')
    ui_at('hotspot', V((LX + 0.5, -2.6, 7.2)), pop(t, W(51, 4) - 0.1))
    look(V((LX + 2.6, 6.6, 6.2)), V((LX + 2.0, -2.6, 4.4)), 50)
shot(51, s51, 'hotspot')
def s52(t, d):
    p = V((LX + 3.0, -0.5, 0)); stand(MAX, p, H_N - 0.2, 'worried', armL=-30, armR=-30); belly('b_video.png', 260, 'blue')
    bp = p + V((0.2, 2.4, 0)); stand(BRO, bp, hto(bp, p), 'grin', armL=-90 + 8 * math.sin(t * 22), armR=-90 - 8 * math.sin(t * 22))
    look(V((LX + 8.0, 6.0, 4.2)), V((LX + 3.0, 0.8, 3.2)), 46)
shot(52, s52, 'brother')
def s53(t, d):
    stand(MAX, V((LX + 3.0, -0.5, 0)), H_N, 'shock', armL=-60, armR=-60); belly('b_update.png', 300, 'blue'); sparks(bellyw(-0.8), t, W(53, 5) - 0.1, 2.2)
    b = bellyw(); look(b + V((0.8, 5.0, 1.4)), b + V((0, 0, 0.6)), 40 - 4 * t)
shot(53, s53, 'update')
def s54(t, d):
    stand(MAX, V((LX + 3.0, -0.5, 0)), H_N, 'smug', armL=-3, armR=-3); belly('b_charge.png', 260, 'green')
    a = above(MAX, 1.2)
    ui_at('opt1', a + V((0, 0, 2.4)), pop(t, 0.1)); ui_at('or', a + V((0, 0, 1.45)), pop(t, 0.6)); ui_at('opt2', a + V((0, 0, 0.5)), pop(t, 1.1))
    look(V((LX + 3.4, 9.0, 7.4)), a + V((0, 0, 0.2)), 54)
shot(54, s54, 'cta')
