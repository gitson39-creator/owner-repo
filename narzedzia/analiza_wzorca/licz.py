"""Czy widz wie, gdzie jest bohater? python3 licz.py plik.txt [plik2.txt]
Wiersz: od do typ(M/W/T/A) bohater(Y/H/N) miejsce, sekundy włącznie."""
import sys
def stat(p):
    S=[]
    for l in open(p):
        if l[0]=='#' or not l.strip(): continue
        a,b,t,h,m=l.split()[:5]; S.append((int(a),int(b)+1,t,h,m))
    for x,y in zip(S,S[1:]): assert x[1]==y[0],(p,x,y)
    N=S[-1][1]; pc=lambda f:round(100*sum(b-a for a,b,t,h,m in S if f(t,h))/N,1)
    # nieprzerwany pobyt: wstawka T/A nie przerywa, jeśli wracamy do tego samego miejsca
    R=[]
    for i,(a,b,t,h,m) in enumerate(S):
        if t in'MW':
            if R and R[-1][2]==m: R[-1][1]=b
            else: R.append([a,b,m])
    L=sorted(b-a for a,b,m in R)
    # najdłuższa luka bez bohatera
    g=mx=0; at=0
    for a,b,t,h,m in S:
        g=0 if h=='Y' else g+b-a
        if g>mx: mx,at=g,b-g
    brk=sum(1 for x,y in zip(S,S[1:]) if x[4]!=y[4])
    dom={}
    for a,b,m in R: dom.setdefault(m,[0,0]); dom[m][0]+=b-a; dom[m][1]+=1
    print(f"\n{p}  {N} s")
    print(" prawdziwe miejsce M %",pc(lambda t,h:t=='M')," miejsce-metafora W %",pc(lambda t,h:t=='W'))
    print(" wstawka na blacie T %",pc(lambda t,h:t=='T')," pustka/promienie A %",pc(lambda t,h:t=='A')," T+A %",pc(lambda t,h:t in'TA'))
    print(" bohater cały na ekranie %",pc(lambda t,h:h=='Y')," sama ręka %",pc(lambda t,h:h=='H')," brak %",pc(lambda t,h:h=='N'))
    print(" bohater cały W MIEJSCU (M/W) %",pc(lambda t,h:h=='Y' and t in'MW'))
    print(" zmian tła na minutę",round(brk/N*60,1)," pobytów",len(R)," średni pobyt s",round(sum(L)/len(L),1)," mediana",L[len(L)//2]," >=10 s:",sum(x>=10 for x in L))
    print(" najdłużej bez bohatera s",mx,"od",at)
    print(" najczęstsze miejsca:",[(m,*v) for m,v in sorted(dom.items(),key=lambda k:-k[1][0])[:7]])
for p in sys.argv[1:]: stat(p)
