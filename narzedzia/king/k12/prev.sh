#!/bin/bash
# low-res motion preview of the whole film (every 2nd frame), 3 workers
cd "$(dirname "$0")"; export EGL_PLATFORM=surfaceless
B=/tmp/claude-0/-home-user-owner-repo/3c88b56e-3afe-5f26-aa10-b67078d5c087/scratchpad/rb/blender-4.2.23-linux-x64/blender
mkdir -p prev; N=2180; s=$(( (N + 2) / 3 ))
for w in 0 1 2; do a=$((w*s)); b=$(( (w+1)*s - 1 )); WID=$w FSTEP=2 RESX=252 SAMPLES=2 SIMP=0 nice $B -b --factory-startup --python build.py -- frames $PWD/prev $a-$b > prev/w$w.log 2>&1 & done; wait
echo PREVDONE >> prev/w0.log
