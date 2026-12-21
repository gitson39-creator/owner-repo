# K19 YAMAGUCHI: painted, saturated KING-style textures. python3 mktex.py  -> tex/
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'tex'); os.makedirs(D, exist_ok=True)
FD = os.path.join(HERE, '..', 'fonts')
def F(s, w='Black'): return ImageFont.truetype(os.path.join(FD, f'Montserrat-{w}.ttf'), s)
def hx(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def sh(c, k): c = hx(c) if isinstance(c, str) else c; return tuple(max(0, min(255, int(x * k))) for x in c[:3]) + (255,)
def save(im, n, blur=0.8): (im.filter(ImageFilter.GaussianBlur(blur)) if blur else im).convert('RGB').save(os.path.join(D, n + '.png'))
R = random.Random(19)
INK = hx('#3A120A')
def noise(im, amt=10, n=6000, size=(2, 6)):
    d = ImageDraw.Draw(im); W, H = im.size
    for i in range(n):
        x, y = R.uniform(0, W), R.uniform(0, H); r = R.uniform(*size); k = R.uniform(-amt, amt)
        c = im.getpixel((int(x) % W, int(y) % H)); d.ellipse([x - r, y - r, x + r, y + r], fill=tuple(max(0, min(255, int(v + k))) for v in c[:3]))
def blotch(im, n=40, k=0.82, rr=(30, 90)):
    ov = Image.new('L', im.size, 0); d = ImageDraw.Draw(ov); W, H = im.size
    for i in range(n):
        x, y = R.uniform(0, W), R.uniform(0, H); r = R.uniform(*rr); d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=int(255 * R.uniform(0.3, 0.8)))
    ov = ov.filter(ImageFilter.GaussianBlur(rr[0] * 0.5))
    dark = Image.eval(im.convert('RGB'), lambda v: int(v * k)).convert('RGBA'); im.paste(Image.composite(dark, im, ov))
def ct(d, cx, cy, txt, font, fill, stroke=0, sc=None):
    b = d.textbbox((0, 0), txt, font=font, stroke_width=stroke); w, h = b[2] - b[0], b[3] - b[1]
    d.text((cx - w / 2 - b[0], cy - h / 2 - b[1]), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=sc)
def clouds(d, W, ys, col='#FFFFFF', n=6, s=1.0):
    for k in range(n):
        x, y = R.uniform(0, W), R.uniform(*ys)
        for j in range(4): d.ellipse([x + j * 60 * s - 80 * s, y - (30 + 18 * (j % 2)) * s, x + j * 60 * s + 80 * s, y + 40 * s], fill=hx(col))
def vgrad(im, top, bot, y1=None):
    d = ImageDraw.Draw(im); W, H = im.size; y1 = y1 or H; a, b = hx(top), hx(bot)
    for y in range(y1): u = y / max(1, y1 - 1); d.line([(0, y), (W, y)], fill=tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3)) + (255,))

# ===================================================================== walls / floors
def planks(name, base, vert=False):
    im = Image.new('RGBA', (1024, 1024), hx(base)); d = ImageDraw.Draw(im)
    for k in range(8):
        c = sh(base, R.uniform(0.82, 1.12)); a, b = k * 128, (k + 1) * 128
        d.rectangle([a, 0, b, 1024] if vert else [0, a, 1024, b], fill=c)
        d.line([(a, 0), (a, 1024)] if vert else [(0, a), (1024, a)], fill=sh(base, 0.5), width=6)
        for j in range(14):
            p = R.uniform(0, 1024); q = R.uniform(a + 10, b - 10)
            d.line([(q, p), (q + R.uniform(-4, 4), p + 80)] if vert else [(p, q), (p + 80, q + R.uniform(-4, 4))], fill=sh(base, 0.75), width=3)
    noise(im, 8); save(im, name, 0.8)
def bricks(name, base, mortar, bw=200, bh=72):
    im = Image.new('RGBA', (1024, 1024), hx(mortar)); d = ImageDraw.Draw(im)
    for y in range(0, 1024, bh):
        for x in range(-bw, 1024 + bw, bw):
            ox = bw // 2 if (y // bh) % 2 else 0; d.rectangle([x + ox + 6, y + 6, x + ox + bw - 6, y + bh - 6], fill=sh(base, R.uniform(0.82, 1.12)))
    blotch(im, 30, 0.88); noise(im, 9); save(im, name, 0.9)
