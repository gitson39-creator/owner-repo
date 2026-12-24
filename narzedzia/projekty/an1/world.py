# ===================================================================== AN1 THE TEMPTATION — world (sets) + cast
RND = random.Random(11)
# ---------------------------------------------------------------- sky (world shader): 3-stop gradient on view direction + sun glow
_w = bpy.data.worlds.new('W'); SC.world = _w; _w.use_nodes = True; _nt = _w.node_tree; _nt.nodes.clear()
_tc = _nt.nodes.new('ShaderNodeTexCoord'); _sep = _nt.nodes.new('ShaderNodeSeparateXYZ'); _nt.links.new(_tc.outputs['Generated'], _sep.inputs[0])
_mr = _nt.nodes.new('ShaderNodeMapRange'); _mr.inputs['From Min'].default_value = -0.05; _mr.inputs['From Max'].default_value = 0.75; _nt.links.new(_sep.outputs['Z'], _mr.inputs['Value'])
_ramp = _nt.nodes.new('ShaderNodeValToRGB'); _nt.links.new(_mr.outputs['Result'], _ramp.inputs['Fac'])
_e2 = _ramp.color_ramp.elements.new(0.35)
_bg = _nt.nodes.new('ShaderNodeBackground'); _nt.links.new(_ramp.outputs['Color'], _bg.inputs['Color'])
_lp = _nt.nodes.new('ShaderNodeLightPath'); _amb = _nt.nodes.new('ShaderNodeBackground'); _mxw = _nt.nodes.new('ShaderNodeMixShader')
_amb.inputs['Color'].default_value = (1, 1, 1, 1)
_nt.links.new(_lp.outputs['Is Camera Ray'], _mxw.inputs['Fac']); _nt.links.new(_amb.outputs[0], _mxw.inputs[1]); _nt.links.new(_bg.outputs[0], _mxw.inputs[2])
_out = _nt.nodes.new('ShaderNodeOutputWorld'); _nt.links.new(_mxw.outputs[0], _out.inputs[0])
_sund = bpy.data.lights.new('Sun', 'SUN'); _sund.angle = math.radians(1.0)
SUN = bpy.data.objects.new('Sun', _sund); link(SUN)
def sky(hor, mid, zen, sun_e=3.0, sun_col='#FFE0C0', elev=20, az=0, amb=0.25):
    _ramp.color_ramp.elements[0].color = lin(hor); _e2.color = lin(mid); _ramp.color_ramp.elements[2].color = lin(zen)
    _amb.inputs['Strength'].default_value = amb; _bg.inputs['Strength'].default_value = 1.0
    _sund.energy = sun_e; _sund.color = lin(sun_col)[:3]
    SUN.rotation_euler = (math.radians(90 - elev), 0, math.radians(az))
SKIES = {
    'dusk': ('#FFB070', '#E8708A', '#5A3A8E', 3.2, '#FFC890', 14, 160, 0.22),
    'dusk2': ('#FF9A5A', '#D8607E', '#3E2A78', 3.0, '#FFB880', 10, 160, 0.2),
    'day': ('#FFE6B8', '#8AC8F0', '#2A78D8', 3.6, '#FFF0D8', 50, 30, 0.3),
    'night': ('#3A3A8A', '#24206A', '#0E0C34', 1.2, '#A8B8FF', 40, 200, 0.18),
    'twilight': ('#F8A878', '#7A6AC0', '#1E2A6A', 2.6, '#FFC8A0', 8, -20, 0.22),
    'gold': ('#FFD890', '#FF9A6A', '#7A4AA8', 3.4, '#FFD8A0', 12, 180, 0.24),
    'dawn': ('#FFE8B0', '#FFB8A0', '#7AA8E8', 3.4, '#FFF0C8', 16, 20, 0.28),
}
def set_sky(k): sky(*SKIES[k][:3], sun_e=SKIES[k][3], sun_col=SKIES[k][4], elev=SKIES[k][5], az=SKIES[k][6], amb=SKIES[k][7])

