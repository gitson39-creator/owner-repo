cd /tmp/claude-0/s/020109963714/scratchpad/sp2; B=../rb/blender-4.2.23-linux-x64/blender
for a in "flat 48" "roof 48" "flat_b 24" "roof_b 24"; do set -- $a; $B -b -P ovr/kadr.py -- $1 all $2 1632 16 ovr/k 2>&1 | grep --line-buffered -E "KADR|Error|Traceback" ; done; echo KONIEC $(ls ovr/k | wc -l)
