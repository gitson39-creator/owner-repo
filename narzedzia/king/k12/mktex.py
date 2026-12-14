# K12 TURTLE HOUSE: painted, dense, saturated textures (KING style). python3 mktex.py
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex'); os.makedirs(D, exist_ok=True)
def hx(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def sh(c, k): return tuple(max(0, min(255, int(x * k))) for x in c[:3]) + (255,)
def save(im, n, blur=0.8): (im.filter(ImageFilter.GaussianBlur(blur)) if blur else im).convert('RGB').save(os.path.join(D, n + '.png'))
R = random.Random(5)
def noise(im, amt=10, n=9000, size=(2, 6)):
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
INK = '#3A120A'
def star(d, cx, cy, r, col, n=8, inner=0.45):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n; rr = r if i % 2 == 0 else r * inner; pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col)
def meander_band(d, x0, y0, x1, y1, bg, fg):
    d.rectangle([x0, y0, x1, y1], fill=bg); hh = y1 - y0; s = hh * 0.6; yc = (y0 + y1) / 2; lw = max(3, int(hh * 0.1)); x = x0
    d.rectangle([x0, y0, x1, y0 + hh * 0.1], fill=fg); d.rectangle([x0, y1 - hh * 0.1, x1, y1], fill=fg)
    while x < x1:
        pts = [(x, yc + s / 2), (x, yc - s / 2), (x + s, yc - s / 2), (x + s, yc + s * 0.15), (x + s * 0.45, yc + s * 0.15), (x + s * 0.45, yc - s * 0.1)]
        d.line(pts, fill=fg, width=lw); d.line([(x, yc + s / 2), (x + s * 1.3, yc + s / 2)], fill=fg, width=lw); x += s * 1.3

# ---- fortune tent cloth: purple/red vertical stripes with gold stars and moons
im = Image.new('RGBA', (1024, 1024), hx('#5A1070')); d = ImageDraw.Draw(im)
for k in range(8):
    if k % 2: d.rectangle([k * 128, 0, (k + 1) * 128, 1024], fill=hx('#9D0D3A'))
