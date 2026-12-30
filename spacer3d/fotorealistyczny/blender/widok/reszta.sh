# po komplecie kadrów: kadry pośrednie, kafle elewacji, teren
cd /tmp/claude-0/s/020109963714/scratchpad/sp2; B=../rb/blender-4.2.23-linux-x64/blender
while pgrep -f "ovr/komplet.sh" >/dev/null; do sleep 5; done
for a in "flat 48" "roof 48" "flat_b 24" "roof_b 24"; do set -- $a; MID=1 $B -b -P ovr/kadr.py -- $1 all $2 1024 8 ovr/k 2>&1 | grep --line-buffered -E "KADR|Error|Traceback"; done; echo POSREDNIE $(ls ovr/k | wc -l)
$B -b -P fac2.py -- 0,1,2,6 720 32 2>&1 | grep --line-buffered -E "KAFEL|Error|Traceback"; echo ELEWACJE
for w in "near 4096 14" "mid 4096 12" "far 4096 6"; do $B -b -P ground.py -- $w 2>&1 | grep --line-buffered -E "TEREN|Error|Traceback"; done; echo KONIEC
