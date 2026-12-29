# miary opowiadania: python3 historia.py wzor=<words.json> bufet=<words.json> en5=<times.json>
# słowa: [[słowo,start,koniec],...] albo times.json z projektu (pole L)
import sys,json,re
def zdania(p):
    J=json.load(open(p))
    if isinstance(J,dict):W=[(x,q[1]) for l in J['L'] for x,q in zip(l['en'].split(),l['w'])]
    else:W=[(w[0],w[1]) for w in J]
    o=[];s=[]
    for i,(w,t) in enumerate(W):
        s.append((w,t))
        nx=W[i+1][0] if i+1<len(W) else 'A'
        if w[-1] in '.?!' or (w[-1] not in ',' and nx in('So','But','Unfortunately','Well','Luckily','You','Then','And','By','The') and not re.match(r"^(The|You)$",w) and isinstance(J,list) and len(s)>4):o.append((s[0][1],' '.join(x for x,_ in s)));s=[]
    return o,W
K={'ocena losu (unfortunately, luckily, good/bad news, problem, turns out)':r"\b(unfortunately|luckily|good news|bad news|problem|annoying part|turns out|of course)\b",
'bohater decyduje (so you / you buy, sell, put, decide, ask...)':r"\bso you\b|\byou (buy|sell|put|decide|give|start|print|borrow|ask|fly|build|tell|roll|break|go|take)\b",
'wiedza widza (you know, you\'ve seen, you recognize, remember)':r"\byou (already |also |do )?(know|knew|remember|recognize)\b|you've (seen|been looking|probably heard)",
'warunek/ryzyko (if, unless, could, might)':r"\b(if|unless|could|might)\b",
'pytanie wprost':r"\?",'liczba lub kwota':r"\d|\b(hundred|thousand|million|billion|percent|cents?|dollars?)\b"}
for a in sys.argv[1:]:
    n,p=a.split('=');Z,W=zdania(p);N=len(W);d=[len(z.split()) for _,z in Z];print(f'\n{n}: słów {N}, zdań {len(Z)}, średnio {N/len(Z):.1f} słowa, zdań do 5 słów {sum(x<=5 for x in d)/len(d)*100:.0f}%')
    T=' '.join(w for w,_ in W).lower()
    for k,r in K.items():print('  %5.1f na 1000 słów | %s'%(len(re.findall(r,T))/N*1000,k))
