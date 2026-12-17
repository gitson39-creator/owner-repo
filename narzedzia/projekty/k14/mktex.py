# K14 EINSTEIN BRAIN 1955: painted, saturated KING-style textures. python3 mktex.py  -> tex/
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'tex'); os.makedirs(D, exist_ok=True)
FD = os.path.join(HERE, '..', 'fonts')
def F(s, w='Black'): return ImageFont.truetype(os.path.join(FD, f'Montserrat-{w}.ttf'), s)
def hx(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def sh(c, k): c = hx(c) if isinstance(c, str) else c; return tuple(max(0, min(255, int(x * k))) for x in c[:3]) + (255,)
def save(im, n, blur=0.8): (im.filter(ImageFilter.GaussianBlur(blur)) if blur else im).convert('RGB').save(os.path.join(D, n + '.png'))
R = random.Random(14)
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

# ===================================================================== the painting (3 expressions): 768 x 1152

# ===================================================================== walls / floors
def damask(name, base, pat, gold='#D8A030'):
    im = Image.new('RGBA', (1024, 1024), hx(base)); d = ImageDraw.Draw(im)
    for y in range(0, 1024, 128):
        for x in range(0, 1024, 128):
            ox = 64 if (y // 128) % 2 else 0; cx, cy = x + ox, y + 64
            d.ellipse([cx - 22, cy - 40, cx + 22, cy + 40], fill=hx(pat)); d.ellipse([cx - 40, cy - 14, cx + 40, cy + 14], fill=hx(pat))
            d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=hx(gold))
    blotch(im, 40, 0.86); noise(im, 8); save(im, name, 1.0)
damask('wall_son', '#C8A060', '#B08848', '#F4E8C0')
damask('wall_grand', '#7AA8C8', '#6890B0', '#F4E8C0')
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
planks('planks', '#9A6232'); planks('panel', '#7A4A26', True); planks('planks_light', '#C8955A'); planks('crate', '#C89A5A')
def tiles(name, base, grout, n=8):
    im = Image.new('RGBA', (1024, 1024), hx(grout)); d = ImageDraw.Draw(im); s = 1024 // n
    for y in range(n):
        for x in range(n): d.rectangle([x * s + 5, y * s + 5, x * s + s - 5, y * s + s - 5], fill=sh(base, R.uniform(0.93, 1.06)))
    blotch(im, 20, 0.9); noise(im, 5, 3000); save(im, name, 0.8)
tiles('tile_green', '#8CC8A8', '#5E8A72'); tiles('tile_floor', '#E8E4D8', '#8A8478', 6); tiles('tile_white', '#F2F4F6', '#B8C0C8'); tiles('check', '#E8E4D8', '#2A2A30', 4)
def stone(name, base, bw=256, bh=128):
    im = Image.new('RGBA', (1024, 1024), hx('#4A4038')); d = ImageDraw.Draw(im)
    for y in range(0, 1024, bh):
        for x in range(-bw, 1024, bw):
            ox = bw // 2 if (y // bh) % 2 else 0; c = sh(base, R.uniform(0.85, 1.1))
            d.rounded_rectangle([x + ox + 6, y + 6, x + ox + bw - 6, y + bh - 6], 14, fill=c)
    blotch(im, 40, 0.85); noise(im, 10); save(im, name, 1.0)
stone('brick', '#B04A30', 170, 80); stone('sidewalk', '#B8B0A0', 256, 256)
# kids room wallpaper (stripes + stars)
im = Image.new('RGBA', (1024, 1024), hx('#FFE27A')); d = ImageDraw.Draw(im)
for x in range(0, 1024, 128): d.rectangle([x, 0, x + 64, 1024], fill=hx('#FFD04A'))
for k in range(18):
    x, y = R.uniform(0, 1024), R.uniform(0, 1024); r = R.uniform(16, 28); pts = []
    for i in range(10): a = math.pi * i / 5 - math.pi / 2; rr = r if i % 2 == 0 else r * 0.45; pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=hx('#FF7A4A'))
noise(im, 6); save(im, 'wall_kid', 1.0)
# stage curtain (red velvet folds)
im = Image.new('RGBA', (1024, 1024), hx('#B0142A')); d = ImageDraw.Draw(im)
for x in range(0, 1024, 64):
    for k in range(32): d.line([(x + k, 0), (x + k, 1024)], fill=sh('#B0142A', 0.65 + 0.5 * math.sin(k / 32 * math.pi)), width=1)
