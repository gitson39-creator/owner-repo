# KING-style finish (captions/levels calibrated on 'The Invincible King'): frames (+tails) -> crossfades, captions, 1080x1920, grade; audio = voice + music + SFX; master -14 LUFS
# usage: finish.py <filmdir>   (filmdir has: frames/, frames/tails/, frames/_shots.json, vo.wav, words.json, music.wav, sfx.json, out name)
import sys, os, json, math, subprocess, numpy as np, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = sys.argv[1]; FR = os.path.join(D, 'frames'); FPS = 30; XF = int(os.environ.get('XF', '5'))
AO = os.environ.get('AUDIO_ONLY') == '1'
SH = [] if AO else json.load(open(os.path.join(FR, '_shots.json'))); W = json.load(open(os.path.join(D, 'words.json')))
VO = os.path.join(D, 'vo.wav')
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', VO], capture_output=True, text=True).stdout) + 0.35
N = int(math.ceil(dur * FPS)); N = min(N, int(os.environ.get('MAXF', N))); OUTW, OUTH = 1080, 1920
NOCUT = set(json.load(open(os.path.join(D, 'hardcuts.json')))) if os.path.exists(os.path.join(D, 'hardcuts.json')) else set()
starts = {math.ceil(s['t'] * FPS): s['name'] for s in SH[1:]}
# ---------------- captions: 1-2 words, white, black outline, ~70% height
FONT = ImageFont.truetype('/root/.fonts/Montserrat-ExtraBold.ttf', 76)
groups = []; i = 0
while i < len(W):
    w1 = W[i][0].strip(); g = [w1]; t0 = W[i][1]; j = i + 1
    if j < len(W) and len(w1) + len(W[j][0].strip()) <= 12 and not re.search(r'[.,!?]$', w1) and W[j][1] - W[i][2] < 0.15:
        g.append(W[j][0].strip()); j += 1
    groups.append((t0, ' '.join(g))); i = j
def cap_at(t):
    cur = None
    for (t0, txt) in groups:
        if t0 - 0.09 <= t: cur = txt
        else: break
    if cur and t > W[-1][2] + 0.25: return None
    return cur
CAPC = {}
def cap_img(txt):
    if txt in CAPC: return CAPC[txt]
    d = ImageDraw.Draw(Image.new('RGBA', (10, 10))); tw = d.textlength(txt, font=FONT)
    im = Image.new('RGBA', (int(tw) + 40, 120), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.text((20, 10), txt, font=FONT, fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(10, 8, 10, 255))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((23, 14), txt, font=FONT, fill=(0, 0, 0, 150), stroke_width=5, stroke_fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(4)); sh.alpha_composite(im); CAPC[txt] = sh; return sh
# ---------------- grade (in numpy): gentle warmth + saturation + contrast, like the reference
def grade(im):
    a = np.asarray(im).astype(np.float32) / 255.0
    g = a.mean(axis=2, keepdims=True); a = g + (a - g) * float(os.environ.get('SAT', '1.0'))
    if os.environ.get('LCON') == '1':
        P = float(os.environ.get('CPIV', '0.5')); BP = float(os.environ.get('BP', '0')); C = float(os.environ.get('CON', '1.05'))
        LM = float(os.environ.get('LMIX', '0')); L0 = np.clip((1 - LM) * (0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]) + LM * a.max(axis=2), 1e-4, None)[..., None]
        L1 = np.clip(((L0 - P) * C + P - BP) / (1 - BP), 0, None); a = np.clip(a, 0, None) * (L1 / L0)
        m = a.max(axis=2, keepdims=True); k = np.clip((m - 1) * float(os.environ.get('HWT', '0')), 0, 0.7); a = np.where(m > 1, a / np.maximum(m, 1e-6), a); a = a * (1 - k) + k
        a = a ** float(os.environ.get('GEXP', '1.0'))
    else:
        P = float(os.environ.get('CPIV', '0.5')); a = (a - P) * float(os.environ.get('CON', '1.05')) + P; BP = float(os.environ.get('BP', '0')); a = (a - BP) / (1 - BP)
        a = np.clip(a, 0, 1) ** float(os.environ.get('GEXP', '1.0'))
    a[..., 0] *= float(os.environ.get('RMUL', '1.02')); a[..., 2] *= 0.985
    VG = float(os.environ.get('VIG', '0'))
    if VG:
        hh, ww = a.shape[:2]; yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32); rr = ((xx / ww - 0.5) ** 2 + (yy / hh - 0.45) ** 2) / 0.5
        a = a * (1 - VG * np.clip(rr, 0, 1) ** 1.5)[..., None]
    # round 3 (k12): split tone like the reference - purple shadows, gold highlights
    ps, hs = float(os.environ.get('PSH', '0')), float(os.environ.get('HSH', '0'))
    if ps or hs:
        a = np.clip(a, 0, 1); L = (0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2])[..., None]
        w = np.clip((0.45 - L) / 0.45, 0, 1) * ps; a = a * (1 - w) + L * np.array([1.05, 0.55, 1.45]) * w
        w = np.clip((L - 0.40) / 0.45, 0, 1) * hs; a = a * (1 - w) + np.clip(L * np.array([1.22, 0.98, 0.5]), 0, 1) * w
    HD = float(os.environ.get('HDS', '0'))
    if HD:
        a = np.clip(a, 0, 1); Lh = (0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2])[..., None]
        w = np.clip((Lh - float(os.environ.get('HDT', '0.55'))) / 0.35, 0, 1) ** 1.5 * HD; a = a * (1 - w) + w
    return Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))
