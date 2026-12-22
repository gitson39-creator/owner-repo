# extra textures for MY GRANDMA JOINED MY CLASS (game UI panels, clock, hole, signs). python3 mktex_np.py
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(os.path.dirname(R), 'fonts')
def F(sz, w='Black'): return ImageFont.truetype(os.path.join(FD, 'Montserrat-%s.ttf' % w), sz)
def ct(d, cx, cy, t, f, fill, maxw=None):
    if maxw:
        while d.textbbox((0, 0), t, font=f)[2] > maxw and f.size > 10: f = ImageFont.truetype(f.path, f.size - 2)
    b = d.textbbox((0, 0), t, font=f); d.text((cx - (b[2] - b[0]) / 2 - b[0], cy - (b[3] - b[1]) / 2 - b[1]), t, font=f, fill=fill)
def lt(d, x, cy, t, f, fill):
    b = d.textbbox((0, 0), t, font=f); d.text((x - b[0], cy - (b[3] - b[1]) / 2 - b[1]), t, font=f, fill=fill)
def save(im, n): im.save(os.path.join(R, 'tex', n))
PANEL = (24, 28, 40, 255); EDGE = '#FFFFFF'; GOLD = '#FFD23A'; GREEN = '#4FE06A'; RED = '#FF4A4A'; BLUE = '#3AA0FF'
def panel(w, h, r=40, edge=EDGE, fill=PANEL):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 6, w - 7, h - 7], r, fill=fill, outline=edge, width=10); return im, d
def key(d, cx, cy, s, ch='E', down=False):
    c = '#B8BCC8' if down else '#F4F4F8'
    if not down: d.rounded_rectangle([cx - s, cy - s + 12, cx + s, cy + s + 12], 22, fill='#7A7E8A')
    d.rounded_rectangle([cx - s, cy - s + (12 if down else 0), cx + s, cy + s + (12 if down else 0)], 22, fill=c, outline='#1E1E24', width=6)
    ct(d, cx, cy + (12 if down else 0), ch, F(int(s * 1.3)), '#1E1E24')
# press E to talk (+ pressed)
# NPC dialogue boxes
def dlg(nm, who, txt, col):
    im, d = panel(1100, 360, 50); d.rounded_rectangle([40, -0, 420, 90], 30, fill=col); ct(d, 230, 45, who, F(60), '#FFFFFF')
    ct(d, 550, 215, txt, F(80, 'ExtraBold'), '#FFFFFF', 980); d.polygon([(950, 300), (1010, 300), (980, 335)], fill='#FFFFFF'); save(im, nm)
dlg('ui_d_new.png', 'TEACHER', '"We have a new student."', '#8A5AB8')
dlg('ui_d_snacks.png', 'GRANDMA', '"Did you bring snacks?"', '#C8508A')
dlg('ui_d_there.png', 'GRANDMA', '"I was there for that one."', '#C8508A')
dlg('ui_d_speech.png', 'GRANDMA', '"Bedtime is cancelled."', '#C8508A')
dlg('ui_d_parents.png', 'TEACHER', '"We need to talk to her parents."', '#8A5AB8')
dlg('ui_d_grades.png', 'GREAT-GRANDMA', '"Why are your grades so bad?"', '#5A5A64')
def tag(nm, name, sub, col):
    im, d = panel(900, 300, 60, col); ct(d, 450, 110, name, F(100), '#FFFFFF', 820); ct(d, 450, 220, sub, F(64, 'ExtraBold'), col, 820); save(im, nm)
tag('ui_tag90.png', 'GRANDMA', 'AGE: 90', GOLD); tag('ui_tag120.png', 'HER MOM', 'AGE: 120', RED)
def badge(nm, txt, sub, col, w=1000, h=360):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([10, 10, w - 10, h - 10], 60, fill=col, outline='#FFFFFF', width=16)
    if sub: ct(d, w / 2, h * 0.38, txt, F(120), '#FFFFFF', w - 80); ct(d, w / 2, h * 0.75, sub, F(62), '#FFFFFF', w - 80)
    else: ct(d, w / 2, h / 2, txt, F(130), '#FFFFFF', w - 80)
    save(im, nm)
