# Painted clothing textures for KING-style lathe torsos (u around the body, front = u 0.75; v bottom->top)
# usage: python3 cloth.py out.png '{"base":"#F4EFE2","trim":"#6C117F","trim2":"#E2A01A","sash":true,"hem":0.12,"neck":0.08,"pattern":"meander"}'
import sys, json, math, random
from PIL import Image, ImageDraw, ImageFilter
W, H = 1024, 1024
def hx(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def shade(c, k): return tuple(max(0, min(255, int(x * k))) for x in c[:3]) + (255,)

def make(st, out):
    base = hx(st.get('base', '#F4EFE2')); trim = hx(st.get('trim', '#6C117F')); t2 = hx(st.get('trim2', '#E2A01A'))
    im = Image.new('RGBA', (W, H), base); d = ImageDraw.Draw(im); rnd = random.Random(st.get('seed', 3))
    # soft painted variation + vertical fold lines
    for i in range(int(st.get('folds', 14))):
        x = rnd.uniform(0, W); w = rnd.uniform(3, 7)
        d.line([(x, H * 0.02), (x + rnd.uniform(-30, 30), H * rnd.uniform(0.45, 0.85))], fill=shade(base, 0.86), width=int(w))
    if st.get('stripes'):
        n = int(st['stripes']); sw = W / n
        for k in range(n):
            if k % 2: d.rectangle([k * sw, 0, (k + 1) * sw, H], fill=hx(st.get('stripe_col', '#FFFFFF')))
    if st.get('dots'):
        for y in range(0, H, 70):
            for x in range(0, W, 70): d.ellipse([x + (35 if (y // 70) % 2 else 0), y, x + 18 + (35 if (y // 70) % 2 else 0), y + 18], fill=hx(st['dots']))
    hem = st.get('hem', 0.12); neck = st.get('neck', 0.08)
    def band(y0, y1, pat):
        d.rectangle([0, y0, W, y1], fill=trim); hh = y1 - y0
        d.rectangle([0, y0, W, y0 + hh * 0.14], fill=t2); d.rectangle([0, y1 - hh * 0.14, W, y1], fill=t2)
        if pat == 'meander':
            s = hh * 0.5; yc = (y0 + y1) / 2; x = 0; lw = max(3, int(hh * 0.09))
            while x < W:
                pts = [(x, yc + s / 2), (x, yc - s / 2), (x + s, yc - s / 2), (x + s, yc + s * 0.15), (x + s * 0.45, yc + s * 0.15), (x + s * 0.45, yc - s * 0.1)]
                d.line(pts, fill=t2, width=lw); d.line([(x, yc + s / 2), (x + s * 1.3, yc + s / 2)], fill=t2, width=lw); x += s * 1.3
        elif pat == 'dots':
            yc = (y0 + y1) / 2; r = hh * 0.16
            for x in range(0, W, int(hh * 0.6)): d.ellipse([x - r, yc - r, x + r, yc + r], fill=t2)
        elif pat == 'zigzag':
            yc = (y0 + y1) / 2; a = hh * 0.22; pts = []
            for i, x in enumerate(range(0, W + 40, int(hh * 0.4))): pts.append((x, yc + (a if i % 2 else -a)))
            d.line(pts, fill=t2, width=max(3, int(hh * 0.08)))
    if hem > 0: band(H * (1 - hem), H, st.get('pattern', 'meander'))
    if neck > 0: band(0, H * neck, 'dots')
    if st.get('belt'):
        y = H * (1 - st['belt']); d.rectangle([0, y - H * 0.025, W, y + H * 0.025], fill=hx(st.get('belt_col', '#7A4A2A')))
        d.rectangle([W * 0.75 - 28, y - 30, W * 0.75 + 28, y + 30], fill=t2)
    if st.get('sash'):      # diagonal sash across the front (shoulder L -> hip R)
        sc = hx(st.get('sash_col', st.get('trim', '#6C117F'))); bw = 70
        for k in range(-1, 2):
            pts = [(W * 0.75 - 260 + k * W, H * 0.15), (W * 0.75 + 260 + k * W, H * 0.75)]
            d.line(pts, fill=sc, width=bw); d.line([(p[0], p[1] - bw * 0.42) for p in pts], fill=t2, width=10)
            d.line([(p[0], p[1] + bw * 0.42) for p in pts], fill=t2, width=10)
    if st.get('emblem'):    # round emblem on the chest
        cx, cy, r = W * 0.75, H * 0.36, 70
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=t2, outline=shade(t2, 0.6), width=8)
        d.ellipse([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55], fill=trim)
    im = im.filter(ImageFilter.GaussianBlur(1.2))
    im.convert('RGB').save(out)   # image top row = v 1 = neck

if __name__ == '__main__':
    make(json.loads(sys.argv[2]), sys.argv[1])