SETS = {}
def setgroup(name):
    g = empty('SET_' + name); SETS[name] = g; return g
def show_set(name):
    for k, g in SETS.items():
        h = k != name
        for o in [g] + list(g.children_recursive): o.hide_render = h

def card(name, path, w, h, loc, parent, yaw=0, strength=1.0, tint=None, alpha=None):
    m = flat(name + '_m', tint, strength, alpha, tex=path)
    o = plane(name, w, h, loc, m, parent, (90, 0, yaw)); return o
def face_to(o, p):
    bpy.context.view_layer.update(); d = Vector(p) - o.matrix_world.translation; o.rotation_euler = (0, 0, math.atan2(d.x, -d.y))

# ================================================================= DESERT (x=0)
DES = setgroup('DES')
def fz_des(x, y):
    r = math.hypot(x, y); k = smooth((r - 10) / 40)
    return k * (2.2 * math.sin(x * 0.045 + 1.3) * math.cos(y * 0.038) + 3.5 * math.sin(x * 0.012 + 2) * math.sin(y * 0.015 + 0.5)) + 0.25 * math.sin(x * 0.4) * math.sin(y * 0.33) * smooth(r / 6)
SANDM = toon('sand', tex=TX + 'sand.png', rep=(1, 1), shade='#C0789A')
grid('desert', 900, 900, 140, SANDM, (0, 0, 0), fz_des, DES)
ROCKM = toon('rockm', tex=TX + 'rock.png', box=0.08, shade='#9A5A8A')
ROCKF = toon('rockfar', '#C08AA8', '#8A5A98'); ROCKFF = toon('rockfar2', '#D6A6C0', '#A87AB0')
# Jesus' rock (sits on it) + scattered rocks + stones
JR = rock('jrock', 0.75, (0, 0.25, 0.1), ROCKM, RND, 0.62, DES, ink=0.02)
for i in range(70):
    a = RND.uniform(0, 6.28); r = RND.uniform(4, 70); x, y = math.cos(a) * r, math.sin(a) * r
    if abs(x) < 6 and -34 < y < 3: continue
    rock('r%d' % i, RND.uniform(0.3, 2.6) * (1 + r / 60), (x, y, fz_des(x, y) - 0.2), ROCKM, RND, RND.uniform(0.4, 0.9), DES, ink=0.03)
# rock formations / mesas (mid + far, aerial perspective by colour)
def mesa(name, loc, r, h, m, parent):
    prof = [(r, -2), (r * 0.98, h * 0.15), (r * 0.82, h * 0.45), (r * 0.78, h * 0.8), (r * 0.7, h * 0.97), (r * 0.6, h)]
    o = lathe(name, prof, 20, m, parent); o.location = loc; o.scale = (1, RND.uniform(0.6, 1.0), 1); lump(o, r * 0.12, r * 0.15); return o
for i in range(9):
    a = math.radians(RND.uniform(30, 150)); r = RND.uniform(90, 140); mesa('mesa%d' % i, (math.cos(a) * r, math.sin(a) * r, 0), RND.uniform(10, 22), RND.uniform(14, 30), ROCKM, DES)
for i in range(14):
    a = math.radians(RND.uniform(0, 360)); r = RND.uniform(220, 320); mesa('mesaf%d' % i, (math.cos(a) * r, math.sin(a) * r, 0), RND.uniform(25, 45), RND.uniform(25, 55), ROCKF, DES)
for i in range(16):
    a = math.radians(RND.uniform(0, 360)); r = RND.uniform(380, 430); mesa('mesaff%d' % i, (math.cos(a) * r, math.sin(a) * r, 0), RND.uniform(40, 70), RND.uniform(30, 70), ROCKFF, DES)
