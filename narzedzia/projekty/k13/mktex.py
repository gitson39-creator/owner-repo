# K13 MONA LISA 1911: painted, saturated KING-style textures. python3 mktex.py  -> tex/
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'tex'); os.makedirs(D, exist_ok=True)
FD = os.path.join(HERE, '..', 'fonts')
def F(s, w='Black'): return ImageFont.truetype(os.path.join(FD, f'Montserrat-{w}.ttf'), s)
def hx(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def sh(c, k): c = hx(c) if isinstance(c, str) else c; return tuple(max(0, min(255, int(x * k))) for x in c[:3]) + (255,)
def save(im, n, blur=0.8): (im.filter(ImageFilter.GaussianBlur(blur)) if blur else im).convert('RGB').save(os.path.join(D, n + '.png'))
R = random.Random(13)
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
def mona(expr):
    W, H = 768, 1152; im = Image.new('RGBA', (W, H), hx('#5E6A3A')); d = ImageDraw.Draw(im)
    # hazy landscape: sky band, blue-green mountains, winding road, river
    for y in range(H):
        k = y / H; c = (int(150 - 70 * k), int(160 - 60 * k), int(120 - 70 * k)); d.line([(0, y), (W, y)], fill=c)
    for (y0, col) in [(300, '#7F9A88'), (380, '#6A8670'), (470, '#557055')]:
        pts = [(0, H)] + [(x, y0 + 40 * math.sin(x / 70 + y0) + 25 * math.sin(x / 23)) for x in range(0, W + 20, 20)] + [(W, H)]
        d.polygon(pts, fill=hx(col))
    for k in range(2):
        pts = [(40 + 600 * k + 60 * math.sin(y / 40.0), y) for y in range(420, 640, 10)]
        d.line(pts, fill=hx('#C89A5A' if k == 0 else '#9FC0C8'), width=12, joint='curve')
    # body: dark dress with gold neckline, sleeves, folded hands
    d.polygon([(110, H), (150, 760), (250, 640), (384, 610), (518, 640), (618, 760), (658, H)], fill=hx('#2A2418'))
    d.polygon([(160, H), (190, 820), (250, 700), (300, 690), (300, H)], fill=hx('#5A3A1E'))
    d.polygon([(608, H), (578, 820), (518, 700), (468, 690), (468, H)], fill=hx('#5A3A1E'))
    d.arc([270, 600, 498, 760], 0, 180, fill=hx('#C89A3A'), width=8)
    d.ellipse([300, 640, 468, 760], fill=hx('#E2B07A'))           # chest
    for (cx, cy) in [(330, 1010), (440, 1000)]:
        d.ellipse([cx - 80, cy - 45, cx + 80, cy + 45], fill=hx('#E8B880'), outline=INK, width=5)
    for k in range(4): d.line([(400 + k * 16, 975), (395 + k * 16, 1020)], fill=sh('#E8B880', 0.78), width=4)
    # hair: long dark curtains on both sides of the face down to the shoulders (centre part)
    d.ellipse([236, 214, 532, 470], fill=hx('#1E1810'))
    for sx in (-1, 1):
        x0 = 384 + sx * 120; x1 = 384 + sx * 150
        d.polygon([(384 + sx * 100, 330), (384 + sx * 152, 340), (384 + sx * 175, 520), (384 + sx * 190, 690), (384 + sx * 120, 700), (384 + sx * 95, 520)], fill=hx('#1E1810'))
    d.rectangle([352, 520, 416, 650], fill=hx('#E2B07A'))                 # neck
    d.ellipse([272, 250, 496, 560], fill=hx('#EDBE84'), outline=INK, width=5)
    d.chord([262, 222, 506, 330], 180, 360, fill=hx('#2A2014'))
    d.line([(384, 224), (384, 300)], fill=hx('#4A3A24'), width=4)
    # veil
    d.arc([255, 215, 513, 520], 190, 350, fill=hx('#3A3020'), width=6)
    # face features (big cartoon eyes)
    def eye(cx, cy, closed=False):
        if closed: d.arc([cx - 30, cy - 18, cx + 30, cy + 22], 200, 340, fill=INK, width=7); return
        d.ellipse([cx - 28, cy - 30, cx + 28, cy + 30], fill=hx('#FFFFFF'), outline=INK, width=5)
        d.ellipse([cx - 14, cy - 12, cx + 14, cy + 18], fill=hx('#3A2410')); d.ellipse([cx - 6, cy - 6, cx + 2, cy + 2], fill=hx('#FFFFFF'))
        d.arc([cx - 30, cy - 34, cx + 30, cy + 10], 200, 340, fill=INK, width=6)
    eye(335, 395); eye(433, 395, closed=(expr == 'wink'))
    d.line([(384, 400), (378, 455), (392, 460)], fill=sh('#EDBE84', 0.7), width=5)
    if expr == 'sad':
        d.arc([345, 490, 423, 540], 200, 340, fill=INK, width=6)
        for s in (-1, 1): d.line([(384 + s * 20, 350), (384 + s * 70, 340 + 8)], fill=INK, width=6)
    else:
        d.arc([340, 455, 428, 505], 20, 160, fill=INK, width=6)
        if expr == 'wink': d.ellipse([440, 470, 480, 500], fill=hx('#F09A90'))
    blotch(im, 30, 0.86, (40, 120)); noise(im, 9, 7000, (2, 5))
    # craquelure + varnish glow
    for i in range(70):
        x, y = R.uniform(0, W), R.uniform(0, H); d.line([(x, y), (x + R.uniform(-30, 30), y + R.uniform(-30, 30))], fill=(40, 34, 20, 255), width=1)
    save(im, 'mona_' + expr, 1.0)
for e in ('smile', 'sad', 'wink'): mona(e)

# ===================================================================== other museum paintings (bright, simple)
def painting(n, kind):
    W, H = 640, 480; im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    if kind == 'sea':
        d.rectangle([0, 0, W, 260], fill=hx('#F2A65A')); d.ellipse([400, 120, 520, 240], fill=hx('#FFE27A')); d.rectangle([0, 260, W, H], fill=hx('#2C5FA8'))
        for k in range(8):
            x = R.uniform(0, W - 80); y = R.uniform(270, H - 30); d.arc([x, y, x + 80, y + 30], 200, 340, fill=hx('#9FC6F0'), width=4)
        d.polygon([(180, 330), (360, 330), (330, 380), (210, 380)], fill=hx('#6A3A1E')); d.line([(270, 330), (270, 170)], fill=INK, width=8)
        d.polygon([(275, 180), (275, 320), (370, 320)], fill=hx('#F4EFE2'))
    elif kind == 'fruit':
        d.rectangle([0, 0, W, H], fill=hx('#3A2A4A')); d.rectangle([0, 330, W, H], fill=hx('#8A4A2A'))
        d.ellipse([170, 270, 470, 380], fill=hx('#D8C8A0'))
        for (x, y, c) in [(230, 250, '#E8343A'), (300, 230, '#FFC93A'), (370, 255, '#3EB04A'), (270, 280, '#C04AD0'), (340, 285, '#FF7A2A')]:
            d.ellipse([x - 42, y - 42, x + 42, y + 42], fill=hx(c), outline=INK, width=4)
    elif kind == 'horse':
        d.rectangle([0, 0, W, H], fill=hx('#2A4A6A')); d.rectangle([0, 360, W, H], fill=hx('#6A3A1E'))
        d.polygon([(270, 380), (370, 380), (395, 250), (245, 250)], fill=hx('#2F8FE0'), outline=INK)
        for (x, y, c) in [(250, 170, '#E8343A'), (320, 130, '#FFC93A'), (390, 170, '#FF7AA8'), (290, 210, '#FFFFFF'), (360, 205, '#C04AD0')]:
            d.line([(320, 250), (x, y)], fill=hx('#3E9A4A'), width=6); d.ellipse([x - 34, y - 34, x + 34, y + 34], fill=hx(c), outline=INK, width=4)
    elif kind == 'king':
        d.rectangle([0, 0, W, H], fill=hx('#2A3A2A')); d.ellipse([230, 90, 410, 270], fill=hx('#F0C08A'), outline=INK, width=5)
        d.polygon([(240, 110), (260, 40), (300, 90), (320, 30), (340, 90), (380, 40), (400, 110)], fill=hx('#F0B429'), outline=INK)
        d.polygon([(160, H), (220, 270), (420, 270), (480, H)], fill=hx('#9D0D3A')); d.ellipse([280, 160, 300, 180], fill=INK); d.ellipse([340, 160, 360, 180], fill=INK)
        d.arc([290, 190, 350, 240], 20, 160, fill=INK, width=5)
    blotch(im, 16, 0.85, (30, 80)); noise(im, 8, 3000, (2, 4)); save(im, 'paint_' + n, 1.0)
for n, k in [('1', 'sea'), ('2', 'fruit'), ('3', 'horse'), ('4', 'king')]: painting(n, k)

# ===================================================================== walls / floors
def damask(name, base, pat, gold='#D8A030'):
    im = Image.new('RGBA', (1024, 1024), hx(base)); d = ImageDraw.Draw(im)
    for y in range(0, 1024, 128):
        for x in range(0, 1024, 128):
            ox = 64 if (y // 128) % 2 else 0; cx, cy = x + ox, y + 64
            d.ellipse([cx - 22, cy - 40, cx + 22, cy + 40], fill=hx(pat)); d.ellipse([cx - 40, cy - 14, cx + 40, cy + 14], fill=hx(pat))
            d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=hx(gold))
    blotch(im, 40, 0.86); noise(im, 8); save(im, name, 1.0)
damask('wall_red', '#9A2228', '#7A161C')
damask('wall_green', '#5E7A4A', '#4A6238', '#B8A060')
damask('wall_hotel', '#E8C060', '#D8A848', '#F4E8C0')
# parquet herringbone
im = Image.new('RGBA', (1024, 1024), hx('#8A5228')); d = ImageDraw.Draw(im)
for y in range(-128, 1100, 64):
    for x in range(-128, 1100, 128):
        c = sh('#A8682E', R.uniform(0.85, 1.12)); d.polygon([(x, y), (x + 64, y + 64), (x + 64, y + 96), (x, y + 32)], fill=c, outline=sh('#5A3216', 1.0))
        c = sh('#A8682E', R.uniform(0.85, 1.12)); d.polygon([(x + 64, y + 64), (x + 128, y), (x + 128, y + 32), (x + 64, y + 96)], fill=c, outline=sh('#5A3216', 1.0))
noise(im, 10); save(im, 'parquet', 0.8)
# wood planks (closet / room floor)
def planks(name, base, vert=False):
    im = Image.new('RGBA', (1024, 1024), hx(base)); d = ImageDraw.Draw(im)
    for k in range(8):
        c = sh(base, R.uniform(0.82, 1.12)); a, b = k * 128, (k + 1) * 128
        d.rectangle([a, 0, b, 1024] if vert else [0, a, 1024, b], fill=c)
        d.line([(a, 0), (a, 1024)] if vert else [(0, a), (1024, a)], fill=sh(base, 0.5), width=6)
        for j in range(14):
            p = R.uniform(0, 1024); q = R.uniform(a + 10, b - 10)
            d.line([(q, p), (q + R.uniform(-4, 4), p + 80)] if vert else [(p, q), (p + 80, q + R.uniform(-4, 4))], fill=sh(base, 0.75), width=3)
        for j in range(2):
            p = R.uniform(0, 1024); q = R.uniform(a + 20, b - 20); d.ellipse([q - 8, p - 12, q + 8, p + 12] if vert else [p - 12, q - 8, p + 12, q + 8], fill=sh(base, 0.55))
    noise(im, 8); save(im, name, 0.8)
planks('planks', '#9A6232'); planks('planks_dark', '#5A3A22', True); planks('planks_light', '#C8955A')
# stone blocks
def stone(name, base, bw=256, bh=128):
    im = Image.new('RGBA', (1024, 1024), hx('#4A4038')); d = ImageDraw.Draw(im)
    for y in range(0, 1024, bh):
        for x in range(-bw, 1024, bw):
            ox = bw // 2 if (y // bh) % 2 else 0; c = sh(base, R.uniform(0.85, 1.1))
            d.rounded_rectangle([x + ox + 6, y + 6, x + ox + bw - 6, y + bh - 6], 14, fill=c)
    blotch(im, 40, 0.85); noise(im, 10); save(im, name, 1.0)
stone('stone', '#B8A88A'); stone('brick', '#B04A30', 170, 80); stone('cobble', '#7A7A8A', 128, 96)
# toy room wallpaper (sky blue with stars + clouds)
im = Image.new('RGBA', (1024, 1024), hx('#8EC8F0')); d = ImageDraw.Draw(im)
for k in range(26):
    x, y = R.uniform(0, 1024), R.uniform(0, 1024); r = R.uniform(18, 34); pts = []
    for i in range(10): a = math.pi * i / 5 - math.pi / 2; rr = r if i % 2 == 0 else r * 0.45; pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=hx('#FFE27A'))
