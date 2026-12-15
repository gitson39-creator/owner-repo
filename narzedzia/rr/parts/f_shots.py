
# ---------------------------------------------------------------- SHOTS (96, cut on word onsets from work/cues.json)
def W(k, n): return at(n, k - 1)
V = Vector
H_N = math.pi; H_S = 0.0; H_E = math.pi / 2; H_W = -math.pi / 2
REM_ROAD = V((1.6, -3.4, 0.26))
NIGHT.update({'noah_night', 'clock'}); SPACE.add('earth'); SNOW.update({'lily_snow', 'xmas_town', 'santa_pj', 'santa_full'}); FUT.update({'y3000', 'flycars', 'wifi'})
def rem_flat(p, rz=0.3): REM.location = V(p); REM.rotation_euler = (math.radians(-90), 0, rz)
def hold_remote(k, side='R', arm=-80):
    k['sh'][side].rotation_euler = (math.radians(arm), 0, 0); in_hand(REM, k, side, local=(0, -1.15, -1.75), rot=(math.radians(-arm), 0, 0), s_mul=0.85)
# 1 MS Max on the crosswalk, remote on the road; O-face on "found"
def s01(t, d):
    stand(MAX, (0, -1.0, 0.07), H_S, 'neutral' if t < W(1, 4) else 'shock'); rem_flat(REM_ROAD)
    if t >= W(1, 4): MAX['neck'].rotation_euler = (math.radians(14), 0, 0.2)
    lk(V((-1.5, -17, 5.2)), V((-1.3, -15.6, 5.0)), V((0, 0, 3.6)), V((0, 0, 3.6)), 42, t, d)
shot(1, s01, 'street_open')
def s02(t, d):
    rem_flat(REM_ROAD); lk(REM_ROAD + V((0, -1.6, 3.6)), REM_ROAD + V((0, -1.3, 3.0)), REM_ROAD, REM_ROAD, 36, t, d)
shot(2, s02, 'remote_road')
def s03(t, d):
    stand(MAX, (0, -1.0, 0.07), 0.25, 'shock', lean=18, tilt=20); rem_flat(REM_ROAD)
    look(V((3.5, -9.5, 3.4)), V((0.6, -1.6, 3.6)), 42)
shot(3, s03, 'max_bend')
def s04(t, d):
    stand(MAX, (0, -1.0, 0.07), H_S, 'shock'); hold_remote(MAX, 'R', -85 + 6 * smooth(t / 0.3))
    p = V(REM.matrix_world.translation); look(p + V((-0.6, -4.6, 0.6)), p + V((0, 0, 0.1)), 34)
shot(4, s04, 'remote_hand')
def s05(t, d):
    rem_flat(REM_ROAD, 0.0); bpy.context.view_layer.update()
    b = V(BTN.matrix_world.translation); lk(b + V((0.0, -0.9, 2.6)), b + V((0.0, -0.7, 2.0)), b, b, 34, t, d)
shot(5, s05, 'button')
def s06(t, d):
    stand(MAX, (0, -1.0, 0.07), 0.3, 'skeptic', tilt=-4 + 6 * smooth(t / 0.5)); hold_remote(MAX, 'R', -60)
    look(V((5, -15, 5.0)), V((0, 0, 3.8)), 42)
shot(6, s06, 'max_skeptic')
# 7 Mom yelling in the kitchen hall door
def s07(t, d):
    stand(MOM, (KX - 7.5, 8.2, 0), H_S, 'angry', armR=-95 if t > W(7, 5) else -3, sideL=-30, armL=-20)
    look(V((KX - 5.5, -6.5, 5.2)), V((KX - 7.5, 8.2, 4.4)), 42)
shot(7, s07, 'mom_yell')
def s08(t, d):
    stand(MAX, (RX + 1, -2, 0), H_S + 0.3, 'worried')
    look(V((RX + 7, -13, 9)), V((RX - 1, 2, 1.8)), 46)
shot(8, s08, 'room_messy')
def thumb_press(t, t0, base):
    """thumb comes down onto the button around t0"""
    bpy.context.view_layer.update(); b = BTN.matrix_world.translation
    u = clamp((t - (t0 - 0.25)) / 0.25); dz = 1.6 - 1.45 * smooth(u)
    if t > t0 + 0.12: dz = 0.15 + 0.25 * smooth((t - t0 - 0.12) / 0.2)
    THUMB.location = b + V((0.35, 0.15, dz)); THUMB.rotation_euler = (0, math.radians(-25), 0)
def s09(t, d):
    p = V((RX + 1, -6, 3.2)); rem_flat(p, 0.0); thumb_press(t, W(9, 1) + 0.1, p)
    look(p + V((1.2, -2.4, 2.6)), p + V((0, 0, 0.1)), 36)
    for o in MESS: seth(o, False)
