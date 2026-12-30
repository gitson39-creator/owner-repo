# po reszcie: poprawione kadry stanu deweloperskiego (bez klimatyzatora w powietrzu)
cd /tmp/claude-0/s/020109963714/scratchpad/sp2; B=../rb/blender-4.2.23-linux-x64/blender
while pgrep -f "ovr/reszta.sh" >/dev/null; do sleep 5; done
$B -b -P ovr/kadr.py -- flat_b all 24 1632 16 ovr/k 2>&1 | grep --line-buffered -E "KADR|Error|Traceback"; echo KONIEC_POPR