for k in range(8):
    x, y = R.uniform(0, 1024), R.uniform(0, 1024)
    for dx, dy, r in [(0, 0, 40), (40, -14, 46), (84, 0, 38)]: d.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=hx('#FFFFFF'))
noise(im, 6); save(im, 'wall_toy', 1.0)
# rug
im = Image.new('RGBA', (1024, 1024), hx('#E8343A')); d = ImageDraw.Draw(im)
for k, c in enumerate(['#FFC93A', '#2F8FE0', '#3EB04A', '#FFFFFF', '#E8343A', '#FFC93A']):
    m = 60 + k * 70; d.rectangle([m, m, 1024 - m, 1024 - m], outline=hx(c), width=34)
noise(im, 8); save(im, 'rug', 1.0)

# ===================================================================== Paris facade (night: lit windows) + day variant
def facade(name, night):
    W, H = 1024, 1024; im = Image.new('RGBA', (W, H), hx('#E8D8B0' if not night else '#8A7A9A')); d = ImageDraw.Draw(im)
    for y in range(0, H, 64): d.line([(0, y), (W, y)], fill=sh('#E8D8B0' if not night else '#8A7A9A', 0.88), width=3)
    for row, y in enumerate((120, 380, 640)):
        for x in (60, 310, 560, 810):
            lit = night and R.random() < 0.6
            d.rectangle([x, y, x + 150, y + 210], fill=hx('#FFC85A' if lit else ('#3A4A6A' if not night else '#2A2448')), outline=INK, width=6)
            d.line([(x + 75, y), (x + 75, y + 210)], fill=INK, width=5); d.line([(x, y + 90), (x + 150, y + 90)], fill=INK, width=5)
            d.rectangle([x - 14, y + 190, x + 164, y + 230], fill=hx('#2A2A30'))
            for b in range(x - 10, x + 164, 18): d.line([(b, y + 230), (b, y + 270)], fill=hx('#2A2A30'), width=4)
            d.rectangle([x - 20, y + 266, x + 170, y + 276], fill=hx('#2A2A30'))
    d.rectangle([0, 900, W, H], fill=hx('#5A2A3A' if night else '#9D0D3A'))
    blotch(im, 30, 0.88); noise(im, 8); save(im, name, 0.9)