def ground(name, base, n=90, k=0.85, rr=(30, 120), spots=None):
    im = Image.new('RGBA', (1024, 1024), hx(base)); blotch(im, n, k, rr)
    if spots:
        d = ImageDraw.Draw(im)
        for i in range(300): x, y = R.uniform(0, 1024), R.uniform(0, 1024); r = R.uniform(3, 9); d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=sh(spots, R.uniform(0.8, 1.15)))
    noise(im, 9); save(im, name, 1.0)
def cobbles(name, base):
    im = Image.new('RGBA', (1024, 1024), hx('#3A3632')); d = ImageDraw.Draw(im)
    for y in range(0, 1024, 64):
        for x in range(-64, 1088, 96):
            ox = 48 if (y // 64) % 2 else 0; d.rounded_rectangle([x + ox + 5, y + 5, x + ox + 91, y + 59], 16, fill=sh(base, R.uniform(0.8, 1.15)))
    blotch(im, 40, 0.85); noise(im, 10); save(im, name, 1.0)
def plaster(name, base, stripes=None):
    im = Image.new('RGBA', (1024, 1024), hx(base)); d = ImageDraw.Draw(im)
    if stripes:
        for x in range(0, 1024, 128): d.rectangle([x, 0, x + 40, 1024], fill=hx(stripes))
        for x in range(64, 1024, 128):
            for y in range(40, 1024, 120): d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=hx(stripes))
    blotch(im, 40, 0.88); noise(im, 7); save(im, name, 1.0)
def sign(name, txt, bg, fg, w=1024, h=384, size=170, border='#2A1A14', sub=None, subc=None):
    im = Image.new('RGBA', (w, h), hx(bg)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 10, w - 10, h - 10], 30, outline=hx(border), width=18)
    if sub: ct(d, w / 2, h * 0.4, txt, F(size, 'Black'), hx(fg)); ct(d, w / 2, h * 0.78, sub, F(int(size * 0.36), 'ExtraBold'), hx(subc or fg))
    else: ct(d, w / 2, h / 2, txt, F(size, 'Black'), hx(fg))
    noise(im, 4, 1200); save(im, name, 0.5)

planks('planks', '#9A6232'); planks('bunkwood', '#8A6A44', vert=True); planks('door', '#6A4A2A', vert=True)
bricks('brick', '#B0503A', '#8A7A6A'); bricks('ovenbrick', '#C8643A', '#5A3A2A', 150, 60)
ground('gravel', '#8A8478', spots='#6A645A'); ground('mud', '#7A6A54', spots='#5A4C3A'); ground('rubble', '#8A7E70', 120, 0.8, spots='#5A5048')
ground('grass', '#6AB04A', spots='#4E8A36')
cobbles('cobble', '#8A847C')
plaster('wallpaper', '#E8D8B0', '#C8A878'); plaster('cellwall', '#8A9090'); plaster('bakewall', '#E8DCC4'); plaster('officewall', '#C8D4C0', '#AABAA0')
plaster('greywall', '#A8A49C')
# vehicle paint
im = Image.new('RGBA', (1024, 1024), hx('#6A7068')); blotch(im, 50, 0.86, (40, 140)); noise(im, 8); save(im, 'greypaint', 1.0)
im = Image.new('RGBA', (1024, 1024), hx('#8A8A72')); d = ImageDraw.Draw(im)
for x in range(0, 1024, 8): d.line([(x, 0), (x, 1024)], fill=sh('#8A8A72', R.uniform(0.92, 1.05)), width=4)
blotch(im, 30, 0.9); noise(im, 6); save(im, 'canvas', 1.0)