# dry shrubs: little ink-stroke bushes (thin cones)
SHRUBM = toon('shrub', '#7A6A3A', '#4A3A3A')
for i in range(60):
    a = RND.uniform(0, 6.28); r = RND.uniform(3, 50); x, y = math.cos(a) * r, math.sin(a) * r
    if abs(x) < 4 and -12 < y < 1.5: continue
    b = empty('shrub%d' % i, (x, y, fz_des(x, y) - 0.05), DES)
    for k in range(6): cone('sb', 0.025, RND.uniform(0.3, 0.8), (0, 0, 0), SHRUBM, b, 0.002, 5, (RND.uniform(-50, 50), RND.uniform(-50, 50), 0))
# stones at Jesus' feet (round, bread-like) + one in Satan's hand later
STONEM = toon('stone', '#D8B088', '#A87A8A'); BREADM = toon('bread', tex=TX + 'bread.png', shade='#A85A5A')
STONES = []
for i, (x, y) in enumerate([(-0.9, -0.9), (-0.4, -1.4), (0.5, -1.1), (1.0, -0.6), (0.1, -1.8), (-1.3, -0.3), (1.4, -1.5)]):
    s = ball('stone%d' % i, 0.16, (x, y, fz_des(x, y) + 0.08), STONEM, (1.25, 1.0, 0.6), DES); s.rotation_euler = (0, 0, RND.uniform(0, 3)); add_ink(s, 0.012, '#3A1A2A'); STONES.append(s)
HSTONE = ball('hstone', 0.13, (0, 0, -500), STONEM, (1.25, 1.0, 0.65)); add_ink(HSTONE, 0.01, '#3A1A2A')
HBREAD = ball('hbread', 0.15, (0, 0, -500), BREADM, (1.35, 0.95, 0.7)); add_ink(HBREAD, 0.01, '#3A1A2A')
# sky cards: clouds ring + sun
DCLOUDS = []
for i in range(14):
    a = math.radians(-60 + i * 26 + RND.uniform(-8, 8)); r = 520
    c = card('dcl%d' % i, TX + 'cloud_dusk%d.png' % (i % 3), RND.uniform(160, 280), RND.uniform(70, 120), (math.cos(a) * r, math.sin(a) * r, RND.uniform(40, 150)), DES)
    face_to(c, (0, 0, 40)); DCLOUDS.append(c)
SUNM = flat('sundisc', '#FFF2C8', 3.0); GLOWM = flat('sunglow', '#FFB070', 1.6, 0.85, tex=TX + 'glow.png')
SUNO = empty('sun_o', (0, 560, 30), DES)
_sd = plane('sun_disc', 46, 46, (0, 0, 0), flat('sundisc_t', '#FFF4D0', 3.0, None, tex=TX + 'glow.png'), SUNO, (90, 0, 0))
_sg = plane('sun_glow', 240, 240, (0, 2, 0), GLOWM, SUNO, (90, 0, 0))
STARS = card('stars', TX + 'stars.png', 1400, 700, (0, 600, 250), DES, strength=1.0)
STARS.hide_render = True
# dust motes (glowing specks drifting in the wind)
MOTEM = flat('mote', '#FFE8C0', 2.2)
MOTES = [ball('mote%d' % i, 0.012, (0, 0, -500), MOTEM, seg=6) for i in range(70)]
MOTE_P = [(RND.uniform(-6, 6), RND.uniform(-8, 3), RND.uniform(0.1, 3.5), RND.uniform(0, 6.28)) for _ in MOTES]
def motes(t, center, k=1.0):
    for o, (x, y, z, p) in zip(MOTES, MOTE_P):
        xx = ((x + t * 0.9 * k + 6) % 12) - 6
        o.location = Vector(center) + V(xx, y, z + 0.15 * math.sin(t * 1.3 + p))
def motes_off():
    for o in MOTES: o.location = (0, 0, -500)
