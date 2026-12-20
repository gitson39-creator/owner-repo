# K17 JULIANE: painted, saturated KING-style textures. python3 mktex.py  -> tex/
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'tex'); os.makedirs(D, exist_ok=True)
FD = os.path.join(HERE, '..', 'fonts')
def F(s, w='Black'): return ImageFont.truetype(os.path.join(FD, f'Montserrat-{w}.ttf'), s)
def hx(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def sh(c, k): c = hx(c) if isinstance(c, str) else c; return tuple(max(0, min(255, int(x * k))) for x in c[:3]) + (255,)
def save(im, n, blur=0.8): (im.filter(ImageFilter.GaussianBlur(blur)) if blur else im).convert('RGB').save(os.path.join(D, n + '.png'))
R = random.Random(17)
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
def tiles(name, base, grout, n=8):
    im = Image.new('RGBA', (1024, 1024), hx(grout)); d = ImageDraw.Draw(im); s = 1024 // n
    for y in range(n):
        for x in range(n): d.rectangle([x * s + 5, y * s + 5, x * s + s - 5, y * s + s - 5], fill=sh(base, R.uniform(0.93, 1.06)))
    blotch(im, 20, 0.9); noise(im, 5, 3000); save(im, name, 0.8)
def stone(name, base, bw=256, bh=128):
    im = Image.new('RGBA', (1024, 1024), hx('#4A4038')); d = ImageDraw.Draw(im)
    for y in range(0, 1024, bh):
        for x in range(-bw, 1024, bw):
            ox = bw // 2 if (y // bh) % 2 else 0; c = sh(base, R.uniform(0.85, 1.1))
            d.rounded_rectangle([x + ox + 6, y + 6, x + ox + bw - 6, y + bh - 6], 14, fill=c)
    blotch(im, 40, 0.85); noise(im, 10); save(im, name, 1.0)
def sign(name, txt, bg, fg, w=1024, h=256, size=110, border='#D8A030', sub=None):
    im = Image.new('RGBA', (w, h), hx(bg)); d = ImageDraw.Draw(im)
    d.rectangle([8, 8, w - 8, h - 8], outline=hx(border), width=14)
    if sub: ct(d, w / 2, h * 0.38, txt, F(size, 'Black'), hx(fg)); ct(d, w / 2, h * 0.78, sub, F(int(size * 0.42), 'ExtraBold'), hx(fg))
    else: ct(d, w / 2, h / 2, txt, F(size, 'Black'), hx(fg))
    noise(im, 5, 1500); save(im, name, 0.5)
# ===================================================================== K17 JULIANE
planks('planks', '#9A6232'); planks('crate', '#B88A4A')
tiles('tile_white', '#E8EEF2', '#A8B4BC', 6)
def ground(name, base, n=90, k=0.85, rr=(30, 120), spots=None):
    im = Image.new('RGBA', (1024, 1024), hx(base)); blotch(im, n, k, rr)
    if spots:
        d = ImageDraw.Draw(im)
        for i in range(260): x, y = R.uniform(0, 1024), R.uniform(0, 1024); r = R.uniform(3, 9); d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=sh(spots, R.uniform(0.8, 1.15)))
    noise(im, 9); save(im, name, 1.0)
ground('mud', '#7A5A3A', spots='#5A4028'); ground('jfloor', '#5A6A30', 110, 0.8, spots='#8A5A2A'); ground('bank', '#9A7A4A', spots='#6A5030')
tiles('tile_white', '#E8EEF2', '#A8B4BC', 6); planks('planks', '#9A6232'); planks('boardw', '#B8844A', vert=True)
# river water
im = Image.new('RGBA', (1024, 1024), hx('#4A9A8A')); d = ImageDraw.Draw(im); blotch(im, 40, 0.85)
for k in range(160): x, y = R.uniform(0, 1024), R.uniform(0, 1024); d.arc([x - 50, y - 10, x + 50, y + 10], 200, 340, fill=hx('#BFF0E0'), width=5)
noise(im, 6); save(im, 'water', 1.0)
# leaves (big painted leaf texture for canopy blobs)
im = Image.new('RGBA', (1024, 1024), hx('#3E8A3A')); d = ImageDraw.Draw(im)
for k in range(260):
    x, y = R.uniform(0, 1024), R.uniform(0, 1024); r = R.uniform(30, 70); a = R.uniform(0, 6.28)
    c = sh(R.choice(['#3E8A3A', '#4EA048', '#2E6E2E', '#62B04A']), R.uniform(0.9, 1.1))
    pts = [(x + r * math.cos(a + s) * (1 if k_ % 2 else 0.35), y + r * math.sin(a + s) * (1 if k_ % 2 else 0.35)) for k_, s in enumerate([0, 1.57, 3.14, 4.71])]
    d.polygon(pts, fill=c, outline=sh(c, 0.6)); d.line([pts[0], pts[2]], fill=sh(c, 0.7), width=3)
