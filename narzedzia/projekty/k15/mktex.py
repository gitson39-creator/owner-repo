# K15 MICHEL LOTITO: painted, saturated KING-style textures. python3 mktex.py  -> tex/
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'tex'); os.makedirs(D, exist_ok=True)
FD = os.path.join(HERE, '..', 'fonts')
def F(s, w='Black'): return ImageFont.truetype(os.path.join(FD, f'Montserrat-{w}.ttf'), s)
def hx(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def sh(c, k): c = hx(c) if isinstance(c, str) else c; return tuple(max(0, min(255, int(x * k))) for x in c[:3]) + (255,)
def save(im, n, blur=0.8): (im.filter(ImageFilter.GaussianBlur(blur)) if blur else im).convert('RGB').save(os.path.join(D, n + '.png'))
R = random.Random(15)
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
im = Image.new('RGBA', (1024, 1024), hx('#B0142A')); d = ImageDraw.Draw(im)
for x in range(0, 1024, 64):
    for k in range(32): d.line([(x + k, 0), (x + k, 1024)], fill=sh('#B0142A', 0.65 + 0.5 * math.sin(k / 32 * math.pi)), width=1)
noise(im, 6); save(im, 'curtain', 1.0)
# ===================================================================== signs + labels
def sign(name, txt, bg, fg, w=1024, h=256, size=110, border='#D8A030'):
    im = Image.new('RGBA', (w, h), hx(bg)); d = ImageDraw.Draw(im)
    d.rectangle([8, 8, w - 8, h - 8], outline=hx(border), width=14); ct(d, w / 2, h / 2, txt, F(size, 'Black'), hx(fg))
    noise(im, 5, 1500); save(im, name, 0.5)

# ===================================================================== K15 walls / floors
def corrugated(name, base):
    im = Image.new('RGBA', (1024, 1024), hx(base)); d = ImageDraw.Draw(im)
    for x in range(0, 1024, 32):
        for k in range(32): d.line([(x + k, 0), (x + k, 1024)], fill=sh(base, 0.78 + 0.32 * math.sin(k / 32 * math.pi)), width=1)
    for y in (240, 750): d.rectangle([0, y, 1024, y + 14], fill=sh(base, 0.6))
    blotch(im, 30, 0.88); noise(im, 6); save(im, name, 0.9)
corrugated('hangar', '#8AA4B8')
im = Image.new('RGBA', (1024, 1024), hx('#A8A49C')); blotch(im, 50, 0.88, (40, 120)); d = ImageDraw.Draw(im)
for k in range(5): d.line([(0, k * 256), (1024, k * 256)], fill=hx('#7A766E'), width=6); d.line([(k * 256, 0), (k * 256, 1024)], fill=hx('#7A766E'), width=6)
noise(im, 10); save(im, 'concrete', 1.0)
# kitchen wallpaper (french cafe: blue/white stripes + little flowers)
im = Image.new('RGBA', (1024, 1024), hx('#F4ECD8')); d = ImageDraw.Draw(im)
for x in range(0, 1024, 128): d.rectangle([x, 0, x + 48, 1024], fill=hx('#9CC0E0'))
for k in range(26):
    x, y = R.uniform(0, 1024), R.uniform(0, 1024)
    for i in range(5): a = i * 2 * math.pi / 5; d.ellipse([x + 14 * math.cos(a) - 9, y + 14 * math.sin(a) - 9, x + 14 * math.cos(a) + 9, y + 14 * math.sin(a) + 9], fill=hx('#E8607A'))
    d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=hx('#FFD04A'))
noise(im, 6); save(im, 'wall_kitchen', 1.0)
im = Image.new('RGBA', (1024, 1024), hx('#E04A3A')); d = ImageDraw.Draw(im)       # red/white tablecloth
for k in range(8):
    d.rectangle([k * 128, 0, k * 128 + 64, 1024], fill=hx('#F8F4EC', 255)); d.rectangle([0, k * 128, 1024, k * 128 + 64], fill=hx('#F8F4EC'))
for y in range(8):
    for x in range(8): d.rectangle([x * 128, y * 128, x * 128 + 64, y * 128 + 64], fill=hx('#FFFFFF'))
