# K16 WOJTEK: painted, saturated KING-style textures. python3 mktex.py  -> tex/
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'tex'); os.makedirs(D, exist_ok=True)
FD = os.path.join(HERE, '..', 'fonts')
def F(s, w='Black'): return ImageFont.truetype(os.path.join(FD, f'Montserrat-{w}.ttf'), s)
def hx(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def sh(c, k): c = hx(c) if isinstance(c, str) else c; return tuple(max(0, min(255, int(x * k))) for x in c[:3]) + (255,)
def save(im, n, blur=0.8): (im.filter(ImageFilter.GaussianBlur(blur)) if blur else im).convert('RGB').save(os.path.join(D, n + '.png'))
R = random.Random(16)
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
# ===================================================================== K16 WOJTEK
planks('planks', '#9A6232'); planks('crate', '#B88A4A')
tiles('tile_white', '#E8EEF2', '#A8B4BC', 6)
def ground(name, base, n=90, k=0.85, rr=(30, 120), spots=None):
    im = Image.new('RGBA', (1024, 1024), hx(base)); blotch(im, n, k, rr)
    if spots:
        d = ImageDraw.Draw(im)
        for i in range(260): x, y = R.uniform(0, 1024), R.uniform(0, 1024); r = R.uniform(3, 9); d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=sh(spots, R.uniform(0.8, 1.15)))
    noise(im, 9); save(im, name, 1.0)
