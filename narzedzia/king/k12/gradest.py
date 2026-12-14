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
    a = (a - 0.5) * CON + 0.5; a = np.clip(a, 0, 1) ** GEXP; a[..., 0] *= 1.02; a[..., 2] *= 0.985
    return Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))
os.makedirs(sys.argv[2], exist_ok=True)
for f in sorted(glob.glob(sys.argv[1])):
    im = bloom(Image.open(f).convert('RGB')).resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
    grade(im).save(os.path.join(sys.argv[2], os.path.basename(f)), quality=90)
