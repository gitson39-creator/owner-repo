# en6: łóżko w witrynie, grudzień 1925 (29.12.2026)
# id | EN | PL | majątek od-do ('-' = bez licznika) | data | pauza po ; @MIEJSCE|co się dzieje
import json,re
S0='''@WITRYNA 1925|śpi, budzi się przed tłumem
a1|You wake up in a store window in New York. It's December 1925, and there are three hundred people watching you sleep.|Budzisz się na wystawie sklepu w Nowym Jorku. Jest grudzień 1925 i trzysta osób patrzy, jak śpisz.|-||.15
a2|But you know everything that's going to happen for the next hundred years. So becoming a billionaire should take about a week, right?|Ale ty wiesz wszystko, co się wydarzy przez następne sto lat. Więc zostanie miliarderem powinno zająć jakiś tydzień, prawda?|-||.45
a3|Well, unfortunately, the guy who starts Nvidia won't be born for another thirty-seven years.|Niestety człowiek, który założy Nvidię, urodzi się dopiero za trzydzieści siedem lat.|-||.2
a4|Apple is fifty years away. And if you're just going to wait for Bitcoin, you'll be a hundred and eight.|Apple jest za pięćdziesiąt lat. A jeśli chcesz po prostu poczekać na Bitcoina, będziesz mieć sto osiem lat.|-||.45
a5|So right now, you've got no money, you've got no shoes, and there's a price tag on your toe.|Więc na razie nie masz pieniędzy, nie masz butów, a na palcu u nogi wisi ci metka z ceną.|0|DEC 1925|.3
a6|So what would you do first?|Więc od czego byś zaczął?|0|DEC 1925|.5
@WITRYNA, DOTTIE|kierowniczka, propozycja
b1|Before you can answer, the manager walks in, and her name is Dottie, and you're in her best bed.|Zanim odpowiesz, wchodzi kierowniczka. Nazywa się Dottie, a ty leżysz w jej najlepszym łóżku.|0|DEC 1925|.3
b2|But she isn't angry, because for the first time since she put that bed in the window, everybody on the street is looking at it.|Ale nie jest zła. Bo pierwszy raz, odkąd wystawiła to łóżko, patrzy na nie cała ulica.|0|DEC 1925|.3
b3|So she offers you five dollars a day to go back to sleep.|Więc proponuje ci pięć dolarów dziennie, żebyś spał dalej.|0|DEC 1925|.9
b4|This really worked, by the way. In 1921, a hypnotist put a woman to sleep in a store window in Arkansas, and they needed the police to hold back the crowd.|To zresztą naprawdę działało. W 1921 hipnotyzer uśpił kobietę na wystawie sklepu w Arkansas i do pilnowania tłumu potrzebna była policja.|0|DEC 1925|.3
b5|And a crowd is worth money. So on the second day, a man named Earl walks in, and he sells cigarettes, so he wants to hang a sign over your bed.|A tłum jest wart pieniądze. Więc drugiego dnia wchodzi niejaki Earl i chce powiesić reklamę nad twoim łóżkiem. Sprzedaje papierosy.|5|DEC 1925|.3
b6|He doesn't have any cash, so he pays you with four hundred dollars of stock in a small company called Philip Morris.|Nie ma gotówki. Więc płaci ci akcjami za czterysta dolarów w małej firmie Philip Morris.|5|DEC 1925|.4
b7|But you're from 2026, so you know exactly what cigarettes do. So you give the stock to a kid outside the window, and you tell him never to smoke.|Ale jesteś z 2026 roku, więc dobrze wiesz, co robią papierosy. Oddajesz więc akcje chłopcu zza szyby i mówisz mu, żeby nigdy nie palił.|5|DEC 1925|.3
b8|His name is Benny. He folds it into a hat.|Ma na imię Benny. Składa z nich czapkę.|5|DEC 1925|1.0
b9|By Friday, you've made twenty-five dollars. So at this rate, you'll be a billionaire in about five hundred and fifty thousand years.|Do piątku masz dwadzieścia pięć dolarów. W tym tempie będziesz miliarderem za jakieś pięćset pięćdziesiąt tysięcy lat.|5-25|DEC 1925|.4
b10|And then, the store across the street puts twins in their window.|A potem sklep naprzeciwko kładzie na wystawie bliźniaczki.|25|DEC 1925|1.1
@WITRYNA, WYNALAZKI|rysuje telefon
c1|So you need something that they can't just copy. And you're from the future, so the obvious thing is to invent something.|Potrzebujesz więc czegoś, czego nie da się tak po prostu skopiować. A skoro jesteś z przyszłości, wystarczy coś wynaleźć.|25|JAN 1926|.3
c2|So you draw a phone, and Dottie asks you how it works, and that's when you realize that you have absolutely no idea.|Rysujesz więc telefon. Dottie pyta, jak to działa. I wtedy dociera do ciebie, że nie masz zielonego pojęcia.|25|JAN 1926|.5
c3|You've used about a thousand inventions in your life, and it turns out that you can't build a single one of them.|Używałeś w życiu z tysiąca wynalazków i okazuje się, że nie umiesz zbudować ani jednego.|25|JAN 1926|.3
c4|Except for one.|Oprócz jednego.|25|JAN 1926|.8
@KUCHNIA W PIWNICY|piecze, przypala, Benny zjada
c5|In real life, nobody published the recipe for chocolate chip cookies until 1938. And the store has a kitchen in the basement.|W rzeczywistości przepis na ciastka z kawałkami czekolady ukazał się dopiero w 1938. A sklep ma w piwnicy kuchnię.|25|JAN 1926|.2
c6|So you burn the first batch, and then you burn the second batch, and Benny eats eleven from the third.|Przypalasz więc pierwszą blachę. Potem drugą. Z trzeciej Benny zjada jedenaście.|25|JAN 1926|.5
@WITRYNA Z PIECEM|zapach na ulicę
c7|Then you push the oven up to the window, you open a little vent to the street, and you let the smell do the rest.|Potem przysuwasz piec do szyby, otwierasz mały otwór na ulicę i resztę robi zapach.|25|FEB 1926|.3
c8|The twins lose their whole crowd before lunch.|Bliźniaczki tracą cały tłum jeszcze przed obiadem.|25|FEB 1926|.6
c9|You sell four thousand cookies a week for two cents each, and you keep about half. So by the next winter, you've got two thousand dollars.|Sprzedajesz cztery tysiące ciastek tygodniowo po dwa centy i połowa zostaje dla ciebie. Więc do następnej zimy masz dwa tysiące dolarów.|25-2000|1926|.3
c10|But it's a cookie, so it isn't exactly a secret. Pretty soon, every bakery in the city is making them, and your two cents turn into one.|Ale to ciastko, więc żadna tajemnica. Wkrótce robi je każda piekarnia w mieście i z twoich dwóch centów robi się jeden.|2000|1927|.3
c11|And that's the problem. Anything you can make, somebody else can copy. But every single one of those cookies needs a chocolate bar.|I to jest problem. Wszystko, co umiesz zrobić, ktoś inny może skopiować. Ale do każdego z tych ciastek potrzebna jest tabliczka czekolady.|2000|1927|.3
@FABRYKA CZEKOLADY|sprzedaje przepis
c12|So you go to the chocolate factory, and you offer them the recipe, so they can print it on the wrapper.|Idziesz więc do fabryki czekolady i proponujesz im przepis, żeby drukowali go na opakowaniu.|2000|OCT 1927|.2
c13|The woman who really invented it is said to have sold those rights for one dollar. You ask for twenty-five thousand.|Kobieta, która naprawdę je wymyśliła, podobno sprzedała te prawa za jednego dolara. Ty chcesz dwudziestu pięciu tysięcy.|2000|OCT 1927|.2
c14|They laugh for quite a while. And then you take the lid off the tray.|Śmieją się dość długo. A potem zdejmujesz pokrywkę z tacy.|2000-27000|OCT 1927|1.2
@MAKLER 1928-29|radio, sprzedaje przed krachem
d1|So now you've got twenty-seven thousand dollars, and you know something that nobody else on Wall Street knows. You know when it ends.|Masz więc dwadzieścia siedem tysięcy dolarów i wiesz coś, czego nie wie nikt inny na Wall Street. Wiesz, kiedy to się skończy.|27000|JAN 1928|.4
d2|So you put all of it into the Radio Corporation of America. And you pay cash, because everybody else is borrowing, and you've seen how this one turns out.|Wkładasz więc wszystko w Radio Corporation of America. I płacisz gotówką. Wszyscy inni pożyczają, ale ty wiesz, jak to się kończy.|27000|JAN 1928|.3
d3|In 1928 alone, it goes from eighty-five dollars to four hundred and twenty.|W samym 1928 kurs rośnie z osiemdziesięciu pięciu dolarów do czterystu dwudziestu.|27000-133000|1928|.3
d4|Everybody tells you to hold on. But you remember exactly one date from history class, and it's October, 1929. So in September, you sell.|Wszyscy mówią, żebyś trzymał. Ale z lekcji historii pamiętasz dokładnie jedną datę: październik 1929. Więc we wrześniu sprzedajesz.|133000-180000|SEPT 1929|.3
d5|You walk out with a hundred and sixty thousand dollars, and a few weeks later, the whole thing comes down behind you.|Wychodzisz ze stu sześćdziesięcioma tysiącami, a kilka tygodni później wszystko wali się za twoimi plecami.|160000|OCT 1929|.5
d6|For once, everything went exactly the way you planned.|Wreszcie wszystko poszło dokładnie tak, jak zaplanowałeś.|160000|OCT 1929|.6
@BANK 1929-30|wpłaca, zamknięte drzwi
e1|So you do the responsible thing, and you put it all in the bank.|Robisz więc to, co rozsądne, i wpłacasz wszystko do banku.|160000|NOV 1929|1.0
e2|It's called the Bank of United States, so it sounds pretty safe. Dottie keeps her money in a coffee can, and you tell her that's adorable.|Nazywa się „Bank of United States”, więc brzmi dość bezpiecznie. Dottie trzyma pieniądze w puszce po kawie. Mówisz jej, że to urocze.|160000|1930|.4
e3|And then, on December eleventh, 1930, you go to take some of it out, and there's a line. And at the front of the line, there's a locked door.|A potem, jedenastego grudnia 1930, idziesz coś wypłacić i jest kolejka. A na początku kolejki są zamknięte drzwi.|160000|DEC 11, 1930|.7
e4|Because everybody remembers the crash. Nobody remembers what happened to the banks.|Bo krach pamiętają wszyscy. Nikt nie pamięta, co stało się z bankami.|160000-0|DEC 11, 1930|.5
e5|There were about four hundred thousand customers, and most of them had to wait years to get even a part of it back. So today, you've got a coat.|Klientów było około czterystu tysięcy i większość latami czekała choćby na część pieniędzy. Więc dzisiaj masz płaszcz.|0|DEC 11, 1930|.5
@WITRYNA 1930, NOC|wraca do łóżka
e6|So you walk back to the store, and Dottie doesn't say anything. She just pulls back the blanket.|Wracasz więc do sklepu. A Dottie nic nie mówi. Tylko odchyla kołdrę.|0|DEC 11, 1930|2.4
@WITRYNA 1933|plansza na prześcieradle
f1|By 1933, nobody's buying beds, because nobody's buying anything. But the store is warm, so people come in, and they sit there all day, and they're really, really bored.|W 1933 nikt nie kupuje łóżek, bo nikt nie kupuje niczego. Ale w sklepie jest ciepło. Ludzie przychodzą więc, siedzą cały dzień i strasznie się nudzą.|0|1933|.3
f2|So one night, you take a bed sheet, and you draw a board on it. Streets. Rent. Little houses. A jail.|Pewnej nocy bierzesz więc prześcieradło i rysujesz na nim planszę. Ulice. Czynsz. Małe domki. Więzienie.|0|1933|.3
f3|By midnight, Earl owns half the city, Dottie's in jail, and nobody has gone home.|O północy Earl ma pół miasta, Dottie siedzi w więzieniu, a nikt nie poszedł do domu.|0|1933|.5
f4|It's Monopoly. In real life, a man named Charles Darrow became a millionaire from it. But a woman named Lizzie Magie had patented her version thirty years earlier, and she got five hundred dollars.|To Monopoly. W rzeczywistości Charles Darrow został dzięki niemu milionerem. Ale Lizzie Magie opatentowała swoją wersję trzydzieści lat wcześniej i dostała pięćset dolarów.|0|1933|.3
f5|So you do it a little differently. You knock on her door, and you split it with her.|Robisz to więc trochę inaczej. Pukasz do jej drzwi i dzielisz się z nią po połowie.|0|1934|.4
f6|The game company says that it's too complicated. So you make five thousand of them by hand, you put them in the window, and they're gone before Christmas.|Firma od gier mówi, że to za skomplikowane. Robicie więc pięć tysięcy sztuk ręcznie, stawiacie na wystawie i znikają przed świętami.|0|DEC 1934|.3
f7|So the game company calls you back, and it turns out that they've always loved it.|Firma od gier oddzwania więc i okazuje się, że zawsze uwielbiała tę grę.|0|DEC 1934|.4
f8|And by 1936, your half is one million dollars.|A do 1936 twoja połowa to milion dolarów.|0-1000000|1936|1.0
@EMPIRE STATE BUILDING|skala: milion to kolano
g1|So let's say that a billion dollars is the Empire State Building. A million dollars gets you up to your knee.|Załóżmy więc, że miliard dolarów to Empire State Building. Milion sięga ci do kolana.|1000000|1936|.9
g2|And then the tax man shows up, because in 1936, the top rate is seventy-nine percent. So actually, it's your ankle.|A potem zjawia się poborca, bo w 1936 najwyższa stawka to siedemdziesiąt dziewięć procent. Więc właściwie to kostka.|1000000-300000|1936|.6
@WITRYNA 1936|rozmowa z Earlem
g3|And that's the real problem. You can't earn a billion dollars, because somebody takes most of it every time. So you have to buy something small, let it get big, and never sell it.|I to jest prawdziwy problem. Miliarda nie da się zarobić, bo za każdym razem ktoś zabiera większość. Trzeba więc kupić coś małego, pozwolić temu urosnąć i nigdy nie sprzedawać.|300000|1936|.3
g4|Earl asks you, like what? And you tell him that you'll know it when you see it.|Earl pyta: „Na przykład co?”. Mówisz mu, że poznasz, jak zobaczysz.|300000|1936|1.0
@MAKLER 1942|akcja na podłodze
h1|It takes you six years. And then, in 1942, you find it on the floor of your old broker's office.|Zajmuje ci to sześć lat. A potem, w 1942, znajdujesz to na podłodze w biurze swojego dawnego maklera.|300000|APRIL 1942|.3
h2|It's a cartoon studio from California. Two years ago, the shares cost twenty-five dollars. But then the war closed off Europe, two of the big movies lost money, and now they're three fifty.|To studio kreskówek z Kalifornii. Dwa lata temu akcje kosztowały dwadzieścia pięć dolarów. Ale wojna odcięła Europę, dwa duże filmy przyniosły straty i teraz są po trzy pięćdziesiąt.|300000|APRIL 1942|.3
h3|The broker says it's a company that draws a mouse, and you say, I know, and you buy every share that he can find.|Makler mówi, że to firma, która rysuje mysz. Mówisz: „Wiem”. I kupujesz każdą akcję, jaką zdoła znaleźć.|300000|APRIL 1942|.4
@WITRYNA 1942-61|nic nie robi
h4|And then, you do the hardest thing you've done so far. Nothing.|A potem robisz najtrudniejszą rzecz do tej pory. Nic.|300000|1942|1.6
h5|For nineteen years.|Przez dziewiętnaście lat.|300000-6000000|1942-1961|2.6
h6|So let's say that by 1961, that's six million dollars. So on the Empire State Building, you've finally made it to the top of the front door.|Załóżmy więc, że do 1961 to sześć milionów dolarów. Na Empire State Building sięgasz więc wreszcie do górnej krawędzi drzwi wejściowych.|6000000|1961|.6
@BUDKA Z HAMBURGERAMI 1961|kupuje udział
i1|And you're sixty now, so you can't just wait for one thing anymore. So you drive out to Illinois, because there's a hamburger stand with two yellow arches, and you'd know it anywhere.|A masz już sześćdziesiąt lat, więc nie możesz czekać tylko na jedną rzecz. Jedziesz więc do Illinois, bo stoi tam budka z hamburgerami z dwoma żółtymi łukami. Wszędzie byś ją poznał.|6000000|1961|.3
i2|It's run by a man named Ray Kroc. He needs two point seven million dollars to buy out the McDonald brothers, and he doesn't have it. So you sell half of your mouse, and you put the money in his window.|Prowadzi ją Ray Kroc. Potrzebuje dwóch milionów siedmiuset tysięcy, żeby wykupić braci McDonald, i nie ma tyle. Sprzedajesz więc pół swojej myszy i kładziesz pieniądze w jego okienku.|6000000-5100000|1961|.3
i3|He asks you what you know about hamburgers. You say, nothing. But I know how this ends.|Pyta, co wiesz o hamburgerach. Mówisz: „Nic. Ale wiem, jak to się skończy”.|5100000|1961|.6
@WITRYNA 1972|łuki naprzeciwko
i4|And you're right again. The mouse gets bigger, and the arches get everywhere. And in 1972, they open one across the street, right where the twins used to be.|I znowu masz rację. Mysz rośnie, a łuki są wszędzie. A w 1972 otwierają się naprzeciwko, dokładnie tam, gdzie kiedyś leżały bliźniaczki.|5100000-60000000|1972|.4
i5|So now nobody looks at Dottie's window anymore. And this time, that's your fault.|Więc teraz nikt już nie patrzy na wystawę Dottie. I tym razem to twoja wina.|60000000|1972|.5
i6|So you buy her the whole building. She says that's very sweet, and that you're going to be late for your billion.|Kupujesz jej więc całą kamienicę. Mówi, że to bardzo miłe i że spóźnisz się na swój miliard.|60000000-59000000|1972|.4
i7|And you almost are. You turn seventy. You turn eighty. And by 1986, you're past the sixtieth floor.|I prawie się spóźniasz. Kończysz siedemdziesiąt lat. Osiemdziesiąt. A w 1986 jesteś już powyżej sześćdziesiątego piętra.|59000000-600000000|1986|.6
@WITRYNA 1987|telefon, miliard, tort, krach
j1|And then, one evening in August of 1987, your accountant calls. One billion dollars.|A potem, pewnego wieczoru w sierpniu 1987, dzwoni twój księgowy. Miliard dolarów.|600000000-1000000000|AUG 1987|1.8
j2|You could tell Dottie right now. But her birthday is October nineteenth, and it would make such a nice present. So you wait.|Mógłbyś powiedzieć Dottie od razu. Ale ma urodziny dziewiętnastego października i to byłby taki ładny prezent. Więc czekasz.|1000000000|AUG 1987|.9
j3|So on Monday, October nineteenth, you walk in with a cake. And everybody's looking at the television.|W poniedziałek, dziewiętnastego października, wchodzisz więc z tortem. A wszyscy patrzą w telewizor.|1000000000|OCT 19, 1987|.8
j4|It turns out that there's another crash. Nobody ever mentioned that one in history class.|Okazuje się, że jest jeszcze jeden krach. O tym na historii nikt nigdy nie wspomniał.|1000000000|OCT 19, 1987|.5
j5|It's the worst day in the history of the stock market. The mouse falls twenty-nine percent, and the hamburgers fall seventeen. They'd already been slipping since August, so by the time you put down the cake, you've got six hundred million.|To najgorszy dzień w historii giełdy. Mysz spada o dwadzieścia dziewięć procent. Hamburgery o siedemnaście. Zsuwały się już od sierpnia, więc zanim odstawisz tort, masz sześćset milionów.|1000000000-600000000|OCT 19, 1987|1.4
j6|You tell Dottie that you were a billionaire. She asks you for how long. You say, for about a day.|Mówisz Dottie, że byłeś miliarderem. Pyta, jak długo. Odpowiadasz: „Jakiś jeden dzień”.|600000000|OCT 19, 1987|.8
j7|And she doesn't say anything. She just pulls back the blanket.|A ona nic nie mówi. Tylko odchyla kołdrę.|600000000|OCT 19, 1987|2.8
@WITRYNA 2026|budzi się młody, kartka w ramce
k1|And when you wake up, there's a crowd outside the window again. But this time, they're all holding phones.|A kiedy się budzisz, za szybą znowu stoi tłum. Ale tym razem wszyscy trzymają telefony.|-||.4
k2|It's 2026. You're twenty-five. And on the wall next to your bed, there's a very old piece of paper in a very expensive frame.|Jest 2026. Masz dwadzieścia pięć lat. A na ścianie obok łóżka wisi bardzo stara kartka w bardzo drogiej ramie.|0|2026|.7
k3|It has fold marks on it, like somebody used to wear it as a hat.|Ma ślady zgięć. Jakby ktoś kiedyś nosił ją jako czapkę.|0|2026|1.4
k4|This store belongs to Benny's granddaughter now. So does the one across the street, and so does most of the street.|Ten sklep należy teraz do wnuczki Benny'ego. Tak samo jak ten naprzeciwko. I większość tej ulicy.|0|2026|.5
k5|Because this part is real. The best stock in America over almost a hundred years wasn't Nvidia, and it wasn't Apple. It was the cigarette company.|Bo to akurat prawda. Najlepszą akcją w Ameryce przez prawie sto lat nie była Nvidia ani Apple. Była nią firma papierosowa.|0|2026|.5
k6|If you had four hundred dollars of it at the end of 1925, and every dividend went back in, then by the end of 2023, before taxes, it was worth more than one billion dollars.|Jeśli miałeś ją za czterysta dolarów pod koniec 1925 i każda dywidenda wracała do środka, to pod koniec 2023, przed podatkami, była warta ponad miliard dolarów.|0|2026|1.6
k7|And it was right there the whole time. It was Benny's hat. It was under the short leg of the table. It was taped over the crack in your window.|I była tam przez cały czas. Była czapką Benny'ego. Leżała pod krótszą nogą stołu. Zaklejała pęknięcie w twojej szybie.|0|2026|.6
k8|You baked, you beat the crash, you made five thousand games by hand, and you waited for sixty-one years. And you'd already had it on day two.|Piekłeś, przechytrzyłeś krach, zrobiłeś ręcznie pięć tysięcy gier i czekałeś sześćdziesiąt jeden lat. A miałeś to już drugiego dnia.|0|2026|.8
k9|And you even had a perfectly good reason. Cigarettes really are a terrible idea. You just knew too much to keep it.|I miałeś nawet bardzo dobry powód. Papierosy naprawdę są okropnym pomysłem. Wiedziałeś za dużo, żeby to zatrzymać.|0|2026|.7
k10|So could you turn a hundred years into a billion dollars? Technically, yes. You need four hundred dollars, about ninety-eight years, and you can never, ever look at it.|Czy da się więc zamienić sto lat w miliard dolarów? Formalnie tak. Potrzebujesz czterystu dolarów, jakichś dziewięćdziesięciu ośmiu lat i nie wolno ci tam nigdy zajrzeć.|0|2026|.9
k11|But Benny never smoked, because somebody told him not to. He got to be a hundred and one.|Ale Benny nigdy nie zapalił, bo ktoś mu tak kazał. Dożył stu jeden lat.|0|2026|1.6
k12|So at least one of your tips from the future really paid off.|Więc przynajmniej jedna twoja rada z przyszłości naprawdę się opłaciła.|0|2026|1.0
k13|And then a salesman leans over the bed. He looks at the tag on your toe, and he asks if you're going to buy it.|A potem nad łóżkiem pochyla się sprzedawca. Patrzy na metkę na twoim palcu. I pyta, czy pan je bierze.|0|2026|4.5'''
M=[];_k=''
for r in S0.split('\n'):
    if r[0]=='@': _k=r[1:].split('|')[0]
    else: M.append(_k)
