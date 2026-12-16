cd "$(dirname "$0")"; K=../../king
{ sed "s#^KR = .*#KR = '$PWD/'#" $K/kb.py; grep -v '^from kb import' $K/kgc.py; cat world_base.py world.py shots_base.py shots.py; } > build.py
echo "run(sys.argv[sys.argv.index('--') + 2] if len(ARGV) > 1 else KR + 'stills', pre=pre_all)" >> build.py
