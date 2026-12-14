# K12 round 4: dense, high-contrast surface detail for the flat shots (animals, hill, parking, tent table). python3 mktex4.py
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex'); os.makedirs(D, exist_ok=True)
def hx(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def save(im, n, blur=0.6): (im.filter(ImageFilter.GaussianBlur(blur)) if blur else im).convert('RGB').save(os.path.join(D, n + '.png'))
R = random.Random(44)
INK = '#3A120A'

def feathers(name, base, light, dark, W=1024, H=512, fw=64, fh=46, tip=None):
    """scalloped feather rows (UV sphere: u around, v pole-to-pole) with ink edges and a light shaft"""
    im = Image.new('RGBA', (W, H), hx(dark)); d = ImageDraw.Draw(im)
    rows = int(H / fh) + 2
    for r in range(rows):
        y = r * fh - fh * 0.5
        for c in range(int(W / fw) + 2):
            x = c * fw + (fw / 2 if r % 2 else 0) - fw / 2
            col = base if (c + r) % 3 else light
            d.pieslice([x - fw * 0.55, y - fh * 0.9, x + fw * 0.55, y + fh * 1.05], 0, 180, fill=hx(col), outline=hx(INK), width=5)
            d.line([(x, y - fh * 0.2), (x, y + fh * 0.85)], fill=hx(light if col == base else base), width=3)
            if tip: d.arc([x - fw * 0.42, y - fh * 0.6, x + fw * 0.42, y + fh * 0.85], 20, 160, fill=hx(tip), width=4)
    return im
save(feathers('eagle_body', '#8A5226', '#B0743A', '#4A2410', tip='#D8A060'), 'feath_eagle')
save(feathers('eagle_wing', '#6A3C18', '#94602C', '#2E1608', fw=90, fh=60, tip='#C08A48'), 'feath_wing')
save(feathers('eagle_tip', '#3A2212', '#5A3A1E', '#1A0C06', fw=80, fh=70), 'feath_tip')
save(feathers('gull_body', '#F4F4F0', '#FFFFFF', '#B8BCC6', fw=56, fh=40, tip='#D8DCE6'), 'feath_gull')
save(feathers('gull_wing', '#A8B0BC', '#C8CED8', '#5A6070', fw=90, fh=60, tip='#E0E4EC'), 'feath_gullw')
save(feathers('pig', '#8A8E9E', '#A8ACBC', '#4A4E5E', fw=50, fh=36, tip='#7AA0A0'), 'feath_pig')

# ---- turtle shell: big hex scutes, thick ink grooves, growth rings, light/dark scutes
im = Image.new('RGBA', (1024, 512), hx('#2E3A10')); d = ImageDraw.Draw(im)
for r in range(6):
    for c in range(9):
        cx = c * 120 + (60 if r % 2 else 0); cy = r * 100 + 20; rr = 58
        pts = [(cx + rr * math.cos(math.radians(60 * i + 30)), cy + rr * 0.9 * math.sin(math.radians(60 * i + 30))) for i in range(6)]
        base = ['#6E8E26', '#86A632', '#5E7E20'][(r + c) % 3]
        d.polygon(pts, fill=hx(base))
        for k, (s_, col) in enumerate([(0.75, '#9CBA40'), (0.5, '#B2C858'), (0.28, '#D0D870')]):
            pi = [(cx + s_ * (p[0] - cx), cy + s_ * (p[1] - cy)) for p in pts]; d.polygon(pi, fill=hx(col), outline=hx('#4A5A18'))
            d.line(pi + [pi[0]], fill=hx('#4A5A18'), width=3)
        d.line(pts + [pts[0]], fill=hx('#22280A'), width=16)
save(im, 'shell', 0.5)
# ---- plastron (belly): cream plates with ink grid
im = Image.new('RGBA', (512, 512), hx('#E8D27A')); d = ImageDraw.Draw(im)
for x in range(0, 512, 128): d.line([(x, 0), (x, 512)], fill=hx('#7A5A20'), width=10)
for y in range(0, 512, 96): d.line([(0, y), (512, y)], fill=hx('#7A5A20'), width=10)
save(im, 'plastron', 0.6)
# ---- turtle skin: green with dark spots and scale dots
im = Image.new('RGBA', (512, 512), hx('#8CB840')); d = ImageDraw.Draw(im)
for i in range(260):
    x, y = R.uniform(0, 512), R.uniform(0, 512); r = R.uniform(4, 14)
    d.ellipse([x - r, y - r, x + r, y + r], fill=hx(R.choice(['#5E8A26', '#4A7020', '#B0D060'])), outline=hx('#3A5010'), width=2)
save(im, 'tskin', 0.6)
# ---- clam: radial ridges
im = Image.new('RGBA', (512, 512), hx('#E8D6B8')); d = ImageDraw.Draw(im)
for k in range(0, 512, 32):
    d.rectangle([k, 0, k + 12, 512], fill=hx('#B89A70'))
    d.rectangle([k + 16, 0, k + 20, 512], fill=hx('#F8ECD8'))
for y in range(60, 512, 90): d.line([(0, y), (512, y)], fill=hx('#9A7A50'), width=5)
save(im, 'clam', 0.6)
# ---- asphalt: cracks, oil stains, painted bays, arrows, manhole
im = Image.new('RGBA', (1024, 1024), hx('#4E525E')); d = ImageDraw.Draw(im)
for i in range(16000):
    x, y = R.uniform(0, 1024), R.uniform(0, 1024); r = R.uniform(1, 3); k = R.choice(['#3E424C', '#5E626E', '#686C78', '#44484F'])
    d.ellipse([x - r, y - r, x + r, y + r], fill=hx(k))
for i in range(30):
    x, y = R.uniform(0, 1024), R.uniform(0, 1024); r = R.uniform(20, 60); d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=hx('#383B44'))