# light shaft (the Spirit / angels): additive cone
RAYM = flat('ray', '#FFF4D0', 1.6, 0.18, blend=True)
RAY = cone('ray', 3.5, 60, (0, -500, 0), RAYM, None, 0.6, 32, (180, 0, 0)); RAY.hide_render = True
RAYS2 = card('rays2', TX + 'rays.png', 18, 36, (0, -500, 0), None, strength=1.4)
# dove (the Spirit): body + flapping wings
DOVEM = toon('dove', '#FFFFFF', '#C8C8F0')
DOVE = empty('dove', (0, -500, 0))
ball('dbody', 0.12, (0, 0, 0), DOVEM, (0.8, 1.6, 0.8), DOVE); ball('dhead', 0.07, (0, -0.2, 0.06), DOVEM, parent=DOVE)
DWING = []
for sx in (-1, 1):
    pv = empty('dwp', (sx * 0.06, 0, 0.03), DOVE); w = ball('dwing', 0.2, (sx * 0.2, 0.02, 0), DOVEM, (1.0, 0.45, 0.08), pv); DWING.append((pv, sx))
for o in DOVE.children_recursive:
    if o.type == 'MESH': add_ink(o, 0.008)
def dove(t, pos, yaw=0):
    DOVE.location = Vector(pos); DOVE.rotation_euler = (0, 0, math.radians(yaw))
    for pv, sx in DWING: pv.rotation_euler = (0, math.radians(sx * 40 * math.sin(t * 14)), 0)
# dark smoke puffs (Satan arrives / vanishes)
SMOKEM = [flat('smoke%d' % i, '#2A1238', 1.0, 0.0, blend=True) for i in range(4)]
SMOKE = [ball('smk%d' % i, 0.3, (0, 0, -500), SMOKEM[i % 4], seg=12) for i in range(36)]
SMOKE_P = [(RND.uniform(-1, 1), RND.uniform(-1, 1), RND.uniform(0, 2.2), RND.uniform(0.6, 1.4)) for _ in SMOKE]
def smoke(center, k, spread=1.0, alpha=0.8):
    """k 0..1 puff grows and fades"""
    for o, (x, y, z, s) in zip(SMOKE, SMOKE_P):
        o.location = Vector(center) + V(x * (0.3 + 1.6 * k) * spread, y * (0.3 + 1.6 * k) * spread, z * (0.6 + 0.7 * k) + k * 0.8)
        r = s * (0.25 + 0.9 * k) * spread; o.scale = (r, r, r)
    for m in SMOKEM: set_alpha(m, alpha * (1 - k) ** 1.3 if k > 0 else 0.0)
def smoke_off():
    for o in SMOKE: o.location = (0, 0, -500)
# sparkles (kingdoms, angels)
SPKM = flat('spark', '#FFE6A0', 4.0)
SPARKS = [ball('spk%d' % i, 0.05, (0, 0, -500), SPKM, seg=6) for i in range(60)]
SPK_P = [(RND.uniform(-1, 1), RND.uniform(-1, 1), RND.uniform(0, 1), RND.uniform(0, 6.28)) for _ in SPARKS]
def sparks(center, size, t, r=0.05, rise=0.0):
    for o, (x, y, z, p) in zip(SPARKS, SPK_P):
        tw = 0.5 + 0.5 * math.sin(t * 6 + p * 3)
        o.location = Vector(center) + V(x * size[0], y * size[1], ((z + rise * t) % 1.0) * size[2])
        s = r * (0.3 + tw); o.scale = (s, s, s)
def sparks_off():
    for o in SPARKS: o.location = (0, 0, -500)

