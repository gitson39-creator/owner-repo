#!/bin/bash
# frames (720x1280) -> lanczos 1080x1920 + captions; voice + music mix (music 15-17 dB under the voice), master -9 LUFS
set -e
cd "$(dirname "$0")"; mkdir -p out
END=$(python3 -c "import json;print(json.load(open('work/timing.json'))['end'])")
N=$(python3 -c "import math;print(math.ceil($END*30))")
python3 caps.py
ffmpeg -v error -y -i work/voice.wav -i work/music.wav -filter_complex \
 "[0:a]aresample=44100,pan=stereo|c0=c0|c1=c0,volume=0dB[v];[1:a]volume=-16dB[m];[v][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-9:TP=-1.0:LRA=4[o]" -map "[o]" -ar 44100 work/mix.wav
# loudnorm alone lands under target: measure and apply the remaining gain with a limiter
for it in 1 2; do
MI=$(ffmpeg -hide_banner -nostats -i work/mix.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
G=$(python3 -c "print(round(-8.6-($MI),2))")
ffmpeg -v error -y -i work/mix.wav -af "volume=${G}dB,alimiter=limit=0.89:attack=3:release=60:level=false" -ar 44100 work/mix2.wav && mv work/mix2.wav work/mix.wav
done
ffmpeg -v error -y -framerate 30 -i frames/f%04d.jpg -i work/mix.wav -frames:v $N \
  -vf "scale=1080:1920:flags=lanczos,subtitles=work/subs.ass:fontsdir=/root/.fonts" \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 256k -t $END -movflags +faststart out/swallowed_phone.mp4
ffmpeg -hide_banner -nostats -i out/swallowed_phone.mp4 -af ebur128 -f null - 2>&1 | grep -E "^\s+I:|LRA:" | tail -2
ffprobe -v error -show_entries format=duration,size -of default=nw=1 out/swallowed_phone.mp4
