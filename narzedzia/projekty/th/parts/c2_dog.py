# ---------------------------------------------------------------- blocky Roblox-style dog (golden retriever): rig + poses
def dog(name, fur='#E0A048', s=1.0, ear=None, collar=None):
    ear = ear or darker(fur, 0.78)
    fm = mat('fur' + fur, fur, 0.75); em = mat('fur' + ear, ear, 0.75); blk = mat('dogblk', '#16161A', 0.3); wht = mat('dogwht', '#FFFFFF', 0.3)
    root = empty(name); root.scale = (s, s, s)
    body = empty(name + '_body', (0, 0, 2.1), root)
    rbox('DBody', (1.55, 3.4, 1.5), (0, 0, 0), fm, body, 0.3)
    rbox('DChest', (1.45, 0.9, 1.2), (0, -1.45, -0.25), mat('fur' + darker(fur, 1.12), darker(fur, 1.12), 0.75), body, 0.3)
    legs = {}
    for k, (x, y) in {'FL': (-0.48, -1.25), 'FR': (0.48, -1.25), 'BL': (-0.48, 1.25), 'BR': (0.48, 1.25)}.items():
        p = empty(name + '_leg' + k, (x, y, -0.35), body); rbox('DLeg', (0.55, 0.6, 1.95), (0, 0, -0.85), fm, p, 0.18)
        rbox('DPaw', (0.62, 0.78, 0.3), (0, -0.1, -1.7), mat('fur' + darker(fur, 1.15), darker(fur, 1.15), 0.75), p, 0.12); legs[k] = p
    head = empty(name + '_head', (0, -1.7, 0.6), body)
    rbox('DHead', (1.4, 1.3, 1.3), (0, -0.4, 0.4), fm, head, 0.35)
    rbox('DSnout', (0.86, 0.85, 0.52), (0, -1.3, 0.12), mat('fur' + darker(fur, 1.12), darker(fur, 1.12), 0.75), head, 0.2)
    rbox('DNose', (0.36, 0.22, 0.26), (0, -1.74, 0.3), blk, head, 0.1)
    for sx in (-1, 1):
        obj_from(SPH, 'DEye', (sx * 0.34, -1.04, 0.62), head, blk, (0.13, 0.08, 0.15))
        obj_from(SPH, 'DEyeHi', (sx * 0.34 + 0.04, -1.11, 0.68), head, wht, (0.04, 0.02, 0.045))
        obj_from(SPH, 'DBrow', (sx * 0.34, -1.06, 0.84), head, mat('fur' + darker(fur, 0.7), darker(fur, 0.7), 0.8), (0.14, 0.05, 0.04))
    jaw = empty(name + '_jaw', (0, -0.9, -0.16), head)
    rbox('DJaw', (0.8, 0.8, 0.2), (0, -0.38, 0), mat('fur' + darker(fur, 1.12), darker(fur, 1.12), 0.75), jaw, 0.08)
    rbox('DMouth', (0.7, 0.72, 0.06), (0, -0.36, 0.11), mat('mouthd', '#5A1A1E', 0.6), jaw, 0.02)
    tng = rbox('DTongue', (0.38, 0.6, 0.08), (0, -0.48, 0.16), mat('tongue', '#E8607A', 0.5), jaw, 0.04)
    ears = {}
    for sx, k in ((-1, 'L'), (1, 'R')):
        p = empty(name + '_ear' + k, (sx * 0.72, -0.4, 0.88), head); rbox('DEar', (0.24, 0.7, 1.05), (sx * 0.06, 0, -0.45), em, p, 0.1); ears[k] = p
    tail = empty(name + '_tail', (0, 1.65, 0.45), body)
    rbox('DTail', (0.34, 0.34, 1.6), (0, 0, 0.75), fm, tail, 0.15)
    col = None
    if collar:
        col = rbox('DCollar', (1.5, 0.36, 1.38), (0, 0.12, 0.05), mat('collar' + collar, collar, 0.4), head, 0.12)
        obj_from(SPH, 'DTag', (0, -0.1, -0.68), head, mat('mgoldb', '#E8B830', 0.3, metal=0.8), (0.16, 0.05, 0.16))
    return {'root': root, 'body': body, 'legs': legs, 'head': head, 'jaw': jaw, 'ears': ears, 'tail': tail, 's': s, 'name': name, 'tongue': tng}
def _rx(v, a):   # rotate vector about X by a (rad)
    c, s_ = math.cos(a), math.sin(a); return Vector((v[0], v[1] * c - v[2] * s_, v[1] * s_ + v[2] * c))
