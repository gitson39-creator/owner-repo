# extra textures for EVERYONE CAN SEE MY THOUGHTS (game UI panels, clock, hole, signs). python3 mktex_np.py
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
dlg('ui_d_excuse.png', 'MOM', '"Excuse me?"', '#E0A020')
dlg('ui_d_hw.png', 'TEACHER', '"Did everyone do their homework?"', '#8A5AB8')
dlg('ui_d_yes.png', 'ME', '"Yes!"', '#D92B2F')
# ---- thought bubbles: cloud with outline + text / drawings
def cloud(w, h):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m)
    cx, cy, rx, ry = w / 2, h / 2, w / 2 - 70, h / 2 - 60
    d.ellipse([cx - rx * 0.86, cy - ry * 0.8, cx + rx * 0.86, cy + ry * 0.8], fill=255)
    n = 14
    for k in range(n):
        a = 2 * math.pi * k / n; r = min(rx, ry) * (0.34 if k % 2 else 0.4)
        x = cx + rx * 0.8 * math.cos(a); y = cy + ry * 0.74 * math.sin(a); d.ellipse([x - r * 1.25, y - r, x + r * 1.25, y + r], fill=255)
    big = m.filter(ImageFilter.MaxFilter(25))
    im.paste((30, 30, 36, 255), (0, 0), big); im.paste((255, 255, 255, 255), (0, 0), m); return im, ImageDraw.Draw(im)
def bub(nm, lines, w=1200, h=760, col='#1E1E24', size=110):
    im, d = cloud(w, h); n = len(lines); y0 = h / 2 - (n - 1) * size * 0.6
    for i, ln in enumerate(lines): ct(d, w / 2, y0 + i * size * 1.2, ln, F(size), col, w - 300)
    save(im, nm); return im, d
bub('b_school.png', ['UGH,', 'SCHOOL.'], size=140)
bub('b_oops.png', ['OOPS.'], size=170)
bub('b_hw.png', ['NO. I PLAYED', 'VIDEO GAMES', 'UNTIL 3 A.M.'], size=96)
bub('b_unfair.png', ['THIS IS', 'SO UNFAIR.'], size=120)
bub('b_same.png', ['SAME.'], size=170)
bub('b_nothing.png', ['. . .'], size=170, col='#9A9AA4')
bub('b_finally.png', ['FINALLY.'], size=150, col='#E0508A')
bub('b_monday.png', ['I HATE', 'MONDAYS.'], size=130)
bub('b_meat.png', ['THE MEATLOAF IS', '3 WEEKS OLD.'], size=92)
bub('b_cookies.png', ['I ATE YOUR', 'COOKIES.'], size=120)
bub('b_tv.png', ["I'M THE ONE WHO", 'BROKE THE TV.'], size=92)
bub('b_sorry.png', ['SORRY,', 'BRO.'], size=150)
bub('b_card.png', ['HE NEVER', 'LISTENS.'], size=120)
im, d = cloud(1200, 760)   # pizza
P = [(600, 560), (380, 200), (820, 200)]; d.polygon(P, fill='#F2C14A', outline='#B8862A', width=10); d.chord([360, 150, 840, 260], 180, 360, fill='#C8803A')
for (x, y) in ((520, 260), (680, 270), (600, 380), (560, 470), (660, 330)): d.ellipse([x - 34, y - 34, x + 34, y + 34], fill='#D9262E')
for (x, y) in ((470, 240), (740, 240), (610, 300)): d.ellipse([x - 22, y - 50, x + 22, y + 60], fill='#FFE88A')
save(im, 'b_pizza.png')
def heart(d, cx, cy, s, fill, outline=None):
    pts = []
    for k in range(60):
        a = 2 * math.pi * k / 60; x = 16 * math.sin(a) ** 3; y = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a); pts.append((cx + x * s, cy - y * s))
    d.polygon(pts, fill=fill, outline=outline)