noise(im, 6); save(im, 'tablecloth', 0.8)
# x-ray light box: NORMAL stomach (thin wall) vs MICHEL (twice as thick)
im = Image.new('RGBA', (1536, 768), hx('#1A2A3A')); d = ImageDraw.Draw(im)
for k, (lab, wall, col) in enumerate([('NORMAL', 18, '#F4F2EA'), ('MICHEL', 52, '#FFE27A')]):
    cx = 384 + k * 768; d.rectangle([cx - 340, 30, cx + 340, 738], fill=hx('#22384E'), outline=hx('#8AB0D0'), width=8)
    d.ellipse([cx - 90, 120, cx - 40, 300], outline=hx('#C8DCEC'), width=16)            # oesophagus hint
    box = [cx - 230, 230, cx + 200, 560]
    d.pieslice([box[0], box[1], box[2], box[3] + 120], 150, 390, fill=hx(col))
    d.pieslice([box[0] + wall, box[1] + wall, box[2] - wall, box[3] + 120 - wall], 150, 390, fill=hx('#22384E'))
    for j in range(6): d.line([(cx - 60 + j * 22, 120), (cx - 60 + j * 22, 150)], fill=hx('#C8DCEC'), width=6)
    ct(d, cx, 670, lab, F(92, 'Black'), hx(col))
    if k == 1: ct(d, cx + 230, 300, 'x2', F(120, 'Black'), hx('#FF5A4A'), 6, hx('#1A2A3A'))
noise(im, 4, 2000); save(im, 'xray', 0.6)
# show poster
W_, H_ = 768, 1088; im = Image.new('RGBA', (W_, H_), hx('#FFC93A')); d = ImageDraw.Draw(im)
for k in range(24): a = k / 24 * 2 * math.pi; d.polygon([(W_ / 2, 560), (W_ / 2 + 900 * math.cos(a), 560 + 900 * math.sin(a)), (W_ / 2 + 900 * math.cos(a + 0.13), 560 + 900 * math.sin(a + 0.13))], fill=hx('#FFB02A'))
d.rectangle([20, 20, W_ - 20, H_ - 20], outline=hx('#C8202A'), width=22)
ct(d, W_ / 2, 140, 'MONSIEUR', F(92, 'Black'), hx('#C8202A'), 6, hx('#FFFFFF')); ct(d, W_ / 2, 260, 'MANGETOUT', F(92, 'Black'), hx('#C8202A'), 6, hx('#FFFFFF'))
ct(d, W_ / 2, 360, '"MISTER EAT-IT-ALL"', F(44, 'ExtraBold'), hx('#2A1A10'))
d.ellipse([234, 430, 534, 730], fill=hx('#F0BE88'), outline=INK, width=8)
for cx in (330, 438): d.ellipse([cx - 22, 520, cx + 22, 570], fill=hx('#FFFFFF'), outline=INK, width=5); d.ellipse([cx - 9, 535, cx + 9, 562], fill=INK)
d.chord([300, 590, 468, 690], 0, 180, fill=INK); d.rectangle([330, 600, 440, 625], fill=hx('#FFFFFF'))
d.chord([310, 570, 458, 620], 180, 360, fill=hx('#3A2418'))
for (x, y, r) in [(150, 820, 1), (384, 860, 2), (618, 820, 3)]:
    if r == 1: d.ellipse([x - 55, y - 75, x + 55, y + 45], fill=hx('#FFF6C8'), outline=INK, width=6); d.rectangle([x - 25, y + 45, x + 25, y + 85], fill=hx('#A8A8B0'), outline=INK, width=5)
    if r == 2: d.rectangle([x - 90, y - 40, x + 90, y + 40], fill=hx('#C8D0D8'), outline=INK, width=6); d.ellipse([x - 22, y - 15, x + 22, y + 15], fill=hx('#FFC93A'))
    if r == 3: d.ellipse([x - 80, y - 80, x + 80, y + 80], fill=hx('#FFFFFF'), outline=INK, width=6); d.ellipse([x - 50, y - 50, x + 50, y + 50], outline=hx('#2F6FC0'), width=8)
ct(d, W_ / 2, 1000, 'TONIGHT ONLY!', F(76, 'Black'), hx('#2A1A10'))
noise(im, 5, 2500); save(im, 'poster', 0.6)
# brass plaque (no logos)
im = Image.new('RGBA', (1024, 704), hx('#C89A3A')); d = ImageDraw.Draw(im)
for y in range(0, 704, 4): d.line([(0, y), (1024, y)], fill=sh('#C89A3A', 0.9 + 0.2 * math.sin(y * 0.11)), width=2)
d.rounded_rectangle([24, 24, 1000, 680], 30, outline=hx('#7A5A1A'), width=16); d.rounded_rectangle([56, 56, 968, 648], 20, outline=hx('#F4D27A'), width=6)
ct(d, 512, 170, 'WORLD RECORD', F(110, 'Black'), hx('#4A3008')); ct(d, 512, 320, 'STRANGEST DIET', F(96, 'Black'), hx('#4A3008'))
ct(d, 512, 450, 'MICHEL LOTITO', F(70, 'ExtraBold'), hx('#5A3A10'))
for k in range(5):
    x = 330 + k * 90; pts = []
    for i in range(10): a = math.pi * i / 5 - math.pi / 2; rr = 30 if i % 2 == 0 else 13; pts.append((x + rr * math.cos(a), 570 + rr * math.sin(a)))
    d.polygon(pts, fill=hx('#5A3A10'))
