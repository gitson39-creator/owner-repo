import json,glob
from script import S
O='/tmp/claude-0/s/020109963714/scratchpad/en1/vo/'
q={t:{k:v for f in glob.glob(O+f'qa_{t}_*.json') for k,v in json.load(open(f)).items()} for t in '12'}
f=lambda v:f"{v['e']-v['s']:5.2f}s asr{v['asr']} em{v['em']} f{v['f0']:.0f} {v['db']}"
for i,t,g in S:
    a,b=q['1'][i],q['2'][i]
    print(i,f(a),'|',f(b),('  ##1 '+a['h'][:110] if a['asr']<.93 else ''),('  ##2 '+b['h'][:110] if b['asr']<.93 else ''))
