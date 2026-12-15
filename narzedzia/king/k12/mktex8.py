# K12 round 8: denser tent cloth (ink-outlined stars/moons, half-drop grid, gold pinstripes) for edge density in the tent's upper frame
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex')
def hx(h): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)
R = random.Random(8); INK = hx('#2A0A10'); GOLDC = hx('#F0B429'); P = hx('#5A1070'); Q = hx('#9D0D3A')
im = Image.new('RGBA', (1024, 1024), P); d = ImageDraw.Draw(im)
for k in range(8):
    if k % 2: d.rectangle([k * 128, 0, (k + 1) * 128, 1024], fill=Q)
def star(cx, cy, r, n=5, inner=0.45):
    pts = [(cx + (r if i % 2 == 0 else r * inner) * math.cos(math.pi * i / n - math.pi / 2), cy + (r if i % 2 == 0 else r * inner) * math.sin(math.pi * i / n - math.pi / 2)) for i in range(n * 2)]
    d.polygon(pts, fill=GOLDC, outline=INK); d.line(pts + [pts[0]], fill=INK, width=4)
def moon(cx, cy, r, bg):
    d.ellipse([cx - r - 3, cy - r - 3, cx + r + 3, cy + r + 3], fill=INK); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLDC)
    d.ellipse([cx - r * 0.5, cy - r * 1.25, cx + r * 1.4, cy + r * 0.65], fill=bg)
for row, y in enumerate(range(60, 1000, 82)):
    for x in range(64, 1024, 128):
        xx = x + (32 if row % 2 else -32); bg = P if (xx // 128) % 2 == 0 else Q
        if (row + x // 128) % 2: star(xx, y, 20)
        else: moon(xx, y, 16, bg)
        d.ellipse([xx + 40 - 4, y + 41 - 4, xx + 40 + 4, y + 41 + 4], fill=GOLDC)   # small dots between motifs
for k in range(8):   # gold pinstripes with ink edges along every stripe border
    x = k * 128; d.rectangle([x - 7, 0, x + 7, 1024], fill=INK); d.rectangle([x - 3, 0, x + 3, 1024], fill=GOLDC)
    for y in range(20, 1024, 40): d.ellipse([x + 52, y - 3, x + 58, y + 3], fill=hx('#E2A01A')) if k % 2 else None
for (y0, y1) in [(0, 70), (954, 1024)]:   # meander bands top/bottom
    d.rectangle([0, y0, 1024, y1], fill=hx('#2E0A5A')); d.rectangle([0, y0, 1024, y0 + 7], fill=GOLDC); d.rectangle([0, y1 - 7, 1024, y1], fill=GOLDC)
    s = 42; yc = (y0 + y1) / 2; x = 0
    while x < 1024:
        pts = [(x, yc + s / 2), (x, yc - s / 2), (x + s, yc - s / 2), (x + s, yc + s * 0.15), (x + s * 0.45, yc + s * 0.15), (x + s * 0.45, yc - s * 0.1)]
        d.line(pts, fill=GOLDC, width=6); d.line([(x, yc + s / 2), (x + s * 1.3, yc + s / 2)], fill=GOLDC, width=6); x += s * 1.3
im.filter(ImageFilter.GaussianBlur(0.6)).convert('RGB').save(os.path.join(D, 'tent.png'))
