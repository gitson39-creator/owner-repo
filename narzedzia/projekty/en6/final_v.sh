#!/bin/bash
# wersja z dźwiękiem, bez paska: HQ 1080p (<400 MB) i kopia 720p do repo (<100 MB); napisy_srt.py robi plik .srt
S=$1; for f in $S/seg/[0-9][0-9].mp4; do echo "file '$f'"; done > $S/seg/l.txt
C="-color_primaries bt709 -color_trc bt709 -colorspace bt709 -pix_fmt yuv420p"
ffmpeg -v error -y -f concat -safe 0 -i $S/seg/l.txt -i $S/mix.wav -filter_complex "[0:v]split[a][b];[b]scale=1280:720:flags=lanczos[c]" \
 -map [a] -map 1:a -c:v libx264 -preset fast -crf 18 -maxrate 4300k -bufsize 8600k $C -c:a aac -b:a 256k -movflags +faststart $S/hq.mp4 \
 -map [c] -map 1:a -c:v libx264 -preset fast -crf 23 -maxrate 1000k -bufsize 2500k $C -c:a aac -b:a 128k -movflags +faststart $S/repo.mp4 || exit 1
ls -la $S/hq.mp4 $S/repo.mp4; echo GOTOWE