ground('sand', '#E8C27A', spots='#C89A52'); ground('mud', '#8A7458', spots='#6A5640'); ground('grass', '#6AB04A', spots='#4E8A36')
# canvas (tents)
im = Image.new('RGBA', (1024, 1024), hx('#B8A878')); d = ImageDraw.Draw(im)
for x in range(0, 1024, 8): d.line([(x, 0), (x, 1024)], fill=sh('#B8A878', R.uniform(0.92, 1.05)), width=4)
for y in range(0, 1024, 256): d.line([(0, y), (1024, y)], fill=sh('#B8A878', 0.7), width=8)
blotch(im, 30, 0.9); noise(im, 6); save(im, 'canvas', 1.0)
# army khaki paint (trucks / gun)
im = Image.new('RGBA', (1024, 1024), hx('#6E7A42')); blotch(im, 50, 0.85, (40, 140)); noise(im, 8); save(im, 'khaki', 1.0)
# sea
im = Image.new('RGBA', (1024, 1024), hx('#2E86B8')); d = ImageDraw.Draw(im)
for k in range(120): x, y = R.uniform(0, 1024), R.uniform(0, 1024); d.arc([x - 40, y - 10, x + 40, y + 10], 200, 340, fill=hx('#BFE6FF'), width=5)
noise(im, 6); save(im, 'sea', 1.0)
# ship hull: dark grey with portholes + red waterline
im = Image.new('RGBA', (2048, 512), hx('#4A525E')); d = ImageDraw.Draw(im)
d.rectangle([0, 400, 2048, 512], fill=hx('#B0302A'))
for x in range(80, 2048, 140): d.ellipse([x - 26, 150, x + 26, 202], fill=hx('#FFE6A0'), outline=hx('#2A2E36'), width=8)
for x in range(0, 2048, 256): d.line([(x, 0), (x, 400)], fill=hx('#3A424E'), width=4)
noise(im, 6, 3000); save(im, 'hull', 0.8)
# stone wall (harbour / zoo)
im = Image.new('RGBA', (1024, 1024), hx('#8A8278')); d = ImageDraw.Draw(im)
for y in range(0, 1024, 128):
    for x in range(-128, 1024, 256):
        ox = 128 if (y // 128) % 2 else 0; d.rounded_rectangle([x + ox + 6, y + 6, x + ox + 250, y + 122], 18, fill=sh('#8A8278', R.uniform(0.82, 1.12)))
blotch(im, 40, 0.85); noise(im, 10); save(im, 'stone', 1.0)
# Monte Cassino backdrop: mountain with the white abbey on top, smoke puffs, dusk sky
W_, H_ = 2048, 1024; im = Image.new('RGBA', (W_, H_), hx('#F2B070')); d = ImageDraw.Draw(im)
for y in range(H_): d.line([(0, y), (W_, y)], fill=(242 - y // 12, 176 - y // 10, 112 - y // 16, 255)) if y < 600 else None
d.polygon([(0, 1024), (0, 700), (300, 560), (620, 420), (900, 300), (1024, 270), (1160, 300), (1460, 430), (1760, 560), (2048, 640), (2048, 1024)], fill=hx('#7A6A5A'))
d.polygon([(0, 1024), (0, 820), (500, 700), (1000, 760), (1500, 690), (2048, 780), (2048, 1024)], fill=hx('#5E5244'))
d.rectangle([880, 200, 1170, 290], fill=hx('#F4EEE0'), outline=INK, width=6)
for x in range(900, 1160, 36): d.rectangle([x, 230, x + 14, 262], fill=hx('#5A4A3A'))
d.polygon([(860, 205), (1025, 150), (1190, 205)], fill=hx('#C86A4A'), outline=INK)
for k in range(9):
    x, y = R.uniform(200, 1850), R.uniform(380, 720); r = R.uniform(50, 110)
    for j in range(4): d.ellipse([x + j * r * 0.5 - r, y - r * 0.7 - (j % 2) * 20, x + j * r * 0.5 + r * 0.6, y + r * 0.5], fill=hx('#D8D0C4'))
noise(im, 6, 4000); save(im, 'cassino', 1.2)
# desert backdrop: dunes + far mountains
im = Image.new('RGBA', (W_, H_), hx('#9FD4F4')); d = ImageDraw.Draw(im)
d.polygon([(0, 700), (300, 560), (700, 610), (1100, 520), (1500, 600), (2048, 540), (2048, 1024), (0, 1024)], fill=hx('#C8A07A'))
d.polygon([(0, 820), (500, 740), (1000, 800), (1500, 730), (2048, 790), (2048, 1024), (0, 1024)], fill=hx('#E8C27A'))
for k in range(5): x, y = R.uniform(0, 2048), R.uniform(80, 300); [d.ellipse([x + j * 60 - 80, y - 30 - 18 * (j % 2), x + j * 60 + 80, y + 40], fill=hx('#FFFFFF')) for j in range(4)]
noise(im, 4, 3000); save(im, 'desert_bg', 1.2)
# Scottish hills backdrop (zoo)
im = Image.new('RGBA', (W_, H_), hx('#A8D4F0')); d = ImageDraw.Draw(im)
d.polygon([(0, 640), (400, 480), (800, 560), (1250, 440), (1700, 560), (2048, 500), (2048, 1024), (0, 1024)], fill=hx('#5E9A56'))
d.polygon([(0, 800), (600, 700), (1200, 760), (2048, 690), (2048, 1024), (0, 1024)], fill=hx('#7AB862'))
for k in range(6): x, y = R.uniform(0, 2048), R.uniform(60, 320); [d.ellipse([x + j * 60 - 80, y - 30 - 18 * (j % 2), x + j * 60 + 80, y + 40], fill=hx('#FFFFFF')) for j in range(4)]
noise(im, 4, 3000); save(im, 'hills_bg', 1.2)
# the company badge: a bear carrying a shell (22nd Artillery Supply Company)
def badge(d, cx, cy, s, ring=True):
    if ring: d.ellipse([cx - 300 * s, cy - 300 * s, cx + 300 * s, cy + 300 * s], fill=hx('#F4EEE0'), outline=INK, width=int(14 * s))
    B = hx('#6A3E1E')
    d.ellipse([cx - 120 * s, cy - 60 * s, cx + 110 * s, cy + 190 * s], fill=B, outline=INK, width=int(8 * s))                     # body
    d.ellipse([cx - 80 * s, cy - 210 * s, cx + 70 * s, cy - 60 * s], fill=B, outline=INK, width=int(8 * s))                       # head
    for ex in (-70, 50): d.ellipse([cx + (ex - 30) * s, cy - 240 * s, cx + (ex + 30) * s, cy - 180 * s], fill=B, outline=INK, width=int(6 * s))
    d.ellipse([cx - 20 * s, cy - 150 * s, cx + 60 * s, cy - 100 * s], fill=hx('#C8A070'), outline=INK, width=int(5 * s)); d.ellipse([cx + 30 * s, cy - 145 * s, cx + 55 * s, cy - 125 * s], fill=INK)
    d.rounded_rectangle([cx + 60 * s, cy - 120 * s, cx + 130 * s, cy + 60 * s], int(30 * s), fill=hx('#E8B030'), outline=INK, width=int(7 * s))   # shell
    d.polygon([(cx + 60 * s, cy - 110 * s), (cx + 95 * s, cy - 190 * s), (cx + 130 * s, cy - 110 * s)], fill=hx('#C87A20'), outline=INK)
    d.ellipse([cx + 40 * s, cy - 60 * s, cx + 100 * s, cy], fill=B, outline=INK, width=int(6 * s))                                   # paw on the shell
    for lx in (-90, 40): d.rounded_rectangle([cx + lx * s, cy + 150 * s, cx + (lx + 60) * s, cy + 260 * s], int(20 * s), fill=B, outline=INK, width=int(6 * s))
im = Image.new('RGBA', (1024, 1024), (0, 0, 0, 0)); d = ImageDraw.Draw(im); badge(d, 512, 512, 1.4); im.save(os.path.join(D, 'badge.png'))
# ammo crate side: wood + stencil
im = Image.new('RGBA', (1024, 512), hx('#8A6A3A')); d = ImageDraw.Draw(im)
for y in range(0, 512, 128): d.rectangle([0, y + 4, 1024, y + 124], fill=sh('#8A6A3A', R.uniform(0.86, 1.1))); d.line([(0, y), (1024, y)], fill=sh('#8A6A3A', 0.55), width=8)
ct(d, 512, 256, 'AMMO', F(220, 'Black'), hx('#2A2410')); d.rectangle([20, 20, 1004, 492], outline=hx('#3A2A14'), width=20)
noise(im, 8); save(im, 'ammo', 0.8)
# paybook (open book): photo of the bear + PRIVATE WOJTEK + paw print
im = Image.new('RGBA', (1024, 704), hx('#F6EEDA')); d = ImageDraw.Draw(im)
d.rectangle([0, 0, 1024, 704], outline=hx('#7A5A3A'), width=20); d.line([(512, 0), (512, 704)], fill=hx('#B8A888'), width=8)
d.rectangle([90, 110, 420, 470], fill=hx('#E8DCC0'), outline=INK, width=6); badge(d, 255, 330, 0.55, ring=False)
ct(d, 768, 150, 'PAYBOOK', F(76, 'Black'), hx('#3A2410')); ct(d, 768, 290, 'PRIVATE', F(70, 'ExtraBold'), hx('#3A2410')); ct(d, 768, 380, 'WOJTEK', F(96, 'Black'), hx('#B0302A'))
ct(d, 768, 470, 'No. 22', F(56, 'ExtraBold'), hx('#3A2410'))
px, py = 800, 600; d.ellipse([px - 40, py - 30, px + 40, py + 40], fill=hx('#6A3E1E'))
for dx, dy in ((-50, -50), (-18, -72), (18, -72), (50, -50)): d.ellipse([px + dx - 14, py + dy - 16, px + dx + 14, py + dy + 16], fill=hx('#6A3E1E'))
noise(im, 4, 1500); save(im, 'paybook', 0.5)
# corporal stripes (2 chevrons)
im = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for k in range(2): y = 150 + k * 140; d.line([(60, y + 140), (256, y), (452, y + 140)], fill=hx('#F2D24A'), width=60, joint='curve'); d.line([(60, y + 140), (256, y), (452, y + 140)], fill=INK, width=6)
im.save(os.path.join(D, 'stripes.png'))
# labels / signs
sign('sign_1942', 'IRAN', '#F4E8C8', '#7A3A10', 1024, 384, 150, '#7A3A10', sub='1942')
sign('sign_1944', 'MONTE CASSINO', '#F4E8C8', '#3A2410', 1024, 384, 104, '#3A2410', sub='1944')
sign('sign_noanimals', 'NO ANIMALS!', '#FFFFFF', '#C8202A', 1024, 384, 130, '#C8202A')
sign('sign_private', 'PRIVATE WOJTEK', '#F4E8C8', '#3A2410', 1024, 256, 96, '#B0302A')
sign('sign_zoo', 'ZOO', '#2E6A3A', '#FFFFFF', 1024, 384, 190, '#F4E8C8', sub='SCOTLAND')
sign('sign_shower', 'SHOWERS', '#F4F2EA', '#1E5A9A', 1024, 256, 120, '#1E5A9A')
sign('lab_tin', 'MEAT', '#C8202A', '#FFFFFF', 768, 384, 160, '#FFE27A')
sign('lab_choc', 'CHOCOLATE', '#5A2A14', '#FFE6A0', 1024, 384, 120, '#E8B030')
sign('lab_vodka', 'VODKA', '#F4F2EA', '#C8202A', 768, 384, 140, '#C8202A')
sign('lab_beer', 'BEER', '#E8B030', '#5A2A14', 768, 384, 160, '#5A2A14')
# polish flag + union jack (simple)
im = Image.new('RGBA', (768, 480), hx('#FFFFFF')); d = ImageDraw.Draw(im); d.rectangle([0, 240, 768, 480], fill=hx('#DC143C')); save(im, 'flag_pl', 0.4)
print('tex ok', len(os.listdir(D)))