for y in range(40, 1024, 150):
    for x in range(64, 1024, 128):
        if ((x // 128) + (y // 150)) % 2: star(d, x, y, 22, hx('#F0B429'), 5)
        else: d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=hx('#F0B429')); d.ellipse([x - 9, y - 22, x + 25, y + 12], fill=hx('#5A1070') if (x // 128) % 2 == 0 else hx('#9D0D3A'))
meander_band(d, 0, 0, 1024, 70, hx('#2E0A5A'), hx('#E2A01A')); meander_band(d, 0, 954, 1024, 1024, hx('#2E0A5A'), hx('#E2A01A'))
for k in range(1, 8): d.line([(k * 128, 0), (k * 128, 1024)], fill=hx(INK), width=6)
blotch(im, 40, 0.78); save(im, 'tent')
# ---- rug: crimson with gold diamonds + borders
im = Image.new('RGBA', (1024, 1536), hx('#9D0D09')); d = ImageDraw.Draw(im)
d.rectangle([40, 40, 984, 1496], outline=hx('#E2A01A'), width=26); d.rectangle([100, 100, 924, 1436], outline=hx('#2E0A5A'), width=40)
for y in range(220, 1400, 170):
    for x in range(220, 900, 170):
        d.polygon([(x, y - 70), (x + 60, y), (x, y + 70), (x - 60, y)], fill=hx('#E2A01A')); d.polygon([(x, y - 34), (x + 28, y), (x, y + 34), (x - 28, y)], fill=hx('#6C117F'))
noise(im, 8, 4000); blotch(im, 30, 0.8); save(im, 'rug')
# ---- small table cloth (purple, gold fringe dots)
im = Image.new('RGBA', (512, 512), hx('#6C117F')); d = ImageDraw.Draw(im)
for y in range(0, 512, 64):
    for x in range(0, 512, 64): star(d, x + 32, y + 32, 12, hx('#E9B23A'), 4)
d.rectangle([0, 470, 512, 512], fill=hx('#E2A01A')); save(im, 'tcloth')
# ---- sandstone wall blocks with drawn cracks (houses, city)
def blocks(name, base, mortar, bw=170, bh=90, W=1024, H=1024, crack=True, vary=0.08):
    im = Image.new('RGBA', (W, H), hx(mortar)); d = ImageDraw.Draw(im); b = hx(base)
    for r in range(H // bh + 1):
        off = (bw // 2) if r % 2 else 0
        for c in range(-1, W // bw + 2):
            x0 = c * bw + off + 5; y0 = r * bh + 5; k = 1 + R.uniform(-vary, vary)
            d.rounded_rectangle([x0, y0, x0 + bw - 10, y0 + bh - 10], 8, fill=sh(b, k), outline=hx(INK), width=5)
            d.line([(x0 + 6, y0 + bh - 14), (x0 + bw - 16, y0 + bh - 14)], fill=sh(b, k * 0.86), width=4)
            if crack and R.random() < 0.22:
                cx, cy = x0 + R.uniform(20, bw - 30), y0 + R.uniform(10, bh - 30); pts = [(cx, cy)]
                for i in range(3): cx += R.uniform(-18, 18); cy += R.uniform(8, 20); pts.append((cx, cy))
                d.line(pts, fill=hx(INK), width=4)
    noise(im, 9, 6000); blotch(im); return im
save(blocks('sandstone', '#D9B878', '#9C7A45'), 'sandstone')
save(blocks('whitewall', '#F2E6D0', '#C9B89A', 220, 110, crack=True, vary=0.04), 'whitewall')
save(blocks('theatre', '#E8DCC2', '#A8987A', 256, 70, crack=True, vary=0.05), 'theatre')
# ---- tally wall: sandstone blocks covered in tally marks (groups of 5), scratched dark
im = blocks('tallyb', '#D9A86A', '#9C7A45', 200, 100); d = ImageDraw.Draw(im)
for y in range(30, 1000, 62):
    x = R.uniform(10, 40)
    while x < 990:
        for i in range(4): d.line([(x + 11 * i, y + R.uniform(-2, 2)), (x + 11 * i + R.uniform(-3, 3), y + 40)], fill=hx('#2A0A06'), width=5)
        d.line([(x - 6, y + 32), (x + 42, y + 6)], fill=hx('#2A0A06'), width=5); x += R.uniform(62, 80)
save(im, 'tally')
# ---- terracotta roof tiles
im = Image.new('RGBA', (512, 512), hx('#9E3A1E')); d = ImageDraw.Draw(im)
for y in range(0, 512, 48):
    for x in range(-32, 512, 64):
        o = 32 if (y // 48) % 2 else 0; d.ellipse([x + o, y, x + o + 62, y + 60], fill=hx('#C9572B')); d.arc([x + o, y, x + o + 62, y + 60], 0, 180, fill=hx(INK), width=6)
save(im, 'roof')
# ---- street: pink/violet flagstones with cracks (night) & warm (day)
def flags(name, base, joint):
    im = Image.new('RGBA', (1024, 1024), hx(joint)); d = ImageDraw.Draw(im); b = hx(base)
    y = 0
    while y < 1024:
        h = R.choice([110, 140, 170]); x = R.uniform(-80, 0)
        while x < 1024:
            w = R.choice([150, 190, 240]); k = 1 + R.uniform(-0.07, 0.07)
            d.rounded_rectangle([x + 4, y + 4, x + w - 4, y + h - 4], 10, fill=sh(b, k), outline=hx('#2A1440'), width=7)
            if R.random() < 0.25: d.line([(x + w * 0.3, y + 10), (x + w * 0.45, y + h * 0.5), (x + w * 0.4, y + h - 12)], fill=hx(INK), width=4)
            x += w
        y += h
    noise(im, 7, 5000); blotch(im); save(im, name)
flags('street', '#E0B45E', '#2A1440')
# ---- grass painted with flower dots
im = Image.new('RGBA', (1024, 1024), hx('#4FA83A')); d = ImageDraw.Draw(im)
for i in range(2600):
    x, y = R.uniform(0, 1024), R.uniform(0, 1024); c = R.choice(['#3F9A2E', '#62BC45', '#5AB03E', '#78C850'])
    d.line([(x, y), (x + R.uniform(-5, 5), y - R.uniform(10, 22))], fill=hx(c), width=4)
for i in range(160):
    x, y = R.uniform(0, 1024), R.uniform(0, 1024); c = R.choice(['#FFFFFF', '#FFD84A', '#FF8FB0'])
    for a in range(5): d.ellipse([x + 7 * math.cos(a * 1.26) - 4, y + 7 * math.sin(a * 1.26) - 4, x + 7 * math.cos(a * 1.26) + 4, y + 7 * math.sin(a * 1.26) + 4], fill=hx(c))
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=hx('#F0A020'))
save(im, 'grass', 0.6)
# ---- dry hill grass (Sicily): golden
im = Image.new('RGBA', (1024, 1024), hx('#C9A84A')); d = ImageDraw.Draw(im)
for i in range(3000):
    x, y = R.uniform(0, 1024), R.uniform(0, 1024); c = R.choice(['#9A7A2A', '#E0C060', '#7A6420', '#6E8A30', '#5A4418'])
    d.line([(x, y), (x + R.uniform(-5, 5), y - R.uniform(10, 24))], fill=hx(c), width=4)
for i in range(70):     # pebbles with ink outline
    x, y = R.uniform(0, 1024), R.uniform(0, 1024); r = R.uniform(6, 16)
    d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=hx(R.choice(['#B8A88A', '#9A8E7A', '#D0C0A0'])), outline=hx(INK), width=3)
for i in range(40):
    x, y = R.uniform(0, 1024), R.uniform(0, 1024); c = R.choice(['#FFFFFF', '#FF6A8A', '#B05AE0'])
    for a in range(5): d.ellipse([x + 7 * math.cos(a * 1.26) - 4, y + 7 * math.sin(a * 1.26) - 4, x + 7 * math.cos(a * 1.26) + 4, y + 7 * math.sin(a * 1.26) + 4], fill=hx(c))
blotch(im, 50, 0.72); save(im, 'drygrass', 0.4)
# ---- turtle shell: hex scutes
im = Image.new('RGBA', (1024, 512), hx('#4A6A22')); d = ImageDraw.Draw(im)
for r in range(5):
    for c in range(9):
        cx = c * 120 + (60 if r % 2 else 0); cy = r * 110 + 40; rr = 52
        pts = [(cx + rr * math.cos(math.radians(60 * i + 30)), cy + rr * 0.9 * math.sin(math.radians(60 * i + 30))) for i in range(6)]
        d.polygon(pts, fill=hx('#7A9A2E'), outline=hx('#3A4A14')); d.line(pts + [pts[0]], fill=hx('#2E3A10'), width=8)
        pi = [(cx + 0.55 * (p[0] - cx), cy + 0.55 * (p[1] - cy)) for p in pts]; d.polygon(pi, fill=hx('#98B83E'))
save(im, 'shell', 0.8)
# ---- asphalt with parking lines (modern)
im = Image.new('RGBA', (1024, 1024), hx('#4A4E5A')); noise(im, 14, 9000, (1, 3)); d = ImageDraw.Draw(im)
for x in range(0, 1024, 256): d.rectangle([x, 0, x + 14, 700], fill=hx('#F4F2EA'))
d.rectangle([0, 700, 1024, 716], fill=hx('#F4F2EA'))
save(im, 'asphalt', 0.5)
# ---- banner: purple with gold mask (theatre) & gold border
im = Image.new('RGBA', (512, 1024), hx('#6C117F')); d = ImageDraw.Draw(im)
d.rectangle([20, 20, 492, 1004], outline=hx('#E2A01A'), width=18)
d.ellipse([136, 300, 376, 560], fill=hx('#F2E6D0')); d.arc([186, 380, 236, 420], 200, 340, fill=hx('#2A1016'), width=10); d.arc([276, 380, 326, 420], 200, 340, fill=hx('#2A1016'), width=10)
d.arc([196, 430, 316, 520], 20, 160, fill=hx('#2A1016'), width=12)
for x in range(40, 480, 60): d.polygon([(x, 1004), (x + 30, 1004), (x + 15, 1040)], fill=hx('#E2A01A'))
save(im, 'banner')
# ---- scroll paper
im = Image.new('RGBA', (512, 256), hx('#F3E2B4')); d = ImageDraw.Draw(im)
for y in range(40, 230, 26): d.line([(40, y), (40 + R.uniform(300, 430), y)], fill=hx('#5A3A2A'), width=5)
save(im, 'scroll')
# ---- olive tree bark
im = Image.new('RGBA', (512, 512), hx('#7A5A3A')); d = ImageDraw.Draw(im)
for i in range(60): x = R.uniform(0, 512); d.line([(x, 0), (x + R.uniform(-40, 40), 512)], fill=hx(R.choice(['#5A3E26', '#8E6E4A', '#6A4C30'])), width=R.randint(4, 12))
save(im, 'bark')
# ---- column flutes (marble)
im = Image.new('RGBA', (512, 512), hx('#F2EAD8')); d = ImageDraw.Draw(im)
for x in range(0, 512, 32): d.rectangle([x + 4, 0, x + 12, 512], fill=hx('#B8A888')); d.line([(x + 4, 0), (x + 4, 512)], fill=hx(INK), width=3)
blotch(im, 20, 0.85)
save(im, 'column')
# ---- palace-style floor tiles: cream squares, coloured diamonds, gold/ink joints (reference floor)
def tiles(name, base, cols, joint='#B07A2A', n=6):
    im = Image.new('RGBA', (1024, 1024), hx(joint)); d = ImageDraw.Draw(im); s = 1024 // n
    for r in range(n):
        for c in range(n):
            x0, y0 = c * s, r * s; d.rectangle([x0 + 5, y0 + 5, x0 + s - 5, y0 + s - 5], fill=sh(hx(base), 1 + R.uniform(-0.05, 0.05)), outline=hx(INK), width=3)
            cx, cy = x0 + s / 2, y0 + s / 2; k = s * 0.3; col = hx(cols[(r + c) % len(cols)])
            d.polygon([(cx, cy - k), (cx + k, cy), (cx, cy + k), (cx - k, cy)], fill=col, outline=hx(INK)); k2 = k * 0.45
            d.polygon([(cx, cy - k2), (cx + k2, cy), (cx, cy + k2), (cx - k2, cy)], fill=hx('#F0C040'))
            for (qx, qy) in ((x0 + 5, y0 + 5), (x0 + s - 5, y0 + 5), (x0 + 5, y0 + s - 5), (x0 + s - 5, y0 + s - 5)):
                d.ellipse([qx - 9, qy - 9, qx + 9, qy + 9], fill=hx('#9D0D3A'), outline=hx(INK))
    noise(im, 6, 3000); blotch(im, 30, 0.85); save(im, name)
tiles('tiles', '#EFD9A8', ['#9D0D3A', '#6C117F', '#2E7A4A', '#C0501A'])
tiles('tiles2', '#E8C890', ['#6C117F', '#9D0D3A'], '#7A3A1A', 5)
print('tex done', len(os.listdir(D)))
