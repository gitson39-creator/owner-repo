cd "$(dirname "$0")"; K=../../king
{ sed "s#^KR = .*#KR = '$PWD/'#" $K/kb.py; grep -v '^from kb import' $K/kgc.py; cat world_base.py world.py shots_base.py shots.py; } > build.py
cat >> build.py <<'PY'
if os.environ.get('PROBE'):     # print camera position per scene (no rendering)
    for s in SHOTS:
        if os.environ['PROBE'] not in ('1', s['name']): continue
        for fr in (0.05, 0.25, 0.5, 0.75, 0.95):
            t = s['t'] + (s['end'] - s['t']) * fr; pre_all(t); s['fn'](t - s['t'], s['end'] - s['t']); bpy.context.view_layer.update()
            print('PROBE', s['name'], fr, round(t, 2), tuple(round(x, 2) for x in CAM.location), round(math.degrees(CAM.data.angle), 1))
    sys.exit(0)
run(sys.argv[sys.argv.index('--') + 2] if len(ARGV) > 1 else KR + 'stills', pre=pre_all)
PY