noise(im, 5, 2000); save(im, 'plaque', 0.5)
# calendars 1978 -> 1980
for yr, c in [('1978', '#C8202A'), ('1979', '#2F6FC0'), ('1980', '#3E9A4A')]:
    im = Image.new('RGBA', (512, 640), hx('#FAF6EA')); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 512, 170], fill=hx(c)); ct(d, 256, 90, yr, F(130, 'Black'), hx('#FFFFFF'))
    for r in range(5):
        for k in range(7):
            d.rectangle([30 + k * 66, 200 + r * 85, 80 + k * 66, 260 + r * 85], outline=hx('#B8B0A0'), width=3)
            if yr != '1978' or r < 2: d.line([(34 + k * 66, 204 + r * 85), (76 + k * 66, 256 + r * 85)], fill=hx('#C8202A'), width=5)
    for k in range(2): d.ellipse([140 + k * 200, 18, 172 + k * 200, 50], fill=hx('#2A2A30'))
    save(im, 'cal_' + yr, 0.5)
# signs + labels
sign('sign_name', 'MICHEL LOTITO', '#FFFFFF', '#1E3A7A', 1024, 256, 112, '#C8202A')
sign('sign_hangar', 'HANGAR 3', '#E0B030', '#2A1A10', 1024, 256, 140, '#2A1A10')
sign('sign_tix', 'TICKETS', '#C8202A', '#FFFFFF', 768, 256, 130, '#FFE27A')
sign('lab_oil', 'MINERAL OIL', '#F4E8B0', '#7A4A10', 768, 384, 92, '#7A4A10')
sign('lab_water', 'WATER', '#BFE3FF', '#1E5A9A', 768, 384, 150, '#1E5A9A')
sign('lab_kg', '1 KG', '#1A2A1A', '#7CFF6A', 768, 384, 210, '#4A6A4A')
sign('lab_doctor', 'DR. DUPONT', '#F4F2EA', '#1E3A7A', 1024, 256, 120, '#1E3A7A')
for txt, nm in [('18 BICYCLES', 'c_bike'), ('15 SHOPPING CARTS', 'c_cart'), ('7 TVs', 'c_tv'), ('6 CHANDELIERS', 'c_chan'), ('2 BEDS', 'c_bed'), ('1 PAIR OF SKIS', 'c_ski'), ('1 COFFIN', 'c_coffin')]:
    sign(nm, txt, '#FFFFFF', '#C8202A', 1024, 256, 96 if len(txt) < 12 else 72, '#2A1A10')
# TV screen (static + smile)
im = Image.new('RGBA', (512, 384), hx('#6AB0E0')); d = ImageDraw.Draw(im)
for k in range(3000): x, y = R.uniform(0, 512), R.uniform(0, 384); v = int(R.uniform(140, 255)); d.point((x, y), fill=(v, v, v, 255))
save(im, 'tvscreen', 0.4)
# airplane livery (white with red stripe + blue)
im = Image.new('RGBA', (1024, 512), hx('#F6F6F2')); d = ImageDraw.Draw(im)
d.rectangle([0, 220, 1024, 280], fill=hx('#C8202A')); d.rectangle([0, 290, 1024, 310], fill=hx('#2F6FC0'))
for x in range(0, 1024, 96): d.line([(x, 0), (x, 512)], fill=hx('#D8D8D2'), width=3)
for x in range(48, 1024, 96):
    for y in range(20, 512, 60): d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=hx('#C8C8C2'))
noise(im, 4, 2500); save(im, 'livery', 0.6)
im = Image.new('RGBA', (1024, 512), hx('#8EC8F0')); d = ImageDraw.Draw(im)
for k in range(6): x, y = R.uniform(0, 1024), R.uniform(60, 300); [d.ellipse([x + j * 50 - 60, y - 30 - 15 * (j % 2), x + j * 50 + 60, y + 40], fill=hx('#FFFFFF')) for j in range(4)]
noise(im, 4, 1500); save(im, 'sky', 1.2)
im = Image.new('RGBA', (400, 500), hx('#FFC93A')); d = ImageDraw.Draw(im); d.rectangle([10, 10, 390, 490], outline=hx('#C8202A'), width=18); ct(d, 200, 250, '?', F(380, 'Black'), hx('#C8202A'))
save(im, 'qmark', 0.5)
print('tex ok', len(os.listdir(D)))