noise(im, 6); save(im, 'curtain', 1.0)

# ===================================================================== chalkboard (Einstein's study)
im = Image.new('RGBA', (2048, 1024), hx('#2A4A3A')); d = ImageDraw.Draw(im)
blotch(im, 30, 0.85, (60, 160)); d = ImageDraw.Draw(im); ch = hx('#F4F2EA')
ct(d, 520, 300, 'E = mc²', F(230, 'Black'), ch)
for (x, y, t, s) in [(1300, 150, 'F = m · a', 80), (1250, 330, 'a² + b² = c²', 72), (1450, 520, 'v = s / t', 80), (420, 640, 'G = 8 x 3.14', 70), (1100, 760, '?!?', 110), (1700, 820, 'c = 300 000', 56)]:
    ct(d, x, y, t, F(s, 'Bold'), ch)
d.ellipse([1600, 560, 1900, 760], outline=ch, width=8); d.line([(1600, 660), (1900, 660)], fill=ch, width=5)
for k in range(6): d.line([(80 + k * 30, 900), (140 + k * 30, 960)], fill=ch, width=4)
noise(im, 8, 3000); save(im, 'chalkboard', 0.9)

# ===================================================================== newspapers
def newspaper(name, head, sub, col='#C8202A', pic='brain'):
    W, H = 768, 1024; im = Image.new('RGBA', (W, H), hx('#F2E8CC')); d = ImageDraw.Draw(im)
    ct(d, W / 2, 70, 'THE DAILY TIMES', F(60, 'Black'), INK); d.line([(30, 120), (W - 30, 120)], fill=INK, width=6)
    ct(d, W / 2, 200, head, F(78, 'Black'), hx(col)); ct(d, W / 2, 290, sub, F(30, 'ExtraBold'), INK)
    d.rectangle([90, 350, W - 90, 760], fill=hx('#D8CCAA'), outline=INK, width=6)
    if pic == 'brain':
        d.ellipse([200, 430, 568, 690], fill=hx('#F2A0B0'), outline=INK, width=8)
        for k in range(7): d.arc([220 + k * 40, 450 + (k % 2) * 40, 320 + k * 40, 560 + (k % 2) * 40], 200, 340, fill=hx('#C8607A'), width=8)
        d.line([(384, 440), (384, 680)], fill=hx('#C8607A'), width=8)
    for y in range(800, 1000, 30): d.line([(60, y), (R.uniform(500, W - 60), y)], fill=hx('#7A6E5A'), width=10)
    noise(im, 6, 3000); save(im, name, 0.6)
newspaper('news', "EINSTEIN'S BRAIN", 'DOCTOR KEEPS IT IN A JAR!')
newspaper('news2', 'WHERE IS IT?', "EINSTEIN'S BRAIN FOUND IN KANSAS", '#2F6FC0')

# ===================================================================== calendars (years flip in the dusty office)
for yr, c in [('1955', '#C8202A'), ('1960', '#2F6FC0'), ('1965', '#3E9A4A'), ('1970', '#E86A2A'), ('1975', '#7A3FA0'), ('1978', '#C8202A'), ('MON', '#2F6FC0'), ('WEEK', '#3E9A4A'), ('2004', '#7A3FA0')]:
    im = Image.new('RGBA', (512, 640), hx('#FAF6EA')); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 512, 170], fill=hx(c)); ct(d, 256, 90, yr, F(130 if len(yr) == 4 else 110, 'Black'), hx('#FFFFFF'))
    for r in range(5):
        for k in range(7): d.rectangle([30 + k * 66, 200 + r * 85, 80 + k * 66, 260 + r * 85], outline=hx('#B8B0A0'), width=3)
    for k in range(2): d.ellipse([140 + k * 200, 18, 172 + k * 200, 50], fill=hx('#2A2A30'))
    save(im, 'cal_' + yr, 0.5)

# ===================================================================== signs + labels
def sign(name, txt, bg, fg, w=1024, h=256, size=110, border='#D8A030'):
    im = Image.new('RGBA', (w, h), hx(bg)); d = ImageDraw.Draw(im)
    d.rectangle([8, 8, w - 8, h - 8], outline=hx(border), width=14); ct(d, w / 2, h / 2, txt, F(size, 'Black'), hx(fg))
    noise(im, 5, 1500); save(im, name, 0.5)