badge('ui_correct.png', 'CORRECT!', None, '#2E9A44', 900, 260)
badge('ui_2min.png', '2 MINUTES', 'LATER...', '#3A3A44')
badge('ui_100.png', '100%', 'OF THE VOTES', '#2D63C8')
badge('ui_popular.png', 'MOST POPULAR', 'KID IN SCHOOL', '#E0508A', 1100, 360)
badge('ui_nap.png', 'NAP TIME', 'MANDATORY', '#9A5AB8')
badge('ui_grounded.png', 'GROUNDED', 'NO TV. NO BINGO.', '#E2382E', 1100, 360)
badge('ui_80.png', 'FIRST TIME', 'IN 80 YEARS', '#3A3A44', 1000, 360)
badge('ui_chant.png', 'GRANDMA!', None, '#F2A01A', 1000, 300)
badge('ui_unlimited.png', 'UNLIMITED', 'CANDY', '#E0508A')
badge('ui_autograph.png', 'AUTOGRAPH?', None, '#2D63C8', 1000, 300)
# CTA
for nm, txt, col in (('ui_opt1.png', 'GRANDMA IN YOUR CLASS', BLUE), ('ui_opt2.png', 'HER MOM IN YOUR CLASS', RED)):
    im, d = panel(1200, 300, 60, '#FFFFFF', tuple(int(col[i:i + 2], 16) for i in (1, 3, 5)) + (255,)); ct(d, 600, 150, txt, F(84), '#FFFFFF', 1100); save(im, nm)
im = Image.new('RGBA', (400, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse([60, 10, 340, 250], fill='#1E1E24', outline='#FFFFFF', width=12); ct(d, 200, 130, 'OR', F(110), '#FFFFFF'); save(im, 'ui_or.png')
# boards + posters (opaque)
def board(nm, l1, l2):
    im = Image.new('RGB', (1320, 540), '#2E4A3A'); d = ImageDraw.Draw(im); ct(d, 660, 200, l1, F(110), '#FFFFFF', 1220); ct(d, 660, 360, l2, F(90), GOLD, 1220); im.save(os.path.join(R, 'tex', nm))
board('s_new.png', 'WELCOME', 'NEW STUDENT!'); board('s_meet.png', 'PARENT-TEACHER', 'MEETING TONIGHT'); board('s_hist.png', 'HISTORY QUIZ', 'WHEN WAS 1945?')
im = Image.new('RGB', (600, 800), '#E0508A'); d = ImageDraw.Draw(im); d.rectangle([20, 20, 580, 780], outline='#FFFFFF', width=16)
ct(d, 300, 170, 'VOTE', F(140), '#FFFFFF'); ct(d, 300, 330, 'GRANDMA', F(100), GOLD, 540)
d.polygon([(300, 700), (160, 560), (150, 480), (210, 430), (300, 480), (390, 430), (450, 480), (440, 560)], fill='#FFFFFF'); im.save(os.path.join(R, 'tex', 'p_votegma.png'))
# grandma cardigan front (alpha): buttons + pearl necklace
im = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.polygon([(200, 0), (256, 140), (312, 0)], fill='#F4EEDC')
for k in range(9): a = math.pi * (0.15 + 0.7 * k / 8); d.ellipse([256 + 120 * math.cos(a) - 14, 40 + 110 * math.sin(a) - 14, 256 + 120 * math.cos(a) + 14, 40 + 110 * math.sin(a) + 14], fill='#FFFFFF', outline='#C8C0B0', width=3)
d.line([(256, 140), (256, 512)], fill='#8A3A6A', width=8)
for y in (210, 300, 390, 470): d.ellipse([272, y - 14, 300, y + 14], fill='#F2D27A', outline='#8A6A2A', width=3)
im.save(os.path.join(R, 'tex', 'shirt_gma.png'))
im = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.polygon([(170, 0), (256, 200), (342, 0)], fill='#5A5A64'); d.line([(256, 200), (256, 512)], fill='#8A8A94', width=10)
for y in (260, 360, 450): d.ellipse([230, y - 12, 254, y + 12], fill='#C8C8D0')
ct(d, 380, 330, '120', F(70), '#E2382E'); im.save(os.path.join(R, 'tex', 'shirt_ggma.png'))
print('gm tex ok')
