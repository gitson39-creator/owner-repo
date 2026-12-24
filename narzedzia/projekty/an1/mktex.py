# painted textures for the anime film (PIL): clouds, kingdoms panorama, sand, feathers, city walls, stars, light rays
# usage: python3 mktex.py tex/
import sys, os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageChops
O = sys.argv[1]; os.makedirs(O, exist_ok=True); R = random.Random(7)
def rgba(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

def cloud(path, w, h, lit, shade, n=18, seed=1, flat_bottom=True):
    """anime cumulus: union of circles, two-tone (lit top-left, shade bottom-right), soft alpha edge"""
    r = random.Random(seed); S = 2
    m = Image.new('L', (w * S, h * S), 0); d = ImageDraw.Draw(m)
    blobs = []
    for i in range(n):
        x = r.uniform(0.15, 0.85) * w * S; rr = r.uniform(0.08, 0.2) * w * S * (1 - abs(x / (w * S) - 0.5))
        y = h * S * 0.72 - r.uniform(0, 0.45) * h * S * (1 - abs(x / (w * S) - 0.5) * 1.4) ; blobs.append((x, y, rr))
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=255)
    if flat_bottom: d.rectangle([0, h * S * 0.74, w * S, h * S], fill=0)
    sh = Image.new('L', m.size, 0); ds = ImageDraw.Draw(sh)
    for x, y, rr in blobs: ds.ellipse([x - rr * 0.7 + rr * 0.3, y - rr * 0.7 + rr * 0.62, x + rr * 0.7 + rr * 0.3, y + rr * 0.7 + rr * 0.62], fill=255)
    sh = ImageChops.multiply(sh, m)
    im = Image.new('RGBA', m.size, rgba(lit)); im.paste(Image.new('RGBA', m.size, rgba(shade)), (0, 0), sh)
    im.putalpha(m.filter(ImageFilter.GaussianBlur(3)))
    im.resize((w, h), Image.LANCZOS).save(path)

for i, (lit, shade) in enumerate([('#FFE2C8', '#E08AA0'), ('#FFD6B0', '#C870A8'), ('#FFF0DA', '#E8A0A8')]):
    cloud(f'{O}/cloud_dusk{i}.png', 1024, 512, lit, shade, seed=10 + i)
for i, (lit, shade) in enumerate([('#FFFFFF', '#A8B8E8'), ('#F4F8FF', '#8EA0D8')]):
    cloud(f'{O}/cloud_day{i}.png', 1024, 512, lit, shade, seed=20 + i)
for i, (lit, shade) in enumerate([('#FFF2D8', '#F0B8A0'), ('#FFFFFF', '#F2C8B8')]):
    cloud(f'{O}/cloud_dawn{i}.png', 1024, 512, lit, shade, seed=30 + i)
cloud(f'{O}/cloud_night0.png', 1024, 512, '#6A6AB8', '#2E2A6A', seed=40)

# sea of clouds seen from the mountain (tileable-ish, top view): bumpy pink/white
w = 2048; im = Image.new('RGBA', (w, w), rgba('#F6D6E0')); d = ImageDraw.Draw(im)
for k in range(900):
    x, y, rr = R.uniform(0, w), R.uniform(0, w), R.uniform(30, 120)
    d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=rgba('#D89AB8'))
    d.ellipse([x - rr * 0.92, y - rr * 1.02, x + rr * 0.86, y + rr * 0.8], fill=rgba('#FFF0F4'))
im.filter(ImageFilter.GaussianBlur(2)).save(f'{O}/cloudsea.png')

# sand: warm base, wind ripples (thin darker arcs), speckles
w = 1024; im = Image.new('RGB', (w, w), (232, 178, 118)); d = ImageDraw.Draw(im)
for k in range(140):
    y = R.uniform(0, w); x = R.uniform(-200, w); L = R.uniform(120, 360)
    pts = [(x + t, y + 10 * math.sin(t / 40.0 + k)) for t in range(0, int(L), 8)]
    d.line(pts, fill=(206, 144, 104), width=3)
for k in range(5000):
    x, y = R.uniform(0, w), R.uniform(0, w); c = R.choice([(246, 200, 140), (210, 150, 104), (190, 120, 100)])
    d.point((x, y), fill=c)
im.save(f'{O}/sand.png')

# rock: banded strata with cracks (box projection)
w = 1024; im = Image.new('RGB', (w, w), (196, 132, 94)); d = ImageDraw.Draw(im)
for k in range(30):
    y = R.uniform(0, w); d.rectangle([0, y, w, y + R.uniform(6, 30)], fill=R.choice([(176, 112, 86), (212, 152, 108), (160, 96, 84)]))
