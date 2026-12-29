"""Role zdań: H otwiera pytanie/potrzebę, P pomysł, A działanie, O pech, G wygrana, E wyjaśnienie, F prawdziwy fakt, J żart, C relacja, S sens.
Oznaczenia są ręczne (ocena, nie pomiar). Użycie: role.py nazwa zdania.json role.txt  (zdania = [[start,koniec,tekst],...])"""
import sys,json,collections
def licz(n,Z,R):
    assert len(Z)==len(R),(n,len(Z),len(R))
    D=Z[-1][1]; c=collections.Counter(R)
    print(f"\n{n}: {len(Z)} zdań, {D:.0f} s | "+' '.join(f"{k}{c[k]/len(R)*100:.0f}%" for k in 'HPAOGEFJCS'))
    # odwrócenia losu
    z=[(Z[i][0],r) for i,r in enumerate(R) if r in 'OG']; t=[z[0][0]]
    for a,b in zip(z,z[1:]):
        if a[1]!=b[1]: t.append(b[0])
    g=sorted([(b-a,a) for a,b in zip([0]+t,t+[D])],reverse=True)
    print(f"  odwrócenia losu: {len(t)} ({len(t)/D*60:.1f} na minutę), najdłużej bez odwrócenia:",[f"{d:.0f}s od {int(a//60)}:{a%60:02.0f}" for d,a in g[:4]])
    h=[Z[i][0] for i,r in enumerate(R) if r in 'HO'];g=sorted([(b-a,a) for a,b in zip([0]+h,h+[D])],reverse=True)
    print("  najdłużej bez nowej potrzeby lub kłopotu:",[f"{d:.0f}s od {int(a//60)}:{a%60:02.0f}" for d,a in g[:4]])
    # serie wyjaśnień
    m=0;s=0;w=0
    for i,r in enumerate(R):
        if r in 'EFS':
            if m==0:s=i
            m+=1
        if r not in 'EFS' or i==len(R)-1:
            w=max(w,(Z[i][0]-Z[s][0]) if m else 0);m=0
    print(f"  najdłuższy ciąg samych wyjaśnień: {w:.0f} s")
if __name__=='__main__':
    for i in range(1,len(sys.argv),3): licz(sys.argv[i],json.load(open(sys.argv[i+1])),''.join(open(sys.argv[i+2]).read().split()))
