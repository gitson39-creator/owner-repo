# Anime face atlases for sphere/egg heads (front projection: head-local x,z in [-1,1]).
# usage: python3 mkfaces.py <outdir>      -> <outdir>/<key>.png + .json (atlas, 6 cols)
import sys, json, math, os
from PIL import Image, ImageDraw, ImageFilter

SS = 2048
def P(x, z): return ((x + 1) * 0.5 * SS, (1 - (z + 1) * 0.5) * SS)
def U(v): return v * 0.5 * SS
def rgba(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

def poly(d, pts, fill): d.polygon([P(*p) for p in pts], fill=fill)
def line(d, pts, w, col):
    pp = [P(*p) for p in pts]; d.line(pp, fill=col, width=max(1, int(U(w))), joint='curve')
    r = U(w) / 2
    for p in (pp[0], pp[-1]): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=col)
def ell(d, cx, cz, rx, rz, fill):
    x0, y0 = P(cx - rx, cz + rz); x1, y1 = P(cx + rx, cz - rz); d.ellipse([x0, y0, x1, y1], fill=fill)
def arc(cx, cz, rx, rz, a0, a1, n=28):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + rz * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def taper(d, pts, w0, w1, col):
    """stroke whose width goes from w0 to w1 along the path (anime lash / brow)"""
    n = len(pts)
    for i in range(n - 1):
        w = w0 + (w1 - w0) * i / (n - 1); line(d, [pts[i], pts[i + 1]], w, col)

EX, EZ = 0.33, -0.08          # eye centre (lower than a cartoon: anime faces have eyes near the middle)

def eye_open(d, s, st, look=(0, 0), lid=0.0, wide=1.0, angry=0.0, glow=False):
    """big anime eye: white, coloured iris with gradient, pupil, 2 highlights, thick tapered upper lash line"""
    cx, cz = s * EX, EZ; ink = st['ink']
    rw, rh = 0.165 * wide, 0.205 * wide
    top = cz + rh * (1 - lid)                                  # lid lowers the top edge
    # eye white (clipped by lid)
    wl = Image.new('L', (SS, SS), 0); wd = ImageDraw.Draw(wl); ell(wd, cx, cz, rw, rh, 255)
    x0, y0 = P(-1, 1); x1, _ = P(1, 1); _, yt = P(0, top - 0.005 - angry * 0.06 * (1 if True else 0))
    wd.rectangle([x0, y0, x1, yt], fill=0)
    if angry:   # slanted lid: cut a wedge, inner corner low
        poly(wd, [(cx - s * rw * 1.3, cz + rh * 0.2), (cx + s * rw * 1.4, cz + rh * 1.2), (cx - s * rw * 1.3, cz + rh * 1.5)], 0)
    eye = Image.new('RGBA', (SS, SS), (0, 0, 0, 0)); ed = ImageDraw.Draw(eye)
    ell(ed, cx, cz, rw, rh, rgba('#FFFFFF'))
    ix, iz = cx + look[0] * 0.05, cz - 0.01 + look[1] * 0.04
    ir = 0.122 * wide
    # iris: dark rim -> colour -> lighter bottom
    ell(ed, ix, iz, ir, ir * 1.22, rgba(st['iris_dark']))
    ell(ed, ix, iz - 0.012, ir * 0.86, ir * 1.04, rgba(st['iris']))
    ell(ed, ix, iz - 0.05, ir * 0.62, ir * 0.55, rgba(st['iris_light']))
    if st.get('slit'):
        ell(ed, ix, iz, ir * 0.16, ir * 0.95, rgba('#14060A'))
    else:
        ell(ed, ix, iz + 0.01, ir * 0.42, ir * 0.52, rgba('#140C10'))
    # upper-lid shadow on the white
    poly(ed, arc(cx, cz, rw, rh, 20, 160) + list(reversed(arc(cx, cz + 0.02, rw * 0.98, rh * 0.75, 20, 160))), rgba(st['iris_dark'], 90))
    # highlights
    ell(ed, ix - 0.035 * s - 0.02, iz + 0.05, 0.032, 0.036, rgba('#FFFFFF'))
    ell(ed, ix + 0.04, iz - 0.06, 0.014, 0.014, rgba('#FFFFFF', 230))
    if glow: ell(ed, ix, iz, ir * 0.55, ir * 0.7, rgba('#FF4A4A', 120))
    st['img'].paste(eye, (0, 0), Image.composite(eye, Image.new('RGBA', (SS, SS), (0, 0, 0, 0)), wl).split()[3])
    # lash line (thick, tapered toward the inner corner, flick at the outer corner)
    a0, a1 = (200, -20) if s > 0 else (-20, 200)
    pts = arc(cx, cz + (top - cz - rh) * 0.0, rw * 1.06, max(0.02, (top - cz)) * 1.02 + 0.004, 165, 15) if lid < 0.95 else []
    if angry and pts:
        pts = [(x, z - (0.05 * (1 if (x - cx) * s < 0 else -0.2) * angry) * (1 - abs(x - cx) / rw)) for x, z in pts]
        pts = [(x, z - angry * 0.06 * ((cx - x) * s / rw + 1) / 2 + angry * 0.02) for x, z in pts]
    if pts:
        if s < 0: pts = list(reversed(pts))
        taper(d, pts, 0.016, st['lash'], ink)               # inner -> outer
        ox, oz = pts[-1]; line(d, [(ox, oz), (ox + s * 0.05, oz + 0.035)], st['lash'] * 0.7, ink)
    # lower lash hint
    line(d, arc(cx, cz, rw * 0.8, rh, 245, 295) if s > 0 else arc(cx, cz, rw * 0.8, rh, 245, 295), 0.008, rgba(st['ink_soft'][1:] if False else st['ink_soft']))

