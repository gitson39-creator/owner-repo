# kontrola historii i miejsc PRZED rysowaniem: python3 sprawdz.py
import re,script as s
from collections import OrderedDict
x=' '.join(l['en'] for l in s.L); w=re.findall(r"[A-Za-z']+",x.lower()); N=len(w); T=s.L[-1]['e']+5
c=lambda *k:round(1000*sum(w.count(q) for q in k)/N,1)
print(f"słów {N}  czas {T/60:.1f} min")
print('so/but/because na 1000 słów:',c('so','but','because'),'(wzór 31,3; en4 16,5)')
print('zdań od „And”:',len(re.findall(r'(?:^|[.?!] )And ',x)),'(wzór 17; en4 53)')
d=OrderedDict(); W=0; prev=''
for i,l in enumerate(s.L):
    e=s.L[i+1]['a'] if i+1<len(s.L) else T
    d.setdefault(s.M[i],[0,0])[0]+=e-l['a']; d[s.M[i]][1]+=1
    dom="DOTTIE'S" in s.M[i] and 'ULICA' not in s.M[i]; W+=dom and not prev; prev=dom
for k,v in d.items(): print(f'{v[0]:6.1f} s  {v[1]:2d} zd.  {k}')
print('u Dottie:',round(100*sum(v[0] for k,v in d.items() if "DOTTIE'S" in k and 'ULICA' not in k)/T),'%  wizyt',W,' pobyt śr.',round(T/len(d)),'s  wszystkich pobytów',len(d))
p=None
for l in s.L:
    if l['nw']:
        if p is not None and p!=l['nw'][0]: print('  skok licznika przed',l['id'],p,'->',l['nw'][0])
        p=l['nw'][1]
