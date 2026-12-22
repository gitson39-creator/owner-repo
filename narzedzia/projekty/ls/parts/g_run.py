
# ---------------------------------------------------------------- timeline + render driver (static-frame dedup)
SH.sort(key=lambda s: s['i'])
for j, s in enumerate(SH): s['t'] = T0(s['i'] - 1)
for j, s in enumerate(SH): s['end'] = SH[j + 1]['t'] if j + 1 < len(SH) else END
def shot_at(t):
    cur = SH[0]
    for s in SH:
        if s['t'] <= t + 1e-6: cur = s
    return cur
def apply(t):
    s = shot_at(t); CUR_T[0] = t
    park_all(); world_state(s); NL.data.energy = 0.0; NL.location = HIDE; BCHAIR.rotation_euler = (0, 0, 0); KVIEW.location = KVIEW_HOME; TVGLOW.data.energy = 0.0; ls_reset()
    tex_swap(BOARD_M, 's_math.png'); tex_swap(TV_M, 'tv_off.png'); tex_swap(PIC_M, 'p_maxpic.png'); tex_swap(SIGN_M, 'p_summer.png'); tex_swap(CLOCK_M, 'p_clock9.png')
    tex_swap(BATH_M, 'p_bath.png'); tex_swap(PHONE_M, 'p_bat1.png'); tex_swap(OSIGN_M, 's_principal.png')
    for k in ALLKIDS: set_face(k, 'neutral')
    FACE_NOW.clear()
    UIQ.clear()
    if s['fn']: s['fn'](t - s['t'], s['end'] - s['t'])
    ui_flush()
    return s
json.dump([{'i': s['i'], 'name': s['name'], 't': round(s['t'], 3), 'end': round(s['end'], 3), 'dur': round(s['end'] - s['t'], 3), 'ui': s['ui']} for s in SH], open(os.path.join(OUT, '_shots.json'), 'w'), indent=0)
DYN = [CAM]
for k in ALLKIDS: DYN += [k['root'], k['hip'], k['neck'], k['sh']['L'], k['sh']['R'], k['hp']['L'], k['hp']['R']]
for dg in ALLDOGS: DYN += [dg['root'], dg['body'], dg['head'], dg['jaw'], dg['tail'], dg['ears']['L'], dg['ears']['R']] + list(dg['legs'].values())
DYN += PROPS + [BCHAIR, KVIEW, NL, MLDOOR, FRZDOOR, JELLO, FRZ, VGRATE, TCPIC] + TROPHIES + GMATS
TEXMATS = [BOARD_M, TV_M, PIC_M, SIGN_M, CLOCK_M, BATH_M, PHONE_M, OSIGN_M]
def signature():
    v = [SKY_MODE[0], round(FILLK[0], 3), round(NL.data.energy, 1), round(TVGLOW.data.energy, 1)] + [dg['tongue'].hide_render for dg in ALLDOGS]
    for o in DYN: v += [round(x, 4) for x in o.location] + [round(x, 4) for x in o.rotation_euler] + [round(x, 4) for x in o.scale]
    for k in ALLKIDS: v.append(k['face'].material_slots[0].material.name)
    for m in TEXMATS: v.append(m.node_tree.nodes[m['tex']].image.name)
    v += [CAM.data.angle]
    return hash(tuple(v))
def frames_list():
    if not FRAMES: return list(range(NFR))
    out = []
    for part in FRAMES.split(','):
        if '-' in part: a, b = part.split('-'); out += list(range(int(a), int(b) + 1))
        else: out.append(int(part))
    return [f for f in out if f < NFR]
TIMES = []; names = []; DUPS = []
if MODE == 'dry':     # no rendering: run every shot function at 3 points and print the camera
    for s_ in SH:
        if s_['ui']: continue
        for fr in (0.1, 0.5, 0.9):
            apply(s_['t'] + (s_['end'] - s_['t']) * fr); bpy.context.view_layer.update()
            print('DRY', s_['i'], s_['name'], fr, tuple(round(x, 1) for x in CAM.location))
