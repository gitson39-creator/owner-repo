# python3 napisy_srt.py plik_EN.srt : napisy z czasów głosu, najwyżej 2 linie po 42 znaki
import json,sys,re
J=json.load(open('times.json'));f=lambda x:'%02d:%02d:%02d,%03d'%(x//3600,x//60%60,x%60,round(x%1*1000)%1000);O=[]
for l in J['L']:
    w=l['en'].split();a=[q[1] for q in l['w']];e=l['we'];c=[]
    def zrzut():
        global c
        s=' '.join(w[i] for i in c)
        if len(s)>42:k=min((abs(m.start()-len(s)/2),m.start()) for m in re.finditer(' ',s))[1];s=s[:k]+'\n'+s[k+1:]
        O.append([a[c[0]],e[c[-1]]+.12,s]);c=[]
    for i,x in enumerate(w):
        c.append(i);n=len(' '.join(w[j] for j in c));r=len(' '.join(w[i+1:]))
        if (x[-1] in '.?!' and n>18) or (x[-1]==',' and n>45 and r>14) or n>70 and r>14:zrzut()
    if c:zrzut()
for p,q in zip(O,O[1:]):p[1]=min(max(p[1],p[0]+.9),q[0]-.02)
open(sys.argv[1],'w').write('\n'.join('%d\n%s --> %s\n%s\n'%(i+1,f(a),f(b),s) for i,(a,b,s) in enumerate(O)))
print(len(O),'napisów, najdłuższa linia',max(len(z) for o in O for z in o[2].split('\n')),'najkrótszy %.2f s'%min(b-a for a,b,_ in O))
