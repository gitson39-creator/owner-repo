#!/bin/bash
# an1 chain: frames (NW workers, resume) -> tails
cd "$(dirname "$0")"; source env.sh; mkdir -p work frames
bash mk.sh
NW=${NW:-3}
N=$(python3 -c "import subprocess,math;d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','vo.wav'],capture_output=True,text=True).stdout);print(math.ceil(d*30))")
echo "$(date +%T) start N=$N" >> work/q.out
for k in $(seq 1 6); do
  R=$(python3 -c "
import os
m=[f for f in range($N) if not os.path.exists('frames/f%04d.jpg'%f)]
if m:
  n=len(m); print(' '.join(f'{m[n*w//$NW]}-{m[n*(w+1)//$NW-1]}' for w in range($NW) if n*w//$NW < n*(w+1)//$NW))")
  echo "$(date +%T) pass $k ranges: $R" >> work/q.out
  [ -z "$R" ] && break
  w=0; for rg in $R; do mkdir -p frames/_tmp$w; find frames/_tmp$w -type f -delete
    WID=$w $BL -b --factory-startup --python build.py -- frames $PWD/frames $rg >> work/q$w.log 2>&1 &
    w=$((w+1)); done; wait
done
NS=$(python3 -c "import json;print(len(json.load(open('frames/_shots.json'))))")
for k in 1 2; do
  a=1; w=0; step=$(( (NS + NW - 1) / NW ))
  while [ $a -lt $NS ]; do b=$((a + step - 1)); WID=t$w $BL -b --factory-startup --python build.py -- tails $PWD/frames $a-$b >> work/t$w.log 2>&1 & a=$((b + 1)); w=$((w+1)); done; wait
done
echo "$(date +%T) RENDER DONE $(ls frames | grep -c '^f') tails $(ls frames/tails | wc -l)" >> work/q.out
