# textures for I GOT LOCKED IN MY SCHOOL FOR 100 DAYS (UI dialogs, day cards, signs, props). python3 mktex_ls.py
import os, math, random
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(os.path.dirname(R), 'fonts')
def F(sz, w='Black'): return ImageFont.truetype(os.path.join(FD, 'Montserrat-%s.ttf' % w), sz)
def ct(d, cx, cy, t, f, fill, maxw=None):
    if maxw:
        while d.textbbox((0, 0), t, font=f)[2] > maxw and f.size > 10: f = ImageFont.truetype(f.path, f.size - 2)
    b = d.textbbox((0, 0), t, font=f); d.text((cx - (b[2] - b[0]) / 2 - b[0], cy - (b[3] - b[1]) / 2 - b[1]), t, font=f, fill=fill)
def save(im, n): im.save(os.path.join(R, 'tex', n))
PANEL = (24, 28, 40, 255); GOLD = '#FFD23A'; GREEN = '#4FE06A'; RED = '#FF4A4A'; BLUE = '#3AA0FF'
def panel(w, h, r=40, edge='#FFFFFF', fill=PANEL):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 6, w - 7, h - 7], r, fill=fill, outline=edge, width=10); return im, d
# ---- dialog boxes
WHO = {'LEO': '#2D63C8', 'MOM': '#E0A020', 'DAD': '#4A78C8', 'MAX': '#D92B2F', '???': '#3A3A44', 'GARY': '#4A7A6A', 'PHONE': '#2E9A44'}
def dlg(nm, who, txt, two=None):
    im, d = panel(1100, 360 if not two else 420, 50); col = WHO[who]
    d.rounded_rectangle([40, 0, 420, 90], 30, fill=col); ct(d, 230, 45, who, F(60), '#FFFFFF')
    if two: ct(d, 550, 190, txt, F(74, 'ExtraBold'), '#FFFFFF', 990); ct(d, 550, 300, two, F(74, 'ExtraBold'), '#FFFFFF', 990)
    else: ct(d, 550, 215, txt, F(80, 'ExtraBold'), '#FFFFFF', 990)
    h = 360 if not two else 420; d.polygon([(950, h - 60), (1010, h - 60), (980, h - 25)], fill='#FFFFFF'); save(im, 'ui_%s.png' % nm)
dlg('d_bet', 'LEO', '"Bet you can\'t hide in a', 'locker for a whole minute."')
dlg('d_quiet', 'MOM', '"Wow, it\'s so quiet today."')
dlg('d_room', 'DAD', '"Max must be in his room."')
dlg('d_slide', 'MOM', '"Let\'s slide some food', 'under his door."')
dlg('d_attn', 'MAX', '"Attention, students."')
dlg('d_illegal', 'MAX', '"Homework is illegal.', 'Recess is forever."')
dlg('d_veg', 'MAX', '"Chicken nuggets are', 'now a vegetable."')
dlg('d_whos', '???', '"Who\'s eating my nuggets?"')
dlg('d_nice', 'GARY', '"Nice trophy."')
dlg('d_kid', 'GARY', '"Kid. Do you know how', 'to get out of here?"')
dlg('d_name', 'GARY', '"My name is Gary.', 'I\'m the janitor here."')
dlg('d_year', 'GARY', '"What year is it?"')
dlg('d_cozy', 'GARY', '"It\'s just so cozy in here."')
dlg('d_getout', 'GARY', '"Kid. We have to', 'get out of here."')
dlg('d_nocap', 'MAX', '"No cap."')
dlg('d_nohat', 'GARY', '"No hat."')
dlg('d_checked', 'GARY', '"I\'ve checked everywhere.', 'Everywhere except one place."')
dlg('d_lives', 'GARY', '"Because of what', 'lives down there."')
dlg('d_nibbles', 'GARY', '"Remember the class', 'hamster? Mr. Nibbles?"')
dlg('d_little', 'GARY', '"So he\'s not', 'little anymore."')
dlg('d_wants', 'MAX', '"He doesn\'t want to eat us!', 'He wants the nuggets!"')
dlg('d_every', 'GARY', '"This happens every year."')
dlg('d_promise', 'MAX', '"Gary. This year, you are', 'not falling asleep."')
dlg('d_socozy', 'GARY', '"So cozy..."')
dlg('d_dude', 'LEO', '"Dude. Did you stay in the', 'locker this whole time?"')
dlg('d_yes', 'MAX', '"Yes."')
dlg('d_win', 'LEO', '"Okay. You win the bet."')
dlg('d_hello', 'PHONE', '"Hello."')
dlg('d_howday', 'MOM', '"Max! How was your day?"')
# ---- badges / day cards
def badge(nm, txt, sub, col, w=1000, h=360, tcol='#FFFFFF'):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([10, 10, w - 10, h - 10], 60, fill=col, outline='#FFFFFF', width=16)
    if sub: ct(d, w / 2, h * 0.38, txt, F(120), tcol, w - 80); ct(d, w / 2, h * 0.76, sub, F(62), tcol, w - 80)
    else: ct(d, w / 2, h / 2, txt, F(130), tcol, w - 80)
    save(im, 'ui_%s.png' % nm)
