# Hand-drawn 2D face textures for KING-style sphere heads (front projection: x,z in [-1,1] of the head's local space).
# usage: python3 faces.py <outdir> <charkey> <style_json> [expr ...]
import sys, json, math, os
from PIL import Image, ImageDraw, ImageFilter

SS = 2048            # supersampled canvas, downsampled to 1024
FS = float(os.environ.get("FACE_SCALE", "1.45"))   # overall feature scale around the face centre
def P(x, z):         # head-local -> pixel
    x = x * FS; z = (z + 0.05) * FS - 0.05
    return ((x + 1) * 0.5 * SS, (1 - (z + 1) * 0.5) * SS)
def U(v): return v * 0.5 * SS * FS   # length in head units -> px

INK = (46, 9, 5, 255)          # round 2: reference ink #2E0905
LWK = float(os.environ.get('LWK', '1.9'))   # line weight multiplier (reference lines 2-3% of head)
WHITE = (255, 255, 255, 255)

def ell(d, cx, cz, rx, rz, fill=None, outline=None, w=0.018):
    x0, y0 = P(cx - rx, cz + rz); x1, y1 = P(cx + rx, cz - rz)
    d.ellipse([x0, y0, x1, y1], fill=fill, outline=outline, width=int(U(w * LWK)) if outline else 0)
def line(d, pts, w=0.022, col=INK):
    pp = [P(*p) for p in pts]; d.line(pp, fill=col, width=int(U(w * LWK)), joint='curve')
    r = U(w * LWK) / 2
    for p in (pp[0], pp[-1]): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=col)
def arc(cx, cz, rx, rz, a0, a1, n=24):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + rz * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def poly(d, pts, fill, outline=INK, w=0.02):
    pp = [P(*p) for p in pts]; d.polygon(pp, fill=fill)
    if outline: d.line(pp + [pp[0]], fill=outline, width=int(U(w * LWK)), joint='curve')

EX, EZ = 0.30, 0.08     # eye centre offsets

def eyes(d, kind, st, look=(0.0, 0.0)):
    lx, lz = look
    for s in (-1, 1):
        cx, cz = s * EX, EZ
        if kind == 'dot' and st.get('oval'):          # old men: solid black vertical ovals
            ell(d, cx + lx, cz + lz, 0.07, 0.11, fill=INK)
        elif kind == 'dot':
            ell(d, cx + lx, cz + lz, 0.058, 0.08, fill=INK)
        elif kind == 'lid':        # reference default: heavy upper lid (black half-oval, flat bottom), pupil under it, bag arc
            ell(d, cx + lx * 0.5, cz - 0.03, 0.04, 0.045, fill=INK)
            poly(d, [(cx - 0.11, cz)] + arc(cx, cz, 0.11, 0.085, 180, 0)[1:-1] + [(cx + 0.11, cz)], INK, INK, 0.01)
            line(d, arc(cx, cz - 0.05, 0.08, 0.04, 200, 340), 0.012)
        elif kind == 'wide':
            ell(d, cx, cz, 0.13, 0.15, fill=WHITE, outline=INK, w=0.02)
            ell(d, cx + lx * 2, cz + lz * 2, 0.042, 0.05, fill=INK)
        elif kind == 'tiny':
            ell(d, cx, cz + 0.02, 0.14, 0.17, fill=WHITE, outline=INK, w=0.02)
            ell(d, cx, cz + 0.02, 0.022, 0.026, fill=INK)
        elif kind == 'happy':      # ^ ^
            line(d, arc(cx, cz - 0.03, 0.085, 0.08, 20, 160), 0.03)
        elif kind == 'closed':     # relaxed closed lids
            line(d, arc(cx, cz + 0.02, 0.085, 0.05, 200, 340), 0.028)
        elif kind == 'half':       # smug / mystic: half-lidded
            ell(d, cx + lx, cz - 0.02, 0.06, 0.06, fill=INK)
            d2 = d
            x0, y0 = P(cx - 0.11, cz + 0.12); x1, y1 = P(cx + 0.11, cz - 0.005)
            d2.rectangle([x0, y0, x1, y1], fill=st['skin_rgba'])
            line(d, [(cx - 0.1, cz - 0.0 + (0.012 if s < 0 else 0)), (cx + 0.1, cz + (0.0 if s < 0 else 0.012))], 0.028)
        elif kind == 'spiral':
            pts = [(cx + 0.012 * a / 6.28 * math.cos(a) * 1.6, cz + 0.012 * a / 6.28 * math.sin(a) * 1.6) for a in [i * 0.2 for i in range(0, 120)]]
            pts = [(cx + (p[0] - cx) * (1 if s > 0 else -1), p[1]) for p in pts]
            line(d, pts, 0.016)
        elif kind == 'x':
            line(d, [(cx - 0.07, cz + 0.07), (cx + 0.07, cz - 0.07)], 0.03); line(d, [(cx - 0.07, cz - 0.07), (cx + 0.07, cz + 0.07)], 0.03)
        elif kind == 'squeeze':    # > <
            line(d, [(cx - s * 0.08, cz + 0.07), (cx + s * 0.06, cz), (cx - s * 0.08, cz - 0.07)], 0.03)
        elif kind == 'sad':
            ell(d, cx, cz - 0.01, 0.06, 0.085, fill=INK)
        elif kind == 'angry':
            ell(d, cx, cz - 0.01, 0.062, 0.07, fill=INK)
            x0, y0 = P(cx - 0.12, cz + 0.14)
            poly(d, [(cx - 0.12, cz + 0.14), (cx + 0.12, cz + 0.14), (cx + 0.12, cz + (0.06 if s < 0 else 0.0)), (cx - 0.12, cz + (0.0 if s < 0 else 0.06))], st['skin_rgba'], None)
        if st.get('lashes') and kind in ('dot', 'wide', 'sad', 'half', 'closed', 'happy', 'lid'):
            for k in range(3):
                a = math.radians(60 + k * 30 if s < 0 else 120 - k * 30)
                bx, bz = cx + s * 0.05 + 0.07 * math.cos(math.radians(120 if s < 0 else 60)), cz + 0.07
                line(d, [(cx + s * (0.03 + 0.025 * k), cz + 0.075), (cx + s * (0.05 + 0.04 * k), cz + 0.12)], 0.016)

