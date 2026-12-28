# sprawdza wszystkie W('id','slowo',n) w plikach scen względem times.json
import json,re,glob
L={l['id']:l for l in json.load(open('times.json'))['L']};bad=0
for f in sorted(glob.glob('f[0-9].js')):
    s=open(f).read()
    for m in re.finditer(r'''\b[WT]\('(\w+)'(?:,["'](.+?)["'])?(?:,(\d+))?\)''',s):
        i,w,n=m[1],m[2],int(m[3] or 0)
        if i not in L: print(f,'linia',i);bad+=1;continue
        if w and w!='end' and sum(q==w.lower() for q,_ in L[i]['w'])<=n: print(f,i,w,n,[q for q,_ in L[i]['w']]);bad+=1
print('złych kotwic:',bad)