_FC = {}
def raw(f):
    f = max(0, min(f, N - 1))
    if f in _FC: return _FC[f]
    p = os.path.join(FR, 'f%04d.jpg' % f)
    a = np.asarray(Image.open(p).convert('RGB')).astype(np.float32) if os.path.exists(p) else None
    if len(_FC) > 8: _FC.pop(min(_FC))
    _FC[f] = a; return a
MB = float(os.environ.get('MB', '1.0'))
def mblur(f, im):
    # post motion blur on fast camera moves (the reference smears every whip): blend with neighbours inside the same shot
    if MB <= 0 or any(f - 1 < b <= f + 1 for b in starts): return im
    a, p0, p1 = np.asarray(im).astype(np.float32), raw(f - 1), raw(f + 1)
    if p0 is None or p1 is None or p0.shape != a.shape or p1.shape != a.shape: return im
    d = float(np.mean(np.abs(p1[::8, ::8] - p0[::8, ::8]))) / 255.0
    k = min(1.0, max(0.0, (d - 0.035) / 0.07)) * MB
    if k <= 0: return im
    o = a * (1 - 0.5 * k) + (p0 + p1) * 0.25 * k
    return Image.fromarray(np.clip(o + 0.5, 0, 255).astype(np.uint8))
BLOOM = float(os.environ.get('BLOOM', '0.0'))
def bloom(im):
    # round 2: glow around fire, candles, orb, moon, sun (the reference blooms every practical light)
    if BLOOM <= 0: return im
    a = np.asarray(im).astype(np.float32) / 255.0
    l = a.max(axis=2, keepdims=True); m = np.clip((l - 0.78) / 0.22, 0, 1) * a
    bi = Image.fromarray((m * 255).astype(np.uint8)); w = im.width
    g = (np.asarray(bi.filter(ImageFilter.GaussianBlur(w * 0.012))).astype(np.float32) * 0.5 + np.asarray(bi.filter(ImageFilter.GaussianBlur(w * 0.04))).astype(np.float32) * 0.5) / 255.0
    o = 1 - (1 - a) * (1 - np.clip(g * BLOOM, 0, 1))      # screen blend
    return Image.fromarray((np.clip(o, 0, 1) * 255 + 0.5).astype(np.uint8))
def frame(f):
    p = os.path.join(FR, 'f%04d.jpg' % min(f, N - 1))
    if not os.path.exists(p):
        k = f
        while k > 0 and not os.path.exists(os.path.join(FR, 'f%04d.jpg' % k)): k -= 1
        p = os.path.join(FR, 'f%04d.jpg' % k)
    im = bloom(mblur(f, Image.open(p).convert('RGB')))
    # crossfade with previous shot's tail
    for b, name in starts.items():
        if b <= f < b + XF and name not in NOCUT:
            tp = os.path.join(FR, 'tails', 'f%04d.jpg' % f)
            if os.path.exists(tp): im = Image.blend(Image.open(tp).convert('RGB'), im, (f - b + 1) / (XF + 1))
    return im
