# ===================================================================== K13 MONA LISA — shots (KING style: continuous moving camera, whips, push-ins)
W = words(K13 + 'words.json')
import re as _re
from mathutils import Quaternion
_NW = [_re.sub(r"[^a-z0-9']", '', w[0].lower()) for w in W]
def WI(phrase, n=1):
    ws = [_re.sub(r"[^a-z0-9']", '', x) for x in phrase.lower().split()]; c = 0
    for i in range(len(_NW) - len(ws) + 1):
        if _NW[i:i + len(ws)] == ws:
            c += 1
            if c == n: return i
    raise ValueError('phrase not found: ' + phrase)
def TP(phrase, n=1): return W[WI(phrase, n)][1]
def TE(phrase, n=1): i = WI(phrase, n) + len(phrase.split()) - 1; return W[i][2]
END = W[-1][2] + 0.35
_SH = {}
def S0(name): return _SH[name]

def cam(lt, keys, roll_keys=None):
    """keys: [(t, pos, tgt, fov)], positions absolute. smooth piecewise (ease in-out per segment)"""
    if lt <= keys[0][0]: k0 = k1 = keys[0]; u = 0
    elif lt >= keys[-1][0]: k0 = k1 = keys[-1]; u = 0
    else:
        for i in range(len(keys) - 1):
            if keys[i][0] <= lt < keys[i + 1][0]: k0, k1 = keys[i], keys[i + 1]; break
        u = (lt - k0[0]) / max(1e-6, k1[0] - k0[0]); u = u * u * (3 - 2 * u)
    p = Vector(k0[1]).lerp(Vector(k1[1]), u); g = Vector(k0[2]).lerp(Vector(k1[2]), u); f = k0[3] + (k1[3] - k0[3]) * u
    r = 0.0
    if roll_keys:
        for (a, b, ra, rb) in roll_keys:
            if a <= lt <= b: r = ra + (rb - ra) * smooth((lt - a) / max(1e-6, b - a))
            elif lt > b: r = rb
    look(p, g, f, r)
def shake(amp, t, f=13.0):
    CAM.location += Vector((amp * math.sin(t * f * 1.7), amp * 0.6 * math.sin(t * f * 2.3 + 1), amp * math.sin(t * f * 1.3 + 2)))
    CAM.rotation_euler.rotate_axis('Z', math.radians(amp * 6 * math.sin(t * f * 1.9)))
def exseq(C, t, seq, default=None):
    e = default or seq[0][1]
    for (ta, ex) in seq:
        if t >= ta: e = ex
    C.set_expr(e) if hasattr(C, 'set_expr') else set_face(C.headm, e)
def V3(o, x, y, z): return Vector(o) + Vector((x, y, z))
def yaw_to(p, q, off=0.0):
    d = Vector(q) - Vector(p); return math.degrees(math.atan2(d.x, -d.y)) + off

# ---------------------------------------------------------------- round 2 camera: continuous orbits / dollies, a whip every ~1.2 s
RK = float(os.environ.get('RK', '0.85')); RATEK = float(os.environ.get('RATEK', '1.0')); WHIPA = float(os.environ.get('WHIPA', '62'))
RMIN = float(os.environ.get('RMIN', '1.35')); PUSHK = float(os.environ.get('PUSHK', '1.0')); ZOOMK = float(os.environ.get('ZOOMK', '0.0'))
WHIPS = (1.0, 2.2, 3.4, 4.6, 5.8, 7.0)
def ORBIT(c, r, a0, rate, h=0.25, fov=66, push=0.12, t0=0.0, dz=0.0, rmin=None):
    """camera circles subject c (Vector or callable) at radius r; a=0 -> camera on the subject's -Y side (in front of a yaw-0 character)"""
    def f(lt):
        cc = c() if callable(c) else Vector(c); u = lt - t0
        R_ = r * RK; H_ = max(h * RK, 0.30 * R_) if h >= 0 else h * RK      # round 3: close (face 25-45% of width), slightly from above
        sg = 1 if rate >= 0 else -1; wk = sum((1 if i % 2 == 0 else -1) * smooth((u - tw) / 0.3) for i, tw in enumerate(WHIPS) if tw < u + 0.01)   # k13: whips alternate (camera never drifts behind)   # whip arcs every ~1.2 s
        a = math.radians(a0 + rate * RATEK * u + sg * WHIPA * wk); rr = max(R_ * max(0.35, 1 - push * PUSHK * u), RMIN if rmin is None else rmin)      # round 3: push-in never closer than RMIN
        return cc + Vector((rr * math.sin(a), -rr * math.cos(a), H_ * rr / R_)), cc + Vector((0, 0, dz)), math.degrees(2 * math.atan(math.tan(math.radians(fov) / 2) / (1 + ZOOMK * max(0.0, u))))
    return f
def LINE(p0, p1, g0, g1, t0, t1, f0=70, f1=None):
    def f(lt):
        u = clamp((lt - t0) / max(1e-6, t1 - t0)); u = 0.6 * u + 0.4 * smooth(u)
        P0, P1, G0, G1 = [x() if callable(x) else Vector(x) for x in (p0, p1, g0, g1)]
        return P0.lerp(P1, u), G0.lerp(G1, u), f0 + ((f1 if f1 is not None else f0) - f0) * u
    return f
def camseq(lt, segs, whip=0.24, roll=0.0):
    i = 0
    for k, (ts, _) in enumerate(segs):
        if lt >= ts: i = k
    p, g, fv = segs[i][1](lt)
    if i > 0 and lt < segs[i][0] + whip:
        u = smooth((lt - segs[i][0]) / whip); p0, g0, f0 = segs[i - 1][1](lt)
        gb = g0.lerp(g, u); d0 = p0 - gb; d1 = p - gb          # round 3: whip = swing around the subject (never through it)
        if d0.length > 1e-4 and d1.length > 1e-4:
            q = d0.normalized().rotation_difference(d1.normalized()); q = Quaternion().slerp(q, u)
            p = gb + (q @ d0.normalized()) * (d0.length + (d1.length - d0.length) * u)
        else: p = p0.lerp(p, u)
        g = gb; fv = f0 + (fv - f0) * u
    look(p, g, fv, roll)
def HD(C, dz=0.0): return lambda: C.headw() + Vector((0, 0, dz))
