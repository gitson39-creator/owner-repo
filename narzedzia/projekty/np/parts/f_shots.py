# ---------------------------------------------------------------- SHOTS (MY PARENTS ARE NPCs; cut on word onsets, plan.txt)
def W(k, n): return at(n, k - 1)
_look0 = look
_ROOMS = [(KX, 30, 22), (RX, 24, 18)]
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
def lieat(k, x, y, top, h=0.0, face=None, **kw): lie(k, (x, y, top + 0.5 * k['s']), h, face, **kw)
def zzz(p, t):
    for k, o in enumerate(ZZZ):
        f = (t * 0.6 + k / 3) % 1.0; o.location = V(p) + V((0.6 + 0.8 * f, -0.2, 0.8 + 2.2 * f)); s_ = 0.4 + 0.6 * f; o.scale = (s_, s_, s_)
def stars(c, t, n=6, r=1.1):
    for k, o in enumerate(STARS[:n]):
        a = t * 6 + k * 2 * math.pi / n; o.location = V(c) + V((r * math.cos(a), r * math.sin(a), 0.15 * math.sin(a * 2)))
def sweat(k, t):
    h = headw(k); s = k['s']
    for j, o in enumerate(SWEAT):
        f = (t * 1.6 + j / 4) % 1.0; o.location = h + V(((0.7 if j % 2 else -0.7) * s, -0.3 * s, (0.5 - 1.2 * f) * s))
def sparks(c, t, t0=0.0, r=1.4):
    f = clamp((t - t0) / 0.45)
    if not 0 < f < 1: return
    for k, o in enumerate(SPARK):
        a = k * 2 * math.pi / len(SPARK); o.location = V(c) + V((r * f * math.cos(a), -0.2, r * f * math.sin(a))); s_ = 0.12 * (1 - f) + 0.02; o.scale = (s_,) * 3
def runpose(k, p, h, t, face=None, sp=3.2, **kw):
    c = math.sin(2 * math.pi * sp * t); pose(k, V(p), heading=h, legL=50 * c, legR=-50 * c, armL=kw.pop('armL', -55 * c), armR=kw.pop('armR', 55 * c), lean=kw.pop('lean', 8), **kw)
    if face: sf(k, face)
def pop(t, t0, dur=0.25): return back(clamp((t - t0) / dur)) if t >= t0 else 0.0
def glitch(t, rate=7.0): return 9.0 if int(t * rate) % 3 == 1 else (-6.0 if int(t * rate) % 5 == 2 else 0.0)
def above(k, dz=1.5): return headw(k) + V((0, 0, dz * k['s']))
# key places (kitchen KX)
MAXSEAT = (KX + 3.4, KTABLE.y + 3.4); SEAT_TOP = 2.175
MOMP = V((KX - 3.6, -0.2, 0)); MOM_H = 0.6
DADW = V((KX + 13.0, -3.0, 0))
MAXD = V((KX + 10.0, -3.8, 0))
MOMK = V((KX + 7.6, 3.2, 0)); DADK = V((KX + 11.2, 3.2, 0)); MAXK = V((KX + 9.4, -2.2, 0))
MENU_P = V((KX + 6.5, 3.0, 5.8))
FRIDGE = [o for o in bpy.data.objects if o.name.startswith('KFridge')]
FRIDGE_HOME = [o.location.copy() for o in FRIDGE]
def fridge_out(u):
    for o, h in zip(FRIDGE, FRIDGE_HOME): o.location = h + V((0, -4.3 * u, 0))
def plate_on(): PLATE.location = V((KX + 3.4, -0.6, 3.45))
def max_seat(face='neutral', **kw): sitat(MAX, MAXSEAT[0], MAXSEAT[1], SEAT_TOP, H_S, face, armL=kw.pop('armL', -70), armR=kw.pop('armR', -70), **kw)
def mom_npc(t, face='smile', h=MOM_H, **kw): stand(MOM, MOMP, h, face, armL=kw.pop('armL', -3), armR=kw.pop('armR', -3), roll=glitch(t), **kw)
def dad_bonk(t, rate=2.2, face='smile'):
    b = abs(math.sin(math.pi * rate * t)); c = math.sin(2 * math.pi * rate * t)
    pose(DAD, DADW + V((0.75 * b, 0, 0)), heading=H_E, legL=35 * c, legR=-35 * c, armL=-35 * c, armR=35 * c); sf(DAD, face)
    return b
