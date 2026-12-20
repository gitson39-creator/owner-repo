# textures for MY SISTER SOLD ME ONLINE (RAINBOW style). python3 mktex.py  -> faces/*.png, tex/*.png
import os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(os.path.dirname(R), 'fonts')
os.makedirs(os.path.join(R, 'faces'), exist_ok=True); os.makedirs(os.path.join(R, 'tex'), exist_ok=True)
def F(sz, w='Black'): return ImageFont.truetype(os.path.join(FD, 'Montserrat-%s.ttf' % w), sz)
def ct(d, cx, cy, t, f, fill, stroke=0, sf=None):
    b = d.textbbox((0, 0), t, font=f, stroke_width=stroke); d.text((cx - (b[2] - b[0]) / 2 - b[0], cy - (b[3] - b[1]) / 2 - b[1]), t, font=f, fill=fill, stroke_width=stroke, stroke_fill=sf)
def fit(d, t, w, sz, wt='Black'):
    while sz > 8:
        f = F(sz, wt); b = d.textbbox((0, 0), t, font=f)
        if b[2] - b[0] <= w: return f
        sz -= 2
    return F(sz, wt)
def save(im, name, sub='tex'): im.save(os.path.join(R, sub, name))

# ------------------------------------------------ FACES (classic Roblox decal: black ovals, simple mouth). 4x supersampled
S = 4; FW, FH = 512, 512
K = '#1A1A1A'
def face(name, draw):
    im = Image.new('RGBA', (FW * S, FH * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    draw(d); im = im.resize((FW, FH), Image.LANCZOS); save(im, name + '.png', 'faces')
def P(x, y): return (x * S, y * S)
def ell(d, cx, cy, rx, ry, fill=K): d.ellipse([P(cx - rx, cy - ry), P(cx + rx, cy + ry)], fill=fill)
def arc(d, box, a0, a1, w): d.arc([P(box[0], box[1]), P(box[2], box[3])], a0, a1, fill=K, width=w * S)
def line(d, pts, w): d.line([P(*p) for p in pts], fill=K, width=w * S, joint='curve')
def poly(d, pts, fill=K): d.polygon([P(*p) for p in pts], fill=fill)
EX = (196, 316); EY = 205
def eyes(d, ry=30, rx=17, dy=0):
    for x in EX: ell(d, x, EY + dy, rx, ry)
def smile(d, w=150, h=70, y=300, lw=10): arc(d, (256 - w / 2, y - h, 256 + w / 2, y + h * 0.35), 25, 155, lw)
def open_smile(d, w=150, y=290, h=80, teeth=False, tongue=False):
    d.chord([P(256 - w / 2, y - h * 0.6), P(256 + w / 2, y + h)], 0, 180, fill=K)
    if teeth: d.chord([P(256 - w / 2 + 14, y - h * 0.45), P(256 + w / 2 - 14, y + h * 0.5)], 0, 180, fill='#FFFFFF'); d.rectangle([P(256 - w / 2, y - h * 0.6), P(256 + w / 2, y + 4)], fill=(0, 0, 0, 0)); d.chord([P(256 - w / 2, y - h * 0.6), P(256 + w / 2, y + h)], 0, 180, outline=K, width=8 * S); d.line([P(256 - w / 2 + 6, y + 2), P(256 + w / 2 - 6, y + 2)], fill=K, width=8 * S)
    if tongue: d.chord([P(256 - w * 0.25, y + h * 0.35), P(256 + w * 0.25, y + h * 0.95)], 180, 360, fill='#E0566A')
def brows(d, l, r, y=150, w=70, lw=11):
    line(d, [(EX[0] - w / 2, y + l), (EX[0] + w / 2, y - l)], lw); line(d, [(EX[1] - w / 2, y - r), (EX[1] + w / 2, y + r)], lw)
def star(d, cx, cy, r, fill='#1A1A1A'):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45; pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    poly(d, pts, fill)
def heart(d, cx, cy, r, fill='#E0284A'):
    ell(d, cx - r * 0.5, cy - r * 0.25, r * 0.55, r * 0.55, fill); ell(d, cx + r * 0.5, cy - r * 0.25, r * 0.55, r * 0.55, fill)
    poly(d, [(cx - r * 1.03, cy - r * 0.1), (cx + r * 1.03, cy - r * 0.1), (cx, cy + r * 1.0)], fill)
face('neutral', lambda d: (eyes(d), smile(d)))
face('blink', lambda d: ([line(d, [(x - 22, EY), (x + 22, EY)], 10) for x in EX], smile(d)))
face('smile', lambda d: (eyes(d), open_smile(d, 140, 290, 70)))
face('shock', lambda d: ([ell(d, x, EY, 30, 36) or ell(d, x + 8, EY - 12, 9, 9, '#FFFFFF') for x in EX], brows(d, 0, 0, 132), ell(d, 256, 330, 34, 44)))
face('grin', lambda d: (eyes(d), open_smile(d, 190, 285, 85, teeth=True)))
face('stars', lambda d: ([star(d, x, EY, 46) for x in EX], open_smile(d, 170, 290, 85, tongue=True)))
face('hearts', lambda d: ([heart(d, x, EY, 42) for x in EX], open_smile(d, 150, 292, 70)))
face('angry', lambda d: (eyes(d, 24), brows(d, -22, -22, 150), arc(d, (186, 320, 326, 400), 200, 340, 10)))
face('worried', lambda d: (eyes(d, 28), brows(d, 16, 16, 145), line(d, [(200, 335), (228, 322), (256, 335), (284, 322), (312, 335)], 9)))
def _smug(d):
    for x in EX: d.chord([P(x - 22, EY - 30), P(x + 22, EY + 30)], 0, 180, fill=K)
    line(d, [(EX[0] - 30, EY - 8), (EX[0] + 26, EY - 8)], 9); line(d, [(EX[1] - 26, EY - 8), (EX[1] + 30, EY - 8)], 9)
    arc(d, (220, 240, 340, 330), 30, 120, 10)
face('smug', _smug)
face('happy', lambda d: ([arc(d, (x - 26, EY - 22, x + 26, EY + 26), 200, 340, 11) for x in EX], open_smile(d, 160, 285, 80)))
face('skeptic', lambda d: (eyes(d, 26), line(d, [(EX[0] - 34, 165), (EX[0] + 30, 165)], 11), line(d, [(EX[1] - 30, 150), (EX[1] + 34, 132)], 11), line(d, [(210, 328), (300, 318)], 10)))
def _cry(d):
    for x in EX: ell(d, x, EY, 20, 30); d.rounded_rectangle([P(x - 10, EY + 20), P(x + 10, EY + 170)], radius=10 * S, fill='#5AB8F0')
    brows(d, 14, 14, 145); d.chord([P(200, 310), P(312, 400)], 180, 360, fill=K)
face('cry', _cry)
face('evil', lambda d: (eyes(d, 26), brows(d, -26, -26, 158), open_smile(d, 200, 280, 80, teeth=True)))
def _money(d):
    f = ImageFont.truetype(os.path.join(FD, 'Montserrat-Black.ttf'), 120 * S)
    for x in EX: b = d.textbbox((0, 0), '$', font=f); d.text((x * S - (b[2] + b[0]) / 2, EY * S - (b[3] + b[1]) / 2), '$', font=f, fill='#2E9A44')
    open_smile(d, 180, 290, 80, teeth=True)
face('money', _money)
def _sleep(d):
    for x in EX: arc(d, (x - 26, EY - 30, x + 26, EY + 14), 20, 160, 10)
    ell(d, 256, 330, 18, 14); d.rounded_rectangle([P(296, 318), P(312, 380)], radius=8 * S, fill='#9ED8FF')
face('sleep', _sleep)
def _burp(d):
    for x in EX: line(d, [(x - 24, EY - 12), (x + 22, EY + 2), (x - 24, EY + 16)], 10)
    ell(d, 256, 322, 46, 50)
face('burp', _burp)

# ------------------------------------------------ SHIRT FRONTS (2D print on the torso, 512x512 RGBA)
def shirt(name, draw):
    im = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im); draw(d, im); save(im, 'shirt_%s.png' % name)
def _max(d, im):
    d.ellipse([186, 150, 326, 290], fill='#FFFFFF'); ct(d, 256, 220, 'M', F(110), '#D92B2F')
def _mia(d, im):
    for k in range(5): heart_ = [(150 + k * 50, 230), (175 + k * 50, 205), (200 + k * 50, 230), (175 + k * 50, 262)]; d.polygon(heart_, fill='#FFFFFF')
def _mom(d, im): d.rectangle([0, 0, 512, 60], fill='#FFFFFF'); d.polygon([(200, 0), (256, 90), (312, 0)], fill='#E8C24A')
def _richie(d, im):
    d.polygon([(256, 0), (150, 0), (230, 300)], fill='#F4F4F4'); d.polygon([(256, 0), (362, 0), (282, 300)], fill='#F4F4F4')
    d.polygon([(236, 20), (276, 20), (290, 330), (256, 380), (222, 330)], fill='#C0181E')
    d.polygon([(150, 0), (230, 300), (120, 512), (0, 512), (0, 0)], fill='#E8B830'); d.polygon([(362, 0), (282, 300), (392, 512), (512, 512), (512, 0)], fill='#E8B830')
    ct(d, 400, 200, '$', F(70), '#8A6A10')
def _tux(d, im):
    d.polygon([(256, 0), (170, 0), (240, 360)], fill='#F6F6F6'); d.polygon([(256, 0), (342, 0), (272, 360)], fill='#F6F6F6')
    d.polygon([(206, 30), (256, 60), (306, 30), (306, 90), (256, 60), (206, 90)], fill='#141414')
    for y in (150, 220, 290): d.ellipse([248, y, 264, y + 16], fill='#141414')
def _kid1(d, im): d.rectangle([0, 200, 512, 260], fill='#FFFFFF')
def _kid2(d, im): ct(d, 256, 230, '★', ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 200), '#FFFFFF')
def _kid3(d, im):
    for x in range(0, 512, 128): d.rectangle([x, 0, x + 64, 512], fill=(255, 255, 255, 90))
