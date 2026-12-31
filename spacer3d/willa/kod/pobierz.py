import re,json,subprocess,concurrent.futures as cf,os
W='/tmp/claude-0/s/020109963714/scratchpad/willa/'
t=open(W+'str/oto.html',encoding='utf8',errors='ignore').read()
j=json.loads(re.search(r'<script type="application/json" id="g-[0-9a-f]+-data">(.*?)</script>',t,re.S).group(1))
P=j['photos'];print(len(P),list(P[0]['formats'].keys()),[k for k in j if k!='photos'])
json.dump([{k:v for k,v in p.items()} for p in P],open(W+'str/oto.json','w'),ensure_ascii=False)
m=re.search(r'Object\.entries\((\{"1370".*?\})\)[;\.]',t,re.S)
if m:
  s=json.loads(m.group(1))
  for a in s.values():
    for b in a.values():
      ph=b.get('photos');ph=list(ph.values()) if isinstance(ph,dict) else (ph or []);print(b['id_ogloszenia'],b['nazwa'],len(ph),[ (list(q.keys())) for q in ph[:1]])
  json.dump(s,open(W+'str/uslugi.json','w'),ensure_ascii=False)
print([ (p.get('caption'),p.get('category')) for p in P if p.get('caption')][:20], {k:v for k,v in P[0].items() if k!='formats'})
def g(a):
  u,f=a
  if not(os.path.exists(f) and os.path.getsize(f)>2000):subprocess.run(['curl','-sS','-m','40','-L','-o',f,u])
J=[]
for i,p in enumerate(P):
  F=p['formats'];k=[x for x in('d','l','xl','o','b') if x in F];u=F[k[0] if k else list(F)[-1]];u=u['url'] if isinstance(u,dict) else u;J.append((u,W+f'oto/{i+1:02d}.jpg'))
for l in open(W+'kod/lista.txt'):
  a,b=l.split();J.append((f'https://q-xx.bstatic.com/xdata/images/hotel/max3000x2000/{a}.jpg?k={b}&o=&a=303412',W+f'duze/{a}.jpg'))
with cf.ThreadPoolExecutor(6) as e:list(e.map(g,J))
