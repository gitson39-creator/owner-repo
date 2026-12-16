
# ---------------------------------------------------------------- SHOTS (cut on word onsets from work/cues.json; plan.txt)
def W(k, n): return at(n, k - 1)
V = Vector
H_N = math.pi; H_S = 0.0; H_E = math.pi / 2; H_W = -math.pi / 2
# extra props created here
RCHAIR = empty('RChair', (MX0 + 9, 13.5, 0), rot=(0, 0, math.radians(200)))
rbox('RCSeat', (3.2, 3.0, 2.2), (0, 0, 1.1), MGOLD, RCHAIR, 0.1); rbox('RCBack', (3.2, 0.6, 5.2), (0, 1.5, 2.6), MGOLD, RCHAIR, 0.1)
rbox('RCCush', (2.8, 2.6, 0.4), (0, -0.1, 2.4), mat('rccush', '#C0181E', 0.7), RCHAIR, 0.15)
COUCH_Y = -4.2; COUCH_Z = 0.8
LAPP = V((LX + 0.6, -3.15, 3.12))
def laptop_on_lap(p=LAPP, rz=0.0): LAPTOP.location = p; LAPTOP.rotation_euler = (0, 0, rz)
def couch(k, x, face, **kw): sit(k, (x, COUCH_Y, COUCH_Z), H_N, face, **kw)
def hold_phone(k, side='R', arm=-100, s_mul=0.9, screen_to_face=False):
    k['sh'][side].rotation_euler = (math.radians(arm), 0, 0)
    rx = math.radians(-arm - 90) if screen_to_face else math.radians(-arm + 90)
    in_hand(PHONE, k, side, local=(0, -0.65, -2.05), rot=(rx, 0, math.pi if screen_to_face else 0), s_mul=s_mul)
def flash_at(t, t0):
    if t0 <= t < t0 + 0.12: bpy.context.view_layer.update(); FLASH.location = PHONE.matrix_world @ V((0, 0.12, 0.6)); return True
    return False
def show_tv(png, glow=40.0): tex_swap(TV_M, png); TVGLOW.data.energy = glow

def lap_center():
    bpy.context.view_layer.update(); return LAPLID.matrix_world @ V((0, -0.07, 1.0))
def mix(a, b, k): return a + (b - a) * k
def scr_pt(u, v):
    """world point on the laptop screen for texture coords u,v (0..1, v down)"""
    bpy.context.view_layer.update(); return LAPLID.matrix_world @ V(((u - 0.5) * 2.95, -0.07, 1.0 + (0.5 - v) * 1.84))
def ots_laptop(png, t, d, u0, v0, u1, v1, D0, D1, fov=30, roll=-5.0):
    """screen insert: camera on the screen normal (Mia parked so her hair can't block), slow pan/push"""
    laptop_on_lap(); lap(png); bpy.context.view_layer.update()
    n = (LAPLID.matrix_world.to_3x3() @ V((0, -1, 0))).normalized()
    k = clamp(t / max(d, 1e-3)); c = scr_pt(mix(u0, u1, k), mix(v0, v1, k)); D = mix(D0, D1, k)
    look(c + n * D + V((0, 0, 0.25)), c, fov, roll)
# ---- 1-3 living room: Mia on the couch with the laptop
def s01(t, d):
    couch(MIA, LX + 0.6, 'evil', armL=-48, armR=-48); laptop_on_lap(); lap('lap_list.png')
    lk(V((LX + 7.6, 3.4, 6.6)), V((LX + 7.0, 2.6, 6.4)), V((LX + 0.8, COUCH_Y + 0.6, 4.3)), V((LX + 0.8, COUCH_Y + 0.6, 4.3)), 42, t, d)
shot(1, s01, 'sis_laptop')
def s02(t, d):
    couch(MIA, LX + 0.6, 'smug', armL=-62, armR=-62, look=-0.25); laptop_on_lap()
    cam_on(MIA, 8.4, 34, yaw=30, dz=0.7, tdz=-0.2, t=t, d=d, amt=0.06)