def hs_on(k, hs): attach(hs, k['neck'], local=(0, -0.5, HZ + 0.12))
def hs_hand(k, hs): in_hand(hs, k, 'R', local=(0, -0.7, -2.0), rot=(0, 0, 0))
def ctl_hands(k, ctl, t, ph=0.0): in_hand(ctl, k, 'R', local=(0.6, -0.6, -1.9), rot=(math.radians(-60), 0, math.radians(-90)))
def kitchen_hole(): HOLE.location = HOLE_P
def rain(c, t, r=7.0, top=12.0):
    for k, o in enumerate(WATER):
        f = (t * 1.5 + k * 0.137) % 1.0; o.location = V(c) + V((r * (((k * 0.37) % 1.0) - 0.5) * 2, r * (((k * 0.61) % 1.0) - 0.5), top * (1 - f)))
def splash(c, t, n=16, r=2.0):
    for k, o in enumerate(SPLASH[:n]):
        f = (t * 2.2 + k / n) % 1.0; a = k * 2.4
        o.location = V(c) + V((r * f * math.cos(a), r * f * math.sin(a) * 0.6, 3.2 * f - 4.0 * f * f)); s_ = 0.5 * (1 - f) + 0.1; o.scale = (s_,) * 3
KCAM = V((KX + 3.0, -10.2, 6.4))
# ---- 1-9 dinner: mom on repeat
def s01(t, d):
    max_seat('shock', armL=-110, armR=-110); plate_on()
    mom_npc(t); dad_bonk(t)
    lk(KCAM + V((1.5, 0.2, 1.2)), KCAM + V((1.0, 1.4, 0.4)), V((KX + 2.5, 0, 4.0)), V((KX + 2.5, 0.5, 4.0)), 60, t, d)
shot(1, s01, 'hook')
def s02(t, d):
    max_seat('shock', armL=-150, armR=-150, roll=4 * math.sin(t * 30)); plate_on(); sweat(MAX, t)
    cam_on(MAX, 5.0, 44, yaw=-12, dz=0.3, tdz=-0.4, t=t, d=d, amt=0.08)
shot(2, s02, 'worse')
def s03(t, d):
    max_seat('neutral'); mom_npc(t, armR=-70 + 20 * clamp(t / 0.4)); dad_bonk(t)
    u = smooth(t / 0.5); PLATE.location = V((KX - 1.0, -0.6, 3.45)).lerp(V((KX + 3.4, -0.6, 3.45)), u)
    look(V((KX + 1.0, -8.6, 7.4)), V((KX + 0.5, 0, 3.8)), 56)
shot(3, s03, 'dinner')
def s04(t, d):
    max_seat('neutral'); plate_on(); mom_npc(t)
    cam_on(MOM, 8.0, 44, yaw=-15, dz=0.6, tdz=0.5)
    if t > W(4, 2): ui_at('dmorning', above(MOM, 1.75), 0.8 * pop(t, W(4, 2)))
shot(4, s04, 'mom1')
def s05(t, d):
    max_seat('skeptic', armR=-160 + 6 * math.sin(t * 20), armL=-60, look=0.25); plate_on()
    look(V((KX + 3.6, -5.6, 4.6)), V((KX + 5.4, 6.0, 6.4)), 58)
shot(5, s05, 'pm')
def s06(t, d):
    max_seat('skeptic', look=-0.6); plate_on(); mom_npc(t, h=hto(MOMP, MAXSEAT))
    hd = headw(MOM); look(V((KX + 6.8, 4.4, 6.6)), hd + V((0, 0, -0.6)), 50)
shot(6, s06, 'again')
def s07(t, d):
    max_seat('neutral'); plate_on(); mom_npc(t)
    cam_on(MOM, 8.0, 44, yaw=18, dz=0.6, tdz=0.5)
    ui_at('dmorning', above(MOM, 1.75), 0.8 * pop(t, 0.05))
shot(7, s07, 'mom2')
def s08(t, d):
    mom_npc(t * 2.0)
    cam_on(MOM, 3.6, 38, yaw=-10, dz=0.0, tdz=0.0, t=t, d=d, amt=0.35)
