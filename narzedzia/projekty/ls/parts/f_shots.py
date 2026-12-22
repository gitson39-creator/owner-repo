# ---------------------------------------------------------------- SHOTS (I GOT LOCKED IN MY SCHOOL FOR 100 DAYS; cut on word onsets, plan.txt)
_look0 = look
_ROOMS = [(KX, 30, 22), (RX, 24, 18), (CX, 30, 24), (FX, 36, 26), (LX, 28, 22), (OX, 40, 30), (HX, 60, 16), (GX, 50, 36), (BX, 40, 30), (QX, 16, 12)]
def look(pos, tgt, fov, roll=0.0):
    """keep the camera inside the room (front walls are solid): slide it forward and widen the lens a little"""
    pos = Vector(pos)
    for x0, w, d in _ROOMS:
        if abs(pos.x - x0) < w / 2 and pos.y < -d / 2 + 0.9:
            dy = (-d / 2 + 0.9) - pos.y; fov = min(70, fov + 2.2 * dy); pos.y = -d / 2 + 0.9
    _look0(pos, tgt, fov, roll)
V = Vector
H_N = math.pi; H_S = 0.0; H_E = math.pi / 2; H_W = -math.pi / 2
def W(k, n): return at(n, k - 1)
def mix(a, b, k): return a + (b - a) * clamp(k)
def sitat(k, x, y, top, h=0.0, face=None, **kw): sit(k, (x, y, top - 1.3 * k['s']), h, face, **kw)
def floorsit(k, x, y, h=0.0, face=None, **kw): sit(k, (x, y, 0.2 * k['s'] - 0.05), h, face, **kw)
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
def shake(t, amp=6.0, rate=40.0): return amp * math.sin(t * rate)
def zzz(p, t, j=0):
    for k in range(2):
        o = ZZZ[(2 * j + k) % len(ZZZ)]; f = (t * 0.6 + k / 2 + j * 0.13) % 1.0; o.location = V(p) + V((0.6 + 0.8 * f, -0.2, 0.8 + 2.2 * f)); s_ = 0.4 + 0.6 * f; o.scale = (s_,) * 3
def confetti(c, t, r=8.0, top=10.0):
    for k, o in enumerate(CONF):
        f = (t * 0.7 + k * 0.137) % 1.0; o.location = V(c) + V((r * (((k * 0.37) % 1.0) - 0.5) * 2, r * (((k * 0.61) % 1.0) - 0.5), top * (1 - f))); o.rotation_euler = (t * 5 + k, t * 3, k)
def lamp(p, e=2500.0, col=(1.0, 0.85, 0.6)):
    NL.location = V(p); NL.data.energy = e; NL.data.color = col
def ls_reset():
    MLDOOR.rotation_euler = (0, 0, 0); FRZDOOR.rotation_euler = (0, 0, 0); JELLO.location.z = JELLO_Z0; JELLO.scale = (1, 1, 1)
    TCPIC.location = V((TCX, 7.7, 2.2)); VGRATE.location = V((VX, 49.0, 2.5)); KEVIN.hide_render = True
    for g, dx in zip(TROPHIES, (-1.9, -0.9, 0.9, 1.9)): g.location = V((TCX + dx, 7.2, 4.66)); g.rotation_euler = (0, 0, 0)
    for k, o in enumerate(GMATS): o.location = V((GX + 16.0, 12.0 - k * 4.2, 0.3)); o.rotation_euler = (0, 0, 0)
    FRZ.location = V((FX - 14.0, 8.0, 0)); FRZ.rotation_euler = (0, 0, 0)
    for c in FORT.children: c.hide_render = False
def faceplant(k, p, h, u, face='shock'):
    s = k['s']; pose(k, V(p) + V((0, 0, -1.55 * s * u)), heading=h, lean=88 * u, armL=-170 * u, armR=-170 * u); sf(k, face)
def lockdoor(a): MLDOOR.rotation_euler = (0, 0, math.radians(-a))
def ui_pop(nm, p, t, t0=0.05, k=1.0): ui_at(nm, p, pop(t, t0) * k)
def held(o, k, side='R', local=(0, -0.9, -1.9), rot=(math.radians(-70), 0, 0), s_mul=1.0): in_hand(o, k, side, local=local, rot=rot, s_mul=s_mul)
NIGHTB = (0.6, 0.7, 1.0)
HY = 2.5                       # hallway standing line
def hcam(x, t=0.0, d=1.0, dist=9.0, z=5.2, tz=4.0, fov=50, push=0.0):
    u = clamp(t / max(d, 1e-3)); look(V((x, HY - dist + push * u, z)), V((x, HY + 3.0, tz)), fov)
def kids_run(t, x0, y0, dirx=1.0, face='grin', spread=3.0):
    for j, k in enumerate(KIDS):
        p = V((x0 + dirx * (t * 6.0 - j * 2.2) % 30 - 15 * dirx if False else x0 + dirx * (j * 3.2 - 6.0 + t * 5.0), y0 + spread * ((j % 3) - 1), 0))
        c = math.sin(2 * math.pi * 2.6 * t + j); pose(k, p, heading=H_E if dirx > 0 else H_W, legL=45 * c, legR=-45 * c, armL=-160 + 20 * c, armR=-160 - 20 * c); sf(k, face)
# ===================================================== CHAPTER 1: the locker
NIGHT.update({'hook', 'nobody', 'opened', 'pushed', 'kick', 'bang', 'face', 'hall', 'clock', 'frontdoor', 'backdoor', 'windows', 'sign', 'hundred', 'phone', 'battery', 'called', 'alone', 'summer', 'worry', 'dark', 'smell', 'eyes'})
def s_hook(t, d):
    CHAIN.location = V((FDX, 7.1, 3.6)); stand(MAX, V((FDX - 0.6, 4.2, 0)), H_S + 0.25, 'shock', armL=-150 + 10 * math.sin(t * 30), armR=-150 - 10 * math.sin(t * 30))
    lamp((FDX + 2.0, 1.0, 7.0), 2200, NIGHTB); ui_pop('locked', V((FDX + 1.6, 6.6, 8.6)), t, 0.4)
    look(V((FDX + 1.6, -4.0 + 1.6 * clamp(t / d), 5.4)), V((FDX + 0.2, 5.0, 4.6)), 50)
shot(1, s_hook, 'hook')
def s_nobody(t, d):
    floorsit(MAX, MLX + 2.2, 5.4, H_S, 'cry', armL=-60, armR=-60); tears(MAX, t); lamp((MLX + 2, 0, 7), 1600, NIGHTB)
    look(V((MLX + 3.0, -4.6, 4.4)), V((MLX + 2.2, 5.4, 2.8)), 46)
shot(2, s_nobody, 'nobody')
def s_lastday(t, d):
    for j, k in enumerate(KIDS):
        p = V((SCX - 6.0 + j * 3.0, 22.0 - 5.0 * t - (j % 2) * 1.5, 0)); c = math.sin(2 * math.pi * 2.6 * t + j)
        pose(k, p, heading=H_S, legL=45 * c, legR=-45 * c, armL=-165 + 15 * c, armR=-165 - 15 * c); sf(k, 'grin')
    walk(MAX, V((SCX + 1.5, 20.0, 0)), V((SCX + 1.5, 10.0, 0)), 4.0, t, 'happy'); walk(LEO, V((SCX - 1.2, 20.5, 0)), V((SCX - 1.2, 10.5, 0)), 4.0, t, 'grin', ph=1.0)
    confetti(V((SCX, 14.0, 0)), t, 10.0, 12.0)
    look(V((SCX + 3.0, -6.0, 5.0)), V((SCX, 18.0, 6.0)), 52)
shot(3, s_lastday, 'lastday')
def s_crazy(t, d):
    for j, k in enumerate(KIDS):
        x = HX - 14.0 + j * 4.5 + 1.5 * math.sin(t * 3 + j); c = math.sin(t * 12 + j); stand(k, V((x, 1.5 + (j % 2) * 2.0, 0.6 * abs(math.sin(t * 8 + j)))), H_S + 0.3 * math.sin(t * 2 + j), 'grin', armL=-165 + 20 * c, armR=-165 - 20 * c)
    confetti(V((HX - 4.0, 2.0, 0)), t, 12.0, 12.0)
    look(V((HX - 4.0, -6.5, 6.0)), V((HX - 4.0, 5.0, 4.6)), 56)
shot(4, s_crazy, 'crazy')
def s_leo(t, d):
    stand(MAX, V((MLX - 1.8, 4.2, 0)), H_S + 0.5, 'happy'); stand(LEO, V((MLX + 1.6, 4.0, 0)), H_S - 0.5, 'smug', armL=-3, armR=-100 + 10 * math.sin(t * 8))
    ui_pop('d_bet', above(LEO, 1.9) + V((-1.2, 0, 0)), t, W(5, 4) - 0.1)
    look(V((MLX, -4.5, 6.0)), V((MLX, 4.0, 5.0)), 50)
shot(5, s_leo, 'leo')
def s_easy(t, d):
    stand(MAX, V((MLX - 1.8, 4.2, 0)), H_S, 'smug', armL=-3, armR=-150); cam_on(MAX, 5.0, 42, yaw=8, dz=0.3, tdz=0.0)
shot(6, s_easy, 'easy')
def s_squeeze(t, d):
    u = clamp(t / d); lockdoor(105); p = V((MLX, 4.6, 0)).lerp(V((MLX, 7.2, 0)), smooth(clamp(u * 1.4)))
    stand(MAX, p, H_N if u < 0.55 else H_S, 'grin', armL=-30, armR=-30); stand(LEO, V((MLX + 2.6, 3.6, 0)), H_W + 0.5, 'smug')
    look(V((MLX + 3.5, -2.5, 5.4)), V((MLX, 6.0, 4.0)), 48)
shot(7, s_squeeze, 'squeeze')
def locker_in(face, t):
    lockdoor(170); stand(MAX, V((MLX, 7.25, 0)), H_S, face, armL=-10, armR=-10); lamp((MLX + 0.3, 5.0, 5.0), 350, (0.85, 0.9, 1.0))
def s_dark(t, d): locker_in('worried', t); look(V((MLX + 0.2, 3.4, 4.6)), headw(MAX) + V((0, 0, -0.3)), 40)
shot(8, s_dark, 'dark')
def s_smell(t, d): locker_in('skeptic' if t < 0.6 else 'burp', t); look(V((MLX - 0.2, 3.8, 4.5)), headw(MAX) + V((0, 0, -0.2)), 36)
shot(9, s_smell, 'smell')
def s_scare(t, d):
    stand(LEO, V((MLX + 1.8, 4.0, 0)), H_W + 0.4, 'smug', armL=-90, armR=-100); look(V((MLX + 3.0, -3.0, 5.6)), V((MLX + 0.8, 5.5, 4.4)), 48)
shot(10, s_scare, 'scare')
def s_eyes(t, d): locker_in('blink' if t < 0.6 else 'sleep', t); zzz(headw(MAX), t); look(V((MLX + 0.1, 3.6, 4.6)), headw(MAX) + V((0, 0, -0.3)), 38)
shot(11, s_eyes, 'eyes')
def s_opened(t, d): locker_in('shock', t); look(V((MLX, 3.2 + 0.4 * t, 4.6)), headw(MAX) + V((0, 0, -0.2)), 36)
shot(12, s_opened, 'opened')
def s_pushed(t, d):
    lockdoor(abs(shake(t, 2.0, 30))); lamp((MLX + 2, 1.0, 6.0), 1400, NIGHTB); look(V((MLX + 1.6, -1.5, 4.6)), V((MLX, 6.6, 3.8)), 46)
shot(13, s_pushed, 'pushed')
def s_kick(t, d):
    lockdoor(abs(shake(t, 5.0, 45))); lamp((MLX + 2, 1.0, 6.0), 1400, NIGHTB); look(V((MLX - 1.4, -0.5, 3.6)), V((MLX, 6.6, 3.4)), 44, roll=shake(t, 2.0, 30))
shot(14, s_kick, 'kick')
def s_bang(t, d):
    lockdoor(mix(0, 115, t / 0.12)); lamp((MLX + 2, 1.0, 6.0), 1400, NIGHTB); ui_pop('bang', V((MLX + 1.0, 5.4, 6.0)), t, 0.0)
    look(V((MLX + 1.0, -2.0, 4.2)), V((MLX, 6.6, 3.8)), 50, roll=shake(t, 4.0, 40))
shot(15, s_bang, 'bang')
def s_face(t, d):
    lockdoor(115); u = smooth(clamp(t / 0.45)); faceplant(MAX, V((MLX, 6.0 - 2.4 * u, 0)), H_S, u, 'shock' if u < 1 else 'dizzy' if False else 'worried')
    lamp((MLX + 2, 0.0, 6.0), 1400, NIGHTB); look(V((MLX + 5.6, 0.6, 3.4)), V((MLX, 2.4, 0.8)), 50)
shot(16, s_face, 'face')
def s_hall(t, d):
    stand(MAX, V((MLX + 1.0, 3.0, 0)), H_S + 0.6 * math.sin(t * 2.0), 'worried'); lamp((MLX, -2.0, 9.0), 900, NIGHTB)
    look(V((MLX + 6.0, -6.5, 9.0)), V((MLX + 1.0, 3.0, 3.0)), 56)
shot(17, s_hall, 'hall')
def s_clock(t, d):
    lamp((HX - 8.0, 3.0, 9.0), 900, NIGHTB); ui_pop('pm9', V((HX - 8.0, 7.0, 8.0)), t, 0.25)
    look(V((HX - 8.0, 1.0 + 0.6 * t, 9.6)), V((HX - 8.0, 7.7, 9.6)), 40)
shot(18, s_clock, 'clock')
def door_pull(t, face='angry'):
    CHAIN.location = V((FDX, 7.1, 3.6)); CHAIN.rotation_euler = (0, 0, math.radians(shake(t, 4, 30)))
    stand(MAX, V((FDX - 0.8, 5.3, 0)), H_N, face, armL=-95, armR=-95, lean=-12 + shake(t, 6, 25))
def s_frontdoor(t, d):
    u = clamp(t / 0.6)
    if u < 1: walk(MAX, V((FDX - 9.0, 3.0, 0)), V((FDX - 0.8, 5.3, 0)), 14.0, t, 'worried')
    else: door_pull(t)
    lamp((FDX, 1.0, 7.0), 1800, NIGHTB); ui_pop('locked', V((FDX + 1.8, 6.6, 8.4)), t, W(19, 5) - 0.05)
    look(V((FDX - 4.0, -3.5, 6.0)), V((FDX - 0.5, 5.5, 4.4)), 50)
shot(19, s_frontdoor, 'frontdoor')
def s_backdoor(t, d):
    door_pull(t, 'shock'); lamp((FDX, 1.0, 7.0), 1800, NIGHTB); ui_pop('locked2', V((FDX - 2.2, 6.6, 8.6)), t, W(20, 3) - 0.05)
    look(V((FDX + 5.0, -1.0, 4.6)), V((FDX - 0.5, 6.0, 4.6)), 48)
shot(20, s_backdoor, 'backdoor')
def s_windows(t, d):
    BARS.location = V((CX - 14.6, 2.0, 7.0)); BARS.rotation_euler = (0, 0, math.radians(90))
    stand(MAX, V((CX - 12.6, 2.0, 0)), H_W, 'angry', armL=-120, armR=-120, lean=-10 + shake(t, 6, 25)); lamp((CX - 10, 0, 8), 1600, NIGHTB)
    ui_pop('locked3', V((CX - 13.6, -1.0, 10.0)), t, W(21, 3) - 0.05); look(V((CX - 6.0, -3.0, 6.4)), V((CX - 13.0, 2.0, 6.0)), 48)
shot(21, s_windows, 'windows')
def s_sign(t, d):
    stand(MAX, V((FDX - 1.6, 4.8, 0)), H_N + 0.4, 'worried'); lamp((FDX, 3.0, 7.0), 1600, NIGHTB)
    look(V((FDX - 0.6, 2.4 + 0.5 * clamp(t / d), 5.6)), V((FDX, 7.2, 5.3)), 44)
shot(22, s_sign, 'sign')
def s_hundred(t, d):
    stand(MAX, V((FDX - 1.6, 4.8, 0)), H_S, 'shock'); lamp((FDX - 1.6, 1.0, 6.0), 1600, NIGHTB); cam_on(MAX, 3.4 - 0.6 * clamp(t / d), 38, dz=0.0, tdz=-0.1)
shot(23, s_hundred, 'hundred')
def max_phone(face='worried', ear=False, scr='p_bat1.png'):
    tex_swap(PHONE_M, scr)
    if ear: stand(MAX, V((FDX - 1.6, 4.8, 0)), H_S, face, armL=-3, armR=-160); held(PHONE, MAX, 'R', local=(0.2, -0.3, -1.9), rot=(0, 0, math.radians(90)))
    else: stand(MAX, V((FDX - 1.6, 4.8, 0)), H_S, face, armL=-3, armR=-100); held(PHONE, MAX)
def s_phone(t, d): max_phone('worried'); lamp((FDX - 1.6, 1.0, 6.0), 1600, NIGHTB); cam_on(MAX, 5.0, 44, yaw=-10, dz=0.0, tdz=-0.8)
shot(24, s_phone, 'phone')
def s_battery(t, d):
    max_phone('worried'); lamp((FDX - 1.6, 1.0, 6.0), 1600, NIGHTB); p = PHONE.matrix_world.translation
    ui_pop('bat1', p + V((0.0, -0.4, 1.0)), t, 0.2, 0.5); look(p + V((-1.0, 2.4, 2.4)), p, 40)
