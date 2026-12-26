# id | narracja EN | podgląd PL | dzień od,do | podejrzenia
import json,re
S='''a1|Your rent just went up. Again.|Znowu podnieśli ci czynsz.|0|0
a2|Meanwhile, right across the street, there's a building with heating, forty bathrooms, a food court, and about two hundred beds.|A po drugiej stronie ulicy stoi budynek z ogrzewaniem, czterdziestoma łazienkami, strefą jedzenia i jakimiś dwustoma łóżkami.|0|0
a3|And every single night, everybody goes home and leaves it empty.|I co wieczór wszyscy idą do domu, a on zostaje pusty.|0|0
a4|So could you secretly live in a mall for an entire year?|Czy dałoby się więc potajemnie mieszkać w galerii handlowej przez cały rok?|0|0
a5|The rules are simple. You can't go outside, you can't get caught, and all you have is the twenty dollars in your pocket.|Zasady są proste. Nie możesz wyjść na zewnątrz, nie możesz dać się złapać i masz tylko dwadzieścia dolarów w kieszeni.|1|0
a6|Which is now sixteen dollars, because you smelled the pretzels.|Czyli już szesnaście, bo poczułeś zapach precli.|1|.05
b1|At nine o'clock the mall closes, and you do the obvious thing. You get into a bed.|O dziewiątej galeria się zamyka, a ty robisz to, co oczywiste. Kładziesz się do łóżka.|1|.1
b2|It's the best bed you've ever been in. It costs nine thousand dollars, and tonight it's free.|To najlepsze łóżko w twoim życiu. Kosztuje dziewięć tysięcy dolarów, a dziś jest za darmo.|1|.1
b3|You last eleven minutes.|Wytrzymujesz jedenaście minut.|1|.2
b4|Because after closing, the whole floor is watched by motion sensors. And you just rolled over.|Bo po zamknięciu całego piętra pilnują czujniki ruchu. A ty właśnie przewróciłeś się na drugi bok.|1|.7
b5|The alarm goes off, and Gary, the night guard, comes running. Well, walking.|Włącza się alarm i Gary, nocny strażnik, przybiega. No dobrze, przychodzi.|1|.85
b6|You have about ten seconds to hide, and you're standing next to a clothing store.|Masz jakieś dziesięć sekund, żeby się schować, a stoisz obok sklepu z ubraniami.|1|.95
b7|So you become a mannequin.|Zostajesz więc manekinem.|1|1
b8|Gary looks at you. He looks at your price tag. And then he hangs his coat on you.|Gary patrzy na ciebie. Patrzy na twoją metkę. A potem wiesza na tobie swój płaszcz.|1|1
b9|So you survive the first night. But you can't sleep anywhere the sensors can see you.|Przeżywasz więc pierwszą noc. Ale nie możesz spać nigdzie, gdzie widzą cię czujniki.|2|.4
c1|Luckily, there's one kind of room where nobody is allowed to put a camera.|Na szczęście jest jeden rodzaj pomieszczenia, w którym nikomu nie wolno zamontować kamery.|2|.3
c2|So for the next two weeks you sleep in a bathroom, sitting on a toilet, with your feet up.|Przez następne dwa tygodnie śpisz więc w toalecie, siedząc na sedesie, z nogami w górze.|3-16|.3
c3|By day sixteen, your spine is shaped like a question mark.|Szesnastego dnia twój kręgosłup ma kształt znaku zapytania.|16|.3
c4|And now you have a bigger problem. You're out of money, and you're starving.|A teraz masz większy problem. Skończyły ci się pieniądze i umierasz z głodu.|17|.3
d1|But the food court gives out free samples.|Ale w strefie jedzenia rozdają darmowe próbki.|17|.3
d2|One little cube of chicken is about twenty calories, and you need two thousand a day. So that's one hundred cubes.|Jedna kostka kurczaka to około dwudziestu kalorii, a ty potrzebujesz dwóch tysięcy dziennie. Czyli stu kostek.|17|.35
d3|Around cube number nine, the sample lady starts to recognize you. So you come back with a mustache.|Mniej więcej przy dziewiątej kostce pani od próbek zaczyna cię poznawać. Wracasz więc z wąsami.|18|.55
d4|Then with a hat. Then as a family of four.|Potem w kapeluszu. Potem jako czteroosobowa rodzina.|19-20|.65
d5|But the real jackpot comes at closing time, when the pretzel stand throws away everything it didn't sell.|Ale prawdziwy skarb trafia się przy zamykaniu, kiedy stoisko z preclami wyrzuca wszystko, czego nie sprzedało.|21|.4
d6|That's sixty pretzels, or twenty thousand calories. Every single night.|To sześćdziesiąt precli, czyli dwadzieścia tysięcy kalorii. Każdej nocy.|21-26|.3
e1|So now you just need a real place to live. And for that, you need the most powerful object ever invented.|Teraz potrzebujesz już tylko prawdziwego mieszkania. A do tego najpotężniejszego przedmiotu, jaki wymyślono.|27|.3
e2|An orange vest.|Pomarańczowej kamizelki.|27|.3
e3|If you walk through a staff door in a hoodie, you're a criminal. If you do it in a vest, people ask you where the toilets are.|Jeśli wejdziesz drzwiami dla personelu w bluzie, jesteś przestępcą. Jeśli wejdziesz w kamizelce, ludzie pytają cię o toaletę.|28|.2
e4|With a vest and a clipboard, you can go anywhere. The roof. The tunnels. Gary even holds the door.|W kamizelce i z podkładką wejdziesz wszędzie. Na dach. Do tuneli. Gary nawet przytrzyma ci drzwi.|28-30|.1
f1|And it turns out malls are full of places that nobody remembers.|I okazuje się, że galerie są pełne miejsc, o których nikt nie pamięta.|30|.1
f2|This actually happened. In 2003, a group of artists in Rhode Island found an empty space inside the walls of their mall.|To się wydarzyło naprawdę. W 2003 roku grupa artystów z Rhode Island znalazła pustą przestrzeń w ścianach swojej galerii.|0|0
f3|They carried in a sofa, a table, a TV, and a PlayStation. Then they built a wall out of more than a hundred concrete blocks, and put a locked door in it.|Wnieśli kanapę, stół, telewizor i PlayStation. Potem zbudowali ścianę z ponad stu betonowych bloczków i wstawili drzwi z zamkiem.|0|0
f4|They lived there on and off for almost four years, and nobody noticed.|Mieszkali tam z przerwami przez prawie cztery lata i nikt nie zauważył.|0|0
g1|You find yours on day thirty-one, behind the room where they keep Christmas.|Swoje miejsce znajdujesz trzydziestego pierwszego dnia, za magazynem, w którym trzymają Boże Narodzenie.|31|.1
g2|It's dusty, it's dark, and a pigeon already lives there.|Jest tam kurz, jest ciemno i mieszka tam już gołąb.|31|.1
g3|But it's seven hundred square feet, and in this city that's worth about three thousand dollars a month.|Ale ma sześćdziesiąt pięć metrów kwadratowych, a w tym mieście to jakieś trzy tysiące dolarów miesięcznie.|31|.1
g4|So you move in. You carry a sofa straight through the food court, in the middle of a Saturday.|Wprowadzasz się więc. Niesiesz kanapę przez sam środek strefy jedzenia, w sobotnie popołudnie.|33|.25
g5|Nobody stops you. Gary takes the other end.|Nikt cię nie zatrzymuje. Gary łapie za drugi koniec.|33|.2
g6|And by day sixty, you've got a sofa, a rug, a lamp, and a TV, all from the stuff the stores throw away.|I sześćdziesiątego dnia masz już kanapę, dywan, lampę i telewizor, wszystko z rzeczy, które sklepy wyrzucają.|34-60|.1
h1|And this is where it gets really good.|I tu zaczyna być naprawdę dobrze.|61-70|.1
h2|You shower at the gym. You see every movie. And you get so good at the claw machine that they have to move it.|Kąpiesz się na siłowni. Oglądasz każdy film. I jesteś tak dobry w automacie z chwytakiem, że muszą go przestawić.|70-99|.1
h3|By day one hundred, you've saved eight thousand dollars in rent.|Setnego dnia masz już osiem tysięcy dolarów zaoszczędzonych na czynszu.|100|.1
h4|There's only one person in the whole building who knows. And she's six.|W całym budynku wie o tobie tylko jedna osoba. Ma sześć lat.|140|.5
h5|She tells her mom there's a man living in the wall. Her mom buys her an ice cream.|Mówi mamie, że w ścianie mieszka człowiek. Mama kupuje jej loda.|140|.4
i1|And then comes the one day you forgot about.|A potem nadchodzi jedyny dzień, o którym zapomniałeś.|299|.3
i2|Black Friday.|Black Friday.|300|.6
i3|Twenty thousand people come through the doors before breakfast, and you get carried through eleven stores without touching the floor.|Dwadzieścia tysięcy ludzi wpada przez drzwi jeszcze przed śniadaniem, a ciebie tłum przenosi przez jedenaście sklepów i ani razu nie dotykasz podłogi.|300|.6
i4|When you finally crawl home, there's a hole in your wall. And your sofa is gone.|Kiedy wreszcie doczołgujesz się do domu, w ścianie jest dziura. A twojej kanapy nie ma.|300|.7
i5|Somebody bought it.|Ktoś ją kupił.|300|.7
i6|And it gets worse. It's almost Christmas, and everything Christmas is stored right in front of your door.|I robi się gorzej. Zaraz są święta, a wszystko, co świąteczne, stoi dokładnie przed twoimi drzwiami.|301|.9
j1|The door opens. Six people are staring at you. You're wrapped in a red blanket, and you haven't shaved since summer.|Drzwi się otwierają. Gapi się na ciebie sześć osób. Jesteś owinięty czerwonym kocem i nie goliłeś się od lata.|301|1
j2|And the manager says, you're late.|A kierownik mówi: „Spóźniłeś się”.|301|.8
j3|So now you're Santa.|No i jesteś Świętym Mikołajem.|302|.2
j4|Three hundred kids a day, for twenty-four days.|Trzysta dzieci dziennie, przez dwadzieścia cztery dni.|302-325|.2
j5|And on the very last day, she's next in line.|A ostatniego dnia następna w kolejce jest ona.|325|.6
j6|She leans in, and she whispers, I know you live in the wall.|Nachyla się i szepcze: „Wiem, że mieszkasz w ścianie”.|325|.9
j7|You negotiate. It costs you sixty pretzels.|Negocjujecie. Kosztuje cię to sześćdziesiąt precli.|325|.3
k1|Then January comes, and it gets quiet. Way too quiet.|Potem przychodzi styczeń i robi się cicho. O wiele za cicho.|332|.4
k2|Because a mall is only a good place to hide as long as people keep shopping in it.|Bo galeria jest dobrą kryjówką tylko dopóty, dopóki ludzie robią w niej zakupy.|335|.5
k3|One by one, the stores close. First the shoes, then the toys, and then the pretzels.|Sklepy zamykają się jeden po drugim. Najpierw buty, potem zabawki, a potem precle.|336-345|.5
k4|By day three hundred and fifty, there are two people left in the building. You, and Gary.|Trzysta pięćdziesiątego dnia w budynku zostają dwie osoby. Ty i Gary.|350|.6
k5|And Gary is so bored that, for the first time in his life, he checks every single door.|A Gary tak się nudzi, że pierwszy raz w życiu sprawdza każde drzwi po kolei.|351-363|.85
k6|On day three hundred and sixty-four, at eleven fifty-nine p.m., he opens yours.|Trzysta sześćdziesiątego czwartego dnia, o dwudziestej trzeciej pięćdziesiąt dziewięć, otwiera twoje.|364|1
k7|He looks at the rug. He looks at the lamp. He looks at the pigeon.|Patrzy na dywan. Patrzy na lampę. Patrzy na gołębia.|364|1
k8|And he says, oh, so you got the wall. I'm in the mattress store.|I mówi: „A, czyli ty masz ścianę. Ja mieszkam w sklepie z materacami”.|364|1
l1|He's been living here for six years.|Mieszka tu od sześciu lat.|365|0
l2|So could you actually do it? The real ones got caught in 2007, after almost four years, because one of them brought home a guest.|Czy dałoby się to więc zrobić naprawdę? Tamci prawdziwi wpadli w 2007 roku, po prawie czterech latach, bo jeden z nich przyprowadził gościa.|0|0
l3|He was banned from the mall for life. Until somebody made a movie about it, and the mall let him back in to watch it.|Dostał dożywotni zakaz wstępu. Dopóki ktoś nie nakręcił o tym filmu i galeria nie wpuściła go z powrotem, żeby mógł go obejrzeć.|0|0
l4|As for you, on day three hundred and sixty-five you walk out of the front door, almost twenty-nine thousand dollars richer.|A ty trzysta sześćdziesiątego piątego dnia wychodzisz głównymi drzwiami, bogatszy o prawie dwadzieścia dziewięć tysięcy dolarów.|365|0
l5|And you look across the street, at your old apartment building. They tore it down.|I patrzysz na drugą stronę ulicy, na swoją starą kamienicę. Zburzyli ją.|365|0
l6|They're building a mall.|Budują galerię handlową.|365|0'''
T=1.1*0;L=[];t=0.0
PAD={'a4':1.1,'a6':.7,'b3':.5,'b7':.7,'b8':.7,'c4':.6,'d4':.7,'d6':.7,'e2':1.1,'e4':.6,'g2':.8,'g5':.7,'h5':.7,'i2':1.6,'i5':1.2,'j2':.9,'j3':1.0,'j7':.9,'k1':.8,'k8':1.2,'l1':1.6,'l5':1.0,'l6':4.2,'f4':.5}
for r in S.split('\n'):
    i,en,pl,day,sus=r.split('|');w=en.split();ws=[len(re.sub(r'\W','',x))+2.2+(2.6 if x[-1] in '.?!' else 1.2 if x[-1]==',' else 0) for x in w];d=len(w)/2.75+.25*sum(x[-1] in '.?!' for x in w)
    d=max(d,1.4);a=t;out=[]
    for x,q in zip(w,ws):out.append([re.sub(r"[^\w']",'',x).lower(),round(a,3)]);a+=q/sum(ws)*d
    D=[int(x) for x in day.split('-')];L.append(dict(id=i,en=en,pl=pl,a=round(t,3),e=round(t+d,3),w=out,d0=D[0],d1=D[-1],sus=float(sus)));t+=d+.28+PAD.get(i,0)
