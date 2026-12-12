#!/bin/bash
# Render zakresów klatek filmu Roblox <FILM> (ct|bn) i spakowanie do <FILM>_frames/<FILM>_chunk_<TAG>_*.tar. Z katalogu repo:
#   bash render_pack/run_ranges.sh bn <TAG> "0-919"
set -e
S=/tmp/claude-0/-home-user-owner-repo/3c88b56e-3afe-5f26-aa10-b67078d5c087/scratchpad
R=$(cd "$(dirname "$0")/.." && pwd); F=$1; TAG=$2; RANGES=$3
tar -xJf $R/render_pack/${F}_pack.tar.xz -P
mkdir -p $S/rb; if [ ! -x $S/rb/blender-4.2.23-linux-x64/blender ]; then
  (cd $S/rb && curl -fsSL -o b.tar.xz https://download.blender.org/release/Blender4.2/blender-4.2.23-linux-x64.tar.xz && tar -xJf b.tar.xz && rm b.tar.xz); fi
ldconfig -p | grep -q libEGL.so.1 || (apt-get install -y -q libegl1 libegl-mesa0 libgbm1 libgl1 libgl1-mesa-dri libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 libsm6 >/dev/null 2>&1 || true)
python3 -c "import numpy, PIL" 2>/dev/null || pip install -q numpy pillow
cd $S/$F; export EGL_PLATFORM=surfaceless; mkdir -p frames work
want() { python3 -c "
import os,sys
fs=[f for r in sys.argv[1].split() for f in range(int(r.split('-')[0]),int(r.split('-')[1])+1)]
print('\n'.join(str(f) for f in fs))" "$RANGES"; }
NW=${NW:-3}
for RG in $RANGES; do A=${RG%-*}; B=${RG#*-}
for pass in 1 2 3; do
  M=$(python3 -c "
import os
m=[f for f in range($A,$B+1) if not os.path.exists('frames/f%04d.jpg'%f)]
nw=$NW
if m:
  n=len(m); print(' '.join(f'{m[n*w//nw]}-{m[n*(w+1)//nw-1]}' for w in range(nw) if n*w//nw < n*(w+1)//nw))")
  [ -z "$M" ] && break
  w=0; for rg in $M; do mkdir -p frames/_tmp$w; find frames/_tmp$w -type f -delete
    WID=$w RESUME=1 RESX=900 SSTEPS=2 SAMPLES=6 SRES=0.5 ../rb/blender-4.2.23-linux-x64/blender -b --factory-startup --python build.py -- frames $PWD/frames $rg >> work/p$w.log 2>&1 &
    w=$((w+1)); done; wait
done
done
want | while read f; do p=$(printf 'f%04d.jpg' $f); [ -f frames/$p ] && echo $p; done > work/mine_$TAG.txt
split -l 300 -d work/mine_$TAG.txt work/chunk_${TAG}_
cd $R; mkdir -p ${F}_frames
for c in $S/$F/work/chunk_${TAG}_*; do tar -cf ${F}_frames/${F}_$(basename $c).tar -C $S/$F/frames -T $c; done
ls -la ${F}_frames