shot(2, s02, 'mia_name')
def s03(t, d):
    couch(MIA, LX + 0.6, 'angry', armL=-165, armR=-165, sideL=-28, sideR=-28); laptop_on_lap()
    blow = math.sin(t * 30) * 4
    stand(MAX, (LX + 4.4, -1.2, 0), hto((LX + 4.4, -1.2), (LX + 0.6, COUCH_Y)) - 0.5, 'grin', armL=-120 + blow, armR=-120 - blow, sideL=30, sideR=30, tilt=-12)
    look(V((LX + 5.0, 9.0, 7.2)), V((LX + 2.8, -2.4, 4.4)), 46)
shot(3, s03, 'max_annoying')
# ---- 4 bedroom: Max asleep, Mia takes a photo
BEDP = V((RX - 8.3, 4.2, 2.8))
def s04(t, d):
    lie(MAX, BEDP, H_S, 'sleep', armL=8, armR=8)
    stand(MIA, (RX - 4.3, 2.6, 0), H_W - 0.35, 'evil', tilt=18); hold_phone(MIA, 'R', -112)
    flash_at(t, W(4, 3))
    lk(V((RX - 9.4, -1.0, 11.0)), V((RX - 9.2, -0.5, 10.6)), V((RX - 7.0, 5.4, 3.4)), V((RX - 7.0, 5.4, 3.4)), 46, t, d)
shot(4, s04, 'max_sleep')
def s05(t, d):
    """phone in the foreground showing the listing, real Max asleep behind it"""
    lie(MAX, BEDP, H_S, 'sleep', armL=8, armR=8); phone_scr('w_phone.png')
    bpy.context.view_layer.update(); hd = headw(MAX)
    cp = hd + V((4.2, -7.5, 3.4)); dv = (hd - cp).normalized(); k = clamp(t / max(d, 1e-3))
    pp = cp + dv * (4.4 - 0.4 * k) + V((1.0, 0, -0.55))
    PHONE.matrix_world = Matrix.Translation(pp) @ (dv.to_track_quat('Y', 'Z').to_matrix().to_4x4() @ Euler((0, math.radians(-6), 0)).to_matrix().to_4x4())
    look(cp, cp + dv * 6.0 + V((0.15, 0, -0.35)), 38)
shot(5, s05, 'phone_post')
shot(6, None, 'ui_listing', True)
def s07(t, d):
    stand(MAX, (LX + 6.5, 2.0, 0), H_S - 0.25, 'skeptic', armL=-40, armR=-40, sideL=-25, sideR=-25, tilt=-4 + 5 * smooth(t / 0.5), roll=0.12)
    cam_on(MAX, 9.6, 34, yaw=-6, dz=0.2, tdz=-0.6, t=t, d=d, amt=0.06)
shot(7, s07, 'max_doubt')
def s08(t, d): ots_laptop('lap_bids.png', t, d, 0.66, 0.36, 0.68, 0.38, 5.4, 4.6)
shot(8, s08, 'lap_bids')
shot(9, None, 'ui_bids', True)
def s10(t, d):
    couch(MIA, LX + 0.6, 'shock', armL=-62, armR=-62); laptop_on_lap(); lap('lap_bids.png')
    couch(MOM, LX + 3.4, 'money', armL=-40, armR=-40, look=-0.55 * smooth(t / 0.35), tilt=14)
    lk(V((LX + 3.0, 5.8, 6.8)), V((LX + 2.9, 5.0, 6.7)), V((LX + 2.0, COUCH_Y, 4.6)), V((LX + 2.0, COUCH_Y, 4.6)), 40, t, d)
shot(10, s10, 'mom_screen')
def s11(t, d):
    couch(MOM, LX + 3.6, 'smug', armL=-40, armR=-150 + 8 * math.sin(t * 9), sideR=12, look=-0.2)
    cam_on(MOM, 7.5, 34, yaw=-30, dz=0.7, tdz=-0.4, t=t, d=d, amt=0.07)
shot(11, s11, 'mom_wait')
# ---- 12 Richie at his mansion pool, typing the bid
def s12(t, d):
    p = V(RCHAIR.location) + V((0, 0, 0.55)); sit(RICHIE, p, RCHAIR.rotation_euler.z, 'evil', armL=-70, armR=-95)
    hold_phone(RICHIE, 'R', -95, 1.0, screen_to_face=True)
    cam_on(RICHIE, 11.5, 36, yaw=12, dz=0.2, tdz=-1.1, t=t, d=d, amt=0.07)