def eye_closed(d, s, st, happy=False):
    cx, cz = s * EX, EZ
    if happy: pts = arc(cx, cz - 0.04, 0.12, 0.07, 20, 160)
    else: pts = arc(cx, cz + 0.02, 0.13, 0.05, 200, 340)
    if s < 0: pts = list(reversed(pts))
    taper(d, pts, 0.014, st['lash'] * 0.85, st['ink'])

def brows(d, st, kind):
    for s in (-1, 1):
        cx, cz = s * EX, EZ + 0.31
        if kind == 'stern': p = [(cx - s * 0.12, cz - 0.06), (cx + s * 0.02, cz - 0.01), (cx + s * 0.15, cz + 0.03)]
        elif kind == 'angry': p = [(cx - s * 0.12, cz - 0.09), (cx + s * 0.03, cz - 0.02), (cx + s * 0.16, cz + 0.05)]
        elif kind == 'sad': p = [(cx - s * 0.12, cz + 0.03), (cx + s * 0.03, cz), (cx + s * 0.15, cz - 0.05)]
        elif kind == 'raised': p = [(cx - s * 0.12, cz + 0.02), (cx + s * 0.02, cz + 0.07), (cx + s * 0.15, cz + 0.04)]
        elif kind == 'smug': p = ([(cx - s * 0.12, cz - 0.05), (cx + s * 0.03, cz), (cx + s * 0.15, cz + 0.02)] if s < 0 else
                                  [(cx - s * 0.12, cz + 0.0), (cx + s * 0.02, cz + 0.06), (cx + s * 0.15, cz + 0.05)])
        else: p = [(cx - s * 0.12, cz - 0.01), (cx + s * 0.02, cz + 0.02), (cx + s * 0.15, cz + 0.0)]
        taper(d, p, st['brow'], st['brow'] * 0.4, rgba(st['brow_col']))

def nose(d, st):
    line(d, [(0.015, EZ - 0.2), (-0.012, EZ - 0.245)], 0.012, rgba(st['ink_soft']))