shot(8, s08, 'same')
def s09(t, d):
    sitat(MAX, MAXSEAT[0], MAXSEAT[1], SEAT_TOP, H_S, 'cry', armL=-80, armR=-80, tilt=38); plate_on(); mom_npc(t)
    look(V((KX - 0.4, -9.0, 6.2)), V((KX - 0.2, 0.0, 4.2)), 56)
    ui_at('x47', headw(MOM) + V((2.4, -0.6, 0.6)), pop(t, 0.1))
shot(9, s09, 'times')
# ---- 10-14 dad walks into the wall
def s10(t, d):
    max_seat('skeptic', look=-0.4); plate_on(); mom_npc(t)
    p = walk(DAD, (KX + 2.0, -6.0, 0), DADW, 10.5, t, 'smile')
    look(V((KX + 14.2, -9.8, 5.8)), V((KX + 7.5, -3.6, 4.0)), 56)
shot(10, s10, 'dad')
def s11(t, d):
    u = clamp(t / 0.35); b = dad_bonk(t + 0.25, 2.2)
    if t > 0.3: stars(headw(DAD) + V((0, 0, 0.8)), t)
    look(V((KX + 14.5, -9.0, 5.4)), V((KX + 13.4, -2.8, 4.4)), 46)
shot(11, s11, 'literally')
def s12(t, d):
    max_seat('skeptic', armL=-90, armR=-90, look=0.5); plate_on(); dad_bonk(t, 2.2); mom_npc(t)
    look(V((KX + 6.0, -9.8, 6.0)), V((KX + 11.2, -2.5, 4.4)), 58)
shot(12, s12, 'kept')
def s13(t, d):
    ts = [W(13, 0), W(13, 1), W(13, 2)]; b = 0.0
    for tb in ts:
        if t >= tb - 0.15: b = 1.0 - abs(math.sin(math.pi * clamp((t - tb + 0.15) / 0.3)))
    pose(DAD, DADW + V((0.75 * b + 0.05, 0, 0)), heading=H_E, legL=25 * math.sin(t * 14), legR=-25 * math.sin(t * 14)); sf(DAD, 'smile')
    stars(headw(DAD) + V((0, 0, 0.9)), t)
    hd = headw(DAD); look(V((KX + 14.5, hd.y - 5.0, hd.z + 0.4)), hd + V((0.2, 0, -0.3)), 42)
shot(13, s13, 'bonk')
def s14(t, d):
    sitat(MAX, MAXSEAT[0], MAXSEAT[1], SEAT_TOP, H_S, 'sleep', armL=-80, armR=-80, tilt=40); plate_on(); zzz(headw(MAX), t); dad_bonk(t, 2.2); mom_npc(t)
    look(V((KX + 4.0, -11.0, 6.8)), V((KX + 6.0, -1.0, 4.2)), 60)
    ui_at('h3', V((KX + 5.3, -4.4, 5.6)), 0.5 * pop(t, 0.05))
shot(14, s14, 'hours')
# ---- 15-20 press E to talk
def s15(t, d):
    dad_bonk(t, 2.2); walk(MAX, (KX + 6.0, -1.0, 0), MAXD, 7.5, t, 'skeptic')
    look(V((KX + 14.4, -9.8, 5.6)), V((KX + 10.6, -2.8, 3.8)), 54)
shot(15, s15, 'tried')
def s16(t, d):
    pose(DAD, DADW + V((0.4, 0, 0)), heading=H_E); sf(DAD, 'smile'); stand(MAX, MAXD, H_E - 0.3, 'shock' if t > 0.25 else 'skeptic')
    look(V((KX + 8.0, -11.0, 6.2)), V((KX + 12.6, -3.2, 5.8)), 50)
    ui_at('presse', above(DAD, 1.45), 0.7 * pop(t, 0.05))
shot(16, s16, 'box')
def s17(t, d):
    pose(DAD, DADW + V((0.4, 0, 0)), heading=H_E); sf(DAD, 'smile'); stand(MAX, MAXD, H_E - 0.3, 'skeptic', tilt=-20)
    p = above(DAD, 1.45); ui_at('presse', p, 0.7)
    look(p + V((-1.2, -7.6, -0.9)), p + V((-0.3, 0, -0.9)), 46)
