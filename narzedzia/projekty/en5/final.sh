#!/bin/bash
# sklejenie odcinków + pasek napisów: HQ (crf 18) do wysyłki, kopia do repo 2-przebiegowo 850k
S=$1; for f in $S/seg/[0-9][0-9].mp4; do echo "file '$f'"; done > $S/seg/l.txt
T="-color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart"
ffmpeg -v error -y -f concat -safe 0 -i $S/seg/l.txt -vf "pad=1920:1280:0:200:color=0x14161c,ass=pod.ass" -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p $T $S/hq.mp4 || exit 1
for p in 1 2; do ffmpeg -v error -y -i $S/hq.mp4 -c:v libx264 -preset fast -b:v 850k -pass $p -passlogfile $S/pl -pix_fmt yuv420p $T $([ $p = 1 ] && echo "-f null /dev/null" || echo $S/repo.mp4) || exit 1; done
ls -la $S/hq.mp4 $S/repo.mp4; echo GOTOWE
