
# ---------------------------------------------------------------- characters: R6 blocky rigs (RAINBOW: sharp bevels, cylinder head, big decal faces, 2D shirts)
SKIN = '#F3E3C6'
def darker(h, f):
    c = [int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]; return '#%02X%02X%02X' % tuple(min(255, int(x * f)) for x in c)
WHITE = mat('white', '#F2F2F2', 0.55)
def hair_mat(hexc):
    nm = 'hair' + hexc
    if nm in MATS: return MATS[nm]
    m = bpy.data.materials.new(nm); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    wv = nt.nodes.new('ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'Z'; wv.inputs['Scale'].default_value = 3.5
    wv.inputs['Distortion'].default_value = 2.0; wv.inputs['Detail'].default_value = 1.5
    tc_ = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc_.outputs['Object'], wv.inputs['Vector'])
    rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = lin(darker(hexc, 0.86)); rp.color_ramp.elements[1].color = lin(hexc)
    nt.links.new(wv.outputs['Fac'], rp.inputs['Fac']); nt.links.new(rp.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.5; MATS[nm] = m; return m
def strand(nm, parent, m, base, w, d, L, rx, ry, rz=0.0):
    """a hair strand: flat pyramid from base point, pointing along its local +Z after rotation"""
    return obj_from(SPIKE, nm, base, parent, m, (w, d, L), (math.radians(rx), math.radians(ry), math.radians(rz)))
HZ = 0.66    # head centre above the neck pivot
def hair_swoop(neck, hm, top=1.0):
    obj_from(HEAD, 'HairCap', (0, 0.07, HZ + 0.44), neck, hm, (1.08, 1.06, 0.44 * top))
    rbox('HairBack', (1.26, 0.36, 0.95), (0, 0.5, HZ + 0.12), hm, neck, 0.12)
    for i in range(8):        # fringe: flat strands sweeping to screen-right over the forehead
        x = -0.52 + i * 0.15
        strand('Fringe', neck, hm, (x, -0.48, HZ + 0.7), 0.4, 0.14, 0.5, 128 - 3 * i, -58 + 3 * i, 0)
    obj_from(SPH, 'Dome', (0.04, 0.06, HZ + 0.56), neck, hm, (0.76, 0.74, 0.36))
    for i in range(5):        # a few chunky strands lying back on the dome (strand look, rounded silhouette)
        strand('Top', neck, hm, (-0.44 + i * 0.22, -0.36, HZ + 0.84), 0.36, 0.14, 0.62, -84, 10 * (2 - i), 0)
    for sx in (-1, 1):
        for j in range(3): strand('Side', neck, hm, (sx * 0.6, -0.3 + 0.3 * j, HZ + 0.5), 0.24, 0.24, 0.36, 180, sx * 12, 0)
def hair_curly(neck, hm):
    obj_from(HEAD, 'HairCap', (0, 0.06, HZ + 0.44), neck, hm, (1.08, 1.06, 0.4))
    rbox('HairBack', (1.26, 0.36, 0.9), (0, 0.5, HZ + 0.14), hm, neck, 0.1)
    rr = random.Random(5)
    for i in range(30):
        a = rr.uniform(0, 2 * math.pi); rad = rr.uniform(0.2, 0.62); x = rad * math.cos(a); y = 0.05 + rad * math.sin(a) * 0.95
        z = HZ + 0.62 + 0.12 * (1 - rad) + rr.uniform(-0.04, 0.06)
        obj_from(SPH, 'Curl', (x, y, z), neck, hm, (0.17, 0.17, 0.15))
    for i in range(8): obj_from(SPH, 'Curl', (-0.52 + i * 0.15, -0.56, HZ + 0.6 + 0.03 * (i % 2)), neck, hm, (0.12, 0.1, 0.11))
def hair_waves(neck, hm, bow=None):
    obj_from(HEAD, 'HairCap', (0, 0.06, HZ + 0.42), neck, hm, (1.09, 1.07, 0.44))
    for i in range(6): strand('Bang', neck, hm, (-0.45 + i * 0.18, -0.52, HZ + 0.64), 0.3, 0.14, 0.34, 162, -30 + 12 * i, 0)
    for sx in (-1, 1):          # long waves down to the shoulders: volume block + tapered strands
        rbox('WaveVol', (0.3, 1.0, 1.2), (sx * 0.62, 0.02, HZ - 0.1), hm, neck, 0.12)
        for j in range(4):
            strand('Wave', neck, hm, (sx * 0.66, -0.4 + 0.28 * j, HZ + 0.5), 0.34, 0.3, 1.55 - 0.05 * j, 180, sx * (6 + 4 * (j % 2)), 0)
    rbox('BackVol', (1.3, 0.34, 1.3), (0, 0.52, HZ - 0.12), hm, neck, 0.12)
    for i in range(5): strand('BackWave', neck, hm, (-0.5 + i * 0.25, 0.58, HZ + 0.5), 0.36, 0.3, 1.75, 186, 0, 0)
    if bow:
        bm = mat('bow' + bow, bow, 0.45)
        for sx in (-1, 1): strand('Bow', neck, bm, (0.38, -0.1, HZ + 0.78), 0.34, 0.16, 0.32, 0, sx * 70, 0)
        obj_from(SPH, 'BowKnot', (0.38, -0.1, HZ + 0.78), neck, bm, (0.1, 0.1, 0.1))
def hair_bun(neck, hm):
    obj_from(HEAD, 'HairCap', (0, 0.06, HZ + 0.44), neck, hm, (1.08, 1.06, 0.4))
    rbox('HairBack', (1.26, 0.36, 0.95), (0, 0.5, HZ + 0.12), hm, neck, 0.12)
    for i in range(6): strand('Part', neck, hm, (-0.42 + i * 0.17, -0.5, HZ + 0.64), 0.3, 0.14, 0.3, 150, -40 + 16 * i, 0)
    obj_from(SPH, 'Bun', (0, 0.15, HZ + 0.98), neck, hm, (0.34, 0.34, 0.3))
def hair_bob(neck, hm):
    obj_from(HEAD, 'HairCap', (0, 0.06, HZ + 0.44), neck, hm, (1.1, 1.08, 0.44))
    for i in range(7): strand('Bang', neck, hm, (-0.5 + i * 0.165, -0.52, HZ + 0.64), 0.28, 0.14, 0.32, 172, -6 + 2 * i, 0)
    for sx in (-1, 1):
        for j in range(4): rbox('Strand', (0.24, 0.28, 0.9), (sx * 0.68, -0.38 + 0.28 * j, HZ + 0.12), hm, neck, 0.08, rot=(0, math.radians(sx * 5), 0))
    rbox('BobBack', (1.36, 0.34, 0.95), (0, 0.52, HZ + 0.1), hm, neck, 0.1)
def glasses(neck, col='#2A2A30'):
    gm = mat('gframe' + col, col, 0.35)
    for gx in (-0.27, 0.27):
        rbox('LensT', (0.4, 0.05, 0.05), (gx, -0.665, HZ + 0.2), gm, neck, 0.02); rbox('LensB', (0.4, 0.05, 0.05), (gx, -0.665, HZ - 0.05), gm, neck, 0.02)
        for e in (-0.18, 0.18): rbox('LensS', (0.05, 0.05, 0.3), (gx + e, -0.665, HZ + 0.075), gm, neck, 0.02)
    rbox('Bridge', (0.16, 0.05, 0.04), (0, -0.665, HZ + 0.14), gm, neck, 0.02)
def beard_long(neck, hm):
    hm = mat('beardm', '#E2E2E6', 0.7)
    for i in range(9):
        x = -0.46 + i * 0.115
        strand('Beard', neck, hm, (x, -0.6, HZ - 0.28), 0.3, 0.2, 1.05 - 0.35 * abs(x), 180, -12 * x, 0)
    rbox('BeardJaw', (1.2, 0.3, 0.42), (0, -0.48, HZ - 0.38), hm, neck, 0.1)
    for sx in (-1, 1): rbox('Stache', (0.36, 0.1, 0.12), (sx * 0.17, -0.665, HZ - 0.12), hm, neck, 0.05, rot=(0, math.radians(sx * -14), 0))
def kid(name, shirt, pants, s=1.0, hair='swoop', hairc='#5A3A22', front=None, sleeve=1.0, shoes='#F2F2F2', skin=None, hat=None, extra=()):
    root = empty(name); root.scale = (s, s, s)
    hip = empty(name + '_hip', (0, 0, 2), root)
    sm_ = mat('shirt' + shirt, shirt, 0.55); pm = mat('pants' + pants, pants, 0.6); km = mat('skin' + (skin or SKIN), skin or SKIN, 0.5)
    rbox('Torso', (2, 1, 2), (0, 0, 1), sm_, hip, 0.05)
    if front: tex_plane('Front', 2.0, 2.0, tex_mat('front_' + front, 'shirt_%s.png' % front, 0.55, alpha=True), (0, -0.505, 1.0), parent=hip)
    neck = empty(name + '_neck', (0, 0, 2), hip)
    obj_from(HEAD, 'Head', (0, 0, HZ), neck, km)
    dec = obj_from(DECAL, 'Face', (0, 0, HZ), neck, FACE_MATS['neutral'])
    sh = {}
    for sx, k in ((-1.5, 'L'), (1.5, 'R')):
        p = empty(name + '_sh' + k, (sx, 0, 1.6), hip)
        ls = 1.6 * sleeve
        rbox('Sleeve', (1.0, 1.0, ls), (0, 0, 0.4 - ls / 2), sm_, p, 0.05)
        rbox('Hand', (0.98, 0.98, 2.0 - ls), (0, 0, 0.4 - ls - (2.0 - ls) / 2), km, p, 0.05); sh[k] = p
    hp_ = {}
    for hx, k in ((-0.5, 'L'), (0.5, 'R')):
        p = empty(name + '_hp' + k, (hx, 0, 0), hip); rbox('Leg', (1.0, 1.0, 1.74), (0, 0, -0.87), pm, p, 0.05)
        rbox('Shoe', (1.0, 1.04, 0.26), (0, -0.02, -1.87), mat('shoe' + shoes, shoes, 0.5), p, 0.05); hp_[k] = p
    hm = hair_mat(hairc)
    if hair == 'swoop': hair_swoop(neck, hm)
    elif hair == 'curly': hair_curly(neck, hm)
    elif hair == 'waves': hair_waves(neck, hm, bow='#FF6FAE' if 'bow' in extra else None)
    elif hair == 'bun': hair_bun(neck, hm)
    elif hair == 'bob': hair_bob(neck, hm)
    if 'glasses' in extra: glasses(neck)
    if 'beard' in extra: beard_long(neck, hm)
    if 'shades' in extra:
        sm2 = mat('shades', '#141418', 0.15)
        for gx in (-0.27, 0.27): rbox('Shade', (0.44, 0.06, 0.26), (gx, -0.66, HZ + 0.1), sm2, neck, 0.06)
        rbox('ShBr', (0.2, 0.06, 0.06), (0, -0.66, HZ + 0.17), sm2, neck, 0.02)
    if 'stache' in extra:
        sm3 = mat('stache', '#8A8A90', 0.7)
        for sx in (-1, 1): rbox('Stache', (0.34, 0.1, 0.12), (sx * 0.17, -0.665, HZ - 0.1), sm3, neck, 0.05, rot=(0, math.radians(sx * -14), 0))
    if 'phones' in extra:
        pmh = mat('phones', '#1E1E24', 0.4)
        rbox('PhBand', (1.5, 0.22, 0.16), (0, 0.15, 0.08), pmh, neck, 0.06)
        for sx in (-1, 1): rbox('PhCup', (0.22, 0.4, 0.4), (sx * 0.72, -0.05, 0.12), pmh, neck, 0.08)
    if 'antenna' in extra:
        am = mat('antenna', '#2F9A3A', 0.5)
        for sx in (-1, 1):
            rbox('Ant', (0.08, 0.08, 0.6), (sx * 0.3, 0, HZ + 0.9), am, neck, 0.03, rot=(0, math.radians(sx * 20), 0))
            obj_from(SPH, 'AntBall', (sx * 0.42, 0, HZ + 1.2), neck, mat('antball', '#E8F04A', 0.4), (0.13, 0.13, 0.13))
    cap = None
    if hat == 'cap':
        cap = empty(name + '_cap', (0, 0, HZ + 0.5), neck)
        obj_from(HEAD, 'CapCrown', (0, 0.03, 0.05), cap, mat('capw', '#F4F4F4', 0.5), (1.08, 1.06, 0.36)); rbox('Brim', (1.0, 0.6, 0.08), (0, -0.78, -0.05), mat('capr', '#D9262E', 0.5), cap, 0.03)
    elif hat == 'nightcap':
        cap = empty(name + '_cap', (0, 0, HZ + 0.5), neck); rm = mat('santared', '#D52A2E', 0.6)
        rbox('NCBand', (1.32, 1.32, 0.28), (0, 0, 0.0), mat('fur', '#FAFAFA', 0.9), cap, 0.1)
        strand('NCCone', cap, rm, (0, 0.05, 0.1), 1.2, 1.2, 1.3, -40, 0, 0)
        obj_from(SPH, 'Pom', (0, 0.88, 0.95), cap, mat('fur', '#FAFAFA', 0.9), (0.22, 0.22, 0.22))
    elif hat == 'top':
        cap = empty(name + '_cap', (0, 0, HZ + 0.5), neck); bk = mat('tophat', '#141418', 0.4)
        obj_from(CYL, 'TBrim', (0, 0, 0.05), cap, bk, (0.95, 0.95, 0.08)); obj_from(CYL, 'TCrown', (0, 0, 0.75), cap, bk, (0.62, 0.62, 1.35))
        obj_from(CYL, 'TBand', (0, 0, 0.25), cap, mat('mgoldb', '#E8B830', 0.3, metal=0.8), (0.64, 0.64, 0.22))
    elif hat == 'grad':
        cap = empty(name + '_cap', (0, 0, HZ + 0.52), neck); bk = mat('gradblk', '#1C1C22', 0.5)
        obj_from(HEAD, 'GCrown', (0, 0, 0.0), cap, bk, (1.06, 1.06, 0.3)); rbox('GBoard', (1.7, 1.7, 0.08), (0, 0, 0.2), bk, cap, 0.02, rot=(0, 0, math.radians(8)))
        rbox('Tassel', (0.06, 0.06, 0.6), (0.7, -0.5, -0.05), mat('gold', '#F2C12E', 0.35), cap, 0.02)
    return {'root': root, 'hip': hip, 'neck': neck, 'face': dec, 'sh': sh, 'hp': hp_, 'cap': cap, 's': s, 'name': name}
def set_face(k, name): setm(k['face'], FACE_MATS[name])
def pose(k, pos, heading=0.0, armL=0.0, armR=0.0, legL=0.0, legR=0.0, lean=0.0, look=0.0, tilt=0.0, sideL=0.0, sideR=0.0, roll=0.0, twL=0.0, twR=0.0):
    """heading: radians, 0 = facing -Y. arm angles in degrees (negative = forward/up)."""
    k['root'].location = pos; k['root'].rotation_euler = (math.radians(lean), 0, heading)
    k['hp']['L'].rotation_euler = (math.radians(legL), 0, 0); k['hp']['R'].rotation_euler = (math.radians(legR), 0, 0)
    k['sh']['L'].rotation_euler = (math.radians(armL), math.radians(sideL), math.radians(twL)); k['sh']['R'].rotation_euler = (math.radians(armR), math.radians(-sideR), math.radians(twR))
    k['neck'].rotation_euler = (math.radians(tilt), math.radians(roll), look)