shot(17, s17, 'saidpress')
def s18(t, d):
    pose(DAD, DADW + V((0.4, 0, 0)), heading=H_E); sf(DAD, 'smile'); stand(MAX, MAXD, H_E - 0.3, 'smug', armR=mix(-20, -130, t / 0.2), tilt=-15)
    p = above(DAD, 1.45); look(p + V((-2.6, -7.4, -0.6)), p + V((-0.1, 0, -0.9)), 50)
    ui_at('presse2' if t > 0.18 else 'presse', p, 0.7 * (1.0 + 0.15 * math.sin(clamp((t - 0.18) / 0.25) * math.pi))); sparks(p, t, 0.18)
shot(18, s18, 'pressede')
def s19(t, d):
    pose(DAD, DADW + V((0.4, 0, 0)), heading=H_E, look=-mix(0, 1.3, t / 0.25)); sf(DAD, 'smile'); stand(MAX, MAXD, H_E - 0.3, 'skeptic')
    p = above(DAD, 1.5); look(p + V((-2.4, -7.8, -1.0)), p + V((-0.2, 0, -1.0)), 50)
    ui_at('dweather', p, 0.65 * pop(t, W(19, 2) - 0.05))
shot(19, s19, 'weather')
def s20(t, d):
    pose(DAD, DADW + V((0.4, 0, 0)), heading=H_E, look=-1.3); sf(DAD, 'smile'); stand(MAX, MAXD, H_E - 0.6, 'cry', armL=-150, armR=-150, sideL=20, sideR=20)
    rain(V((KX + 11.0, -3.4, 0)), t, 4.5, 12.0)
    look(V((KX + 7.4, -11.4, 5.4)), V((KX + 11.0, -3.4, 4.2)), 52)
shot(20, s20, 'raining')
# ---- 21-29 the settings menu
def s21(t, d):
    walk(MAX, (KX + 8.0, -1.0, 0), (KX + 6.0, -6.4, 0), 5.0, t, 'smug')
    look(V((KX + 5.2, -12.6, 4.2)), V((KX + 6.6, -3.0, 4.2)), 52)
shot(21, s21, 'normal')
def s22(t, d):
    plate_on(); stand(MAX, (KX + 1.0, -5.4, 0), H_N, 'skeptic', lean=-35 if int(t * 3) % 2 == 0 else -15, look=0.5 * math.sin(t * 6))
    look(V((KX - 4.0, -9.4, 4.6)), V((KX + 1.0, -3.6, 2.4)), 52)
shot(22, s22, 'settings')
def s23(t, d):
    u = smooth((t - 0.25) / 0.8); fridge_out(u)
    stand(MAX, V((KX + 13.4, 5.6 - 4.3 * u, 0)), H_N, 'angry' if u < 0.95 else 'shock', armL=-95, armR=-95, lean=-12 * (1 - u) + 4)
    look(V((KX + 6.0, -2.4, 9.6)), V((KX + 13.2, 7.4, 3.8)), 54)
shot(23, s23, 'fridge')
def s24(t, d):
    fridge_out(1.0); stand(MAX, V((KX + 13.5, 9.0, 0)), H_N, 'shock', armR=mix(-40, -95, t / 0.2))
    g = V((KX + 13.5, 10.6, 4.0)); sparks(g + V((0, -0.4, 0)), t, 0.2, 1.6)
    look(V((KX + 11.6, 3.6, 6.6)), g + V((-0.3, 0, 0.0)), 50)
shot(24, s24, 'button')
def s25(t, d):
    fridge_out(1.0); stand(MAX, V((KX + 8.6, -2.0, 0)), H_N, 'shock', tilt=-22)
    look(V((KX + 7.6, -11.6, 4.0)), MENU_P + V((0, 0, -0.6)), 58)
    ui_at('menu', MENU_P, pop(t, 0.0, 0.35)); sparks(MENU_P, t, 0.0, 3.0)
shot(25, s25, 'menu')
def s26(t, d):
    fridge_out(1.0); p = MENU_P; look(p + V((0.0, -11.0, 0.9)), p + V((0.0, 0, 0.9)), 44); ui_at('mom', p, 0.8)
shot(26, s26, 'mommenu')
def s27(t, d):
    fridge_out(1.0); p = MENU_P; look(p + V((0.0, -11.0, -0.9)), p + V((0.0, 0, -0.9)), 44); ui_at('mom', p, 0.8)
