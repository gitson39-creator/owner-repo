# ===================================================================== K13 MONA LISA — 15 scenes (appended after shots_base.py)
def R_(sc, ph, n=1, off=0.0): return TP(ph, n) + off - S0(sc)
# keep the camera inside the current set (orbits + whips must never leave the room)
_look0 = look; BOX = [None]
def look(pos, tgt, fov=50, roll=0.0):
    pos = Vector(pos)
    if BOX[0]:
        x0, y0, z0, x1, y1, z1 = BOX[0]; pos = Vector((clamp(pos.x, x0, x1), clamp(pos.y, y0, y1), clamp(pos.z, z0, z1)))
    _look0(pos, tgt, fov, roll)
def setbox(c, hw, hd, z0, z1): c = Vector(c); BOX[0] = (c.x - hw, c.y - hd, c.z + z0, c.x + hw, c.y + hd, c.z + z1)
# ---------------------------------------------------------------- character light: fill (emission) + camera-mounted warm key
def _desc(o):
    out = [o]
    for c in o.children: out += _desc(c)
    return out
CHAR_MATS = {}
for r_ in [C.root for C in ALLC] + [c['root'] for c in CROWD]:
    for o in _desc(r_):
        for ms in getattr(o, 'material_slots', []):
            m = ms.material
            if m and m.use_nodes and m.name not in CHAR_MATS and 'Principled BSDF' in m.node_tree.nodes:
                CHAR_MATS[m.name] = (m, m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value)
_kd = bpy.data.lights.new('camkey', 'AREA'); _kd.shape = 'DISK'; _kd.size = 1.2; _kd.color = lin('#FFE6CC')[:3]
KEYL = bpy.data.objects.new('camkey', _kd); link(KEYL); KEYL.parent = CAM; KEYL.location = (0.35, 0.45, 0.1)
try: _kd.use_shadow = False
except Exception: pass
FILLK = float(os.environ.get('FILLK', '1.0')); KEYK = float(os.environ.get('KEYK', '1.0'))
def charlight(fill, key):
    for m, b0 in CHAR_MATS.values(): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = b0 / 0.35 * fill * FILLK
    _kd.energy = key * KEYK
SET_LIGHTS = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.name != 'Sun' and o.name != 'camkey']
_E0 = {o.name: o.data.energy for o in SET_LIGHTS}
def only_lights(prefixes):
    for o in SET_LIGHTS: o.data.energy = _E0[o.name] if o.name.startswith(tuple(prefixes)) else 0.0
def mona_close(emit=0.55):
    # camera close to the painting: emissive canvas + corner light blow out -> fade both with distance
    k = min(1.0, max(0.0, ((CAM.location - MONA_WALL).length - 1.0) / 2.5))
    MONA_M.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = emit * (0.18 + 0.82 * k)
    CORNER_L.data.energy *= 0.12 + 0.88 * k; FLASHL.data.energy *= 0.2 + 0.8 * k
    if (CAM.location - MONA_WALL).length < 2.4: GLASSBOX.location = PARK        # glass pane in front = milky haze in close-ups
def L_museum(dark_corner=False):
    MONA_M.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0.55
    setbox(LV, 8.5, 5.5, 0.35, 6.1); sky('#FFE2B0', '#FFC880', 1.0, 0.32, 0.0); only_lights(['lvsky', 'chL']); charlight(0.42, 12)
    if dark_corner: CORNER_L.data.energy = 0.0
def L_closet(): setbox(CL, 1.3, 1.1, 0.3, 2.7); sky('#3B20A1', '#1A0848', 1.0, 0.25, 0.0); only_lights(['clL', 'clM']); charlight(0.5, 9)
def L_stairs(door=0.0): setbox(ST, 2.8, 4.3, 0.3, 7.6); sky('#FFD8A0', '#8A6CFF', 1.0, 0.35, 0.0); only_lights(['stsc']); ST_DAY.data.energy = 600 * door; charlight(0.45, 12)
def L_paris(): setbox(PA, 4.6, 30, 0.4, 20); sky('#5A1FA8', '#1A0848', 1.0, 0.34, 1.5, '#8A6CFF', 38, 60, cloud=('#7A4AC8', 0.3)); only_lights(['lpL', 'trL']); charlight(0.5, 16)
def L_police(sw=0.0): setbox(PO, 3.7, 3.2, 0.3, 3.9); sky('#3A1A30', '#1A0A20', 1.0, 0.22, 0.0); only_lights(['poL']); PO_L.location = PO_LAMP + Vector((0.3 * sw, 0, -0.3)); charlight(0.45, 12)
def L_room(): setbox(RM, 3.3, 2.8, 0.3, 3.3); sky('#3B20A1', '#1A0848', 1.0, 0.3, 0.0); only_lights(['rmL', 'rmF']); charlight(0.48, 12)
def L_hotel(): setbox(HO, 3.3, 2.8, 0.3, 3.3); sky('#FFE6C0', '#6CC0F0', 1.0, 0.28, 0.0); only_lights(['hoL', 'hoF']); charlight(0.38, 9)
def L_toy(): setbox(TY, 3.3, 2.8, 0.3, 3.1); sky('#FFF4D8', '#8EC8F0', 1.0, 0.3, 0.0); only_lights(['tyL']); charlight(0.36, 7)