for k in range(60):
    x, y = R.uniform(0, w), R.uniform(0, w); pts = [(x, y)]
    for j in range(5): x += R.uniform(-30, 30); y += R.uniform(10, 40); pts.append((x, y))
    d.line(pts, fill=(110, 60, 70), width=3)
im.save(f'{O}/rock.png')

# limestone wall with joints (temple / city), windows variant
def wall(path, base, joint, win=False):
    w = 1024; im = Image.new('RGB', (w, w), base); d = ImageDraw.Draw(im)
    bh = 64
    for row in range(w // bh):
        y = row * bh; off = (row % 2) * 80
        d.line([(0, y), (w, y)], fill=joint, width=4)
        for x in range(-off, w, 160): d.line([(x, y), (x, y + bh)], fill=joint, width=4)
        for x in range(-off, w, 160):
            if R.random() < 0.3: d.rectangle([x + 8, y + 8, x + 150, y + bh - 8], fill=tuple(max(0, c - R.randint(6, 18)) for c in base))
    if win:
        for row in range(3):
            for col in range(4):
                x, y = 90 + col * 240, 130 + row * 300
                d.rectangle([x, y, x + 80, y + 120], fill=(70, 44, 54)); d.pieslice([x, y - 40, x + 80, y + 40], 180, 360, fill=(70, 44, 54))
    im.save(path)
wall(f'{O}/limestone.png', (240, 222, 178), (196, 160, 130))
wall(f'{O}/house.png', (232, 206, 160), (190, 150, 120), win=True)
wall(f'{O}/house_lit.png', (232, 206, 160), (190, 150, 120), win=True)
im = Image.open(f'{O}/house_lit.png'); d = ImageDraw.Draw(im)
for row in range(3):
    for col in range(4):
        if R.random() < 0.6:
            x, y = 90 + col * 240, 130 + row * 300; d.rectangle([x + 6, y + 6, x + 74, y + 114], fill=(255, 196, 96))
im.save(f'{O}/house_lit.png')

# kingdoms panorama (seen from the mountain): layered silhouettes, gold domes, towers, glowing windows, rivers
W, H = 4096, 1024; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
layers = [(0.30, '#B88AC8', '#F8D8A0'), (0.42, '#9A6AB0', '#FFD27A'), (0.56, '#7A4A98', '#FFC24A'), (0.72, '#5A2E7A', '#FFB020')]
for li, (base_y, col, gold) in enumerate(layers):
    y0 = H * base_y; x = -50
    while x < W:
        kind = R.random(); bw = R.uniform(60, 220) * (1 + li * 0.4)
        if kind < 0.35:      # block of houses
            for k in range(R.randint(3, 8)):
                hw = R.uniform(20, 60) * (1 + li * 0.3); hh = R.uniform(20, 70) * (1 + li * 0.4)
                d.rectangle([x, y0 - hh, x + hw, H], fill=rgba(col))
                for wy in range(int(y0 - hh + 8), int(y0), 18):
                    if R.random() < 0.5: d.rectangle([x + hw * 0.3, wy, x + hw * 0.3 + 5 + li, wy + 6 + li], fill=rgba(gold))
                x += hw
        elif kind < 0.55:    # golden dome palace
            pw = bw; ph = R.uniform(80, 160) * (1 + li * 0.5)
            d.rectangle([x, y0 - ph * 0.6, x + pw, H], fill=rgba(col))
            d.pieslice([x + pw * 0.15, y0 - ph * 1.05, x + pw * 0.85, y0 - ph * 0.25], 180, 360, fill=rgba(gold))
            d.line([(x + pw / 2, y0 - ph * 0.85), (x + pw / 2, y0 - ph * 1.15)], fill=rgba(gold), width=4 + li)
            for k in range(5): d.rectangle([x + pw * (0.1 + k * 0.18), y0 - ph * 0.45, x + pw * (0.1 + k * 0.18) + 6 + li * 2, y0 - ph * 0.3], fill=rgba(gold))
            x += pw
        elif kind < 0.75:    # tower / castle
            tw = R.uniform(30, 70) * (1 + li * 0.4); th = R.uniform(140, 300) * (1 + li * 0.4)
            d.rectangle([x, y0 - th, x + tw, H], fill=rgba(col))
            d.polygon([(x - 8, y0 - th), (x + tw + 8, y0 - th), (x + tw / 2, y0 - th - tw * 1.3)], fill=rgba(gold if R.random() < 0.6 else col))
            for k in range(4): d.rectangle([x + tw * 0.4, y0 - th + 30 + k * 40, x + tw * 0.6, y0 - th + 44 + k * 40], fill=rgba(gold))
            x += tw
        elif kind < 0.85:    # pyramid / ziggurat
            pw = bw * 1.2; ph = pw * 0.55
            d.polygon([(x, y0), (x + pw, y0), (x + pw / 2, y0 - ph)], fill=rgba(col))
            d.polygon([(x + pw / 2, y0 - ph), (x + pw * 0.56, y0 - ph * 0.88), (x + pw * 0.44, y0 - ph * 0.88)], fill=rgba(gold))
            x += pw
        else:
            x += bw * 0.5    # gap
    d.rectangle([0, y0, W, H], fill=rgba(col))
    # river glint
    if li == 1:
        pts = [(t, y0 + 20 + 14 * math.sin(t / 300.0)) for t in range(0, W, 20)]; d.line(pts, fill=rgba('#FFE6A8'), width=6)
# atmospheric haze toward the top layers
hz = Image.new('RGBA', (W, H), (0, 0, 0, 0)); hd = ImageDraw.Draw(hz)
for y in range(H):
    a = int(120 * max(0, 1 - y / (H * 0.6))); hd.line([(0, y), (W, y)], fill=(255, 220, 200, a))
im = Image.alpha_composite(im, Image.composite(hz, Image.new('RGBA', (W, H), (0, 0, 0, 0)), im.split()[3]))
im.save(f'{O}/kingdoms.png')

# feather wing (one side), alpha: rows of overlapping feathers, white with lilac shade + ink edges
W, H = 1024, 1024; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
rows = [(0.18, 18, 0.16), (0.36, 14, 0.24), (0.58, 11, 0.42)]
for ry, n, L in reversed(rows):
    for k in range(n):
        a = math.radians(-70 + k * (140 / max(1, n - 1)) * 0.6 - 10)
        bx, by = W * 0.12 + k * W * 0.055, H * ry
        ln = L * H * (1.0 + 0.4 * k / n)
        tip = (bx + math.cos(a) * ln * 0.25, by + ln)
        pts = [(bx - 22, by), (bx + 22, by), (tip[0] + 18, tip[1] - 30), tip, (tip[0] - 18, tip[1] - 30)]
        d.polygon(pts, fill=(250, 248, 255, 255), outline=(60, 40, 70, 255))
        d.line([(bx, by), (tip[0], tip[1] - 10)], fill=(200, 190, 230, 255), width=3)
im.save(f'{O}/wing.png')

# night sky with stars (time-lapse), and starry dusk gradient
W, H = 2048, 1024; im = Image.new('RGB', (W, H), (16, 14, 52)); d = ImageDraw.Draw(im)
for y in range(H): d.line([(0, y), (W, y)], fill=(int(16 + 40 * y / H), int(14 + 10 * y / H), int(52 + 50 * y / H)))
for k in range(1500):
    x, y = R.uniform(0, W), R.uniform(0, H * 0.9); r = R.choice([1, 1, 1, 2, 2, 3])
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, R.randint(200, 255)))
im.save(f'{O}/stars.png')