sign('sign_hosp', 'PRINCETON HOSPITAL', '#F4F2EA', '#1E3A7A', 1024, 256, 84, '#1E3A7A')
sign('sign_morgue', 'AUTOPSY', '#1E3A7A', '#FFFFFF', 768, 256, 120, '#FFFFFF')
sign('sign_kansas', 'WICHITA, KANSAS', '#E0B030', '#2A1A10', 1024, 256, 100, '#2A1A10')
sign('sign_lab', 'BRAIN LAB', '#1E8A8A', '#FFFFFF', 768, 256, 130, '#FFFFFF')
sign('sign_museum', 'MUSEUM · PHILADELPHIA', '#1E2A4A', '#F4D27A', 1024, 256, 76)
sign('sign_fired', 'YOU\'RE FIRED!', '#C8202A', '#FFFFFF', 1024, 256, 120, '#FFFFFF')
sign('sign_road', 'CALIFORNIA  →', '#2E7A3A', '#FFFFFF', 1024, 256, 110, '#FFFFFF')
sign('sign_einstein', 'EINSTEIN', '#E0B030', '#2A1A10', 1024, 256, 140, '#2A1A10')
sign('sign_harvey', 'HARVEY', '#C8202A', '#FFFFFF', 1024, 256, 140, '#FFFFFF')
sign('lab_cider', 'CIDER', '#C8955A', '#7A1E10', 768, 384, 170, '#7A1E10')
sign('lab_beer', 'BEER', '#C8202A', '#FFFFFF', 768, 384, 190, '#FFFFFF')
sign('lab_science', 'FOR SCIENCE!', '#F4F2EA', '#1E3A7A', 1024, 256, 110, '#1E3A7A')
sign('lab_pieces', '240 PIECES', '#F4F2EA', '#C8202A', 1024, 256, 120, '#C8202A')
sign('lab_normal', 'NORMAL', '#F4F2EA', '#2A2A30', 768, 256, 130, '#2A2A30')
sign('lab_ein', 'EINSTEIN', '#E0B030', '#2A1A10', 768, 256, 130, '#2A1A10')
sign('lab_jar', 'E', '#F4F2EA', '#C8202A', 256, 256, 170, '#C8202A')

# ===================================================================== backdrops: Princeton street, desert road skyline, sky with clouds
def facade(name, base, win='#3A4A6A'):
    W, H = 1024, 1024; im = Image.new('RGBA', (W, H), hx(base)); d = ImageDraw.Draw(im)
    for y in range(0, H, 64): d.line([(0, y), (W, y)], fill=sh(base, 0.88), width=3)
    for row, y in enumerate((120, 380, 640)):
        for x in (60, 310, 560, 810):
            d.rectangle([x, y, x + 150, y + 210], fill=hx(win), outline=INK, width=6)
            d.line([(x + 75, y), (x + 75, y + 210)], fill=INK, width=5); d.line([(x, y + 90), (x + 150, y + 90)], fill=INK, width=5)
            d.rectangle([x - 14, y + 210, x + 164, y + 230], fill=hx('#F4F2EA'))
    blotch(im, 30, 0.88); noise(im, 8); save(im, name, 0.9)
facade('facade_hosp', '#C86A4A'); facade('facade_house', '#F2D8A8', '#6CA8D8')
# desert backdrop: orange sky gradient, mesas, cacti silhouettes
im = Image.new('RGBA', (2048, 1024), hx('#FFB050')); d = ImageDraw.Draw(im)
for y in range(1024): k = y / 1024; d.line([(0, y), (2048, y)], fill=(int(120 + 135 * k), int(170 + 20 * k), int(240 - 160 * k)))
d.ellipse([1500, 200, 1700, 400], fill=hx('#FFF2B0'))
for (x0, w, h, c) in [(-100, 700, 380, '#C8643A'), (500, 500, 300, '#B8542E'), (900, 800, 420, '#D8744A'), (1600, 600, 330, '#B8542E')]:
    d.polygon([(x0, 1024), (x0 + 80, 1024 - h), (x0 + w - 80, 1024 - h), (x0 + w, 1024)], fill=hx(c), outline=INK)
