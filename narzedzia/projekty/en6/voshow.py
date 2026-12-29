import json,glob,sys
from tekst import S
R={}
for f in glob.glob('/tmp/claude-0/s/020109963714/scratchpad/en6v/vo/qa_%s_*.json'%sys.argv[1]):R.update(json.load(open(f)))
for i,t,g,_ in S:
    if i in R:
        r=R[i];d=r['e']-r['s'];print(i,'asr',r['asr'],'em',r['em'],'f0 %.0f'%r['f0'],'db',r['db'],'%.1fs %.1fw/s'%(d,len(t.split())/d),'' if r['asr']>=.9 else '| '+r['h'])
