# global camera motion per frame pair: pan (dx,dy as % width per second), zoom (%/s), roll (deg/s); cut detection
import cv2, numpy as np, sys, json
p = sys.argv[1]; FPS = 15
cap = cv2.VideoCapture(p); src = cap.get(cv2.CAP_PROP_FPS); step = max(1, round(src / FPS))
prev = None; out = []; i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    if i % step: i += 1; continue
    g = cv2.cvtColor(cv2.resize(fr, (270, 480)), cv2.COLOR_BGR2GRAY)[24:300]  # skip caption band
    if prev is not None:
        pts = cv2.goodFeaturesToTrack(prev, 300, 0.01, 6)
        rec = None
        if pts is not None and len(pts) > 20:
            nx, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, pts, None)
            a, b = pts[st[:, 0] == 1], nx[st[:, 0] == 1]
            if len(a) > 20:
                M, inl = cv2.estimateAffinePartial2D(a, b, ransacReprojThreshold=2.0)
                if M is not None and inl.mean() > 0.4:
                    s = np.hypot(M[0, 0], M[1, 0]); r = np.degrees(np.arctan2(M[1, 0], M[0, 0]))
                    rec = dict(t=i / src, dx=M[0, 2] / 270 * 100 * FPS, dy=M[1, 2] / 270 * 100 * FPS, zoom=(s - 1) * 100 * FPS, roll=r * FPS, inl=float(inl.mean()))
        diff = np.abs(g.astype(float) - prev.astype(float)).mean()
        out.append(rec if rec else dict(t=i / src, cut=True, diff=diff))
    prev = g; i += 1
json.dump(out, open(sys.argv[2], 'w'))
R = [o for o in out if 'dx' in o]
ax = np.array([abs(o['dx']) for o in R]); az = np.array([abs(o['zoom']) for o in R]); ar = np.array([abs(o['roll']) for o in R])
print(sys.argv[1].split('/')[-1], 'n', len(R), 'tracked of', len(out))
print('  |pan x| %%W/s  med %.1f  p75 %.1f  p90 %.1f   share >10: %.2f  >25: %.2f' % (np.median(ax), np.percentile(ax, 75), np.percentile(ax, 90), (ax > 10).mean(), (ax > 25).mean()))
print('  |zoom| %%/s    med %.1f  p75 %.1f  p90 %.1f   share >5: %.2f' % (np.median(az), np.percentile(az, 75), np.percentile(az, 90), (az > 5).mean()))
print('  |roll| deg/s  med %.1f  p75 %.1f  p90 %.1f   share >5: %.2f' % (np.median(ar), np.percentile(ar, 75), np.percentile(ar, 90), (ar > 5).mean()))
st = (ax < 3) & (az < 2) & (ar < 2); print('  near-static share %.2f' % st.mean())