shot(9, s09, 'thumb1')
def s10(t, d):
    for o in MESS: seth(o, True)
    stand(MAX, (RX + 1, -2, 0), H_S + 0.3, 'neutral' if t < W(10, 1) else 'shock')
    look(V((RX + 7, -13, 9)), V((RX - 1, 2, 1.8)), 46)
shot(10, s10, 'room_clean')
def s11(t, d):
    for o in MESS: seth(o, True)
    stand(MAX, (RX + 1, -2, 0), H_S + 0.3, 'stars', armL=-150, armR=-150, sideL=20, sideR=20)
    cam_on(MAX, 10, 42, yaw=10, dz=-0.4, tdz=-0.8)
shot(11, s11, 'max_stars1')
# ice cream truck + queue
QUEUE = [V((23.4 + 2.8 * k, -9.0, 0.37)) for k in range(9)]
def queue(face='neutral', skip=False):
    for k, kd in enumerate(KIDS):
        p = QUEUE[k + (0 if not skip else 1)]; stand(kd, p, H_W if k else H_N, face)
    stand(ICEMAN, (23.4, -2.0, 1.0), H_S, 'smile')
def s12(t, d):
    queue('neutral'); stand(MAX, (52, -9.0, 0.37), H_W, 'neutral')
    look(V((6, -32, 8)), V((26, -5, 4)), 44)
shot(12, s12, 'icetruck')
def s13(t, d):
    queue('neutral', skip=True); stand(MAX, QUEUE[0], H_N, 'grin', armR=-60 if t > 0.2 else -3)
    look(V((16, -16, 6.2)), V((24, -7, 4.6)), 42)
shot(13, s13, 'max_cut')
def s14(t, d):
    queue('angry', skip=True); stand(MAX, QUEUE[0], H_N, 'grin')
    for k, kd in enumerate(KIDS[:4]): kd['sh']['R'].rotation_euler = (math.radians(-100), 0, 0)
    look(V((44, -22, 6.5)), V((32, -9, 4)), 42)
shot(14, s14, 'kids_angry')
def s15(t, d):
    stand(MAX, (30, -14, 0.37), H_S, 'stars', armR=-110); in_hand(CONE, MAX, 'R', local=(0, -0.1, -2.1), rot=(math.radians(110), 0, 0))
    cam_on(MAX, 7, 42, yaw=-12, dz=-0.3, tdz=-0.3, t=t, d=d, amt=0.08)
shot(15, s15, 'max_icecream')
# classroom
def class_kids(face='neutral'):
    for k, kd in enumerate(KIDS[:6]):
        x, y = DESKS[k + 4]; sit(kd, (x, y - 2.2, 0.0), H_S if False else H_N, face, armL=-80, armR=-80)
def s16(t, d):
    class_kids(); stand(TEA, (CX + 3, 8.6, 0), H_S, 'neutral' if t < W(16, 2) else 'shock')
    x, y = DESKS[1]; sit(MAX, (x, y - 2.2, 0), H_N, 'smug')
    if t >= W(16, 2):
        u = back(clamp((t - W(16, 2)) / 0.18)); STAMP_B.location = (CX + 1, 11.1, 7.2); STAMP_B.scale = (u, 1, u); STAMP_B.rotation_euler = (0, math.radians(-10), 0)
    look(V((CX + 4, -16, 9)), V((CX, 6, 5)), 46)
shot(16, s16, 'classroom')
def s17(t, d):
    base = V((IX, 0, 3.02))
    for k, o in enumerate(TESTS[:6]): o.location = base + V((0.1 * math.sin(k * 3), 0.1 * math.cos(k * 2), 0.01 * k)); o.rotation_euler = (math.radians(-90), 0, 0.2 * math.sin(k))
    n = int((t / max(d, 0.1)) * 9) + 1
    for k, o in enumerate(TESTS_SK[:n]):
        z = 0.07 + 0.01 * k; o.location = base + V((0.6 * math.sin(k * 2.3), 0.5 * math.cos(k * 1.7), z)); o.rotation_euler = (math.radians(-90), 0, 0.5 * math.sin(k * 1.3))
    look(base + V((0, -3.6, 6.4)), base + V((0, 0.2, 0)), 40)
shot(17, s17, 'tests')
def s18(t, d):
    PLATE.location = (KX, 0, 3.6); p = V((KX, 0, 4.0)); lk(p + V((0, -6.4, 4.6)), p + V((0, -5.6, 4.0)), p, p, 40, t, d)
