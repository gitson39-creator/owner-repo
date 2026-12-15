# grade stills like finish_king (bloom, unsharp, SAT/CON/GEXP) for metric checks: gradest.py <in_glob> <outdir>
import sys, os, glob, numpy as np
sys.argv_ = sys.argv; os.environ.setdefault('BLOOM', '0.6')
from PIL import Image, ImageFilter
SAT, CON, GEXP, BLOOM = [float(os.environ.get(k, v)) for k, v in (('SAT', '1.3'), ('CON', '1.06'), ('GEXP', '1.18'), ('BLOOM', '0.6'))]
def bloom(im):
    a = np.asarray(im).astype(np.float32) / 255.0
    l = a.max(axis=2, keepdims=True); m = np.clip((l - 0.78) / 0.22, 0, 1) * a
    bi = Image.fromarray((m * 255).astype(np.uint8)); w = im.width
    g = (np.asarray(bi.filter(ImageFilter.GaussianBlur(w * 0.012))).astype(np.float32) * 0.5 + np.asarray(bi.filter(ImageFilter.GaussianBlur(w * 0.04))).astype(np.float32) * 0.5) / 255.0
    o = 1 - (1 - a) * (1 - np.clip(g * BLOOM, 0, 1)); return Image.fromarray((np.clip(o, 0, 1) * 255 + 0.5).astype(np.uint8))
def grade(im):
    a = np.asarray(im).astype(np.float32) / 255.0
    g = a.mean(axis=2, keepdims=True); a = g + (a - g) * SAT
    if os.environ.get('LCON') == '1':
        P = float(os.environ.get('CPIV', '0.5')); BP = float(os.environ.get('BP', '0')); C = float(os.environ.get('CON', '1.05'))
        LM = float(os.environ.get('LMIX', '0')); L0 = np.clip((1 - LM) * (0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]) + LM * a.max(axis=2), 1e-4, None)[..., None]
        L1 = np.clip(((L0 - P) * C + P - BP) / (1 - BP), 0, None); a = np.clip(a, 0, None) * (L1 / L0)
        m = a.max(axis=2, keepdims=True); k = np.clip((m - 1) * float(os.environ.get('HWT', '0')), 0, 0.7); a = np.where(m > 1, a / np.maximum(m, 1e-6), a); a = a * (1 - k) + k
        a = a ** float(os.environ.get('GEXP', '1.0'))
    else:
        P = float(os.environ.get('CPIV', '0.5')); a = (a - P) * CON + P; BP = float(os.environ.get('BP', '0')); a = (a - BP) / (1 - BP); a = np.clip(a, 0, 1) ** GEXP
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
os.makedirs(sys.argv[2], exist_ok=True)
for f in sorted(glob.glob(sys.argv[1])):
    im = bloom(Image.open(f).convert('RGB')).resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=float(os.environ.get('UR','1.2')), percent=int(os.environ.get('UP','60')), threshold=2))
    grade(im).save(os.path.join(sys.argv[2], os.path.basename(f)), quality=90)
