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
PHOTO = os.path.join(R, 'st', 'photo_max.jpg')
def photo_card(im, d, x0, y0, x1, y1):
    d.rounded_rectangle([x0, y0, x1, y1], S(26), fill='#DCE4EC')
    if os.path.exists(PHOTO):
        p = Image.open(PHOTO).convert('RGB'); pw, ph = p.size; tw, th = x1 - x0, y1 - y0
        sc = max(tw / pw, th / ph); p = p.resize((int(pw * sc) + 1, int(ph * sc) + 1)); ox = (p.size[0] - tw) // 2; oy = (p.size[1] - th) // 2
        p = p.crop((ox, oy, ox + tw, oy + th)); m = Image.new('L', (tw, th), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, tw - 1, th - 1], S(26), fill=255); im.paste(p, (x0, y0), m)
    else: head(d, (x0 + x1) / 2, (y0 + y1) / 2 - S(40), S(90), face='sleep')
def ui_listing(t, dur, w):
    im, d = app(); photo_card(im, d, S(60), S(220), S(660), S(700))
    n = sum(1 for x in w if x <= t + 1e-3)
    if n >= 1: d.text((S(60), S(730)), 'Little brother', font=F(62), fill=INK)
    if n >= 3: d.text((S(60), S(830)), '• Slightly used', font=F(44, 'Bold'), fill=GREY)
    if n >= 5: d.text((S(60), S(900)), '• Free burps included', font=F(44, 'Bold'), fill=GREY)
    d.text((S(60), S(990)), '$1.00', font=F(70), fill=GREEN)
    d.rounded_rectangle([S(420), S(1000), S(660), S(1080)], S(40), fill=ORANGE); ct(d, S(540), S(1040), 'BID', F(42), '#FFFFFF'); return im