noise(im, 6); save(im, 'leaves', 0.8)
# bark
im = Image.new('RGBA', (512, 1024), hx('#7A5232')); d = ImageDraw.Draw(im)
for k in range(70): x = R.uniform(0, 512); d.line([(x, 0), (x + R.uniform(-30, 30), 1024)], fill=sh('#7A5232', R.uniform(0.6, 0.85)), width=int(R.uniform(3, 9)))
noise(im, 8); save(im, 'bark', 0.8)
# jungle panorama backdrop
W_, H_ = 2048, 1024
def jungle_bg(name, sky_top, sky_bot, k=1.0, fog='#BFE0C0'):
    im = Image.new('RGBA', (W_, H_), hx(sky_top)); d = ImageDraw.Draw(im)
    a, b = hx(sky_top), hx(sky_bot)
    for y in range(H_): u = y / H_; d.line([(0, y), (W_, y)], fill=tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3)) + (255,))
    for layer, (col, y0, rr) in enumerate([('#5E8A5A', 520, (60, 110)), ('#3E7A3E', 620, (70, 130)), ('#2A5E2E', 740, (80, 150))]):
        for k_ in range(70):
            x = R.uniform(-50, W_ + 50); y = y0 + R.uniform(-60, 60); r = R.uniform(*rr); c = sh(col, R.uniform(0.85, 1.12) * k)
            d.ellipse([x - r, y - r * 0.8, x + r, y + r * 0.8], fill=c, outline=sh(c, 0.6), width=4)
        d.rectangle([0, y0 + 40, W_, H_], fill=sh(col, 0.9 * k))
        for k_ in range(14): x = R.uniform(0, W_); d.rectangle([x - 8, y0 - 20, x + 8, H_], fill=sh('#5A3A22', 0.9 * k))
    noise(im, 5, 4000); save(im, name, 1.2)
