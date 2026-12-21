# K18 PILECKI: painted, saturated KING-style textures. python3 mktex.py  -> tex/
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'tex'); os.makedirs(D, exist_ok=True)
FD = os.path.join(HERE, '..', 'fonts')
def F(s, w='Black'): return ImageFont.truetype(os.path.join(FD, f'Montserrat-{w}.ttf'), s)
def hx(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def sh(c, k): c = hx(c) if isinstance(c, str) else c; return tuple(max(0, min(255, int(x * k))) for x in c[:3]) + (255,)
def save(im, n, blur=0.8): (im.filter(ImageFilter.GaussianBlur(blur)) if blur else im).convert('RGB').save(os.path.join(D, n + '.png'))
R = random.Random(18)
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

W_, H_ = 2048, 1024
# ---------------------------------------------------------------- WARSAW street backdrop (tenements, morning)
im = Image.new('RGBA', (W_, H_)); vgrad(im, '#8AC4F0', '#F4E0C0', 700); d = ImageDraw.Draw(im)
clouds(d, W_, (60, 260))
x = 0
while x < W_:
    w = R.randint(220, 330); h = R.randint(420, 620); col = R.choice(['#E8C890', '#D89A70', '#C8B8A0', '#E0A878', '#B8C0A8', '#E8D8B8'])
    d.rectangle([x, H_ - h, x + w, H_], fill=hx(col), outline=INK, width=6)
    d.polygon([(x - 6, H_ - h), (x + w + 6, H_ - h), (x + w - 20, H_ - h - 40), (x + 20, H_ - h - 40)], fill=hx('#8A4A3A'), outline=INK)
    for wy in range(H_ - h + 50, H_ - 120, 95):
        for wx in range(x + 28, x + w - 50, 70): d.rectangle([wx, wy, wx + 38, wy + 56], fill=hx('#4A6A8A'), outline=INK, width=4); d.line([(wx + 19, wy), (wx + 19, wy + 56)], fill=INK, width=3)
    d.rectangle([x + w // 2 - 34, H_ - 120, x + w // 2 + 34, H_], fill=hx('#5A3A24'), outline=INK, width=5)
    x += w + R.randint(0, 10)
noise(im, 5, 4000); save(im, 'warsaw_bg', 1.2)
# ---------------------------------------------------------------- CAMP backdrop: grey sky, rows of brick blocks, watchtowers
im = Image.new('RGBA', (W_, H_)); vgrad(im, '#6A7078', '#B8B4AC', 760); d = ImageDraw.Draw(im)
clouds(d, W_, (60, 300), '#8A8E94', 9, 1.6)
for k in range(7):
    x = 40 + k * 290; h = R.randint(230, 290)
    d.rectangle([x, H_ - 250 - h, x + 240, H_ - 250], fill=hx('#9A4A36'), outline=INK, width=6)
    d.polygon([(x - 10, H_ - 250 - h), (x + 250, H_ - 250 - h), (x + 120, H_ - 300 - h)], fill=hx('#5A3A30'), outline=INK)
    for wy in range(H_ - 230 - h, H_ - 290, 80):
        for wx in range(x + 20, x + 220, 50): d.rectangle([wx, wy, wx + 26, wy + 40], fill=hx('#2A2A30'))
d.rectangle([0, H_ - 250, W_, H_], fill=hx('#7A746A'))
for x in range(0, W_, 90):
    d.line([(x, H_ - 250), (x, H_ - 420)], fill=hx('#C8C4BC'), width=10); d.arc([x - 30, H_ - 450, x + 30, H_ - 390], 270, 360, fill=hx('#C8C4BC'), width=10)
for y in range(H_ - 410, H_ - 260, 26): d.line([(0, y), (W_, y)], fill=hx('#3A3A3A'), width=3)
for tx in (300, 1100, 1800):
    d.rectangle([tx, H_ - 560, tx + 22, H_ - 250], fill=hx('#4A3A2A')); d.rectangle([tx + 120, H_ - 560, tx + 142, H_ - 250], fill=hx('#4A3A2A'))
    d.rectangle([tx - 30, H_ - 660, tx + 172, H_ - 560], fill=hx('#5A4A3A'), outline=INK, width=6); d.polygon([(tx - 50, H_ - 660), (tx + 192, H_ - 660), (tx + 71, H_ - 730)], fill=hx('#3A2A20'), outline=INK)
noise(im, 6, 4000); save(im, 'camp_bg', 1.2)
# ---------------------------------------------------------------- NIGHT backdrop (escape): dark blue sky, moon, forest line, distant fence lights
im = Image.new('RGBA', (W_, H_)); vgrad(im, '#0E1430', '#2A3A6A', 760); d = ImageDraw.Draw(im)
for k in range(160): x, y = R.uniform(0, W_), R.uniform(0, 600); r = R.uniform(1.5, 3.5); d.ellipse([x - r, y - r, x + r, y + r], fill=hx('#F4F0D8'))
d.ellipse([1500, 110, 1650, 260], fill=hx('#FFF4C8')); d.ellipse([1540, 120, 1690, 250], fill=hx('#1A2244'))
for x in range(0, W_, 40):
    h = R.randint(160, 300); d.polygon([(x - 30, H_ - 200), (x + 20, H_ - 200 - h), (x + 70, H_ - 200)], fill=hx('#0E2A22'))
d.rectangle([0, H_ - 210, W_, H_], fill=hx('#1A2A2A'))
for x in range(60, W_, 240): d.ellipse([x - 10, H_ - 300, x + 10, H_ - 280], fill=hx('#FFE27A'))
noise(im, 4, 3000); save(im, 'night_bg', 1.2)
# ---------------------------------------------------------------- RUINS backdrop (1944): burning city, smoke, orange sky
im = Image.new('RGBA', (W_, H_)); vgrad(im, '#5A3A3A', '#F0A050', 760); d = ImageDraw.Draw(im)
for k in range(10):
    x, y = R.uniform(0, W_), R.uniform(100, 500); r = R.uniform(80, 160)
    for j in range(4): d.ellipse([x + j * r * 0.5 - r, y - r * 0.7 - (j % 2) * 20, x + j * r * 0.5 + r * 0.6, y + r * 0.5], fill=hx('#5A5050'))
x = 0
while x < W_:
    w = R.randint(180, 300); h = R.randint(260, 520); pts = [(x, H_), (x, H_ - h)]
    for j in range(6): pts.append((x + w * (j + 1) / 7, H_ - h + R.randint(-80, 60)))
    pts += [(x + w, H_ - h * R.uniform(0.5, 0.9)), (x + w, H_)]; d.polygon(pts, fill=hx('#4A3A34'), outline=INK)
    for wy in range(H_ - h + 90, H_ - 80, 90):
        for wx in range(x + 30, x + w - 40, 70): d.rectangle([wx, wy, wx + 32, wy + 48], fill=hx('#FF9A3A') if R.random() < 0.3 else hx('#1A1414'))
    x += w
noise(im, 5, 4000); save(im, 'ruins_bg', 1.2)
# ---------------------------------------------------------------- MEMORIAL backdrop: bright sky, trees, white-red flags
im = Image.new('RGBA', (W_, H_)); vgrad(im, '#7AC0F4', '#E8F4FF', 700); d = ImageDraw.Draw(im)
clouds(d, W_, (60, 300))
for x in range(0, W_, 150): d.ellipse([x - 120, H_ - 520, x + 120, H_ - 260], fill=hx('#4E9A46'), outline=INK, width=5); d.rectangle([x - 12, H_ - 300, x + 12, H_ - 200], fill=hx('#6A4A2A'))
d.rectangle([0, H_ - 220, W_, H_], fill=hx('#C8C4B8'))
for x in range(100, W_, 380):
    d.rectangle([x, H_ - 640, x + 10, H_ - 220], fill=hx('#E8E8E8')); d.rectangle([x + 10, H_ - 640, x + 190, H_ - 580], fill=hx('#FFFFFF')); d.rectangle([x + 10, H_ - 580, x + 190, H_ - 520], fill=hx('#D8202A'))
noise(im, 4, 3000); save(im, 'memorial_bg', 1.2)
# ---------------------------------------------------------------- flags, armband, patch
im = Image.new('RGBA', (1024, 640), hx('#FFFFFF')); d = ImageDraw.Draw(im); d.rectangle([0, 320, 1024, 640], fill=hx('#D8202A'))
for x in range(0, 1024, 120): d.line([(x, 0), (x + 40, 640)], fill=(0, 0, 0, 255) if False else sh('#FFFFFF', 0.95), width=10)
noise(im, 3, 800); save(im, 'flag_pl', 0.8)
im = Image.new('RGBA', (512, 256), hx('#FFFFFF')); d = ImageDraw.Draw(im); d.rectangle([0, 128, 512, 256], fill=hx('#D8202A')); save(im, 'armband', 0.5)
im = Image.new('RGBA', (768, 256), hx('#F4F0E4')); d = ImageDraw.Draw(im); d.rectangle([6, 6, 762, 250], outline=INK, width=8)
d.polygon([(40, 40), (220, 40), (130, 216)], fill=hx('#D8202A'), outline=INK); ct(d, 130, 95, 'P', F(80, 'Black'), hx('#1A1414'))
ct(d, 490, 128, '4859', F(150, 'Black'), hx('#1A1414')); save(im, 'patch', 0.5)
# ---------------------------------------------------------------- pop signs
sign('sign_1940', '1940', '#F4EAD0', '#1A1414', sub='POLAND', subc='#C8202A')
sign('sign_warsaw', 'WARSAW', '#F4EAD0', '#1A1414', sub='1940', subc='#C8202A')
sign('sign_1943', '1943', '#1E2440', '#FFE27A', border='#FFE27A')
sign('sign_1948', '1948', '#2A2A2A', '#F4F0E4', border='#C8202A')
sign('sign_4859', '4859', '#F4F0E4', '#1A1414', w=1024, h=384, size=230, border='#C8202A')
sign('sign_q', '???', '#FFFFFF', '#1A1414', w=512, h=384, size=200)
sign('sign_kitchen', 'KITCHEN', '#F4EAD0', '#2A6A2A', size=150)
sign('sign_london', 'LONDON', '#2A3A8A', '#FFFFFF', border='#C8202A')
sign('sign_hero', 'HERO', '#FFFFFF', '#D8202A', size=210, border='#D8202A')
sign('sign_years', '2.5 YEARS', '#F4EAD0', '#1A1414', size=150)
sign('sign_40', '40 YEARS', '#2A2A2A', '#F4F0E4', size=150, border='#C8202A')
# ---------------------------------------------------------------- boards / papers
# camp plan (uprising): blocks, fence, arrows
im = Image.new('RGBA', (1536, 1152), hx('#F2E8D0')); d = ImageDraw.Draw(im)
d.rectangle([20, 20, 1516, 1132], outline=INK, width=14)
d.rectangle([150, 150, 1386, 1002], outline=hx('#5A5A5A'), width=10)
for y in range(150, 1003, 40): d.line([(140, y), (160, y + 20)], fill=hx('#5A5A5A'), width=4); d.line([(1376, y), (1396, y + 20)], fill=hx('#5A5A5A'), width=4)
for r in range(3):
    for c in range(5): d.rectangle([240 + c * 220, 240 + r * 250, 380 + c * 220, 360 + r * 250], fill=hx('#C8806A'), outline=INK, width=6)
for (a, b) in [((300, 900), (720, 560)), ((1250, 300), (900, 560)), ((720, 560), (760, 1080))]:
    d.line([a, b], fill=hx('#C8202A'), width=22); ang = math.atan2(b[1] - a[1], b[0] - a[0])
    d.polygon([b, (b[0] - 60 * math.cos(ang - 0.45), b[1] - 60 * math.sin(ang - 0.45)), (b[0] - 60 * math.cos(ang + 0.45), b[1] - 60 * math.sin(ang + 0.45))], fill=hx('#C8202A'))
for (x, y) in [(300, 900), (1250, 300)]: d.ellipse([x - 40, y - 40, x + 40, y + 40], outline=hx('#C8202A'), width=14)
ct(d, 768, 80, 'THE PLAN', F(90, 'Black'), INK)
noise(im, 4, 2000); save(im, 'map_camp', 0.6)
# Europe route map: Auschwitz -> Warsaw -> London
im = Image.new('RGBA', (1536, 1152), hx('#BFE0F0')); d = ImageDraw.Draw(im)
d.polygon([(380, 120), (700, 90), (1000, 140), (1300, 120), (1500, 260), (1500, 1100), (300, 1100), (420, 820), (360, 600), (470, 420), (360, 300)], fill=hx('#E8D8A8'), outline=INK)
d.polygon([(90, 320), (230, 260), (270, 420), (240, 640), (130, 700), (60, 520)], fill=hx('#E8D8A8'), outline=INK)
d.polygon([(1000, 300), (1260, 290), (1290, 560), (1050, 600), (980, 450)], fill=hx('#F2C8B0'), outline=INK, width=6)
pts = [(1130, 560), (1180, 430), (900, 360), (600, 380), (300, 440), (200, 520)]
for i in range(len(pts) - 1):
    a, b = pts[i], pts[i + 1]
    for k in range(10):
        u0, u1 = k / 10, (k + 0.55) / 10; d.line([(a[0] + (b[0] - a[0]) * u0, a[1] + (b[1] - a[1]) * u0), (a[0] + (b[0] - a[0]) * u1, a[1] + (b[1] - a[1]) * u1)], fill=hx('#C8202A'), width=14)
for (x, y, t, col) in [(1130, 560, 'AUSCHWITZ', '#1A1414'), (1180, 430, 'WARSAW', '#1A1414'), (200, 520, 'LONDON', '#2A3A8A')]:
    d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=hx('#C8202A'), outline=INK, width=6); ct(d, x, y + (80 if t == 'AUSCHWITZ' else -70), t, F(64, 'Black'), hx(col), 8, hx('#FFFFFF'))
noise(im, 4, 2000); save(im, 'map_europe', 0.6)
# report page (handwriting)
im = Image.new('RGBA', (768, 1024), hx('#F4ECD8')); d = ImageDraw.Draw(im)
ct(d, 384, 90, 'REPORT', F(80, 'Black'), hx('#1A2A5A'))
for y in range(180, 980, 46):
    x = 50
    while x < 700: w = R.randint(40, 120); d.line([(x, y), (x + w, y + R.randint(-3, 3))], fill=hx('#2A3A6A'), width=6); x += w + 18
noise(im, 4, 1500); save(im, 'report', 0.6)
# newspaper with the forbidden name
im = Image.new('RGBA', (1024, 1280), hx('#EEE6D2')); d = ImageDraw.Draw(im)
ct(d, 512, 90, 'DAILY NEWS', F(100, 'Black'), hx('#1A1414')); d.line([(40, 170), (984, 170)], fill=INK, width=8)
ct(d, 512, 260, 'WITOLD PILECKI', F(92, 'Black'), hx('#1A1414'))
for y in range(380, 1220, 40):
    for x0 in (60, 540): d.line([(x0, y), (x0 + R.randint(330, 420), y)], fill=hx('#6A645A'), width=8)
save(im, 'newspaper', 0.6)
im = Image.new('RGBA', (1024, 384), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([20, 20, 1004, 364], 30, outline=hx('#D8202A'), width=30); ct(d, 512, 192, 'FORBIDDEN', F(160, 'Black'), hx('#D8202A'))
im.save(os.path.join(D, 'stamp_forbidden.png'))
# calendar pages
for yr in (1940, 1941, 1942, 1943):
    im = Image.new('RGBA', (512, 640), hx('#FFFFFF')); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 512, 160], fill=hx('#C8202A')); ct(d, 256, 80, str(yr), F(110, 'Black'), hx('#FFFFFF'))
    for r in range(5):
        for c in range(7): d.rectangle([30 + c * 66, 200 + r * 84, 80 + c * 66, 260 + r * 84], outline=hx('#8A8A8A'), width=4)
    save(im, 'cal%d' % yr, 0.5)
# portrait (memorial): painted cartoon Witold in uniform
im = Image.new('RGBA', (768, 1024), hx('#6A7A5A')); d = ImageDraw.Draw(im)
vgrad(im, '#8A9A78', '#4A5A3A'); d = ImageDraw.Draw(im)
d.ellipse([170, 640, 600, 1300], fill=hx('#5E6A3E'), outline=INK, width=10)
d.ellipse([230, 230, 540, 620], fill=hx('#F0BE88'), outline=INK, width=10)
d.chord([220, 180, 550, 470], 180, 360, fill=hx('#4A3420'), outline=INK, width=8)
for ex in (320, 450): d.ellipse([ex - 18, 400, ex + 18, 440], fill=INK)
for ex in (320, 450): d.line([(ex - 36, 370), (ex + 34, 364)], fill=hx('#3A2414'), width=12)
d.arc([320, 470, 450, 560], 20, 160, fill=INK, width=10)
d.rectangle([340, 640, 430, 700], fill=hx('#F0BE88'), outline=INK, width=6)
noise(im, 5, 2500); save(im, 'portrait', 1.0)
# bread crust, soup
im = Image.new('RGBA', (512, 512), hx('#B8783A')); blotch(im, 30, 0.8, (20, 60)); noise(im, 12); save(im, 'bread', 1.0)
print('tex ok', len(os.listdir(D)))