for i in range(40):
    x, y = R.uniform(0, 1024), R.uniform(0, 1024); pts = [(x, y)]
    for j in range(6): x += R.uniform(-30, 30); y += R.uniform(-30, 30); pts.append((x, y))
    d.line(pts, fill=hx('#24262C'), width=3)
for x in range(0, 1024, 256): d.rectangle([x, 0, x + 16, 700], fill=hx('#F4F2EA'))
d.rectangle([0, 700, 1024, 718], fill=hx('#F4F2EA'))
for x in range(128, 1024, 256):
    d.polygon([(x - 20, 860), (x + 20, 860), (x + 20, 800), (x + 44, 800), (x, 750), (x - 44, 800), (x - 20, 800)], fill=hx('#F2C14A'))
d.rectangle([0, 980, 1024, 1000], fill=hx('#F2C14A'))
save(im, 'asphalt', 0.4)
# ---- dry hill grass: denser, higher contrast strokes + flowers + pebbles
im = Image.new('RGBA', (1024, 1024), hx('#C29E44')); d = ImageDraw.Draw(im)
for i in range(7000):
    x, y = R.uniform(0, 1024), R.uniform(0, 1024); c = R.choice(['#8A6A20', '#E8C860', '#6A5418', '#6E8A30', '#4A3810', '#F0D878'])
    d.line([(x, y), (x + R.uniform(-6, 6), y - R.uniform(12, 28))], fill=hx(c), width=4)
for i in range(140):
    x, y = R.uniform(0, 1024), R.uniform(0, 1024); r = R.uniform(6, 18)
    d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=hx(R.choice(['#B8A88A', '#9A8E7A', '#D8C8A8'])), outline=hx(INK), width=3)
for i in range(120):
    x, y = R.uniform(0, 1024), R.uniform(0, 1024); c = R.choice(['#FFFFFF', '#FF6A8A', '#B05AE0', '#FFD84A'])
    for a in range(5): d.ellipse([x + 7 * math.cos(a * 1.26) - 4, y + 7 * math.sin(a * 1.26) - 4, x + 7 * math.cos(a * 1.26) + 4, y + 7 * math.sin(a * 1.26) + 4], fill=hx(c))
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=hx('#F0A020'))
save(im, 'drygrass', 0.3)
# ---- table cloth: crimson + gold meander bands + medallions (KING table look)
im = Image.new('RGBA', (512, 512), hx('#8A0C30')); d = ImageDraw.Draw(im)
for y in range(0, 512, 128):
    d.rectangle([0, y, 512, y + 20], fill=hx('#E2A01A'))
    for x in range(0, 512, 40):
        d.line([(x, y + 4), (x + 14, y + 4), (x + 14, y + 16), (x + 4, y + 16), (x + 4, y + 10)], fill=hx('#5A0A20'), width=3)
for y in range(64, 512, 128):
    for x in range(32, 512, 96):
        d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=hx('#E9B23A'), outline=hx(INK), width=4)
        d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=hx('#6C117F'))
save(im, 'tcloth', 0.5)
# ---- hood with gold embroidered trim + moons (fortune teller)
im = Image.new('RGBA', (512, 512), hx('#1E3A1E')); d = ImageDraw.Draw(im)
for y in range(0, 512, 64):
    for x in range(0, 512, 64):
        if (x // 64 + y // 64) % 2: d.ellipse([x + 22, y + 22, x + 42, y + 42], fill=hx('#E2A01A'))
        else: d.ellipse([x + 20, y + 20, x + 44, y + 44], fill=hx('#E2A01A')); d.ellipse([x + 26, y + 16, x + 50, y + 40], fill=hx('#1E3A1E'))
save(im, 'hood', 0.5)
print('ok')
# ---- sea seen from the hill/sky: purple-violet with drawn wave crests + sun glints
R2 = random.Random(8)
im = Image.new('RGBA', (1024, 1024), hx('#5A3A8A')); d = ImageDraw.Draw(im)
for i in range(900):
    x, y = R2.uniform(0, 1024), R2.uniform(0, 1024); w = R2.uniform(14, 40)
    d.arc([x - w, y - w * 0.35, x + w, y + w * 0.35], 200, 340, fill=hx(R2.choice(['#8A6AC0', '#A884D8', '#3E2468', '#FFB0B8'])), width=4)
for i in range(120):
    x, y = R2.uniform(0, 1024), R2.uniform(0, 1024); d.ellipse([x - 4, y - 2, x + 4, y + 2], fill=hx('#FFE0A0'))
save(im, 'sea', 0.5)
print('sea ok')
