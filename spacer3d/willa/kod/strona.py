# opis miejsc i przejsc -> str/dane.js + miniatury
import json,numpy as np,cv2,sys
W='/tmp/claude-0/s/020109963714/scratchpad/willa/';sys.path.insert(0,W+'kod')
import os
from plener import czyste
from geo import plik
# id: (slug, nazwa, grupa, [ (cel, odchylenie, wysokosc, podpis) ])
M=[
('w16','front','Front willi','Ogród',[('b20',11.6,-3,'Wejdź do środka'),('w1',-34,-13,'Od strony ogrodu'),('b2',-72,-14,'Strefa relaksu nocą')]),
('w1','willa','Willa i ogród','Ogród',[('w16',-24,-9,'Front willi'),('o2',-104,-10,'Sauna i jacuzzi'),('b8',58,-11,'Grill'),('o7',106,-13,'Plac zabaw')]),
('o7','trawnik','Trawnik i plac zabaw','Ogród',[('o2',63,-14,'Sauna i jacuzzi'),('w1',107,-13,'Willa'),('b8',166,-13,'Grill'),('o16',-72,-14,'Nad strumień')]),
('o2','sauna','Sauna w ogrodzie','Ogród',[('o6',17,-11,'Do środka sauny'),('b2',42,-17,'Taras nocą'),('w1',128,-13,'Willa'),('o7',-160,-14,'Plac zabaw'),('o16',-54,-13,'Nad strumień')]),
('o6','w-saunie','W środku sauny','Ogród',[('o2',180,-24,'Wyjście do ogrodu'),('o16',90,-24,'Nad strumień')]),
('b2','taras-noca','Taras z jacuzzi nocą','Ogród',[('o6',-31,-10,'Do środka sauny'),('o2',2,-24,'Ogród w dzień'),('w16',120,-14,'Front willi')]),
('o16','strumien','Nad strumieniem','Ogród',[('o2',108,-14,'Sauna i jacuzzi'),('b11',-32,-15,'Ognisko'),('w1',-160,-13,'Willa'),('o7',-118,-14,'Plac zabaw')]),
('b11','ognisko','Ognisko','Ogród',[('o2',-27,-11,'Sauna i jacuzzi'),('o16',17,-11,'Nad strumień'),('b8',54,-13,'Grill'),('o7',122,-14,'Plac zabaw'),('w1',-131,-13,'Willa')]),
('b8','grill','Łąka z grillem','Ogród',[('o2',-29,-11,'Sauna i jacuzzi'),('w1',5,-10,'Willa'),('b11',58,-12,'Ognisko'),('o7',98,-14,'Plac zabaw'),('o16',-126,-14,'Nad strumień')]),
('b20','salon','Salon ze stołem dla 16 osób','Salon i kuchnia',[('b21',88,-26,'Pod okna'),('b18',-138,-27,'Kuchnia'),('w16',-102,-25,'Wyjście przed dom'),('b24',-40,-32,'Sypialnie'),('b22',-168,-32,'Łazienka')]),
('b21','salon-okna','Salon od strony okien','Salon i kuchnia',[('b20',-88,-15,'Przedpokój'),('b18',-112,-24,'Kuchnia')]),
('b18','kuchnia','Kuchnia','Salon i kuchnia',[('b19',-74,-25,'Pod okno'),('b20',112,-27,'Salon'),('b22',-104,-30,'Łazienka')]),
('b19','kuchnia-okno','Kuchnia od strony okna','Salon i kuchnia',[('b18',32,-29,'Do blatu'),('b20',56,-20,'Salon')]),
('b24','sypialnia-zolta','Żółta sypialnia','Sypialnie',[('b20',96,-27,'Przedpokój'),('b25',60,-32,'Następna sypialnia')]),
('b25','sypialnia-podwojna','Sypialnia z dużym łóżkiem','Sypialnie',[('b20',140,-30,'Przedpokój'),('b26',112,-25,'Następna sypialnia')]),
('b26','sypialnia-duza','Duża sypialnia','Sypialnie',[('b27',0,-19,'Na drugi koniec'),('b20',20,-11,'Przedpokój')]),
('b27','sypialnia-duza-szafa','Duża sypialnia od szafy','Sypialnie',[('b26',-5,-19,'Na drugi koniec'),('b28',-24,-26,'Następna sypialnia')]),
('b28','poddasze','Sypialnia na poddaszu','Sypialnie',[('b29',-145,-28,'Następna sypialnia'),('b20',-172,-34,'Przedpokój')]),
('b29','poddasze-trzy-lozka','Poddasze z trzema łóżkami','Sypialnie',[('b20',-136,-28,'Przedpokój'),('b24',-160,-34,'Następna sypialnia')]),
('b22','lazienka-wanna','Łazienka z wanną','Łazienki',[('b20',165,-30,'Przedpokój'),('b23',130,-36,'Druga łazienka')]),
('b23','lazienka-prysznic','Łazienka z prysznicem','Łazienki',[('b20',-138,-30,'Przedpokój'),('b22',-105,-34,'Druga łazienka')])]
S=W+'str/';w=np.cos(((np.arange(128)+.5)/128-.5)*np.pi)[:,None]*np.ones((1,256));N=[]
for n,sl,na,gr,li in M:
    j=json.load(open(S+f'dane/{n}.json'));z=cv2.imread(S+f'dane/{n}_z.png');Z=np.exp(j['zl']+(j['zh']-j['zl'])*z[...,1]/255.);m=z[...,2]
    zd=lambda y,p=-4:float(np.median(Z[max(0,int((.5-p/180)*128)-3):int((.5-p/180)*128)+3,[int(((y+180+k)%360)/360*256)%256 for k in range(-6,7,3)]]))
    sy=j['yaw'];sp=round(float(np.clip(j['pit']*.55,-9,6)),1)
    N.append(dict(id=n,s=sl,n=na,g=gr,r=j['rogi'],y=sy,p=sp,zl=round(j['zl'],4),zh=round(j['zh'],4),b=round(zd(sy+180),2),f=round(zd(sy),2),pr=round(float(w[m<40].sum()/w.sum()),3),i=round(float(w[(m>=40)&(m<180)].sum()/w.sum()),3),l=[dict(d=d,y=y,p=p,t=t,z=round(zd(y),2)) for d,y,p,t in li]))
    im=czyste(n);h,b=im.shape[:2];c=min(b/3,h/2);x=int(b/2-1.5*c);y=int((h-2*c)*(.5 if b>h else .55));cv2.imwrite(S+f'mini/{n}.jpg',cv2.resize(im[y:y+int(2*c),x:x+int(3*c)],(300,200),interpolation=cv2.INTER_AREA),[1,80])
ids={a['id'] for a in N};assert all(l['d'] in ids for a in N for l in a['l'])
open(S+'dane.js','w').write('// miejsca spaceru: r = promienie rogow zdjecia, y/p = widok startowy, l = przejscia (d cel, y odchylenie, p wysokosc, z odleglosc)\nwindow.MIEJSCA=[\n'+',\n'.join(json.dumps(a,ensure_ascii=False,separators=(',',':')) for a in N)+'\n];\n')
for a in N:print(a['id'],a['s'],'prawdziwe %.0f%%'%(a['pr']*100),'inne %.0f%%'%(a['i']*100),'z',a['f'],a['b'],[l['z'] for l in a['l']])
