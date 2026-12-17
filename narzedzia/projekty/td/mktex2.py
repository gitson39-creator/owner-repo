# extra textures for MY TWIN IS A DOG (on top of the ss set copied into tex/). python3 mktex2.py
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
def _rex(d):
    d.ellipse([186, 150, 326, 290], fill='#FFFFFF'); ct(d, 256, 220, 'M', F(110), '#D92B2F')
    rr = random.Random(3)
    for k in range(9):
        x, y = rr.uniform(40, 470), rr.uniform(60, 470); r = rr.uniform(18, 40); d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=(110, 72, 40, 200))
    paw(d, 120, 380, 26, (90, 58, 30, 220)); paw(d, 400, 120, 22, (90, 58, 30, 220))
shirt('rex', _rex)
shirt('nurse', lambda d: (d.rectangle([226, 170, 286, 330], fill='#E2382E'), d.rectangle([176, 220, 336, 280], fill='#E2382E')))
shirt('dad', lambda d: (d.rectangle([0, 150, 512, 200], fill='#FFFFFF'), d.rectangle([0, 260, 512, 310], fill='#FFFFFF')))
shirt('teacher', lambda d: (d.polygon([(200, 0), (256, 80), (312, 0)], fill='#FFFFFF'), ct(d, 380, 260, 'A+', F(80), '#F2C12E')))
shirt('mail', lambda d: (d.rectangle([300, 180, 440, 280], fill='#FFFFFF'), d.line([(300, 180), (370, 235), (440, 180)], fill='#2D63C8', width=10)))
def sign(name, text, bg, fg, w=1024, h=256, border=None, sub=None):
    im = Image.new('RGB', (w, h), bg); d = ImageDraw.Draw(im)
    if border: d.rectangle([8, 8, w - 9, h - 9], outline=border, width=14)
    if sub: ct(d, w / 2, h * 0.4, text, fit(d, text, w * 0.86, int(h * 0.48)), fg); ct(d, w / 2, h * 0.8, sub, fit(d, sub, w * 0.8, int(h * 0.2), 'Bold'), fg)
    else: ct(d, w / 2, h / 2, text, fit(d, text, w * 0.86, int(h * 0.62)), fg)
    save(im, name)
sign('s_hosp.png', 'HOSPITAL', '#FFFFFF', '#E2382E', border='#E2382E')
sign('s_nursery.png', 'NURSERY', '#BFE4F6', '#2D63C8', border='#2D63C8')
sign('p_tag_buddy.png', 'BUDDY', '#F7C6D8', '#B0123E', 512, 200)
sign('p_tag_baby.png', 'BABY', '#BFE4F6', '#2D63C8', 512, 200)
sign('p_me.png', 'ME', '#E8D2A6', '#5A3420', 512, 256)
sign('p_dogs.png', 'THE DOGS', '#E8D2A6', '#5A3420', 1024, 256)
# election poster + board
im = Image.new('RGB', (768, 1024), '#2D63C8'); d = ImageDraw.Draw(im); ct(d, 384, 170, 'VOTE', F(190), '#FFFFFF'); ct(d, 384, 380, 'BUDDY', F(170), '#F2C12E')
paw(d, 384, 720, 120, '#FFFFFF'); d.rectangle([20, 20, 747, 1003], outline='#FFFFFF', width=16); save(im, 'p_vote.png')
im = Image.new('RGB', (1320, 540), '#2E4A3A'); d = ImageDraw.Draw(im); ct(d, 660, 190, 'CLASS ELECTION', F(110, 'ExtraBold'), '#F2F2F2'); ct(d, 660, 380, 'TODAY!', F(120, 'ExtraBold'), '#F2C12E'); save(im, 's_elect.png')
im = Image.new('RGB', (1320, 540), '#2E4A3A'); d = ImageDraw.Draw(im); ct(d, 660, 190, 'TEST TODAY', F(120, 'ExtraBold'), '#F2F2F2'); ct(d, 660, 380, '7 x 8 = ?', F(120, 'ExtraBold'), '#F2C12E'); save(im, 's_test.png')
im = Image.new('RGB', (1320, 540), '#2E4A3A'); d = ImageDraw.Draw(im); ct(d, 660, 200, 'PRESIDENT', F(120, 'ExtraBold'), '#F2C12E'); paw(d, 660, 420, 70, '#F2F2F2'); save(im, 's_pres.png')
# paper props: A+ test, envelope with hospital cross, president sash, bacon
im = Image.new('RGB', (600, 800), '#FAFAF4'); d = ImageDraw.Draw(im)
for y in range(140, 780, 48): d.line([(40, y), (560, y)], fill='#B8D0E8', width=3)
ct(d, 300, 330, 'A+', F(300), '#E2382E'); paw(d, 300, 640, 60, '#8A5A30'); save(im, 'p_aplus.png')
im = Image.new('RGB', (800, 520), '#F4F0E4'); d = ImageDraw.Draw(im); d.polygon([(0, 0), (400, 260), (800, 0)], fill='#E4DCC8'); d.line([(0, 0), (400, 260), (800, 0)], fill='#B8AE98', width=6)
d.rectangle([360, 300, 440, 480], fill='#E2382E'); d.rectangle([310, 350, 490, 430], fill='#E2382E'); save(im, 'p_letter.png')
im = Image.new('RGB', (400, 1200), '#C0181E'); d = ImageDraw.Draw(im); d.rectangle([0, 0, 40, 1200], fill='#F2C12E'); d.rectangle([360, 0, 400, 1200], fill='#F2C12E')
for k, ch in enumerate('PRESIDENT'): ct(d, 200, 120 + k * 120, ch, F(100), '#FFFFFF')
save(im, 'p_sash.png')
im = Image.new('RGB', (512, 512), '#C8453A'); d = ImageDraw.Draw(im)
for k, c in enumerate(['#8E2A22', '#F2C6B0', '#C8453A', '#F2C6B0', '#9E3328', '#E8A890', '#C8453A', '#F2C6B0']): d.rectangle([0, k * 64, 512, k * 64 + 64], fill=c)
for x in range(0, 512, 8):
    for k in range(8): d.line([(x, k * 64 + 20 + 10 * ((x // 64) % 2)), (x + 8, k * 64 + 26 + 10 * (((x + 8) // 64) % 2))], fill='#7A2018', width=3)
save(im, 'p_bacon.png')
print('tex ok')
