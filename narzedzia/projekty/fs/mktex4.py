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
# ---- LEFT AT THE FURNITURE STORE textures
OR = '#F07A1A'
def _vest(d):
    d.rectangle([0, 0, 190, 512], fill=OR); d.rectangle([322, 0, 512, 512], fill=OR)
    for x in (20, 340): d.rectangle([x, 300, x + 150, 320], fill='#F4F4F0')
    d.rounded_rectangle([40, 90, 170, 160], 10, fill='#FFFFFF'); ct(d, 105, 125, 'STAFF', F(30), OR)
shirt('staff', _vest)
sign('s_store.png', 'HOME MEGA STORE', OR, '#FFFFFF', 1600, 300, border='#FFFFFF')
for n, sub in (('6', 'KITCHENS'), ('9', 'BATHROOMS'), ('2', 'BEDROOMS'), ('3', 'KIDS'), ('4', 'LIVING'), ('14', 'BOXES'), ('15', 'SHELVES'), ('16', 'LAMPS'), ('11', 'SOFAS')):
    im = Image.new('RGB', (512, 640), '#F4F4F0'); d = ImageDraw.Draw(im); d.rectangle([0, 0, 512, 420], fill=OR)
    ct(d, 256, 210, n, F(300), '#FFFFFF'); ct(d, 256, 530, sub, fit(d, sub, 460, 90), '#2B2F3A'); save(im, 'a_%s.png' % n)
im = Image.new('RGB', (1200, 400), '#2E9A44'); d = ImageDraw.Draw(im); d.rectangle([10, 10, 1189, 389], outline='#FFFFFF', width=12)
ct(d, 600, 140, 'CAFE', F(170), '#FFFFFF'); ct(d, 600, 310, 'MEATBALLS  $1', F(80, 'ExtraBold'), '#FFE04A'); save(im, 's_cafe.png')
im = Image.new('RGBA', (600, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.polygon([(0, 180), (90, 0), (600, 0), (600, 360), (90, 360)], fill='#FFFFFF'); d.polygon([(14, 180), (98, 14), (586, 14), (586, 346), (98, 346)], outline=OR, width=10)
d.ellipse([60, 160, 100, 200], fill=(0, 0, 0, 0)); ct(d, 350, 180, '$19.99', F(130), '#D9262E'); save(im, 'p_tag.png')
im = Image.new('RGB', (1024, 768), '#C89A5E'); d = ImageDraw.Draw(im); rr = random.Random(3)
for k in range(40): y = rr.uniform(0, 768); d.line([(0, y), (1024, y + rr.uniform(-6, 6))], fill='#BC8E52', width=3)
d.rounded_rectangle([90, 80, 934, 600], 30, outline='#1E1E24', width=22); ct(d, 512, 340, 'TV', F(240), '#1E1E24')
for k in range(3): d.ellipse([200 + k * 260, 650, 260 + k * 260, 710], outline='#1E1E24', width=12)
save(im, 'p_tv.png')
im = Image.new('RGB', (800, 1000), '#C8963A'); d = ImageDraw.Draw(im); d.rectangle([40, 40, 760, 960], fill='#FAF6EC')
ct(d, 400, 120, 'EMPLOYEE', F(90), OR); ct(d, 400, 215, 'OF THE MONTH', F(66, 'ExtraBold'), '#2B2F3A')
d.rectangle([150, 280, 650, 820], fill='#8DBBE8'); d.rectangle([250, 640, 550, 820], fill='#D92B2F'); d.rectangle([250, 640, 300, 820], fill=OR); d.rectangle([500, 640, 550, 820], fill=OR)
d.rounded_rectangle([270, 360, 530, 620], 40, fill='#F3D8B0'); d.rectangle([255, 330, 545, 410], fill='#6B4226')
fc = Image.open(os.path.join(R, 'faces', 'grin.png')).convert('RGBA').resize((240, 240)); im.paste(fc, (280, 380), fc)
ct(d, 400, 890, 'MAX', F(90), '#2B2F3A'); save(im, 'p_eotm.png')
for n, (t, bg, fg) in {'sale': ('SALE', '#D9262E', '#FFFFFF'), 'new': ('NEW!', '#2E9A44', '#FFFFFF'), 'half': ('-50%', '#FFE04A', '#D9262E'), 'cozy': ('COZY', '#2D63C8', '#FFFFFF')}.items():
    sign('s_%s.png' % n, t, bg, fg, 768, 384, border=fg)
im = Image.new('RGB', (900, 400), '#C89A5E'); d = ImageDraw.Draw(im); ct(d, 450, 200, "MAX'S HOUSE", F(110), '#D9262E'); d.line([(80, 330), (820, 320)], fill='#2D63C8', width=14); save(im, 'p_maxhouse.png')
im = Image.new('RGB', (1600, 700), '#8DBBE8'); d = ImageDraw.Draw(im)
for y in range(700): d.line([(0, y), (1600, y)], fill=(150 + y // 10, 200 + y // 25, 240))
d.rectangle([0, 430, 1600, 700], fill='#5A606E')
for x in range(0, 1600, 160): d.rectangle([x + 40, 520, x + 50, 700], fill='#F2F2F2')
rr = random.Random(5)
for k in range(9): x = 60 + k * 175; c = rr.choice(['#D9262E', '#2D63C8', '#F2F2F2', '#F2C12E', '#2E9A44']); d.rounded_rectangle([x, 470, x + 130, 540], 18, fill=c); d.rectangle([x + 25, 440, x + 105, 480], fill='#2A3A4C')
save(im, 's_parking.png')
print('tex4 ok')
