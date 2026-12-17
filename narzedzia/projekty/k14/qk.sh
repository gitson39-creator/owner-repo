#!/bin/bash
# k13 chain: [wait for ss render] -> stills check set -> frames (3 workers, repeat until complete) -> tails -> finish_king (v12 grade) -> einstein_brain.mp4
cd "$(dirname "$0")"; source ../ss/env.sh; export EGL_PLATFORM=surfaceless MATTE=0 FILLK=2 KEYK=1.3; mkdir -p work frames
[ -n "$WAITF" ] && while ! grep -q "RENDER DONE" "$WAITF" 2>/dev/null; do sleep 30; done
bash mk.sh
if [ -z "$NOSTILLS" ]; then echo "$(date +%T) stills" >> work/q.out; RESX=360 bash stills.sh "" 0.3,0.75 st/r1; echo "$(date +%T) STILLS DONE" >> work/q.out; fi
[ -n "$STOPAFTERSTILLS" ] && exit 0
NW=${NW:-3}
N=$(python3 -c "import subprocess,math;d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','vo.wav'],capture_output=True,text=True).stdout);print(math.ceil((d+0.35)*30))")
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
OUTNAME=einstein_brain.mp4 BP=0.05 LMIX=0.3 LCON=1 RMUL=1.06 SAT=1.9 CON=1.3 CPIV=0.3 VIG=0.6 GEXP=0.77 MB=0.25 BLOOM=0.5 UR=1.6 UP=200 PSH=0.82 HSH=0.85 nice python3 finish_king.py . >> work/finish.out 2>&1
echo "$(date +%T) FINISH DONE" >> work/q.out