# ================================================================= HOLY CITY + TEMPLE PINNACLE (x=1000)
TX0 = 1000.0
TEM = setgroup('TEM')
LIME = toon('lime', tex=TX + 'limestone.png', box=0.12, shade='#A87A90'); LIME2 = toon('lime2', tex=TX + 'limestone.png', box=0.25, shade='#9A7090')
HOUSE = toon('house', tex=TX + 'house_lit.png', box=0.2, shade='#8E6A8A'); ROOF = toon('roof', '#D8B890', '#8A6A80')
GOLDM = toon('gold', '#F2C040', '#B8704A', hi='#FFF2B0'); DOMEM = toon('dome', '#F2C040', '#A86A4A', hi='#FFF6C8')
grid('cityground', 1200, 1200, 20, toon('cground', '#C8A888', '#7A5A7A'), (TX0, 0, 0), None, TEM)
# temple platform (Herodian), sanctuary, porticoes, pinnacle (south-east corner tower)
PLAT = rbox('plat', (70, 60, 18), (TX0, 30, 9), LIME, TEM)
rbox('sanct', (16, 26, 22), (TX0 - 4, 38, 18 + 11), LIME2, TEM); rbox('sanct_top', (17, 27, 1.2), (TX0 - 4, 38, 40.6), GOLDM, TEM)
rbox('porch', (26, 4, 26), (TX0 - 4, 24, 18 + 13), LIME2, TEM); rbox('porch_g', (10, 4.4, 14), (TX0 - 4, 23.8, 18 + 7), toon('porchd', '#6A3A2A', '#3A2030'), TEM)
for i in range(14):
    cone('col%d' % i, 0.7, 7, (TX0 - 34 + i * 5, 1.2, 18), LIME2, TEM, 0.6, 10)
    cone('colb%d' % i, 0.7, 7, (TX0 + 34, 4 + i * 4, 18), LIME2, TEM, 0.6, 10)
rbox('stoa_roof', (70, 4, 1.2), (TX0, 1.2, 25.6), ROOF, TEM); rbox('stoa_roof2', (4, 60, 1.2), (TX0 + 34, 30, 25.6), ROOF, TEM)
PIN = V(TX0 + 33, 1.5, 0)
rbox('pintower', (7, 7, 44), (PIN.x, PIN.y, 22), LIME, TEM)
PINZ = 44.0
for sx in (-1, 1):
    rbox('para%d' % sx, (7.2, 0.5, 0.9), (PIN.x, PIN.y + sx * 3.4, PINZ + 0.45), LIME2, TEM); rbox('parb%d' % sx, (0.5, 7.2, 0.9), (PIN.x + sx * 3.4, PIN.y, PINZ + 0.45), LIME2, TEM)
# city: houses, domes, walls, towers, palm trees
for i in range(520):
    x = RND.uniform(-260, 260); y = RND.uniform(-280, 240)
    if -45 < x < 45 and -12 < y < 72: continue
    w_, d_, h_ = RND.uniform(4, 9), RND.uniform(4, 9), RND.uniform(3, 9) * (1 + max(0, 1 - math.hypot(x, y) / 260) * 0.6)
    rbox('h%d' % i, (w_, d_, h_), (TX0 + x, y, h_ / 2), HOUSE, TEM); rbox('hr%d' % i, (w_ + 0.3, d_ + 0.3, 0.35), (TX0 + x, y, h_ + 0.17), ROOF, TEM)
    if RND.random() < 0.06:
        ball('hd%d' % i, min(w_, d_) * 0.4, (TX0 + x, y, h_ + 0.2), DOMEM, (1, 1, 0.8), TEM)
WALLM = toon('cwall', tex=TX + 'limestone.png', box=0.15, shade='#8A6A88')
for k in range(48):
    a = 2 * math.pi * k / 48; a2 = 2 * math.pi * (k + 1) / 48; r = 270
    p0 = V(math.cos(a) * r, math.sin(a) * r * 0.95, 0); p1 = V(math.cos(a2) * r, math.sin(a2) * r * 0.95, 0); c = (p0 + p1) / 2
    seg = rbox('wall%d' % k, ((p1 - p0).length + 0.5, 3, 12), (TX0 + c.x, c.y, 6), WALLM, TEM, (0, 0, math.degrees(math.atan2(p1.y - p0.y, p1.x - p0.x))))
    if k % 6 == 0: rbox('wt%d' % k, (8, 8, 18), (TX0 + p0.x, p0.y, 9), WALLM, TEM)
