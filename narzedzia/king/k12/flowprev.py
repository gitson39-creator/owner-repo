# camera flow of the preview (frames every FSTEP), normalised to px/frame at 270 px width (reference: mean 6.55, median 5.0, p90 14.6)
import cv2, numpy as np, glob, json, sys, os
D = sys.argv[1]; step = int(sys.argv[2]) if len(sys.argv) > 2 else 2
fs = sorted(glob.glob(os.path.join(D, 'f*.jpg')))
SH = json.load(open(os.path.join(D, '_shots.json'))); cuts = [round(s['t'] * 30) for s in SH[1:]]
def rd(f):
    im = cv2.imread(f, 0); h, w = im.shape; return cv2.resize(im, (270, int(h * 270 / w)))
out = []; per = {}
prev = rd(fs[0]); pf = int(os.path.basename(fs[0])[1:5])
for f in fs[1:]:
    fi = int(os.path.basename(f)[1:5]); cur = rd(f)
    if fi - pf == step and not any(pf < c <= fi for c in cuts):
        fl = cv2.calcOpticalFlowFarneback(prev, cur, None, 0.5, 3, 15, 3, 5, 1.2, 0)
        m = float(np.linalg.norm(fl, axis=2).mean()) / step; out.append(m)
        sh = max([s['name'] for s in SH if s['t'] * 30 <= fi], default='s01'); per.setdefault(sh, []).append(m)
    prev, pf = cur, fi
a = np.array(out)
print('frames', len(a), 'mean %.2f median %.2f p90 %.2f  share>3: %.2f' % (a.mean(), np.median(a), np.percentile(a, 90), (a > 3).mean()))
print(' '.join('%s:%.1f' % (k, np.mean(v)) for k, v in sorted(per.items())))
