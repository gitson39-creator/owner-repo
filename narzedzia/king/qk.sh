#!/bin/bash
# KRESKÓWKA render queue: [wait for tag in file] -> frames (3 workers, repeat until complete) -> tails -> finish.py
# usage: qk.sh <filmdir> <TAG> <OUTNAME> [waitfile waittag]
D=$1; TAG=$2; OUT=$3; cd "$D"; export EGL_PLATFORM=surfaceless; mkdir -p work frames
B=/tmp/claude-0/-home-user-owner-repo/3c88b56e-3afe-5f26-aa10-b67078d5c087/scratchpad/rb/blender-4.2.23-linux-x64/blender
if [ -n "$4" ]; then while ! grep -q "$5" "$4" 2>/dev/null; do sleep 60; done; fi
bash mk.sh
NW=${NW:-3}
N=$(python3 -c "import subprocess,math;d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','vo.wav'],capture_output=True,text=True).stdout);print(math.ceil((d+0.35)*30))")
echo "$(date +%T) $TAG start N=$N" >> work/q.out
for k in $(seq 1 6); do
  R=$(python3 -c "
import os
m=[f for f in range($N) if not os.path.exists('frames/f%04d.jpg'%f)]
if m:
  n=len(m); print(' '.join(f'{m[n*w//$NW]}-{m[n*(w+1)//$NW-1]}' for w in range($NW) if n*w//$NW < n*(w+1)//$NW))")
  echo "$(date +%T) $TAG pass $k ranges: $R" >> work/q.out
  [ -z "$R" ] && break
  w=0; for rg in $R; do mkdir -p frames/_tmp$w; find frames/_tmp$w -type f -delete
    WID=$w $B -b --factory-startup --python build.py -- frames $PWD/frames $rg >> work/q$w.log 2>&1 &
    w=$((w+1)); done; wait
done
NS=$(python3 -c "import json;print(len(json.load(open('frames/_shots.json'))))")
for k in 1 2; do
  a=1; w=0; step=$(( (NS + NW - 1) / NW ))
  while [ $a -lt $NS ]; do b=$((a + step - 1)); WID=t$w $B -b --factory-startup --python build.py -- tails $PWD/frames $a-$b >> work/t$w.log 2>&1 & a=$((b + 1)); w=$((w+1)); done; wait
done
echo "$(date +%T) $TAG RENDER DONE $(ls frames | grep -c '^f') tails $(ls frames/tails | wc -l)" >> work/q.out
OUTNAME=$OUT nice python3 ../common/${FIN:-finish.py} . >> work/finish.out 2>&1
echo "$(date +%T) $TAG FINISH DONE" >> work/q.out
