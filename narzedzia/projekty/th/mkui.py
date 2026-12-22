# 2D UI shots (BuyAnything app, full frame), written straight into frames/ as f%04d.jpg at render size.
# usage: python3 mkui.py <shots.json> <outdir> [W]
import os, sys, json, math
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(os.path.dirname(R), 'fonts')
SHOTS = json.load(open(sys.argv[1])); OUT = sys.argv[2]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 720; H = W * 16 // 9
os.makedirs(OUT, exist_ok=True); FPS = 30; k = W / 720
WD = json.load(open(os.path.join(R, 'work/timing.json')))['words']
_FC = {}
def F(size, w='Black'):
    key = (size, w)
    if key not in _FC: _FC[key] = ImageFont.truetype(os.path.join(FD, 'Montserrat-%s.ttf' % w), max(6, int(size * k)))
    return _FC[key]
def S(x): return int(round(x * k))
def ct(d, cx, cy, t, f, fill):
    b = d.textbbox((0, 0), t, font=f); d.text((cx - (b[2] - b[0]) / 2 - b[0], cy - (b[3] - b[1]) / 2 - b[1]), t, font=f, fill=fill)
def words_in(s):   # onset times (relative to the shot) of the words spoken during the shot
    return [w['t0'] - s['t'] for w in WD if s['t'] - 0.05 <= w['t0'] < s['end'] - 0.02]
ORANGE = '#FF5A36'; BG = '#EEEEF0'; INK = '#1E1E24'; GREY = '#6A6A74'; GREEN = '#2E9A44'
def app(title='BuyAnything', col=ORANGE):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, S(170)], fill=col); ct(d, W / 2, S(100), title, F(54), '#FFFFFF'); return im, d
def head(d, cx, cy, r, hair='#6B4226', shirt='#D92B2F', face='smile', beard=False, bow=None):
    d.rounded_rectangle([cx - r, cy + r * 1.05, cx + r, cy + r * 2.4], S(10), fill=shirt)
    d.rounded_rectangle([cx - r * 0.85, cy - r, cx + r * 0.85, cy + r], int(r * 0.45), fill='#F3E3C6')
    d.chord([cx - r * 0.95, cy - r * 1.25, cx + r * 0.95, cy + r * 0.2], 180, 360, fill=hair)
    if bow: d.polygon([(cx + r * 0.3, cy - r * 0.95), (cx + r * 0.75, cy - r * 1.2), (cx + r * 0.75, cy - r * 0.7)], fill=bow)
    ey = cy - r * 0.05; er = r * 0.11
    if face == 'sleep':
        for ex in (cx - r * 0.33, cx + r * 0.33): d.arc([ex - er * 1.6, ey - er * 2, ex + er * 1.6, ey + er], 20, 160, fill=INK, width=max(2, int(r * 0.07)))
    else:
        for ex in (cx - r * 0.33, cx + r * 0.33): d.ellipse([ex - er, ey - er * 1.6, ex + er, ey + er * 1.6], fill=INK)
    if face == 'sad': d.arc([cx - r * 0.3, cy + r * 0.35, cx + r * 0.3, cy + r * 0.75], 200, 340, fill=INK, width=max(2, int(r * 0.07)))
    elif face == 'sleep': d.ellipse([cx - r * 0.1, cy + r * 0.4, cx + r * 0.1, cy + r * 0.55], fill=INK)
    else: d.arc([cx - r * 0.35, cy + r * 0.05, cx + r * 0.35, cy + r * 0.55], 20, 160, fill=INK, width=max(2, int(r * 0.07)))
    if beard: d.chord([cx - r * 0.8, cy + r * 0.15, cx + r * 0.8, cy + r * 1.3], 0, 180, fill='#E2E2E6')
RED = '#E2382E'; PAPER = '#FAFAF4'; LINE = '#B8D0E8'
def desk():
    im = Image.new('RGB', (W, H), '#C8955A'); d = ImageDraw.Draw(im)
    for y in range(0, H, S(64)): d.line([(0, y), (W, y + S(10))], fill='#B88448', width=S(4))
    return im, d
