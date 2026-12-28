# zm.py plik: stdin = pary "stare\n=>\nnowe\n---"
import sys
p=sys.argv[1];s=open(p).read()
for b in sys.stdin.read().strip('\n').split('\n---\n'):
    a,n=b.split('\n=>\n') if '\n=>\n' in b else (b.split('\n=>')[0],'')
    c=s.count(a)
    if c<1: print('BRAK:',a[:90]);continue
    s=s.replace(a,n)
open(p,'w').write(s)