if not AO:
  enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OUTW}x{OUTH}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', os.path.join(D, 'video_noaudio.mp4')], stdin=subprocess.PIPE)
  for f in range(N):
    im = frame(f).resize((OUTW, OUTH), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=float(os.environ.get('UR', '1.2')), percent=int(os.environ.get('UP', '60')), threshold=2))
    im = grade(im).convert('RGBA'); c = cap_at(f / FPS)
    if c:
        ci = cap_img(c); im.alpha_composite(ci, ((OUTW - ci.width) // 2, int(OUTH * 0.708) - ci.height // 2))
    enc.stdin.write(im.convert('RGB').tobytes())
  enc.stdin.close(); enc.wait()
# ---------------- audio
SR = 44100
def load(p, gain_db=0.0, rate=1.0):
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
    return a * 10 ** (gain_db / 20)
L = int(dur * SR); vo = np.zeros(L); v = load(VO); vo[:min(L, len(v))] = v[:L]
def rms(x): return float(np.sqrt(np.mean(x ** 2)) + 1e-12)
vr = rms(vo[vo != 0]) if np.any(vo) else 0.1
mus = np.zeros(L); m = load(os.path.join(D, 'music.wav')); mus[:min(L, len(m))] = m[:L]
mus *= vr / rms(mus) * 10 ** (-25 / 20)          # music 25 dB under the voice (measured on the reference)
fx = np.zeros(L)
SFXD = '/tmp/claude-0/-home-user-owner-repo/3c88b56e-3afe-5f26-aa10-b67078d5c087/scratchpad/snd4/sfx/'
for e in json.load(open(os.path.join(D, 'sfx.json'))):
    a = load(SFXD + 's%s.mp3' % e['id'])
    if len(a) < 100: print('WARNING missing/empty sfx', e['id']); continue
    if e.get('skip'): a = a[int(e['skip'] * SR):]
    if e.get('len'): a = a[:int(e['len'] * SR)]
    fd = int(min(len(a) // 3, e.get('fade', 0.25) * SR)); a[-fd:] *= np.linspace(1, 0, fd) if fd > 0 else 1
    fi = int(0.01 * SR); a[:fi] *= np.linspace(0, 1, fi)
    a *= vr / (rms(a) + 1e-9) * 10 ** (e['db'] / 20)   # level relative to the voice
    i = int(e['t'] * SR)
    if i < L: n = min(len(a), L - i); fx[i:i + n] += a[:n]
# sidechain ducking: SFX peaks never closer than DUCK dB to the voice envelope while the voice speaks
def env(x, ms):
    k = int(SR * ms / 1000); c = np.cumsum(np.concatenate([[0], x ** 2]))
    e = np.sqrt(np.maximum(0, (c[k:] - c[:-k]) / k)); return np.concatenate([np.full(k // 2, e[0]), e, np.full(len(x) - len(e) - k // 2, e[-1])])
ve = env(vo, 120); fe = env(fx, 50); lim = ve * 10 ** (float(os.environ.get('DUCK', '-7')) / 20)
g = np.where((ve > vr * 0.2) & (fe > lim), lim / (fe + 1e-9), 1.0)
gs = np.convolve(g, np.ones(int(0.06 * SR)) / int(0.06 * SR), mode='same')
fx = fx * np.minimum(1.0, gs)
mixa = vo + mus + fx
tmp = os.path.join(D, 'mix_raw.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', tmp], input=mixa.astype(np.float32).tobytes(), check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-14:TP=-1.5:LRA=5', '-ar', '48000', '-ac', '2', os.path.join(D, 'mix.wav')], check=True)
if AO: print('AUDIO ONLY done'); sys.exit(0)
out = os.path.join(D, os.environ.get('OUTNAME', 'film.mp4'))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(D, 'video_noaudio.mp4'), '-i', os.path.join(D, 'mix.wav'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
print('FINISHED', out, N, 'frames')
