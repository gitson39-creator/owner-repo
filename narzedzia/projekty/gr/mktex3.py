# extra textures for GROUNDED FOR 100 YEARS (on top of the ss set copied into tex/). python3 mktex3.py
import os, random
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(os.path.dirname(R), 'fonts')
def F(sz, w='Black'): return ImageFont.truetype(os.path.join(FD, 'Montserrat-%s.ttf' % w), sz)
def ct(d, cx, cy, t, f, fill):
    b = d.textbbox((0, 0), t, font=f); d.text((cx - (b[2] - b[0]) / 2 - b[0], cy - (b[3] - b[1]) / 2 - b[1]), t, font=f, fill=fill)
def fit(d, t, w, sz, wt='Black'):
    while sz > 8:
        f = F(sz, wt); b = d.textbbox((0, 0), t, font=f)
        if b[2] - b[0] <= w: return f
        sz -= 2
    return F(sz, wt)
def save(im, n): im.save(os.path.join(R, 'tex', n))
def paw(d, cx, cy, r, fill):
    d.ellipse([cx - r, cy - r * 0.6, cx + r, cy + r * 1.0], fill=fill)
    for dx, dy in ((-1.0, -1.15), (-0.36, -1.6), (0.36, -1.6), (1.0, -1.15)): d.ellipse([cx + dx * r - r * 0.32, cy + dy * r - r * 0.4, cx + dx * r + r * 0.32, cy + dy * r + r * 0.4], fill=fill)
def shirt(name, draw):
    im = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im); draw(d); save(im, 'shirt_%s.png' % name)
def sign(name, text, bg, fg, w=1024, h=256, border=None, sub=None):
    im = Image.new('RGB', (w, h), bg); d = ImageDraw.Draw(im)
    if border: d.rectangle([8, 8, w - 9, h - 9], outline=border, width=14)
    if sub: ct(d, w / 2, h * 0.4, text, fit(d, text, w * 0.86, int(h * 0.48)), fg); ct(d, w / 2, h * 0.8, sub, fit(d, sub, w * 0.8, int(h * 0.2), 'Bold'), fg)
    else: ct(d, w / 2, h / 2, text, fit(d, text, w * 0.86, int(h * 0.62)), fg)
    save(im, name)
import math
def star(d, cx, cy, r, fill):
    pts = []
    for i in range(10): a = math.pi * i / 5 - math.pi / 2; rr = r if i % 2 == 0 else r * 0.45; pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill)
def heart(d, cx, cy, r, fill):
    d.ellipse([cx - r, cy - r * 0.8, cx, cy + r * 0.2], fill=fill); d.ellipse([cx, cy - r * 0.8, cx + r, cy + r * 0.2], fill=fill); d.polygon([(cx - r * 0.95, cy - 0.1 * r), (cx + r * 0.95, cy - 0.1 * r), (cx, cy + r)], fill=fill)
def _pj(d):
    rr = random.Random(5)
    for k in range(14): star(d, rr.uniform(30, 480), rr.uniform(30, 480), rr.uniform(18, 30), '#FFE27A')
    d.ellipse([200, 60, 312, 172], fill='#F4F4F8'); d.ellipse([228, 52, 330, 160], fill=(0, 0, 0, 0))