PALMM = toon('palm', '#3A7A4A', '#1E3E3A'); TRUNKM = toon('trunk', '#8A5A3A', '#4A2E32')
for i in range(40):
    x = RND.uniform(-200, 200); y = RND.uniform(-250, 200)
    if -45 < x < 45 and -12 < y < 72: continue
    b = empty('palm%d' % i, (TX0 + x, y, 0), TEM); cone('pt', 0.25, 7, (0, 0, 0), TRUNKM, b, 0.15, 8)
    for k in range(7):
        lf = ball('pl', 1.0, (0, 0, 7), PALMM, (0.5, 2.4, 0.08), b); lf.rotation_euler = (math.radians(25), 0, math.radians(k * 51)); lf.location = (math.sin(math.radians(k * 51)) * -1.6, math.cos(math.radians(k * 51)) * 1.6, 6.8)
# distant hills (Mount of Olives) + night clouds + moon
for i in range(10):
    a = math.radians(RND.uniform(0, 360)); r = RND.uniform(420, 520)
    mesa('thill%d' % i, (TX0 + math.cos(a) * r, math.sin(a) * r, -5), RND.uniform(60, 110), RND.uniform(25, 45), toon('thillm', '#6A5A9A', '#3A3070'), TEM)
TCLOUDS = []
for i in range(12):
    a = math.radians(i * 30 + RND.uniform(-8, 8)); r = 600
    c = card('tcl%d' % i, TX + ('cloud_dusk%d.png' % (i % 3)), RND.uniform(200, 320), RND.uniform(80, 130), (TX0 + math.cos(a) * r, math.sin(a) * r, RND.uniform(70, 170)), TEM, tint='#E8C8F0')
    face_to(c, (TX0, 0, 60)); TCLOUDS.append(c)
MOON = plane('moon', 50, 50, (TX0 - 300, -520, 220), flat('moonm', '#FFF6E0', 2.6, None, tex=TX + 'glow.png'), TEM, (90, 0, 0)); face_to(MOON, (TX0, 0, 50))

# ================================================================= HIGH MOUNTAIN (x=2000)
MX0 = 2000.0
MTN = setgroup('MTN')
MROCK = toon('mrock', tex=TX + 'rock.png', box=0.05, shade='#7A4A7A')
peak = lathe('peak', [(90, -60), (70, -10), (45, 25), (22, 55), (9, 72), (4.5, 78), (3.4, 80), (0.01, 80.4)], 36, MROCK, MTN)
peak.location = (MX0, 0, 0); lump(peak, 3.5, 6)
TOP = V(MX0, 0, 80.4)
for i in range(16):
    a = RND.uniform(0, 6.28); r = RND.uniform(1.8, 4.0); rock('mr%d' % i, RND.uniform(0.3, 0.9), (MX0 + math.cos(a) * r, math.sin(a) * r, 80.0 - r * 0.25), MROCK, RND, 0.6, MTN, ink=0.03)
for i in range(7):   # neighbouring peaks
    a = math.radians(RND.uniform(0, 360)); r = RND.uniform(150, 300)
    p = lathe('np%d' % i, [(70, -40), (40, 10), (14, 40), (0.01, RND.uniform(50, 70))], 16, toon('npm%d' % i, '#B888B8', '#7A5A98'), MTN)
    p.location = (MX0 + math.cos(a) * r, math.sin(a) * r, 0); lump(p, 4, 8)
CSEA = grid('cloudsea', 1600, 1600, 8, flat('csea', '#F2D8E8', 0.9, None, tex=TX + 'cloudsea.png'), (MX0, 0, 38), None, MTN)
CSEA.data.materials[0].node_tree.nodes['tex'].extension = 'REPEAT'
_m = CSEA.data.materials[0].node_tree; _tcn = _m.nodes.new('ShaderNodeTexCoord'); _mpn = _m.nodes.new('ShaderNodeMapping'); _mpn.inputs['Scale'].default_value = (8, 8, 1)
_m.links.new(_tcn.outputs['UV'], _mpn.inputs[0]); _m.links.new(_mpn.outputs[0], _m.nodes['tex'].inputs[0])
# kingdoms panorama: cylindrical strip around the summit (bottom hidden below the cloud sea)
def pano(name, path, r, h, z0, a0, a1, parent, strength=1.0):
    bm = bmesh.new(); uv = bm.loops.layers.uv.new('UV'); n = 48; vs = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        vs.append((bm.verts.new((math.cos(a) * r, math.sin(a) * r, z0)), bm.verts.new((math.cos(a) * r, math.sin(a) * r, z0 + h))))
    for i in range(n):
        f = bm.faces.new((vs[i][0], vs[i + 1][0], vs[i + 1][1], vs[i][1]))
        for l, c in zip(f.loops, ((1 - i / n, 0), (1 - (i + 1) / n, 0), (1 - (i + 1) / n, 1), (1 - i / n, 1))): l[uv].uv = c
    o = mesh_obj(name, bm, flat(name + '_m', None, strength, None, tex=path), parent, False); return o
