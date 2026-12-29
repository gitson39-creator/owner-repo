# bash dzwiek.sh [m][f]  -> przelicza muzykę (m) i/lub efekty (f), miks, mastering -15 LUFS / -1.5 dBTP
Q=/tmp/claude-0/s/020109963714/scratchpad/en6v; set -e; python3 mk_sound.py
[[ "$1" == *m* ]] && python3 sound.py m & A=$!; [[ "$1" == *f* ]] && python3 sound.py f & B=$!; wait $A || true; wait $B || true
python3 sound.py
I=$(ffmpeg -hide_banner -nostats -i $Q/mix0.wav -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1 | awk '{print $2}'); G=$(python3 -c "print(round(-15-($I),2))")
ffmpeg -v error -y -i $Q/mix0.wav -af "volume=${G}dB,aresample=176400,alimiter=limit=0.80:attack=3:release=60:level=0,aresample=44100" -c:a pcm_s16le $Q/mix.wav
ffmpeg -hide_banner -nostats -i $Q/mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|LRA:|Peak:'