shirt('pj', _pj)
shirt('priest', lambda d: d.rectangle([226, 0, 286, 60], fill='#FFFFFF'))
shirt('bride', lambda d: ([d.ellipse([60 + 90 * (k % 5), 300 + 80 * (k // 5), 100 + 90 * (k % 5), 340 + 80 * (k // 5)], fill='#F7B8CC') for k in range(10)], heart(d, 256, 160, 60, '#FF6FAE')))
shirt('girl', lambda d: heart(d, 256, 220, 90, '#FFFFFF'))
shirt('pres', lambda d: (d.polygon([(200, 0), (256, 90), (312, 0)], fill='#FFFFFF'), d.polygon([(240, 60), (272, 60), (290, 330), (256, 380), (222, 330)], fill='#D9262E'), star(d, 400, 150, 40, '#F2C12E')))
shirt('press', lambda d: (d.rectangle([60, 180, 452, 320], fill='#FFFFFF'), ct(d, 256, 250, 'PRESS', F(96), '#1E1E24')))
sign('p_lemon.png', 'LEMONADE', '#FFE04A', '#D9262E', 1024, 360, border='#D9262E', sub='ONLY 5 CENTS!')
sign('p_pres.png', 'PRESIDENT', '#1E2A5A', '#F2F2F2', 768, 512, border='#F2C12E', sub='OF THE USA')
sign('p_return.png', 'RETURN TO SENDER', '#FFFFFF', '#D9262E', 1024, 256, border='#D9262E')
sign('s_grounded.png', 'GROUNDED', '#D9262E', '#FFFFFF', 1024, 300, border='#FFFFFF', sub='100 YEARS')
# crayon scribble (alpha) for the wall
im = Image.new('RGBA', (1024, 768), (0, 0, 0, 0)); d = ImageDraw.Draw(im); rr = random.Random(9)
for c in ['#D9262E', '#2D63C8', '#2E9A44', '#F08A24', '#9A5AB8']:
    pts = [(rr.uniform(60, 960), rr.uniform(60, 700)) for _ in range(9)]; d.line(pts, fill=c, width=22, joint='curve')
d.ellipse([380, 180, 640, 440], outline='#F2C12E', width=24)
for k in range(8): a = k * math.pi / 4; d.line([(510 + 150 * math.cos(a), 310 + 150 * math.sin(a)), (510 + 230 * math.cos(a), 310 + 230 * math.sin(a))], fill='#F2C12E', width=20)
save(im, 'p_scribble.png')
# White House backdrop
im = Image.new('RGB', (1600, 900), '#8CC8F0'); d = ImageDraw.Draw(im)
for y in range(900): d.line([(0, y), (1600, y)], fill=(120 + y // 12, 190 + y // 30, 240))
d.rectangle([0, 700, 1600, 900], fill='#5EAE4A')
d.rectangle([200, 300, 1400, 720], fill='#F6F6F2', outline='#C8C8C0', width=6)
d.polygon([(560, 300), (800, 160), (1040, 300)], fill='#F6F6F2', outline='#C8C8C0')
for x in range(600, 1001, 80): d.rectangle([x, 320, x + 34, 700], fill='#FFFFFF', outline='#D0D0C8', width=3)
for x in list(range(240, 560, 90)) + list(range(1080, 1380, 90)):
    for y in (370, 540): d.rectangle([x, y, x + 50, y + 90], fill='#3A4A6A', outline='#FFFFFF', width=6)
d.rectangle([785, 100, 791, 170], fill='#5A606E'); d.rectangle([791, 100, 871, 145], fill='#D9262E')
for k in range(3): d.rectangle([791, 106 + 13 * k, 871, 112 + 13 * k], fill='#FFFFFF')
d.rectangle([791, 100, 822, 125], fill='#2D63C8')
save(im, 's_wh.png')
# letter: FREE MY FRIEND
im = Image.new('RGB', (900, 1200), '#FAFAF4'); d = ImageDraw.Draw(im)
ct(d, 450, 110, 'THE WHITE HOUSE', F(60, 'ExtraBold'), '#1E2A5A'); d.line([(80, 170), (820, 170)], fill='#1E2A5A', width=6)
ct(d, 450, 420, 'FREE', F(200), '#D9262E'); ct(d, 450, 620, 'MY FRIEND!', F(130), '#D9262E')
ct(d, 450, 900, '- THE PRESIDENT', F(54, 'Bold'), '#1E1E24'); star(d, 450, 1050, 70, '#F2C12E')
save(im, 'p_free.png')
print('tex3 ok')
# US-style flag
im = Image.new('RGB', (760, 400), '#FFFFFF'); d = ImageDraw.Draw(im)
for k in range(7): d.rectangle([0, k * 400 / 6.5, 760, k * 400 / 6.5 + 400 / 13], fill='#D9262E')
d.rectangle([0, 0, 320, 215], fill='#2D4AA8')
for r in range(5):
    for c in range(6): d.ellipse([20 + c * 50, 18 + r * 40, 34 + c * 50, 32 + r * 40], fill='#FFFFFF')
save(im, 'p_flag.png')