def dpose(dg, pos, heading=0.0, mode='stand', t=0.0, jaw=0.0, wag=1.0, tilt=0.0, look=0.0, speed=1.0, ears=0.0, tongue=True, legs=None):
    """heading 0 = facing -Y. mode: stand | walk | run | sit | up (on hind legs) | lie | beg. jaw in degrees (open)."""
    dg['root'].location = Vector(pos); dg['root'].rotation_euler = (0, 0, heading)
    pitch = {'stand': 0, 'walk': 0, 'run': 0, 'sit': 38, 'up': 74, 'lie': 0, 'beg': 74}[mode]
    a = -math.radians(pitch); bz = 2.1
    if mode in ('sit', 'up', 'beg'):
        rear = _rx(Vector((0, 1.25, -0.35)), a); bz = 0.25 + 0.3 - rear.z + (0.0 if mode == 'sit' else 0.0)
        if mode in ('up', 'beg'): bz = 2.0 - rear.z
    if mode == 'lie': bz = 0.95
    dg['body'].location = (0, 0, bz); dg['body'].rotation_euler = (a, 0, 0)
    L = dg['legs']; sw = 0.0
    if mode in ('walk', 'run'):
        amp = 34 if mode == 'walk' else 55; f = (2.2 if mode == 'walk' else 3.6) * speed; sw = math.sin(2 * math.pi * f * t)
        L['FL'].rotation_euler = (math.radians(amp * sw), 0, 0); L['BR'].rotation_euler = (math.radians(amp * sw), 0, 0)
        L['FR'].rotation_euler = (math.radians(-amp * sw), 0, 0); L['BL'].rotation_euler = (math.radians(-amp * sw), 0, 0)
        if mode == 'run': dg['body'].location = (0, 0, bz + 0.25 * abs(math.sin(2 * math.pi * f * t)))
    elif mode == 'sit':
        for k in ('FL', 'FR'): L[k].rotation_euler = (-a, 0, 0)
        for k in ('BL', 'BR'): L[k].rotation_euler = (math.radians(-80), 0, 0)
    elif mode in ('up', 'beg'):
        for k in ('BL', 'BR'): L[k].rotation_euler = (-a, 0, 0)
        for k in ('FL', 'FR'): L[k].rotation_euler = (math.radians(29 if mode == 'beg' else -16), 0, 0)
    elif mode == 'lie':
        for k in ('FL', 'FR'): L[k].rotation_euler = (math.radians(-84), 0, 0)
        for k in ('BL', 'BR'): L[k].rotation_euler = (math.radians(84), 0, 0)
    else:
        for k in L: L[k].rotation_euler = (0, 0, 0)
    if legs:
        for k, v in legs.items(): L[k].rotation_euler = (math.radians(v), 0, 0)
    dg['head'].rotation_euler = (-a * 0.85 + math.radians(tilt), 0, look)
    dg['jaw'].rotation_euler = (math.radians(jaw), 0, 0)
    dg['tongue'].hide_render = not (tongue and jaw > 6)
    for sx, k in ((-1, 'L'), (1, 'R')): dg['ears']['L' if sx < 0 else 'R'].rotation_euler = (0, math.radians(-sx * ears), 0)
    dg['tail'].rotation_euler = (math.radians(-35) + (a if mode in ('up', 'beg', 'sit') else 0) * -0.3, math.radians(35 * wag * math.sin(t * 19)), 0)
def dhead(dg):
    bpy.context.view_layer.update(); return dg['head'].matrix_world @ Vector((0, -0.6, 0.4))
def crawl(k, p, h=0.0, t=0.0, face=None, speed=0.0, tilt=-95, look=0.0, scratch=0.0):
    """kid on all fours (Rex): torso horizontal, limbs down, head up. p = torso centre on the ground (head ~1.7 ahead)"""
    c = math.sin(2 * math.pi * 2.6 * t) if speed else 0.0; s_ = k['s']
    p = Vector(p) - Vector((math.sin(h), -math.cos(h), 0)) * 3.0 * s_
    pose(k, p + Vector((0, 0, 2.0 * s_)), heading=h, lean=90, legL=-90 + 30 * c, legR=-90 - 30 * c, armL=-90 - 30 * c, armR=-90 + 30 * c, tilt=tilt, look=look)
    if scratch: k['hp']['R'].rotation_euler = (math.radians(-90 - 75 + 12 * math.sin(t * 40)), 0, math.radians(-25))
    if face: set_face(k, face)