def brows(d, kind, st):
    th = st.get('brow_w', 0.045); col = st.get('brow_col', INK)
    for s in (-1, 1):
        cx = s * EX
        if kind == 'none': continue
        inner = {'neutral': 0.28, 'up': 0.36, 'angry': 0.20, 'sad': 0.34, 'smug': 0.27 if s < 0 else 0.33, 'worried': 0.33}[kind]
        outer = {'neutral': 0.29, 'up': 0.36, 'angry': 0.31, 'sad': 0.24, 'smug': 0.27 if s < 0 else 0.36, 'worried': 0.25}[kind]
        mid = (inner + outer) / 2 + 0.025
        pts = [(cx - s * 0.12, inner), (cx, mid), (cx + s * 0.13, outer)]
        if sum(col[:3]) > 600: line(d, pts, th + 0.016, INK)   # light brows get an ink rim (old men)
        line(d, pts, th, col)

def mouth(d, kind, st):
    mz = -0.36
    if kind == 'line':
        line(d, [(-0.11, mz), (0.0, mz - 0.01), (0.11, mz)], 0.024)
    elif kind == 'smile':
        line(d, arc(0, mz + 0.06, 0.15, 0.09, 200, 340), 0.026)
    elif kind == 'smirk':
        line(d, [(-0.12, mz + 0.01), (0.03, mz - 0.02), (0.13, mz + 0.05)], 0.026)
    elif kind in ('laugh', 'open'):
        h = 0.26 if kind == 'laugh' else 0.15; w = 0.28 if kind == 'laugh' else 0.18
        pts = [(-w, mz + 0.05)] + arc(0, mz + 0.05, w, h, 180, 360)[1:-1] + [(w, mz + 0.05)]
        poly(d, pts, (90, 20, 30, 255), INK, 0.024)
        # teeth strip
        poly(d, [(-w * 0.86, mz + 0.045), (w * 0.86, mz + 0.045), (w * 0.8, mz + 0.0), (-w * 0.8, mz + 0.0)], WHITE, None)
        ell(d, 0, mz - h * 0.62, w * 0.5, h * 0.3, fill=(222, 90, 100, 255))
        line(d, [(-w, mz + 0.05), (w, mz + 0.05)], 0.024)
    elif kind == 'o':
        ell(d, 0, mz - 0.02, 0.06, 0.08, fill=(90, 20, 30, 255), outline=INK, w=0.022)
    elif kind == 'scream':
        ell(d, 0, mz - 0.06, 0.11, 0.17, fill=(90, 20, 30, 255), outline=INK, w=0.024)
        ell(d, 0, mz - 0.15, 0.07, 0.06, fill=(222, 90, 100, 255))
    elif kind == 'frown':
        line(d, arc(0, mz - 0.07, 0.13, 0.07, 20, 160), 0.026)
    elif kind == 'wavy':
        line(d, [(-0.13 + 0.026 * i, mz + 0.018 * math.sin(i * 1.6)) for i in range(11)], 0.022)
    elif kind == 'grit':
        poly(d, [(-0.15, mz + 0.05), (0.15, mz + 0.05), (0.15, mz - 0.06), (-0.15, mz - 0.06)], WHITE, INK, 0.022)
        line(d, [(-0.15, mz - 0.005), (0.15, mz - 0.005)], 0.014)
        for i in range(1, 6): x = -0.15 + 0.05 * i; line(d, [(x, mz + 0.05), (x, mz - 0.06)], 0.012)
    elif kind == 'chew':
        line(d, arc(0, mz + 0.02, 0.07, 0.05, 200, 340), 0.024)
        ell(d, 0.22, mz + 0.04, 0.09, 0.06, outline=INK, w=0.016)
    elif kind == 'tongue':
        line(d, [(-0.12, mz + 0.01), (0.12, mz - 0.01)], 0.024)
        poly(d, [(0.0, mz), (0.1, mz - 0.005)] + arc(0.05, mz - 0.01, 0.05, 0.09, 0, -180)[1:-1], (222, 90, 100, 255), INK, 0.016)
    elif kind == 'pout':
        ell(d, 0, mz - 0.01, 0.045, 0.035, outline=INK, w=0.02)