shot(18, s18, 'broccoli_plate')
shot(19, None, 'ui_broccoli', ui=True)
# Noah gaming
def s20(t, d):
    sit(NOAH, (LX + 2, -4.4, 0), H_N, 'angry', armL=-70, armR=-70); in_hand(CONTROLLER, NOAH, 'R', local=(-0.75, -0.3, -1.9), rot=(math.radians(70), 0, 0))
    NOAH['neck'].rotation_euler = (math.radians(-4 + 5 * math.sin(t * 9)), 0, 0)
    look(V((LX - 6, 4, 6.5)), V((LX + 2, -4.4, 4.4)), 42)
shot(20, s20, 'noah_angry')
def tv_shot(t, d, png, who=NOAH):
    tex_swap(TV_M, png); sit(who, (LX + 2, -4.4, 0), H_N, 'neutral', armL=-70, armR=-70)
    look(V((LX + 2, -10, 6.2)), V((LX + 2, 9.4, 5.0)), 40)
def s21(t, d): tv_shot(t, d, 'tv_level.png')
shot(21, s21, 'tv_level')
def s22(t, d): tv_shot(t, d, 'tv_win.png')
shot(22, s22, 'tv_win')
def s23(t, d):
    sit(NOAH, (LX + 2, -4.4, 0), H_N, 'stars', armL=-150, armR=-150, sideL=15, sideR=15); cam_on(NOAH, 7, 42, dz=-0.2, tdz=-0.5)
shot(23, s23, 'noah_stars')
def s24(t, d):
    stand(MAX, (-10, -9.0, 0.37), H_E + 0.3, 'hearts', tilt=-6 * smooth(t / 0.4)); cam_on(MAX, 7, 42, yaw=-15, dz=-0.2, tdz=-0.3, t=t, d=d, amt=0.08)
shot(24, s24, 'max_hearts')
def snowfall(t, c, spread=14):
    for k, o in enumerate(SNOWF):
        rr = random.Random(k); x = c.x + rr.uniform(-spread, spread); y = c.y + rr.uniform(-spread * 0.6, spread * 0.6); z0 = rr.uniform(0, 14)
        o.location = (x + 0.3 * math.sin(t * 2 + k), y, (z0 - 2.2 * t) % 14)
def s25(t, d):
    SNOW.add('lily_snow'); stand(LILYW, (NX - 8, 1.0, 0), H_S + 0.2, 'cry' if t > 0.4 else 'worried', armL=-10, armR=-10, sideL=-14, sideR=-14)
    snowfall(t, V((NX - 8, -4, 0)), 9); look(V((NX - 5, -13, 5.6)), V((NX - 8, 1, 4.0)), 42)
shot(25, s25, 'lily_snow')
def s26(t, d):
    stand(LILY, (BX - 3, 4, 0), H_S + 0.2, 'happy', armL=-160, armR=-160, sideL=20, sideR=20)
    LILY['root'].location.z += 0.6 * abs(math.sin(t * 5))
    look(V((BX + 6, -18, 7.0)), V((BX - 1, 6, 4.5)), 44)
shot(26, s26, 'beach')
def s27(t, d):
    stand(LILY, (-6, -9.0, 0.37), H_S + 0.2, 'worried', tilt=16); hold_remote(LILY, 'R', -75)
    REM.rotation_euler.z += math.pi * smooth(clamp(t / 0.5))
    cam_on(LILY, 10, 42, yaw=20, dz=-0.3, tdz=-0.9)
shot(27, s27, 'lily_remote')
def s28(t, d):
    p = V((IX + 2, 0, 3.2)); REM.location = p; REM.rotation_euler = (math.radians(90), 0, 0)
    bpy.context.view_layer.update(); hg = REM.matrix_world @ V((0, 0.19, 0.55))
    lk(hg + V((0, 0, 2.6)), hg + V((0, 0, 1.8)), hg, hg, 34, t, d, roll=180)
shot(28, s28, 'hourglass')
def s29(t, d):
    stand(MAX, (-1, -9.0, 0.37), H_W + 0.4, 'smile', armR=-20); cam_on(MAX, 7.5, 42, yaw=12, dz=-0.2, tdz=-0.3)
shot(29, s29, 'max_smile')
def couch2(fm='neutral', fl='neutral'):
    sit(MAX, (LX + 0.2, -4.4, 0), H_N, fm, armL=-40, armR=-40); sit(LILY, (LX + 3.8, -4.4, 0), H_N, fl, armL=-30, armR=-30)
def s30(t, d):
    couch2(); tex_swap(TV_M, 'tv_movie.png'); look(V((LX + 9, -15, 8.5)), V((LX + 2, 3, 3.5)), 44)
