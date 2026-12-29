#!/bin/bash
# sklejenie odcinków + pasek napisów POD obrazem (pad y=0!); 2 przebiegi: HQ 3300k (<400 MB, wysyłka) i kopia do repo 1000k (<100 MB)
S=$1; for f in $S/seg/[0-9][0-9].mp4; do echo "file '$f'"; done > $S/seg/l.txt
I="-v error -y -f concat -safe 0 -i $S/seg/l.txt"; V="pad=1920:1280:0:0:color=0x14161c,ass=pod.ass"
T="-c:v libx264 -preset fast -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709"
[ -n "$TYLKO2" ] || ffmpeg $I -vf "$V" $T -b:v 3300k -pass 1 -passlogfile $S/pl -f null /dev/null || exit 1
cp $S/pl-0.log $S/pl-1.log; cp $S/pl-0.log.mbtree $S/pl-1.log.mbtree # drugi plik wyjściowy szuka statystyk pod numerem 1
ffmpeg $I -filter_complex "$V,split[a][b]" -map [a] $T -b:v 3300k -pass 2 -passlogfile $S/pl -movflags +faststart $S/hq.mp4 -map [b] $T -b:v 1000k -pass 2 -passlogfile $S/pl -movflags +faststart $S/repo.mp4 || exit 1
ls -la $S/hq.mp4 $S/repo.mp4; echo GOTOWE
