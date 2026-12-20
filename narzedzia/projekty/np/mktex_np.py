# extra textures for MY PARENTS ARE NPCs (game UI panels, clock, hole, signs). python3 mktex_np.py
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
for nm, dn in (('ui_presse.png', False), ('ui_presse2.png', True)):
    im, d = panel(1200, 300, 60, GOLD if dn else EDGE); lt(d, 60, 150, 'PRESS', F(96), '#FFFFFF'); key(d, 500, 140, 85, 'E', dn); lt(d, 625, 150, 'TO TALK', F(90), '#FFFFFF'); save(im, nm)
# NPC dialogue boxes
def dlg(nm, who, txt, col):
    im, d = panel(1100, 360, 50); d.rounded_rectangle([40, -0, 420, 90], 30, fill=col); ct(d, 230, 45, who, F(60), '#FFFFFF')
    ct(d, 550, 215, txt, F(80, 'ExtraBold'), '#FFFFFF', 980); d.polygon([(950, 300), (1010, 300), (980, 335)], fill='#FFFFFF'); save(im, nm)
dlg('ui_dlg_morning.png', 'MOM', '"Good morning, sweetie!"', '#E0508A')
dlg('ui_dlg_weather.png', 'DAD', '"Nice weather today."', '#2D63C8')
dlg('ui_dlg_finally.png', 'MOM', '"Finally."', '#E0508A')
# settings menu
def menu_base(title):
    im, d = panel(1000, 1000, 60); d.rounded_rectangle([6, 6, 993, 190], 60, fill='#2D63C8'); d.rectangle([6, 130, 993, 190], fill='#2D63C8')
    ct(d, 500, 98, title, F(100), '#FFFFFF'); return im, d
im, d = menu_base('SETTINGS')
for k, (who, col) in enumerate([('MOM', '#E0508A'), ('DAD', '#2D63C8'), ('MAX', '#6A6E7A')]):
    y = 330 + k * 270; d.rounded_rectangle([80, y - 100, 920, y + 100], 40, fill=col); ct(d, 500, y, who + ('  (locked)' if who == 'MAX' else '  >'), F(86), '#FFFFFF', 780)
save(im, 'ui_menu.png')
def bar(d, y, label, val, frac, col):
    lt(d, 80, y - 70, label, F(70, 'ExtraBold'), '#C8CCD8')
    d.rounded_rectangle([80, y, 920, y + 70], 35, fill='#3A3F50'); d.rounded_rectangle([80, y, 80 + max(70, int(840 * frac)), y + 70], 35, fill=col)
    ct(d, 500, y + 150, val, F(92), col, 860)
def mom(nm, dialog, col):
    im, d = menu_base('MOM')
    bar(d, 330, 'MOOD', 'ALWAYS HAPPY', 1.0, GREEN); bar(d, 740, 'DIALOGUE', dialog, 0.12 if dialog.startswith('3') else 1.0, col); save(im, nm)
mom('ui_mom.png', '3 LINES', GOLD); mom('ui_mom2.png', 'UNLIMITED', BLUE)
def dad(nm, sp):
    im, d = menu_base('DAD'); bar(d, 330, 'BRAIN', 'OFF', 0.02, RED); bar(d, 740, 'SPEED', str(sp), sp / 100.0, GREEN if sp < 50 else RED)
    if sp == 100: ct(d, 500, 945, '!! DANGER !!', F(60), RED)
    save(im, nm)
dad('ui_dad.png', 10); dad('ui_dad2.png', 100)
# name tags
def tag(nm, name, role, col, lvl=None):
    im, d = panel(900, 340, 50, col); ct(d, 450, 110, name, F(120), '#FFFFFF')
    ct(d, 450, 250, role + ('   LVL %d' % lvl if lvl else ''), F(76, 'ExtraBold'), col); save(im, nm)
tag('ui_tag_max.png', 'MAX', 'NPC', '#B8BCC8', 1); tag('ui_tag_p1.png', 'MOM', 'PLAYER 1', GREEN); tag('ui_tag_p2.png', 'DAD', 'PLAYER 2', GREEN)
# quest
im, d = panel(1100, 420, 50, GOLD); d.rounded_rectangle([40, 30, 400, 130], 30, fill=GOLD); ct(d, 220, 80, 'QUEST', F(70), '#1E1E24')
ct(d, 550, 220, 'Clean your room', F(96), '#FFFFFF', 980); d.rounded_rectangle([120, 310, 980, 370], 30, fill='#3A3F50'); d.rounded_rectangle([120, 310, 200, 370], 30, fill=GOLD)
ct(d, 550, 340, '0 / 1', F(44, 'ExtraBold'), '#FFFFFF'); save(im, 'ui_quest.png')
# x47 counter, 3 hours later
im, d = panel(600, 300, 60, GOLD); ct(d, 300, 150, 'x47', F(190), GOLD); save(im, 'ui_x47.png')
im, d = panel(1250, 300, 60, '#FFFFFF', (240, 200, 60, 255)); ct(d, 625, 150, '3 HOURS LATER', F(120), '#1E1E24'); save(im, 'ui_3h.png')
# glowing settings button (gear)
im = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for k in range(8):
    a = k * math.pi / 4; d.rounded_rectangle([256 + 170 * math.cos(a) - 50, 256 + 170 * math.sin(a) - 50, 256 + 170 * math.cos(a) + 50, 256 + 170 * math.sin(a) + 50], 16, fill='#7FF0FF')
d.ellipse([86, 86, 426, 426], fill='#7FF0FF'); d.ellipse([186, 186, 326, 326], fill='#1E2A3A'); save(im, 'ui_gear.png')
# wall clock 8:00 PM
im = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.ellipse([10, 10, 502, 502], fill='#FFFFFF', outline='#1E1E24', width=26)
for k in range(12):
    a = k * math.pi / 6; d.line([(256 + 200 * math.sin(a), 256 - 200 * math.cos(a)), (256 + 225 * math.sin(a), 256 - 225 * math.cos(a))], fill='#1E1E24', width=14)
a = 8 * math.pi / 6; d.line([(256, 256), (256 + 120 * math.sin(a), 256 - 120 * math.cos(a))], fill='#1E1E24', width=26); d.line([(256, 256), (256, 70)], fill='#1E1E24', width=16)
ct(d, 256, 360, 'PM', F(70), '#E8323A'); d.ellipse([236, 236, 276, 276], fill='#E8323A'); save(im, 'p_clock.png')
# hole in the wall (character silhouette, jagged)
im = Image.new('RGBA', (512, 768), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
import random; rr = random.Random(5)
def jag(box):
    x0, y0, x1, y1 = box; pts = []
    for k in range(40):
        a = 2 * math.pi * k / 40; rx, ry = (x1 - x0) / 2, (y1 - y0) / 2; j = rr.uniform(0.92, 1.12)
        pts.append(((x0 + x1) / 2 + rx * j * math.cos(a), (y0 + y1) / 2 + ry * j * math.sin(a)))
    d.polygon(pts, fill=(26, 20, 18, 255))
jag((156, 20, 356, 210)); jag((70, 190, 442, 520)); jag((20, 210, 140, 470)); jag((372, 210, 492, 470)); jag((110, 480, 250, 750)); jag((262, 480, 402, 750))
save(im, 'p_hole.png')
# shirts
im = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([170, 130, 342, 300], 30, fill='#F2C12E'); ct(d, 256, 215, 'NPC?', F(50), '#1E1E24'); save(im, 'shirt_maxnpc.png')
print('np tex ok')