facade('facade_night', True); facade('facade_day', False)
# zinc roofs (blue-grey with seams)
im = Image.new('RGBA', (512, 512), hx('#5A6A8A')); d = ImageDraw.Draw(im)
for x in range(0, 512, 40): d.line([(x, 0), (x, 512)], fill=hx('#46546E'), width=6)
noise(im, 8, 2000); save(im, 'roof', 0.8)

# ===================================================================== newspaper, calendar pages, signs
def newspaper(name, head, sub):
    W, H = 768, 1024; im = Image.new('RGBA', (W, H), hx('#F2E8CC')); d = ImageDraw.Draw(im)
    ct(d, W / 2, 70, 'LE PETIT JOURNAL', F(58, 'Black'), INK); d.line([(30, 120), (W - 30, 120)], fill=INK, width=6)
    ct(d, W / 2, 200, head, F(86, 'Black'), hx('#C8202A')); ct(d, W / 2, 290, sub, F(30, 'ExtraBold'), INK)
    d.rectangle([90, 350, W - 90, 760], fill=hx('#D8CCAA'), outline=INK, width=6)
    d.rectangle([260, 430, W - 260, 680], fill=hx('#E8DCBA'), outline=hx('#8A7A5A'), width=4)   # the empty wall patch
    for x, y in [(270, 440), (W - 270, 440), (270, 670), (W - 270, 670)]: d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=INK)
    ct(d, W / 2, 555, '?', F(150, 'Black'), hx('#8A7A5A'))
    for y in range(800, 1000, 30): d.line([(60, y), (R.uniform(500, W - 60), y)], fill=hx('#7A6E5A'), width=10)
    noise(im, 6, 3000); save(im, name, 0.6)