shot(12, s12, 'richie_bid')
shot(13, None, 'ui_million', True)
# ---- 14-15 street: golden limo
HOUSE_DOOR = V((-3.0, 12.4, 0))
def s14(t, d):
    u = smooth(clamp(t / (d * 0.85))); LIMO.location = V((26 - 24 * u, 4.2, 0)); LIMO.rotation_euler = (0, 0, math.pi)
    stand(MAX, HOUSE_DOOR, H_S, 'neutral' if t < W(14, 4) else 'shock')
    look(V((10, -22, 7.5)), V((2, 10, 3.6)), 46)
shot(14, s14, 'limo_street')
def s15(t, d):
    LIMO.location = V((2, 4.2, 0)); LIMO.rotation_euler = (0, 0, math.pi)
    stand(MAX, HOUSE_DOOR, H_S + 0.2, 'stars', armL=-150, armR=-150, sideL=18, sideR=18)
    lk(V((8.0, -4.5, 6.6)), V((7.4, -3.6, 6.4)), V((-2.8, 12.4, 3.8)), V((-2.8, 12.4, 3.9)), 32, t, d)
shot(15, s15, 'max_limo')
# ---- 16-18 mansion
def s16(t, d):
    for f in MFOUNT: fountain_anim(f, CUR_T[0])
    lk(V((MX0, -70, 26)), V((MX0, -62, 24)), V((MX0, 20, 10)), V((MX0, 20, 10)), 46, t, d)
shot(16, s16, 'mansion_wide')
def s17(t, d):
    for f in MFOUNT: fountain_anim(f, CUR_T[0])
    lk(V((MX0 - 36, -16, 9)), V((MX0 - 20, -18, 9)), V((MX0 - 6, 4, 0.5)), V((MX0 + 8, 4, 0.5)), 44, t, d)
shot(17, s17, 'pools')
def s18(t, d):
    for f in MFOUNT: fountain_anim(f, CUR_T[0])
    lk(V((MX0 + 4, -2, 6.2)), V((MX0 + 3.4, -1.0, 6.4)), V((MX0, 12, 5.6)), V((MX0, 12, 5.8)), 42, t, d)
shot(18, s18, 'fountain')
# ---- 19-25 Max's floor
BEDTOP = V((BX_ - 2.2, BY_ - 6.0, BED_Z))
def s19(t, d):
    stand(MAX, BEDTOP, H_S - 0.3, 'stars', armL=-150, armR=-150, sideL=20, sideR=20)
    cam_on(MAX, 13, 40, yaw=-18, dz=1.2, tdz=-1.2, t=t, d=d, amt=0.05)
shot(19, s19, 'max_room')
def s20(t, d):
    stand(MAX, (FX0 - 2, 2, 0), H_S, 'stars', armL=-90, armR=-90, sideL=60, sideR=60)
    lk(V((FX0 - 4, -24, 22)), V((FX0 - 3.4, -23, 23)), V((FX0 + 2, 6, 4)), V((FX0 + 2, 6, 4)), 56, t, d)
shot(20, s20, 'floor_wide')
STEVEP = V((TBX + 6.4, TBY - 1.2, 0))
def s21(t, d):
    b = 28 * smooth(clamp((t - 0.2) / 0.35))
    stand(STEVE, STEVEP, H_S, 'smile', lean=b, armL=-10, armR=-70, sideR=10)
    cam_on(STEVE, 11.0, 38, yaw=-16, dz=0.4, tdz=-1.4, t=t, d=d, amt=0.06)