def pre_all(t):
    DUSTT[0] = t; hide_all()
    MONA.location = MONA_WALL; FRAME_E.location = MONA_WALL; MONA.rotation_euler = (0, 0, 0); FRAME_E.rotation_euler = (0, 0, 0)
    GLASSBOX.location = MONA_WALL + Vector((0, -0.12, 0)); GLASSBOX.scale = (1, 1, 1); mona_face('smile')
    CORNER_L.data.energy = 0.0; FLASHL.data.energy = 0.0
    ST_DOOR.rotation_euler = (0, 0, 0); HO_DOOR.rotation_euler = (0, 0, 0); HO_DOOR.location = HO_DOOR_P; TR_LID.rotation_euler = (0, 0, 0)
    TR_CANV.hide_render = False; texswap(CAL_M, TX + 'cal_1911.png')
    set_face(_crowd_head, 'happy')
    for C in ALLC: C.set_expr('neutral')
def stolen():
    MONA.location = PARK; FRAME_E.location = PARK; GLASSBOX.location = PARK
def carry(C, side_off=0.0, up=0.0, fwd=0.34):
    """canvas held in front of the chest with both hands"""
    bpy.context.view_layer.update(); y = math.radians(C.root.rotation_euler.z if False else 0)
    p = (C.handw('R') + C.handw('L')) * 0.5; yaw = C.root.rotation_euler.z
    CARRY.location = p + Vector((math.sin(yaw) * -0.04, -math.cos(yaw) * 0.04, up)); CARRY.rotation_euler = (0, 0, yaw)
def bulge_on(C):
    bpy.context.view_layer.update(); yaw = C.root.rotation_euler.z
    BULGE.location = C.hips.matrix_world @ Vector((0, -C.R * 0.95, C.H * 0.2)); BULGE.rotation_euler = (math.radians(-6), 0, yaw)
def sweat(C, t, on=True):
    if not on: return
    h = C.headw()
    for k, o in enumerate(SWEAT[:4]):
        ph = (t * 1.3 + k * 0.25) % 1.0; s = -1 if k % 2 else 1
        o.location = h + Vector((s * C.R * (0.9 + 0.1 * k % 2), -C.R * 0.3, C.R * (0.5 - 1.1 * ph)))
def talkflap(C, t, base='talk', alt='neutral', rate=6.5):
    C.set_expr(base if int(t * rate) % 2 == 0 else alt)
def mix(a, b, k): return a + (b - a) * clamp(k)
def walkpos(p0, p1, t, t0, dur):
    u = clamp((t - t0) / dur); return Vector(p0).lerp(Vector(p1), u), (0.0 < u < 1.0)

