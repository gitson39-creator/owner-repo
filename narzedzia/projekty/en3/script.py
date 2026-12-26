# id | narracja EN | podgląd PL | godziny do góry (od,do; s=po zderzeniu, minuty do zatonięcia; '-' bez tablicy) | ocaleni | pauza po
import json,re
S='''a1|You wake up in a tiny bunk, and somebody's foot is in your face.|Budzisz się na ciasnej pryczy, a ktoś trzyma ci stopę na twarzy.|-|0|.1
a2|Your phone has no signal. Your ticket cost seven pounds. And there's a kid staring at you, eating a potato.|Telefon nie ma zasięgu. Bilet kosztował siedem funtów. A jakieś dziecko gapi się na ciebie i je ziemniaka.|-|0|.1
a3|But honestly, it's a really nice ship. It's warm, it's brand new, and everybody's in a great mood.|Ale szczerze mówiąc, to naprawdę ładny statek. Jest ciepło, wszystko nowe i wszyscy mają świetny humor.|-|0|.2
a4|And then you read the lifebelt.|A potem czytasz napis na kole ratunkowym.|-|0|2.2
a5|It's April tenth, 1912. In four days, eleven hours and forty minutes, this ship is going to hit an iceberg.|Jest dziesiąty kwietnia 1912 roku. Za cztery dni, jedenaście godzin i czterdzieści minut ten statek uderzy w górę lodową.|107.67|0|.3
a6|And you're the only person in the world who knows.|I jesteś jedyną osobą na świecie, która o tym wie.|107.67|0|.6
a7|So could you save the Titanic?|Czy udałoby ci się więc uratować Titanica?|-|0|1.3
a8|Here's the score. There will be two thousand, two hundred and seven people on board. In real history, seven hundred and twelve of them live. That's your number to beat.|Oto wynik. Na pokładzie będzie dwa tysiące dwieście siedem osób. W prawdziwej historii przeżywa siedemset dwanaście. To liczba, którą musisz pobić.|107.6|712|.5
b1|Plan one is simple. The Titanic can't sink if it never leaves.|Plan pierwszy jest prosty. Titanic nie zatonie, jeśli nigdy nie wypłynie.|107.6|712|.2
b2|You have ten minutes. So you run down to the dock, grab the thickest rope you can find, and tie the Titanic to the ship next door.|Masz dziesięć minut. Zbiegasz więc na nabrzeże, łapiesz najgrubszą linę, jaką widzisz, i przywiązujesz Titanica do sąsiedniego statku.|107.6|712|.2
b3|The Titanic pulls away. The rope goes tight. And then the other ship starts coming with it.|Titanic odpływa. Lina się napina. I wtedy drugi statek rusza razem z nim.|107.5|712|.6
b4|That part really happened. The Titanic was so big that it sucked another liner off the dock, and they missed each other by a few feet.|To się wydarzyło naprawdę. Titanic był tak wielki, że zassał z nabrzeża inny liniowiec i minęły się o jakiś metr.|107.4|712|.2
b5|The whole mess delays the Titanic by almost an hour. And you are thrilled.|Całe zamieszanie opóźnia Titanica o prawie godzinę. A ty jesteś zachwycony.|107.2-106.8|712|.3
b6|Until you do the math.|Dopóki nie zaczynasz liczyć.|106.8|712|.8
b7|If it had left on time, it might have passed that spot an hour early, and never met the iceberg at all.|Gdyby wypłynął o czasie, mógłby minąć to miejsce godzinę wcześniej i w ogóle nie spotkać góry lodowej.|106.8|712|.3
b8|So you didn't stop the disaster. You made the appointment.|Czyli nie powstrzymałeś katastrofy. Ty ją umówiłeś.|106.7|712|1.2
c1|Okay. Plan two. Just tell the captain.|Dobra. Plan drugi. Po prostu powiedz kapitanowi.|99|712|.2
c2|But the captain eats dinner in first class. You live in third. And between the two, there's a gate.|Ale kapitan je kolację w pierwszej klasie. Ty mieszkasz w trzeciej. A pomiędzy nimi jest krata.|98|712|.3
c3|So you use the oldest trick in the world. You carry a tray.|Używasz więc najstarszej sztuczki świata. Niesiesz tacę.|97|712|.5
c4|And it works. First class has a swimming pool, a squash court, and a gym with an electric camel. Third class has two bathtubs, for seven hundred people.|I to działa. Pierwsza klasa ma basen, kort do squasha i siłownię z elektrycznym wielbłądem. Trzecia klasa ma dwie wanny na siedemset osób.|96|712|.3
c5|Only one person notices you. Her name is Violet, she's a stewardess, and last year she was on the Titanic's sister ship when it crashed into a warship.|Zauważa cię tylko jedna osoba. Ma na imię Violet, jest stewardesą, a rok temu była na siostrzanym statku Titanica, kiedy ten zderzył się z okrętem wojennym.|95.5|712|.2
c6|She's a real person. Remember her.|To prawdziwa postać. Zapamiętaj ją.|95.5|712|.6
c7|You find the captain. You lean in, and you tell him that on Sunday night, at eleven forty, he's going to hit an iceberg.|Znajdujesz kapitana. Nachylasz się i mówisz mu, że w niedzielę o dwudziestej trzeciej czterdzieści uderzy w górę lodową.|95|712|.3
c8|He asks how you could possibly know that.|Pyta, skąd możesz to wiedzieć.|95|712|.5
c9|And you say, I saw the movie.|A ty odpowiadasz: „Widziałem film”.|95|712|1.3
c10|So you show him proof. It's a novel about the biggest ship in the world, which hits an iceberg in April, and doesn't have enough lifeboats. The ship is called the Titan.|Pokazujesz więc dowód. To powieść o największym statku świata, który w kwietniu uderza w górę lodową i ma za mało szalup. Statek nazywa się Titan.|94.8|712|.3
c11|That's a real book. It came out fourteen years before the Titanic.|To prawdziwa książka. Ukazała się czternaście lat przed Titanikiem.|94.8|712|.5
c12|The captain reads the back cover, and says it sounds a bit unrealistic.|Kapitan czyta opis na okładce i mówi, że to trochę mało realistyczne.|94.7|712|.5
c13|And then a large man with a mustache asks to see your ticket.|A potem wielki mężczyzna z wąsami prosi o twój bilet.|94.6|712|.8
d1|He's the ship's policeman, and he locks you in a storeroom, with forty tons of potatoes.|To statkowy policjant. Zamyka cię w magazynie z czterdziestoma tonami ziemniaków.|94|712|.4
d2|One day goes by. Then the lock clicks. And it's the kid.|Mija cały dzień. Potem klika zamek. A w drzwiach stoi to dziecko.|94-70|712|.4
d3|Her name is Nora. She's seven, she's from the bunk above yours, and she can open any door on this ship with a spoon.|Ma na imię Nora. Ma siedem lat, śpi na pryczy nad tobą i otworzy łyżką każde drzwi na tym statku.|70|712|.3
d4|She's moving to New York with her mom and her baby brother. And she asks you if it's true. If the ship is going to sink.|Przeprowadza się do Nowego Jorku z mamą i małym braciszkiem. I pyta cię, czy to prawda. Czy statek zatonie.|69.8|712|.5
d5|And you know the real numbers. Out of every three children in third class, two didn't make it.|A ty znasz prawdziwe liczby. Z każdej trójki dzieci w trzeciej klasie dwoje nie przeżyło.|69.8|712|1.0
d6|So you look at her, and you promise she's going to be fine.|Patrzysz więc na nią i obiecujesz, że nic jej nie będzie.|69.7|712|.4
d7|And now you actually have to do it.|I teraz naprawdę musisz to zrobić.|69.7|712|.7
e1|Plan three. If nobody listens, slow down the ship.|Plan trzeci. Skoro nikt nie słucha, spowolnij statek.|60|712|.2
e2|Down here there are twenty-nine boilers, and they eat more than six hundred tons of coal a day. All of it shoveled by hand.|Tu na dole jest dwadzieścia dziewięć kotłów, które zjadają ponad sześćset ton węgla dziennie. Wszystko przerzucane łopatą.|59|712|.2
e3|So you put on a cap, you walk in, and you tell everybody to take a break.|Zakładasz więc czapkę, wchodzisz i mówisz wszystkim, żeby zrobili sobie przerwę.|58.5|712|.3
e4|And they'd love to. But one of the coal bunkers is on fire.|Chętnie by zrobili. Ale jeden z magazynów węgla się pali.|58.4|712|.8
e5|Also real. The Titanic left the dock already burning, and it burned for days.|To też prawda. Titanic wypłynął z portu, już się paląc, i palił się przez kilka dni.|58.3|712|.3
e6|And there's only one way to put it out. You have to shovel all that burning coal into the boilers.|A ugasić to można tylko w jeden sposób. Trzeba wrzucić cały ten płonący węgiel do kotłów.|58|712|.3
e7|So you spend a full day, personally, making the Titanic go faster.|Spędzasz więc cały dzień na osobistym przyspieszaniu Titanica.|58-34|712|1.1
f1|Plan four. The lookouts don't have binoculars.|Plan czwarty. Marynarze na oku nie mają lornetki.|27|712|.2
f2|An officer got moved off the ship at the last minute, and he went home with the locker key in his pocket.|Jednego oficera w ostatniej chwili zdjęto ze statku i pojechał do domu z kluczem do szafki w kieszeni.|27|712|.3
f3|So you borrow a pair of opera glasses from a countess, and you climb the mast, in the dark, in a hoodie.|Pożyczasz więc lornetkę teatralną od hrabiny i wspinasz się na maszt, po ciemku, w bluzie.|26.5|712|.3
f4|The lookout is so happy he almost cries. He looks left. He looks right. And he says, I can see everything.|Marynarz jest tak szczęśliwy, że prawie płacze. Patrzy w lewo. Patrzy w prawo. I mówi: „Widzę wszystko”.|26|712|.3
f5|He's looking at the first class buffet.|Patrzy na bufet pierwszej klasy.|26|712|.8
f6|And it gets worse. On Sunday night there's no moon, no wind, and no waves. It's a black iceberg, on black water, under a black sky.|A jest jeszcze gorzej. W niedzielną noc nie ma księżyca, wiatru ani fal. To czarna góra lodowa na czarnej wodzie pod czarnym niebem.|25.8|712|.3
f7|You can't zoom in on something you can't see.|Nie da się przybliżyć czegoś, czego nie widać.|25.8|712|.8
g1|And then it's Sunday.|A potem przychodzi niedziela.|14-4|712|.6
g2|All day long, other ships keep sending the same message. Ice. Ice. Ice. Seven warnings.|Przez cały dzień inne statki wysyłają tę samą wiadomość. Lód. Lód. Lód. Siedem ostrzeżeń.|4-2.2|712|.3
g3|And the Titanic doesn't slow down. Because in 1912, nobody slowed down for ice.|A Titanic nie zwalnia. Bo w 1912 roku nikt nie zwalniał z powodu lodu.|2.1|712|.4
g4|So plan five is the radio room. It's run by two guys in their twenties, and mostly, they send postcards for rich people.|Planem piątym jest więc kabina radiowa. Pracuje tu dwóch chłopaków po dwudziestce i głównie wysyłają pozdrowienia od bogaczy.|1.3|712|.2
g5|The machine broke the night before, so they're hundreds of messages behind. And very, very tired.|Poprzedniej nocy sprzęt się zepsuł, więc mają setki wiadomości zaległości. I są bardzo, bardzo zmęczeni.|1.1|712|.3
g6|And then the closest ship around calls them. The Californian. It's stopped, it's surrounded by ice, and it's trying to warn them.|I wtedy odzywa się najbliższy statek w okolicy. Californian. Stoi, otacza go lód i próbuje ich ostrzec.|.8|712|.4
g7|And the Titanic answers. Shut up. I am busy.|A Titanic odpowiada: „Zamknij się. Jestem zajęty”.|.72|712|1.2
g8|That is a real message.|To prawdziwa wiadomość.|.7|712|.6
g9|So this is it. One button, one ship, close enough to save everybody. You dive across the desk, you grab the key, and you realize something.|To jest ta chwila. Jeden przycisk, jeden statek, dość blisko, żeby uratować wszystkich. Rzucasz się przez biurko, łapiesz za klucz i coś do ciebie dociera.|.6|712|.8
g10|You don't know Morse code.|Nie znasz alfabetu Morse'a.|.5|712|1.4
g11|You just sent the word potato.|Właśnie wysłałeś słowo „ziemniak”.|.4|712|.9
g12|And at eleven thirty, the only radio operator on the Californian takes off his headphones, and goes to bed.|A o dwudziestej trzeciej trzydzieści jedyny radiotelegrafista Californiana zdejmuje słuchawki i idzie spać.|.17|712|1.0
h1|You have ten minutes left. And exactly one idea.|Zostało ci dziesięć minut. I dokładnie jeden pomysł.|.16-.12|712|.3
h2|After the disaster, one of the men who designed the Titanic was asked what would have happened if it had just hit the iceberg head on.|Po katastrofie jednego z konstruktorów Titanica zapytano, co by było, gdyby statek po prostu uderzył w górę dziobem.|.12|712|.2
h3|He said the front would be crushed. But the ship would have made it.|Powiedział, że dziób byłby zmiażdżony. Ale statek by dopłynął.|.1|712|.4
h4|What sank the Titanic was the turn.|Titanica zatopił skręt.|.09|712|1.0
h5|So your last plan is the worst plan anyone has ever had. Don't turn.|Twój ostatni plan to najgorszy plan w dziejach. Nie skręcaj.|.08-.03|712|.6
h6|You run past the policeman. You run past the captain's door. And you hear the bell. Three times.|Przebiegasz obok policjanta. Przebiegasz obok drzwi kapitana. I słyszysz dzwon. Trzy razy.|.03-.012|712|.6
h7|Iceberg. Right ahead.|Góra lodowa. Na wprost.|.0105|712|.9
h8|You grab the wheel, and you hold it straight. Five men are pulling on you, and you don't let go.|Łapiesz ster i trzymasz go prosto. Ciągnie cię pięciu ludzi, a ty nie puszczasz.|.009-.005|712|.5
h9|And then you remember who sleeps at the front of the ship.|I wtedy przypominasz sobie, kto śpi na dziobie statku.|.005-.004|712|1.0
h10|The guys from the boiler room. The ones you shoveled coal with.|Chłopaki z kotłowni. Ci, z którymi przerzucałeś węgiel.|.004-.003|712|.8
h11|You let go for one second.|Puszczasz na jedną sekundę.|.002-.001|712|1.0
h12|And the ship turns.|I statek skręca.|0|712|2.4
i1|It doesn't even feel like a crash. In first class, somebody's drink wobbles.|To nawet nie przypomina zderzenia. W pierwszej klasie komuś drży drink.|s160|712|.6
i2|But six compartments are open to the sea, and the Titanic can only survive four. So a new clock starts. Two hours and forty minutes.|Ale woda wlewa się do sześciu przedziałów, a Titanic przetrwa zalanie najwyżej czterech. Rusza więc nowy zegar. Dwie godziny i czterdzieści minut.|s160-150|712|.4
i3|You lost the ship. So stop trying to save the ship.|Statek przepadł. Przestań więc ratować statek.|s140|712|.6
i4|There are twenty lifeboats, with seats for eleven hundred and seventy-eight people. In real history, they left with more than four hundred seats empty.|Jest dwadzieścia szalup, a w nich miejsca dla tysiąca stu siedemdziesięciu ośmiu osób. W prawdziwej historii odpłynęły z ponad czterystoma pustymi miejscami.|s120|712|.4
i5|That's the last plan. Fill every seat.|Oto ostatni plan. Zapełnij każde miejsce.|s110|712|.7
i6|But nobody wants to get in. The ship is warm, the lights are on, and the band is playing. The lifeboat is a wooden bucket, hanging over a black hole.|Ale nikt nie chce wsiadać. Na statku jest ciepło, światła świecą, orkiestra gra. A szalupa to drewniane wiadro nad czarną dziurą.|s100|712|.3
i7|The first boat has room for sixty-five. It's about to leave with twenty-eight.|W pierwszej szalupie jest miejsce dla sześćdziesięciu pięciu osób. Zaraz odpłynie z dwudziestoma ośmioma.|s95|712|.3
i8|So you put a velvet rope in front of it, and you say, sorry, this one's very exclusive.|Stawiasz więc przed nią aksamitny sznur i mówisz: „Przykro mi, ta jest bardzo ekskluzywna”.|s93|712|.8
i9|Sixty-five.|Sześćdziesiąt pięć.|s92|749|.8
i10|The next one has forty seats, and in real history it left with twelve people. Not tonight.|Następna ma czterdzieści miejsc, a w prawdziwej historii odpłynęła z dwunastoma osobami. Nie dzisiaj.|s88|777|.5
i11|And then a hand grabs your shoulder. It's the policeman. He's been chasing you for four days.|I wtedy czyjaś ręka łapie cię za ramię. To policjant. Goni cię od czterech dni.|s85|777|.5
i12|He looks at you. He looks at the deck, and it's tilting. And he says, what do you need?|Patrzy na ciebie. Patrzy na pokład, a pokład się przechyla. I mówi: „Czego potrzebujesz?”|s83|777|1.1
j1|But the boats are filling up with the wrong end of the ship. And that's when it hits you.|Ale szalupy zapełnia nie ten koniec statku. I wtedy to do ciebie dociera.|s78|840|.3
j2|Where's Nora?|Gdzie jest Nora?|s77|840|1.2
j3|Third class is all the way at the bottom, at the end of a maze. Nobody has shown them the way out, and half the signs are in a language they can't read.|Trzecia klasa jest na samym dole, na końcu labiryntu. Nikt nie pokazał im wyjścia, a wielu z nich nie potrafi przeczytać tabliczek po angielsku.|s70|840|.3
j4|So everybody on the ship is running up. And you run down.|Wszyscy na statku biegną więc w górę. A ty biegniesz w dół.|s66|840|.5
j5|The water is already on the stairs. It's below freezing. You go left. You go right. And you hit a locked gate.|Woda jest już na schodach. Ma temperaturę poniżej zera. Skręcasz w lewo. Skręcasz w prawo. I trafiasz na zamkniętą kratę.|s62-58|840|.7
j6|There's nobody. Just water, and the lights flickering.|Nie ma nikogo. Tylko woda i migające światła.|s57|840|1.0
j7|And then, from the other side, you hear a spoon.|I wtedy z drugiej strony słyszysz łyżkę.|s56|840|1.8
j8|It's Nora. And behind her is everybody. Hundreds of people, holding hands, all the way down the hall. She's been opening doors since midnight.|To Nora. A za nią są wszyscy. Setki ludzi trzymających się za ręce, przez cały korytarz. Od północy otwiera kolejne drzwi.|s55|840|.4
j9|She just doesn't know the way up. But you do. Because for one night, you carried a tray.|Nie zna tylko drogi na górę. Ale ty ją znasz. Bo przez jeden wieczór nosiłeś tacę.|s54|840|.6
j10|Through the kitchen. Past the swimming pool. Past the camel. And right up the grand staircase.|Przez kuchnię. Obok basenu. Obok wielbłąda. I prosto w górę głównymi schodami.|s50-42|840|.5
j11|And the boats go down full. Nine hundred. A thousand. Eleven hundred.|I szalupy schodzą na wodę pełne. Dziewięćset. Tysiąc. Tysiąc sto.|s40-20|840-1100|.5
j12|Until there's one boat left. And in that boat, there's one seat.|Aż zostaje jedna szalupa. A w tej szalupie jedno miejsce.|s18|1177|1.0
j13|Nora is already in, with her mom and her brother. She's holding out her hand. And she says, that one's yours.|Nora już w niej siedzi, z mamą i bratem. Wyciąga rękę. I mówi: „To twoje”.|s16|1177|.8
j14|And behind you, there's a boy from the boiler room. He can't be more than eighteen.|A za tobą stoi chłopak z kotłowni. Nie ma więcej niż osiemnaście lat.|s15|1177|1.2
j15|Eleven hundred and seventy-eight. Every single seat.|Tysiąc sto siedemdziesiąt osiem. Każde miejsce.|s14|1178|1.0
j16|Nora yells that you promised. And you tell her, I promised you'd be fine.|Nora krzyczy, że obiecałeś. A ty mówisz: „Obiecałem, że tobie nic nie będzie”.|s13|1178|1.4
k1|The band keeps playing. That's real, too.|Orkiestra gra dalej. To też prawda.|s8|1178|1.2
k2|At two twenty in the morning, the lights go out.|O drugiej dwadzieścia w nocy gasną światła.|s0|1178|3.2
k3|Eleven hundred and seventy-eight. That's four hundred and sixty-six more people than history saved. And more than a thousand who still had nowhere to sit.|Tysiąc sto siedemdziesiąt osiem. To o czterysta sześćdziesiąt sześć osób więcej, niż ocaliła historia. I ponad tysiąc takich, dla których wciąż zabrakło miejsca.|-|0|1.0
k4|You close your eyes. And you wake up in your own bed.|Zamykasz oczy. I budzisz się we własnym łóżku.|-|0|.5
k5|You grab your phone, and you search for one name. And there she is. Nora. A hundred and one years old.|Łapiesz telefon i wpisujesz jedno imię. I jest. Nora. Sto jeden lat.|-|0|.4
k6|Still holding the spoon.|Wciąż trzyma łyżkę.|-|0|2.0
l1|So could you save the Titanic? The ship, probably not. But the Titanic didn't just run out of time. It ran out of seats.|Czy udałoby ci się więc uratować Titanica? Statek raczej nie. Ale na Titanicu zabrakło nie tylko czasu. Zabrakło miejsc.|-|0|.3
l2|After that night, the rules changed. A seat for every person, and somebody listening to the radio, all night long.|Po tamtej nocy zmieniono zasady. Miejsce dla każdego i ktoś, kto słucha radia przez całą noc.|-|0|.6
l3|So you put down the phone, and you finally go back to sleep.|Odkładasz więc telefon i wreszcie zasypiasz.|-|0|.9
l4|And you wake up with somebody's foot in your face.|I budzisz się z czyjąś stopą na twarzy.|-|0|.9
l5|It's 1916. It's the Titanic's other sister ship. And Violet is already putting on her lifebelt.|Jest 1916 rok. To drugi siostrzany statek Titanica. A Violet już zakłada kamizelkę ratunkową.|-|0|1.2
l6|She looks at you, and she says, oh no. Not you again.|Patrzy na ciebie i mówi: „O nie. Tylko nie ty”.|-|0|4.0'''

L=[];t=0.0
for r in S.split('\n'):
    i,en,pl,ck,sv,pad=r.split('|');w=en.split();ws=[len(re.sub(r'\W','',x))+2.2+(2.6 if x[-1] in '.?!' else 1.2 if x[-1]==',' else 0) for x in w];d=len(w)/2.8+.25*sum(x[-1] in '.?!' for x in w)
    d=max(d,1.4);a=t;out=[]
    for x,q in zip(w,ws):out.append([re.sub(r"[^\w']",'',x).lower(),round(a,3)]);a+=q/sum(ws)*d
    s=ck.startswith('s');c=None if ck=='-' else [float(x) for x in ck.lstrip('s').split('-')];v=[int(x) for x in sv.split('-')]
    L.append(dict(id=i,en=en,pl=pl,a=round(t,3),e=round(t+d,3),w=out,ck=c and [c[0],c[-1]],sink=s,sv=[v[0],v[-1]]));t+=d+.26+float(pad)
J=dict(dur=round(t+.3,2),L=L)
json.dump(J,open('times.json','w'),ensure_ascii=False);open('times.js','w').write('const TM='+json.dumps(J,ensure_ascii=False))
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
