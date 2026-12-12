#!/bin/bash
# Render zakresów klatek kreskówki 3D (k8|k9) w osobnym kontenerze i spakowanie do <F>_frames/<F>_<TAG>_*.tar. Z katalogu repo:
#   bash render_pack/run_kr.sh k8 a "0-949"          (TAILS=1 dodatkowo renderuje ogony przejść do frames/tails)
set -e
S=/tmp/claude-0/-home-user-owner-repo/3c88b56e-3afe-5f26-aa10-b67078d5c087/scratchpad
R=$(cd "$(dirname "$0")/.." && pwd); F=$1; TAG=$2; RANGES=$3
tar -xJf $R/render_pack/${F}_pack.tar.xz -P
mkdir -p $S/rb; if [ ! -x $S/rb/blender-4.2.23-linux-x64/blender ]; then
  (cd $S/rb && curl -fsSL -o b.tar.xz https://download.blender.org/release/Blender4.2/blender-4.2.23-linux-x64.tar.xz && tar -xJf b.tar.xz && rm b.tar.xz); fi
ldconfig -p | grep -q libEGL.so.1 || (apt-get install -y -q libegl1 libegl-mesa0 libgbm1 libgl1 libgl1-mesa-dri libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 libsm6 >/dev/null 2>&1 || true)
python3 -c "import numpy, PIL" 2>/dev/null || pip install -q numpy pillow
B=$S/rb/blender-4.2.23-linux-x64/blender; D=$S/kr/$F; cd $D; export EGL_PLATFORM=surfaceless RESX=${RESX:-480} SAMPLES=${SAMPLES:-4}; mkdir -p frames work
NW=${NW:-3}
for pass in 1 2 3; do
  M=$(python3 -c "
import os,sys
m=[f for r in sys.argv[1].split() for f in range(int(r.split('-')[0]),int(r.split('-')[1])+1) if not os.path.exists('frames/f%04d.jpg'%f)]
n=len(m); W=int(sys.argv[2])
print(' '.join('%d-%d'%(m[n*w//W],m[n*(w+1)//W-1]) for w in range(W) if n*w//W < n*(w+1)//W))" "$RANGES" $NW)
  [ -z "$M" ] && break
  w=0; for RG in $M; do mkdir -p frames/_tmp$w; find frames/_tmp$w -type f -delete
    WID=$w RESUME=1 $B -b --factory-startup --python build.py -- frames $PWD/frames $RG >> work/r_${TAG}_$w.log 2>&1 &
    w=$((w+1)); done; wait
done
if [ "$TAILS" = "1" ]; then $B -b --factory-startup --python build.py -- tails $PWD/frames 1-999 >> work/r_$TAG.log 2>&1 || true; fi
python3 -c "
import sys
fs=[f for r in sys.argv[1].split() for f in range(int(r.split('-')[0]),int(r.split('-')[1])+1)]
import os
print('\n'.join('f%04d.jpg'%f for f in fs if os.path.exists('frames/f%04d.jpg'%f)))" "$RANGES" > work/mine_$TAG.txt
[ "$TAILS" = "1" ] && (cd frames && ls tails/*.jpg) >> work/mine_$TAG.txt
split -l 400 -d work/mine_$TAG.txt work/chunk_${TAG}_
cd $R; mkdir -p ${F}_frames
for c in $D/work/chunk_${TAG}_*; do tar -cf ${F}_frames/${F}_$(basename $c).tar -C $D/frames -T $c; done
ls -la ${F}_frames