KPAN = pano('kingdoms', TX + 'kingdoms.png', 700, 320, -30, 20, 160, MTN, 1.05); KPAN.location = (MX0, 0, 0)
MCLOUDS = []
for i in range(10):
    a = math.radians(i * 36 + RND.uniform(-10, 10)); r = 760
    c = card('mcl%d' % i, TX + 'cloud_dusk%d.png' % (i % 3), RND.uniform(240, 360), RND.uniform(90, 140), (MX0 + math.cos(a) * r, math.sin(a) * r, RND.uniform(120, 260)), MTN)
    face_to(c, (MX0, 0, 120)); MCLOUDS.append(c)
MSUN = empty('msun', (MX0 - 120, -760, 140), MTN)
plane('msun_d', 70, 70, (0, 0, 0), flat('msund', '#FFF4D0', 3.0, None, tex=TX + 'glow.png'), MSUN, (90, 0, 0))
plane('msun_g', 360, 360, (0, 3, 0), flat('msung', '#FFB070', 1.5, 0.8, tex=TX + 'glow.png'), MSUN, (90, 0, 0))
for o in MSUN.children: face_to(o, (MX0, 0, 80))

# ================================================================= CAST
JES = AChar('jesus', FC + 'jesus.png', H=1.8, skin='#F2C9A2', skin_sh='#C88A8A', robe='#F4F0E4', robe_sh='#B8AED0', trim='#C8A060', sash='#8A5A3A')
_hm = JES.hair_mat('#5A3420', '#2E1A1A', hi='#8A5A38')
JES.cap(_hm, 1.08, 0.42, part=0.35)
for sx in (-1, 1):
    JES.lock(_hm, (sx * 0.78, -0.2, 0.3), (0, sx * -8, 0), 0.34, 2.7, wavy=0.03, name='side')
    JES.lock(_hm, (sx * 0.55, 0.45, 0.4), (14, sx * -10, 0), 0.42, 3.0, wavy=0.03, name='back')
    JES.lock(_hm, (sx * 0.2, -0.78, 0.72), (-18, sx * -62, 0), 0.2, 0.95, name='bang')
    JES.lock(_hm, (sx * 0.88, 0.1, 0.0), (6, sx * -4, 0), 0.28, 2.6, wavy=0.03, name='side2')
JES.lock(_hm, (0, 0.62, 0.3), (16, 0, 0), 0.5, 3.0, wavy=0.03, name='backc')
JES.cape_add(toon('jcape', '#B0302E', '#6A1A3A'), 0.62, 1.32, top=0.03, name='mantle')
JES.finish()

SAT = AChar('satan', FC + 'satan.png', H=1.95, skin='#F0E0EA', skin_sh='#A88AB8', robe='#2A1E36', robe_sh='#120A1E', trim='#8A3AC0', sash='#D8A030', ink='#0A0410')
_sh = SAT.hair_mat('#E8E6F4', '#9A92C0', hi='#FFFFFF')
SAT.cap(_sh, 1.1, 0.38, part=0.0)
for k in range(7):
    x = -0.6 + k * 0.2
    SAT.lock(_sh, (x, 0.55, 0.3), (12 + abs(x) * 10, -x * 18, 0), 0.32, 4.6 + (1 - abs(x)) * 1.2, wavy=0.05, name='bk%d' % k)