def _host(d, im):
    d.polygon([(256, 0), (180, 0), (246, 320)], fill='#F4F4F4'); d.polygon([(256, 0), (332, 0), (266, 320)], fill='#F4F4F4'); d.polygon([(244, 20), (268, 20), (278, 300), (256, 340), (234, 300)], fill='#2D63C8')
for n, fn in (('max', _max), ('mia', _mia), ('mom', _mom), ('richie', _richie), ('tux', _tux), ('kid1', _kid1), ('kid2', _kid2), ('kid3', _kid3), ('host', _host)): shirt(n, fn)

# ------------------------------------------------ WORLD TEXTURES
rnd = random.Random(3)
def noise_fill(im, amt=8):
    px = im.load(); w, h = im.size
    for y in range(h):
        for x in range(w):
            p = px[x, y]; n = rnd.randint(-amt, amt); px[x, y] = tuple(max(0, min(255, c + n)) for c in p[:3]) + p[3:]
def wood():
    im = Image.new('RGB', (512, 512), '#C89A6A'); d = ImageDraw.Draw(im)
    for k in range(8):
        y = k * 64; c = ['#C89A6A', '#BE905F', '#D2A574', '#C49565'][k % 4]; d.rectangle([0, y, 512, y + 62], fill=c); d.line([0, y + 63, 512, y + 63], fill='#9A7048', width=2)
        x0 = rnd.randint(0, 511); d.line([x0, y, x0, y + 63], fill='#9A7048', width=2)
    noise_fill(im, 5); return im