newspaper('news', 'STOLEN!', 'MONA LISA VANISHES FROM THE LOUVRE')
for yr, c in [('1911', '#C8202A'), ('1912', '#2F6FC0'), ('1913', '#3E9A4A')]:
    im = Image.new('RGBA', (512, 640), hx('#FAF6EA')); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 512, 170], fill=hx(c)); ct(d, 256, 90, yr, F(130, 'Black'), hx('#FFFFFF'))
    for r in range(5):
        for k in range(7): d.rectangle([30 + k * 66, 200 + r * 85, 80 + k * 66, 260 + r * 85], outline=hx('#B8B0A0'), width=3)
    for k in range(2): d.ellipse([140 + k * 200, 18, 172 + k * 200, 50], fill=hx('#2A2A30'))
    save(im, 'cal_' + yr, 0.5)
def sign(name, txt, bg, fg, w=1024, h=256, size=110, border='#D8A030'):
    im = Image.new('RGBA', (w, h), hx(bg)); d = ImageDraw.Draw(im)
    d.rectangle([8, 8, w - 8, h - 8], outline=hx(border), width=14); ct(d, w / 2, h / 2, txt, F(size, 'Black'), hx(fg))
    noise(im, 5, 1500); save(im, name, 0.5)
sign('sign_louvre', 'MUSÉE DU LOUVRE', '#1E2A4A', '#F4D27A', size=100)
sign('sign_gare', 'GARE DE LYON', '#2A4A2A', '#F4EFE2', size=110)
sign('sign_police', 'POLICE', '#1E3A7A', '#FFFFFF', 768, 256, 130)
sign('sign_hotel', 'HOTEL TRIPOLI', '#7A1E2A', '#F4D27A', size=104)
sign('sign_wanted', 'WANTED: MONA', '#F2E8CC', '#2A1A10', 1024, 256, 96, '#2A1A10')
sign('tag_toy', 'MINE!', '#FFC93A', '#C8202A', 512, 256, 110, '#C8202A')
# train carriage side (green with windows)
im = Image.new('RGBA', (2048, 512), hx('#2E6A3A')); d = ImageDraw.Draw(im)
d.rectangle([0, 0, 2048, 40], fill=hx('#E0B030')); d.rectangle([0, 470, 2048, 512], fill=hx('#1E1E22'))
for x in range(80, 2000, 260):
    d.rounded_rectangle([x, 110, x + 170, 300], 18, fill=hx('#FFD27A'), outline=hx('#E0B030'), width=8)
