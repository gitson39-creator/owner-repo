# 2D UI shots (RAINBOW s22): written straight into frames/ as f%04d.jpg at render size. usage: python3 mkui.py <shots.json> <outdir> [W]
import os, sys, json, math
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(os.path.dirname(R), 'fonts')
SHOTS = json.load(open(sys.argv[1])); OUT = sys.argv[2]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 720; H = W * 16 // 9
os.makedirs(OUT, exist_ok=True); FPS = 30; k = W / 720
def F(size, w=b'Black'):
    f = ImageFont.truetype(os.path.join(FD, 'Montserrat-VF.ttf'), int(size * k))
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
def ct(d, cx, cy, t, f, fill):
    b = d.textbbox((0, 0), t, font=f); d.text((cx - (b[2] - b[0]) / 2 - b[0], cy - (b[3] - b[1]) / 2 - b[1]), t, font=f, fill=fill)
def S(x): return int(x * k)
def counter(u, label_top, label_bot, val_to, unit=''):
    im = Image.new('RGB', (W, H), '#000000'); d = ImageDraw.Draw(im)
    ct(d, W / 2, S(470), label_top, F(50), '#FF5A36')
    v = int(round(val_to * min(1.0, u)))
    ct(d, W / 2, S(620), '{:,}'.format(v) + unit, F(150), '#FFFFFF'); ct(d, W / 2, S(770), label_bot, F(46), '#BFBFC6'); return im