S='\n'.join(r for r in S0.split('\n') if r[0]!='@')
L=[];t=0.0
for r in S.split('\n'):
    i,en,pl,nw,dt,pad=r.split('|');w=en.split();ws=[len(re.sub(r'\W','',x))+2.2+(2.6 if x[-1] in '.?!' else 1.2 if x[-1]==',' else 0) for x in w];d=len(w)/3.15+.22*sum(x[-1] in '.?!' for x in w)
    d=max(d,1.1);a=t;out=[]
    for x,q in zip(w,ws):out.append([re.sub(r"[^\w']",'',x).lower(),round(a,3)]);a+=q/sum(ws)*d
    v=None if nw=='-' else [int(x) for x in nw.split('-')]
    L.append(dict(id=i,en=en,pl=pl,a=round(t,3),e=round(t+d,3),w=out,nw=v and [v[0],v[-1]],dt=dt));t+=d+.26+float(pad)
if __name__=='__main__':
    J=dict(dur=round(t+.3,2),L=L)
    json.dump(J,open('times.json','w'),ensure_ascii=False);open('times.js','w').write('const TM='+json.dumps(J,ensure_ascii=False))
    def ts(x):return '%d:%02d:%05.2f'%(x//3600,x//60%60,x%60)
    def wrap(s,n):
        if len(s)<=n:return s
        k=min((abs(m.start()-len(s)/2),m.start()) for m in re.finditer(' ',s))[1];return s[:k]+'\\N'+s[k+1:]
    with open('pod.ass','w') as f:
        f.write('[Script Info]\nPlayResX: 1920\nPlayResY: 1280\nScaledBorderAndShadow: yes\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: E,DejaVu Sans,37,&H00FFFFFF,&H00000000,&H00000000,1,1,0,0,8,40,40,1092\nStyle: P,DejaVu Sans,31,&H0066D0FF,&H00000000,&H00000000,0,1,0,0,2,40,40,12\n[Events]\nFormat: Layer,Start,End,Style,Text\n')
        # długie kwestie dzielimy między zdaniami, żeby EN i PL miały najwyżej po 2 linie (pasek ma 200 px)
        from itertools import combinations
        sp=lambda s:re.split(r'(?<=[.?!])\s+(?=[A-ZŻŹĆŚŁÓ„"0-9])',s);ev=0
        for k,l in enumerate(L):
            e=L[k+1]['a']-.05 if k+1<len(L) else t
            E,P=sp(l['en']),sp(l['pl']);C=[(l['en'],l['pl'],0)];n=2
            # różna liczba zdań w EN i PL (sklejone zdania): tnij oba języki proporcjonalnie na końcach zdań lub członów
            if len(E)!=len(P) and max(max(len(c[0]),len(c[1])*.9) for c in C)>150:
                n=2
                while 1:
                    def cz(s,wz):
                        m=[(x.start(),0 if s[x.start()-1] in '.?!' else 9) for x in re.finditer(wz,s)];cut=[0]
                        for q in range(1,n):
                            r=[(abs(p-len(s)*q/n)+kara,p) for p,kara in m if p>cut[-1]];cut.append(min(r)[1])
                        return [s[i:j].strip() for i,j in zip(cut,cut[1:]+[len(s)])]
                    A,B=cz(l['en'],r"(?<=[.?!])\s|(?<=,)\s(?=and |but |so |because |then |if |or )"),cz(l['pl'],r"(?<=[.?!])\s|(?<=,)\s")
                    C=[(A[q],B[q],len(' '.join(A[:q]).split())) for q in range(n)]
                    if max(max(len(c[0]),len(c[1])*.9) for c in C)<=150 or n>3:break
                    n+=1
                n=9
            while max(max(len(c[0]),len(c[1])*.9) for c in C)>150 and n<=len(E)==len(P):
                C=min(([(' '.join(E[i:j]),' '.join(P[i:j]),len(' '.join(E[:i]).split())) for i,j in zip((0,)+q,q+(len(E),))] for q in combinations(range(1,len(E)),n-1)),key=lambda c:max(len(x[0])+len(x[1]) for x in c));n+=1
            for q,(en,pl,i) in enumerate(C):
                a=l['a'] if q==0 else l['w'][i][1]-.05;b=l['w'][C[q+1][2]][1]-.1 if q+1<len(C) else e;ev+=1
                f.write(f"Dialogue: 0,{ts(a)},{ts(b)},E,{wrap(en,82)}\nDialogue: 0,{ts(a)},{ts(b)},P,{wrap(pl,100)}\n")
    print(len(L),'linii',sum(len(l['en'].split()) for l in L),'słów',J['dur'],'s',J['dur']/60)