shot(27, s27, 'dialogue')
def s28(t, d):
    fridge_out(1.0); stand(MAX, V((KX + 8.2, -1.4, 0)), H_N + 0.3, 'evil', armR=-120 + 8 * math.sin(t * 18), tilt=-18)
    look(V((KX + 9.6, -10.6, 5.0)), MENU_P + V((0.4, 0, -1.2)), 54); ui_at('dad2' if t > W(28, 4) else 'dad', MENU_P, 1.0 + 0.1 * math.sin(clamp((t - W(28, 4)) / 0.25) * math.pi))
shot(28, s28, 'speed')
def s29(t, d):
    stand(MAX, V((KX + 8.2, -1.4, 0)), H_S, 'worried'); sweat(MAX, t)
    cam_on(MAX, 4.6, 42, yaw=8, dz=0.2, tdz=-0.2)
shot(29, s29, 'bad')
# ---- 30-32 dad at speed 100: wall, yard, pool
def s30(t, d):
    ty = W(30, 5)
    if t < ty:
        x = KX + 4.0 + 26.0 * t; kitchen_hole() if x > KX + 13.8 else None
        if x < KX + 14.2: runpose(DAD, V((x, -3.0, 0)), H_E, t, 'smile', sp=5.0, lean=18)
        if x > KX + 13.8:
            f = t - (13.8 - 4.0) / 26.0
            for k, o in enumerate(DEBRIS):
                o.location = HOLE_P + V((1.0 + 6.0 * f, -1.6 + 3.2 * ((k * 0.37) % 1), 2.5 * ((k * 0.61) % 1) - 1.0 + 3.0 * f - 6.0 * f * f)); o.rotation_euler = (k + t * 9, t * 7, k)
        look(V((KX + 6.0, -11.0, 5.0)), V((KX + 12.0, -2.6, 3.8)), 58)
    else:
        u = t - ty; x = YX - 30.0 + 30.0 * u
        runpose(DAD, V((x, -6.0, 0)), H_E, t, 'smile', sp=5.0, lean=18)
        look(V((x + 6.0, -18.0, 4.0)), V((x + 1.0, -6.0, 3.2)), 50)
shot(30, s30, 'ran')
def s31(t, d):
    x = POOLC.x - 12.0 + 26.0 * t; inp = abs(x - POOLC.x) < POOL_W / 2
    runpose(DAD, V((x, POOLC.y, POOL_Z - 2.6 if inp else 0.0)), H_E, t, 'smile', sp=5.0, lean=18)
    if inp or t > 0.25: splash(V((x - 0.5, POOLC.y, POOL_Z)), t, 16, 2.4)
    look(V((POOLC.x - 2.0, POOLC.y - 17.0, 5.0)), V((POOLC.x + 0.5, POOLC.y, 1.6)), 56)
shot(31, s31, 'pool')
def s32(t, d):
    x = POOLC.x - 2.0 + 3.0 * t
    runpose(DAD, V((x, POOLC.y, POOL_Z - 2.6)), H_S + 0.5, t, 'smile', sp=4.0, lean=10); splash(V((x, POOLC.y - 0.4, POOL_Z)), t, 12, 1.6)
    cam_on(DAD, 7.0, 46, yaw=-10, dz=0.6, tdz=-0.6)
    ui_at('dweather', above(DAD, 1.5), pop(t, W(32, 2) - 0.05))
shot(32, s32, 'still')
# ---- 33-38 mom sees the menu; the headsets come off
def s33(t, d):
    fridge_out(1.0); kitchen_hole(); stand(MAX, V((KX + 8.2, -1.4, 0)), H_N - 0.3, 'evil', armL=-120 + 8 * math.sin(t * 18), tilt=-18)
    look(V((KX + 3.6, -10.6, 5.2)), MENU_P + V((-0.2, 0, -1.0)), 54); ui_at('mom2' if t > W(33, 5) - 0.05 else 'mom', MENU_P, 1.0 + 0.1 * math.sin(clamp((t - W(33, 5)) / 0.25) * math.pi))
shot(33, s33, 'unlimited')
def s34(t, d):
    plate_on(); u = smooth(t / 0.5); stand(MOM, MOMP, mix(MOM_H, -0.25, u), 'smile' if t < 0.6 else 'skeptic', look=0.0)
    cam_on(MOM, 4.4, 40, yaw=0, dz=0.1, tdz=-0.1)