im, d = cloud(1200, 860); heart(d, 600, 410, 21, '#FF3A6A'); ct(d, 600, 400, 'LILY', F(130), '#FFFFFF', 560); save(im, 'b_heart.png')
def dogface(d, cx, cy, s):
    d.ellipse([cx - 150 * s, cy - 130 * s, cx + 150 * s, cy + 140 * s], fill='#E8A84A', outline='#8A5A2A', width=int(8 * s))
    for sx in (-1, 1): d.ellipse([cx + sx * 150 * s - 60 * s, cy - 120 * s, cx + sx * 150 * s + 60 * s, cy + 60 * s], fill='#A8682A')
    d.ellipse([cx - 80 * s, cy + 10 * s, cx + 80 * s, cy + 130 * s], fill='#F6E2C0')
    for sx in (-1, 1): d.ellipse([cx + sx * 60 * s - 22 * s, cy - 50 * s, cx + sx * 60 * s + 22 * s, cy - 6 * s], fill='#1E1E24')
    d.ellipse([cx - 32 * s, cy + 30 * s, cx + 32 * s, cy + 70 * s], fill='#1E1E24'); d.ellipse([cx - 22 * s, cy + 92 * s, cx + 22 * s, cy + 150 * s], fill='#FF6F8A')
im, d = cloud(1300, 900); ct(d, 650, 250, 'FAVORITE CHILD:', F(96), '#1E1E24', 900)
d.rectangle([470, 330, 830, 690], fill='#D9A441', outline='#7A5A2A', width=12); d.rectangle([500, 360, 800, 660], fill='#BFE6FF'); dogface(d, 650, 500, 0.85)
heart(d, 870, 360, 4, '#FF3A6A'); heart(d, 430, 640, 3.4, '#FF3A6A'); save(im, 'b_fav.png')
def badge(nm, txt, sub, col, w=1000, h=360):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([10, 10, w - 10, h - 10], 60, fill=col, outline='#FFFFFF', width=16)
    if sub: ct(d, w / 2, h * 0.38, txt, F(120), '#FFFFFF', w - 80); ct(d, w / 2, h * 0.75, sub, F(62), '#FFFFFF', w - 80)
    else: ct(d, w / 2, h / 2, txt, F(130), '#FFFFFF', w - 80)
    save(im, nm)
badge('ui_detention.png', 'DETENTION', None, '#E2382E', 1100, 300)
badge('ui_silent.png', 'SILENCE', None, '#3A3A44', 1000, 300)
badge('ui_report.png', 'REPORT CARD', 'TEACHER COMMENT:', '#2D63C8', 1100, 360)
for nm, txt, col in (('ui_opt1.png', "SEE EVERYONE'S THOUGHTS", BLUE), ('ui_opt2.png', 'EVERYONE SEES YOURS', RED)):
    im, d = panel(1200, 300, 60, '#FFFFFF', tuple(int(col[i:i + 2], 16) for i in (1, 3, 5)) + (255,)); ct(d, 600, 150, txt, F(84), '#FFFFFF', 1100); save(im, nm)
im = Image.new('RGBA', (400, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse([60, 10, 340, 250], fill='#1E1E24', outline='#FFFFFF', width=12); ct(d, 200, 130, 'OR', F(110), '#FFFFFF'); save(im, 'ui_or.png')
# broken TV screen (opaque) + menu board
im = Image.new('RGB', (800, 450), '#101014'); d = ImageDraw.Draw(im)
for k, (a, L) in enumerate(((0.3, 500), (1.4, 420), (2.5, 460), (3.6, 380), (4.6, 500), (5.6, 360))):
    x, y = 420, 200
    for s_ in range(5): nx, ny = x + L / 5 * math.cos(a + 0.4 * math.sin(s_ * 3 + k)), y + L / 5 * math.sin(a + 0.4 * math.sin(s_ * 3 + k)); d.line([(x, y), (nx, ny)], fill='#C8D0E0', width=6); x, y = nx, ny
im.save(os.path.join(R, 'tex', 'tv_broken.png'))
im = Image.new('RGB', (1000, 600), '#2E2E34'); d = ImageDraw.Draw(im); ct(d, 500, 110, "TODAY'S LUNCH", F(90), GOLD, 900); ct(d, 500, 300, 'MEATLOAF', F(130), '#FFFFFF', 900); ct(d, 500, 470, '(FRESH!)', F(80), '#FFFFFF', 900)
im.save(os.path.join(R, 'tex', 's_menu.png'))
print('th tex ok')