def ui_broccoli(t, dur): return counter(t / (dur * 0.85), 'BROCCOLI SKIPPED', 'YEARS', 100)
def ui_years(t, dur): return counter(t / (dur * 0.8), 'YEARS SKIPPED', 'OF YOUR LIFE', 87)
def ui_noskip(t, dur):
    im = Image.new('RGB', (W, H), '#E9E9E7'); d = ImageDraw.Draw(im)
    d.rectangle([0, S(330), W, S(330) + W * 9 // 16], fill='#FFFFFF'); ct(d, W / 2, S(480), 'BUY SOCKS', F(90), '#2D63C8'); ct(d, W / 2, S(560), 'socks socks socks', F(34, b'Bold'), '#5A5A64')
    d.rectangle([0, S(330) + W * 9 // 16 - S(54), W, S(330) + W * 9 // 16], fill='#1E1E24'); d.text((S(20), S(330) + W * 9 // 16 - S(46)), 'Ad 1 of 1 · 1:59:5%d' % (9 - int(t) % 10), font=F(30, b'Bold'), fill='#F7EB6B')
    d.rounded_rectangle([S(400), S(620), S(690), S(690)], S(35), fill='#9A9AA2'); ct(d, S(545), S(655), 'Skip Ad  ▶', F(34, b'Bold'), '#E9E9E7')
    ct(d, W / 2, S(860), 'This ad cannot', F(64), '#B0123E'); ct(d, W / 2, S(940), 'be skipped.', F(64), '#B0123E'); return im
def ui_suntue(t, dur):
    im = Image.new('RGB', (W, H), '#E9E9E7'); d = ImageDraw.Draw(im)
    ct(d, W / 2, S(400), 'CALENDAR', F(60), '#E0287A')
    days = [('SUN', '#2B2B33'), ('MON', '#B0123E'), ('TUE', '#2B2B33')]; xs = [S(150), S(360), S(570)]
    for (dn, c), x in zip(days, xs):
        d.rounded_rectangle([x - S(90), S(520), x + S(90), S(760)], S(24), fill='#FFFFFF'); ct(d, x, S(580), dn, F(46), c)
        ct(d, x, S(680), {'SUN': '7', 'MON': '8', 'TUE': '9'}[dn], F(80), '#2B2B33')
    u = min(1.0, max(0.0, (t - 0.2) / 0.25))
    if u > 0:
        x = xs[1]; d.line([(x - S(90), S(520)), (x - S(90) + S(180) * u, S(520) + S(240) * u)], fill='#E2382E', width=S(16)); d.line([(x + S(90), S(520)), (x + S(90) - S(180) * u, S(520) + S(240) * u)], fill='#E2382E', width=S(16))
    ct(d, W / 2, S(880), 'SUNDAY  →  TUESDAY', F(52), '#2B2B33'); return im
def ui_messages(t, dur):
    im = Image.new('RGB', (W, H), '#E9E9E7'); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, S(220)], fill='#FFFFFF'); ct(d, W / 2, S(150), 'Messages (9,999+)', F(52), '#1E1E24')
    n = 2 + int(t / 0.15); msgs = ['skip my monday pls', 'can u skip my homework', 'SKIP MY MONDAY', 'skip math pls!!', 'skip my dentist', 'pls skip monday 🙏', 'skip it skip it', 'monday again :(', 'SKIP PLEASE']
    for i in range(min(n, 9)):
        y = S(260) + i * S(108); d.ellipse([S(30), y, S(110), y + S(80)], fill=['#FF8FC0', '#F2C12E', '#4FB862', '#8FB4F0', '#E2382E'][i % 5])
        d.rounded_rectangle([S(130), y, S(130) + S(520), y + S(82)], S(36), fill='#D9D9DE'); d.text((S(160), y + S(20)), msgs[i % len(msgs)].replace('🙏', ''), font=F(32, b'Bold'), fill='#1E1E24')
    return im
def ui_boring(t, dur):
    im = Image.new('RGB', (W, H), '#000000'); d = ImageDraw.Draw(im)
    top = S(380); vh = W * 9 // 16; d.rectangle([0, top, W, top + vh], fill='#28304A'); d.ellipse([S(270), top + S(60), S(450), top + S(240)], fill='#F3E3C6'); d.rectangle([S(285), top + S(240), S(435), top + vh], fill='#8E3A4A')
    u = 0.18 if t < 0.35 else 0.18 + 0.62 * min(1.0, (t - 0.35) / 0.15)
    by = top + vh + S(60); d.rectangle([S(40), by, W - S(40), by + S(14)], fill='#5A5A64'); d.rectangle([S(40), by, S(40) + (W - S(80)) * u, by + S(14)], fill='#E2382E')
    d.ellipse([S(40) + (W - S(80)) * u - S(16), by - S(9), S(40) + (W - S(80)) * u + S(16), by + S(23)], fill='#E2382E')
    bx0 = S(40) + (W - S(80)) * 0.2; bx1 = S(40) + (W - S(80)) * 0.78; d.rectangle([bx0, by + S(40), bx1, by + S(90)], fill='#F7EB6B'); ct(d, (bx0 + bx1) / 2, by + S(65), 'BORING PART', F(34), '#1E1E24')
    if t >= 0.35: ct(d, W / 2, by + S(200), 'SKIPPED', F(70), '#FFFFFF')
    return im
def ui_fineprint(t, dur):
    im = Image.new('RGB', (W, H), '#F3EDDC'); d = ImageDraw.Draw(im)
    d.rectangle([S(250), S(380), S(470), S(450)], outline='#1E1E24', width=S(4)); ct(d, S(360), S(415), 'Max', F(40, b'Bold'), '#1E1E24')
    lines = ['EVERY SECOND', 'YOU SKIP COMES', 'OUT OF YOUR', 'OWN LIFE.']
    for i, ln in enumerate(lines):
        y = S(540) + i * S(96); f = F(62); b = d.textbbox((0, 0), ln, font=f); w = b[2] - b[0]
        d.rectangle([W / 2 - w / 2 - S(12), y - S(40), W / 2 + w / 2 + S(12), y + S(44)], fill='#F7EB6B'); ct(d, W / 2, y, ln, f, '#1E1E24')
    return im
FN = {'ui_broccoli': ui_broccoli, 'ui_years': ui_years, 'ui_noskip': ui_noskip, 'ui_suntue': ui_suntue, 'ui_messages': ui_messages, 'ui_boring': ui_boring, 'ui_fineprint': ui_fineprint}
n = 0
for s in SHOTS:
    if not s['ui']: continue
    f0 = int(math.ceil(s['t'] * FPS - 1e-6)); f1 = int(math.ceil(s['end'] * FPS - 1e-6))
    for f in range(f0, f1):
        FN[s['name']](f / FPS - s['t'], s['dur']).save(os.path.join(OUT, 'f%04d.jpg' % f), quality=95); n += 1
print('ui frames', n)