shot(21, s21, 'steve_bow')
PZP = V((TBX + 1.5, TBY + 0.6, 3.6))
def s22(t, d):
    PZB.location = PZP; PZB.rotation_euler = (0, 0, 0)
    n_cut = int(clamp(t / (d * 0.85)) * 6.99)
    for k, (o, (x, y)) in enumerate(PZSQ):
        gx = 0.12 * (1 if x > 0 else -1) * (1 if n_cut >= 2 else 0) + 0.1 * (1 if abs(x) > 1 else 0) * (1 if n_cut >= 4 else 0)
        gy = 0.12 * (1 if y > 0 else -1) * (1 if n_cut >= 3 else 0) + 0.1 * (1 if abs(y) > 1 else 0) * (1 if n_cut >= 5 else 0)
        o.location = (x + gx, y + gy, 0.4)
    ph = (t * 3.2) % 1.0; ky = -2.6 + 5.2 * ph
    KNIFE.location = PZP + V((-0.55 + 1.1 * (int(t * 3.2) % 3 - 1), ky, 0.85 - 0.25 * math.sin(ph * math.pi))); KNIFE.rotation_euler = (0, 0, 0)
    stand(STEVE, STEVEP, H_S, 'smile', lean=12, armR=-60, armL=-20)
    lk(PZP + V((0.4, -4.4, 5.4)), PZP + V((0.3, -3.6, 4.6)), PZP, PZP, 40, t, d)
shot(22, s22, 'steve_pizza')
MAXSEAT = V((TBX + 6.8, TBY + 1.4, 1.2))
def s23(t, d):
    tb = W(23, 3); sit(MAX, MAXSEAT, H_W, 'neutral' if t < tb else 'burp', armL=-70, armR=-70, tilt=(-14 if t >= tb else 0))
    clap = abs(math.sin(max(0.0, t - tb - 0.1) * 14)) if t > tb + 0.1 else 1.0
    stand(STEVE, V((TBX + 7.2, TBY - 3.4, 0)), H_S - 0.5, 'happy', armL=-85, armR=-85, sideL=-20 * clap, sideR=-20 * clap)
    PZB.location = PZP
    look(V((TBX - 3.5, TBY - 11, 7.4)), V((TBX + 6.6, TBY - 0.8, 4.4)), 40)
shot(23, s23, 'burp')
def s24(t, d):
    p = slide_pos(0.0) + V((0.8, 0.5, -0.4)); sit(MAX, p, hto(slide_pos(0), slide_pos(0.08)), 'stars', armL=-160, armR=-160, sideL=15, sideR=15)
    c = slide_pos(0.0) + V((0.8, 0.5, 2.6)); e = slide_pos(0.2) + V((0, 0, 3.8))
    lk(e, e + (c - e) * 0.12, c, c, 46, t, d)
shot(24, s24, 'slide_top')
def s25(t, d):
    u = clamp(0.35 + 0.65 * t / max(d * 0.75, 0.01), 0, 1.0)
    p = slide_pos(u); q = slide_pos(min(1.0, u + 0.03)); h = hto(p, q) if u < 1 else H_W
    sit(MAX, p + V((0, 0, -0.9)), h, 'stars' if u < 1 else 'grin', armL=-160, armR=-160, sideL=15, sideR=15)
    if u >= 1.0: SPLASH.location = slide_pos(1.0) + V((0, 0, 0.2)); SPLASH.scale = (1.4, 1.4, 0.6)
    look(p + V((-10, -9, 5.5)), p + V((0, 0, 2.0)), 44)
shot(25, s25, 'slide_down')
# ---- 26-27 school
def s26(t, d):
    tb = W(26, 2)
    if t >= tb: tex_swap(SCHOOL_SM, 's_school_r.png')
    lk(V((SCX + 2, -24, 5)), V((SCX + 2, -21, 5.4)), V((SCX, 25, 12)), V((SCX, 25, 12.2)), 36, t, d)
shot(26, s26, 'school_sign')
def s27(t, d):
    tex_swap(BOARD_M, 's_hw.png')
    for k, kd in enumerate(KIDS[:8]):
        x, y = DESKS[k + 4]; sit(kd, (x, y - 2.2, 0.15), H_N, 'stars' if t > W(27, 2) else 'shock', armL=-160 if t > W(27, 2) else -60, armR=-160 if t > W(27, 2) else -60)
    look(V((CX + 2, -14.5, 10.8)), V((CX, 11, 6.2)), 44)
shot(27, s27, 'homework')
# ---- 28-31 Mia notices the tiny line
def s28(t, d):
    couch(MIA, LX + 0.6, 'skeptic', armL=-62, armR=-95, look=0.1); laptop_on_lap(); lap('lap_line.png')
    cam_on(MIA, 7.4, 34, yaw=38, dz=0.9, tdz=-0.4, t=t, d=d, amt=0.06)