ct(d, 1024, 400, 'PARIS — ROMA', F(64, 'Black'), hx('#E0B030'))
noise(im, 6, 3000); save(im, 'train', 0.7)
# trunk (wood with iron bands)
im = Image.new('RGBA', (1024, 1024), hx('#8A5228')); d = ImageDraw.Draw(im)
for y in range(0, 1024, 100): d.line([(0, y), (1024, y)], fill=hx('#5A3216'), width=6)
for x in (120, 480, 860): d.rectangle([x, 0, x + 60, 1024], fill=hx('#3A3A44'))
for x in (150, 510, 890):
    for y in range(40, 1024, 120): d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=hx('#B8B8C8'))
noise(im, 9); save(im, 'trunk', 0.8)
# Florence window view: red roofs, the Duomo dome, blue sky
im = Image.new('RGBA', (1024, 1024), hx('#6CC0F0')); d = ImageDraw.Draw(im)
for y in range(0, 520): d.line([(0, y), (1024, y)], fill=(108 + y // 6, 192 + y // 12, 240))
d.ellipse([140, 140, 260, 220], fill=hx('#FFFFFF')); d.ellipse([200, 120, 330, 210], fill=hx('#FFFFFF'))
d.chord([330, 260, 700, 700], 180, 360, fill=hx('#D8642A'), outline=INK, width=8)
for k in range(9): x = 350 + k * 40; d.line([(x, 480), (515 + (x - 515) * 0.4, 280)], fill=hx('#F4EFE2'), width=6)
d.rectangle([480, 220, 550, 290], fill=hx('#F4EFE2'), outline=INK, width=5)
d.rectangle([300, 480, 730, 620], fill=hx('#F4EFE2'), outline=INK, width=6)
d.rectangle([790, 230, 860, 620], fill=hx('#F4EFE2'), outline=INK, width=6); d.polygon([(780, 230), (825, 170), (870, 230)], fill=hx('#D8642A'))
for k in range(16):
    x = R.uniform(-40, 1000); y = R.uniform(560, 900); w = R.uniform(140, 260)
    d.rectangle([x, y, x + w, 1024], fill=hx(R.choice(['#F2D8A8', '#E8C890', '#F4E2BC'])), outline=INK, width=4)
    d.polygon([(x - 10, y), (x + w / 2, y - 50), (x + w + 10, y)], fill=hx(R.choice(['#C8502A', '#D8642A', '#B8401E'])), outline=INK)
noise(im, 6); save(im, 'florence', 0.8)
# night Paris skyline backdrop (with the tower) for the street set
im = Image.new('RGBA', (2048, 1024), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for k in range(30):
    x = k * 70 + R.uniform(-10, 10); h = R.uniform(250, 520); d.rectangle([x, 1024 - h, x + 76, 1024], fill=hx('#2A1E52'))
    for j in range(6):
        if R.random() < 0.5: wy = 1024 - h + 40 + j * 70; d.rectangle([x + 20, wy, x + 40, wy + 28], fill=hx('#FFC85A'))
tx = 1500; d.polygon([(tx - 150, 1024), (tx - 20, 300), (tx, 40), (tx + 20, 300), (tx + 150, 1024), (tx + 90, 1024), (tx, 600), (tx - 90, 1024)], fill=hx('#3A2A6A'))
for y in (420, 640, 820): d.line([(tx - (1024 - y) * 0.2 - 20, y), (tx + (1024 - y) * 0.2 + 20, y)], fill=hx('#FFC85A'), width=8)
im.save(os.path.join(D, 'skyline.png'))
print('tex ok', len(os.listdir(D)))
