# extra textures for I SWALLOWED MY PHONE (game UI panels, clock, hole, signs). python3 mktex_np.py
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
dlg('ui_whose.png', 'TEACHER', '"Whose phone is that?!"', '#8A5AB8')
dlg('ui_mystomach.png', 'MAX', '"It\'s my stomach."', '#D92B2F')
dlg('ui_dlg_mom.png', 'MOM', '"Did you eat your vegetables?"', '#E0508A')
dlg('ui_dlg_belly.png', 'STOMACH', '"No. He ate a phone."', '#2E9A44')
dlg('ui_dlg_dare.png', 'MOM', '"Don\'t you dare."', '#E0508A')
dlg('ui_dlg_missed.png', 'NURSE', '"You have 3 missed calls."', '#2E9AC8')
def wifi(d, cx, cy, s, col):
    for k, r in enumerate((1.0, 0.68, 0.36)):
        d.arc([cx - s * r, cy - s * r, cx + s * r, cy + s * r], 225, 315, fill=col, width=int(s * 0.14))
    d.ellipse([cx - s * 0.1, cy - s * 0.1, cx + s * 0.1, cy + s * 0.1], fill=col)
im, d = panel(600, 600, 120, '#FFFFFF', (58, 160, 255, 255)); wifi(d, 300, 400, 260, '#FFFFFF'); save(im, 'ui_wifi.png')
# RING! burst
im = Image.new('RGBA', (1000, 600), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
pts = [(500 + (470 if k % 2 == 0 else 330) * math.cos(k * math.pi / 10), 300 + (280 if k % 2 == 0 else 190) * math.sin(k * math.pi / 10)) for k in range(20)]
d.polygon(pts, fill='#FFD23A', outline='#1E1E24'); d.line(pts + [pts[0]], fill='#1E1E24', width=12)
ct(d, 500, 300, 'RING!', F(190), '#E2382E'); save(im, 'ui_ring.png')
# notification bubble
im, d = panel(1100, 280, 60, '#FFFFFF', (240, 240, 246, 255)); d.rounded_rectangle([40, 50, 220, 230], 40, fill=GREEN)
d.rounded_rectangle([80, 95, 180, 165], 20, fill='#FFFFFF'); d.polygon([(100, 160), (95, 195), (130, 162)], fill='#FFFFFF')
lt(d, 260, 105, 'NEW MESSAGE', F(80), '#1E1E24'); lt(d, 262, 190, '"bro is that your stomach??"', F(46, 'Bold'), '#6A6A74'); save(im, 'ui_ding.png')
im = Image.new('RGBA', (900, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([10, 10, 890, 350], 170, fill=RED, outline='#FFFFFF', width=16)
ct(d, 450, 130, '47', F(150), '#FFFFFF'); ct(d, 450, 270, 'NEW MESSAGES', F(70), '#FFFFFF'); save(im, 'ui_m47.png')
# music note
im = Image.new('RGBA', (400, 500), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.ellipse([40, 330, 200, 450], fill=GOLD, outline='#1E1E24', width=10); d.rectangle([170, 60, 205, 390], fill=GOLD, outline='#1E1E24', width=8)
d.polygon([(205, 60), (340, 120), (340, 200), (205, 140)], fill=GOLD, outline='#1E1E24'); save(im, 'ui_note.png')
# app tiles
def tile(nm, label, col, draw):
    im, d = panel(600, 680, 80, '#FFFFFF', (255, 255, 255, 255)); d.rounded_rectangle([80, 60, 520, 500], 90, fill=col); draw(d); ct(d, 300, 590, label, F(70), '#1E1E24'); save(im, nm)
def _photos(d):
    d.rectangle([150, 160, 450, 400], fill='#FFFFFF'); d.polygon([(170, 380), (260, 250), (330, 330), (380, 280), (430, 380)], fill='#4FB862'); d.ellipse([360, 190, 410, 240], fill=GOLD)
def _games(d):
    d.rounded_rectangle([130, 220, 470, 380], 70, fill='#1E1E24'); d.rectangle([185, 285, 255, 305], fill='#FFFFFF'); d.rectangle([210, 260, 230, 330], fill='#FFFFFF')
    for (x, y, c) in [(380, 270, RED), (410, 300, GREEN), (350, 300, BLUE), (380, 330, GOLD)]: d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=c)
def _streak(d):
    d.polygon([(300, 110), (390, 250), (420, 360), (300, 460), (180, 360), (210, 250), (260, 300)], fill='#FF7A1A'); d.polygon([(300, 280), (350, 360), (300, 430), (250, 360)], fill=GOLD)
tile('ui_photos.png', 'PHOTOS', '#3AA0FF', _photos); tile('ui_games.png', 'GAMES', '#9A5AB8', _games); tile('ui_streak.png', '400 DAYS', '#FFE6C8', _streak)
# hotspot list
im, d = panel(1100, 420, 50); lt(d, 60, 80, 'Wi-Fi networks', F(56, 'Bold'), '#B8BCC8')
d.rounded_rectangle([40, 150, 1060, 290], 30, fill='#2A3044'); wifi(d, 120, 250, 70, GREEN); lt(d, 200, 220, "MAX'S STOMACH", F(70), '#FFFFFF'); lt(d, 860, 220, 'FAST', F(50), GREEN)
lt(d, 60, 350, 'Neighbor_5G   (weak)', F(48, 'Bold'), '#6A6A74'); save(im, 'ui_hotspot.png')
# CTA options
for nm, txt, col in (('ui_opt1.png', 'SWALLOW YOUR PHONE', BLUE), ('ui_opt2.png', 'SWALLOW YOUR CHARGER', RED)):
    im, d = panel(1200, 300, 60, '#FFFFFF', tuple(int(col[i:i + 2], 16) for i in (1, 3, 5)) + (255,)); ct(d, 600, 150, txt, F(84), '#FFFFFF', 1100); save(im, nm)
im = Image.new('RGBA', (400, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse([60, 10, 340, 250], fill='#1E1E24', outline='#FFFFFF', width=12); ct(d, 200, 130, 'OR', F(110), '#FFFFFF'); save(im, 'ui_or.png')
# ---------------- belly screens (opaque, square, emissive)
BW = 512
def scr(bg='#101018'):
    im = Image.new('RGB', (BW, BW), bg); d = ImageDraw.Draw(im); d.rounded_rectangle([6, 6, BW - 7, BW - 7], 60, outline='#2A2A34', width=12); return im, d
def bsave(im, n): im.save(os.path.join(R, 'tex', n))
im, d = scr('#0A0A10'); d.line([(120, 90), (220, 160)], fill='#2A2A3A', width=10); bsave(im, 'b_off.png')
def callscr(n, who, sub, green=True, red=True):
    im, d = scr('#16203A'); d.ellipse([186, 70, 326, 210], fill='#E0508A'); ct(d, 256, 140, who[0], F(90), '#FFFFFF')
    ct(d, 256, 260, who, F(70), '#FFFFFF'); ct(d, 256, 320, sub, F(36, 'Bold'), '#B8C4E0')
    if red: d.ellipse([90, 370, 200, 480], fill=RED)
    if green: d.ellipse([312, 370, 422, 480], fill=GREEN)
    bsave(im, n)
callscr('b_ring.png', 'MOM?', 'incoming call...'); callscr('b_call.png', 'MOM', 'calling...'); callscr('b_speaker.png', 'MOM', 'ON SPEAKER  00:07', False, True)
im, d = scr('#0E1A2E')
for k in range(4): d.rounded_rectangle([40, 50 + 105 * k, 472, 135 + 105 * k], 24, fill='#24365A'); d.ellipse([58, 70 + 105 * k, 108, 120 + 105 * k], fill=GREEN); lt(d, 125, 92 + 105 * k, 'new message', F(36, 'Bold'), '#FFFFFF')
bsave(im, 'b_notif.png')
im, d = scr('#1A3AFF'); d.ellipse([136, 136, 376, 376], fill='#6AB4FF'); d.ellipse([196, 196, 316, 316], fill='#DFF0FF'); bsave(im, 'b_blue.png')
im, d = scr('#20123A')
for k in range(9): h = [120, 260, 180, 320, 220, 140, 280, 200, 160][k]; d.rectangle([60 + k * 44, 400 - h, 90 + k * 44, 400], fill=['#FF4A7A', GOLD, GREEN, BLUE][k % 4])
ct(d, 256, 455, 'NOW PLAYING', F(36, 'Bold'), '#FFFFFF'); bsave(im, 'b_music.png')
im, d = scr('#000000'); d.rectangle([20, 60, 492, 380], fill='#6AC8FF'); d.rectangle([20, 300, 492, 380], fill='#4FB862')
d.ellipse([200, 150, 310, 250], fill='#F2A040'); d.polygon([(205, 165), (220, 120), (240, 158)], fill='#F2A040'); d.polygon([(270, 158), (290, 120), (305, 165)], fill='#F2A040')
d.ellipse([228, 185, 242, 199], fill='#1E1E24'); d.ellipse([268, 185, 282, 199], fill='#1E1E24'); d.rectangle([215, 245, 295, 320], fill='#F2A040')
d.rectangle([20, 420, 492, 432], fill='#5A5A64'); d.rectangle([20, 420, 300, 432], fill=RED); d.polygon([(60, 445), (60, 495), (100, 470)], fill='#FFFFFF'); bsave(im, 'b_video.png')
for n in range(5, 0, -1):
    im, d = scr('#F2C12E'); ct(d, 256, 150, 'BUY', F(110), '#1E1E24'); ct(d, 256, 250, 'SOCKS!!', F(90), '#E2382E')
    d.rounded_rectangle([170, 380, 492, 470], 20, fill='#1E1E24'); ct(d, 331, 425, 'Skip in %d' % n, F(46, 'Bold'), '#FFFFFF'); ct(d, 70, 60, 'AD', F(40), '#1E1E24'); bsave(im, 'b_ad%d.png' % n)
im, d = scr('#100808'); d.rounded_rectangle([80, 170, 400, 340], 24, outline='#FFFFFF', width=16); d.rectangle([400, 220, 430, 290], fill='#FFFFFF'); d.rectangle([100, 190, 118, 320], fill=RED)
ct(d, 256, 420, '1%', F(90), RED); bsave(im, 'b_bat.png')
im, d = scr('#081008'); d.rounded_rectangle([80, 170, 400, 340], 24, outline='#FFFFFF', width=16); d.rectangle([400, 220, 430, 290], fill='#FFFFFF'); d.rectangle([100, 190, 300, 320], fill=GREEN)
d.polygon([(250, 150), (190, 270), (245, 270), (220, 370), (300, 230), (245, 230)], fill=GOLD); ct(d, 256, 430, 'CHARGING', F(46), GREEN); bsave(im, 'b_charge.png')
im, d = scr('#101830'); ct(d, 256, 150, 'UPDATING', F(64), '#FFFFFF'); ct(d, 256, 220, 'STOMACH OS 2.0', F(34, 'Bold'), '#B8C4E0')
d.rounded_rectangle([60, 300, 452, 350], 25, fill='#2A3456'); d.rounded_rectangle([60, 300, 440, 350], 25, fill=BLUE); ct(d, 256, 420, '99%', F(60), '#FFFFFF'); bsave(im, 'b_update.png')
# nurse sign + wall socket + charger brick face
im = Image.new('RGB', (1200, 360), '#FFFFFF'); d = ImageDraw.Draw(im); d.rectangle([60, 80, 260, 280], fill=RED); d.rectangle([60, 80, 260, 280], outline=RED)
d.rectangle([60, 80, 260, 280], fill='#FFFFFF'); d.rectangle([130, 90, 190, 270], fill=RED); d.rectangle([70, 150, 250, 210], fill=RED); lt(d, 320, 180, "NURSE", F(170), '#1E1E24'); im.save(os.path.join(R, 'tex', 's_nurse.png'))
im = Image.new('RGB', (300, 400), '#F4F4F0'); d = ImageDraw.Draw(im); d.rounded_rectangle([10, 10, 290, 390], 30, outline='#C8C8C4', width=8)
for cy in (120, 280): d.rectangle([110, cy - 40, 125, cy], fill='#1E1E24'); d.rectangle([175, cy - 40, 190, cy], fill='#1E1E24'); d.ellipse([137, cy + 5, 163, cy + 35], fill='#1E1E24')
im.save(os.path.join(R, 'tex', 'p_socket.png'))
print('sp tex ok')
