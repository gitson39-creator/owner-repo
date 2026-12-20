# extra textures for I WOKE UP AS MY DAD (on top of the gr set copied into tex/). python3 mktex_wd.py
import os, random, math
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
def shirt(name, draw):
    im = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im); draw(d); save(im, 'shirt_%s.png' % name)
def sign(name, text, bg, fg, w=1024, h=256, border=None, sub=None):
    im = Image.new('RGB', (w, h), bg); d = ImageDraw.Draw(im)
    if border: d.rectangle([8, 8, w - 9, h - 9], outline=border, width=14)
    if sub: ct(d, w / 2, h * 0.4, text, fit(d, text, w * 0.86, int(h * 0.48)), fg); ct(d, w / 2, h * 0.8, sub, fit(d, sub, w * 0.8, int(h * 0.2), 'Bold'), fg)
    else: ct(d, w / 2, h / 2, text, fit(d, text, w * 0.86, int(h * 0.62)), fg)
    save(im, name)
def heart(d, cx, cy, r, fill):
    d.ellipse([cx - r, cy - r * 0.8, cx, cy + r * 0.2], fill=fill); d.ellipse([cx, cy - r * 0.8, cx + r, cy + r * 0.2], fill=fill); d.polygon([(cx - r * 0.95, cy - 0.1 * r), (cx + r * 0.95, cy - 0.1 * r), (cx, cy + r)], fill=fill)
def tie(d, col='#D9262E'):
    d.polygon([(190, 0), (256, 80), (322, 0)], fill='#FFFFFF')
    d.polygon([(238, 70), (274, 70), (296, 330), (256, 390), (216, 330)], fill=col); d.polygon([(232, 40), (280, 40), (270, 80), (242, 80)], fill=col)
# shirts
shirt('dadtie', lambda d: tie(d))
shirt('office', lambda d: tie(d, '#2D63C8'))
shirt('office2', lambda d: tie(d, '#2E9A44'))
shirt('lunch', lambda d: (d.rectangle([110, 120, 402, 512], fill='#FFFFFF'), d.rectangle([110, 120, 402, 150], fill='#E8E8E8')))
shirt('bully', lambda d: d.polygon([(290, 60), (170, 280), (250, 280), (210, 460), (350, 210), (270, 210), (320, 60)], fill='#F2C12E'))
shirt('sis', lambda d: (heart(d, 256, 210, 95, '#FFFFFF'), heart(d, 256, 210, 55, '#FF6FAE')))
# boards
im = Image.new('RGB', (1024, 420), '#2F5140'); d = ImageDraw.Draw(im)
ct(d, 420, 210, '2 + 2 = 22', F(150), '#F4F4F0')
d.line([(780, 90), (960, 330)], fill='#E8323A', width=34); d.line([(960, 90), (780, 330)], fill='#E8323A', width=34)
save(im, 's_wrong.png')
sign('s_detention.png', 'DETENTION', '#2F5140', '#F4F4F0', 1024, 420, sub='NO SNORING')
# monitors
im = Image.new('RGB', (800, 480), '#F4F6FA'); d = ImageDraw.Draw(im)
d.rectangle([0, 0, 800, 60], fill='#2D63C8'); ct(d, 400, 30, 'Q3 REPORT', F(36), '#FFFFFF')
rr = random.Random(2); pts = [(60 + k * 70, 400 - rr.uniform(40, 300)) for k in range(11)]
for k in range(10): d.rectangle([70 + k * 70, 420 - (k * 23 + 60) % 300, 110 + k * 70, 420], fill=['#4FB862', '#F2C12E', '#E8323A'][k % 3])
d.line(pts, fill='#1E1E24', width=8)
save(im, 'scr_chart.png')
im = Image.new('RGB', (800, 480), '#F4F6FA'); d = ImageDraw.Draw(im)
d.rectangle([0, 0, 800, 60], fill='#2E9A44'); ct(d, 400, 30, 'MY SALARY', F(36), '#FFFFFF')
ct(d, 400, 210, '$1,000,000', F(120), '#2E9A44'); ct(d, 400, 340, 'APPROVED BY: THE BOSS', F(40, 'ExtraBold'), '#1E1E24')
d.polygon([(700, 420), (760, 420), (730, 370)], fill='#2E9A44')
save(im, 'scr_raise.png')
# video game on the TV: blocky obby
im = Image.new('RGB', (1280, 720), '#7EC8F8'); d = ImageDraw.Draw(im)
for k, (x, y, w, c) in enumerate([(60, 560, 220, '#E8323A'), (360, 480, 160, '#F2C12E'), (600, 400, 160, '#4FB862'), (850, 320, 160, '#2D63C8'), (1080, 240, 160, '#9A5AB8')]):
    d.rectangle([x, y, x + w, y + 40], fill=c); d.rectangle([x, y + 40, x + w, y + 60], fill='#1E1E24')
d.rectangle([640, 300, 690, 390], fill='#D9262E'); d.rectangle([645, 250, 685, 300], fill='#F3E3C6')
d.rectangle([0, 0, 1280, 70], fill=(0, 0, 0)); ct(d, 300, 35, 'LEVEL 99', F(44), '#FFFFFF'); ct(d, 1000, 35, 'WINS: 0', F(44), '#F2C12E')
save(im, 'tv_game.png')
# props
im = Image.new('RGB', (640, 400), '#1E2A5A'); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, 639, 399], 40, fill='#1E2A5A'); d.rectangle([60, 120, 170, 200], fill='#E8B830')
ct(d, 320, 290, '1234  5678  9012', F(46, 'ExtraBold'), '#FFFFFF'); ct(d, 470, 60, 'GOLD', F(54), '#E8B830')
save(im, 'p_card.png')
im = Image.new('RGB', (600, 800), '#FAFAF4'); d = ImageDraw.Draw(im)
ct(d, 300, 110, 'BILL', F(130), '#D9262E'); d.line([(60, 200), (540, 200)], fill='#1E1E24', width=6)
for k in range(5): d.rectangle([70, 250 + k * 70, 380 - (k % 2) * 80, 272 + k * 70], fill='#B8B8C0'); d.rectangle([430, 250 + k * 70, 530, 272 + k * 70], fill='#B8B8C0')
ct(d, 300, 680, 'PAY NOW!', F(90), '#D9262E')
save(im, 'p_bill.png')
im = Image.new('RGB', (600, 840), '#F08A24'); d = ImageDraw.Draw(im)
d.rectangle([0, 0, 600, 200], fill='#D9262E'); ct(d, 300, 100, 'CRUNCHY', F(100), '#FFFFFF')
for k in range(9): x = 120 + (k % 3) * 180; y = 330 + (k // 3) * 150; d.ellipse([x - 60, y - 60, x + 60, y + 60], fill='#F2C12E'); d.ellipse([x - 22, y - 22, x + 22, y + 22], fill='#F08A24')
ct(d, 300, 780, "O'S", F(90), '#FFFFFF')
save(im, 'p_cereal.png')
sign('s_office.png', 'BORING INC.', '#1E2A5A', '#FFFFFF', 1024, 256, border='#E8B830')
sign('s_bossdoor.png', 'BOSS', '#E8B830', '#1E1E24', 512, 256)
sign('s_cafe.png', 'CAFETERIA', '#2D63C8', '#FFFFFF', 1024, 256, border='#FFFFFF')
sign('p_mug.png', 'BOSS', '#FFFFFF', '#1E1E24', 512, 256)
print('tex wd ok')