shot(34, s34, 'looked')
def s35(t, d):
    plate_on(); stand(MOM, MOMP, -0.25, 'smug', armL=-20, armR=-110 + 10 * math.sin(t * 8))
    look(V((KX - 1.0, -10.0, 6.6)), headw(MOM) + V((0.3, 0, 0.1)), 50)
    ui_at('dfinally', above(MOM, 1.8), 0.85 * pop(t, 0.05))
shot(35, s35, 'finally')
def s36(t, d):
    kitchen_hole(); stand(DAD, DADK, H_N, None, armL=-3, armR=-3); sf(DAD, 'smile'); hs_on(DAD, HS1)
    look(V((KX + 10.0, 9.8, 5.6)), DADK + V((0, 0, 4.4)), 50)
shot(36, s36, 'stopped')
def s37(t, d):
    kitchen_hole(); u = smooth(t / 0.35); v = smooth((t - 0.55) / 0.35)
    stand(DAD, DADK, mix(H_N, 2 * math.pi, u), 'smug' if v > 0.5 else 'neutral', armR=mix(-3, -175, smooth((t - 0.3) / 0.25)) if v < 0.05 else mix(-175, -50, v), armL=-3)
    if v < 0.05: hs_on(DAD, HS1)
    else: hs_hand(DAD, HS1)
    cam_on(DAD, 5.4, 44, yaw=-8, dz=0.0, tdz=-0.6)
shot(37, s37, 'headset')
def s38(t, d):
    kitchen_hole(); v = smooth((t - 0.3) / 0.3)
    stand(MOM, MOMK, H_S, 'smug' if v > 0.5 else 'neutral', armR=mix(-175, -50, v), armL=-3)
    if v < 0.05: hs_on(MOM, HS2)
    else: hs_hand(MOM, HS2)
    stand(DAD, DADK, H_S, 'smug', armR=-50); hs_hand(DAD, HS1)
    look(V((KX + 8.2, -6.6, 5.6)), MOMK + V((0.8, 0, 4.4)), 50)
shot(38, s38, 'momhs')
# ---- 39-47 the twist: I am the NPC
def parents_back(face='smug', hs=True):
    stand(MOM, MOMK, H_S, face, armR=-50); stand(DAD, DADK, H_S, face, armR=-50)
    if hs: hs_hand(MOM, HS2); hs_hand(DAD, HS1)
def s39(t, d):
    kitchen_hole(); parents_back()
    stand(MAX, MAXK, H_S, 'shock', tilt=-10, roll=3 * math.sin(t * 30))
    look(headw(MAX) + V((1.0, -4.4, 0.3)), headw(MAX) + V((0, 0, -0.2)), 44)
shot(39, s39, 'saw')
def s40(t, d):
    kitchen_hole(); parents_back(); stand(MAX, MAXK, H_S, 'shock', tilt=-28)
    h = headw(MAX); u = smooth(t / d); look(h + V((0.8, -4.6, 0.4 + 1.6 * u)), h + V((0, 0, 0.2 + 2.0 * u)), 46)
shot(40, s40, 'above')
def s41(t, d):
    kitchen_hole(); parents_back(); stand(MAX, MAXK, H_S, 'shock', tilt=-30, armL=-20, armR=-20, sideL=25, sideR=25)
    p = above(MAX, 1.7); look(V((KX + 10.4, -10.4, 6.4)), p + V((0, 0, -1.4)), 50)
    ui_at('tagmax', p, pop(t, 0.05, 0.3)); sparks(p, t, 0.05, 1.8)
shot(41, s41, 'tag')
def s42(t, d):
    kitchen_hole(); parents_back('smug'); stand(MAX, MAXK, H_N, 'shock')
    ui_at('tagmax', above(MAX, 1.7), 1.0)
    look(V((KX + 7.0, -9.6, 5.0)), V((KX + 9.4, 2.0, 4.4)), 54)
shot(42, s42, 'werent')
def s43(t, d):
    kitchen_hole(); stand(MAX, MAXK, H_S, 'cry', armL=-150, armR=-150, sideL=10, sideR=10)
    cam_on(MAX, 4.2, 42, yaw=10, dz=0.2, tdz=-0.1)