def nose(d, st):
    k = st.get('nose', 'hook')
    if k == 'L':             # reference: long straight line with a foot + nostril
        line(d, [(0.02, 0.06), (0.0, -0.17), (0.08, -0.2)], 0.018)
        ell(d, -0.02, -0.19, 0.012, 0.01, fill=INK)
    elif k == 'hook':
        line(d, [(0.03, 0.02), (-0.02, -0.12), (-0.06, -0.17), (0.0, -0.2), (0.05, -0.18)], 0.02)
    elif k == 'button':
        line(d, arc(0.0, -0.16, 0.05, 0.035, 190, 350), 0.02)
    elif k == 'big':
        line(d, [(0.02, 0.03), (-0.04, -0.12), (-0.09, -0.19), (-0.04, -0.235), (0.04, -0.22), (0.07, -0.19)], 0.022)

def extras(d, ex, st):
    if 'sweat' in ex:
        poly(d, [(0.55, 0.42), (0.6, 0.3)] + arc(0.55, 0.28, 0.055, 0.06, 0, -180)[1:-1], (150, 205, 255, 255), (40, 80, 140, 255), 0.014)
        ell(d, 0.53, 0.27, 0.012, 0.018, fill=WHITE)
    if 'tears' in ex:
        for s in (-1, 1):
            poly(d, [(s * 0.33, -0.02), (s * 0.36, -0.1)] + arc(s * 0.33, -0.12, 0.04, 0.05, 0, -180)[1:-1], (140, 200, 255, 255), (40, 90, 160, 255), 0.012)
    if 'stream' in ex:
        for s in (-1, 1):
            x0, y0 = P(s * 0.33 - 0.035, 0.0); x1, y1 = P(s * 0.33 + 0.035, -0.95)
            d.rectangle([x0, y0, x1, y1], fill=(140, 200, 255, 230))
    if 'zzz' in ex:
        pass