def money(v): return '${:,}'.format(int(v))
def ui_bids(t, dur, w):
    im, d = app(); ct(d, W / 2, S(300), 'HIGHEST BID', F(46, 'Bold'), GREY)
    tg = [(0, 5), (2, 50), (4, 500)]; v = 1
    for wi, val in tg:
        if wi < len(w) and t >= w[wi]: v = val
    ct(d, W / 2, S(470), money(v), F(170), GREEN)
    names = ['coolguy99', 'pizza_lady', 'grandma_jo', 'xXninjaXx', 'bob_the_bid', 'luckyduck', 'mr_sock']
    nb = 3 + int(t / 0.12)
    for i in range(min(nb, 7)):
        y = S(640) + i * S(88); d.rounded_rectangle([S(50), y, W - S(50), y + S(74)], S(20), fill='#FFFFFF')
        d.text((S(80), y + S(18)), names[(nb - i) % 7], font=F(34, 'Bold'), fill=INK); bv = max(1, v - i * max(1, v // 12))
        b = d.textbbox((0, 0), money(bv), font=F(36)); d.text((W - S(80) - (b[2] - b[0]), y + S(16)), money(bv), font=F(36), fill=GREEN)
    return im
def ui_million(t, dur, w):
    im, d = app(); ct(d, W / 2, S(240), 'NEW BID FROM', F(44, 'Bold'), GREY)
    head(d, W / 2, S(460), S(70), hair='#1C1A1A', shirt='#E8B830'); d.rectangle([W / 2 - S(52), S(330), W / 2 + S(52), S(400)], fill='#141418'); d.rectangle([W / 2 - S(76), S(392), W / 2 + S(76), S(408)], fill='#141418')
    ct(d, W / 2, S(660), 'Richie', F(64), INK)
    u = min(1.0, max(0.0, (t - (w[1] if len(w) > 1 else 0.1)) / 0.35)); v = 500 + (1000000 - 500) * (u ** 2)
    ct(d, W / 2, S(820), money(v), F(120), GREEN)
    ts = w[4] if len(w) > 4 else dur - 0.4
    if t >= ts:
        sc = max(1.0, 1.6 - (t - ts) / 0.08 * 0.6); st = Image.new('RGBA', (S(560), S(220)), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rectangle([S(8), S(8), S(552), S(212)], outline='#C0181E', width=S(14)); ct(sd, S(280), S(112), 'SOLD!', F(130), '#C0181E')
        st = st.resize((int(st.size[0] * sc), int(st.size[1] * sc))).rotate(-12, expand=True); im.paste(st, (int(W / 2 - st.size[0] / 2), int(S(700) - st.size[1] / 2)), st)
    return im
KIDL = [('Twin brother', '$20', '#4FB862', '#1C1A1A'), ('Big sister', '$15', '#9A5AB8', '#7A3A1A'), ('Baby cousin', '$3', '#F2C12E', '#F2C45A'),
        ('Uncle Bob', '$8', '#2D63C8', '#5A3420'), ('Step brother', '$12', '#E2382E', '#1C1A1A'), ('Grandpa', '$40', '#8A6A4A', '#D8D8DC')]
def ui_kids(t, dur, w):
    im, d = app(); n = 1 + int(t / 0.22)
    for i in range(min(n, 6)):
        cx = S(190) + (i % 2) * S(340); cy = S(250) + (i // 2) * S(330)
        d.rounded_rectangle([cx - S(150), cy, cx + S(150), cy + S(300)], S(22), fill='#FFFFFF')
        nm, pr, sh, hc = KIDL[i]; head(d, cx, cy + S(95), S(55), hair=hc, shirt=sh, beard=(nm == 'Grandpa'))
        ct(d, cx, cy + S(230), nm, F(30), INK); ct(d, cx, cy + S(270), pr, F(30), GREEN)
    return im
def ui_family(t, dur, w):
    im, d = app(); i = 0
    for j, wi in enumerate((0, 1, 3)):
        if wi < len(w) and t >= w[wi] - 1e-3: i = j
    nm, pr, sh, hc, bd, bow = [('Brother', '$9', '#2D63C8', '#1C1A1A', False, None), ('Sister', '$7', '#FF8FC0', '#7A3A1A', False, '#FF6FAE'), ('Grandpa', '$40', '#8A6A4A', '#D8D8DC', True, None)][i]
    d.rounded_rectangle([S(60), S(230), S(660), S(830)], S(30), fill='#DCE4EC'); head(d, W / 2, S(450), S(130), hair=hc, shirt=sh, beard=bd, bow=bow)
    ct(d, W / 2, S(910), nm, F(80), INK); ct(d, W / 2, S(1010), pr, F(64), GREEN); return im
def ui_miazero(t, dur, w):
    im, d = app(col='#9A5AB8'); d.rounded_rectangle([S(60), S(220), S(660), S(700)], S(26), fill='#DCE4EC'); head(d, W / 2, S(400), S(110), hair='#3A2418', shirt='#9A5AB8', bow='#FF6FAE')
    d.text((S(60), S(730)), 'Big sister', font=F(62), fill=INK); d.text((S(60), S(830)), 'Bids: 0', font=F(52, 'Bold'), fill='#B0123E')
    d.text((S(60), S(920)), '$0.00', font=F(70), fill='#B0123E')
    if t > 0.25: d.rounded_rectangle([S(120), S(1040), S(600), S(1130)], S(40), fill='#B0123E'); ct(d, W / 2, S(1085), 'NO BIDS', F(50), '#FFFFFF')
    return im
def ui_fine(t, dur, w):
    im = Image.new('RGB', (W, H), '#F3EDDC'); d = ImageDraw.Draw(im)
    ct(d, W / 2, S(330), 'LISTING TERMS', F(40, 'Bold'), GREY); d.line([S(120), S(370), S(600), S(370)], fill=GREY, width=S(3))
    lines = [('BUYER GETS', 0), ('ONE YEAR OF FUN,', 2), ('THEN FIFTY YEARS', 6), ('OF POOL CLEANING.', 9)]
    for i, (ln, wi) in enumerate(lines):
        y = S(520) + i * S(120); f = F(56); b = d.textbbox((0, 0), ln, font=f); tw = b[2] - b[0]
        if wi < len(w) and t >= w[wi] - 1e-3:
            d.rectangle([W / 2 - tw / 2 - S(14), y - S(48), W / 2 + tw / 2 + S(14), y + S(52)], fill='#F7EB6B'); ct(d, W / 2, y, ln, f, INK)
        else: ct(d, W / 2, y, ln, f, '#C8C0AC')
    return im
FN = {'ui_listing': ui_listing, 'ui_bids': ui_bids, 'ui_million': ui_million, 'ui_kids': ui_kids, 'ui_family': ui_family, 'ui_miazero': ui_miazero, 'ui_fine': ui_fine}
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