shot(28, s28, 'mia_notice')
def s29(t, d): ots_laptop('lap_line.png', t, d, 0.62, 0.80, 0.72, 0.88, 5.0, 3.6, roll=4.0)
shot(29, s29, 'lap_tiny')
def s30(t, d):
    u = smooth(clamp(t / 0.35))
    stand(MAX, (LX + 6.5, 2.0, 0), H_S - 0.25, 'smug', armL=-30 * u, armR=-30 * u, sideL=50 * u, sideR=50 * u, tilt=-6, roll=0.15 * u)
    cam_on(MAX, 8.4, 36, yaw=-6, dz=0.3, tdz=-0.6, t=t, d=d, amt=0.05)
shot(30, s30, 'max_shrug')
def s31(t, d):
    couch(MIA, LX + 0.6, 'skeptic', armL=-62, armR=-62, look=0.35, tilt=-6); laptop_on_lap(); lap('lap_line.png')
    cam_on(MIA, 7.6, 34, yaw=30, dz=0.3, tdz=-0.3, t=t, d=d, amt=0.06)
shot(31, s31, 'mia_skeptic')
# ---- 32-33 TV
def s32(t, d):
    stand(RICHIE, (STX - 2.6, -1.5, 0), H_S + 0.2, 'grin', armL=-150, armR=-30, sideR=-60, sideL=10)
    stand(MAX, (STX + 1.6, -1.5, 0), H_S - 0.1, 'stars', armL=-150, armR=-150, sideL=15, sideR=15)
    stand(HOST, (STX + 5.0, 6.5, 0), H_S - 0.4, 'smile', armL=-80, armR=-20)
    lk(V((STX + 1, -24, 7)), V((STX + 1, -21, 6.8)), V((STX, 2, 6.4)), V((STX, 2, 6.4)), 44, t, d)
shot(32, s32, 'studio')
def s33(t, d):
    show_tv('tv_lucky.png'); couch(MOM, LX + 3.6, 'shock', armL=-40, armR=-40); couch(MIA, LX + 0.6, 'angry', armL=-40, armR=-40)
    lk(V((LX - 1.8, -9.5, 8.2)), V((LX - 1.4, -8.0, 8.0)), V((LX + 2, 9.3, 5.6)), V((LX + 2, 9.3, 5.6)), 40, t, d)
shot(33, s33, 'tv_lucky')
shot(34, None, 'ui_kids', True)
shot(35, None, 'ui_family', True)
def s36(t, d):
    stand(MIA, (LX + 6.0, 3.0, 0), H_S - 0.2, 'smile' if t < W(36, 3) else 'grin', armL=-20, armR=-135, sideR=10, roll=0.18, tilt=-6)
    hold_phone(MIA, 'R', -135, 0.9, screen_to_face=True); flash_at(t, W(36, 4))
    cam_on(MIA, 8.6, 36, yaw=-14, dz=0.5, tdz=-0.4, t=t, d=d, amt=0.05)
shot(36, s36, 'mia_selfie')
shot(37, None, 'ui_miazero', True)
def s38(t, d):
    stand(MIA, (LX + 6.0, 3.0, 0), H_S - 0.2, 'cry', armL=-8, armR=-8, tilt=14)
    cam_on(MIA, 6.6, 34, yaw=-8, dz=1.0, tdz=-0.3, t=t, d=d, amt=0.08)
shot(38, s38, 'mia_cry')
# ---- 39-40 town
def s39(t, d):
    if t >= W(39, 2): tex_swap(MATS['sign_town'], 's_town_r.png')
    lk(V((-23, -11.5, 5.4)), V((-22.6, -10.3, 5.4)), V((-20, 11.6, 4.6)), V((-20, 11.6, 4.6)), 32, t, d)
shot(39, s39, 'town_sign')
TF_X = [-48, -32, -16, 0, 16, 32, 48, 64]
def s40(t, d):
    for k, f in enumerate(TOWNF):
        f[0].location = V((TF_X[k], 13.2, 0)); fountain_anim(f, CUR_T[0] + k * 0.13)
    for k, kd in enumerate(KIDS[:6]):
        stand(kd, (TF_X[k + 1] + 3.4, 10.4, 0.36), H_S - 0.3, 'stars', armL=-150, armR=-150, sideL=15, sideR=15)
    lk(V((-30, -1, 9.5)), V((-24, -1, 9.5)), V((-10, 13, 2.5)), V((-4, 13, 2.5)), 46, t, d)
