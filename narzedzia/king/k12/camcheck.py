# per-frame camera audit without rendering: obstruction in front of lens + projected face width of visible characters
import bpy, json
exec(open('build.py').read().split("run(sys.argv")[0])
from bpy_extras.object_utils import world_to_camera_view as w2c
STEP = int(os.environ.get('STEP', '3')); out = []
dg = bpy.context.evaluated_depsgraph_get()
heads = [(C, C.R) for C in ALLC + KINGS]
f = 0
while f < int(END * 30):
    t = f / 30.0; s = active(t); lt = t - s['t']
    for c in CHARS: c.hide(False)
    pre_all(t); s['fn'](lt, s['end'] - s['t'])
    for f_ in POST: f_()
    bpy.context.view_layer.update()
    cp = CAM.matrix_world.translation.copy(); fw = (CAM.matrix_world.to_quaternion() @ Vector((0, 0, -1))).normalized()
    hit, loc, nrm, idx, ob, _ = SC.ray_cast(bpy.context.view_layer.depsgraph, cp, fw)
    dist = (loc - cp).length if hit else 999
    best = 0.0; who = ''
    up = (CAM.matrix_world.to_quaternion() @ Vector((1, 0, 0))).normalized()
    for C, R_ in heads:
        h = C.headw()
        if (h - cp).length > 40: continue
        a = w2c(SC, CAM, h); b = w2c(SC, CAM, h + up * R_)
        if a.z <= 0 or not (-0.1 < a.x < 1.1 and -0.05 < a.y < 1.05): continue
        w = 2 * abs(b.x - a.x)
        if w > best: best, who = w, C.key if hasattr(C, 'key') else '?'
    out.append((f, s['name'], round(dist, 2), ob.name if hit else '', round(best, 3), who))
    f += STEP
json.dump(out, open(K12 + 'camcheck.json', 'w'))
print('CAMCHECK DONE', len(out))