for k, x in enumerate((-0.55, -0.32, 0.32, 0.55)):
    SAT.lock(_sh, (x, -0.78, 0.66), (-30, -x * 120, 0), 0.17, 0.7 + 0.15 * (k % 2), name='bg%d' % k)
SAT.lock(_sh, (0.05, -0.85, 0.7), (-40, -20, 0), 0.14, 0.62, name='bgc')
for sx in (-1, 1):
    SAT.lock(_sh, (sx * 0.85, -0.15, 0.25), (0, sx * -14, 0), 0.26, 3.4, wavy=0.04, name='sd')
# (no horns: the Bible does not describe the devil's appearance)
# high collar + cape
col = lathe('collar', [(SAT.H * 0.06, 0), (SAT.H * 0.085, SAT.H * 0.06), (SAT.H * 0.11, SAT.H * 0.12)], 24, toon('scollar', '#2A1E36', '#120A1E'), SAT.neck, False, False)
col.location = (0, SAT.H * 0.012, -SAT.H * 0.015); col.scale = (1, 0.8, 1)
bm_ = bmesh.new(); bm_.from_mesh(col.data); bmesh.ops.delete(bm_, geom=[v for v in bm_.verts if v.co.y < -SAT.H * 0.02], context='VERTS'); bm_.to_mesh(col.data); bm_.free()
col.modifiers.new('th', 'SOLIDIFY').thickness = 0.01; SAT.parts.append(col)
SAT.cape_add(toon('scape', '#1E1428', '#0A0612'), 0.78, 1.6, top=0.05, lining=toon('slining', '#9A0A24', '#4A0418'), name='cape')
SAT.finish()

def angel(key):
    A = AChar(key, FC + 'angel.png', H=1.78, skin='#F8DCC0', skin_sh='#D8A0A8', robe='#FAF8F2', robe_sh='#C4C0E4', trim='#E8B840', sash='#E8B840', ink='#2A1E30')
    hm = A.hair_mat('#F4D47A', '#C8904A', hi='#FFF4C0')
    A.cap(hm, 1.09, 0.4, part=0.25)
    for sx in (-1, 1):
        A.lock(hm, (sx * 0.78, -0.2, 0.3), (0, sx * -10, 0), 0.3, 1.9, wavy=0.025, name='side')
        A.lock(hm, (sx * 0.5, 0.45, 0.4), (14, sx * -10, 0), 0.4, 2.2, wavy=0.025, name='back')
        A.lock(hm, (sx * 0.22, -0.78, 0.72), (-18, sx * -60, 0), 0.2, 0.9, name='bang')
    # wings: fan of feathers on each side of the back
    WM = toon(key + '_wing', '#FFFFFF', '#C8C4EC', hi='#FFFFFF')
    A.wings = []
    for sx in (-1, 1):
        wb = empty(key + '_wingb', (sx * A.H * 0.05, A.H * 0.06, A.H * 0.25), A.hips); A.wings.append((wb, sx))
        for row, (n, L, rr) in enumerate([(6, 0.38, 0.085), (5, 0.6, 0.1), (5, 0.85, 0.11)]):
            for k in range(n):
                f = capsule(key + '_fth', rr, L, WM, wb, 8, 0.03)
                ang = -150 + k * (85 / max(1, n - 1)) + row * 10
                f.location = (sx * (0.12 + k * 0.07 + row * 0.03), 0.03 * row, 0.5 - row * 0.06 - k * 0.03)
                f.rotation_euler = (0, math.radians(sx * ang), 0); f.scale = (1, 0.22, 1)
                A.parts.append(f)
    A.finish(); return A
ANG1 = angel('ang1'); ANG2 = angel('ang2')
CAST = [JES, SAT, ANG1, ANG2]
def cast_off():
    for c in CAST: c.root.location = (0, 0, -900)
def wings_flap(A, t, amp=12, base=0):
    for wb, sx in A.wings: wb.rotation_euler = (0, 0, math.radians(sx * (base + amp * math.sin(t * 5))))