shot(40, s40, 'town_fount')
# ---- 41-44 mansion: island wish, envelope
TALK_R = V((MX0 + 16.5, 20.0, 0)); TALK_M = V((MX0 + 12.0, 17.6, 0))
def s41(t, d):
    stand(MAX, TALK_M, hto(TALK_M, TALK_R) - 0.7, 'grin', armL=-10, armR=-150 + 10 * math.sin(t * 8), sideR=10)
    stand(RICHIE, TALK_R, hto(TALK_R, TALK_M) + 0.4, 'smile')
    look(V((MX0 + 20.3, 7.0, 6.4)), V((MX0 + 14.2, 18.8, 4.6)), 40)
shot(41, s41, 'max_island')
def s42(t, d):
    stand(RICHIE, TALK_R, hto(TALK_R, TALK_M) + 0.4, 'smug', tilt=-6)
    cam_on(RICHIE, 7.6, 34, yaw=10, dz=0.3, tdz=-0.4, t=t, d=d, amt=0.08)
shot(42, s42, 'richie_smile')
def s43(t, d):
    u = smooth(clamp(t / 0.45))
    stand(RICHIE, TALK_R, hto(TALK_R, TALK_M), 'smile', armR=-20 - 70 * u)
    stand(MAX, TALK_M, hto(TALK_M, TALK_R), 'stars', armL=-20 - 60 * smooth(clamp((t - 0.4) / 0.4)))
    in_hand(ENVEL, RICHIE, 'R', local=(0, -0.2, -2.3), rot=(0, 0, 0), s_mul=1.0)
    mid = (TALK_R + TALK_M) / 2; side = rvec(hto(TALK_M, TALK_R))
    look(mid + side * 10.5 + V((0, 0, 5.6)), mid + V((0, 0, 4.2)), 40)
shot(43, s43, 'envelope')
def s44(t, d):
    stand(RICHIE, TALK_R, hto(TALK_R, TALK_M), 'evil', lean=8 * smooth(t / 0.5), tilt=10)
    cam_on(RICHIE, 7.0, 34, yaw=-4, dz=-0.2, tdz=-0.2, t=t, d=d, amt=0.08)
shot(44, s44, 'richie_work')
def s45(t, d):
    couch(MIA, LX + 0.6, 'shock', armL=-62, armR=-62, tilt=16); laptop_on_lap(); lap('lap_line.png')
    MIA['root'].rotation_euler = (math.radians(10 * smooth(t / 0.4)), 0, H_N)
    cam_on(MIA, 7.0, 34, yaw=36, dz=0.6, tdz=-0.4, t=t, d=d, amt=0.07)
shot(45, s45, 'mia_reads')
def s46(t, d): ots_laptop('lap_line.png', t, d, 0.56, 0.905, 0.82, 0.905, 1.35, 1.2, roll=-3.0)
shot(46, s46, 'lap_line')
shot(47, None, 'ui_fine', True)
# ---- 48-49 net + pools
def s48(t, d):
    u = smooth(clamp(t / 0.4))
    stand(RICHIE, TALK_R, hto(TALK_R, TALK_M), 'evil', armR=-20 - 60 * u)
    stand(MAX, TALK_M, hto(TALK_M, TALK_R), 'shock', armR=-75, armL=-30)
    in_hand(NETP, MAX, 'R', local=(0, -0.2, -2.0), rot=(math.radians(-15), 0, 0), s_mul=1.0)
    cam_on(MAX, 10.5, 40, yaw=40, dz=0.6, tdz=-0.6, t=t, d=d, amt=0.05)
