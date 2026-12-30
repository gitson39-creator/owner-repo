cd /tmp/claude-0/s/020109963714/scratchpad/sp2; B=/tmp/claude-0/s/020109963714/scratchpad/rb/blender-4.2.23-linux-x64/blender
for w in "near 4096 10" "mid 4096 8" "far 4096 5"; do set -- $w; $B -b --factory-startup -P ground.py -- $w > gr_$1.log 2>&1; $B -b --factory-startup -P exr2npy.py -- gr/$1.exr >/dev/null 2>&1; python3 packtex.py $1; echo "$1 $(date +%T)"; done
