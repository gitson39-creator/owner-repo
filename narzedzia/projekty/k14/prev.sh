#!/bin/bash
# low-res motion preview of the whole film (every 2nd frame), 3 workers -> st/prev
cd "$(dirname "$0")"; source ../ss/env.sh; export EGL_PLATFORM=surfaceless; bash mk.sh
O=$PWD/st/prev; mkdir -p $O; N=$(python3 -c "import json,math;W=json.load(open('words.json'));print(math.ceil((W[-1][2]+0.35)*30))"); s=$(( (N + 2) / 3 ))
for w in 0 1 2; do a=$((w*s)); b=$(( (w+1)*s - 1 )); WID=$w FSTEP=2 RESX=252 SAMPLES=2 SIMP=0 nice $BL -b --factory-startup --python build.py -- frames $O $a-$b > $O/w$w.log 2>&1 & done; wait
echo PREVDONE >> $O/w0.log
