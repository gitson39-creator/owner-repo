#!/bin/bash
# pełny render odcinkami po 60 s: klatki -> odcinek x264 crf 8 -> kasowanie klatek
S=$1; mkdir -p $S/seg; D=$(python3 -c "import json,math;print(math.ceil(json.load(open('times.json'))['dur']/60))")
for ((i=0;i<D;i++)); do n=$(printf %02d $i); [ -s $S/seg/$n.mp4 ] && continue; [ -d $S/kl ] && rm -r $S/kl
 node render.js $S/kl $((i*60)):$((i*60+60)):30 4 || exit 1
 ffmpeg -v error -y -framerate 30 -start_number $((i*1800)) -i $S/kl/f%05d.jpg -vf "scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=limited,format=yuv420p" -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:v libx264 -preset veryfast -crf 12 $S/seg/$n.tmp.mp4 && mv $S/seg/$n.tmp.mp4 $S/seg/$n.mp4; echo "$n $(date +%T)"; done; [ -d $S/kl ] && rm -r $S/kl; echo GOTOWE