shot(30, s30, 'couch')
def s31(t, d):
    couch2(); tex_swap(TV_M, 'tv_ad.png'); look(V((LX + 2, -9, 6.2)), V((LX + 2, 9.4, 5.3)), 40)
shot(31, s31, 'tv_ad')
def s32(t, d):
    couch2(); hold_remote(MAX, 'R', -70); tex_swap(TV_M, 'tv_ad.png'); thumb_press(t, W(32, 1), None)
    bpy.context.view_layer.update(); b = BTN.matrix_world.translation; look(b + V((-2.6, 4.2, 2.4)), b + V((0, 0, -0.3)), 38)
shot(32, s32, 'thumb2')
shot(33, None, 'ui_noskip', ui=True)
def s34(t, d):
    couch2('shock', 'shock'); hold_remote(MAX, 'R', -60); tex_swap(TV_M, 'tv_ad.png')
    cam_on(MAX, 7, 42, yaw=12, dz=-0.2, tdz=-0.3, t=t, d=d, amt=0.08)
shot(34, s34, 'max_shock_ad')
def s35(t, d):
    look(V((SCX - 8, -22, 5)), V((SCX, 26, 11)), 46)
    for k, kd in enumerate(KIDS[:3]): stand(kd, (SCX - 6 + 4 * k, 6 + 2 * k, 0), H_N, 'neutral')
    walk(KIDS[3], (SCX + 12, 2, 0), (SCX + 2, 18, 0), 5, t)
shot(35, s35, 'school')
def s36(t, d):
    stand(TEA, (CX + 2, 9.0, 0), H_S - 0.2, 'angry', armR=-80); in_hand(PAPER, TEA, 'R', local=(0, -0.6, -2.2), rot=(math.radians(-10), 0, 0)); PAPER.scale = (0.32, 0.32, 0.32)
    cam_on(TEA, 10, 42, yaw=10, dz=0.6, tdz=-1.2)
shot(36, s36, 'teacher_angry')
def s37(t, d):
    tex_swap(PAPER_M, 'p_detention.png'); PAPER.location = (IX, 0, 3.04); PAPER.rotation_euler = (math.radians(-90), 0, 0.08); PAPER.scale = (0.5, 0.5, 0.5)
    look(V((IX, -2.4, 10.2)), V((IX, 0.1, 3.0)), 40)
shot(37, s37, 'detention')
def s38(t, d):
    x, y = DESKS[1]; sit(MAX, (x, y - 2.2, 0), H_S, 'smug', armL=-60); hold_remote(MAX, 'R', press(MAX, t, W(38, 2)))
    cam_on(MAX, 9, 42, yaw=-15, dz=-0.2, tdz=-0.8)
shot(38, s38, 'max_smug')
def s39(t, d):
    u = smooth(clamp((t - 0.06) / 0.22)); BANNER.rotation_euler = (math.pi * u, 0, 0)
    look(V((SCX + 2, -6, 5)), V((SCX, 25, 9.5)), 40)
    for k, kd in enumerate(KIDS[:4]): stand(kd, (SCX - 6 + 4 * k, 10, 0), H_N, 'neutral')
shot(39, s39, 'banner_flip')
def stage_pos(): return V((STX + 2, 9, 3))
def s40(t, d):
    set_gown(True); stand(MAX, stage_pos(), H_S, 'grin', armR=-90 + 8 * math.sin(t * 6)); in_hand(DIPLOMA, MAX, 'R', local=(0, -0.7, -2.0), rot=(math.radians(-10), 0, 0)); DIPLOMA.scale = (0.5, 0.5, 0.5)
    cam_on(MAX, 13, 42, yaw=-12, dz=-0.6, tdz=-1.4)
shot(40, s40, 'max_grad')
def s41(t, d):
    DIPLOMA.location = (IX, 0, 3.05); DIPLOMA.rotation_euler = (math.radians(-90), 0, -0.05); look(V((IX, -1.4, 8.0)), V((IX, 0.05, 3.0)), 36)
