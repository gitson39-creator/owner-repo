D=/tmp/claude-0/s/020109963714/scratchpad/sp2; B=/tmp/claude-0/s/020109963714/scratchpad/rb/blender-4.2.23-linux-x64/blender; cd $D
$B -b --factory-startup -P bake.py -- F 4096 80 48 > bkF.log 2>&1; echo "F $(date +%T)"
$B -b --factory-startup -P bake.py -- B 4096 64 32 > bkB.log 2>&1; echo "B $(date +%T)"