def paper(im, d, cx, cy, w, h, name, rot=0.0):
    pg = Image.new('RGBA', (w, h), PAPER); pd = ImageDraw.Draw(pg)
    for y in range(int(h * 0.2), h, S(40)): pd.line([(S(20), y), (w - S(20), y)], fill=LINE, width=S(3))
    pd.line([(S(70), 0), (S(70), h)], fill='#F2A0A0', width=S(3)); pd.text((S(90), S(30)), 'Name: ' + name, font=F(34, 'Bold'), fill=INK)
    return pg, pd
def paste_rot(im, pg, cx, cy, rot):
    pg = pg.rotate(rot, expand=True, resample=Image.BICUBIC); im.paste(pg, (int(cx - pg.size[0] / 2), int(cy - pg.size[1] / 2)), pg)
def paw(d, cx, cy, r, fill):
    d.ellipse([cx - r, cy - r * 0.6, cx + r, cy + r * 1.0], fill=fill)
    for dx, dy in ((-1.0, -1.15), (-0.36, -1.6), (0.36, -1.6), (1.0, -1.15)): d.ellipse([cx + dx * r - r * 0.32, cy + dy * r - r * 0.4, cx + dx * r + r * 0.32, cy + dy * r + r * 0.4], fill=fill)
def stamp_scale(t, t0): return max(1.0, 1.8 - (t - t0) / 0.09 * 0.8)
def grade(pd, w, h, txt, col, t, t0, size=300):
    if t < t0: return
    sc = stamp_scale(t, t0); f = F(int(size * sc)); ct(pd, w / 2, h * 0.52, txt, f, col)
def ui_aplus(t, dur, w):
    im, d = desk(); pw, ph = S(560), S(760); pg, pd = paper(im, d, W / 2, H / 2, pw, ph, 'BUDDY')
    pd.text((S(90), S(130)), '7 x 8 = woof', font=F(40, 'Bold'), fill='#2D63C8'); pd.text((S(90), S(200)), '2 + 2 = woof', font=F(40, 'Bold'), fill='#2D63C8')
    t0 = w[4] if len(w) > 4 else dur * 0.5
    grade(pd, pw, ph * 1.12, 'A+', RED, t, t0, 260)
    if t >= t0 + 0.1: paw(pd, pw * 0.78, ph * 0.86, S(46), '#8A5A30')
    paste_rot(im, pg, W / 2, H * 0.46, 4 - 2 * min(1, t / dur)); return im