save(wood(), 'w_wood.png')
def tiles():
    im = Image.new('RGB', (512, 512), '#F4F4F2'); d = ImageDraw.Draw(im)
    for k in range(0, 513, 128): d.line([k, 0, k, 512], fill='#D2D2D0', width=4); d.line([0, k, 512, k], fill='#D2D2D0', width=4)
    noise_fill(im, 3); return im
save(tiles(), 'w_tiles.png')
def brick():
    im = Image.new('RGB', (512, 512), '#D8D0C4'); d = ImageDraw.Draw(im)
    for r_ in range(16):
        off = 0 if r_ % 2 == 0 else 32
        for c in range(-1, 9):
            x = c * 64 + off; d.rectangle([x + 3, r_ * 32 + 3, x + 61, r_ * 32 + 29], fill=['#B5583F', '#A94F38', '#BC6046'][rnd.randint(0, 2)])
    noise_fill(im, 4); return im
save(brick(), 'w_brick.png')
def view():   # window view: sky, lawn, a fence, houses
    im = Image.new('RGB', (1024, 1024), '#BFDDF4'); d = ImageDraw.Draw(im)
    for y in range(0, 560): c = int(205 - y * 0.08); d.line([0, y, 1024, y], fill=(150 + y // 12, 200 + y // 30, 240))
    d.rectangle([0, 560, 1024, 1024], fill='#7DBA5C')
    for k, x in enumerate(range(-40, 1024, 260)):
        d.rectangle([x, 380, x + 200, 600], fill=['#E8E2D0', '#DCE4EC', '#F0E6D8', '#EADCC8'][k % 4]); d.polygon([(x - 20, 380), (x + 100, 300), (x + 220, 380)], fill=['#5E5E6A', '#7A4A3A', '#4A5A6E'][k % 3])
        d.rectangle([x + 40, 440, x + 90, 500], fill='#A8D0F0'); d.rectangle([x + 120, 520, x + 160, 600], fill='#2D63C8')
    for x in range(0, 1024, 40): d.rectangle([x, 640, x + 20, 720], fill='#FFFFFF')
    d.rectangle([0, 660, 1024, 672], fill='#FFFFFF')
    for k in range(5): x = rnd.randint(0, 1000); d.ellipse([x - 70, 260, x + 70, 400], fill='#5FAE4A'); d.rectangle([x - 8, 380, x + 8, 600], fill='#7A5232')
    return im
save(view(), 'w_view.png')
def sign(name, text, bg, fg, w=1024, h=256, sub=None, border=None, wt='Black'):
    im = Image.new('RGBA', (w, h), bg); d = ImageDraw.Draw(im)
    if border: d.rectangle([8, 8, w - 9, h - 9], outline=border, width=14)
    if sub:
        ct(d, w / 2, h * 0.40, text, fit(d, text, w * 0.86, int(h * 0.48), wt), fg); ct(d, w / 2, h * 0.78, sub, fit(d, sub, w * 0.8, int(h * 0.2), 'Bold'), fg)
    else: ct(d, w / 2, h / 2, text, fit(d, text, w * 0.86, int(h * 0.6), wt), fg)
    save(im, name)
sign('s_shop.png', 'TOY SHOP', '#2D63C8', '#FFFFFF', border='#FFFFFF')
sign('s_school.png', 'MAPLE SCHOOL', '#F4F0E4', '#2D3A5A', border='#2D3A5A')
sign('s_school_r.png', 'RICHIE SCHOOL', '#E8B830', '#3A2A06', border='#FFFFFF')
sign('s_town.png', 'MAPLE TOWN', '#2E7D4F', '#FFFFFF', 740, 230, border='#FFFFFF')
sign('s_town_r.png', 'RICHIE TOWN', '#E8B830', '#3A2A06', 740, 230, border='#FFFFFF')
sign('s_banner_r.png', 'RICHIE TOWN', '#E8B830', '#3A2A06', 1024, 256, sub='PIZZA FOUNTAINS FOR EVERYONE', border='#FFFFFF')
sign('s_mansion.png', 'RICHIE MANSION', '#141414', '#E8B830', 1024, 200, border='#E8B830')
sign('s_studio.png', 'RICH & FAMOUS', '#141428', '#FFD23A', 1024, 256, sub='LIVE', border='#FFD23A')
sign('s_hw.png', 'HOMEWORK', '#2F4F3A', '#FFFFFF', 1024, 420, sub='OPTIONAL', wt='Black')
sign('s_math.png', '2 + 2 = ?', '#2F4F3A', '#FFFFFF', 1024, 420)
sign('s_island.png', 'PRIVATE ISLAND', '#3FA6D8', '#FFFFFF', 1024, 300, sub='FOR MAX', border='#FFFFFF')
def poster(name, bg, fg, txt, sym):
    im = Image.new('RGB', (384, 512), bg); d = ImageDraw.Draw(im); ct(d, 192, 210, sym, ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 190), fg); ct(d, 192, 430, txt, fit(d, txt, 330, 64), fg); save(im, name)
poster('w_poster1.png', '#2D63C8', '#FFFFFF', 'ROBOTS', '⚙'); poster('w_poster2.png', '#F2C12E', '#1E1E24', 'SPACE', '★')
poster('w_poster3.png', '#E2382E', '#FFFFFF', 'READ!', '✎'); poster('w_poster4.png', '#4FB862', '#FFFFFF', 'TEAM', '♥')
# TV / studio graphic: LUCKIEST KID IN THE WORLD
def tvlucky():
    im = Image.new('RGB', (1280, 720), '#141428'); d = ImageDraw.Draw(im)
    for k in range(24): a = k * math.pi / 12; d.polygon([(640, 360), (640 + 1400 * math.cos(a), 360 + 1400 * math.sin(a)), (640 + 1400 * math.cos(a + 0.13), 360 + 1400 * math.sin(a + 0.13))], fill='#1E1E3A')
    d.rectangle([0, 520, 1280, 680], fill='#E2382E'); ct(d, 640, 570, 'THE LUCKIEST KID', F(70), '#FFFFFF'); ct(d, 640, 640, 'IN THE WORLD', F(48), '#FFD23A')
    d.rectangle([40, 40, 220, 100], fill='#E2382E'); ct(d, 130, 70, 'LIVE', F(40), '#FFFFFF')
    d.ellipse([470, 90, 810, 430], fill='#F3E3C6'); d.ellipse([470, 60, 810, 230], fill='#6B4226')   # Max photo (simple)
    d.ellipse([570, 230, 600, 280], fill=K); d.ellipse([680, 230, 710, 280], fill=K); d.chord([560, 270, 720, 380], 0, 180, fill=K)
    d.rectangle([520, 420, 760, 520], fill='#D92B2F'); return im
save(tvlucky(), 'tv_lucky.png')
def tvoff():
    im = Image.new('RGB', (1280, 720), '#1A1E26'); d = ImageDraw.Draw(im); ct(d, 640, 360, 'CARTOONS', F(90), '#3A4456'); return im
save(tvoff(), 'tv_off.png')
# laptop screens (3D inserts; full-frame UI is mkui.py)
def lap(name, title, lines, accent='#FF5A36'):
    im = Image.new('RGB', (1280, 800), '#F4F4F6'); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1280, 110], fill=accent); ct(d, 640, 55, 'BuyAnything', F(64), '#FFFFFF')
    d.rounded_rectangle([60, 160, 560, 700], 30, fill='#DCE4EC'); d.ellipse([200, 260, 420, 480], fill='#F3E3C6'); d.rectangle([180, 480, 440, 700], fill='#D92B2F')
    d.text((620, 170), title, font=F(70), fill='#1E1E24')
    for k, (t, c) in enumerate(lines): d.text((620, 290 + k * 100), t, font=F(56, 'Bold'), fill=c)
    save(im, name)