for k in range(9):
    x = 100 + k * 230 + R.uniform(-40, 40); y = 1024; h = R.uniform(120, 220)
    d.rounded_rectangle([x - 18, y - h, x + 18, y], 18, fill=hx('#3E8A3A'), outline=INK, width=4)
    d.rounded_rectangle([x - 60, y - h * 0.7, x - 28, y - h * 0.3], 14, fill=hx('#3E8A3A'), outline=INK, width=4); d.rectangle([x - 44, y - h * 0.4, x - 16, y - h * 0.3], fill=hx('#3E8A3A'))
im.save(os.path.join(D, 'desert.png'))
# day sky with fluffy clouds (Princeton / porch backdrop)
im = Image.new('RGBA', (2048, 1024), hx('#6CC0F0')); d = ImageDraw.Draw(im)
for y in range(1024): d.line([(0, y), (2048, y)], fill=(108 + y // 10, 192 + y // 20, 240))
for k in range(9):
    x, y = R.uniform(0, 2000), R.uniform(80, 600)
    for dx, dy, r in [(0, 0, 60), (60, -24, 74), (130, 0, 58), (60, 20, 60)]: d.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=hx('#FFFFFF'))
for k in range(14):
    x = k * 150 + R.uniform(-20, 20); h = R.uniform(120, 260); d.ellipse([x - 90, 1024 - h, x + 90, 1024 - h + 200], fill=hx('#3E8A3A'), outline=INK, width=4); d.rectangle([x - 90, 1024 - h + 100, x + 90, 1024], fill=hx('#3E8A3A'))
noise(im, 4, 2000); save(im, 'sky_day', 0.8)
# asphalt road with a dashed yellow middle line
im = Image.new('RGBA', (512, 1024), hx('#4A4A52')); d = ImageDraw.Draw(im)
for y in range(0, 1024, 256): d.rectangle([242, y + 40, 270, y + 180], fill=hx('#FFD040'))
d.rectangle([20, 0, 36, 1024], fill=hx('#F4F2EA')); d.rectangle([476, 0, 492, 1024], fill=hx('#F4F2EA'))
noise(im, 12, 4000); save(im, 'road', 0.7)
# sand
im = Image.new('RGBA', (1024, 1024), hx('#E8B070')); blotch(im, 40, 0.9); noise(im, 12); save(im, 'sand', 1.0)
# museum slides (thin glass slides with pink brain slices)
im = Image.new('RGBA', (1024, 512), hx('#E8F0F4')); d = ImageDraw.Draw(im)
for k in range(6):
    x = 30 + k * 165; d.rectangle([x, 100, x + 140, 420], fill=hx('#F8FCFF'), outline=hx('#8AA0B0'), width=4)
    d.ellipse([x + 25, 200, x + 115, 300], fill=hx('#E88AA0'), outline=hx('#A84A62'), width=3)
    d.rectangle([x + 10, 110, x + 130, 160], fill=hx('#F4E8C0')); ct(d, x + 70, 135, 'AE-%d' % (k + 11), F(26, 'Bold'), INK)
noise(im, 4, 1500); save(im, 'slides', 0.6)
# Einstein portrait (museum + finale)
im = Image.new('RGBA', (768, 1024), hx('#2F6FC0')); d = ImageDraw.Draw(im)
d.ellipse([170, 160, 600, 640], fill=hx('#F4F4F2'), outline=INK, width=8)               # wild white hair
for k in range(14): a = k / 14 * 2 * math.pi; d.ellipse([384 + 230 * math.cos(a) - 70, 400 + 230 * math.sin(a) - 70, 384 + 230 * math.cos(a) + 70, 400 + 230 * math.sin(a) + 70], fill=hx('#F4F4F2'), outline=INK, width=6)
d.ellipse([230, 260, 538, 640], fill=hx('#F0BE88'), outline=INK, width=7)
for cx in (320, 448): d.ellipse([cx - 26, 390, cx + 26, 450], fill=hx('#FFFFFF'), outline=INK, width=5); d.ellipse([cx - 11, 410, cx + 11, 440], fill=INK)
d.chord([290, 480, 478, 580], 180, 360, fill=hx('#F4F4F2'), outline=INK, width=6)      # mustache
d.arc([330, 520, 438, 600], 20, 160, fill=INK, width=7)
d.polygon([(250, 1024), (290, 720), (384, 680), (478, 720), (518, 1024)], fill=hx('#7A6A5A'), outline=INK)
noise(im, 6, 2000); save(im, 'portrait_ein', 0.8)
print('tex ok', len(os.listdir(D)))