def ui_tests(t, dur, w):
    im, d = desk(); n = 1 + int(t / 0.16)
    for i in range(min(n, 9)):
        pw, ph = S(300), S(400); pg, pd = paper(im, d, 0, 0, pw, ph, 'BUDDY'); ct(pd, pw / 2, ph * 0.58, 'A+', F(150), RED)
        cx = W / 2 + (i % 3 - 1) * S(215) + (S(12) if i // 3 == 1 else 0); cy = S(330) + (i // 3) * S(380)
        paste_rot(im, pg, cx, cy, [-8, 5, -3, 7, -6, 3, -4, 8, -2][i])
    return im
def ui_c(t, dur, w):
    im, d = desk(); pw, ph = S(560), S(760); pg, pd = paper(im, d, 0, 0, pw, ph, 'ME')
    pd.text((S(90), S(130)), '7 x 8 = 54', font=F(40, 'Bold'), fill='#2D63C8'); pd.text((S(90), S(200)), '2 + 2 = 5', font=F(40, 'Bold'), fill='#2D63C8')
    t0 = w[3] if len(w) > 3 else dur * 0.4
    grade(pd, pw, ph * 1.12, 'C', RED, t, t0, 300)
    if t >= t0 + 0.12: pd.text((S(330), S(640)), 'see me', font=F(36, 'Bold'), fill=RED)
    paste_rot(im, pg, W / 2, H * 0.46, -3); return im
def ui_votes(t, dur, w):
    im, d = app('CLASS ELECTION', '#2D63C8'); ct(d, W / 2, S(260), 'RESULTS', F(46, 'Bold'), GREY)
    u = min(1.0, max(0.0, (t - 0.1) / (dur * 0.55)))
    rows = [('BUDDY', u * 100, GREEN), ('MAX', 0, '#B0123E'), ('EVERYONE ELSE', 0, '#B0123E')]
    for i, (nm, v, c) in enumerate(rows):
        y = S(380) + i * S(250); d.text((S(60), y), nm, font=F(50), fill=INK)
        d.rounded_rectangle([S(60), y + S(80), W - S(60), y + S(160)], S(30), fill='#DCDCE4')
        if v > 0: d.rounded_rectangle([S(60), y + S(80), S(60) + (W - S(120)) * v / 100, y + S(160)], S(30), fill=c)
        b = '%d%%' % int(round(v)); ct(d, W - S(150), y + S(30), b, F(46), c)
        if i == 0: paw(d, S(300), y + S(32), S(22), '#8A5A30')
    if u >= 1.0:
        sc = max(1.0, 1.6 - (t - (0.1 + dur * 0.55)) / 0.08 * 0.6); st = Image.new('RGBA', (S(560), S(200)), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rectangle([S(8), S(8), S(552), S(192)], outline=GREEN, width=S(14)); ct(sd, S(280), S(102), 'WINNER!', F(110), GREEN)
        st = st.resize((int(st.size[0] * sc), int(st.size[1] * sc))).rotate(-10, expand=True); im.paste(st, (int(W / 2 - st.size[0] / 2), int(S(1120) - st.size[1] / 2)), st)
    return im
def ui_letter(t, dur, w):
    im = Image.new('RGB', (W, H), '#2D4AA8'); d = ImageDraw.Draw(im)
    for k in range(14): d.rectangle([0, k * S(100) + S(40), W, k * S(100) + S(60)], fill='#3A58B8')
    u = min(1.0, t / 0.25); cy = H / 2 + (1 - u) ** 2 * H * 0.8
    pg = Image.new('RGBA', (S(600), S(820)), PAPER); pd = ImageDraw.Draw(pg); pw, ph = pg.size
    ct(pd, pw / 2, S(70), 'THE WHITE HOUSE', F(44, 'ExtraBold'), '#1E2A5A'); pd.line([S(40), S(115), pw - S(40), S(115)], fill='#1E2A5A', width=S(4))
    lines = [('Dear Mom,', 0, 52, INK), ('FREE', 6, 170, RED), ('MY FRIEND!', 7, 78, RED)]
    for i, (ln, wi, sz, col) in enumerate(lines):
        y = [S(210), S(390), S(540)][i]
        if wi < len(w) and t >= w[wi] - 1e-3:
            sc = stamp_scale(t, w[wi]) if i else 1.0; ct(pd, pw / 2, y, ln, F(int(sz * sc)), col)
        else: ct(pd, pw / 2, y, ln, F(sz), '#D8D0BC')
    ct(pd, pw / 2, S(680), '- THE PRESIDENT', F(36, 'Bold'), INK)
    r = S(46); cx, cy2 = pw / 2, S(760)
    pts = [(cx + (r if i % 2 == 0 else r * 0.45) * math.cos(math.pi * i / 5 - math.pi / 2), cy2 + (r if i % 2 == 0 else r * 0.45) * math.sin(math.pi * i / 5 - math.pi / 2)) for i in range(10)]
    pd.polygon(pts, fill='#F2C12E')
    paste_rot(im, pg, W / 2, cy, -4 + 4 * u)
    return im
FN = {'ui_letter': ui_letter}
n = 0; only = sys.argv[4] if len(sys.argv) > 4 else None
for s in SHOTS:
    if not s['ui']: continue
    w = words_in(s)
    if only:   # preview: middle frame + per-word frames into OUT/ui_<name>_<k>.jpg
        for j, tt in enumerate([s['dur'] * 0.5] + [x + 0.05 for x in w]): FN[s['name']](tt, s['dur'], w).save(os.path.join(OUT, 'ui_%s_%d.jpg' % (s['name'], j)), quality=90); n += 1
        continue
    f0 = int(math.ceil(s['t'] * FPS - 1e-6)); f1 = int(math.ceil(s['end'] * FPS - 1e-6))
    for f in range(f0, f1):
        FN[s['name']](f / FPS - s['t'], s['dur'], w).save(os.path.join(OUT, 'f%04d.jpg' % f), quality=95); n += 1
print('ui frames', n)