shot(43, s43, 'iwas')
def s44(t, d):
    kitchen_hole(); stand(MOM, MOMK, H_S, 'grin', armL=-60, armR=-60); stand(DAD, DADK, H_S, 'grin', armL=-60, armR=-60)
    ctl_hands(MOM, CTL2, t); ctl_hands(DAD, CTL1, t)
    look(V((KX + 9.4, -6.8, 6.0)), V((KX + 9.4, 3.2, 5.4)), 52)
    ui_at('tagp1', above(MOM, 1.6), pop(t, 0.0)); ui_at('tagp2', above(DAD, 1.6), pop(t, 0.08))
shot(44, s44, 'players')
def s45(t, d):
    kitchen_hole(); wig = math.sin(t * 9)
    stand(MOM, MOMK, H_S, 'grin', armL=-60 + 6 * wig, armR=-60 - 6 * wig); stand(DAD, DADK, H_S, 'grin', armL=-60 - 6 * wig, armR=-60 + 6 * wig)
    ctl_hands(MOM, CTL2, t); ctl_hands(DAD, CTL1, t)
    x = KX + 9.4 + 2.2 * (1 if int(t * 2.5) % 2 else -1) * smooth(((t * 2.5) % 1.0) / 0.3)
    stand(MAX, V((x, -2.2, 0)), H_S + (0.8 if int(t * 2.5) % 2 else -0.8), 'neutral', armL=-90 if int(t * 5) % 2 else -3, armR=-3 if int(t * 5) % 2 else -90)
    ui_at('tagmax', above(MAX, 1.7), 1.0)
    look(V((KX + 9.4, 7.5, 6.5)), V((KX + 9.4, -2.2, 3.2)), 58)
shot(45, s45, 'playing')
def s46(t, d):
    kitchen_hole(); stand(MOM, MOMK, H_S, 'evil', armL=-60 + 8 * math.sin(t * 30), armR=-60 - 8 * math.sin(t * 30)); ctl_hands(MOM, CTL2, t)
    h = headw(MOM); look(h + V((1.4, -6.8, -0.4)), h + V((0.2, 0, -1.4)), 48)
shot(46, s46, 'typed')
def s47(t, d):
    kitchen_hole(); stand(MOM, MOMK, H_S, 'smug', armL=-60, armR=-60); stand(DAD, DADK, H_S, 'smug', armL=-60, armR=-60); ctl_hands(MOM, CTL2, t); ctl_hands(DAD, CTL1, t)
    stand(MAX, MAXK, H_S, 'neutral', tilt=-12 if t < 0.8 else 0)
    p = above(MAX, 1.9); ui_at('quest', p, pop(t, W(47, 3) - 0.1, 0.3)); sparks(p, t, W(47, 3) - 0.1, 2.0)
    look(V((KX + 9.8, -10.8, 6.2)), p + V((0, 0, -1.8)), 50)
shot(47, s47, 'quest')
# ---- 48-49 cleaning my room
def max_sweep(t, face='neutral'):
    sw = math.sin(t * 9); p = V((RX + 1.0, -1.0, 0))
    stand(MAX, p, H_S + 0.6 + 0.25 * sw, face, armL=-60, armR=-70, lean=8)
    in_hand(BROOM, MAX, 'R', local=(0, -0.6, -1.6), rot=(math.radians(-25), 0, 0))
    return p
def s48(t, d):
    p = max_sweep(t); n = int(t * 4.5)
    for k, o in enumerate(MESSI):
        if k >= n: o.location = MESS_P[k]; o.rotation_euler = (0, 0, k * 0.7)
    ui_at('quest', above(MAX, 1.9), 1.0)
    look(V((RX + 3.0, -11.6, 6.4)), p + V((0, 0, 3.0)), 56)
shot(48, s48, 'cantstop')
def s49(t, d):
    p = max_sweep(t, 'worried'); MAX['neck'].rotation_euler = (0, 0, -0.6)
    stand(MOM, V((RX + 6.5, 4.0, 0)), H_S - 0.4, 'smug', armL=-60, armR=-60); stand(DAD, V((RX + 9.5, 3.4, 0)), H_S - 0.4, 'smug', armL=-60, armR=-60)
    ctl_hands(MOM, CTL2, t); ctl_hands(DAD, CTL1, t)
    ui_at('quest', above(MAX, 1.9), 1.0); ui_at('tagp1', above(MOM, 1.6), 1.0); ui_at('tagp2', above(DAD, 1.6), 1.0)
    look(V((RX + 2.5, -11.2, 6.0)), V((RX + 4.6, 1.0, 4.0)), 58)
shot(49, s49, 'cta')