def mouth(d, st, kind):
    mz = EZ - 0.40; ink = st['ink']; inside = rgba('#6A1A22'); tongue = rgba('#D86A6A')
    if kind == 'closed': line(d, [(-0.06, mz), (0.06, mz - 0.005)], 0.013, ink)
    elif kind == 'soft': line(d, arc(0, mz + 0.03, 0.07, 0.035, 200, 340), 0.013, ink)
    elif kind == 'frown': line(d, arc(0, mz - 0.03, 0.06, 0.025, 20, 160), 0.013, ink)
    elif kind == 'smirk': line(d, [(-0.07, mz + 0.0), (0.02, mz - 0.01), (0.09, mz + 0.035)], 0.014, ink)
    elif kind in ('talk', 'talk2', 'shout', 'grin'):
        w, h = {'talk': (0.05, 0.035), 'talk2': (0.06, 0.06), 'shout': (0.09, 0.11), 'grin': (0.11, 0.05)}[kind]
        if kind == 'grin':
            pts = [(-w, mz + 0.02)] + arc(0, mz + 0.02, w, h, 180, 360)[1:-1] + [(w, mz + 0.02)]
        else:
            pts = arc(0, mz - h * 0.3, w, h, 0, 360)
        poly(d, pts, inside)
        if kind in ('talk2', 'shout'): ell(d, 0, mz - h * 0.85, w * 0.6, h * 0.35, tongue)
        if kind == 'grin' or st.get('fangs'):
            poly(d, [(-w * 0.9, mz + 0.02), (w * 0.9, mz + 0.02), (w * 0.8, mz + 0.0), (-w * 0.8, mz + 0.0)], rgba('#FFFFFF'))
            if st.get('fangs'):
                for sx in (-1, 1): poly(d, [(sx * w * 0.55, mz + 0.01), (sx * w * 0.35, mz + 0.01), (sx * w * 0.46, mz - 0.04)], rgba('#FFFFFF'))
        d.line([P(*p) for p in pts] + [P(*pts[0])], fill=ink, width=int(U(0.011)))
    if st.get('lips'): line(d, [(-0.05, mz + 0.002), (0.05, mz + 0.002)], 0.006, rgba(st['lips'], 140))

def extras(d, st, ex):
    if 'blush' in ex:
        for s in (-1, 1):
            for k in range(3): line(d, [(s * (0.27 + k * 0.045), EZ - 0.17), (s * (0.25 + k * 0.045), EZ - 0.21)], 0.01, rgba('#E86A70', 200))
    if 'sweat' in ex:
        poly(d, [(0.52, EZ + 0.2), (0.48, EZ + 0.1), (0.5, EZ + 0.06), (0.55, EZ + 0.08), (0.56, EZ + 0.12)], rgba('#BFE6FF'))
    if 'tired' in ex:      # dark under-eye arcs (40 days of fasting)
        for s in (-1, 1): line(d, arc(s * EX, EZ - 0.04, 0.11, 0.06, 215, 325), 0.01, rgba(st['ink_soft'], 150))
    if 'tear' in ex:
        for s in (-1, 1): poly(d, [(s * (EX + 0.05), EZ - 0.12), (s * (EX + 0.03), EZ - 0.3), (s * (EX + 0.08), EZ - 0.3)], rgba('#BFE6FF', 220))
    if 'marks' in ex:      # satan: thin dark marks under the eyes
        for s in (-1, 1): line(d, [(s * (EX + 0.02), EZ - 0.14), (s * (EX + 0.07), EZ - 0.27)], 0.012, rgba('#5A1030'))

