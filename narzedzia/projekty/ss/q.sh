#!/bin/bash
# render all 3D frames with NW workers (contiguous ranges, static-frame dedup inside each), repeat until complete; then UI frames
D=$(dirname "$0"); cd "$D"; export EGL_PLATFORM=surfaceless
bash mk.sh; source env.sh; mkdir -p frames
# listing photo (sleeping Max) for the UI shots + fresh _shots.json
if [ ! -f st/photo_max.jpg ]; then
  ONLY=4 SFRAC=0.5 RESX=720 $BL -b --factory-startup --python build.py -- stills $PWD/st/photo > work/photo.log 2>&1
  python3 -c "
from PIL import Image; import glob
im=Image.open(sorted(glob.glob('st/photo/shot_04*.jpg'))[0]); w,h=im.size; im.crop((0,int(h*0.18),w,int(h*0.18)+w)).save('st/photo_max.jpg',quality=92)"
  cp st/photo/_shots.json st/_shots.json
fi
NW=${NW:-3}
N=$(python3 -c "import json,math;print(math.ceil(json.load(open('work/timing.json'))['end']*30))")
for k in $(seq 1 5); do
  python3 mkui.py st/_shots.json frames 720 >> work/q.out
  R=$(python3 -c "
import os
m=[f for f in range($N) if not os.path.exists('frames/f%04d.jpg'%f)]
if m:
  n=len(m); print(' '.join(f'{m[n*w//$NW]}-{m[n*(w+1)//$NW-1]}' for w in range($NW) if n*w//$NW < n*(w+1)//$NW))")
  echo "$(date +%T) pass $k ranges: $R" >> work/q.out
  [ -z "$R" ] && break
  w=0; for rg in $R; do mkdir -p frames/_tmp$w; find frames/_tmp$w -type f -delete
    WID=$w RESUME=1 RESX=720 SAMPLES=${QSAMP:-8} $BL -b --factory-startup --python build.py -- frames $PWD/frames $rg > work/q$w.log 2>&1 &
    w=$((w+1)); done; wait
done
echo "$(date +%T) RENDER DONE $(ls frames | grep -c '^f')" >> work/q.out
