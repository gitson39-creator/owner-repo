from PIL import Image,ImageDraw,ImageFont
import glob
f=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
W,H=1920,900; im=Image.new('RGB',(W,H),'#fbf7ec'); d=ImageDraw.Draw(im)
C={'ok':'#2f8f5b','mb':'#b9d8b4','T':'#e2a33b','A':'#c8372d'}
def rd(p): return [(int(l.split()[0]),int(l.split()[1])+1,*l.split()[2:5]) for l in open(p) if l.strip() and l[0]!='#']
d.text((60,36),'Czy widz wie, gdzie jest bohater? Sekunda po sekundzie',font=f(42),fill='#1d2233')
for y,p,n,big in((180,'wzor.txt','FILM WZORCOWY','bohater w konkretnym miejscu: 77% czasu   |   średni pobyt w miejscu: 11,7 s'),(470,'en4.txt','MÓJ FILM 4 (odrzucony)','bohater w konkretnym miejscu: 40% czasu   |   średni pobyt w miejscu: 5,8 s')):
    S=rd(p); N=S[-1][1]
    d.text((60,y-58),n,font=f(30),fill='#1d2233'); d.text((560,y-54),big,font=f(25,0),fill='#1d2233')
    for a,b,t,h,m in S:
        c=C['A'] if t=='A' else C['T'] if t=='T' else C['ok'] if h=='Y' else C['mb']
        d.rectangle([60+1800*a/N,y,60+1800*b/N,y+140],fill=c)
    for a,b,t,h,m in S[1:]: d.line([60+1800*a/N,y,60+1800*a/N,y+140],fill='#fbf7ec')
    for k in range(0,N,60): d.text((60+1800*k/N,y+146),f'{k//60}:00',font=f(20,0),fill='#555')
y=720
for i,(c,t) in enumerate((('ok','bohater stoi w konkretnym miejscu'),('mb','konkretne miejsce, bez bohatera'),('T','wstawka: blat, kartka, gazeta'),('A','pustka: promienie, wykres, sama ręka na tle'))):
    x=60+(i%2)*900; yy=y+(i//2)*64
    d.rectangle([x,yy,x+44,yy+40],fill=C[c]); d.text((x+62,yy+4),t,font=f(26,0),fill='#1d2233')
im.save('/home/user/owner-repo/analizy/miejsca_porownanie.png')