# ===================================================================== S01 HOOK (Louvre): ignored little painting -> stolen -> everyone wants to see it
VP = MONA_WALL + Vector((0, -1.05, -1.75))          # standing spot in front of the painting
def s01(lt, d):
    t = S0('s01') + lt; L_museum(); CORNER_L.data.energy = 25
    ts = TP('then a man'); tw = TP('suddenly')
    if t < ts:
        mona_face('sad' if t > TP('famous at all') - 0.1 else 'smile')
        crowd_place([(MONA_WALL.x - 2.4 - 1.3 * k, MONA_WALL.y - 1.8 - 0.7 * (k % 2)) for k in range(7)], lt, lambda k, p: -90, walk=(Vector((1, 0, 0)), 1.0))
    elif t < tw:
        u = smooth((t - ts) / 0.5)
        MONA.location = MONA_WALL + Vector((0, -0.25 * u, 0.15 * u)); FRAME_E.location = MONA.location; GLASSBOX.location = PARK
        p, mv = walkpos(VP + Vector((0, 0.35, 0)), VP + Vector((-3.0, -1.6, 0)), t, ts + 0.45, 1.6)
        yw = 180 if not mv else yaw_to(VP, VP + Vector((-3.0, -1.6, 0)))
        VIN.pose(p, yw, t, walk=1.9 if mv else 0.0, armL=(75, 10, 40), armR=(75, 10, 40)); VIN.set_expr('grin' if not mv else 'smug')
        if t > ts + 0.45:
            MONA.location = PARK; FRAME_E.location = PARK; CARRY.rotation_euler = (0, 0, 0); carry(VIN)
        else: MONA.location = MONA_WALL + Vector((0, -0.25 * u, 0.15 * u)); FRAME_E.location = MONA.location
    else:
        stolen(); PATCH.location = MONA_WALL + Vector((0, -0.005, 0))
        pts = [(MONA_WALL.x - 2.4 + 0.75 * (k % 7), MONA_WALL.y - 1.5 - 0.7 * (k // 7)) for k in range(21)]
        crowd_place(pts, t, lambda k, p: 180, cheer=1.0); set_face(_crowd_head, 'laugh' if int(t * 4) % 2 else 'grin')
    a = R_('s01', 'then a man', off=-0.15); b = R_('s01', 'suddenly', off=-0.15)
    cv = MONA_WALL + Vector((0, 0, 0.05))
    camseq(lt, [(0.0, LINE(cv + Vector((0.9, -1.1, 0.15)), cv + Vector((0.3, -0.8, 0.05)), cv, cv, 0.0, 1.5, 62, 56)),          # the little painting
                (1.5, LINE(cv + Vector((1.2, -3.6, -0.2)), cv + Vector((0.6, -3.0, -0.3)), cv + Vector((-1.0, -1.0, -0.6)), cv + Vector((-0.3, -0.6, -0.4)), 1.5, 3.1, 70, 66)),   # tourists walk right past it
                (3.1, LINE(cv + Vector((-0.5, -1.0, 0.1)), cv + Vector((-0.15, -0.7, 0.05)), cv, cv, 3.1, a, 58, 52)),                       # she is sad
                (a, ORBIT(HD(VIN), 1.6, -70, -30, 0.4, 68, 0.15, a)),                                                                    # a man grabs it and runs
                (b, LINE(cv + Vector((-0.6, -4.4, 0.5)), cv + Vector((0.3, -3.1, 0.25)), cv + Vector((0, 0, -0.4)), cv + Vector((0, 0, -0.2)), b, b + 1.6, 72, 66))])   # everyone rushes to the empty wall
    mona_close()

# ===================================================================== S02 Louvre: small painting, dark corner, tourists walk right past
def s02(lt, d):
    t = S0('s02') + lt; L_museum(True); CORNER_L.data.energy = 0.0
    mona_face('sad' if t > TP('tourists') else 'smile')
    crowd_place([(MONA_WALL.x - 3.0 - 1.15 * k, MONA_WALL.y - 1.7 - 0.6 * (k % 2)) for k in range(7)] + [(-2.0 + 1.5 * k, -1.0) for k in range(5)],
                lt, lambda k, p: -90, walk=(Vector((1.0, 0, 0)), 1.1))
    for k in range(7): CROWD[k]['root'].rotation_euler = (0, 0, math.radians(-90 + (25 if k % 2 else 0)))
    tt = R_('s02', 'tourists', off=-0.2)
    cv = MONA_WALL
    camseq(lt, [(0.0, LINE(Vector((-1.0, -3.0, 2.3)), Vector((3.2, -1.2, 2.0)), Vector((-2.4, 5.8, 2.7)), cv, 0.0, tt, 72, 64)),     # fly over the bright gallery into the dark corner
                (tt, LINE(cv + Vector((0.8, -3.6, -0.35)), cv + Vector((0.4, -2.9, -0.4)), cv + Vector((-0.4, 0, -0.45)), cv + Vector((0, 0, -0.35)), tt, d, 70, 64))])                                       # tourists stream past her

# ===================================================================== S03 Louvre: Vincenzo knew her, he worked there, he built her glass box
def s03(lt, d):
    t = S0('s03') + lt; L_museum(); CORNER_L.data.energy = 30
    tb = TP('he built'); g = smooth((t - tb) / 0.6)
    GLASSBOX.scale = (1, 1, max(0.02, g)); GLASSBOX.location = MONA_WALL + Vector((0, -0.12, -(MH + 0.4) / 2 * (1 - g)))
    p = VP + Vector((0.75, -0.2, 0)); yw = 340 if t < TP('he used') else 15
    ham = math.sin(t * 16) * 30 if t > tb else 0
    VIN.pose(p, yw, t, armR=(95 + ham, 15, 30) if t > tb else (30, 20, 40), armL=(60, 20, 50) if t > tb else (15, 15, 20), head=(0, 0, 12 * math.sin(t * 2)))
    exseq(VIN, t, [(0, 'calm'), (TP('very well'), 'smug'), (TP('he used'), 'talk'), (TP('he used') + 0.25, 'happy'), (tb, 'squint'), (tb + 0.6, 'grin')])
    mona_face('smile')
    a = R_('s03', 'he used', off=-0.2); b = R_('s03', 'he built', off=-0.25)
    vh = HD(VIN)
    camseq(lt, [(0.0, ORBIT(vh, 1.5, 300, 30, 0.35, 66, 0.2)), (a, ORBIT(vh, 1.15, 40, -30, 0.3, 64, 0.2, a)),
                (b, ORBIT(MONA_WALL + Vector((-0.2, -0.3, -0.25)), 1.6, -35, 30, 0.2, 64, 0.12, b))])

# ===================================================================== S04 Closet, Sunday night: he hides inside
def s04(lt, d):
    t = S0('s04') + lt; L_closet(); stolen()
    p = CL + Vector((0.1, 0.2, 0)); peek = smooth((t - TP('in the museum') + 0.4) / 0.4)
    VIN.pose(p, 10 + 20 * peek, t, lean=6 * peek, side=-8 * peek, armL=(25, 30, 60), armR=(70, 20, 80), head=(0, 10 * peek, -20 * peek), bob=0.6)
    exseq(VIN, t, [(0, 'smug'), (TP('hid'), 'scared'), (TP('closet') + 0.15, 'smug'), (TP('in the museum'), 'mystic')])
    vh = HD(VIN)
    camseq(lt, [(0.0, LINE(CL + Vector((0.9, -0.9, 2.2)), CL + Vector((0.6, -0.7, 1.7)), vh, vh, 0.0, 1.2, 74, 70)),
                (R_('s04', 'closet', off=-0.3), ORBIT(vh, 0.95, 20, -30, 0.1, 68, 0.15, R_('s04', 'closet', off=-0.3), rmin=0.7))])

# ===================================================================== S05 Louvre morning: smock on, lifts her off the wall
def s05(lt, d):
    t = S0('s05') + lt; L_museum(); CORNER_L.data.energy = 35; GLASSBOX.location = PARK
    tl = TP('lifted'); u = smooth((t - tl) / 0.5); back = smooth((t - tl - 0.5) / 0.5)
    p = VP + Vector((0.0, 0.35 - 0.6 * back, 0)); tu = smooth((t - tl + 0.35) / 0.35)
    VIN.pose(p, mix(-20, 160, tu), t, armL=(60 + 50 * u, 12, 30), armR=(60 + 50 * u, 12, 30), lean=-6 * u, head=(-10 * u, 0, 0))
    exseq(VIN, t, [(0, 'smug'), (TP('white'), 'talk'), (TP('smock') + 0.1, 'grin'), (tl, 'squint'), (tl + 0.55, 'shock'), (tl + 0.9, 'grin')])
    MONA.location = MONA_WALL + Vector((0, -0.6 * back, 0.2 * u)); FRAME_E.location = MONA.location
    vh = HD(VIN); cv = MONA_WALL
    tl0 = R_('s05', 'lifted', off=-0.3)
    camseq(lt, [(0.0, ORBIT(vh, 1.3, -30, 20, 0.4, 66, 0.15)),                                                   # the white smock
                (tl0, ORBIT(lambda: (VIN.headw() + MONA.location) * 0.5, 1.8, 105, -20, 0.1, 70, 0.1, tl0))])  # over his shoulder: the painting comes off the wall

# ===================================================================== S06 Stairwell: throws the frame, smock bulge, the plumber opens the door
TOPP = ST + Vector((-1.2, 3.9, 3.4)); BOTP = ST + Vector((-1.2, -2.6, 0)); DOORP = ST_DOOR_P + Vector((0.3, 0.8, 0))
def s06(lt, d):
    t = S0('s06') + lt; stolen()
    tth = TP('threw'); th_ = TP('then he hid'); tp = TP('a plumber'); to = TP('opened')
    L_stairs(smooth((t - to) / 0.4))
    if t < th_:
        k = smooth((t - tth) / 0.35)
        VIN.pose(TOPP, 340, t, armL=(60, 15, 30), armR=(60 + 80 * k, 15, 30 - 30 * k), lean=-8 * k)
        exseq(VIN, t, [(0, 'smug'), (tth, 'grin'), (tth + 0.3, 'laugh')])
        if t < tth + 0.05:
            CARRY.location = PARK; FRAME_FALL.location = VIN.handw('R') + Vector((0, -0.25, 0.1)); FRAME_FALL.rotation_euler = (0, 0, 0.3)
        else:
            f = t - tth; FRAME_FALL.location = TOPP + Vector((1.3 * f, -2.2 * f, 1.6 + 2.0 * f - 4.9 * f * f))
            FRAME_FALL.rotation_euler = (f * 9, f * 5, 0.3 + f * 3)
            if FRAME_FALL.location.z < 0.2: FRAME_FALL.location.z = 0.2
            carry(VIN)
    else:
        k = clamp((t - th_) / max(0.2, tp - th_ - 0.1)); i = min(13, int(k * 13))
        if t < tp: p = Vector((-1.2 + 200, 3.5 - k * 5.9, 3.4 - k * 3.4)); mv = True
        else: p, mv = walkpos(BOTP, DOORP, t, tp, 0.8)
        yw = 0 if t < tp + 0.8 else 130
        VIN.pose(p, yw, t, walk=1.6 if mv or t < tp else 0.0, armL=(30, 25, 70), armR=(30, 25, 70), lean=-4)
        bulge_on(VIN); CARRY.location = PARK; FRAME_FALL.location = PARK
        exseq(VIN, t, [(th_, 'smug'), (tp, 'worried'), (to + 0.2, 'grin')])
        sweat(VIN, t, tp - 0.1 < t < to + 0.3)
        ST_DOOR.rotation_euler = (0, 0, math.radians(100 * smooth((t - to) / 0.5)))
        PLUMBER.pose(ST_DOOR_P + Vector((1.2, 0.6, 0)), 230, t, armR=(70, 40, 20) if t > to else (15, 15, 20), armL=(15, 15, 20), head=(0, -10, 10))
        exseq(PLUMBER, t, [(0, 'happy'), (to, 'laugh'), (to + 0.5, 'grin')])
    a = R_('s06', 'then he hid', off=-0.15); b = R_('s06', 'a plumber', off=-0.2)
    camseq(lt, [(0.0, ORBIT(HD(VIN), 1.5, 300, 20, 0.6, 70, 0.12)),
                (0.45, LINE(lambda: FRAME_FALL.location + Vector((1.6, -1.8, 1.4)) if FRAME_FALL.location.z > -100 else TOPP, lambda: FRAME_FALL.location + Vector((1.2, -1.4, 0.9)) if FRAME_FALL.location.z > -100 else TOPP,
                            lambda: FRAME_FALL.location if FRAME_FALL.location.z > -100 else TOPP, lambda: FRAME_FALL.location if FRAME_FALL.location.z > -100 else TOPP, 0.45, a, 72, 70)),
                (a, ORBIT(lambda: VIN.headw() + Vector((0, 0, -0.35)), 1.7, -40, 20, 0.3, 70, 0.1, a)),
                (b, ORBIT(lambda: (VIN.headw() + PLUMBER.headw()) * 0.5, 1.9, 160, 12, 0.2, 70, 0.1, b))])

# ===================================================================== S07 Louvre: nobody noticed for a day; guards: "being photographed"
def s07(lt, d):
    t = S0('s07') + lt; L_museum(True); stolen(); CORNER_L.data.energy = 20
    tg = TP('the guards')
    GUARD.pose(VP + Vector((-1.2, -0.9, 0)), 20 if t < tg else 340, t, armL=(10, 15, 20) if t < tg else (40, 60, 100), armR=(10, 15, 20) if t < tg else (40, 60, 100),
               head=(-15, 10, 0) if t < tg else (0, 15 * math.sin(t * 3), 0), bob=1.4)
    exseq(GUARD, t, [(0, 'sleep'), (tg, 'calm'), (TP('photographed') - 0.1, 'smug')])
    if t >= tg:
        GUARD2.pose(VP + Vector((0.9, -1.0, 0)), 330, t, armL=(40, 60, 100), armR=(40, 60, 100), head=(0, -12, 0))
        exseq(GUARD2, t, [(tg, 'think'), (TP('just'), 'happy'), (TP('photographed'), 'grin')])
        PHOTOCAM.location = VP + Vector((-1.9, -2.3, 0)); PHOTOCAM.rotation_euler = (0, 0, math.radians(-35))
        tf = TP('photographed') + 0.1
        if tf < t < tf + 0.15:
            FLASH.location = PHOTOCAM.location + Vector((0, -0.2, 1.95)); FLASHL.location = FLASH.location; FLASHL.data.energy = 2500
    a = R_('s07', 'the guards', off=-0.15)
    camseq(lt, [(0.0, LINE(MONA_WALL + Vector((0.6, -2.3, 0.1)), MONA_WALL + Vector((0.15, -1.5, 0.0)), MONA_WALL + Vector((0, 0, -0.1)), MONA_WALL + Vector((0, 0, -0.1)), 0.0, a, 66, 60)),
                (a, ORBIT(lambda: (GUARD.headw() + GUARD2.headw()) * 0.5, 2.0, 20, -15, 0.25, 72, 0.12, a))])

# ===================================================================== S08 Paris at night goes crazy; police search every train
def s08(lt, d):
    t = S0('s08') + lt; L_paris(); stolen()
    tp = TP('police searched')
    for k, o in enumerate(NEWS):
        ph = k * 0.47; f = (t * 0.6 + ph) % 3.0
        o.location = PA + Vector((-3 + 6 * math.sin(k * 1.7) + f * 1.2, -6 + 3 * math.cos(k * 2.3) + f * 0.4, 0.4 + 3.2 * f - 0.6 * f * f))
        o.rotation_euler = (t * 3 + k, t * 2 + ph, t * 1.3 + k)
    pts = [(PA.x - 3.5 + 0.9 * (k % 8) + 0.3 * math.sin(k), -9 + 1.3 * (k // 8)) for k in range(24)]
    crowd_place(pts, t, lambda k, p: 180 + 40 * math.sin(k * 1.3 + t * 2), cheer=1.0)
    set_face(_crowd_head, 'scream' if int(t * 5) % 2 else 'shock')
    if t >= tp - 0.3:
        p, mv = walkpos(TR0 + Vector((-4, -2.4, 0.6)), TR0 + Vector((2, -2.4, 0.6)), t, tp - 0.3, 2.0)
        COP.pose(p, 180 - 25 * math.sin(t * 3), t, walk=1.5, armR=(95, 10, 50), armL=(20, 10, 20), head=(0, 0, 25 * math.sin(t * 4)))
        COP2.pose(TR0 + Vector((3.5, -1.8, 0.6)), 160, t, armL=(120, 25, 20), armR=(120, 25, 20), head=(-15, 0, 0))
        exseq(COP, t, [(0, 'squint'), (tp + 0.6, 'angry')]); exseq(COP2, t, [(0, 'angry'), (tp + 0.5, 'squint')])
        for k, o in enumerate(STEAM):
            f = (t * 0.5 + k * 0.1) % 1.0; o.location = TR0 + Vector((8 + 0.6 * math.sin(k), 1.0, 4.0 + 3 * f)); o.scale = (0.6 + 1.2 * f,) * 3
    a = R_('s08', 'police searched', off=-0.2)
    camseq(lt, [(0.0, LINE(PA + Vector((1.5, -15, 7.5)), PA + Vector((0.5, -9.5, 3.0)), PA + Vector((0, 2, 3)), PA + Vector((-1, -3, 1.6)), 0.0, a, 76, 70)),
                (a, ORBIT(HD(COP), 2.0, 205, -15, 0.3, 70, 0.12, a))])

# ===================================================================== S09 Police office: arrested a poet; questioned Pablo Picasso
CHAIRP = PO_CHAIR + Vector((0, 0.1, 0.18))
def s09(lt, d):
    t = S0('s09') + lt; tq = TP('they questioned'); L_police(math.sin(t * 2.2) * (1.0 if t > tq else 0.4)); stolen()
    sus = POET if t < tq else PICASSO
    sus.pose(CHAIRP, 180, t, sit=1.0, armL=(30, 10, 60), armR=(30, 10, 60), head=(0, 6 * math.sin(t * 7), 0), bob=1.5)
    if t < tq:
        exseq(POET, t, [(0, 'scared'), (TP('famous'), 'cry'), (TP('poet') + 0.2, 'scream')])
        COP.pose(PO + Vector((1.0, 0.9, 0)), yaw_to(PO + Vector((1.0, 0.9, 0)), CHAIRP), t, armR=(90, 20, 10), armL=(15, 30, 80), lean=10); talkflap(COP, t, 'angry', 'talk2', 7)
    else:
        exseq(PICASSO, t, [(tq, 'worried'), (TP('young'), 'scared'), (TP('pablo'), 'shiver'), (TP('picasso') + 0.3, 'scream')])
        sweat(PICASSO, t)
        COP2.pose(PO + Vector((-1.1, 0.9, 0)), yaw_to(PO + Vector((-1.1, 0.9, 0)), CHAIRP), t, armR=(100, 20, 10), armL=(100, 20, 10), lean=14 * smooth((t - TP('pablo')) / 0.3)); talkflap(COP2, t, 'angry', 'talk2', 8)
    a = R_('s09', 'they questioned', off=-0.15)
    camseq(lt, [(0.0, ORBIT(HD(POET), 1.4, 200, 25, 0.3, 66, 0.2)), (0.9, ORBIT(HD(COP), 1.2, 200, -20, 0.2, 66, 0.2, 0.9)),
                (a, LINE(CHAIRP + Vector((0.5, 2.4, 1.9)), CHAIRP + Vector((0.15, 1.4, 1.45)), CHAIRP + Vector((0, 0, 1.0)), CHAIRP + Vector((0, 0, 1.05)), a, a + 0.9, 72, 66)),
                (a + 1.0, ORBIT(HD(PICASSO), 1.1, 150, -20, 0.15, 64, 0.25, a + 1.0))])

# ===================================================================== S10 Louvre: thousands lined up to stare at the empty wall
def s10(lt, d):
    t = S0('s10') + lt; L_museum(); stolen(); CORNER_L.data.energy = 60
    pts = []
    for k in range(30):     # snake queue from the empty wall back through the gallery
        row = k // 10; i = k % 10
        x = MONA_WALL.x - 0.5 - i * 0.85 if row % 2 == 0 else MONA_WALL.x - 8.15 + i * 0.85
        pts.append((x if row != 1 else x, MONA_WALL.y - 1.4 - row * 1.6))
    crowd_place(pts, t, lambda k, p: 180 if k < 4 else (90 if (k // 10) % 2 == 0 else -90) + 20 * math.sin(k))
    for k in range(4): CROWD[k]['root'].location = MONA_WALL + Vector((-0.9 + 0.6 * k, -1.2 - 0.1 * (k % 2), -1.75))
    set_face(_crowd_head, 'shock' if t < TP('stare') else 'think')
    GUARD.pose(MONA_WALL + Vector((1.6, -1.2, -1.75)), 330, t, armR=(90, 70, 10), armL=(10, 15, 20)); exseq(GUARD, t, [(0, 'angry'), (TP('empty'), 'talk')])
    a = R_('s10', 'just to stare', off=-0.2)
    camseq(lt, [(0.0, LINE(Vector((-7.5, -5.0, 5.6)), Vector((0.5, -3.0, 4.2)), Vector((-2, 3, 0.8)), MONA_WALL + Vector((-1.5, -1, -0.6)), 0.0, a, 78, 72)),
                (a, LINE(MONA_WALL + Vector((-2.0, -3.6, 0.2)), MONA_WALL + Vector((-0.6, -2.4, 0.0)), MONA_WALL + Vector((0, 0, -0.2)), MONA_WALL + Vector((0, 0, 0)), a, d, 68, 62))])

# ===================================================================== S11 Vincenzo's room: two years, police came, she's in the trunk
TRK_RM = RM + Vector((-0.4, 1.9, 0))
def s11(lt, d):
    t = S0('s11') + lt; L_room(); stolen()
    TRUNK.location = TRK_RM; TRUNK.rotation_euler = (0, 0, 0)
    tp = TP('police even'); th = TP('she was right')
    yrs = ['1911', '1912', '1913']; k = min(2, int(max(0.0, t - S0('s11') - 0.2) / 0.5)); texswap(CAL_M, TX + 'cal_%s.png' % yrs[k if t < tp else 2])
    VINS.pose(TRK_RM + Vector((1.1, -1.1, 0)) if t >= tp else RM + Vector((-2.4, 1.5, 0.62)), 200 if t >= tp else 180, t,
              sit=0.0, lie=1.0 if t < tp else 0.0, armL=(10, 15, 20), armR=(10, 15, 20) if t < th else (60, 40, 40))
    exseq(VINS, t, [(0, 'sleep'), (tp, 'shock'), (tp + 0.6, 'worried'), (th, 'grin')])
    sweat(VINS, t, t > tp + 0.3)
    if t >= tp:
        p, mv = walkpos(RM + Vector((3.0, -2.0, 0)), TRK_RM + Vector((-1.0, -1.0, 0)), t, tp, 1.2)
        COP.pose(p, yaw_to(p, TRK_RM), t, walk=1.6 if mv else 0.0, armL=(20, 20, 20), armR=(30, 30, 90), head=(0, 0, 25 * math.sin(t * 2.5)))
        exseq(COP, t, [(tp, 'squint'), (th, 'think')])
    if t >= th - 0.2:
        TR_LID.rotation_euler = (math.radians(-75 * smooth((t - th + 0.2) / 0.4)), 0, 0); mona_face('wink' if t > th + 0.5 else 'smile')
    a = R_('s11', 'police even', off=-0.2); b = R_('s11', 'she was right', off=-0.25)
    camseq(lt, [(0.0, LINE(RM + Vector((0.6, -1.4, 1.9)), RM + Vector((0.0, -0.6, 1.7)), CAL.location.lerp(RM + Vector((-2.4, 1.6, 0.8)), 0.5), CAL.location, 0.0, a, 70, 60)),
                (a, ORBIT(lambda: (COP.headw() + VINS.headw()) * 0.5, 2.0, 30, -30, 0.25, 72, 0.12, a)),
                (b, LINE(TRK_RM + Vector((0.5, -1.0, 1.7)), TRK_RM + Vector((0.2, -0.55, 1.45)), TRK_RM + Vector((0, 0, 0.5)), TRK_RM + Vector((0, 0.02, 0.52)), b, d, 64, 56))])

# ===================================================================== S12 Florence hotel: calls a dealer, opens the trunk, shoes + shirts, there she is
TRK_HO = HO + Vector((0.4, 0.6, 0))
def s12(lt, d):
    t = S0('s12') + lt; L_hotel(); stolen()
    TRUNK.location = TRK_HO; TRUNK.rotation_euler = (0, 0, 0)
    to = TP('vincenzo opens'); tsh = TP('pulls out'); tt = TP('and there she')
    VINS.pose(TRK_HO + Vector((-0.95, -0.1, 0)), 70 if t > to else 20, t, armL=(80, 10, 40) if t > to else (20, 20, 30), armR=(80 + 40 * math.sin(t * 10) * (tsh < t < tt), 10, 40) if t > to else (60, 30, 80), lean=(20 if t > to else 0))
    if t < to: talkflap(VINS, t, 'talk', 'smug')
    else: exseq(VINS, t, [(to, 'smug'), (tsh, 'grin'), (tt, 'laugh')])
    DEALER.pose(TRK_HO + Vector((1.15, -0.2, 0)), 300, t, armL=(20, 15, 30), armR=(20, 15, 30) if t < tt else (120, 30, 20), lean=(12 if t > tt else 0))
    exseq(DEALER, t, [(0, 'neutral'), (to, 'think'), (tsh + 0.2, 'squint'), (tt, 'shock'), (tt + 0.6, 'laugh')])
    TR_LID.rotation_euler = (math.radians(-100 * smooth((t - to) / 0.5)), 0, 0)
    TR_CANV.hide_render = t < tt - 0.1
    mona_face('smile')
    if t > tsh:
        for k, o in enumerate(SHOES + SHIRTS):
            f = t - tsh - k * 0.18
            if f > 0: o.location = TRK_HO + Vector((-0.9 * f * (1 if k % 2 else -1), -0.5 * f, 0.6 + 3.0 * f - 4.9 * f * f)); o.rotation_euler = (f * 8, f * 5, k)
            if o.location.z < 0.1 and f > 0: o.location.z = 0.1
        for k, o in enumerate(FLIES): o.location = TRK_HO + Vector((0.4 * math.sin(t * 9 + k * 2), 0.3 * math.cos(t * 11 + k), 0.9 + 0.2 * math.sin(t * 7 + k)))
    if t > tt:
        for k, o in enumerate(SPARK):
            a_ = k * 0.39 + t * 1.5; r = 0.35 + 0.25 * ((t * 0.8 + k * 0.1) % 1.0); o.location = TRK_HO + Vector((r * math.cos(a_), r * math.sin(a_), 0.6 + 0.4 * ((t * 0.6 + k * 0.13) % 1.0)))
    a = R_('s12', 'vincenzo opens', off=-0.2); b = R_('s12', 'and there she', off=-0.2)
    camseq(lt, [(0.0, LINE(HO + Vector((1.0, -2.6, 2.1)), HO + Vector((0.5, -1.4, 1.6)), HO_WIN, TRK_HO + Vector((0.6, -0.2, 1.4)), 0.0, a, 72, 68)),
                (a, ORBIT(lambda: TRK_HO + Vector((0, -0.2, 0.9)), 2.6, -10, 18, 1.3, 70, 0.08, a, rmin=2.0)),
                (b, ORBIT(lambda: TRK_HO + Vector((0, 0, 0.55)), 1.1, 5, 20, 0.9, 62, 0.2, b, rmin=0.8))])

# ===================================================================== S13 Hotel: an hour later the police knock on his door
def s13(lt, d):
    t = S0('s13') + lt; L_hotel(); stolen()
    TRUNK.location = TRK_HO; TR_LID.rotation_euler = (math.radians(-100), 0, 0)
    tk = TP('knock'); kn = sum(max(0.0, 1 - abs(t - (tk + dt)) / 0.08) for dt in (0.0, 0.3, 0.6))
    HO_DOOR.location = HO_DOOR_P + Vector((0.04 * kn, 0, 0))
    burst = smooth((t - tk - 0.9) / 0.25); HO_DOOR.rotation_euler = (0, 0, math.radians(95 * burst))
    VINS.pose(TRK_HO + Vector((-0.9, -0.7, 0)), 60, t, armL=(110, 30, 20) if t > tk else (20, 15, 30), armR=(110, 30, 20) if t > tk else (60, 15, 40), jump=0.08 * kn)
    exseq(VINS, t, [(0, 'laugh'), (tk, 'shock'), (tk + 0.4, 'scared'), (tk + 0.9, 'scream')])
    DEALER.pose(TRK_HO + Vector((1.15, -0.2, 0)), 300, t, armL=(20, 15, 30), armR=(20, 15, 30)); exseq(DEALER, t, [(0, 'smug'), (tk + 0.2, 'shock')])
    if burst > 0:
        COP.pose(HO_DOOR_P + Vector((-0.6 - 0.8 * burst, -0.4, 0)), 290, t, armR=(95, 10, 10), armL=(30, 20, 40), walk=1.5); COP.set_expr('angry')
        COP2.pose(HO_DOOR_P + Vector((0.4 - 0.6 * burst, -1.3, 0)), 280, t, armL=(110, 25, 20), armR=(110, 25, 20)); COP2.set_expr('squint')
    a = R_('s13', 'knock', off=-0.2)
    camseq(lt, [(0.0, ORBIT(HD(VINS), 1.4, 40, 25, 0.3, 66, 0.15)),
                (a, LINE(HO_DOOR_P + Vector((-2.2, 0.6, 1.6)), HO_DOOR_P + Vector((-1.6, 0.3, 1.5)), HO_DOOR_P + Vector((0, -0.6, 1.3)), HO_DOOR_P + Vector((0, -0.7, 1.4)), a, a + 0.9, 70, 64)),
                (a + 1.0, ORBIT(lambda: (COP.headw() + VINS.headw()) * 0.5, 2.0, 10, -20, 0.3, 72, 0.1, a + 1.0))])
    shake(0.04 * kn, t, 22)

# ===================================================================== S14 Toy room: an old toy nobody touches... until your brother takes it
def s14(lt, d):
    t = S0('s14') + lt; L_toy(); stolen()
    tb = TP('until your'); tf = TP('then suddenly')
    if t < tb:
        TEDDY.location = TOYBOX + Vector((0.2, -0.1, 0.62)); TEDDY.rotation_euler = (math.radians(-20), 0, 0.3)
        for k, o in enumerate(DUSTP): o.location = TEDDY.location + Vector((0.4 * math.sin(k * 2.1), 0.3 * math.cos(k * 1.7), 0.3 + 0.5 * ((t * 0.2 + k * 0.07) % 1.0)))
        KID.pose(TY + Vector((-1.4, -0.4, 0)), 340, t, armL=(15, 20, 30), armR=(70, 20, 60), head=(0, 0, -30)); exseq(KID, t, [(0, 'happy'), (TP('nobody touches'), 'neutral')])
        BRO.pose(TY + Vector((2.7, -2.3, 0)), 300, t)
    else:
        g = smooth((t - tb - 0.2) / 0.4)
        BRO.pose(TOYBOX + Vector((-0.5, -0.9, 0)), 200 - 160 * g, t, armL=(70, 10, 20), armR=(80 + 40 * g, 10, 20), lean=8)
        exseq(BRO, t, [(tb, 'smug'), (tb + 0.5, 'laugh')])
        bpy.context.view_layer.update(); TEDDY.location = (TOYBOX + Vector((0.2, -0.1, 0.62))).lerp(BRO.handw('R') + Vector((0, 0, -0.35)), g); TEDDY.rotation_euler = (0, 0, t * 0.5)
        KID.pose(TY + Vector((-1.0, -0.8, 0)), 30, t, armL=(110, 30, 30) if t > tf else (40, 20, 40), armR=(110, 30, 30) if t > tf else (40, 20, 40), jump=0.12 * abs(math.sin(t * 9)) if t > tf else 0)
        exseq(KID, t, [(tb, 'shock'), (tb + 0.4, 'angry'), (tf, 'cry'), (TP('favorite'), 'scream')])
        if t > tf:
            for k, o in enumerate(HEARTS): f = (t * 0.8 + k * 0.17) % 1.0; o.location = TEDDY.location + Vector((0.4 * math.sin(k * 1.9), -0.2, 0.3 + 0.8 * f)); o.scale = ((0.6 + 0.6 * math.sin(f * 3.14)) * 0.08,) * 3
    a = R_('s14', 'nobody touches', off=-0.2); b = R_('s14', 'until your', off=-0.15); c_ = R_('s14', 'then suddenly', off=-0.15)
    camseq(lt, [(0.0, LINE(TOYBOX + Vector((0.4, -2.0, 1.6)), TOYBOX + Vector((0.25, -1.45, 1.3)), TOYBOX + Vector((0.2, -0.1, 0.8)), TOYBOX + Vector((0.2, -0.1, 0.75)), 0.0, a, 64, 58)),
                (a, ORBIT(HD(KID), 1.3, 330, 25, 0.3, 68, 0.15, a)),
                (b, ORBIT(lambda: (BRO.headw() + TEDDY.location) * 0.5, 1.6, 10, -25, 0.25, 70, 0.12, b)),
                (c_, ORBIT(HD(KID), 1.1, 20, 25, 0.2, 66, 0.2, c_))])

# ===================================================================== S15 Louvre today: the most famous painting on Earth (phones) -> wink
def s15(lt, d):
    t = S0('s15') + lt; L_museum(); CORNER_L.data.energy = 120
    GLASSBOX.location = MONA_WALL + Vector((0, -0.12, 0))
    pts = [(MONA_WALL.x - 3.2 + 0.8 * (k % 8) + 0.25 * (k // 8), MONA_WALL.y - 1.7 - 0.75 * (k // 8)) for k in range(30)]
    crowd_place(pts, t, lambda k, p: 180 + 8 * math.sin(k), phones=True); set_face(_crowd_head, 'happy' if int(t * 2) % 2 else 'grin')
    fl = (int(t * 12) % 5 == 0); FLASHL.data.energy = 380 if fl else 0; FLASHL.location = MONA_WALL + Vector((-0.5 + math.sin(t * 7), -2.4, 0.2))
    mona_face('wink' if t > TP('all because') + 0.25 else 'smile')
    a = R_('s15', 'all because', off=-0.2)
    camseq(lt, [(0.0, LINE(MONA_WALL + Vector((-1.5, -6.0, 1.2)), MONA_WALL + Vector((-0.5, -3.6, 0.6)), MONA_WALL, MONA_WALL, 0.0, a, 72, 64)),
                (a, LINE(MONA_WALL + Vector((0.15, -1.6, 0.1)), MONA_WALL + Vector((0.05, -0.95, 0.12)), MONA_WALL + Vector((0, 0, 0.1)), MONA_WALL + Vector((0, 0, 0.14)), a, d, 60, 52))])
    mona_close()

PLAN = [('s01', s01, 0.0), ('s02', s02, TP('you see') - 0.1), ('s03', s03, TP('but vincenzo') - 0.12), ('s04', s04, TP('so one sunday') - 0.12),
        ('s05', s05, TP('in the morning') - 0.12), ('s06', s06, TP('and threw') - 0.1), ('s07', s07, TP('nobody noticed') - 0.12), ('s08', s08, TP('then paris') - 0.12),
        ('s09', s09, TP('they arrested') - 0.12), ('s10', s10, TP('and thousands') - 0.12), ('s11', s11, TP('for two years') - 0.12), ('s12', s12, TP('then in 1913') - 0.12),
        ('s13', s13, TP('an hour later') - 0.12), ('s14', s14, TP('you see', 2) - 0.12), ('s15', s15, TP('today') - 0.12)]
for i, (n, fn, t0) in enumerate(PLAN):
    t1 = PLAN[i + 1][2] if i + 1 < len(PLAN) else END
    _SH[n] = t0; shot(n, t0, t1, fn)