def base_layer(d, st):
    if st.get('blush', False):
        for s in (-1, 1): ell(d, s * 0.47, -0.17, 0.12, 0.07, fill=st.get('blush_col', (240, 120, 130, 120)))
    if st.get('stubble'):
        import random; rnd = random.Random(7)
        for i in range(140):
            a = rnd.uniform(-1.0, 1.0); r = rnd.uniform(0.0, 1.0)
            x = a * 0.55; z = -0.28 - 0.42 * r * (1 - 0.6 * abs(a))
            if x * x + (z + 0.05) ** 2 < 0.8 and not (abs(x) < 0.2 and -0.47 < z < -0.25):
                ell(d, x, z, 0.008, 0.008, fill=(60, 40, 40, 170))
    if st.get('wrinkles'):
        for k in range(3):
            line(d, arc(0, 0.38 + 0.07 * k, 0.22 - 0.03 * k, 0.03, 200, 340), 0.012, (120, 70, 60, 255))
        for s in (-1, 1):
            for k in range(2):
                line(d, [(s * 0.46, 0.1 - 0.05 * k), (s * 0.52, 0.08 - 0.06 * k)], 0.011, (120, 70, 60, 255))
            line(d, arc(s * EX, EZ - 0.11, 0.07, 0.03, 200, 340), 0.011, (120, 70, 60, 255))
    if st.get('freckles'):
        for s in (-1, 1):
            for k in range(4): ell(d, s * (0.4 + 0.05 * (k % 2)), -0.07 - 0.04 * (k // 2), 0.01, 0.01, fill=(170, 100, 70, 200))

EXPR = {
    #            eyes       brows      mouth     extras
    'neutral': ('lid',     'neutral', 'line',   ()),
    'smug':    ('lid',     'smug',    'smirk',  ()),
    'happy':   ('dot',     'up',      'smile',  ()),
    'laugh':   ('happy',   'up',      'laugh',  ()),
    'grin':    ('dot',     'up',      'open',   ()),
    'shock':   ('tiny',    'up',      'o',      ()),
    'scared':  ('wide',    'worried', 'wavy',   ('sweat',)),
    'scream':  ('tiny',    'up',      'scream', ('sweat',)),
    'sad':     ('sad',     'sad',     'frown',  ()),
    'cry':     ('squeeze', 'sad',     'wavy',   ('stream',)),
    'teary':   ('sad',     'sad',     'wavy',   ('tears',)),
    'angry':   ('angry',   'angry',   'grit',   ()),
    'worried': ('dot',     'worried', 'wavy',   ('sweat',)),
    'content': ('happy',   'neutral', 'chew',   ()),
    'calm':    ('closed',  'neutral', 'smile',  ()),
    'sleep':   ('closed',  'neutral', 'pout',   ()),
    'shiver':  ('squeeze', 'worried', 'grit',   ()),
    'dizzy':   ('spiral',  'up',      'tongue', ()),
    'dead':    ('x',       'none',    'tongue', ()),
    'mystic':  ('lid',     'up',      'smirk',  ()),
    'squint':  ('squeeze', 'angry',   'grit',   ()),
    'think':   ('lid',     'smug',    'pout',   ()),
    'talk':    ('lid',     'neutral', 'open',   ()),
    'talk2':   ('dot',     'up',      'grit',   ()),
}

def draw(st, expr, out):
    im = Image.new('RGBA', (SS, SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    e, b, m, ex = EXPR[expr]
    look = tuple(st.get('look', (0.0, 0.0)))
    base_layer(d, st); nose(d, st); eyes(d, e, st, look)
    if not st.get('nobrows'): brows(d, b, st)
    if not st.get('nomouth'): mouth(d, m, st)
    if st.get('mustache'):   # mustache drawn over the mouth top
        mc = tuple(st.get('mustache_col', (250, 250, 248, 255)))
        for sx in (-1, 1):
            pts = [(sx * 0.01, -0.205), (sx * 0.12, -0.215), (sx * 0.24, -0.25), (sx * 0.3, -0.32), (sx * 0.27, -0.33), (sx * 0.17, -0.285), (sx * 0.05, -0.27), (sx * 0.01, -0.26)]
            poly(d, pts, mc, INK, 0.014)
    extras(d, ex, st)
    if out is None: return im
    im = im.resize((1024, 1024), Image.LANCZOS); im.save(out)

def atlas(st, out, cell=640, cols=6):
    names = list(EXPR); rows = (len(names) + cols - 1) // cols
    A = Image.new('RGBA', (cell * cols, cell * rows), (0, 0, 0, 0))
    for i, ex in enumerate(names):
        im = draw(st, ex, None).resize((cell, cell), Image.LANCZOS)
        A.paste(im, ((i % cols) * cell, (i // cols) * cell))
    A.save(out); json.dump({'cols': cols, 'rows': rows, 'names': names}, open(out[:-4] + '.json', 'w'))

if __name__ == '__main__':
    outdir, key, stj = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
    sk = stj.get('skin', '#F2C9A0').lstrip('#'); stj['skin_rgba'] = (0, 0, 0, 0)
    if 'brow_col' in stj and isinstance(stj['brow_col'], list): stj['brow_col'] = tuple(stj['brow_col'])
    os.makedirs(outdir, exist_ok=True)
    if os.environ.get('ATLAS'):
        atlas(stj, os.path.join(outdir, f'{key}_atlas.png')); print('atlas', key); sys.exit(0)
    for ex in (sys.argv[4:] or list(EXPR)):
        draw(stj, ex, os.path.join(outdir, f'{key}_{ex}.png'))
    print('faces', key, len(sys.argv[4:]) or len(EXPR))
