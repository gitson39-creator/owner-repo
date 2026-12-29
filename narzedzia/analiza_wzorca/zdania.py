#!/usr/bin/env python3
"""Zdanie po zdaniu: dla kazdego zdania narracji 5 kadrow (poczatek..koniec wraz z cisza po nim) i tekst pod spodem.
Uzycie: zdania.py film.mkv slowa.json katalog_wyjsciowy
Wynik: katalog/zNN.jpg (8 zdan na arkusz) + katalog/zdania.json [[start,koniec,nastepny,tekst]...]"""
import sys, json, re, subprocess, os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
film, slowa, out = sys.argv[1:4]
os.makedirs(out + '/k', exist_ok=True)
W = json.load(open(slowa))
z = []; b = []
for w in W:
    b.append(w)
    if re.search(r'[.?!]["\']?$', w[0].strip()) and not re.search(r'\b(Mr|Dr|St)\.$', w[0].strip()):
        z.append([b[0][1], b[-1][2], ' '.join(x[0].strip() for x in b)]); b = []
if b: z.append([b[0][1], b[-1][2], ' '.join(x[0].strip() for x in b)])
Z = [[a, k, (z[i + 1][0] if i + 1 < len(z) else k + 6), t] for i, (a, k, t) in enumerate(z)]
json.dump(Z, open(out + '/zdania.json', 'w'), ensure_ascii=False, indent=0)
N = 5; KW, KH = 456, 256
def kadr(a):
    i, j, t = a; p = f'{out}/k/{i:03d}_{j}.jpg'
    if not os.path.exists(p):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', film, '-frames:v', '1', '-vf', f'scale={KW}:{KH}', '-q:v', '3', p])
zad = [(i, j, a + (n - a) * (j + .15) / N) for i, (a, k, n, t) in enumerate(Z) for j in range(N)]
with ThreadPoolExecutor(4) as ex: list(ex.map(kadr, zad))
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 19)
NA = 7
for s in range(0, len(Z), NA):
    im = Image.new('RGB', (KW * N, (KH + 34) * NA), (15, 15, 15)); d = ImageDraw.Draw(im)
    for r, i in enumerate(range(s, min(s + NA, len(Z)))):
        a, k, n, t = Z[i]; y = r * (KH + 34)
        for j in range(N):
            p = f'{out}/k/{i:03d}_{j}.jpg'
            if os.path.exists(p): im.paste(Image.open(p), (j * KW, y))
        d.text((6, y + KH + 6), f'#{i+1} {int(a//60)}:{a%60:04.1f} (cisza {n-k:.1f}) {t}'[:205], font=F, fill=(255, 235, 120))
    im.save(f'{out}/z{s//NA+1:02d}.jpg', quality=84)
print(len(Z), 'zdan,', (len(Z) + NA - 1) // NA, 'arkuszy')