shot(48, s48, 'net')
POOL2 = V((MX0, -4, 0))
def s49(t, d):
    sw = math.sin(t * 5)
    p = POOL2 + V((-3, -6.0, 0.6)); stand(MAX, p, H_N + 0.2 * sw, 'cry', armR=-110, armL=-100)
    in_hand(NETP, MAX, 'R', local=(0, -0.2, -2.0), rot=(math.radians(-70 - 10 * sw), 0, 0), s_mul=1.0)
    rr_ = random.Random(4)
    for o in LEAVES: o.location = POOL2 + V((rr_.uniform(-7, 7), rr_.uniform(-4, 4), 0.66)); o.rotation_euler = (0, 0, rr_.uniform(0, 3))
    for f in MFOUNT: fountain_anim(f, CUR_T[0])
    lk(V((MX0 + 8, -26, 22)), V((MX0 + 7, -24, 20)), V((MX0, -2, 1)), V((MX0, -2, 1)), 46, t, d)
shot(49, s49, 'pools_clean')
# ---- 50-55 mom at the gate with the laundry trucks
MOMG = V((MX0 + 3.5, GATE_Y - 3.6, 0)); MIAG = V((MX0 - 1.5, GATE_Y - 3.2, 0)); MAXG = V((MX0 + 1.0, GATE_Y + 3.6, 0))
def trucks_line():
    for k, e in enumerate(TRUCKS): e.location = V((MX0 + 16 + k * 13.5, -48 + (2.5 if k % 2 else -2.5) * 0, 0)); e.rotation_euler = (0, 0, math.pi)
def s50(t, d):
    trucks_line(); stand(MOM, MOMG, H_N + 0.25, 'smug', armL=-75, armR=-75, sideL=-40, sideR=-40)
    look(V((MX0 + 2, GATE_Y + 9, 6.4)), V((MX0 + 3.5, GATE_Y - 3.6, 4.6)), 40)
shot(50, s50, 'mom_arrive')
def s51(t, d):
    trucks_line(); stand(MOM, MOMG, H_N + 0.25, 'smug')
    lk(V((MX0 + 4, GATE_Y - 26, 18)), V((MX0 + 10, GATE_Y - 26, 18)), V((MX0 + 60, -48, 2)), V((MX0 + 80, -48, 2)), 48, t, d)
shot(51, s51, 'trucks')
def s52(t, d):
    trucks_line(); e = TRUCKS[0]; c = e.location + V((1.2, 0, 4.6))
    lk(c + V((-3, -9.5, 5.0)), c + V((-2.6, -8.2, 4.4)), c, c, 40, t, d)
shot(52, s52, 'laundry')
def s53(t, d):
    trucks_line(); stand(MOM, MOMG, H_N + 0.25, 'happy', armR=-150 + 8 * math.sin(t * 10), sideR=10)
    cam_on(MOM, 8.6, 36, yaw=0, dz=0.6, tdz=-0.4, t=t, d=d, amt=0.06)
shot(53, s53, 'mom_news')
def s54(t, d):
    trucks_line(); stand(MOM, MOMG, H_N + 0.25, 'smile'); stand(MIA, MIAG, H_N - 0.2, 'smug', armL=-10)
    hold_phone(MIA, 'R', -100, 1.0); phone_scr('w_phone_sold1.png')
    cam_on(MIA, 9.0, 36, yaw=-10, dz=0.4, tdz=-0.8, t=t, d=d, amt=0.06)
shot(54, s54, 'mia_back')
def s55(t, d):
    trucks_line(); stand(MIA, MIAG, H_N - 0.2, 'smug', armR=-95)
    c = handw(MIA, 'R') + V((0, 0.5, 0.3)); DOLLAR.location = c; DOLLAR.rotation_euler = (0, 0, math.pi + 0.15); DOLLAR.scale = (1.2, 1.2, 1.2)
    lk(c + V((0.8, 8.0, 1.6)), c + V((0.7, 7.0, 1.5)), c + V((0, 0, 0.9)), c + V((0, 0, 0.9)), 40, t, d)
shot(55, s55, 'dollar')
def s56(t, d):
    p = POOL2 + V((-3, -6.0, 0.6)); stand(MAX, p, H_S + 0.15, 'worried', armR=-40, armL=-10)
    in_hand(NETP, MAX, 'R', local=(0, -0.2, -2.0), rot=(math.radians(-10), 0, 0))
    for f in MFOUNT: fountain_anim(f, CUR_T[0])
    cam_on(MAX, 12.0, 38, yaw=8, dz=0.4, tdz=-0.6, t=t, d=d, amt=0.07)
shot(56, s56, 'cta')