shot(25, s_battery, 'battery')
def s_called(t, d):
    dead = t > W(26, 4) - 0.05; max_phone('worried' if not dead else 'shock', ear=True, scr='p_dead.png' if dead else 'p_calling.png'); lamp((FDX - 1.6, 1.0, 6.0), 1600, NIGHTB)
    if dead: ui_pop('dead', above(MAX, 1.7), t, W(26, 4))
    cam_on(MAX, 5.4, 44, yaw=12, dz=0.3, tdz=0.2)
shot(26, s_called, 'called')
def s_alone(t, d):
    stand(MAX, V((GX, 0.0, 0)), H_S, 'worried'); lamp((GX, -4.0, 10.0), 1500, NIGHTB)
    look(V((GX + 4.0, -16.0 + 2.0 * clamp(t / d), 14.0)), V((GX, 0.0, 2.0)), 54)
shot(27, s_alone, 'alone')
def s_summer(t, d):
    floorsit(MAX, GX, 0.0, H_S, 'cry', armL=-50, armR=-50); tears(MAX, t); lamp((GX, -4.0, 8.0), 1500, NIGHTB); cam_on(MAX, 6.0, 46, dz=1.0, tdz=-0.8)
shot(28, s_summer, 'summer')
def s_worry(t, d):
    r = t > W(29, 9) - 0.1; stand(MAX, V((FDX - 1.6, 4.8, 0)), H_S, 'worried' if r else 'smug', armL=-3, armR=-3 if r else -150); lamp((FDX - 1.6, 1.0, 6.0), 1600, NIGHTB)
    cam_on(MAX, 4.6, 42, dz=0.2, tdz=0.0)
shot(29, s_worry, 'worry')
def couch(t, mface='happy', dface='happy'):
    sitat(MOM, LX + 4.0, -4.0, 2.1, H_N, mface, armL=-40, armR=-40); sitat(DAD, LX - 0.5, -4.0, 2.1, H_N, dface, armL=-40, armR=-40)
    tex_swap(TV_M, 'tv_game.png'); TVGLOW.data.energy = 300.0
def s_meanwhile(t, d):
    couch(t); ui_pop('d_quiet', above(MOM, 1.9) + V((0, 1.0, 0)), t, W(30, 4) - 0.1); look(V((LX + 1.8, 5.0, 7.0)), V((LX + 1.8, -4.0, 5.6)), 58)
shot(30, s_meanwhile, 'meanwhile')
def s_dadroom(t, d):
    couch(t); ui_pop('d_room', above(DAD, 1.9) + V((0, 1.0, 0)), t, 0.1); look(V((LX - 0.6, 4.6, 6.8)), headw(DAD) + V((0, 0, 0.4)), 50)
shot(31, s_dadroom, 'dadroom')
DOORLINE = V((RX + 6.0, 8.0, 0))
def s_slide(t, d):
    u = clamp((t - 0.6) / 1.2); stand(MOM, V((RX + 2.0, 1.0, 0)), H_N, 'happy', armL=-3, armR=-60 - 40 * u, lean=40 * u)
    FOODP.location = V((RX + 2.0, 3.6 + 2.0 * u, 0.3)); PLATES[0].location = V((RX + 2.0, 3.6 + 2.0 * u, 0.08))
    ui_pop('d_slide', above(MOM, 1.7), t, 0.1); look(V((RX + 4.5, 7.6, 4.0)), V((RX + 2.0, 2.0, 3.0)), 50)
shot(32, s_slide, 'slide')
def dog_eat(t, p, dg=None, h=H_S):
    dg = dg or DOG; dpose(dg, p, h, 'stand', t, jaw=18 + 16 * math.sin(t * 14), wag=1.4, tilt=-30)
def s_dogate(t, d):
    PLATES[0].location = V((RX + 2.0, 5.6, 0.08)); FOODP.location = V((RX + 2.0, 5.6, 0.3)) if t < d * 0.6 else HIDE
    dog_eat(t, V((RX + 2.0, 8.0, 0)), h=H_N + math.pi); look(V((RX + 4.4, -1.6, 4.4)), V((RX + 2.0, 6.6, 2.0)), 48)