lap('lap_list.png', 'Little brother', [('Slightly used', '#5A5A64'), ('Free burps included', '#5A5A64'), ('$1.00', '#2E9A44')])
lap('lap_bids.png', 'Little brother', [('BIDS: 27', '#FF5A36'), ('$500', '#2E9A44')])
lap('lap_million.png', 'Little brother', [('Richie bid:', '#5A5A64'), ('$1,000,000', '#2E9A44')])
lap('lap_line.png', 'Little brother', [('Slightly used', '#5A5A64'), ('$1,000,000  SOLD', '#2E9A44')])
im = Image.open(os.path.join(R, 'tex', 'lap_line.png')).resize((2560, 1600), Image.LANCZOS); d = ImageDraw.Draw(im); d.text((1240, 1440), 'buyer gets one year of fun, then fifty years of pool cleaning', font=F(36, 'Bold'), fill='#8A8A94'); im.save(os.path.join(R, 'tex', 'lap_line.png'))
lap('lap_mia.png', 'Big sister', [('Bids: 0', '#B0123E'), ('$0.00', '#B0123E')], '#9A5AB8')
# phone screen (Mia posting)
def phone(name, title, sub, accent='#FF5A36'):
    im = Image.new('RGB', (512, 1000), '#F4F4F6'); d = ImageDraw.Draw(im); d.rectangle([0, 0, 512, 130], fill=accent); ct(d, 256, 70, 'BuyAnything', F(48), '#FFFFFF')
    d.rounded_rectangle([40, 170, 472, 600], 26, fill='#DCE4EC'); d.ellipse([170, 260, 340, 430], fill='#F3E3C6'); d.rectangle([150, 430, 360, 600], fill='#D92B2F')
    ct(d, 256, 680, title, fit(d, title, 440, 56), '#1E1E24'); ct(d, 256, 760, sub, fit(d, sub, 440, 40, 'Bold'), '#2E9A44')
    d.rounded_rectangle([90, 840, 422, 940], 40, fill=accent); ct(d, 256, 890, 'POST', F(48), '#FFFFFF'); save(im, name)