# soft radial glow sprite (sun, halo, light orbs)
W = 512; im = Image.new('RGBA', (W, W), (0, 0, 0, 0)); px = im.load()
for y in range(W):
    for x in range(W):
        r = math.hypot(x - W / 2, y - W / 2) / (W / 2); a = max(0.0, 1 - r) ** 2.2
        px[x, y] = (255, 255, 255, int(255 * a))
im.save(f'{O}/glow.png')
# light ray card (vertical gradient shafts) for the angels
W, H = 512, 1024; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for k in range(7):
    x = R.uniform(0.1, 0.9) * W; bw = R.uniform(20, 70)
    for y in range(H):
        a = int(110 * (1 - y / H) ** 1.3); d.line([(x - bw / 2 + y * 0.05, y), (x + bw / 2 + y * 0.08, y)], fill=(255, 244, 210, a))
im.filter(ImageFilter.GaussianBlur(6)).save(f'{O}/rays.png')
# bread loaf top texture (golden crust, score marks)
W = 512; im = Image.new('RGB', (W, W), (214, 150, 70)); d = ImageDraw.Draw(im)
for k in range(3): d.line([(120 + k * 110, 80), (160 + k * 110, 430)], fill=(250, 214, 150), width=26)
for k in range(800): d.point((R.uniform(0, W), R.uniform(0, W)), fill=(180, 110, 50))
im.save(f'{O}/bread.png')
print('tex ok', len(os.listdir(O)))