if MODE == 'stills':
    r.resolution_percentage = int(os.environ.get('SPCT', '50')); ee.taa_render_samples = 8
    only = [int(x) for x in os.environ.get('ONLY', '').split(',') if x]
    for s in SH:
        if s['ui'] or (only and s['i'] not in only): continue
        for fr in [float(x) for x in os.environ.get('SFRAC', '0.5').split(',')]:
            TIMES.append(s['t'] + (s['end'] - s['t']) * fr); names.append('shot_%02d_%s_%02d.jpg' % (s['i'], s['name'], int(fr * 100)))
elif MODE in ('frames', 'probe'):
    if MODE == 'probe': r.resolution_percentage = 50
    last_sig = None; last_name = None
    for f in frames_list():
        tm = f / FPS; p = 'f%04d.jpg' % f
        if shot_at(tm)['ui']: continue
        if MODE == 'frames' and os.environ.get('RESUME') and os.path.exists(os.path.join(OUT, p)): last_sig = None; continue
        apply(tm); sg = signature() if MODE == 'frames' else None
        if sg is not None and sg == last_sig: DUPS.append((last_name, p)); continue
        TIMES.append(tm); names.append(p); last_sig = sg; last_name = p
    print('UNIQUE', len(TIMES), 'DUPS', len(DUPS))
def _h(scene, depsgraph=None):
    i = scene.frame_current - 1
    if 0 <= i < len(TIMES): apply(TIMES[i])
bpy.app.handlers.frame_change_pre.append(_h)
if TIMES:
    _keys = []
    for _i, _tm in enumerate(TIMES): apply(_tm); _keys.append(SKY_MODE[0])
    _prev = None
    for _i, _k in enumerate(_keys):   # world/sun values reach the render one frame late from a handler: key them (constant)
        if _k == _prev: continue
        _prev = _k; _fr = _i + 1; SKY_MODE[0] = ''; sky(_k)
        RAMP.elements[0].keyframe_insert('color', frame=_fr); RAMP.elements[1].keyframe_insert('color', frame=_fr); WBG.inputs['Strength'].keyframe_insert('default_value', frame=_fr)
        SUN.data.keyframe_insert('energy', frame=_fr); SUN.data.keyframe_insert('color', frame=_fr); SUN.keyframe_insert('rotation_euler', frame=_fr)
    for _idb in (WORLD.node_tree, SUN.data, SUN):
        _ad = getattr(_idb, 'animation_data', None)
        if _ad and _ad.action:
            for _fc in _ad.action.fcurves:
                for _kp in _fc.keyframe_points: _kp.interpolation = 'CONSTANT'
    TMP = os.path.join(OUT, '_tmp' + os.environ.get('WID', '')); os.makedirs(TMP, exist_ok=True)
    SC.frame_start = 1; SC.frame_end = len(TIMES); r.filepath = os.path.join(TMP, 'r####'); r.use_file_extension = True
    import shutil
    def _post(scene, depsgraph=None):
        i = scene.frame_current - 1; src = os.path.join(TMP, 'r%04d.jpg' % (i + 1))
        if os.path.exists(src): os.replace(src, os.path.join(OUT, names[i]))
    bpy.app.handlers.render_post.append(_post)
    bpy.ops.render.render(animation=True)
    for i in range(len(TIMES)):
        src = os.path.join(TMP, 'r%04d.jpg' % (i + 1))
        if os.path.exists(src): os.replace(src, os.path.join(OUT, names[i]))
    for a, b in DUPS:
        if os.path.exists(os.path.join(OUT, a)): shutil.copyfile(os.path.join(OUT, a), os.path.join(OUT, b))
print('DONE', MODE, len(SH), 'shots', NFR, 'frames')