jungle_bg('jungle_bg', '#9FD4E8', '#E8F4D8'); jungle_bg('jungle_dusk', '#F2A060', '#F8D890', 0.9)
# storm panorama: dark purple clouds + lightning
im = Image.new('RGBA', (W_, H_), hx('#2A1E44')); d = ImageDraw.Draw(im)
for y in range(H_): d.line([(0, y), (W_, y)], fill=(42 + y // 30, 30 + y // 40, 68 + y // 25, 255))
for k in range(90):
    x, y = R.uniform(0, W_), R.uniform(0, H_); r = R.uniform(70, 170); c = sh(R.choice(['#4A3A6A', '#5A4A7A', '#3A2E58', '#6A5A8A']), R.uniform(0.9, 1.1))
    d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=c, outline=sh(c, 0.7), width=5)
for k in range(3):
    x = R.uniform(200, 1800); y = 0; pts = [(x, y)]
    while y < 700: x += R.uniform(-60, 60); y += R.uniform(40, 90); pts.append((x, y))
    d.line(pts, fill=hx('#FFF6B0'), width=12); d.line(pts, fill=hx('#FFFFFF'), width=4)
noise(im, 5, 4000); save(im, 'storm_bg', 1.0)
# blue day sky with clouds (fall) + aerial jungle (ground far below)
im = Image.new('RGBA', (W_, H_), hx('#5FA8E8')); d = ImageDraw.Draw(im)
for y in range(H_): d.line([(0, y), (W_, y)], fill=(95 + y // 10, 168 + y // 14, 232, 255))
for k in range(14): x, y = R.uniform(0, W_), R.uniform(80, 700); [d.ellipse([x + j * 70 - 100, y - 40 - 22 * (j % 2), x + j * 70 + 100, y + 50], fill=hx('#FFFFFF'), outline=hx('#D8E4F0'), width=4) for j in range(5)]
noise(im, 4, 3000); save(im, 'sky_bg', 1.2)
im = Image.new('RGBA', (1024, 1024), hx('#2E6E2E')); d = ImageDraw.Draw(im)
for k in range(900): x, y = R.uniform(0, 1024), R.uniform(0, 1024); r = R.uniform(12, 34); c = sh(R.choice(['#3E8A3A', '#2E6E2E', '#4EA048', '#5E9A3A']), R.uniform(0.85, 1.12)); d.ellipse([x - r, y - r, x + r, y + r], fill=c, outline=sh(c, 0.6), width=2)
d.line([(0, 700), (300, 640), (520, 720), (800, 600), (1024, 660)], fill=hx('#7AC0C8'), width=22)
noise(im, 5); save(im, 'aerial', 0.8)
# plane: fuselage livery (white, blue stripe, windows)
im = Image.new('RGBA', (2048, 512), hx('#F4F6F8')); d = ImageDraw.Draw(im)
d.rectangle([0, 250, 2048, 300], fill=hx('#1E5AB0')); d.rectangle([0, 310, 2048, 326], fill=hx('#E8A61C'))
for x in range(120, 1960, 110): d.rounded_rectangle([x, 170, x + 56, 230], 18, fill=hx('#2A3A5A'), outline=hx('#9AA8B8'), width=5)
ct(d, 1024, 400, 'LANSA', F(120, 'Black'), hx('#1E5AB0'))
noise(im, 3, 2000); save(im, 'fuselage', 0.6)
# cabin wall with windows (inside) + seat fabric
im = Image.new('RGBA', (1024, 512), hx('#E8E0D0')); d = ImageDraw.Draw(im)
d.rectangle([0, 420, 1024, 512], fill=hx('#8A6A4A'))
noise(im, 4, 2000); save(im, 'cabinwall', 0.6)
im = Image.new('RGBA', (512, 512), hx('#2F5FB0')); d = ImageDraw.Draw(im)
for k in range(0, 512, 32): d.line([(k, 0), (k, 512)], fill=hx('#2A52A0'), width=10)
for k in range(30): x, y = R.uniform(0, 512), R.uniform(0, 512); d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=hx('#E8A61C'))
noise(im, 5); save(im, 'seat', 0.6)
# window views (emissive)
im = Image.new('RGBA', (512, 512), hx('#9FD4F4')); d = ImageDraw.Draw(im)
d.rectangle([0, 330, 512, 512], fill=hx('#3E8A3A'))
for k in range(60): x, y = R.uniform(0, 512), R.uniform(320, 512); r = R.uniform(10, 24); d.ellipse([x - r, y - r, x + r, y + r], fill=sh('#3E8A3A', R.uniform(0.8, 1.2)))
[d.ellipse([200 + j * 40 - 60, 140 - 20 * (j % 2), 200 + j * 40 + 60, 200], fill=hx('#FFFFFF')) for j in range(4)]
save(im, 'win_day', 1.0)
im = Image.new('RGBA', (512, 512), hx('#2A1E44')); d = ImageDraw.Draw(im)
for k in range(30): x, y = R.uniform(0, 512), R.uniform(0, 512); r = R.uniform(40, 90); d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=sh('#4A3A6A', R.uniform(0.8, 1.2)))
save(im, 'win_storm', 1.0)
# christmas: garland + candy bag
im = Image.new('RGBA', (1024, 256), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for x in range(0, 1024, 12): d.ellipse([x - 16, 100 + 40 * math.sin(x / 163.0) - 16, x + 16, 100 + 40 * math.sin(x / 163.0) + 16], fill=sh('#2E8A3A', R.uniform(0.8, 1.2)))
for x in range(40, 1024, 110): y = 100 + 40 * math.sin(x / 163.0); d.ellipse([x - 22, y + 10, x + 22, y + 54], fill=hx(R.choice(['#C8202A', '#E8A61C', '#2F6FC0'])), outline=INK, width=4)
im.save(os.path.join(D, 'garland.png'))
im = Image.new('RGBA', (1024, 1024), hx('#C8202A')); d = ImageDraw.Draw(im)
for k in range(-1024, 2048, 128): d.line([(k, 0), (k + 1024, 1024)], fill=hx('#FFFFFF'), width=40)
d.rounded_rectangle([212, 330, 812, 700], 40, fill=hx('#FFF4D8'), outline=INK, width=12); ct(d, 512, 460, 'CANDY', F(150, 'Black'), hx('#C8202A')); ct(d, 512, 600, 'FELIZ NAVIDAD', F(56, 'ExtraBold'), hx('#2E6A3A'))
noise(im, 4, 1500); save(im, 'candybag', 0.6)
# map board: the rule (stream -> village)
im = Image.new('RGBA', (1024, 768), hx('#F4ECD4')); d = ImageDraw.Draw(im)
d.rectangle([0, 0, 1024, 768], outline=hx('#7A5A3A'), width=24)
ct(d, 512, 100, 'RULE #1', F(96, 'Black'), hx('#B0302A'))
pts = [(120, 640), (260, 560), (330, 600), (460, 470), (560, 520), (700, 400), (820, 330)]
d.line(pts, fill=hx('#2F8FE0'), width=34, joint='curve'); d.line(pts, fill=hx('#9AD4FF'), width=12, joint='curve')
for (x, y) in [(150, 470), (380, 680), (640, 640), (240, 300)]: d.ellipse([x - 50, y - 50, x + 50, y + 50], fill=hx('#3E8A3A'), outline=INK, width=6)
d.polygon([(820, 260), (880, 210), (940, 260)], fill=hx('#C86A4A'), outline=INK); d.rectangle([835, 260, 925, 330], fill=hx('#E8C27A'), outline=INK, width=6)
ct(d, 300, 230, 'FIND WATER', F(64, 'Black'), hx('#1E5A9A')); ct(d, 760, 470, 'PEOPLE!', F(70, 'Black'), hx('#2E6A3A'))
d.ellipse([100, 610, 150, 660], fill=hx('#C8202A'), outline=INK, width=6); ct(d, 125, 700, 'YOU', F(40, 'Black'), hx('#C8202A'))
noise(im, 4, 1500); save(im, 'mapboard', 0.5)
# signs / labels
sign('sign_1971', 'LIMA', '#F4E8C8', '#1E5AB0', 1024, 384, 150, '#1E5AB0', sub='DEC 24, 1971')
sign('sign_3km', '3 KM', '#FFFFFF', '#C8202A', 1024, 384, 200, '#C8202A')
sign('sign_day5', 'DAY 5', '#F4E8C8', '#3A2410', 768, 384, 170, '#7A5A3A'); sign('sign_day7', 'DAY 7', '#F4E8C8', '#3A2410', 768, 384, 170, '#7A5A3A')
sign('sign_day10', 'DAY 10', '#F4E8C8', '#3A2410', 768, 384, 160, '#7A5A3A')
sign('sign_35', '35', '#FFFFFF', '#C8202A', 512, 384, 230, '#C8202A')
sign('sign_92', '1 OF 92', '#F4E8C8', '#B0302A', 1024, 384, 170, '#3A2410', sub='SURVIVED')
sign('sign_hosp', 'HOSPITAL', '#FFFFFF', '#C8202A', 1024, 256, 130, '#C8202A')
sign('lab_gas', 'GASOLINE', '#C8202A', '#FFE27A', 1024, 384, 120, '#FFE27A')
sign('sign_station', 'RESEARCH STATION', '#2E6A3A', '#FFFFFF', 1024, 256, 84, '#F4E8C8')
print('tex ok', len(os.listdir(D)))