J=dict(dur=round(t+.3,2),L=L);json.dump(J,open('times.json','w'),ensure_ascii=False);open('times.js','w').write('const TM='+json.dumps(J,ensure_ascii=False))
def ts(x):return '%d:%02d:%05.2f'%(x//3600,x//60%60,x%60)
def wrap(s,n):
    if len(s)<=n:return s
    k=min((abs(m.start()-len(s)/2),m.start()) for m in re.finditer(' ',s))[1];return s[:k]+'\\N'+s[k+1:]
with open('pod.ass','w') as f:
    f.write('[Script Info]\nPlayResX: 1920\nPlayResY: 1280\nScaledBorderAndShadow: yes\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: E,DejaVu Sans,37,&H00FFFFFF,&H00000000,&H00000000,1,1,0,0,8,40,40,1092\nStyle: P,DejaVu Sans,31,&H0066D0FF,&H00000000,&H00000000,0,1,0,0,2,40,40,12\n[Events]\nFormat: Layer,Start,End,Style,Text\n')
    for k,l in enumerate(L):
        e=L[k+1]['a']-.05 if k+1<len(L) else t
        f.write(f"Dialogue: 0,{ts(l['a'])},{ts(e)},E,{wrap(l['en'],82)}\nDialogue: 0,{ts(l['a'])},{ts(e)},P,{wrap(l['pl'],100)}\n")
print(len(L),'linii',sum(len(l['en'].split()) for l in L),'słów',J['dur'],'s')