for n, sub in [(1, None), (2, None), (3, None), (8, None), (12, None), (15, None), (16, None), (42, None), (60, None), (91, None), (99, 'THE LAST NIGHT'), (100, 'FIRST DAY OF SCHOOL')]:
    badge('day%d' % n, 'DAY %d' % n, sub, '#1E2A44', 1000, 360 if sub else 300)
badge('week1', 'WEEK 1', None, '#1E2A44', 1000, 300); badge('weeks2', '2 WEEKS', 'LATER...', '#1E2A44')
badge('bat1', '1%', 'BATTERY', '#E2382E', 800, 360); badge('dead', 'PHONE DIED', None, '#3A3A44', 1100, 300)
badge('n10k', '10,000', 'CHICKEN NUGGETS', '#E8A020', 1100, 360); badge('n9k', '9,000', 'NUGGETS LEFT', '#E8A020', 1100, 360)
badge('n1004', 'NUGGET #1,004', None, '#E8A020', 1100, 300); badge('aplus', 'A+', 'EVERY SUBJECT', '#2E9A44', 900, 360)
badge('rip', 'R.I.P. KEVIN', None, '#3A3A44', 1100, 300); badge('mkey', 'MASTER KEY', None, '#E8B020', 1100, 300, '#1E1E24')
badge('mascot', 'OFFICIAL', 'SCHOOL MASCOT', '#2D63C8', 1100, 360); badge('n1m', '1,000,000', 'NUGGETS ORDERED', '#E8A020', 1100, 360)
badge('hours6', '6 HOURS', 'LATER...', '#1E2A44'); badge('pm9', '9:00 PM', None, '#1E2A44', 900, 300)
for n, t in (('am3', '3:00 AM'), ('am5', '5:00 AM'), ('am7', '7:00 AM')): badge(n, t, None, '#1E2A44', 900, 300)
for n in ('locked', 'locked2', 'locked3'): badge(n, 'LOCKED', None, '#E2382E', 900, 280)
for n, t in (('bonk', 'BONK!'), ('hmm', 'HMMMM'), ('blub', 'BLUB!'), ('jingle', 'JINGLE'), ('squeak', 'SQUEAK'), ('click', 'CLICK!'), ('zz', 'ZZZ...')): badge(n, t, None, '#FFFFFF', 900, 280, '#1E1E24')
badge('bang', 'BANG!', None, '#F2C12E', 900, 320, '#1E1E24'); badge('yr1998', '1998', 'STUCK SINCE', '#3A3A44', 900, 360)
badge('heart', 'BEST FRIENDS', None, '#E0508A', 1100, 300); badge('tally', '9,000+ DAYS', None, '#3A3A44', 1100, 300)
badge('bus', 'SIZE OF A', 'SCHOOL BUS', '#E8A020', 1000, 360); badge('nine', '9 MORE', 'DAYS', '#E2382E', 900, 360)
# diary pages
for nm, l1, l2 in (('dg1', 'DAY 1', 'Someone will notice I\'m missing.'), ('dg500', 'DAY 500', 'Nobody noticed I\'m missing.'), ('dg9000', 'DAY 9,000', 'Made friends with a mop. His name is Kevin.')):
    im = Image.new('RGBA', (1000, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([10, 10, 990, 690], 30, fill='#FBF6E4', outline='#8A6A3A', width=12)
    for y in range(180, 690, 70): d.line([(40, y), (960, y)], fill='#A8C8E8', width=3)
    d.line([(120, 20), (120, 680)], fill='#E8A0A0', width=4); ct(d, 540, 110, l1, F(96), '#2A2A54', 820)
    words = l2.split(); lines = []; cur = ''
    for w in words:
        if len(cur + ' ' + w) > 20: lines.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    lines.append(cur)
    for k, ln in enumerate(lines): ct(d, 540, 250 + k * 110, ln, F(78, 'Bold'), '#2A2A54', 820)
    save(im, 'ui_%s.png' % nm)
# CTA
for nm, txt, col in (('opt1', 'LOCKED IN YOUR SCHOOL', BLUE), ('opt2', 'LOCKED IN A CANDY STORE', RED)):
    im, d = panel(1200, 300, 60, '#FFFFFF', tuple(int(col[i:i + 2], 16) for i in (1, 3, 5)) + (255,)); ct(d, 600, 150, txt, F(84), '#FFFFFF', 1100); save(im, 'ui_%s.png' % nm)
im = Image.new('RGBA', (400, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse([60, 10, 340, 250], fill='#1E1E24', outline='#FFFFFF', width=12); ct(d, 200, 130, 'OR', F(110), '#FFFFFF'); save(im, 'ui_or.png')
# ---- set textures (opaque)
def sign(nm, w, h, bg, lines, fg='#1E1E24'):
    im = Image.new('RGB', (w, h), bg); d = ImageDraw.Draw(im); d.rectangle([12, 12, w - 13, h - 13], outline=fg, width=10)
    n = len(lines)
    for k, (t, sz, c) in enumerate(lines): ct(d, w / 2, h * (k + 0.5) / n, t, F(sz), c or fg, w - 80)
    save(im, nm)
sign('p_summer.png', 1020, 780, '#FFF6D8', [('HAVE A GREAT', 90, None), ('SUMMER!', 130, '#E2382E'), ('SEE YOU IN', 80, None), ('100 DAYS', 120, '#2D63C8')])
sign('p_timer.png', 1020, 780, '#FFF6D8', [('DOORS LOCKED', 96, '#E2382E'), ('UNTIL FIRST', 96, None), ('DAY OF', 96, None), ('SCHOOL', 110, '#2D63C8')])
sign('p_bath.png', 900, 560, '#FFFFFF', [('RESTROOM', 90, '#2D63C8')])
sign('p_bathclosed.png', 900, 560, '#F2C12E', [('CLOSED FOR', 96, None), ('CLEANING.', 96, None), ('FOREVER.', 110, '#E2382E')])
sign('p_nuggets.png', 900, 380, '#E8A020', [('NUGGETS', 130, '#FFFFFF')], '#FFFFFF')
sign('p_maxtag.png', 400, 200, '#FFFFFF', [('MAX', 110, '#1E1E24')])
sign('s_gym.png', 1200, 300, '#D9262E', [('GO TIGERS!', 150, '#FFFFFF')], '#FFFFFF')
sign('s_principal.png', 1200, 300, '#2A3A5A', [('PRINCIPAL', 150, '#FFFFFF')], '#FFFFFF')
sign('p_best.png', 600, 200, '#F2C12E', [('BEST STUDENT', 72, '#1E1E24')])
sign('p_cal1998.png', 660, 900, '#FFFFFF', [('AUGUST', 90, '#E2382E'), ('1998', 200, '#1E1E24'), ('', 10, None), ('', 10, None)])
# calendar grid under the year
im = Image.open(os.path.join(R, 'tex', 'p_cal1998.png')); d = ImageDraw.Draw(im)
for r_ in range(4):
    for c_ in range(7): d.rectangle([60 + c_ * 80, 520 + r_ * 80, 130 + c_ * 80, 590 + r_ * 80], outline='#8A8A90', width=3); d.line([(65 + c_ * 80, 525 + r_ * 80), (125 + c_ * 80, 585 + r_ * 80)], fill='#E2382E', width=5)
im.save(os.path.join(R, 'tex', 'p_cal1998.png'))
# clock 9:00
for nm, hh, mm in (('p_clock9.png', 9, 0), ('p_clock7.png', 7, 0)):
    im = Image.new('RGB', (600, 600), '#FFFFFF'); d = ImageDraw.Draw(im); d.ellipse([10, 10, 590, 590], fill='#FFFFFF', outline='#1E1E24', width=24)
    for k in range(12): a = k * math.pi / 6; d.line([(300 + 230 * math.sin(a), 300 - 230 * math.cos(a)), (300 + 260 * math.sin(a), 300 - 260 * math.cos(a))], fill='#1E1E24', width=14)
    a = (hh % 12 + mm / 60) * math.pi / 6; d.line([(300, 300), (300 + 150 * math.sin(a), 300 - 150 * math.cos(a))], fill='#1E1E24', width=22)
    a = mm * math.pi / 30; d.line([(300, 300), (300 + 220 * math.sin(a), 300 - 220 * math.cos(a))], fill='#1E1E24', width=14); d.ellipse([280, 280, 320, 320], fill='#E2382E')
    im.save(os.path.join(R, 'tex', nm))
# tv static
rd = random.Random(3); im = Image.new('RGB', (160, 120)); px = im.load()
for x in range(160):
    for y in range(120): v = rd.randint(40, 230); px[x, y] = (v, v, v)
im = im.resize((640, 480), Image.NEAREST); save(im, 'p_tvstatic.png')
# tally wall (alpha)
im = Image.new('RGBA', (1600, 1160), (0, 0, 0, 0)); d = ImageDraw.Draw(im); rd = random.Random(5)
for gy in range(14):
    for gx in range(22):
        x0 = 30 + gx * 70 + rd.randint(-4, 4); y0 = 30 + gy * 80 + rd.randint(-4, 4)
        for k in range(4): d.line([(x0 + k * 12, y0), (x0 + k * 12 + rd.randint(-3, 3), y0 + 55)], fill=(40, 40, 50, 230), width=5)
        d.line([(x0 - 6, y0 + 45), (x0 + 46, y0 + 10)], fill=(40, 40, 50, 230), width=5)
save(im, 'p_tally.png')
# pizza box lid, chess board, kevin face, phone screens, photos
im = Image.new('RGB', (600, 600), '#C8A070'); d = ImageDraw.Draw(im); d.ellipse([100, 100, 500, 500], fill='#D9262E'); ct(d, 300, 300, 'PIZZA', F(110), '#FFFFFF'); save(im, 'p_pizzabox.png')
im = Image.new('RGB', (800, 800), '#F2E8D0'); d = ImageDraw.Draw(im)
for r_ in range(8):
    for c_ in range(8):
        if (r_ + c_) % 2: d.rectangle([c_ * 100, r_ * 100, c_ * 100 + 99, r_ * 100 + 99], fill='#6A4A2A')
save(im, 'p_chess.png')
im = Image.new('RGBA', (560, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for ex in (180, 380): d.ellipse([ex - 50, 80, ex + 50, 180], fill='#FFFFFF', outline='#1E1E24', width=8); d.ellipse([ex - 20, 110, ex + 20, 150], fill='#1E1E24')
d.arc([170, 180, 390, 320], 20, 160, fill='#1E1E24', width=14); save(im, 'p_kevin.png')
def phone_scr(nm, big, sub, col):
    im = Image.new('RGB', (440, 800), '#101418'); d = ImageDraw.Draw(im)
    if col: d.rounded_rectangle([110, 240, 330, 360], 16, outline='#FFFFFF', width=10); d.rectangle([330, 280, 350, 320], fill='#FFFFFF'); d.rectangle([124, 254, 140, 346], fill=col)
    ct(d, 220, 470, big, F(110), col or '#FFFFFF', 400); ct(d, 220, 580, sub, F(46, 'Bold'), '#B8BCC8', 400); save(im, nm)
phone_scr('p_bat1.png', '1%', 'BATTERY LOW', '#FF4A4A'); phone_scr('p_calling.png', 'MOM', 'calling...', None); phone_scr('p_hello.png', 'Hello.', 'voice assistant', None)
im = Image.new('RGB', (440, 800), '#000000'); save(im, 'p_dead.png')
# trophy-case photos: Max (red shirt kid) and Gary (mustache)
def photo(nm, shirt, hair, stache, label):
    im = Image.new('RGB', (640, 800), '#FFFFFF'); d = ImageDraw.Draw(im); d.rectangle([20, 20, 620, 620], fill='#A8D0F0')
    d.rectangle([170, 430, 470, 620], fill=shirt); d.rounded_rectangle([200, 180, 440, 420], 50, fill='#F6D8B8'); d.rectangle([190, 150, 450, 220], fill=hair)
    for ex in (270, 370): d.ellipse([ex - 14, 270, ex + 14, 298], fill='#1E1E24')
    if stache: d.polygon([(250, 340), (320, 325), (390, 340), (400, 375), (320, 352), (240, 375)], fill='#5A4A3A')
    else: d.arc([270, 320, 370, 380], 20, 160, fill='#1E1E24', width=8)
    ct(d, 320, 705, label, F(56), '#1E1E24', 580); save(im, nm)
photo('p_maxpic.png', '#D92B2F', '#6B4226', False, 'BEST STUDENT: MAX')
photo('p_garypic.png', '#5A7A9A', '#3A2A1A', True, 'EMPLOYEE OF THE MONTH')
im = Image.open(os.path.join(R, 'tex', 'p_garypic.png')); d = ImageDraw.Draw(im); d.rectangle([20, 650, 620, 790], fill='#FFFFFF')
ct(d, 320, 690, 'EMPLOYEE OF THE MONTH', F(46), '#1E1E24', 590); ct(d, 320, 755, 'EVERY MONTH. SINCE 1998.', F(38, 'Bold'), '#E2382E', 590); im.save(os.path.join(R, 'tex', 'p_garypic.png'))
# shirt fronts (alpha): janitor overalls, skeleton ribs, mascot sash
im = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rectangle([110, 0, 160, 512], fill='#3A5A7A'); d.rectangle([352, 0, 402, 512], fill='#3A5A7A'); d.rectangle([150, 230, 362, 420], fill='#4A6A8A', outline='#2A3A4A', width=6)
ct(d, 256, 320, 'GARY', F(64), '#FFFFFF'); d.ellipse([130, 40, 150, 60], fill=GOLD); d.ellipse([362, 40, 382, 60], fill=GOLD); im.save(os.path.join(R, 'tex', 'shirt_janitor.png'))
im = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rectangle([236, 20, 276, 470], fill='#D8D4C8')
for k in range(5): y = 80 + k * 70; d.arc([90, y - 40, 422, y + 60], 200, 340, fill='#D8D4C8', width=22)
d.ellipse([150, 400, 362, 500], outline='#D8D4C8', width=18); im.save(os.path.join(R, 'tex', 'shirt_skeleton.png'))
print('ls tex ok')
