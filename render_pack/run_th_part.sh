#!/bin/bash
# Render części klatek TOASTER HEAD (Roblox) i wypchnięcie ich paczkami. Uruchom z katalogu repo:
#   bash render_pack/run_th_part.sh 1230 1865
# Wymaga Blendera w $S/rb (jest po run_eiffel.sh / run_kr67.sh).
set -e
S=/tmp/claude-0/-home-user-owner-repo/3c88b56e-3afe-5f26-aa10-b67078d5c087/scratchpad
R=$(cd "$(dirname "$0")/.." && pwd); A=$1; B=$2
tar -xJf $R/render_pack/th_pack.tar.xz -P
cd $S/th; export EGL_PLATFORM=surfaceless; mkdir -p frames work
for pass in 1 2 3; do
  M=$(python3 -c "
import os
m=[f for f in range($A,$B+1) if not os.path.exists('frames/f%04d.jpg'%f)]
if m: n=len(m); print(' '.join(f'{m[n*w//2]}-{m[n*(w+1)//2-1]}' for w in range(2) if n*w//2 < n*(w+1)//2))")
  [ -z "$M" ] && break
  w=0; for rg in $M; do mkdir -p frames/_tmp$w; find frames/_tmp$w -type f -delete
    WID=$w RESUME=1 RESX=900 SSTEPS=2 SAMPLES=6 SRES=0.5 ../rb/blender-4.2.23-linux-x64/blender -b --factory-startup --python build.py -- frames $PWD/frames $rg >> work/p$w.log 2>&1 &
    w=$((w+1)); done; wait
done
cd frames; ls f*.jpg | awk -v a=$A -v b=$B '{n=substr($0,2,4)+0; if(n>=a&&n<=b) print}' > ../work/mine.txt
split -l 350 -d ../work/mine.txt ../work/chunk_
cd $R; mkdir -p th_frames
for c in $S/th/work/chunk_*; do tar -cf th_frames/th_$(basename $c).tar -C $S/th/frames -T $c; done
ls -la th_frames