plaster('officewall2', '#E8E0C8', '#D8CCAA'); ground('earth', '#7A5A3A', 80, 0.8, spots='#5A4028')
# tatami + shoji
im = Image.new('RGBA', (1024, 1024), hx('#C8C080')); d = ImageDraw.Draw(im)
for y in range(0, 1024, 6): d.line([(0, y), (1024, y)], fill=sh('#C8C080', R.uniform(0.9, 1.06)), width=3)
for x in (0, 512): d.rectangle([x, 0, x + 30, 1024], fill=hx('#3A5A3A'))
noise(im, 5); save(im, 'tatami', 0.8)
im = Image.new('RGBA', (1024, 1024), hx('#F4EEDC')); d = ImageDraw.Draw(im)
for x in range(0, 1025, 128): d.rectangle([x - 8, 0, x + 8, 1024], fill=hx('#6A4A2A'))
for y in range(0, 1025, 170): d.rectangle([0, y - 8, 1024, y + 8], fill=hx('#6A4A2A'))
noise(im, 4); save(im, 'shoji', 0.8)
W_, H_ = 2048, 1024
def jhouse(d, x, base, w, h, roof='#3A3A48', wall=None):
    wall = wall or R.choice(['#E8DCC0', '#D8C8A8', '#C8A880', '#E8E0D0'])
    d.rectangle([x, base - h, x + w, base], fill=hx(wall), outline=INK, width=5)
    for k in range(int(w // 60)): d.line([(x + 30 + 60 * k, base - h), (x + 30 + 60 * k, base)], fill=hx('#6A4A2A'), width=4)
    d.polygon([(x - 30, base - h + 6), (x + w + 30, base - h + 6), (x + w - 10, base - h - 50), (x + 10, base - h - 50)], fill=hx(roof), outline=INK)
    d.arc([x - 50, base - h - 20, x + 10, base - h + 30], 270, 360, fill=hx(roof), width=10); d.arc([x + w - 10, base - h - 20, x + w + 50, base - h + 30], 180, 270, fill=hx(roof), width=10)
# HIROSHIMA street backdrop: morning, mountains, wooden houses, a domed hall far away
im = Image.new('RGBA', (W_, H_)); vgrad(im, '#7AB8F0', '#F4E8D0', 720); d = ImageDraw.Draw(im)
clouds(d, W_, (60, 240))
d.polygon([(0, 640), (300, 470), (620, 560), (980, 420), (1320, 540), (1700, 450), (2048, 560), (2048, 760), (0, 760)], fill=hx('#8AA0B0'))
d.ellipse([1500, 470, 1640, 560], fill=hx('#7A8A6A'), outline=INK, width=5); d.rectangle([1460, 520, 1680, 660], fill=hx('#D8C8A0'), outline=INK, width=5)
x = 0
while x < W_:
    w = R.randint(200, 300); h = R.randint(200, 330); jhouse(d, x + 30, H_, w, h); x += w + 70
noise(im, 5, 4000); save(im, 'hiro_bg', 1.2)
# NAGASAKI office window view: harbour, hills, cranes
im = Image.new('RGBA', (W_, H_)); vgrad(im, '#8AC4F0', '#F4ECD8', 640); d = ImageDraw.Draw(im)
clouds(d, W_, (60, 240))
d.polygon([(0, 560), (400, 380), (800, 480), (1200, 360), (1600, 470), (2048, 400), (2048, 1024), (0, 1024)], fill=hx('#5E8A56'))
d.rectangle([0, 760, W_, 1024], fill=hx('#3A7AB0'))
for cx in (300, 700, 1500): d.line([(cx, 760), (cx, 520), (cx + 160, 520)], fill=hx('#C8402A'), width=14); d.line([(cx + 160, 520), (cx + 160, 600)], fill=hx('#3A3A3A'), width=4)
for k in range(30): x_, y_ = R.uniform(0, W_), R.uniform(470, 720); d.rectangle([x_, y_, x_ + 40, y_ + 28], fill=hx(R.choice(['#E8DCC0', '#C8A880', '#D8C8A8'])), outline=INK, width=3)
noise(im, 5, 4000); save(im, 'naga_bg', 1.2)
# countryside (train): rice fields, mountains
im = Image.new('RGBA', (W_, H_)); vgrad(im, '#9AD0F4', '#F4ECD8', 600); d = ImageDraw.Draw(im)
clouds(d, W_, (60, 260))
d.polygon([(0, 600), (350, 380), (700, 520), (1100, 340), (1500, 500), (2048, 420), (2048, 1024), (0, 1024)], fill=hx('#6A9AA8'))
for k in range(6): y_ = 640 + 60 * k; d.rectangle([0, y_, W_, y_ + 56], fill=hx(['#8AC85A', '#7AB84A', '#9AD06A'][k % 3]))
noise(im, 5, 4000); save(im, 'country_bg', 1.2)
# city seen from above (bomb scene)
im = Image.new('RGBA', (2048, 2048), hx('#8A9A6A')); d = ImageDraw.Draw(im)
d.polygon([(0, 900), (2048, 1100), (2048, 1260), (0, 1060)], fill=hx('#4A8AC0'))
d.polygon([(900, 0), (1060, 0), (1260, 2048), (1100, 2048)], fill=hx('#4A8AC0'))
for k in range(900):
    x_, y_ = R.uniform(0, 2048), R.uniform(0, 2048); w = R.uniform(20, 46)
    d.rectangle([x_, y_, x_ + w, y_ + w * 0.7], fill=hx(R.choice(['#5A5A6A', '#6A4A3A', '#D8C8A8', '#3A3A48'])))
for k in range(0, 2048, 160): d.line([(k, 0), (k + 100, 2048)], fill=hx('#C8C0A8'), width=10); d.line([(0, k), (2048, k - 80)], fill=hx('#C8C0A8'), width=10)
noise(im, 6, 6000); save(im, 'city_top', 1.0)
# clock 8:15
im = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.ellipse([10, 10, 502, 502], fill=hx('#F8F4E8'), outline=INK, width=20)
for k in range(12): a = k * math.pi / 6; d.line([(256 + 200 * math.sin(a), 256 - 200 * math.cos(a)), (256 + 230 * math.sin(a), 256 - 230 * math.cos(a))], fill=INK, width=12)
a = (8 + 15 / 60) * math.pi / 6; d.line([(256, 256), (256 + 120 * math.sin(a), 256 - 120 * math.cos(a))], fill=INK, width=22)
a = 15 / 60 * 2 * math.pi; d.line([(256, 256), (256 + 190 * math.sin(a), 256 - 190 * math.cos(a))], fill=INK, width=14)
d.ellipse([236, 236, 276, 276], fill=hx('#C8202A')); im.save(os.path.join(D, 'clock815.png'))
# hanko (personal stamp) icon
im = Image.new('RGBA', (512, 512), hx('#F4EEDC')); d = ImageDraw.Draw(im)
d.rounded_rectangle([60, 60, 452, 452], 40, outline=hx('#C8202A'), width=30)
ct(d, 256, 180, '山', F(170, 'Black'), hx('#C8202A')) if False else None
d.rectangle([140, 140, 372, 372], outline=hx('#C8202A'), width=22); d.line([(256, 140), (256, 372)], fill=hx('#C8202A'), width=22); d.line([(140, 256), (372, 256)], fill=hx('#C8202A'), width=22)
save(im, 'hanko', 0.5)
# banner
im = Image.new('RGBA', (2048, 512), hx('#FFFFFF')); d = ImageDraw.Draw(im); d.rectangle([12, 12, 2036, 500], outline=hx('#1A2A5A'), width=24)
ct(d, 1024, 256, 'NEVER AGAIN', F(230, 'Black'), hx('#1A2A5A')); noise(im, 3, 1500); save(im, 'banner', 0.5)
# station board
def board(name, txt):
    im = Image.new('RGBA', (1024, 320), hx('#FFFFFF')); d = ImageDraw.Draw(im); d.rectangle([10, 10, 1014, 310], outline=INK, width=16)
    d.rectangle([10, 230, 1014, 310], fill=hx('#2A6A3A')); ct(d, 512, 125, txt, F(130, 'Black'), hx('#1A1414')); save(im, name, 0.5)
board('st_naga', 'NAGASAKI'); board('st_hiro', 'HIROSHIMA')
# certificate
im = Image.new('RGBA', (768, 1024), hx('#F8F0DC')); d = ImageDraw.Draw(im); d.rectangle([20, 20, 748, 1004], outline=hx('#B8902A'), width=22)
ct(d, 384, 170, 'CERTIFIED', F(90, 'Black'), hx('#1A1414')); ct(d, 384, 270, 'SURVIVOR', F(90, 'Black'), hx('#1A1414'))
ct(d, 384, 450, 'HIROSHIMA', F(80, 'Black'), hx('#C8202A')); ct(d, 384, 560, '+', F(90, 'Black'), hx('#1A1414')); ct(d, 384, 670, 'NAGASAKI', F(80, 'Black'), hx('#C8202A'))
d.ellipse([290, 780, 478, 968], fill=hx('#C8202A')); noise(im, 3, 1500); save(im, 'cert', 0.5)
# pop signs
sign('sign_aug6', 'AUG 6, 1945', '#F4EAD0', '#1A1414', size=130, sub='HIROSHIMA', subc='#C8202A')
sign('sign_aug9', 'AUG 9, 1945', '#F4EAD0', '#1A1414', size=130, sub='NAGASAKI', subc='#C8202A')
sign('sign_815', '8:15 AM', '#1A1414', '#FFE27A', size=190, border='#FFE27A')
sign('sign_3km', '3 KM', '#FFFFFF', '#C8202A', size=220, border='#C8202A')
sign('sign_again', 'AGAIN!', '#FFE27A', '#C8202A', size=200, border='#C8202A')
sign('sign_both', '2 BOMBS', '#FFFFFF', '#1A1414', size=170, sub='1 SURVIVOR', subc='#C8202A')
sign('sign_93', '93', '#FFFFFF', '#2A6A3A', w=512, h=384, size=240, border='#2A6A3A')
sign('sign_q', '???', '#FFFFFF', '#1A1414', w=512, h=384, size=200)
print('tex ok', len(os.listdir(D)))