shot(33, s_dogate, 'dogate')
def s_everyday(t, d):
    n = 1 + int(clamp(t / d) * 12)
    for k in range(n): PLATES[k].location = V((RX - 4.0 + (k % 6) * 1.8, 1.0 + (k // 6) * 2.0, 0.08 + 0.0))
    dog_eat(t, V((RX + 2.0, 4.0, 0)), h=H_S + 0.4); look(V((RX + 1.0, -6.0, 5.4)), V((RX, 3.0, 1.0)), 50)
shot(34, s_everyday, 'everyday')
def s_fat(t, d):
    for k in range(12): PLATES[k].location = V((RX - 4.0 + (k % 6) * 1.8, -1.0 + (k // 6) * 2.0, 0.08))
    dpose(FATDOG, V((RX - 8.3, 3.4, 2.3)), H_S + 0.3, 'lie', t, jaw=12, wag=1.6); look(V((RX + 3.0, -8.0, 7.6)), V((RX - 7.0, 3.0, 3.0)), 58)
shot(35, s_fat, 'fat')
# ===================================================== CHAPTER 2: the school is mine
NIGHT.update({'day1', 'scary', 'pipes', 'fridge', 'fish', 'ruler'})
TDK = V((CX + 6.0, 7.0, 0))
def under_desk(face, t, arm=-90):
    sit(MAX, TDK + V((0, -0.2, 0.2 * MAX['s'] - 0.05)), H_S, face, armL=-60, armR=arm); held(RULER, MAX, 'R', local=(0, -0.2, -2.6), rot=(math.radians(-90), 0, 0)); lamp((CX + 6, 0.0, 4.0), 900, NIGHTB)
def s_day1(t, d): under_desk('worried', t); ui_pop('day1', V((CX + 6.0, 2.0, 7.2)), t, 0.05); look(V((CX + 9.0, -2.0, 5.4)), V((CX + 6.0, 6.0, 3.4)), 50)
shot(36, s_day1, 'day1')
def s_scary(t, d): under_desk('shock', t); look(V((CX + 6.4, 2.0, 2.6)), headw(MAX) + V((0, 0, -0.3)), 40)
shot(37, s_scary, 'scary')
def s_pipes(t, d): under_desk('scared' if False else 'shock', t, -120); ui_pop('bonk', V((CX + 3.0, 4.0, 8.0)), t, W(38, 3) - 0.05); look(V((CX + 7.0, -1.0, 4.0)), V((CX + 5.0, 6.0, 4.0)), 50, roll=shake(t, 1.5, 20))
shot(38, s_pipes, 'pipes')
def s_fridge(t, d): under_desk('worried', t, -120); ui_pop('hmm', V((CX + 9.0, 4.0, 7.6)), t, W(39, 3) - 0.05); look(V((CX + 5.0, -1.0, 4.0)), V((CX + 7.0, 6.0, 4.0)), 50)
shot(39, s_fridge, 'fridge')
def s_fish(t, d):
    TANK.location = V((CX + 3.6, 7.0, 3.6)); lamp((CX + 3.6, 3.0, 6.0), 700, NIGHTB)
    for k, f in enumerate(FISH): f.location = V((0.8 - 0.8 * k + 0.3 * math.sin(t * 2 + k), -0.86, 0.9 + 0.2 * math.sin(t * 3 + k)))
    ui_pop('blub', TANK.location + V((0, -0.6, 2.8)), t, W(40, 4) - 0.05, 0.6); look(TANK.location + V((0.6, -6.4, 2.0)), TANK.location + V((0, 0, 1.0)), 44)
shot(40, s_fish, 'fish')
def s_ruler(t, d): under_desk('angry', t, -100 + 25 * math.sin(t * 9)); cam_on(MAX, 5.0, 44, dz=0.2, tdz=-0.6)
shot(41, s_ruler, 'ruler')
def s_day2(t, d):
    walk(MAX, V((HX - 10.0, HY, 0)), V((HX + 6.0, HY, 0)), 3.0, t, 'worried', armL=-60, armR=-60); ui_pop('day2', V((HX - 4.0, 5.0, 9.4)), t, 0.05)
    hcam(HX - 8.0 + 3.0 * t, t, d, 10.0)
shot(42, s_day2, 'day2')
def s_cafeteria(t, d): p = walk(MAX, V((FX + 8.0, 3.0, 0)), V((FX - 10.0, 3.0, 0)), 6.0, t, 'skeptic'); look(p + V((-4.0, -5.4, 4.4)), p + V((0.0, 0.0, 3.2)), 54)
shot(43, s_cafeteria, 'cafeteria')
def frz_open(u): FRZDOOR.rotation_euler = (0, 0, math.radians(-115 * smooth(u)))
def s_freezer(t, d):
    frz_open(clamp((t - 0.2) / 0.6)); stand(MAX, V((FX - 12.0, 2.6, 0)), H_N - 0.5, 'shock', armL=-90, armR=-20)
    look(V((FX - 4.0, 0.0, 5.6)), V((FX - 13.0, 5.0, 4.0)), 52)
shot(44, s_freezer, 'freezer')
def s_nuggets(t, d):
    frz_open(1); stand(MAX, V((FX - 13.4, 3.6, 0)), H_N - 0.6, 'stars' if t > 0.5 else 'shock', armL=-20, armR=-20)
    look(V((FX - 9.4, 5.6, 5.2)), headw(MAX) + V((0, 0, -0.3)), 44)
shot(45, s_nuggets, 'nuggets')
def s_tenk(t, d):
    frz_open(1); stand(MAX, V((FX - 13.4, 3.4, 0)), H_S, 'hearts', armL=-120, armR=-120)
    for k, o in enumerate(NUGS[:16]): o.location = headw(MAX) + V((math.cos(k * 0.39 + t) * 1.6, -0.4, -1.4 + math.sin(k * 0.39 + t) * 1.0)); o.rotation_euler = (k, t * 2, 0)
    ui_pop('n10k', above(MAX, 1.8), t, 0.1); cam_on(MAX, 6.0, 46, dz=0.6, tdz=0.4)
shot(46, s_tenk, 'tenk')
def s_realized(t, d): stand(MAX, V((FX - 10.0, 2.0, 0)), H_S, 'skeptic' if t < 0.8 else 'smug', armL=-3, armR=-130); cam_on(MAX, 4.4, 40, dz=0.1, tdz=0.0)
shot(47, s_realized, 'realized')
def s_trapped(t, d): stand(MAX, V((HX - 2.0, HY, 0)), H_S, 'smug', armL=-95, armR=-95, sideL=-30, sideR=-30); hcam(HX - 2.0, t, d, 7.0, 5.0, 4.4, 46, 1.5)
shot(48, s_trapped, 'trapped')
def s_trappedme(t, d): stand(MAX, V((HX + 2.0, HY, 0)), H_S, 'evil', armL=-160, armR=-160); hcam(HX + 2.0, t, d, 12.0, 4.0, 5.0, 54, 3.0)
shot(49, s_trappedme, 'trappedme')
def s_norules(t, d):
    board_png = 's_math.png'; p = walk(MAX, V((CX - 10.0, 0.0, 0)), V((CX + 10.0, 0.0, 0)), 8.0, t, 'grin', armL=-165, armR=-165)
    look(V((p.x + 2.0, -9.0, 6.0)), p + V((0, 0, 3.4)), 54)
shot(50, s_norules, 'norules')
def s_office(t, d):
    tex_swap(OSIGN_M, 's_principal.png'); p = walk(MAX, V((OX - 4.0, 0.0, 0)), V((BDESK.x - 6.4, BDESK.y + 3.0, 0)), 9.0, t, 'grin')
    look(p + V((6.0, -8.0, 4.6)), p + V((0, 0, 3.4)), 52)
shot(51, s_office, 'office')
def chair_sit(face, spin=0.0, **kw):
    BCHAIR.rotation_euler = (0, 0, spin); sitat(MAX, BDESK.x, BDESK.y + 3.0, 2.8, H_S + spin, face, **kw)
def s_spun(t, d): chair_sit('grin' if t < 1.0 else 'shock', t * 12.0, armL=-150, armR=-150); look(V((BDESK.x - 3.0, BDESK.y - 6.0, 9.4)), V((BDESK.x, BDESK.y + 3.0, 4.0)), 50)
shot(52, s_spun, 'spun')
def s_threw(t, d): chair_sit('burp', 0.0, armL=-40, armR=-40); stars(above(MAX, 0.8), t); cam_on(MAX, 4.4, 40, dz=0.2, tdz=0.0)
shot(53, s_threw, 'threw')
def mic_on(face, k=0, arm=-90):
    MIC.location = V((BDESK.x - 1.0, BDESK.y + 0.4, 3.65)); chair_sit(face, 0.0, armL=-60, armR=arm)
def s_mic(t, d): mic_on('smug'); ui_pop('d_attn', above(MAX, 1.9), t, W(54, 10) - 0.1); look(V((BDESK.x - 0.6, BDESK.y - 5.6, 6.2)), V((BDESK.x - 0.4, BDESK.y + 2.0, 4.6)), 48)
shot(54, s_mic, 'mic')
def s_illegal(t, d): mic_on('evil', arm=-160); ui_pop('d_illegal', above(MAX, 1.9), t, 0.05); cam_on(MAX, 6.4, 48, yaw=-8, dz=0.8, tdz=0.9)
shot(55, s_illegal, 'illegal')
def s_veg(t, d): mic_on('grin', arm=-150); held(NUGBIG, MAX, 'R', local=(0, -0.5, -2.1), rot=(0, 0, 0)); ui_pop('d_veg', above(MAX, 1.9), t, 0.05); cam_on(MAX, 6.4, 48, yaw=10, dz=0.8, tdz=0.9)
shot(56, s_veg, 'veg')
def s_noanswer(t, d): look(V((CX + 2.0, -10.0 + 0.6 * t, 7.0)), V((CX, 4.0, 3.0)), 56)
shot(57, s_noanswer, 'noanswer')
def s_amazing(t, d):
    BCHAIR.rotation_euler = (0, 0, 0); sitat(MAX, BDESK.x, BDESK.y + 3.0, 2.8, H_S, 'smug', armL=-170, armR=-170, lean=-25)
    MAX['hp']['L'].rotation_euler = (math.radians(-110), 0, 0); MAX['hp']['R'].rotation_euler = (math.radians(-110), 0, 0); look(V((BDESK.x - 5.0, BDESK.y - 5.0, 8.4)), headw(MAX) + V((0, 0, -1.2)), 50)
shot(58, s_amazing, 'amazing')
def s_day3(t, d):
    max_at_desk = sitat(MAX, CX + 6.0, 9.0, 2.05, H_S, 'grin', armL=-80, armR=-90 + 15 * math.sin(t * 14)); ui_pop('day3', V((CX + 6.0, 2.0, 8.6)), t, 0.05)
    ui_pop('aplus', V((CX + 3.4, 4.0, 6.4)), t, W(59, 4) - 0.05, 0.8); look(V((CX + 8.0, 0.0, 6.6)), V((CX + 6.0, 9.0, 4.4)), 48)
shot(59, s_day3, 'day3')
def s_trophy(t, d):
    u = clamp(t / (d * 0.6)); TCPIC.location = V((TCX, 7.7, 2.2)).lerp(V((TCX, 6.2, 2.4)), 1 - u)
    stand(MAX, V((TCX - 1.0, 4.6, 0)), H_N - 0.5, 'grin', armL=-3, armR=-90 + 0 * u); look(V((TCX + 5.0, 0.6, 5.0)), V((TCX - 0.6, 6.0, 3.4)), 50)
shot(60, s_trophy, 'trophy')
def s_detention(t, d):
    tex_swap(BOARD_M, 's_detention.png'); stand(MAX, V((CX + 1.5, 8.2, 0)), H_S, 'angry', armL=-3, armR=-95 + 6 * math.sin(t * 10))
    look(V((CX - 4.0, -2.0, 7.4)), V((CX + 0.5, 6.0, 4.6)), 56)
shot(61, s_detention, 'detention')
def slide_max(t, x0, sp, face):
    p = V((x0 + sp * t, HY - 0.6, 0)); stand(MAX, p, H_E, face, armL=-90, armR=-90, sideL=-60, sideR=-60, lean=-8); return p
def s_socks(t, d): p = slide_max(t, HX - 16.0, 6.0, 'grin'); look(p + V((6.0, -6.0, 4.4)), p + V((0, 0, 3.0)), 50)
shot(62, s_socks, 'socks')
def s_fast(t, d): p = slide_max(t, HX - 6.0, 10.0, 'shock'); look(p + V((7.0, -4.4, 4.0)), p + V((0, 0, 3.0)), 50)
shot(63, s_fast, 'fast')
def s_crash(t, d):
    u = clamp(t / 0.3); p = V((TCX - 6.0, HY + 1.0, 0)).lerp(V((TCX - 2.4, 5.6, 0)), u); pose(MAX, p, heading=H_E, armL=-90, armR=-90, lean=-30 * u, roll=shake(t, 8, 20) if u >= 1 else 0); sf(MAX, 'shock')
    if u >= 1: stars(above(MAX, 0.6), t); sparks(headw(MAX), t, 0.3)
    for k, g in enumerate(TROPHIES): g.rotation_euler = (shake(t + k, 0.15, 30) if u >= 1 else 0, 0, 0)
    look(V((TCX - 2.0, -3.0, 5.0)), V((TCX - 1.0, 6.0, 4.0)), 50, roll=shake(t, 3, 40) if u >= 1 else 0)
shot(64, s_crash, 'crash')
def max_dazed(face='shock'): floorsit(MAX, TCX - 2.2, 4.6, H_S + 0.3, face, armL=-40, armR=-40)
def s_trophyfell(t, d):
    max_dazed('shock'); u = clamp(t / 0.35); TROPHYF.location = above(MAX, 2.6 * (1 - u) + 0.1); TROPHYF.rotation_euler = (0, t * 6 * (1 - u), 0)
    if u >= 1: stars(above(MAX, 0.9), t)
    look(V((TCX + 1.0, -1.0, 4.0)), headw(MAX) + V((0, 0, 0.4)), 46)
shot(65, s_trophyfell, 'trophyfell')
def s_beststudent(t, d): max_dazed('happy'); TROPHYF.location = above(MAX, 0.1); stars(above(MAX, 1.4), t); cam_on(MAX, 4.4, 40, dz=0.6, tdz=0.4)
shot(66, s_beststudent, 'beststudent')
# ===================================================== CHAPTER 3: fort, jello pool, Steve
FORTP = V((FX + 12.6, 1.6, 0))
FORT_TOP = [c for c in FORT.children if c.name.startswith('FortT') and c.location.z > 4.0]
def fort_on(): FORT.location = FORTP + V((0, 0, 0)); FORT.rotation_euler = (0, 0, 0)
def fort_open():
    fort_on()
    for c in FORT_TOP: c.hide_render = True
def s_week1(t, d):
    fort_on(); stand(MAX, FORTP + V((-3.4, -5.0, 0)), H_S + 0.5, 'smug', armL=-3, armR=-130); ui_pop('week1', FORTP + V((0, 0, 9.0)), t, 0.05)
    look(FORTP + V((2.0, -11.0, 6.4)), FORTP + V((-1.0, -1.0, 3.4)), 58)
shot(67, s_week1, 'week1')
def s_fort(t, d):
    u = smooth(clamp(t / (d * 0.8))); FORT.location = FORTP + V((0, 0, -6.0 * (1 - u))); FORT.rotation_euler = (0, 0, 0)
    p = FORTP + V((-3.6 + 0.8 * math.sin(t * 3), -5.4, 0)); stand(MAX, p, H_E, 'angry', armL=-90, armR=-90, lean=20)
    look(FORTP + V((2.0, -11.0, 7.4)), FORTP + V((-1.5, -1.0, 3.0)), 60)
shot(68, s_fort, 'fort')
def s_pizzadoor(t, d): fort_on(); stand(MAX, FORTP + V((1.6, -4.4, 0)), H_S + 0.6, 'grin', armL=-3, armR=-150); look(FORTP + V((0.4, -9.0, 3.6)), FORTP + V((0.6, -2.6, 2.2)), 50)
shot(69, s_pizzadoor, 'pizzadoor')
def s_bed(t, d): fort_open(); lie(MAX, FORTP + V((0.0, -0.4, 0.75)), H_S, 'happy'); look(FORTP + V((0.0, -4.6, 6.6)), FORTP + V((0.0, 0.6, 1.0)), 50)
shot(70, s_bed, 'bed')
def s_pillow(t, d): fort_open(); lie(MAX, FORTP + V((0.0, -0.4, 0.75)), H_S, 'stars'); look(FORTP + V((1.2, -2.0, 6.4)), headw(MAX), 42)
shot(71, s_pillow, 'pillow')
def s_day8(t, d):
    floorsit(MAX, GX, -2.0, H_S, 'skeptic', armL=-40, armR=-40); ui_pop('day8', V((GX, -2.0, 8.0)), t, 0.05); look(V((GX + 3.0, -14.0, 6.0)), V((GX, 0.0, 3.0)), 52)
shot(72, s_day8, 'day8')
def s_pool(t, d): stand(MAX, V((GX, -6.0, 0)), H_S, 'evil', armL=-160, armR=-160); look(V((GX + 8.0, -15.0, 10.0)), V((GX, 2.0, 3.0)), 58)
shot(73, s_pool, 'pool')
def s_nowater(t, d): stand(MAX, V((GX, -6.0, 0)), H_S, 'smug' if t > 0.9 else 'worried', armL=-3, armR=-3 if t < 0.9 else -150); cam_on(MAX, 4.6, 42, dz=0.2, tdz=0.0)
shot(74, s_nowater, 'nowater')
def jbox_pile(c, n=24, sp=0.0, t=0.0):
    for k, o in enumerate(JBOX[:n]): o.location = V(c) + V(((k % 6) * 1.0 - 2.5, (k // 6 % 2) * 0.6, 0.6 + (k // 12) * 1.25)); o.rotation_euler = (0, 0, 0.1 * math.sin(k))
def s_jello(t, d):
    jbox_pile(V((GX + 2.0, -5.0, 0))); stand(MAX, V((GX - 2.0, -6.0, 0)), H_E - 0.5, 'grin', armL=-3, armR=-100); held(JBOX[0], MAX)
    look(V((GX - 0.5, -14.0, 5.6)), V((GX, -5.4, 2.8)), 54)
shot(75, s_jello, 'jello')
def s_dump(t, d):
    for k, o in enumerate(JBOX[:16]):
        f = clamp(t * 1.4 - k * 0.04); o.location = V((GX - 3.0 + (k % 8) * 0.9, -5.0 + (k // 8) * 1.2, 7.0 - 6.6 * f)); o.rotation_euler = (t * 4 + k, k, t * 3)
    stand(MAX, V((GX + 4.0, -6.0, 0)), H_W + 0.3, 'grin', armL=-160, armR=-160); look(V((GX + 2.0, -16.0, 7.0)), V((GX + 1.0, -5.0, 2.6)), 56)
shot(76, s_dump, 'dump')
def s_alarm(t, d):
    u = clamp((t - 0.3) / 0.3); stand(MAX, V((GX - 22.0, 6.0, 0)), H_W, 'evil', armL=-3, armR=-150 + 60 * u); rbox_on = 1
    look(V((GX - 19.0, 12.0, 5.4)), V((GX - 23.0, 6.0, 4.4)), 50)
shot(77, s_alarm, 'alarm')
def rain(t, c, area=20.0, top=15.0):
    for k, o in enumerate(DROPS):
        f = (t * 1.8 + k * 0.173) % 1.0; o.location = V(c) + V((area * (((k * 0.37) % 1.0) - 0.5), area * 0.6 * (((k * 0.61) % 1.0) - 0.5), top * (1 - f)))
def s_sprinkler(t, d):
    rain(t, V((GX, -2.0, 0))); stand(MAX, V((GX, -6.0, 0)), H_S, 'grin', armL=-165, armR=-165); look(V((GX + 3.0, -15.0, 6.0)), V((GX, 0.0, 6.0)), 58)
shot(78, s_sprinkler, 'sprinkler')
def jello_up(u=1.0): JELLO.location.z = JELLO_Z0 + 3.4 * u
def s_morning(t, d): jello_up(1.0); JELLO.scale = (1, 1, 1 + 0.02 * math.sin(t * 9)); look(V((GX + 14.0, -17.0 + 1.0 * t, 15.0)), V((GX, 4.0, 0.0)), 64)
shot(79, s_morning, 'morning')
def s_jump(t, d):
    jello_up(); u = clamp(t / d); p = V((GX - 6.0 + 6.0 * u, -14.0 + 4.0 * u, 0.3 + 6.0 * math.sin(math.pi * u))); pose(MAX, p, heading=H_N, armL=-170, armR=-170, legL=-30, legR=30); sf(MAX, 'grin')
    look(V((GX + 6.0, -16.5, 4.0)), p + V((0, 0, 2.0)), 50)
shot(80, s_jump, 'jump')
def s_bounce(t, d):
    jello_up(); JELLO.scale = (1, 1, 1 - 0.05 * math.sin(t * 14)); p = V((GX, -8.0, 0.3 + 4.0 * abs(math.sin(t * 4.0)))); stand(MAX, p, H_S, 'stars', armL=-165, armR=-165)
    look(V((GX + 4.0, -17.0, 7.0)), V((GX, -8.0, 3.4)), 52)
shot(81, s_bounce, 'bounce')
def s_sank(t, d): jello_up(); u = clamp(t / d); stand(MAX, V((GX, -8.0, 0.3 - 5.0 * u)), H_S, 'shock', armL=-170, armR=-170); look(V((GX + 2.0, -15.0, 3.2)), V((GX, -8.0, 1.0)), 44)
shot(82, s_sank, 'sank')
def s_ate(t, d):
    jello_up(); stand(MAX, V((GX, -12.0, -0.6 + 0.4 * clamp(t / d))), H_S, 'hearts', armL=-120, armR=-120 + 20 * math.sin(t * 12)); cam_on(MAX, 4.6, 44, dz=0.6, tdz=0.0)
shot(83, s_ate, 'ate')
NIGHT.update({'candle', 'flashlight', 'heard'})
SCI = V((CX - 6.0, 5.0, 0))
def steve_at(p, h, face='happy', k=None, **kw): stand(k or STEVE, p, h, face, **kw)
def s_day12(t, d): floorsit(MAX, CX + 2.0, 0.0, H_S, 'cry', armL=-50, armR=-50); ui_pop('day12', V((CX + 2.0, 0.0, 6.8)), t, 0.05); look(V((CX + 3.0, -10.0, 5.6)), V((CX + 2.0, 1.0, 2.6)), 50)
shot(84, s_day12, 'day12')
def s_friend(t, d):
    u = clamp(t / d); walk(MAX, V((CX - 9.0, 6.0, 0)), V((CX - 2.0, 2.0, 0)), 3.0, t, 'grin', armL=-90, armR=-90)
    steve_at(MAX['root'].location + V((1.6, 0.2, 0)), hto(MAX['root'].location, V((CX - 2.0, 2.0, 0))), 'neutral', armL=-3, armR=-3); look(V((CX + 2.0, -8.0, 6.0)), V((CX - 4.0, 3.0, 4.0)), 52)
shot(85, s_friend, 'friend')
def s_skeleton(t, d): steve_at(V((CX + 1.0, 2.0, 0)), H_S, 'neutral'); cam_on(STEVE, 6.0 - 0.8 * clamp(t / d), 42, dz=0.4, tdz=-0.6)
shot(86, s_skeleton, 'skeleton')
def two_sit(mface, sface='neutral', t=0.0, sx=1.8):
    sitat(MAX, CX + 0.0, 1.0, 2.05, H_S + 0.35, mface, armL=-50, armR=-60 + 20 * math.sin(t * 8)); sitat(STEVE, CX + sx, 1.0, 2.05, H_S - 0.35, sface, armL=-50, armR=-50)
    for x in (CX, CX + sx): box_on = 0
def s_listener(t, d): two_sit('happy', 'neutral', t); look(V((CX + 0.9, -6.6, 4.6)), V((CX + 0.9, 1.0, 3.4)), 44)
shot(87, s_listener, 'listener')
def s_jokes(t, d): two_sit('grin', 'happy', t); look(V((CX + 0.9, -6.0, 4.4)), V((CX + 0.9, 1.0, 3.4)), 42)
shot(88, s_jokes, 'jokes')
def s_jaw(t, d):
    two_sit('shock' if t > 0.5 else 'grin', 'smile', t); h = headw(STEVE); u = clamp((t - 0.3) / 0.4); JAW.location = h + V((0, -0.4, -0.7 - 1.3 * u * u)); JAW.rotation_euler = (u * 2, 0, 0)
    look(h + V((0.4, -4.0, -0.2)), h + V((0, 0, -0.8)), 40)
shot(89, s_jaw, 'jaw')
def s_chess(t, d):
    CHESS.location = V((CX + 0.9, -0.6, 2.7)); sitat(MAX, CX - 0.6, -2.4, 2.05, H_N - 0.3, 'smug', armL=-90, armR=-90); sitat(STEVE, CX + 2.4, 1.2, 2.05, H_S + 0.3, 'neutral', armL=-40, armR=-40)
    look(V((CX + 6.0, -6.0, 8.0)), V((CX + 0.9, -0.6, 3.0)), 50)
shot(90, s_chess, 'chess')
def s_fishtank(t, d):
    TANK.location = V((CX + 0.9, 3.6, 2.4))
    for k, f in enumerate(FISH): f.location = V((0.8 - 0.8 * k + 0.3 * math.sin(t * 2 + k), -0.86, 0.9 + 0.2 * math.sin(t * 3 + k)))
    floorsit(MAX, CX - 0.3, -0.5, H_N, 'happy'); floorsit(STEVE, CX + 2.1, -0.5, H_N, 'neutral'); look(V((CX + 0.9, -7.6, 5.6)), V((CX + 0.9, 1.6, 2.4)), 50)
shot(91, s_fishtank, 'fishtank')
def dinner(t):
    fort_open(); floorsit(MAX, FORTP.x - 1.2, FORTP.y - 0.6, H_E + 0.3, 'happy', armL=-60, armR=-90 + 15 * math.sin(t * 10)); floorsit(STEVE, FORTP.x + 1.4, FORTP.y - 0.6, H_W - 0.3, 'neutral')
    FLASH.location = V((FORTP.x + 0.1, FORTP.y - 1.0, 0.65)); FLASH.rotation_euler = (0, 0, 0); PLATES[0].location = V((FORTP.x + 0.1, FORTP.y - 1.8, 0.65))
    for k, o in enumerate(NUGS[:5]): o.location = PLATES[0].location + V((0.3 * math.cos(k * 1.3), 0.3 * math.sin(k * 1.3), 0.15))
    lamp((FORTP.x + 0.1, FORTP.y - 1.4, 2.4), 700, (1.0, 0.85, 0.55))
def s_candle(t, d): dinner(t); look(FORTP + V((0.4, -5.0, 6.4)), FORTP + V((0.1, -0.6, 1.8)), 50)
shot(92, s_candle, 'candle')
def s_flashlight(t, d): dinner(t); look(FLASH.location + V((0.8, -2.6, 4.2)), FLASH.location + V((0, 0, 0.3)), 40)
shot(93, s_flashlight, 'flashlight')
def s_day15(t, d):
    fort_on(); lie(MAX, FORTP + V((0.0, -5.0, 0.0)), H_E, 'smug'); MAX['hp']['L'].rotation_euler = (math.radians(-160), 0, 0); MAX['hp']['R'].rotation_euler = (math.radians(-160), 0, 0)
    ui_pop('day15', FORTP + V((0, -5.0, 5.4)), t, 0.05); look(FORTP + V((3.0, -11.0, 5.0)), FORTP + V((0, -4.6, 1.0)), 50)
shot(94, s_day15, 'day15')
def s_justme(t, d):
    frz_open(1); stand(MAX, V((FX - 12.0, 2.0, 0)), H_S + 0.3, 'grin', armL=-160, armR=-3); steve_at(V((FX - 9.4, 2.0, 0)), H_S - 0.3, 'neutral', armL=-3, armR=-160)
    look(V((FX - 9.0, -9.0, 6.0)), V((FX - 11.5, 3.0, 4.4)), 52)
shot(95, s_justme, 'justme')
def s_ninek(t, d): frz_open(1); stand(MAX, V((FX - 12.0, 2.0, 0)), H_S, 'burp', armL=-3, armR=-3); ui_pop('n9k', above(MAX, 1.8), t, 0.05); cam_on(MAX, 6.0, 46, dz=0.6, tdz=0.6)
shot(96, s_ninek, 'ninek')
def s_heard(t, d): fort_on(); lamp((FORTP.x, FORTP.y - 3, 3), 300, (1.0, 0.85, 0.55)); look(FORTP + V((-5.0, -10.0, 4.4 + 0.6 * t)), FORTP + V((0, -1.0, 2.6)), 52)
shot(97, s_heard, 'heard')
# ===================================================== CHAPTER 4: someone else is here
NIGHT.update({'day16', 'nugget1004', 'keys', 'squeak', 'someone', 'hid', 'shadow', 'mop', 'sniff', 'whos', 'walked', 'nosleep', 'eyelids'})
def fort_night(face='happy', t=0.0, inside=True):
    fort_on(); floorsit(MAX, FORTP.x - 1.8, FORTP.y + 0.2, H_S, face, armL=-60, armR=-120 + 20 * math.sin(t * 9)); held(NUGBIG, MAX, 'R', local=(0, -0.5, -2.1), rot=(0, 0, 0))
    FLASH.location = FORTP + V((-0.6, -1.2, 0.65)); lamp(FORTP + V((-1.0, -1.6, 2.2)), 600, (1.0, 0.85, 0.55))
def s_day16(t, d): fort_night('happy', t); ui_pop('day16', FORTP + V((0, -2.0, 7.4)), t, 0.05); look(FORTP + V((-4.0, -9.0, 4.6)), FORTP + V((-1.8, 0, 2.4)), 50)
shot(98, s_day16, 'day16')
def s_nugget1004(t, d): fort_night('hearts', t); ui_pop('n1004', above(MAX, 1.4), t, 0.4, 0.8); look(FORTP + V((-3.4, -5.4, 3.4)), headw(MAX) + V((0, 0, -0.4)), 44)
shot(99, s_nugget1004, 'nugget1004')
def s_keys(t, d): fort_night('shock', t); ui_pop('jingle', above(MAX, 1.4) + V((1.2, 0, 0)), t, W(100, 3) - 0.05, 0.7); look(FORTP + V((-2.8, -4.8, 3.0)), headw(MAX) + V((0, 0, -0.3)), 40)
shot(100, s_keys, 'keys')
def s_squeak(t, d): fort_night('worried', t); sweat(MAX, t); ui_pop('squeak', above(MAX, 1.4) + V((-1.2, 0, 0)), t, W(101, 2) - 0.05, 0.7); look(FORTP + V((-3.6, -4.4, 2.8)), headw(MAX) + V((0, 0, -0.3)), 40)
shot(101, s_squeak, 'squeak')
def s_someone(t, d): lamp((HX + 3, 0.0, 6.0), 800, NIGHTB); BUCKET.location = V((HX + 6.0, 3.0, 0)); look(V((HX - 10.0, -2.0, 4.0)), V((HX + 6.0, 4.0, 2.0)), 46)
shot(102, s_someone, 'someone')
def s_hid(t, d):
    fort_open(); u = clamp(t / 0.6); lie(MAX, FORTP + V((-0.8, -0.4, 0.75)), H_S, 'shock'); STEVE['root'].location = HIDE; lie(STEVE, FORTP + V((0.8, -0.4, 0.75)), H_S, 'neutral')
    lamp(FORTP + V((0, -3, 4)), 700, NIGHTB); look(FORTP + V((0.0, -4.2, 7.0)), FORTP + V((0, 0.6, 1.0)), 50)
shot(103, s_hid, 'hid')
CDOOR = V((FX + 17.5, -6.0, 0))
def gary_shadow(t, dx=0.0, face='neutral', **kw):
    stand(GARY, V((FX + 15.6 + dx, -6.0, 0)), H_W, face, **kw); held(MOP, GARY, 'R', local=(0, -0.5, -2.4), rot=(0, 0, 0))
def s_shadow(t, d):
    gary_shadow(t, -1.0 + 0.4 * t); lamp((FX + 17.4, -6.0, 8.0), 1800, NIGHTB); look(V((FX + 9.0, -7.0, 4.6)), V((FX + 15.0, -6.0, 4.6)), 46)
shot(104, s_shadow, 'shadow')
def s_mop(t, d): gary_shadow(t); lamp((FX + 17.4, -6.0, 8.0), 1800, NIGHTB); look(V((FX + 11.0, -8.4, 3.4)), MOP.matrix_world.translation + V((0, 0, 1.6)), 42)
shot(105, s_mop, 'mop')
def s_sniff(t, d): gary_shadow(t, 0.0, 'skeptic', tilt=-10 + 8 * math.sin(t * 10)); lamp((FX + 17.4, -6.0, 8.0), 1800, NIGHTB); look(V((FX + 10.4, -7.6, 7.0)), headw(GARY), 40)
shot(106, s_sniff, 'sniff')
def s_whos(t, d):
    gary_shadow(t, 0.0, 'angry'); lamp((FX + 17.4, -6.0, 8.0), 1800, NIGHTB); ui_pop('d_whos', V((FX + 13.0, -6.0, 9.0)), t, W(107, 7) - 0.1)
    look(V((FX + 8.6, -7.6, 5.0)), V((FX + 14.0, -6.0, 6.0)), 52)
shot(107, s_whos, 'whos')
def s_walked(t, d): gary_shadow(t, 1.5 * t); GARY['root'].rotation_euler.z = H_E; lamp((FX + 17.4, -6.0, 8.0), 1800, NIGHTB); look(V((FX + 9.0, -7.0, 4.6)), V((FX + 15.6, -6.0, 5.0)), 46)
shot(108, s_walked, 'walked')
def s_nosleep(t, d): fort_open(); lie(MAX, FORTP + V((-0.8, -0.4, 0.75)), H_S, 'shock'); lie(STEVE, FORTP + V((0.8, -0.4, 0.75)), H_S, 'neutral'); lamp(FORTP + V((0, -3, 4)), 700, NIGHTB); look(FORTP + V((-1.6, -2.4, 6.0)), headw(MAX), 40)
shot(109, s_nosleep, 'nosleep')
def s_eyelids(t, d): fort_open(); lie(MAX, FORTP + V((-0.8, -0.4, 0.75)), H_S, 'worried'); lie(STEVE, FORTP + V((0.8, -0.4, 0.75)), H_S, 'neutral'); lamp(FORTP + V((0, -3, 4)), 700, NIGHTB); look(FORTP + V((1.6, -2.4, 6.0)), headw(STEVE), 38)
shot(110, s_eyelids, 'eyelids')
def s_clues(t, d): stand(MAX, V((HX - 6.0, HY, 0)), H_S, 'skeptic', armL=-3, armR=-150); hcam(HX - 6.0, t, d, 7.0, 5.0, 4.0, 44, 1.0)
shot(111, s_clues, 'clues')
MOPM = mat('mopmark', '#7FA8C8', 0.05, '#9FC8E8', 0.2)
def s_mopmarks(t, d):
    for k, o in enumerate(DROPS[:20]): o.location = V((HX - 8.0 + k * 0.8, 1.0 + 0.8 * math.sin(k * 0.6), 0.04)); o.scale = (0.6, 0.35, 0.03)
    stand(MAX, V((HX - 10.0, 1.6, 0)), H_E, 'skeptic', lean=20); look(V((HX - 12.0, -3.6, 4.0)), V((HX - 4.0, 1.4, 0.4)), 48)
shot(112, s_mopmarks, 'mopmarks')
def s_bucket(t, d): BUCKET.location = V((HX - 2.0, 3.0, 0)); stand(MAX, V((HX - 5.0, 2.2, 0)), H_E + 0.3, 'shock'); look(V((HX - 3.0, -4.0, 3.6)), V((HX - 2.5, 3.0, 1.6)), 46)
shot(113, s_bucket, 'bucket')
def s_bathroom(t, d):
    tex_swap(BATH_M, 'p_bathclosed.png'); stand(MAX, V((BATHX + 2.6, 4.2, 0)), H_N - 0.4, 'skeptic'); look(V((BATHX + 1.2, -0.4, 5.6)), V((BATHX, 7.6, 5.0)), 42)
shot(114, s_bathroom, 'bathroom')
def s_trophycase(t, d): tex_swap(PIC_M, 'p_garypic.png'); stand(MAX, V((TCX - 2.6, 4.2, 0)), H_N + 0.5, 'shock'); look(V((TCX + 1.6, -1.0, 5.4)), V((TCX, 6.6, 3.0)), 44)
shot(115, s_trophycase, 'trophycase')
def s_replaced(t, d): tex_swap(PIC_M, 'p_garypic.png'); look(V((TCX, 3.2 + 0.6 * clamp(t / d), 2.6)), V((TCX, 7.7, 2.3)), 34)
shot(116, s_replaced, 'replaced')
def s_employee(t, d): tex_swap(PIC_M, 'p_garypic.png'); look(V((TCX, 4.6, 2.0)), V((TCX, 7.7, 1.7)), 30)
shot(117, s_employee, 'employee')
def s_someoneelse(t, d): stand(MAX, V((TCX - 2.6, 4.2, 0)), H_S, 'worried'); cam_on(MAX, 4.0, 40, dz=0.2)
shot(118, s_someoneelse, 'someoneelse')
def s_share(t, d): frz_open(0); stand(MAX, V((FX - 11.0, 2.0, 0)), H_N - 0.5, 'worried', armL=-90, armR=-90); look(V((FX - 6.0, 0.0, 5.0)), V((FX - 12.5, 5.0, 4.0)), 50)
shot(119, s_share, 'share')
# ===================================================== CHAPTER 5: the janitor
NIGHT.update({'midnight', 'janitor', 'stache', 'belt', 'saw', 'sniffed', 'looked', 'nomove', 'closer', 'polish', 'nice', 'close', 'vents', 'crawl', 'same', 'waiting', 'panic', 'throw', 'arm', 'never', 'kid', 'wait'})
def s_findout(t, d): stand(MAX, V((HX - 2.0, HY, 0)), H_S, 'evil', armL=-120, armR=-120); hcam(HX - 2.0, t, d, 6.0, 4.6, 4.4, 42, 0.8)
shot(120, s_findout, 'findout')
NUGT = V((TCX - 4.0, 1.8, 0.13))
def s_nugget(t, d):
    u = clamp(t / (d * 0.6)); NUGS[0].location = NUGT; stand(MAX, NUGT + V((0.8, -1.2, 0)), H_N, 'evil', armL=-3, armR=-60 - 30 * u, lean=40 * (1 - abs(1 - 2 * u)))
    look(NUGT + V((-3.6, -2.6, 2.4)), NUGT + V((0.4, -0.6, 1.0)), 46)
shot(121, s_nugget, 'nugget')
TCP = V((TCX - 0.2, 6.7, 0.6))
def in_case(face='neutral', t=0.0, cup=True):
    stand(MAX, TCP, H_S, face, armL=-175, armR=-175)
    if cup: CUP.location = above(MAX, 1.35); CUP.rotation_euler = (0, 0, 0)
def s_hidecase(t, d): NUGS[0].location = NUGT; u = clamp(t / 0.8); in_case('grin' if u < 1 else 'neutral', t, cup=False); look(V((TCX + 1.0, -2.0, 5.0)), V((TCX, 6.6, 3.8)), 46)
shot(122, s_hidecase, 'hidecase')
def s_cup(t, d): NUGS[0].location = NUGT; in_case('smug', t); look(V((TCX, 1.0, 5.6)), V((TCX - 0.2, 6.7, 5.0)), 40)
shot(123, s_cup, 'cup')
def gary_at(p, h, face='neutral', mop=True, **kw):
    stand(GARY, p, h, face, **kw)
    if mop: held(MOP, GARY, 'L', local=(0, -0.5, -2.4), rot=(0, 0, 0))
    sg = GARY['s']; KEYS.location = GARY['root'].location + V((0, 0, 2.15 * sg)) + fvec(h) * 0.62 * sg + rvec(h) * 0.55 * sg; KEYS.rotation_euler = (0, 0, h)
def hall_night(): lamp((TCX - 2.0, -2.0, 8.0), 2600, NIGHTB)
def s_midnight(t, d):
    hall_night(); NUGS[0].location = NUGT; in_case('neutral', t); p = walk(GARY, V((HX - 12.0, HY, 0)), V((NUGT.x - 2.0, HY, 0)), 3.0, t, 'neutral'); held(MOP, GARY, 'L', local=(0, -0.5, -2.4), rot=(0, 0, 0))
    ui_pop('jingle', above(GARY, 1.4), t, 0.1, 0.7); look(V((TCX + 4.0, -4.0, 5.0)), V((HX - 3.0, HY, 4.0)), 54)
shot(124, s_midnight, 'midnight')
GP = V((NUGT.x - 1.6, HY - 0.4, 0))
def s_janitor(t, d): hall_night(); gary_at(GP, H_S, 'neutral'); look(GP + V((0.6, -6.6, 2.0)), headw(GARY) + V((0, 0, -0.8)), 50)
shot(125, s_janitor, 'janitor')
def s_stache(t, d): hall_night(); gary_at(GP, H_S, 'skeptic'); cam_on(GARY, 3.0, 34, dz=-0.1, tdz=-0.2)
shot(126, s_stache, 'stache')
def s_belt(t, d): hall_night(); gary_at(GP, H_S, 'neutral'); KEYS.rotation_euler = (0, shake(t, 0.3, 14), 0); look(KEYS.location + V((0.4, -3.0, 0.6)), KEYS.location, 36)
shot(127, s_belt, 'belt')
def s_saw(t, d):
    hall_night(); u = clamp((t - 0.6) / 0.6); gary_at(GP, H_E - 0.4, 'skeptic', armR=-3 - 90 * u, lean=35 * (1 - abs(1 - 2 * u)) if u < 1 else 0)
    if u < 0.5: NUGS[0].location = NUGT
    else: held(NUGS[0], GARY, 'R', local=(0, -0.3, -2.0), rot=(0, 0, 0))
    look(GP + V((4.0, -6.0, 4.4)), GP + V((1.0, 0.4, 2.6)), 48)
shot(128, s_saw, 'saw')
def s_sniffed(t, d): hall_night(); gary_at(GP, H_S, 'skeptic', armR=-150); held(NUGS[0], GARY, 'R', local=(0, -0.3, -2.0), rot=(0, 0, 0)); cam_on(GARY, 3.6, 38, dz=0.0, tdz=-0.4)
shot(129, s_sniffed, 'sniffed')
def s_looked(t, d): hall_night(); gary_at(GP, hto(GP, TCP), 'skeptic'); u = clamp(t / d); look(GP + V((4.4, -1.6, 4.6)) + V((0.0, 0.8, 0)) * u, headw(GARY) + V((0, 0, -0.3)), 44)
shot(130, s_looked, 'looked')
def s_nomove(t, d): hall_night(); in_case('worried', t); sweat(MAX, t); look(TCP + V((0.0, -3.4, 4.6)), headw(MAX) + V((0, 0, -0.2)), 38)
shot(131, s_nomove, 'nomove')
def s_closer(t, d):
    hall_night(); in_case('worried', t); u = clamp(t / d); p = GP.lerp(V((TCX - 0.2, 3.8, 0)), smooth(u)); gary_at(p, hto(p, TCP), 'skeptic', lean=22 * clamp((u - 0.6) / 0.4))
    look(V((TCX + 5.0, 0.6, 5.4)), V((TCX - 0.6, 5.0, 5.2)), 46)
shot(132, s_closer, 'closer')
GC = V((TCX - 0.2, 3.8, 0))
def s_polish(t, d):
    hall_night(); in_case('shock', t); gary_at(GC, H_N, 'happy', mop=False, armR=-120, lean=22); RAG.location = headw(MAX) + V((0.4 * math.sin(t * 16), -0.9, 0.1)); RAG.rotation_euler = (0, 0, 0)
    look(TCP + V((2.6, -2.0, 5.4)), headw(MAX) + V((0, -0.2, -0.2)), 40)
shot(133, s_polish, 'polish')
def s_nice(t, d):
    hall_night(); in_case('worried', t); w = t > W(134, 4) - 0.05; p = GC + (V((-6.0 * (t - W(134, 4)), 0, 0)) if w else V((0, 0, 0)))
    gary_at(p, H_W if w else H_N, 'smile'); ui_pop('d_nice', above(GARY, 1.7) + V((-0.5, 0, 0)) if not w else V((TCX - 1.6, 3.0, 9.0)), t, 0.1)
    look(V((TCX + 5.6, 1.0, 6.0)), V((TCX - 0.4, 5.2, 4.6)), 52)
shot(134, s_nice, 'nice')
def s_close(t, d): hall_night(); stand(MAX, TCP, H_S, 'cry', armL=-3, armR=-3); MAX['root'].location.z = 0.6 - 0.3 * clamp(t / d); CUP.location = HIDE; look(TCP + V((0.0, -3.6, 4.4)), headw(MAX) + V((0, 0, -0.3)), 40)
shot(135, s_close, 'close')
def s_twoweeks(t, d):
    hall_night(); seg = int(t / (d / 3.0)); tt = t - seg * d / 3.0
    if seg == 0: walk(MAX, V((HX - 12.0, HY, 0)), V((HX + 4.0, HY, 0)), 5.0, tt, 'evil', armL=-60, armR=-60); hcam(HX - 6.0 + 4.0 * tt, tt, d / 3, 10.0)
    elif seg == 1: gary_at(V((HX - 4.0, HY, 0)), H_E, 'evil'); look(V((HX - 1.0, -4.0, 5.0)), headw(GARY) + V((0, 0, -0.4)), 44)
    else:
        stand(MAX, V((HX + 4.0, HY + 1.0, 0)), H_W + 0.4, 'smug', armL=-3, armR=-150); gary_at(V((HX - 4.0, HY, 0)), H_E - 0.3, 'angry')
        look(V((HX, -5.2, 6.0)), V((HX, HY + 0.5, 4.6)), 54)
shot(136, s_twoweeks, 'twoweeks')
def s_glue(t, d):
    frz_open(0); stand(MAX, V((FX - 13.0, 3.6, 0)), H_N - 0.6, 'shock', armL=-95, armR=-95, lean=-15 + shake(t, 8, 18)); look(V((FX - 7.0, 0.6, 5.0)), V((FX - 13.0, 4.4, 4.0)), 48)
shot(137, s_glue, 'glue')
def marbles_on(c, n=30, spread=8.0):
    for k, o in enumerate(MARBLES[:n]): o.location = V(c) + V((spread * (((k * 0.37) % 1.0) - 0.5) * 2, 3.0 * (((k * 0.61) % 1.0) - 0.5), 0.22))
def s_marbles(t, d):
    hall_night(); marbles_on(V((HX, HY, 0))); u = clamp(t / d); stand(MAX, V((HX - 6.0 + 8.0 * u, HY - 2.0, 0)), H_E, 'evil', armL=-3, armR=-80 + 20 * math.sin(t * 12))
    look(V((HX - 1.0, -4.8, 3.6)), V((HX, HY, 0.6)), 50)
shot(138, s_marbles, 'marbles')
def s_slipped(t, d):
    hall_night(); marbles_on(V((HX, HY, 0))); BUCKET.location = V((HX + 3.0, HY, 0)); u = clamp(t / (d * 0.75))
    if u < 1:
        p = V((HX - 3.0 + 6.0 * u, HY, 2.0 * math.sin(math.pi * u))); pose(GARY, p, heading=u * 6 * math.pi, armL=-160, armR=-160, legL=40, legR=-40, lean=-20); sf(GARY, 'shock')
    else:
        stand(GARY, V((HX + 3.0, HY, -1.4)), H_S, 'cry', armL=-170, armR=-170); GARY['hp']['L'].rotation_euler = (math.radians(-170), 0, 0); GARY['hp']['R'].rotation_euler = (math.radians(-170), 0, 0)
    look(V((HX + 1.0, -6.0, 5.0)), V((HX + 1.0, HY, 3.0)), 52)
shot(139, s_slipped, 'slipped')
def s_vents(t, d):
    hall_night(); u = clamp(t / d); VGRATE.location = V((VX, 49.0, 2.5)); p = V((VX, -5.0 + 2.0 * u, 0.2)); crawl(MAX, p + V((0, 0, 0)), H_N, t, 'grin', speed=1.0)
    lamp((VX, -2.0, 3.0), 1400, (1.0, 0.95, 0.85)); look(p + V((0.6, 7.0, 3.0)), p + V((0, 1.0, 1.4)), 54)
shot(140, s_vents, 'vents')
def s_crawl(t, d):
    p = V((VX, 4.0 + 1.6 * t, 0.2)); crawl(MAX, p, H_N, t, 'worried', speed=1.0); sweat(MAX, t); lamp(p + V((0, 2.0, 3.0)), 1400, (1.0, 0.95, 0.85)); ui_pop('hours6', p + V((0, 6.0, 3.2)), t, 0.05, 0.5)
    look(p + V((0.5, 6.0, 3.6)), p + V((0, 1.0, 1.6)), 58)
shot(141, s_crawl, 'crawl')
def s_same(t, d):
    hall_night(); u = clamp(t / (d * 0.5)); VGRATE.location = V((HX - 6.0, 7.75, 2.0)); VGRATE.rotation_euler = (0, 0, 0)
    stand(MAX, V((HX - 6.0, 5.6 - 2.0 * u, 0)), H_S, 'shock'); MLDOOR.rotation_euler = (0, 0, math.radians(-100)); hcam(HX - 6.0, t, d, 8.0, 5.0, 4.0, 48)
shot(142, s_same, 'same')
def s_waiting(t, d):
    hall_night(); stand(MAX, V((HX - 6.0, 3.6, 0)), H_E + 0.3, 'shock'); gary_at(V((HX - 1.6, 3.0, 0)), H_W - 0.3, 'smug', mop=False, armR=-100); held(NUGS[0], GARY, 'R', local=(0, -0.3, -2.0), rot=(0, 0, 0))
    look(V((HX - 3.6, -4.4, 5.6)), V((HX - 3.6, 3.3, 4.8)), 50)
shot(143, s_waiting, 'waiting')
def s_panic(t, d): hall_night(); stand(MAX, V((HX - 6.0, 3.6, 0)), H_E + 0.3 + 0.4 * math.sin(t * 20), 'shock', armL=-170, armR=-170); cam_on(MAX, 4.2, 44, dz=0.2)
shot(144, s_panic, 'panic')
def s_throw(t, d):
    hall_night(); u = clamp(t / d); stand(MAX, V((HX - 6.0, 3.6, 0)), H_E + 0.3, 'angry', armL=-3, armR=-170 + 150 * u)
    sp = V((HX - 5.2, 3.6, 2.6)).lerp(V((HX - 2.4, 3.2, 3.2)), u); pose(STEVE, sp, heading=u * 8, armL=-170, armR=-170, lean=90); sf(STEVE, 'shock')
    gary_at(V((HX - 1.6, 3.0, 0)), H_W - 0.3, 'shock', mop=False); look(V((HX - 3.8, -4.4, 5.0)), V((HX - 3.8, 3.3, 4.0)), 50)
shot(145, s_throw, 'throw')
def s_arm(t, d):
    hall_night(); u = clamp(t / 0.5); lie(STEVE, V((HX - 3.0, 2.2, 0.4)), H_E, 'shock'); gary_at(V((HX - 1.6, 3.0, 0)), H_W - 0.3, 'skeptic', mop=False, armR=-150)
    ARMB.location = (handw(GARY, 'R') + V((0, 0, 0.3))) if u >= 1 else V((HX - 2.6, 3.0, 4.6 + 1.0 * math.sin(math.pi * u))); ARMB.rotation_euler = (t * 6, 0.6, 0)
    look(V((HX - 5.0, -5.4, 5.6)), V((HX - 2.4, 2.8, 3.4)), 52)
shot(146, s_arm, 'arm')
def gary_sad(face='neutral', t=0.0, bucket=True):
    if bucket: BUCKET.location = V((HX - 1.0, 3.4, 0))
    sitat(GARY, HX - 1.0, 3.4, 1.55, H_W + 0.3, face, armL=-40, armR=-40)
def s_never(t, d): hall_night(); gary_at(V((HX - 1.6, 3.0, 0)), H_W - 0.3, 'neutral', mop=False); held(ARMB, GARY, 'R', local=(0, -0.3, -2.0), rot=(0, 0, 0)); cam_on(GARY, 4.6, 42, dz=0.2, tdz=-0.2)
shot(147, s_never, 'never')
def s_kid(t, d):
    hall_night(); gary_at(V((HX - 1.6, 3.0, 0)), H_W - 0.3, 'worried', mop=False); ui_pop('d_kid', above(GARY, 1.6), t, 0.1)
    cam_on(GARY, 6.2, 46, yaw=-10, dz=0.9, tdz=0.9)
shot(148, s_kid, 'kid')
def s_wait(t, d): hall_night(); stand(MAX, V((HX - 6.0, 3.6, 0)), H_E + 0.3, 'skeptic', armL=-3, armR=-150); cam_on(MAX, 4.0, 40, yaw=10, dz=0.1)
shot(149, s_wait, 'wait')
# ===================================================== CHAPTER 6: Gary's story
NIGHT.update({'sat', 'gary', 'closet', 'when', 'year', 'fell'})
def s_sat(t, d): hall_night(); gary_sad('neutral', t); stand(MAX, V((HX - 5.0, 2.6, 0)), H_E, 'skeptic'); look(V((HX - 3.0, -4.6, 4.6)), V((HX - 2.0, 3.2, 3.0)), 48)
shot(150, s_sat, 'sat')
def s_gary(t, d): hall_night(); gary_sad('happy', t); ui_pop('d_name', above(GARY, 1.6), t, 0.1); cam_on(GARY, 6.4, 48, yaw=-12, dz=1.0, tdz=0.9)
shot(151, s_gary, 'gary')
def s_closet(t, d):
    QTV = 0; lamp((QX, 0, 8), 600, (1.0, 0.9, 0.75)); u = clamp(t / d)
    if u < 0.55: floorsit(GARY, QX - 4.5, 0.6, H_S, 'sleep'); zzz(headw(GARY), t)
    else: stand(GARY, V((QX - 2.0, -2.0, 0)), H_S, 'shock', armL=-170, armR=-170)
    look(V((QX + 3.0, -5.4, 6.0)), V((QX - 3.0, 1.0, 3.0)), 56)
shot(152, s_closet, 'closet')
def s_when(t, d): hall_night(); stand(MAX, V((HX - 5.0, 2.6, 0)), H_E, 'skeptic', armL=-3, armR=-130); cam_on(MAX, 4.2, 40, yaw=-12, dz=0.1)
shot(153, s_when, 'when')
def s_year(t, d): hall_night(); gary_sad('worried', t); ui_pop('d_year', above(GARY, 1.6), t, 0.1); cam_on(GARY, 5.8, 46, yaw=-10, dz=0.9, tdz=0.8)
shot(154, s_year, 'year')
def s_fell(t, d):
    hall_night(); BUCKET.location = V((HX - 1.0, 3.4, 0)); u = clamp((t - 0.5) / 0.4)
    if u <= 0: gary_sad('shock', t)
    else: lie(GARY, V((HX + 0.8, 3.4, 0.4)), H_W + 0.3, 'shock'); stars(above(GARY, 0.4), t)
    look(V((HX - 4.0, -4.6, 4.4)), V((HX, 3.2, 2.0)), 50)
shot(155, s_fell, 'fell')
def closet_light(): lamp((QX, -1.0, 8.5), 700, (1.0, 0.9, 0.75))
def s_supply(t, d):
    closet_light(); u = clamp(t / (d * 0.5)); walk(GARY, V((QX + 3.0, -5.0, 0)), V((QX + 1.0, -1.0, 0)), 3.0, t, 'happy'); walk(MAX, V((QX + 5.0, -5.0, 0)), V((QX + 3.4, -2.6, 0)), 3.0, t, 'shock')
    look(V((QX - 5.0, -5.0, 8.4)), V((QX + 1.6, -0.6, 2.4)), 62)
shot(156, s_supply, 'supply')
def s_tv(t, d): closet_light(); look(V((QX + 3.4, -3.6, 4.0)), V((QX + 4.6, 2.6, 3.2)), 44)
shot(157, s_tv, 'tv')
def s_calendar(t, d): closet_light(); ui_pop('yr1998', V((QX - 3.2, 5.0, 8.6)), t, 0.3, 0.6); look(V((QX - 1.0, 1.2, 7.2)), V((QX - 1.0, 5.7, 7.5)), 40)
shot(158, s_calendar, 'calendar')
def s_tally(t, d): closet_light(); stand(MAX, V((QX - 4.6, -3.0, 0)), H_W - 0.4, 'shock'); look(V((QX + 1.0, -4.6, 6.0)), V((QX - 7.6, 0.5, 5.0)), 54)
shot(159, s_tally, 'tally')
def s_summers(t, d):
    seg = t > W(160, 6) - 0.05; lamp((FDX, 1.0, 7.0), 1600 if not seg else 0, NIGHTB)
    if not seg: CHAIN.location = V((FDX, 7.1, 3.6))
    look(V((FDX, -3.0, 5.4)), V((FDX, 7.5, 4.4)), 46)
shot(160, s_summers, 'summers')
def s_again(t, d): closet_light(); floorsit(GARY, QX - 4.5, 0.4, H_S, 'sleep'); zzz(headw(GARY), t); look(V((QX - 2.4, -4.0, 4.0)), headw(GARY) + V((0, 0, -0.6)), 44)
shot(161, s_again, 'again')
def s_cozy(t, d): closet_light(); floorsit(GARY, QX - 4.5, 0.4, H_S, 'happy', armL=-40, armR=-40); ui_pop('d_cozy', above(GARY, 1.3) + V((1.0, 0, 0)), t, 0.1); cam_on(GARY, 5.6, 46, yaw=10, dz=0.8, tdz=0.9)
shot(162, s_cozy, 'cozy')
def diary(nm, t, t0=0.1):
    closet_light(); floorsit(GARY, QX - 1.0, 3.0, H_S, 'neutral', armL=-80, armR=-80); ui_pop(nm, headw(GARY) + V((0, -2.4, -1.2)), t, t0, 0.9)
    look(headw(GARY) + V((0.0, -8.0, 0.2)), headw(GARY) + V((0, -2.4, -1.0)), 40)
def s_diary(t, d): diary('dg1', t, W(163, 7) - 0.1)
shot(163, s_diary, 'diary')
def s_d500(t, d): diary('dg500', t)
shot(164, s_d500, 'd500')
def s_d9000(t, d): diary('dg9000', t)
shot(165, s_d9000, 'd9000')
def kevin_mop(p, t):
    MOP.location = V(p); MOP.rotation_euler = (0, 0, 0); KEVIN.hide_render = False
def s_kevin(t, d):
    closet_light(); stand(GARY, V((QX - 1.5, 2.0, 0)), H_E - 0.3, 'happy', armL=-3, armR=-60); kevin_mop(V((QX + 0.2, 1.0, 0)), t)
    stand(MAX, V((QX + 2.6, 1.6, 0)), H_W + 0.3, 'grin'); steve_at(V((QX + 1.4, 0.2, 0)), H_W, 'neutral'); look(V((QX + 0.6, -5.0, 5.6)), V((QX + 0.6, 1.2, 3.6)), 56)
shot(166, s_kevin, 'kevin')
def s_dontget(t, d):
    closet_light(); kevin_mop(V((QX - 0.8, 1.0, 0)), t); MOP.rotation_euler = (0, math.radians(-12), 0); steve_at(V((QX + 1.0, 1.0, 0)), H_W, 'angry', armL=-90, armR=-90)
    look(V((QX + 0.1, -4.8, 4.0)), V((QX + 0.1, 1.0, 2.8)), 48)
shot(167, s_dontget, 'dontget')
def chat(gface, mface, t, garm=-40):
    closet_light(); floorsit(GARY, QX - 2.0, 1.2, H_E - 0.4, gface, armL=-40, armR=garm); floorsit(MAX, QX + 2.2, 1.2, H_W + 0.4, mface, armL=-40, armR=-90 + 15 * math.sin(t * 8))
def s_outside(t, d): chat('skeptic', 'happy', t); held(PHONE, MAX); tex_swap(PHONE_M, 'p_hello.png'); look(V((QX + 0.1, -4.8, 4.6)), V((QX + 0.1, 1.2, 2.0)), 52)
shot(168, s_outside, 'outside')
def s_lying(t, d): chat('skeptic', 'happy', t); cam_on(GARY, 4.2, 40, dz=0.1, tdz=-0.1)
shot(169, s_lying, 'lying')
def s_games(t, d): chat('shock', 'grin', t); look(V((QX - 1.0, -4.4, 4.2)), headw(MAX) + V((-0.6, 0, -0.5)), 46)
shot(170, s_games, 'games')
def s_cried(t, d): chat('cry', 'worried', t); tears(GARY, t); cam_on(GARY, 4.0, 40, dz=0.1, tdz=0.0)
shot(171, s_cried, 'cried')
def s_robot(t, d): chat('shock', 'smug', t); cam_on(MAX, 4.6, 42, dz=0.2, tdz=0.0)
shot(172, s_robot, 'robot')
def s_fainted(t, d):
    closet_light(); u = clamp(t / 0.35); floorsit(MAX, QX + 2.2, 1.2, H_W + 0.4, 'shock'); lie(GARY, V((QX - 2.6, 1.2, 0.4)), H_E, 'sleep'); stars(above(GARY, 0.2), t)
    look(V((QX - 0.4, -4.8, 6.4)), V((QX - 1.4, 1.0, 1.0)), 54)
shot(173, s_fainted, 'fainted')
def s_woke(t, d): chat('angry', 'shock', t, garm=-120); ui_pop('d_getout', above(GARY, 1.4), t, W(174, 5) - 0.1); cam_on(GARY, 5.8, 46, yaw=-12, dz=0.8, tdz=0.8)
shot(174, s_woke, 'woke')
def s_agreed(t, d): chat('happy', 'smug', t); cam_on(MAX, 4.4, 40, yaw=10, dz=0.2)
shot(175, s_agreed, 'agreed')
def s_team(t, d):
    stand(GARY, V((HX - 1.6, HY, 0)), H_S + 0.3, 'happy', armL=-3, armR=-160); stand(MAX, V((HX + 1.6, HY, 0)), H_S - 0.3, 'grin', armL=-160, armR=-3)
    held(MOP, GARY, 'L', local=(0, -0.5, -2.4), rot=(0, 0, 0)); look(V((HX, -5.6, 5.0)), V((HX, HY, 4.0)), 54)
shot(176, s_team, 'team')
def s_corner(t, d):
    u = clamp(t / d); walk(GARY, V((HX - 14.0, HY, 0)), V((HX + 10.0, HY, 0)), 4.0, t, 'smug'); walk(MAX, V((HX - 16.0, HY - 1.4, 0)), V((HX + 8.0, HY - 1.4, 0)), 4.0, t, 'happy', ph=1.2)
    hcam(GARY['root'].location.x - 1.0, t, d, 10.0)
shot(177, s_corner, 'corner')
# ===================================================== CHAPTER 7: skills + the plan
def s_skills(t, d): gary_at(V((HX, HY, 0)), H_S, 'smug', armR=-150); stand(MAX, V((HX + 3.0, HY, 0)), H_W + 0.5, 'grin'); hcam(HX + 1.5, t, d, 10.0, 5.6, 4.4, 52)
shot(178, s_skills, 'skills')
def s_surf(t, d):
    p = V((HX - 14.0 + 9.0 * t, HY - 0.8, 0.15)); stand(MAX, p, H_E, 'stars', armL=-90, armR=-90, sideL=-50, sideR=-50, lean=-10); MOP.location = p + V((0, 0, 0)); MOP.rotation_euler = (0, math.radians(90), 0)
    for k, o in enumerate(DROPS[:14]): o.location = p + V((-0.6 - k * 0.5, 0.2 * math.sin(k), 0.1 + 0.4 * ((k * 0.3) % 1)))
    look(p + V((6.0, -6.0, 4.0)), p + V((0, 0, 2.8)), 50)
shot(179, s_surf, 'surf')
VM = V((HX + 14.0, 7.0, 0))
def s_vending(t, d):
    stand(MAX, VM + V((0.0, -2.4, 0)), H_N, 'evil', armL=-3, armR=-100 + 10 * math.sin(t * 20)); held(RULER, MAX, 'R', local=(0, -0.4, -2.0), rot=(math.radians(-90), 0, 0))
    for k, o in enumerate(NUGS[:4]): o.location = VM + V((-0.6 + k * 0.4, -1.3, 0.2 + 0.4 * ((t * 2 + k * 0.3) % 1)))
    look(VM + V((5.0, -4.0, 5.0)), VM + V((0, -2.0, 3.2)), 50)
shot(180, s_vending, 'vending')
def s_cook(t, d):
    HTR = V((CX - 14.2, 0.0, 1.6)); stand(GARY, V((CX - 11.0, 0.0, 0)), H_W, 'smug', armL=-3, armR=-90); held(NUGBIG, GARY, 'R', local=(0, -0.6, -2.1), rot=(0, 0, 0))
    for k, o in enumerate(SMOKE[:4]): f = (t * 0.8 + k * 0.25) % 1.0; o.location = HTR + V((0.8, 0.3 * k - 0.5, 2.0 + 3.0 * f)); s_ = 0.3 + 0.5 * f; o.scale = (s_,) * 3
    look(V((CX - 13.0, -6.0, 5.6)), V((CX - 12.0, 0.0, 3.6)), 50)
shot(181, s_cook, 'cook')
def dance(k, p, h, t, face='grin', amp=1.0):
    c = math.sin(t * 9); pose(k, V(p) + V((0, 0, 0.25 * abs(c))), heading=h + 0.3 * math.sin(t * 4.5), armL=-90 + 70 * c * amp, armR=-90 - 70 * c * amp, legL=20 * c, legR=-20 * c, lean=6 * c); sf(k, face)
def s_modern(t, d): dance(MAX, V((HX + 1.8, HY, 0)), H_W + 0.5, t, 'grin'); dance(GARY, V((HX - 2.0, HY, 0)), H_E - 0.5, t * 0.6, 'worried', 0.5); hcam(HX, t, d, 9.0)
shot(182, s_modern, 'modern')
def s_nocap(t, d): stand(MAX, V((HX + 1.8, HY, 0)), H_W + 0.5, 'smug', armL=-3, armR=-130); stand(GARY, V((HX - 2.0, HY, 0)), H_E - 0.5, 'skeptic'); ui_pop('d_nocap', above(MAX, 1.6), t, 0.1); hcam(HX, t, d, 8.0)
shot(183, s_nocap, 'nocap')
def s_nohat(t, d): stand(GARY, V((HX - 2.0, HY, 0)), H_E - 0.5, 'grin', armL=-3, armR=-150); ui_pop('d_nohat', above(GARY, 1.6), t, 0.05); cam_on(GARY, 5.4, 44, yaw=12, dz=0.8, tdz=0.7)
shot(184, s_nohat, 'nohat')
def plan_table(gface, mface, t):
    tex_swap(BOARD_M, 's_detention.png' if False else 's_math.png'); sitat(GARY, CX + 4.0, -1.0, 2.05, H_W + 0.3, gface, armL=-60, armR=-60); sitat(MAX, CX - 2.0, -1.0, 2.05, H_E - 0.3, mface, armL=-60, armR=-60)
def s_day42(t, d): plan_table('neutral', 'smug', t); ui_pop('day42', V((CX + 1.0, 0.0, 8.0)), t, 0.05); look(V((CX + 1.0, -9.0, 9.0)), V((CX + 1.0, -1.0, 3.4)), 54)
shot(185, s_day42, 'day42')
def s_everydoor(t, d):
    u = clamp(t / d); MKEY.location = V((IX, 0.0, 4.0)); MKEY.rotation_euler = (0, 0, t * 1.2); ui_pop('mkey', V((IX, 0.0, 6.6)), t, W(186, 11) - 0.1, 0.8)
    for k, o in enumerate(SPARK): a = k * 0.52 + t * 2; o.location = V((IX + 1.4 * math.cos(a), -0.4, 4.0 + 1.4 * math.sin(a)))
    look(V((IX, -6.0, 4.4)), V((IX, 0.0, 4.4)), 40)
shot(186, s_everydoor, 'everydoor')
def s_hid2(t, d):
    seg = t > W(187, 12) - 0.1
    if not seg: plan_table('neutral', 'skeptic', t); cam_on(GARY, 5.4, 44, yaw=-14, dz=0.6, tdz=0.4)
    else: walk(GARY, V((OX - 8.0, 0.0, 0)), V((OX + 8.0, 0.0, 0)), 4.0, t, 'worried'); look(V((OX, -12.0, 6.0)), V((OX, 2.0, 4.0)), 56)
shot(187, s_hid2, 'hid2')
def s_checked(t, d): plan_table('worried', 'skeptic', t); ui_pop('d_checked', above(GARY, 1.6), t, 0.1); cam_on(GARY, 6.2, 48, yaw=-14, dz=0.9, tdz=0.9)
shot(188, s_checked, 'checked')
def s_where(t, d): plan_table('worried', 'shock', t); cam_on(MAX, 4.4, 40, yaw=10, dz=0.2)
shot(189, s_where, 'where')
def s_basement(t, d): plan_table('worried', 'shock', t); GARY['neck'].rotation_euler = (math.radians(-25), 0, 0); cam_on(GARY, 3.8, 38, dz=-0.6, tdz=-0.2)
shot(190, s_basement, 'basement')
def s_why(t, d): plan_table('worried', 'skeptic', t); cam_on(MAX, 4.6, 40, yaw=-10, dz=0.2)
shot(191, s_why, 'why')
def s_lives(t, d):
    plan_table('worried', 'worried', t); lamp((CX + 4.0, -4.0, 4.0), 800, (0.7, 0.75, 1.0)); ui_pop('d_lives', above(GARY, 1.6), t, 0.1, 1.0 if t < W(192, 7) - 0.1 else 0.0)
    cam_on(GARY, 5.6 - 1.0 * clamp(t / d), 44, yaw=-8, dz=0.6, tdz=0.4)
shot(192, s_lives, 'lives')
def s_hamster(t, d): plan_table('neutral', 'skeptic', t); ui_pop('d_nibbles', above(GARY, 1.6), t, 0.1); cam_on(GARY, 6.2, 48, yaw=-12, dz=0.9, tdz=0.9)
shot(193, s_hamster, 'hamster')
CAGE = V((CX + 10.0, 9.0, 3.4))
def s_cute(t, d):
    box_ = 0; dpose(NIBS, CAGE, H_S + 0.3 * math.sin(t * 2), 'sit', t, jaw=10 * abs(math.sin(t * 8)), wag=0.5, tilt=10 * math.sin(t * 3))
    for k in range(3): pass
    look(CAGE + V((0.6, -3.0, 0.8)), dhead(NIBS) + V((0, 0, -0.1)), 34)
shot(194, s_cute, 'cute')
def s_escaped(t, d): u = clamp(t / d); dpose(NIBS, V((HX - 10.0 + 10.0 * u, 1.0, 0)), H_E, 'run', t, speed=2.0); look(V((HX - 6.0 + 9.0 * u, -2.0, 1.4)), dhead(NIBS), 40)
shot(195, s_escaped, 'escaped')
def s_living(t, d):
    lamp((BX, -2.0, 6.0), 2000, (1.0, 0.85, 0.6)); u = clamp(t / d); look(V((BX - 10.0 + 4.0 * u, -12.0, 9.0)), V((BX, 4.0, 1.0)), 54)
shot(196, s_living, 'living')
def s_so(t, d): plan_table('worried', 'skeptic', t); cam_on(MAX, 4.2, 40, yaw=10, dz=0.2)
shot(197, s_so, 'so')
def s_notlittle(t, d): plan_table('worried', 'shock', t); sweat(GARY, t); ui_pop('d_little', above(GARY, 1.6), t, 0.1); cam_on(GARY, 6.0, 46, yaw=-14, dz=0.9, tdz=0.9)
shot(198, s_notlittle, 'notlittle')
# ===================================================== CHAPTER 8: Mr. Nibbles
BASE_SH = {'opened2', 'smellb', 'crumbs', 'squeakb', 'weights', 'nibbles', 'bus', 'cheeks', 'keyneck', 'scream', 'charge', 'boiler', 'mopthrow', 'rip', 'nugthrow', 'stopped', 'idea', 'wants',
           'opendoor', 'stuffed', 'sleepy', 'snore', 'tiptoe', 'oneeye', 'sniffhand', 'lick', 'notevil', 'gavekey'}
NIGHT.update(BASE_SH)
def armor_on(k, trays=True):
    s = k['s']; h = k['root'].rotation_euler.z
    if trays:
        for j, o in enumerate(TRAYA[:2]):
            o.location = k['root'].location + V((0, 0, (2.6 + 0.6 * j) * s)) + fvec(h) * 0.75 * s; o.rotation_euler = (math.radians(90), 0, h); o.scale = (s * 0.9, s * 0.9, 1)
def helmet_on(k): HELMB.location = headw(k) + V((0, 0, 0.75 * k['s'])); HELMB.rotation_euler = (0, 0, 0); HELMB.scale = (k['s'],) * 3
def base_light(e=1400): lamp((BX - 6.0, -6.0, 9.0), e * 2.2, (1.0, 0.85, 0.6))
NIBP = V((BX + 2.0, 1.0, 0))
def nib_key(dg=NIB):
    h = dhead(dg); MKEY.location = h + V((0, -0.3 * dg['s'], -1.0 * dg['s'])); MKEY.rotation_euler = (0, 0, math.sin(CUR_T[0] * 3) * 0.2); MKEY.scale = (dg['s'] * 0.35,) * 3
def nib_cheeks(k=1.0, dg=NIB):
    if k <= 0: return
    h = dhead(dg); s = dg['s']
    for j, o in enumerate(CHEEKS): o.location = h + V(((-0.55 if j else 0.55) * s * (0.9 + 0.3 * k), 0.25 * s, -0.25 * s)); o.scale = (0.42 * s * k,) * 3
def nib(p, h, mode='stand', t=0.0, cheeks=1.0, key=True, **kw):
    dpose(NIB, p, h, mode, t, **kw); nib_cheeks(cheeks)
    if key: nib_key()
def trio(p, h, faces=('worried', 'worried', 'neutral'), t=0.0, spread=2.6):
    rt = rvec(h)
    stand(GARY, p - rt * spread, h, faces[0], armL=-30, armR=-30); armor_on(GARY); stand(MAX, p, h, faces[1], armL=-30, armR=-30); helmet_on(MAX)
    steve_at(p + rt * spread * 0.9, h, faces[2])
def s_day60(t, d): trio(V((HX - 4.0, HY, 0)), H_S, ('smug', 'smug', 'neutral'), t); ui_pop('day60', V((HX - 4.0, HY, 8.6)), t, 0.05); hcam(HX - 4.0, t, d, 10.0)
shot(199, s_day60, 'day60')
def s_armor(t, d): stand(GARY, V((HX - 6.6, HY, 0)), H_S, 'smug', armL=-3, armR=-3); armor_on(GARY); cam_on(GARY, 7.0, 46, dz=-0.6, tdz=-1.2)
shot(200, s_armor, 'armor')
def s_helmet(t, d): stand(MAX, V((HX - 4.0, HY, 0)), H_S, 'grin', armL=-150, armR=-150); helmet_on(MAX); cam_on(MAX, 4.6, 42, dz=0.4, tdz=0.4)
shot(201, s_helmet, 'helmet')
def s_support(t, d): steve_at(V((HX - 1.6, HY, 0)), H_S, 'smile', armL=-3, armR=-160); cam_on(STEVE, 4.8, 42, dz=0.2)
shot(202, s_support, 'support')
def s_opened2(t, d):
    u = clamp(t / 0.8); BDOOR.rotation_euler = (0, 0, 0); base_light(200 + 500 * u); trio(V((BX - 14.0, -9.0, 3.0)), H_N, ('worried', 'worried', 'neutral'), t, 1.8)
    look(V((BX - 12.0, 0.0, 6.0)), V((BX - 14.0, -9.0, 4.4)), 50)
shot(203, s_opened2, 'opened2')
def s_smellb(t, d): base_light(700); stand(MAX, V((BX - 12.0, -6.0, 0)), H_N, 'burp', armL=-3, armR=-3); helmet_on(MAX); cam_on(MAX, 4.0, 40, dz=0.2, tdz=0.2)
shot(204, s_smellb, 'smellb')
def s_crumbs(t, d): base_light(900); trio(V((BX - 10.0, -6.0, 0)), H_N + 0.3, ('shock', 'shock', 'neutral'), t, 2.0); look(V((BX - 4.0, -13.0, 6.0)), V((BX, -2.0, 0.4)), 54)
shot(205, s_crumbs, 'crumbs')
def s_squeakb(t, d): base_light(900); trio(V((BX - 6.0, -4.0, 0)), H_N, ('shock', 'shock', 'shock'), t, 2.4); ui_pop('squeak', V((BX - 6.0, 4.0, 7.0)), t, W(206, 4) - 0.05); look(V((BX - 6.0, -12.0, 5.0)), V((BX - 6.0, -4.0, 4.0)), 48, roll=shake(t, 1.2, 25))
shot(206, s_squeakb, 'squeakb')
def s_weights(t, d): base_light(900); stand(MAX, V((BX - 6.0, -4.0, 0)), H_S, 'worried'); helmet_on(MAX); sweat(MAX, t); cam_on(MAX, 4.4, 40, dz=0.2, tdz=0.2)
shot(207, s_weights, 'weights')
def s_nibbles(t, d):
    base_light(1200); u = clamp(t / d); nib(NIBP + V((0, 6.0 - 5.0 * u, 0)), H_S, 'walk', t, jaw=8, wag=0.3, speed=0.6); lamp((BX + 2.0, -4.0, 6.0), 1500 * u, (1.0, 0.8, 0.55))
    look(V((BX - 4.0, -13.0, 4.0)), NIBP + V((0, 0, 5.0)), 54)
shot(208, s_nibbles, 'nibbles')
def s_bus(t, d):
    base_light(1400); nib(NIBP, H_S + 0.2, 'stand', t, jaw=6, wag=0.4); trio(V((BX - 8.0, -9.0, 0)), H_N + 0.6, ('shock', 'shock', 'shock'), t, 2.0)
    ui_pop('bus', NIBP + V((-6.0, -2.0, 11.0)), t, 0.2, 0.9); look(V((BX - 12.0, -13.0, 7.4)), NIBP + V((-3.0, 0, 4.4)), 60)
shot(209, s_bus, 'bus')
def s_cheeks(t, d): base_light(1400); nib(NIBP, H_S, 'stand', t, cheeks=1.0 + 0.1 * math.sin(t * 6), jaw=4); look(dhead(NIB) + V((1.6, -10.0, 0.4)), dhead(NIB) + V((0, 0, -0.6)), 46)
shot(210, s_cheeks, 'cheeks')
def s_keyneck(t, d):
    base_light(1400); nib(NIBP, H_S, 'stand', t, jaw=4); p = MKEY.location
    for k, o in enumerate(SPARK): a = k * 0.52 + t * 2; o.location = p + V((1.2 * math.cos(a), -0.6, 1.2 * math.sin(a)))
    ui_pop('mkey', p + V((0, -0.8, 2.6)), t, W(211, 11) - 0.1, 0.8); look(p + V((0.6, -6.0 + 1.4 * clamp(t / d), 0.6)), p + V((0, 0, 0.2)), 38)
shot(211, s_keyneck, 'keyneck')
def s_scream(t, d):
    base_light(1400); trio(V((BX - 6.0, -6.0, 0)), H_N, ('shock', 'shock', 'shock'), t, 2.4)
    for k in (GARY, MAX, STEVE): k['sh']['L'].rotation_euler = (math.radians(-170), 0, 0); k['sh']['R'].rotation_euler = (math.radians(-170), 0, 0)
    u = clamp((t - W(212, 5)) / 0.4); JAW.location = headw(STEVE) + V((0, -0.4, -0.7 - 2.6 * u * u)) if t > W(212, 5) else HIDE
    look(V((BX - 6.0, 2.0, 5.4)), V((BX - 6.0, -6.0, 4.6)), 50, roll=shake(t, 1.5, 30))
shot(212, s_scream, 'scream')
def run_loop(t, r=11.0, w=0.8, lag=0.0):
    a = -t * w + lag; return V((BX + 2.0 + r * math.cos(a), 1.0 + r * 0.55 * math.sin(a), 0)), a - math.pi / 2
def runner(k, t, lag, face='shock', r=11.0):
    p, hh = run_loop(t, r, 0.8, lag); c = math.sin(2 * math.pi * 2.6 * t + lag * 3); pose(k, p, heading=hh + math.pi / 2 - math.pi / 2 + math.pi, legL=45 * c, legR=-45 * c, armL=-160 + 20 * c, armR=-160 - 20 * c); sf(k, face); return p
def chase(t, nib_on=True):
    base_light(1500); pm = runner(MAX, t, 0.0); helmet_on(MAX); pg = runner(GARY, t, -0.35); armor_on(GARY); runner(STEVE, t, 0.35, 'shock')
    if nib_on: pn, hn = run_loop(t, 11.0, 0.8, -1.4); nib(pn, hn + math.pi, 'run', t, jaw=25, speed=1.2)
    return pm
def s_charge(t, d):
    base_light(1500); u = clamp(t / d); nib(NIBP + V((0, -4.0 * u, 0)), H_S, 'run', t, jaw=30, speed=1.4); trio(V((BX - 6.0, -9.0, 0)), H_N, ('shock', 'shock', 'shock'), t, 2.4)
    look(V((BX - 10.0, -13.5, 3.0)), NIBP + V((0, -3.0, 4.0)), 58, roll=shake(t, 2.0, 30))
shot(213, s_charge, 'charge')
def s_boiler(t, d): chase(t); look(V((BX + 2.0, -13.5, 10.6)), V((BX + 2.0, 1.0, 0.0)), 64)
shot(214, s_boiler, 'boiler')
def s_mopthrow(t, d):
    base_light(1500); u = clamp(t / (d * 0.5)); nib(NIBP + V((0, -2.0, 0)), H_S, 'stand', t, jaw=20 + 20 * math.sin(t * 12) if u >= 1 else 30)
    stand(GARY, V((BX - 4.0, -9.0, 0)), H_N + 0.5, 'angry', armL=-3, armR=-170 + 140 * u); armor_on(GARY)
    MOP.location = V((BX - 4.0, -9.0, 4.0)).lerp(dhead(NIB) + V((0, -1.0, -1.0)), u); MOP.rotation_euler = (t * 8, 0, 0); KEVIN.hide_render = False
    if u >= 1: MOP.scale = (max(0.01, 1 - 2 * (t - d * 0.5)),) * 3
    look(V((BX - 9.0, -13.5, 6.0)), V((BX - 1.0, -4.0, 5.0)), 56)
shot(215, s_mopthrow, 'mopthrow')
def s_rip(t, d): base_light(1500); stand(GARY, V((BX - 4.0, -9.0, 0)), H_N + 0.5, 'cry', armL=-3, armR=-3); armor_on(GARY); tears(GARY, t); ui_pop('rip', above(GARY, 1.6), t, 0.05); cam_on(GARY, 6.0, 46, dz=0.8, tdz=0.8)
shot(216, s_rip, 'rip')
def s_nugthrow(t, d):
    base_light(1500); u = clamp(t / d); stand(MAX, V((BX - 6.0, -8.0, 0)), H_N, 'angry', armL=-3, armR=-170 + 150 * u); helmet_on(MAX)
    NUGBIG.location = V((BX - 6.0, -7.0, 4.0)).lerp(V((BX - 1.0, -4.0, 0.3)), u) + V((0, 0, 2.0 * math.sin(math.pi * u))); NUGBIG.rotation_euler = (t * 9, t * 5, 0)
    look(V((BX - 10.0, -13.0, 4.0)), V((BX - 4.0, -6.0, 3.0)), 50)
shot(217, s_nugthrow, 'nugthrow')
def s_stopped(t, d):
    base_light(1500); NUGBIG.location = V((BX - 1.0, -4.0, 0.3)); lk_ = 0 if t < W(218, 9) - 0.1 else 1
    nib(NIBP + V((0, -1.0, 0)), H_S, 'stand', t, jaw=0, tilt=-40 if not lk_ else 0, look=0.0 if not lk_ else 0.4); look(dhead(NIB) + V((-3.0, -11.0, -1.0)), dhead(NIB) + V((0, 0, -2.0)), 48)
shot(218, s_stopped, 'stopped')
def s_idea(t, d): base_light(1500); stand(MAX, V((BX - 6.0, -8.0, 0)), H_N + 0.4, 'smug' if t > 0.4 else 'skeptic', armL=-3, armR=-150); helmet_on(MAX); sparks(above(MAX, 0.8), t, 0.3, 1.2); cam_on(MAX, 4.4, 40, yaw=180 - 20, dz=0.3)
shot(219, s_idea, 'idea')
def s_wants(t, d): base_light(1500); stand(MAX, V((BX - 6.0, -8.0, 0)), H_S + 0.6, 'grin', armL=-3, armR=-160); helmet_on(MAX); ui_pop('d_wants', above(MAX, 1.6), t, 0.05); cam_on(MAX, 6.0, 46, yaw=-10, dz=0.9, tdz=0.9)
shot(220, s_wants, 'wants')
def frz_base(open_=0.0):
    FRZ.location = V((BX - 6.0, -4.0, 0)); FRZ.rotation_euler = (0, 0, math.radians(180 - 30)); FRZDOOR.rotation_euler = (0, 0, math.radians(-115 * smooth(open_)))
def s_upstairs(t, d):
    u = clamp(t / d); FRZ.location = V((FX - 8.0 + 10.0 * u, -2.0, 0)); FRZ.rotation_euler = (0, 0, 0)
    for j, k in enumerate((GARY, MAX)): p = FRZ.location + V((-3.6 - 2.2 * j, -1.0, 0)); c = math.sin(t * 16 + j); pose(k, p, heading=H_E, armL=-90, armR=-90, lean=25, legL=40 * c, legR=-40 * c); sf(k, 'angry')
    look(V((FX - 2.0, -11.0, 6.0)), FRZ.location + V((-3.0, 0, 3.0)), 52)
shot(221, s_upstairs, 'upstairs')
def s_opendoor(t, d):
    base_light(1500); frz_base(clamp(t / 0.5)); stand(MAX, V((BX - 8.6, -6.6, 0)), H_E - 0.6, 'grin', armL=-3, armR=-90); helmet_on(MAX)
    nib(NIBP + V((-2.0, -2.0, 0)), hto(NIBP, FRZ.location) + 0.3 * math.sin(t * 9), 'up', t, jaw=30, wag=2.0)
    look(V((BX - 14.0, -13.0, 9.0)), V((BX - 3.0, -2.0, 4.0)), 60)
shot(222, s_opendoor, 'opendoor')
def s_stuffed(t, d):
    base_light(1500); frz_base(1); u = clamp(t / d); nib(NIBP + V((-3.0, -3.0, 0)), hto(NIBP, FRZ.location), 'stand', t, cheeks=1.0 + 1.4 * u, jaw=20 * abs(math.sin(t * 10)), tilt=-20)
    look(dhead(NIB) + V((5.0, -9.0, 0.6)), dhead(NIB) + V((0, 0, -0.6)), 50)
shot(223, s_stuffed, 'stuffed')
def s_sleepy(t, d):
    base_light(1200); u = clamp((t - 0.9) / 0.6); nib(NIBP, H_S, 'lie' if u > 0 else 'sit', t, cheeks=2.4, jaw=0); NIB['root'].rotation_euler = (0, math.radians(-160 * u), H_S)
    look(V((BX + 8.0, -12.0, 9.0)), NIBP + V((0, 0, 2.0)), 56)
shot(224, s_sleepy, 'sleepy')
def nib_sleep(t, cheeks=2.4, key=True):
    dpose(NIB, NIBP + V((0, 0, 0)), H_S, 'lie', t, jaw=4 * abs(math.sin(t * 2)), wag=0.0); nib_cheeks(cheeks)
    if key: nib_key()
    zzz(dhead(NIB) + V((0, 0, 1.0)), t)
def s_snore(t, d): base_light(1000); nib_sleep(t); NIB['body'].scale = (1, 1, 1 + 0.06 * math.sin(t * 3)); look(dhead(NIB) + V((3.0, -9.0, 2.0)), dhead(NIB) + V((0, 0, 0.6)), 48)
shot(225, s_snore, 'snore')
def s_tiptoe(t, d):
    base_light(1000); nib_sleep(t); u = clamp(t / d); p = V((BX - 6.0, -8.0, 0)).lerp(dhead(NIB) * V((1, 1, 0)) + V((-1.6, -3.0, 0)), smooth(u))
    pose(MAX, p, heading=hto(p, NIBP), armL=-60, armR=-60 - 60 * clamp((u - 0.6) / 0.4), legL=20 * math.sin(t * 6), legR=-20 * math.sin(t * 6), lean=12); sf(MAX, 'worried'); helmet_on(MAX)
    look(V((BX - 10.0, -13.0, 4.6)), p + V((1.0, 2.0, 3.0)), 50)
shot(226, s_tiptoe, 'tiptoe')
MAXK = None
def max_reach(face='shock'):
    p = V((dhead(NIB).x - 1.6, dhead(NIB).y - 3.0, 0)); stand(MAX, p, hto(p, dhead(NIB)), face, armL=-60, armR=-120); helmet_on(MAX); return p
def s_oneeye(t, d): base_light(1000); dpose(NIB, NIBP, H_S, 'lie', t, jaw=0); nib_cheeks(2.4); nib_key(); max_reach('shock'); look(dhead(NIB) + V((1.4, -6.4, 0.8)), dhead(NIB) + V((-0.6, -1.5, -0.4)), 46)
shot(227, s_oneeye, 'oneeye')
def s_sniffhand(t, d): base_light(1000); dpose(NIB, NIBP, H_S, 'lie', t, jaw=0, tilt=-10 + 6 * math.sin(t * 14)); nib_cheeks(2.0); nib_key(); max_reach('worried'); look(dhead(NIB) + V((3.6, -5.6, 0.4)), dhead(NIB) + V((-0.8, -1.6, -0.4)), 44)
shot(228, s_sniffhand, 'sniffhand')
def s_lick(t, d): base_light(1000); dpose(NIB, NIBP, H_S, 'lie', t, jaw=30, tongue=True, wag=1.5); nib_cheeks(2.0); nib_key(); max_reach('shock'); look(dhead(NIB) + V((3.6, -6.0, 1.0)), dhead(NIB) + V((-0.8, -1.6, -0.6)), 46)
shot(229, s_lick, 'lick')
def s_notevil(t, d): base_light(1000); dpose(NIB, NIBP, H_S, 'lie', t, jaw=8, wag=1.2); nib_cheeks(1.6); nib_key(); p = max_reach('happy'); ui_pop('heart', dhead(NIB) + V((0, -1.0, 3.6)), t, 0.4, 0.8); look(V((BX - 6.0, -13.0, 6.0)), (p + dhead(NIB)) * 0.5 + V((0, 0, 1.0)), 52)
shot(230, s_notevil, 'notevil')
def s_gavekey(t, d):
    base_light(1000); dpose(NIB, NIBP, H_S, 'sit', t, jaw=6, wag=1.6); nib_cheeks(1.2); u = clamp(t / (d * 0.6)); p = max_reach('stars')
    MAX['sh']['R'].rotation_euler = (math.radians(-150), 0, 0); MKEY.location = (dhead(NIB) + V((0, -1.0, -1.6))).lerp(handw(MAX, 'R') + V((0, 0, 0.2)), smooth(u)); MKEY.scale = (0.6,) * 3; MKEY.rotation_euler = (0, 0, t)
    look(V((p.x + 3.0, p.y - 6.0, 5.0)), p + V((0, 0, 4.0)), 46)
shot(231, s_gavekey, 'gavekey')
# ===================================================== CHAPTER 9: the timer + last night
def key_in(face='grin', turn=0.0):
    stand(MAX, V((FDX - 2.0, 5.6, 0)), H_N, face, armL=-3, armR=-95); MKEY.location = V((FDX - 2.0, 7.2, 3.7)); MKEY.rotation_euler = (math.radians(90), turn, 0); MKEY.scale = (0.5,) * 3
def s_day91(t, d):
    ui_pop('day91', V((HX + 8.0, HY, 8.6)), t, 0.05); walk(MAX, V((HX + 2.0, HY, 0)), V((FDX - 2.0, 5.0, 0)), 7.0, t, 'grin', armL=-160, armR=-30); walk(GARY, V((HX - 1.0, HY - 1.0, 0)), V((FDX - 5.0, 4.0, 0)), 7.0, t, 'happy', ph=1.0)
    look(V((HX + 12.0, -5.5, 6.0)), V((FDX - 4.0, 4.0, 4.0)), 54)
shot(232, s_day91, 'day91')
def s_keyin(t, d): key_in('grin', math.radians(90) * clamp((t - 0.6) / 0.4)); look(V((FDX + 1.4, 5.2, 4.6)), V((FDX - 2.0, 7.2, 3.7)), 40)
shot(233, s_keyin, 'keyin')
def s_click(t, d): key_in('skeptic', math.radians(90)); stand(GARY, V((FDX - 5.0, 4.6, 0)), H_N + 0.4, 'worried'); ui_pop('click', V((FDX - 1.0, 6.6, 6.4)), t, 0.0, 0.7); look(V((FDX - 4.0, -3.0, 5.6)), V((FDX - 2.0, 6.0, 4.6)), 48)
shot(234, s_click, 'click')
def s_tinysign(t, d): tex_swap(SIGN_M, 'p_timer.png'); stand(GARY, V((FDX - 0.4, 4.8, 0)), H_N, 'skeptic', lean=18); look(V((FDX + 2.6, 3.6, 6.4)), V((FDX, 7.2, 5.6)), 40)
shot(235, s_tinysign, 'tinysign')
def s_timer(t, d): tex_swap(SIGN_M, 'p_timer.png'); key_in('shock', math.radians(90)); MAX['root'].rotation_euler.z = H_S; ui_pop('nine', above(MAX, 1.7), t, W(236, 5) - 0.05); cam_on(MAX, 5.4, 44, dz=0.6, tdz=0.5)
shot(236, s_timer, 'timer')
def s_satdown(t, d):
    floorsit(GARY, FDX - 4.0, 4.6, H_S, 'cry', armL=-40, armR=-40); ui_pop('d_every', above(GARY, 1.3) + V((1.2, 0, 0)), t, W(237, 3) - 0.1); look(V((FDX - 2.0, -2.6, 4.6)), headw(GARY) + V((0.4, 0, 0.4)), 46)
shot(237, s_satdown, 'satdown')
def s_missit(t, d):
    closet_light(); u = clamp(t / d)
    if u < 0.5: walk(GARY, V((QX + 3.0, -1.0, 0)), V((QX - 4.0, 0.4, 0)), 3.0, t, 'sleep'); zzz(headw(GARY), t)
    else: floorsit(GARY, QX - 4.5, 0.4, H_S, 'sleep'); zzz(headw(GARY), t)
    look(V((QX + 3.0, -5.6, 5.0)), V((QX - 2.0, 0.0, 3.0)), 56)
shot(238, s_missit, 'missit')
def s_promise(t, d):
    floorsit(GARY, FDX - 4.0, 4.6, H_S + 0.4, 'worried'); stand(MAX, V((FDX - 1.8, 3.8, 0)), H_W + 0.6, 'angry', armL=-3, armR=-110); ui_pop('d_promise', above(MAX, 1.6), t, W(239, 5) - 0.1)
    look(V((FDX - 2.4, -3.6, 5.6)), V((FDX - 2.8, 4.2, 4.0)), 50)
shot(239, s_promise, 'promise')
def s_eightdays(t, d): stand(MAX, V((HX, HY, 0)), H_S, 'smug', armL=-95, armR=-95, sideL=-30, sideR=-30); stand(GARY, V((HX - 3.0, HY, 0)), H_S, 'smug'); hcam(HX - 1.5, t, d, 9.0)
shot(240, s_eightdays, 'eightdays')
def s_cleaned(t, d):
    p = V((HX - 10.0 + 6.0 * t, HY, 0)); stand(GARY, p, H_E, 'hearts', armL=-80 + 30 * math.sin(t * 12), armR=-80 - 30 * math.sin(t * 12)); held(MOP, GARY, 'L', local=(0.3, -0.6, -2.4), rot=(math.radians(-30 + 20 * math.sin(t * 12)), 0, 0))
    for k, o in enumerate(SPARK): o.location = V((HX - 14.0 + k * 1.0, HY - 0.6, 0.3 + 0.3 * abs(math.sin(t * 6 + k))))
    stand(MAX, V((HX - 2.0, HY + 2.0, 0)), H_S, 'skeptic'); hcam(p.x + 1.0, t, d, 9.0)
shot(241, s_cleaned, 'cleaned')
def s_packed(t, d):
    closet_light(); stand(GARY, V((QX - 1.0, 1.6, 0)), H_S + 0.3, 'happy', armL=-3, armR=-110); KEYS.location = handw(GARY, 'L') + V((0, 0, -0.4)); KEYS.scale = (1.6,) * 3
    stand(MAX, V((QX + 2.4, 1.2, 0)), H_S - 0.3, 'happy'); look(V((QX + 0.6, -5.0, 5.4)), V((QX + 0.6, 1.4, 3.8)), 56)
shot(242, s_packed, 'packed')
def s_taught(t, d):
    seg = t > W(243, 5) - 0.1; nib(V((GX, 4.0, 0)), H_S, 'sit' if not seg else 'lie', t, cheeks=0, jaw=12, wag=1.5)
    if seg: NIB['root'].rotation_euler = (0, math.radians(180 * clamp((t - W(243, 5)) / 0.6)), H_S)
    stand(MAX, V((GX - 2.0, -6.0, 0)), H_N + 0.2, 'grin', armL=-3, armR=-170); held(NUGBIG, MAX, 'R', local=(0, -0.3, -2.0), rot=(0, 0, 0)); look(V((GX + 6.0, -15.0, 6.0)), V((GX, 0.0, 4.0)), 56)
shot(243, s_taught, 'taught')
def s_highfive(t, d):
    u = clamp((t - 0.5) / 0.5); nib(V((GX, 4.0, 0)), H_S, 'up' if u < 0.3 else 'sit', t, cheeks=0, jaw=18, wag=2.0)
    if u <= 0: stand(MAX, V((GX - 1.0, -2.0, 0)), H_N, 'grin', armL=-3, armR=-170)
    else: p = V((GX - 1.0 - 14.0 * u, -2.0 - 6.0 * u, 3.0 * math.sin(math.pi * u))); pose(MAX, p, heading=H_N + u * 10, armL=-170, armR=-170, lean=-40); sf(MAX, 'shock')
    look(V((GX + 4.0, -16.0, 7.0)), V((GX - 6.0, -2.0, 4.0)), 60)
shot(244, s_highfive, 'highfive')
LN = {'day99', 'yawn', 'splash', 'jacks', 'tag', 'party', 'three', 'five', 'socozy', 'tackle', 'satonhim', 'seven'}
NIGHT.update(LN)
def s_day99(t, d):
    hall_night(); stand(GARY, V((HX - 1.6, HY, 0)), H_S, 'sleep' if t > 2.0 else 'worried'); stand(MAX, V((HX + 1.6, HY, 0)), H_W + 0.4, 'angry', armL=-95, armR=-95, sideL=-30, sideR=-30)
    ui_pop('day99', V((HX, HY, 8.6)), t, 0.05); tex_swap(CLOCK_M, 'p_clock9.png'); hcam(HX, t, d, 10.0, 5.6, 5.0, 52, 2.0)
shot(245, s_day99, 'day99')
def s_yawn(t, d): hall_night(); stand(GARY, V((HX - 1.6, HY, 0)), H_S, 'sleep', armL=-170, armR=-170, lean=-10); cam_on(GARY, 4.4, 40, dz=0.2)
shot(246, s_yawn, 'yawn')
def s_splash(t, d):
    hall_night(); u = clamp(t / 0.4); stand(GARY, V((HX - 1.6, HY, 0)), H_E - 0.3, 'shock' if u >= 1 and t < 1.0 else 'sleep'); stand(MAX, V((HX + 2.4, HY, 0)), H_W + 0.3, 'grin', armL=-3, armR=-170 + 120 * u)
    for k, o in enumerate(DROPS[:16]): o.location = (V((HX + 1.6, HY, 4.0)).lerp(headw(GARY), u)) + V((0.3 * math.cos(k), 0.3 * math.sin(k * 1.7), 0.3 * math.sin(k))); o.scale = (0.25, 0.25, 0.25)
    look(V((HX + 0.4, -5.0, 5.6)), V((HX + 0.4, HY, 4.6)), 46)
shot(247, s_splash, 'splash')
def jj(k, p, h, t, face):
    c = (math.sin(t * 9) + 1) / 2; pose(k, V(p) + V((0, 0, 0.5 * c)), heading=h, armL=-10 - 160 * c, armR=-10 - 160 * c, sideL=0, sideR=0, legL=0, legR=0); sf(k, face)
def s_jacks(t, d): hall_night(); jj(MAX, V((HX + 1.8, HY, 0)), H_S, t, 'grin'); jj(GARY, V((HX - 1.8, HY, 0)), H_S, t * 0.7, 'sleep'); hcam(HX, t, d, 9.0)
shot(248, s_jacks, 'jacks')
def s_tag(t, d):
    hall_night(); u = clamp(t / d); p = V((HX - 14.0 + 24.0 * u, HY, 0)); c = math.sin(t * 16)
    pose(MAX, p, heading=H_E, legL=45 * c, legR=-45 * c, armL=-160, armR=-160); sf(MAX, 'grin'); pose(GARY, p + V((-3.4, -1.0, 0)), heading=H_E, legL=-45 * c, legR=45 * c, armL=-90, armR=-90); sf(GARY, 'worried')
    dpose(NIB, p + V((-13.0, 0.5, 0)), H_E, 'run', t, jaw=25, speed=1.4); look(p + V((-6.0, -14.0 + 7.0, 7.0)), p + V((-4.0, 0, 4.0)), 62)
shot(249, s_tag, 'tag')
def s_party(t, d):
    hall_night(); lamp((HX, 0.0, 6.0), 1600, (1.0, 0.4 + 0.4 * math.sin(t * 6), 0.8)); dance(MAX, V((HX + 2.0, HY, 0)), H_S, t, 'grin'); dance(STEVE, V((HX - 0.4, HY + 0.4, 0)), H_S, t + 0.3, 'happy'); dance(GARY, V((HX - 3.0, HY, 0)), H_S, t * 0.5, 'sleep', 0.4)
    confetti(V((HX, HY, 0)), t, 6.0, 9.0); hcam(HX - 0.4, t, d, 10.0)
shot(250, s_party, 'party')
def s_three(t, d):
    hall_night(); seg = t > W(251, 6) - 0.1; ui_pop('am3', V((HX - 8.0, 6.4, 7.6)), t, 0.05, 0.8)
    if not seg: stand(GARY, V((HX - 1.6, HY, 0)), H_S, 'sleep', lean=10 * math.sin(t * 2)); cam_on(GARY, 4.6, 42, dz=0.2)
    else:
        stand(MAX, V((HX - 22.0, 6.0, 0)), H_N, 'evil', armL=-3, armR=-150); lamp((HX - 22.0, 2.0, 8.0), 2500 * (0.5 + 0.5 * math.sin(t * 20)), (1.0, 0.25, 0.2)); rain(t, V((HX - 20.0, 2.0, 0)), 12.0, 12.9)
        look(V((HX - 16.0, -4.0, 6.0)), V((HX - 22.0, 6.0, 4.4)), 50)
shot(251, s_three, 'three')
def zombie(k, p, h, t, face='sleep'):
    c = math.sin(t * 5); pose(k, p, heading=h, armL=-90, armR=-90, legL=20 * c, legR=-20 * c, lean=5); sf(k, face)
def s_five(t, d):
    hall_night(); ui_pop('am5', V((HX - 8.0, 6.4, 7.6)), t, 0.05, 0.8); u = clamp(t / d); p = V((HX - 2.0 - 8.0 * u, HY, 0)); zombie(GARY, p, H_W, t)
    look(V((HX - 14.0, -3.0, 5.0)), p + V((0, 0, 4.0)), 48)
shot(252, s_five, 'five')
def s_socozy(t, d): hall_night(); zombie(GARY, V((HX - 10.0, HY, 0)), H_W + 0.6, t); ui_pop('d_socozy', above(GARY, 1.5), t, 0.05); cam_on(GARY, 5.4, 44, dz=0.7, tdz=0.7)
shot(253, s_socozy, 'socozy')
def s_tackle(t, d):
    hall_night(); u = clamp(t / 0.4); p = V((HX - 4.0, HY, 2.0 * math.sin(math.pi * u))).lerp(V((HX - 10.0, HY, 1.0)), u)
    pose(MAX, p, heading=H_W, armL=-170, armR=-170, lean=70); sf(MAX, 'angry')
    if u < 1: zombie(GARY, V((HX - 11.0, HY, 0)), H_W, t)
    else: lie(GARY, V((HX - 11.0, HY, 0.4)), H_W, 'shock'); stars(above(GARY, 0.2), t)
    look(V((HX - 7.0, -4.6, 4.0)), V((HX - 8.0, HY, 2.4)), 50)
shot(254, s_tackle, 'tackle')
def s_satonhim(t, d):
    hall_night(); lie(GARY, V((HX - 11.0, HY, 0.4)), H_W, 'shock'); dpose(NIB, V((HX - 11.0, HY + 2.0, 0)), H_S + 0.4, 'sit', t, jaw=10, wag=1.6)
    look(V((HX - 4.0, -5.4, 7.0)), V((HX - 11.0, HY + 1.0, 4.0)), 58)
shot(255, s_satonhim, 'satonhim')
def s_seven(t, d):
    lamp((FDX, 1.0, 7.0), 1600, (1.0, 0.9, 0.7)); ui_pop('am7', V((HX - 8.0, 6.4, 7.6)), t, 0.05, 0.8); tex_swap(CLOCK_M, 'p_clock7.png')
    lie(GARY, V((HX - 11.0, HY, 0.4)), H_W, 'sleep'); dpose(NIB, V((HX - 11.0, HY + 2.0, 0)), H_S + 0.4, 'sit', t, jaw=0); stand(MAX, V((HX - 6.0, HY, 0)), H_W, 'shock')
    look(V((HX - 8.0, -3.0, 9.0)), V((HX - 8.0, 7.7, 10.0)), 50)
shot(256, s_seven, 'seven')
def s_unlocked(t, d): CHAIN.location = V((FDX, 7.1, 3.6 - 6.0 * clamp(t / 0.4))); ui_pop('click', V((FDX, 6.6, 6.8)), t, 0.0, 0.8); look(V((FDX, 0.0, 4.4)), V((FDX, 7.5, 4.4)), 46)
shot(257, s_unlocked, 'unlocked')
# ===================================================== CHAPTER 10: day 100
def lineup(t, faces=('grin', 'smug', 'happy')):
    jello_cov = 1; p0 = V((HX + 6.0, 1.0, 0))
    stand(MAX, p0, H_E - 0.4, faces[0]); stand(GARYB, p0 + V((-3.0, 1.0, 0)), H_E - 0.4, faces[1]); held(MOP, GARYB, 'L', local=(0, -0.5, -2.4), rot=(0, 0, 0))
    stand(STEVE2, p0 + V((2.6, 1.6, 0)), H_E - 0.4, faces[2]); dpose(NIB, p0 + V((-10.0, 4.0, 0)), H_E - 0.3, 'stand', t, jaw=8, wag=1.0)
    jello_on(MAX)
    return p0
def jello_on(k):
    for j, o in enumerate(JBOX[:7]): o.location = headw(k) + V((0.55 * math.cos(j * 0.9), -0.3 + 0.3 * math.sin(j * 1.7), 0.75 + 0.25 * math.sin(j * 1.3))); o.scale = (0.3, 0.3, 0.3); o.rotation_euler = (j, j * 0.7, 0)
def kids_in(t, x0=FDX, n=5, face='shock', walking=True):
    for j, k in enumerate(KIDS[:n]):
        p = V((x0 - 1.0 - j * 2.0 - (3.0 * t if walking else 0), 5.0 - (j % 2) * 2.2, 0)); c = math.sin(t * 13 + j) if walking else 0
        pose(k, p, heading=H_W + 0.3, legL=30 * c, legR=-30 * c, armL=-20, armR=-20); sf(k, face)
def s_day100(t, d): lamp((FDX, 0.0, 8.0), 900, (1.0, 0.95, 0.8)); ui_pop('day100', V((FDX - 4.0, 4.0, 8.6)), t, 0.05); look(V((FDX - 6.0, -4.0, 5.0)), V((FDX, 7.5, 4.4)), 50)
shot(258, s_day100, 'day100')
def s_kids(t, d): kids_in(t, FDX, 5, 'grin'); look(V((FDX - 12.0, -5.0, 6.0)), V((FDX - 3.0, 4.0, 4.0)), 54)
shot(259, s_kids, 'kids')
def s_therewe(t, d): lineup(t); kids_in(t * 0.0 + 0.3, FDX + 1.0, 5, 'shock', False); look(V((HX + 12.0, -5.0, 8.0)), V((HX + 2.0, 2.0, 4.0)), 60)
shot(260, s_therewe, 'therewe')
def s_jellokid(t, d): lineup(t); MAX_ = 0; cam_on(MAX, 4.4, 40, yaw=-20, dz=0.2)
shot(261, s_jellokid, 'jellokid')
def s_janitorst(t, d): lineup(t); cam_on(GARYB, 5.6, 44, yaw=-20, dz=-0.2, tdz=-0.6)
shot(262, s_janitorst, 'janitorst')
def s_sunglasses(t, d): lineup(t); cam_on(STEVE2, 4.4, 40, yaw=-20, dz=0.2)
shot(263, s_sunglasses, 'sunglasses')
def s_bushamster(t, d): lineup(t); look(dhead(NIB) + V((8.0, -9.0, 0.0)), dhead(NIB) + V((0, 0, -1.6)), 54)
shot(264, s_bushamster, 'bushamster')
def s_froze2(t, d): kids_in(0.3, FDX + 1.0, 5, 'shock', False); look(V((HX + 10.0, -2.0, 4.4)), V((FDX - 5.0, 4.0, 4.4)), 50)
shot(265, s_froze2, 'froze2')
def s_coffee(t, d):
    u = clamp((t - 0.3) / 0.5); stand(PRINC, V((FDX - 2.0, 3.6, 0)), H_W + 0.3, 'shock', armL=-3, armR=-90 + 60 * u)
    COFFEE.location = handw(PRINC, 'R') + V((0, 0, -0.3 - 3.0 * u * u)) if u < 1 else V((FDX - 3.0, 3.0, 0.1)); COFFEE.rotation_euler = (u * 2, 0, 0)
    for k, o in enumerate(COFSPL):
        if u >= 1: o.location = V((FDX - 3.0 + 0.6 * math.cos(k), 3.0 + 0.6 * math.sin(k), 0.05)); o.scale = (0.4, 0.4, 0.04)
    look(V((FDX - 6.0, -2.0, 5.0)), V((FDX - 2.4, 3.4, 3.4)), 46)
shot(266, s_coffee, 'coffee')
def leo_talk(lface, mface, t):
    p0 = V((HX + 6.0, 1.0, 0)); stand(MAX, p0, H_E - 0.4, mface); stand(LEO, p0 + V((3.4, -0.6, 0)), H_W + 0.4, lface, armL=-3, armR=-60)
    jello_on(MAX)
def s_leo2(t, d):
    leo_talk('shock', 'happy', t); seg = t > W(267, 8) - 0.1; ui_pop('d_dude', above(LEO, 1.8), t, W(267, 9) - 0.1) if seg else None
    look(V((HX + 7.6, -5.6, 5.8)), V((HX + 7.6, 0.8, 4.4)), 50)
shot(267, s_leo2, 'leo2')
def s_yes(t, d): leo_talk('shock', 'smug', t); ui_pop('d_yes', above(MAX, 1.5), t, 0.05); cam_on(MAX, 4.8, 42, yaw=-45, dz=0.4, tdz=0.4)
shot(268, s_yes, 'yes')
def s_win(t, d): leo_talk('skeptic', 'grin', t); ui_pop('d_win', above(LEO, 1.7), t, 0.05); cam_on(LEO, 5.8, 46, yaw=30, dz=0.8, tdz=0.8)
shot(269, s_win, 'win')
def s_outside2(t, d): stand(GARYB, V((SCX, 2.0, 0)), H_S, 'happy', armL=-130, armR=-130, lean=-10); cam_on(GARYB, 5.0 - 0.6 * clamp(t / d), 44, dz=0.6, tdz=0.4)
shot(270, s_outside2, 'outside2')
def s_phonekid(t, d):
    stand(GARYB, V((SCX - 2.0, 2.0, 0)), H_E, 'skeptic'); stand(KIDS[2], V((SCX + 2.0, 2.0, 0)), H_W, 'happy', armL=-3, armR=-100); held(PHONE, KIDS[2]); tex_swap(PHONE_M, 'p_hello.png')
    if t > W(271, 9) - 0.1: ui_pop('d_hello', PHONE.matrix_world.translation + V((0, -0.4, 1.4)), t, W(271, 9) - 0.1)
    look(V((SCX, -6.0, 4.6)), V((SCX, 2.0, 3.6)), 46)
shot(271, s_phonekid, 'phonekid')
def s_screamed(t, d):
    u = clamp(t / (d * 0.6)); p = V((SCX - 2.0, 2.0, 0)).lerp(V((SCX - 2.0, 12.0, 0)), u); c = math.sin(t * 16)
    pose(GARYB, p, heading=H_N, legL=45 * c, legR=-45 * c, armL=-170, armR=-170); sf(GARYB, 'shock'); look(V((SCX + 4.0, -8.0, 5.0)), p + V((0, 0, 4.0)), 50)
shot(272, s_screamed, 'screamed')
def s_mascot(t, d):
    dpose(NIB, V((FX + 2.0, 2.0, 0)), H_S, 'sit', t, jaw=12 * abs(math.sin(t * 6)), wag=1.4); ui_pop('mascot', V((FX + 2.0, 0.0, 12.0)), t, 0.1, 0.9)
    for j, k in enumerate(KIDS): sitat(k, FX - 10.0 + j * 4.0, -7.0, 2.0, H_N, 'happy', armL=-40, armR=-40)
    sitat(MAX, FX + 8.0, -7.0, 2.0, H_N, 'grin', armL=-40, armR=-40); look(V((FX - 4.0, -12.0, 8.0)), V((FX + 1.0, 0.0, 5.0)), 60)
shot(273, s_mascot, 'mascot')
def s_million(t, d):
    for k, o in enumerate(NUGS): o.location = V((FX - 6.0 + (k % 10) * 1.3, 4.6 + 0.5 * (k // 10), 3.6 + ((t * 3 + k * 0.17) % 1.0) * 0.0)); o.rotation_euler = (0, 0, k)
    ui_pop('n1m', V((FX, 6.0, 8.4)), t, 0.1); look(V((FX + 2.0, -6.0, 6.6)), V((FX, 6.0, 4.6)), 50)
shot(274, s_million, 'million')
def s_steveback(t, d): steve_at(V((CX + 10.0, 8.0, 0)), H_S - 0.3, 'happy', k=STEVE2); look(V((CX + 6.0, 1.0, 5.4)), headw(STEVE2) + V((0, 0, -1.0)), 44)
shot(275, s_steveback, 'steveback')
def s_home(t, d):
    stand(MOM, V((LX + 1.0, 0.0, 0)), H_E, 'cry', armL=-90, armR=-90); stand(MAX, V((LX + 3.0, 0.0, 0)), H_W, 'happy', armL=-90, armR=-90)
    if t > W(276, 9) - 0.1: stand(MOM, V((LX + 0.6, 0.0, 0)), H_E - 0.3, 'happy', armL=-3, armR=-60); stand(MAX, V((LX + 3.4, 0.0, 0)), H_W + 0.3, 'skeptic'); ui_pop('d_howday', above(MOM, 1.7), t, W(276, 9) - 0.1)
    look(V((LX + 2.0, -8.0, 5.4)), V((LX + 2.0, 0.0, 4.4)), 50)
shot(276, s_home, 'home')
def s_myday(t, d): stand(MAX, V((LX + 3.4, 0.0, 0)), H_S, 'skeptic', armL=-3, armR=-3); cam_on(MAX, 4.0, 40, dz=0.1)
shot(277, s_myday, 'myday')
def s_bedroom(t, d): stand(MAX, V((RX + 4.0, -4.0, 0)), H_N - 0.4, 'skeptic', armL=-3, armR=-90); look(V((RX + 7.0, -8.0, 6.0)), V((RX, 2.0, 3.0)), 56)
shot(278, s_bedroom, 'bedroom')
def plates_all():
    for k, o in enumerate(PLATES): o.location = V((RX - 6.0 + (k % 8) * 1.7, -6.0 + (k // 8) * 2.0 + 0.4 * (k % 2), 0.08))
def s_plates(t, d): plates_all(); look(V((RX + 2.0, -8.0, 7.0)), V((RX - 1.0, -3.0, 0.0)), 54)
shot(279, s_plates, 'plates')
def s_dogbed(t, d): plates_all(); dpose(FATDOG, V((RX - 8.3, 3.4, 2.3)), H_S + 0.3, 'lie', t, jaw=14, wag=1.6); stand(MAX, V((RX - 2.0, -3.0, 0)), H_W + 0.6, 'shock'); look(V((RX + 2.0, -8.0, 7.4)), V((RX - 5.0, 1.0, 3.4)), 58)
shot(280, s_dogbed, 'dogbed')
def s_cta(t, d):
    stand(MAX, V((HX, HY, 0)), H_S, 'grin', armL=-3, armR=-150); ui_pop('opt1', V((HX - 4.4, HY - 1.0, 8.8)), t, W(281, 3), 0.8); ui_pop('or', V((HX, HY - 1.0, 8.8)), t, W(281, 11), 0.8)
    ui_pop('opt2', V((HX + 4.4, HY - 1.0, 8.8)), t, W(281, 12), 0.8); hcam(HX, t, d, 11.0, 6.0, 5.4, 54)
shot(281, s_cta, 'cta')