phone('w_phone.png', 'Little brother', '$1.00'); phone('w_phone_sold1.png', 'SOLD to Mia', '$1.00', '#9A5AB8'); phone('w_phone_mia.png', 'Big sister', '$0.00', '#9A5AB8')
# golden envelope + contract + dollar bill
im = Image.new('RGBA', (800, 520), '#E8B830'); d = ImageDraw.Draw(im); d.polygon([(0, 0), (400, 300), (800, 0)], fill='#D4A21E'); d.line([(0, 0), (400, 300), (800, 0)], fill='#A87C10', width=8)
d.ellipse([350, 250, 450, 350], fill='#C0181E'); ct(d, 400, 300, 'R', F(60), '#FFD23A'); ct(d, 400, 440, 'MAX', F(70), '#7A5A08'); save(im, 'p_envelope.png')
im = Image.new('RGB', (800, 360), '#CFE8C8'); d = ImageDraw.Draw(im); d.rectangle([14, 14, 786, 346], outline='#2E7A3E', width=10); d.ellipse([310, 90, 490, 270], outline='#2E7A3E', width=8)
ct(d, 400, 180, '1', F(130), '#2E7A3E'); ct(d, 100, 80, '1', F(70), '#2E7A3E'); ct(d, 700, 280, '1', F(70), '#2E7A3E'); ct(d, 400, 320, 'ONE DOLLAR', F(34), '#2E7A3E'); save(im, 'p_dollar.png')
im = Image.new('RGB', (1024, 512), '#F2C12E'); d = ImageDraw.Draw(im); ct(d, 512, 256, 'SOLD', F(240), '#C0181E'); d.rectangle([20, 20, 1003, 491], outline='#C0181E', width=26); save(im, 'p_sold.png')
# pizza top (for slices + whole pizza)
im = Image.new('RGB', (512, 512), '#F2B84A'); d = ImageDraw.Draw(im); d.ellipse([20, 20, 492, 492], fill='#E8963A'); d.ellipse([46, 46, 466, 466], fill='#F6D05A')
for k in range(14): x, y = rnd.randint(100, 410), rnd.randint(100, 410); d.ellipse([x - 26, y - 26, x + 26, y + 26], fill='#C0302A')
save(im, 'p_pizza.png')
# pool water
im = Image.new('RGB', (512, 512), '#5CC8EE'); d = ImageDraw.Draw(im)
for k in range(60): x, y = rnd.randint(0, 512), rnd.randint(0, 512); d.arc([x - 40, y - 10, x + 40, y + 10], 200, 340, fill='#A8E6FA', width=4)
save(im, 'w_pool.png')
# laundry pile texture
im = Image.new('RGB', (512, 512), '#8899AA'); d = ImageDraw.Draw(im)
for k in range(220): x, y = rnd.randint(-20, 512), rnd.randint(-20, 512); d.ellipse([x, y, x + rnd.randint(30, 90), y + rnd.randint(20, 60)], fill=rnd.choice(['#E2382E', '#2D63C8', '#F2F2F2', '#F2C12E', '#4FB862', '#8A6A4A', '#FF8FC0', '#3A3A44']))
save(im, 'w_laundry.png')
print('tex ok', len(os.listdir(os.path.join(R, 'tex'))), 'faces', len(os.listdir(os.path.join(R, 'faces'))))