shot(41, s41, 'diploma')
def audience(face='neutral'):
    for k, kd in enumerate(KIDS):
        sit(kd, (STX - 14 + (k % 8) * 4, -2 - (k // 8) * 4.2 - 0.6, 0), H_N, face)
def s42(t, d):
    set_gown(True); audience(); stand(MAX, V((STX + 6, 6.6, 3)), H_S, 'neutral'); stand(TEA, V((STX - 6, 9, 3)), H_S, 'neutral')
    look(V((STX - 4, -24, 10)), V((STX + 1, 10, 5.5)), 44)
shot(42, s42, 'stage')
def s43(t, d):
    set_gown(True); stand(MAX, V((STX + 6, 6.6, 3)), H_S, 'grin', armL=-150, sideL=10)
    cam_on(MAX, 7.5, 42, yaw=-8, dz=-0.3, tdz=-0.4, t=t, d=d, amt=0.08)
shot(43, s43, 'max_speech')
def s44(t, d):
    stand(TEA, (CX + 2, 9.0, 0), H_S - 0.2, 'angry', armL=-20, sideL=-30, armR=-20, sideR=-30); cam_on(TEA, 8, 42, yaw=-14, dz=0.3, tdz=-0.6)
shot(44, s44, 'teacher_angry2')
def s45(t, d):
    sit(TEAB, (BX + 4, 3.4, 0.5), H_S, 'happy', armL=-170, armR=-170, lean=-25); TEAB['root'].rotation_euler.x = math.radians(-30)
    RETSIGN.location = (BX + 0.4, 2.6, 0); look(V((BX + 6, -10, 5.5)), V((BX + 3, 3, 3.0)), 42)
shot(45, s45, 'teacher_retired')
def kids_signs(t, face='angry'):
    for k, kd in enumerate(KIDS[:6]):
        p = V((SCX - 10 + k * 4, 2 - 2 * (k % 2), 0)); stand(kd, p, H_S, face, armR=-170, armL=-170, sideL=10)
        bpy.context.view_layer.update(); hp = kd['sh']['R'].matrix_world @ V((0, 0, -1.4)); SIGNS[k].location = hp + V((-1.4, -0.3, 2.6 + 0.3 * math.sin(t * 6 + k)))
        SIGNS[k].rotation_euler = (0, 0.1 * math.sin(t * 5 + k), 0)
def s46(t, d):
    kids_signs(t); look(V((SCX - 1, -20, 7)), V((SCX - 1, 4, 5.5)), 44)
shot(46, s46, 'kids_signs')
def s47(t, d):
    kids_signs(t, 'worried'); SIGNS[2].location = HIDE; stand(KIDS[2], (SCX - 2, 2, 0), H_S, 'worried', armL=-100, armR=-100, sideL=-20, sideR=-20); cam_on(KIDS[2], 7, 42, dz=-0.2, tdz=-0.3)
shot(47, s47, 'kid_beg')
def s48(t, d):
    c = V((KX - 11.0, 9.6, 7.0)); lk(c + V((0, -8.4, 0)), c + V((0, -7.6, 0)), c, c, 40, t, d)
shot(48, s48, 'calendar')
def s49(t, d):
    stand(MAX, (-1, -9.0, 0.37), H_S + 0.3, 'smug'); hold_remote(MAX, 'R', press(MAX, t, W(49, 2)))
    cam_on(MAX, 8, 42, yaw=-14, dz=-0.3, tdz=-0.5, t=t, d=d, amt=0.08)
shot(49, s49, 'max_press_mon')
def s50(t, d):
    tex_swap(MATS['kcal'], 'p_cal_x.png'); c = V((KX - 11.0, 9.6, 7.0)); look(c + V((0, -8.0, 0)), c, 40)
shot(50, s50, 'calendar_x')
shot(51, None, 'ui_suntue', ui=True)
def s52(t, d):
    for k, kd in enumerate(KIDS):
        p = V((-46 + (k % 4) * 3.4, -9 + 18 * (k // 4) - (3 if k // 4 else -0.4), 0.37 if k // 4 == 0 else 0.37)); stand(kd, p, H_S if k // 4 == 0 else H_N, 'happy', armL=-160, armR=-160, sideL=15, sideR=15)
        kd['root'].location.z += 0.5 * abs(math.sin(t * 6 + k))
    look(V((-28, -26, 6)), V((-40, 0, 7)), 44)
shot(52, s52, 'nomondays')
shot(53, None, 'ui_messages', ui=True)
def s54(t, d):
    stand(MAX, (-1, -9.0, 0.37), H_S + 0.3, 'shock', armR=-95); in_hand(PHONE, MAX, 'R', local=(0, -0.5, -2.1), rot=(math.radians(-10), 0, 0))
    cam_on(MAX, 9, 42, yaw=-18, dz=-0.4, tdz=-0.9)
shot(54, s54, 'max_phone')
def s55(t, d):
    if t >= W(55, 5): tex_swap(MAP_M, 'p_usmap_x.png')
    c = V((CX + 14.6, 2, 7.0)); look(c + V((-7.8, 0, 0)), c, 40)
shot(55, s55, 'usmap')
def s56(t, d):
    SNOW.add('xmas_town'); snowfall(t, V((NX, -2, 0)), 18); look(V((NX - 4, -26, 7)), V((NX, 14, 6)), 46)
    for k, kd in enumerate(KIDS[:3]): stand(kd, (NX - 8 + k * 7, -2 + k, 0), H_N if k != 1 else H_S, 'happy', armL=-120)
shot(56, s56, 'xmas_town')
def s57(t, d):
    SNOW.add('santa_pj'); stand(SANTA, (NX + 57, 15.6, 0), H_S, 'shock', armL=-20 - 60 * smooth(t / 0.4), armR=-20 - 60 * smooth(t / 0.4)); snowfall(t, V((NX + 57, 10, 0)), 8)
    cam_on(SANTA, 13, 42, yaw=8, dz=-0.6, tdz=-1.3)
shot(57, s57, 'santa_pj')
def s58(t, d):
    SNOW.add('santa_full'); stand(SANTA, (NX + 57, 15.6, 0), H_S, 'worried', armL=-30, armR=-30); snowfall(t, V((NX + 57, 10, 0)), 10)
    h = headw(SANTA); lk(h + V((-4, -24, -1)), h + V((-3.4, -21, -1)), h + V((0, 0, -2.2)), h + V((0, 0, -2.0)), 42, t, d)
shot(58, s58, 'santa_full')
def s59(t, d):
    sit(NOAH, (RX + 7.0, 3.6, 0), H_S, 'grin', armL=-80, armR=-80 + 40 * smooth(clamp((t - W(59, 5)) / 0.2))); NAMEPLATE.location = V((RX + 7.0, 1.0, 2.6))
    look(V((RX + 6, -7.5, 6.4)), V((RX + 7, 3, 4.2)), 42)
shot(59, s59, 'noah_assist')
def s60(t, d):
    NIGHT.add('noah_night'); tex_swap(TV_M, 'tv_level.png'); sit(NOAH, (LX + 2, -4.4, 0), H_N, 'stars', armL=-70, armR=-70)
    in_hand(CONTROLLER, NOAH, 'R', local=(-0.75, -0.3, -1.9), rot=(math.radians(70), 0, 0)); FILLK[0] = 1.6; TVGLOW.data.energy = 2500.0
    look(V((LX + 6.5, 4.5, 6.0)), V((LX + 2, -4.4, 4.5)), 42)
shot(60, s60, 'noah_night')
def s61(t, d):
    NIGHT.add('clock'); FILLK[0] = 0.6; c = V((LX - 6.6, -4.96, 3.05)); look(c + V((0.3, -3.0, 0.5)), c, 34)
shot(61, s61, 'clock')
def s62(t, d):
    audience(); sit(BRO, V((STX - 7, 7.6, 3)), H_N, 'neutral', armL=-80, armR=-80)
    BRO['sh']['L'].rotation_euler.x = math.radians(-80 + 8 * math.sin(t * 14)); BRO['sh']['R'].rotation_euler.x = math.radians(-80 + 8 * math.sin(t * 14 + 2))
    look(V((STX - 1, 1, 7.5)), V((STX - 7, 9, 5.5)), 44)
shot(62, s62, 'recital')
def s63(t, d):
    audience('neutral'); sit(LILY, (STX - 2, -2.6, 0), H_N, 'smug', armL=-40); hold_remote(LILY, 'R', press(LILY, t, 0.12))
    if t > 0.2: tex_swap(REC_M, 's_theend.png')
    look(V((STX - 6, -12, 6.0)), V((STX + 4, 13, 6)), 42)
shot(63, s63, 'recital_end')
shot(64, None, 'ui_boring', ui=True)
def s65(t, d):
    couch2('smile', 'happy'); cam_on(LILY, 7, 42, yaw=-12, dz=-0.2, tdz=-0.3)
shot(65, s65, 'lily_smile')
def s66(t, d):
    stand(MAX, (0, -1.0, 0.07), H_S, 'stars', armL=-165, armR=-165, sideL=15, sideR=15); MAX['root'].location.z += 0.8 * abs(math.sin(t * 5))
    look(V((3, -16, 4.8)), V((0, 0, 4.2)), 42)
shot(66, s66, 'max_celebrate')
def s67(t, d):
    SPACE.add('earth'); EARTH.rotation_euler = (0.2, 0, 1.2 + 0.25 * t); c = V((SPX, 60, 0))
    lk(c + V((0, -78, 0)), c + V((0, -70, 0)), c, c, 42, t, d)
shot(67, s67, 'earth')
def s68(t, d):
    FUT.add('y3000'); look(V((FX + 2, 14, 8)), V((FX, 40, 12)), 44)
    for k, fc in enumerate(FCARS[:3]): fc.location = (FX - 30 + ((t * 18 + k * 22) % 60), 60 + k * 6, 22 + k * 4)
shot(68, s68, 'y3000')
def s69(t, d):
    FUT.add('flycars')
    for k, fc in enumerate(FCARS): fc.location = (FX - 40 + ((t * 14 + k * 13) % 80), 30 + k * 9, 14 + (k % 3) * 6); fc.rotation_euler = (0, 0, 0)
    lk(V((FX - 6, -10, 6)), V((FX + 2, -10, 6)), V((FX - 4, 40, 14)), V((FX + 4, 40, 14)), 46, t, d)
shot(69, s69, 'flycars')
def s70(t, d):
    FUT.add('wifi'); c = V((FX + 14, 19.7, 9.8)); look(c + V((-4, -22, -3)), c, 40)
shot(70, s70, 'wifi')
def s71(t, d):
    UFO.location = (8, 6, 14 - 1.2 * smooth(t / 1.5)); UFO.rotation_euler = (0, 0, t * 0.8)
    for k, a in enumerate(ALIENS): walk(a, (2 + 4 * k, 6 + k, 0.07), (2 + 4 * k, -1 + k, 0.07), 3.5, t, 'smile', ph=k)
    look(V((-4, -26, 6)), V((6, 4, 7)), 46)
shot(71, s71, 'ufo')
def s72(t, d):
    stand(ALIENS[0], (4, 0, 0.07), H_S, 'worried', armR=-95); in_hand(HWPAPER, ALIENS[0], 'R', local=(0, -0.6, -2.2), rot=(math.radians(-10), 0, 0)); HWPAPER.scale = (1.2, 1.2, 1.2)
    cam_on(ALIENS[0], 9.5, 42, yaw=10, dz=-0.6, tdz=-1.2)
shot(72, s72, 'alien_hw')
def s73(t, d):
    tex_swap(PAPER_M, 'p_license.png'); PAPER.location = (IX, 0, 3.04); PAPER.rotation_euler = (math.radians(-90), 0, -0.06); PAPER.scale = (0.5, 0.5, 0.5)
    look(V((IX, -2.4, 10.2)), V((IX, 0.1, 3.0)), 40)
shot(73, s73, 'license')
def s74(t, d):
    p = V((IX + 2, 0, 3.2)); rem_flat(p, 0.0); led(int(t * 6) % 2 == 0); bpy.context.view_layer.update()
    l = LED.matrix_world.translation; look(l + V((-0.6, -1.8, 2.8)), l + V((-0.25, 0, 0)), 34)
shot(74, s74, 'led')
def s75(t, d):
    stand(MAX, (-1, -9.0, 0.37), H_S + 0.3, 'worried'); hold_remote(MAX, 'R', -70); led(int(t * 6) % 2 == 0)
    cam_on(MAX, 7, 42, yaw=-12, dz=-0.2, tdz=-0.3)
shot(75, s75, 'max_worried')
def s76(t, d):
    p = V((IX + 2, 0, 3.2)); rem_flat(p, 0.0); scr('r_scr_loan.png'); led(int(t * 6) % 2 == 0); bpy.context.view_layer.update()
    c = REM.matrix_world @ V((0, -0.2, 0.72)); look(c + V((0, -0.5, 2.4)), c, 34)
shot(76, s76, 'loan_due')
def s77(t, d):
    p = V((IX + 2, 0, 3.2)); rem_flat(p, 0.0); scr('r_scr_loan.png'); led(True); thumb_press(t, W(77, 1) + 0.05, p)
    look(p + V((1.2, -2.4, 2.6)), p + V((0, 0, 0.1)), 36)
shot(77, s77, 'thumb3')
def mirror_pair(real, refl, face_real='neutral', face_refl='neutral'):
    stand(real, (MX + 0.4, -2.0, 0), H_N, face_real); stand(refl, (MX + 0.4, 7.8, 0), H_S, face_refl)
def s78(t, d):
    mirror_pair(MAX, MAX2, 'shock', 'shock'); lk(V((MX - 0.6, -1.2, 5.4)), V((MX - 0.3, 0.6, 5.2)), V((MX + 0.4, 7.8, 4.2)), V((MX + 0.4, 7.8, 4.4)), 34, t, d)
shot(78, s78, 'mirror_push')
def s79(t, d):
    mirror_pair(MAX, MAX2, 'worried', 'worried'); look(V((MX + 2.2, -5.4, 6.4)), V((MX + 0.2, 7.8, 4.0)), 32)
shot(79, s79, 'mirror')
def s80(t, d):
    stand(LILY, (-6, -9.0, 0.37), H_S + 0.2, 'worried', tilt=18); hold_remote(LILY, 'R', -75); REM.rotation_euler.z += math.pi
    cam_on(LILY, 11, 42, yaw=-20, dz=-0.3, tdz=-1.0)
shot(80, s80, 'lily_reads')
def s81(t, d):
    p = V((IX + 2, 0, 3.2)); REM.location = p; REM.rotation_euler = (math.radians(90), 0, 0)
    bpy.context.view_layer.update(); fp = REM.matrix_world @ V((0, 0.19, -0.7))
    lk(fp + V((0, 0, 3.0)), fp + V((0, 0, 2.5)), fp, fp, 34, t, d, roll=180)
shot(81, s81, 'fineprint')
shot(82, None, 'ui_fineprint', ui=True)
def s83(t, d):
    stand(MAX2, (MX + 0.4, 7.8, 0), H_S, 'shock'); cam_on(MAX2, 9.0, 34, dz=0.2, tdz=-0.3)
shot(83, s83, 'max_shock_life')
shot(84, None, 'ui_years', ui=True)
def s85(t, d):
    stand(OLD, (MX + 0.4, 7.8, 0), H_S, 'shock', armL=-30, armR=-30); look(V((MX + 0.8, -3.5, 5.6)), headw(OLD) + V((0, 0, -0.9)), 34)
shot(85, s85, 'old_mirror')
def s86(t, d):
    stand(OLD, (MX + 0.4, 7.8, 0), H_S, 'shock'); cam_on(OLD, 9.0, 34, dz=0.2, tdz=-0.5, t=t, d=d, amt=0.1)
shot(86, s86, 'old_cu')
def s87(t, d):
    walk(MOM, (KX - 7.5, 9.4, 0), (KX - 6.5, 5.5, 0), 4.0, t, 'evil'); stand(OLD, (KX + 1, -6, 0), H_N, 'worried')
    look(V((KX - 2, -10, 6.0)), V((KX - 6.5, 6, 4.4)), 42)
shot(87, s87, 'mom_enter')
def s88(t, d):
    stand(MOM, (KX - 6.5, 5.5, 0), H_S + 0.3, 'evil', armL=-20, sideL=-25, armR=-20, sideR=-25); cam_on(MOM, 7, 42, yaw=-10, dz=-0.2, tdz=-0.3)
shot(88, s88, 'mom_grin')
def s89(t, d):
    for k, tr in enumerate(TRUCKS): tr.location = (-60 + k * 13 - 3 * t, 4.2 if k % 2 else -3.4, 0); tr.rotation_euler = (0, 0, math.pi)
    lk(V((-10, -46, 34)), V((-10, -44, 33)), V((10, 0, 0)), V((10, 0, 0)), 46, t, d)
shot(89, s89, 'trucks')
def s90(t, d):
    BIGTRUCK.location = (0, -3.4, 0); BIGTRUCK.rotation_euler = (0, 0, 0); look(V((-3.0, -14, 12.5)), V((-1.6, -3.4, 2.4)), 40)
shot(90, s90, 'truckbed')
def s91(t, d):
    stand(MOM, (KX - 7, -4, 0), H_S + 0.3, 'smug', armR=-90); in_hand(PLATE, MOM, 'R', local=(0, -0.6, -2.0), rot=(math.radians(90), 0, 0)); PLATE.scale = (0.9, 0.9, 0.9)
    cam_on(MOM, 12, 42, yaw=12, dz=-0.6, tdz=-1.2)
shot(91, s91, 'mom_plate')
def s92(t, d):
    stand(OLD, (KX + 1, -6, 0), H_N, 'worried'); cam_on(OLD, 7, 42, dz=-0.2, tdz=-0.3)
shot(92, s92, 'old_worried')
def s93(t, d):
    BMOUNT.location = (KX, 0, 3.6); stand(OLD, (KX + 1, -6, 0), H_N, 'shock'); look(V((KX + 7, -12, 11)), V((KX, 0, 5.4)), 44)
shot(93, s93, 'broc_mountain')
def s94(t, d):
    stand(OLD, (KX + 1, -6, 0), H_N, 'cry', tilt=-6 * math.sin(t * 10)); cam_on(OLD, 7, 42, dz=-0.2, tdz=-0.3)
shot(94, s94, 'old_cry')
def s95(t, d):
    rem_flat(REM_ROAD); walk(MAX, (-6, -2.0, 0.07), (-0.5, -2.0, 0.07), 6.0, t, 'neutral')
    look(V((-1.5, -17, 5.2)), V((0, 0, 3.0)), 42)
shot(95, s95, 'loop_walk')
def s96(t, d):
    rem_flat(REM_ROAD); lk(REM_ROAD + V((0, -2.2, 5.0)), REM_ROAD + V((0, -1.0, 2.2)), REM_ROAD, REM_ROAD, 36, t, d)
shot(96, s96, 'loop_remote')