# expr: (eyes, eye_kw, brows, mouth, extras)
EXPR = {
    'neutral': ('open', {}, 'flat', 'closed', ()),
    'talk': ('open', {}, 'flat', 'talk', ()),
    'talk2': ('open', {}, 'flat', 'talk2', ()),
    'stern': ('open', {'lid': 0.25, 'angry': 0.4}, 'stern', 'closed', ()),
    'stern_t': ('open', {'lid': 0.25, 'angry': 0.4}, 'stern', 'talk', ()),
    'stern_t2': ('open', {'lid': 0.25, 'angry': 0.4}, 'stern', 'talk2', ()),
    'shout': ('open', {'lid': 0.15, 'angry': 0.7}, 'angry', 'shout', ()),
    'closed': ('closed', {}, 'flat', 'closed', ()),
    'calm': ('open', {'lid': 0.4}, 'flat', 'soft', ()),
    'calm_t': ('open', {'lid': 0.4}, 'flat', 'talk', ()),
    'weak': ('open', {'lid': 0.5}, 'sad', 'frown', ('tired', 'sweat')),
    'weak_t': ('open', {'lid': 0.5}, 'sad', 'talk', ('tired', 'sweat')),
    'sad': ('open', {}, 'sad', 'frown', ()),
    'wide': ('open', {'wide': 1.12}, 'raised', 'talk', ()),
    'smile': ('closed_happy', {}, 'flat', 'soft', ('blush',)),
    'smirk': ('open', {'lid': 0.35, 'angry': 0.25}, 'smug', 'smirk', ('marks',)),
    'smirk_t': ('open', {'lid': 0.35, 'angry': 0.25}, 'smug', 'talk', ('marks',)),
    'smirk_t2': ('open', {'lid': 0.35, 'angry': 0.25}, 'smug', 'talk2', ('marks',)),
    'grin': ('open', {'lid': 0.3, 'angry': 0.4}, 'smug', 'grin', ('marks', 'shadow')),
    'rage': ('open', {'wide': 1.08, 'angry': 0.8, 'glow': True}, 'angry', 'shout', ('marks', 'shadow')),
    'shock': ('open', {'wide': 1.15}, 'raised', 'talk2', ('marks',)),
    'menace': ('open', {'lid': 0.3, 'angry': 0.5, 'glow': True}, 'angry', 'smirk', ('marks', 'shadow')),
}

def draw(st, expr):
    im = Image.new('RGBA', (SS, SS), (0, 0, 0, 0)); st['img'] = im; d = ImageDraw.Draw(im)
    e, kw, b, m, ex = EXPR[expr]
    if st.get('beard'):   # short beard: soft darker zone along the jaw/chin (painted, under the mouth)
        outer = arc(0, EZ - 0.12, 0.78, 0.74, 188, 352); inner = list(reversed(arc(0, EZ - 0.26, 0.6, 0.38, 192, 348)))
        poly(d, outer + inner, rgba(st['beard'], 255))
        for s in (-1, 1): poly(d, [(s * 0.02, EZ - 0.335), (s * 0.15, EZ - 0.35), (s * 0.19, EZ - 0.42), (s * 0.13, EZ - 0.37), (s * 0.02, EZ - 0.355)], rgba(st['beard'], 255))
    if 'shadow' in ex:     # villain: forehead shadow fading down to the eyes (anime menace), drawn under the eyes
        for k in range(40):
            z0 = EZ + 0.62 - k * 0.014; a = int(175 * (1 - k / 40) ** 1.2)
            poly(d, [(-0.9, z0), (0.9, z0), (0.9, z0 - 0.015), (-0.9, z0 - 0.015)], (30, 0, 40, a))
    for s in (-1, 1):
        if e == 'open': eye_open(d, s, st, **kw)
        elif e == 'closed': eye_closed(d, s, st)
        elif e == 'closed_happy': eye_closed(d, s, st, happy=True)
    brows(d, st, b); nose(d, st); mouth(d, st, m); extras(d, st, ex)
    return im.resize((SS // 4, SS // 4), Image.LANCZOS)

def atlas(st, out, cols=6):
    names = list(EXPR); rows = (len(names) + cols - 1) // cols; cell = SS // 4
    A = Image.new('RGBA', (cell * cols, cell * rows), (0, 0, 0, 0))
    for i, ex in enumerate(names): A.paste(draw(st, ex), ((i % cols) * cell, (i // cols) * cell))
    A.save(out); json.dump({'cols': cols, 'rows': rows, 'names': names}, open(out[:-4] + '.json', 'w'))

BASE = dict(ink=rgba('#1E1014'), ink_soft='#6A3A30', lash=0.036, brow=0.026)
STY = {
    'jesus': dict(BASE, iris='#8A5426', iris_dark='#3A1E0C', iris_light='#D8A060', brow_col='#3A2214', beard='#4A2C1A'),
    'satan': dict(BASE, iris='#D0142A', iris_dark='#4A0410', iris_light='#FF7A50', brow_col='#C8C8D8', slit=True, fangs=True, lips='#3A0A20', lash=0.04),
    'angel': dict(BASE, iris='#3A9AE8', iris_dark='#123A6A', iris_light='#9FE0FF', brow_col='#C89A3A', lash=0.034),
}
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for k, st in STY.items(): atlas(st, os.path.join(o, k + '.png')); print('face', k)
