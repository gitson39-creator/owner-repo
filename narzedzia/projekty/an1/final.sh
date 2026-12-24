#!/bin/bash
cd "$(dirname "$0")"
while ! grep -q "RENDER DONE" work/q.out 2>/dev/null; do sleep 30; done
OUTNAME=temptation.mp4 SAT=1.15 CON=1.08 BLOOM=0.35 MB=0.2 VIG=0.25 UR=1.4 UP=110 XF=6 nice python3 finish.py . >> work/finish.out 2>&1
echo "$(date +%T) FINISH DONE" >> work/q.out
