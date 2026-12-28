# id | narracja EN | podgląd PL | majątek od,do ('-' = bez licznika) | data na liczniku | pauza po
import json,re
S='''a1|You fall asleep on the subway, and you wake up in 1926.|Zasypiasz w metrze i budzisz się w 1926 roku.|-||.9
a2|There's a hundred dollars in your pocket, which is about what a factory worker makes in a month.|W kieszeni masz sto dolarów, czyli mniej więcej tyle, ile robotnik zarabia w miesiąc.|100|SEPT 1926|.2
a3|And you know everything that's going to happen for the next hundred years. So all you have to do is become a billionaire.|I wiesz wszystko, co się wydarzy przez następne sto lat. Musisz więc tylko zostać miliarderem.|100|SEPT 1926|.3
a4|How hard can that be? You took history.|To chyba nic trudnego? Miałeś przecież historię w szkole.|100|SEPT 1926|.6
a5|So before you forget anything, you write down everything you know about the 1920s on your arm.|Zanim więc cokolwiek zapomnisz, zapisujesz na ręce wszystko, co wiesz o latach dwudziestych.|100|SEPT 1926|.3
a6|It takes eleven seconds.|Zajmuje ci to jedenaście sekund.|100|SEPT 1926|1.2
a7|Five things. Twelve years of school, and you have five things.|Pięć rzeczy. Dwanaście lat szkoły i masz pięć rzeczy.|100|SEPT 1926|.5
a8|A boxer. A baseball player. A pilot. The radio. And the exact day the stock market crashes.|Bokser. Baseballista. Pilot. Radio. I dokładny dzień krachu na giełdzie.|100|SEPT 1926|.5
a9|There are about two billionaires on the entire planet, and you'd like to be the third. You've got five facts, and three years.|Na całej planecie jest może dwóch miliarderów, a ty chcesz być trzecim. Masz pięć faktów i trzy lata.|100|SEPT 1926|.9
b1|Fact one. On September twenty-third, the heavyweight champion of the world, Jack Dempsey, fights a man named Gene Tunney.|Fakt pierwszy. Dwudziestego trzeciego września mistrz świata wagi ciężkiej Jack Dempsey walczy z niejakim Gene'em Tunneyem.|100|SEPT 1926|.2
b2|Dempsey punches holes in people. Tunney reads Shakespeare. So pretty much the whole city is betting on Dempsey.|Dempsey robi w ludziach dziury. Tunney czyta Szekspira. Prawie całe miasto stawia więc na Dempseya.|100|SEPT 1926|.3
b3|Now you just need somebody who takes bets. And everybody you ask gives you the same address. It's a hat shop.|Potrzebujesz jeszcze kogoś, kto przyjmuje zakłady. I wszyscy podają ci ten sam adres. To sklep z kapeluszami.|100|SEPT 1926|.5
b4|In the front, Dottie sells hats. In the back, Dottie sells everything else.|Od frontu Dottie sprzedaje kapelusze. Na zapleczu Dottie sprzedaje całą resztę.|100|SEPT 1926|.9
b5|You put a hundred dollars on Tunney, and the whole room goes quiet. And then the whole room starts laughing.|Stawiasz sto dolarów na Tunneya i cała sala milknie. A potem cała sala wybucha śmiechem.|100|SEPT 1926|.5
b6|Dottie writes you a slip. And you sign it without reading it, because you're from 2026, and that's how you sign everything.|Dottie wypisuje ci kwit. Podpisujesz go bez czytania, bo jesteś z 2026 roku i tak podpisujesz wszystko.|0|SEPT 1926|1.0
b7|A hundred and twenty thousand people show up for the fight. And about ten seconds later, so does the rain.|Na walkę przychodzi sto dwadzieścia tysięcy ludzi. A jakieś dziesięć sekund później przychodzi deszcz.|0|SEPT 23, 1926|.3
b8|Dempsey swings, and he misses. For ten rounds, the most dangerous man in the world gets punched in the face by a guy who's basically a librarian.|Dempsey bije i nie trafia. Przez dziesięć rund najgroźniejszy człowiek świata dostaje po twarzy od gościa, który wygląda jak bibliotekarz.|0|SEPT 23, 1926|.4
b9|Tunney wins. And at thirteen to five, your hundred dollars turns into three hundred and sixty.|Tunney wygrywa. A przy kursie trzynaście do pięciu z twoich stu dolarów robi się trzysta sześćdziesiąt.|0-360|SEPT 23, 1926|.6
b10|So that's one fact down, and it's going perfectly. There's only one small thing.|Jeden fakt z głowy i wszystko idzie idealnie. Jest tylko jeden drobiazg.|360|SEPT 23, 1926|.3
b11|You wrote your list in marker. And you've been standing in the rain for an hour.|Listę spisałeś mazakiem. A od godziny stoisz na deszczu.|360|SEPT 23, 1926|1.8
c1|Fact two. The World Series. It's the last game, it's the last inning, and the Yankees are losing by one run.|Fakt drugi. Finał ligi baseballu. Ostatni mecz, ostatnia runda, a Yankees przegrywają jednym punktem.|360|OCT 1926|.2
c2|You could just bet on the other team. But then you'd only double your money, and you've got a billion to get to.|Możesz po prostu postawić na drugą drużynę. Ale wtedy tylko podwoisz pieniądze, a masz przed sobą miliard.|360|OCT 1926|.3
c3|So you tell Dottie exactly how it ends. Babe Ruth, who is built like a refrigerator, is going to try to steal second base. And he's going to get caught.|Mówisz więc Dottie dokładnie, jak to się skończy. Babe Ruth, zbudowany jak lodówka, spróbuje ukraść drugą bazę. I go złapią.|360|OCT 1926|.4
c4|Dottie stops writing. She says that's the dumbest thing she's ever heard, and she'll give you a hundred to one.|Dottie przestaje pisać. Mówi, że nic głupszego nie słyszała, i daje ci sto do jednego.|360-0|OCT 1926|.7
c5|Two outs. Ruth walks to first. And there he is, looking at second base like it's a sandwich.|Dwa auty. Ruth idzie na pierwszą bazę. I oto stoi i patrzy na drugą bazę jak na kanapkę.|0|OCT 10, 1926|.6
c6|Nobody in the stadium thinks he's going to run. His own team doesn't think he's going to run.|Nikt na stadionie nie wierzy, że pobiegnie. Jego własna drużyna w to nie wierzy.|0|OCT 10, 1926|.9
c7|He runs.|Biegnie.|0|OCT 10, 1926|2.6
c8|He's out. The World Series is over. And it's still the only one that ever ended that way.|Złapany. Koniec finału. I do dziś to jedyny finał, który skończył się w ten sposób.|0|OCT 10, 1926|.4
c9|Thirty-six thousand dollars.|Trzydzieści sześć tysięcy dolarów.|0-36360|OCT 10, 1926|1.3
c10|But that's a lot more than Dottie has in the drawer. A bet that big goes to the man behind her. And now he'd like to know your name.|Ale Dottie nie ma tyle w szufladzie. Taki duży zakład trafia do człowieka, który za nią stoi. A on chciałby teraz poznać twoje imię.|36360|OCT 1926|.4
c11|This is Arnold Rothstein. He runs the biggest gambling operation in New York, and people say he once fixed an entire World Series. He's real.|To Arnold Rothstein. Prowadzi największy hazardowy interes w Nowym Jorku i podobno sam kiedyś ustawił cały finał ligi. To prawdziwa postać.|36360|OCT 1926|.4
c12|And he really doesn't like surprises.|I bardzo nie lubi niespodzianek.|36360|OCT 1926|.9
d1|Your next fact isn't until spring. So you check the list, and line four says, rodeo.|Następny fakt przypada dopiero na wiosnę. Sprawdzasz więc listę, a w czwartej linijce jest: rodeo.|36360|NOV 1926|.9
d2|You don't remember anything about a rodeo. But it's in your handwriting, and in November there's a huge rodeo at Madison Square Garden. That can't be a coincidence.|Nie pamiętasz nic o rodeo. Ale to twoje pismo, a w listopadzie w Madison Square Garden jest wielkie rodeo. To nie może być przypadek.|36360|NOV 1926|.3
d3|So you buy it. For twenty-five thousand dollars, you now own thirty cowboys, sixty horses, and a bull named Calvin.|Więc je kupujesz. Za dwadzieścia pięć tysięcy dolarów masz teraz trzydziestu kowbojów, sześćdziesiąt koni i byka o imieniu Calvin.|36360-11360|NOV 1926|.8
d4|On the first night, people show up to protest. On the second night, Calvin does too.|Pierwszego wieczoru ludzie przychodzą protestować. Drugiego wieczoru protestuje też Calvin.|11360|NOV 1926|1.0
d5|He leaves through a wall. He goes down Eighth Avenue, through a bakery, through a wedding, and straight into a hat shop.|Wychodzi przez ścianę. Biegnie Ósmą Aleją, przez piekarnię, przez czyjeś wesele i prosto do sklepu z kapeluszami.|11360|NOV 1926|1.3
d6|By Sunday, you've lost the rodeo, the cowboys, and twenty-five thousand dollars. And you live with a bull.|Do niedzieli tracisz rodeo, kowbojów i dwadzieścia pięć tysięcy dolarów. I mieszkasz z bykiem.|11360|NOV 1926|.7
d7|Dottie asks why anybody would buy a rodeo. So you show her your arm. She looks at it for a very long time, and then she writes something down.|Dottie pyta, po co ktokolwiek miałby kupować rodeo. Pokazujesz jej więc rękę. Patrzy na nią bardzo długo, a potem coś sobie zapisuje.|11360|NOV 1926|1.0
e1|Fact three. It's May, 1927, and a twenty-five-year-old mail pilot named Charles Lindbergh wants to fly from New York to Paris. Alone.|Fakt trzeci. Jest maj 1927 roku i dwudziestopięcioletni pilot pocztowy Charles Lindbergh chce polecieć z Nowego Jorku do Paryża. Sam.|11360|MAY 1927|.3
e2|Six people have already died trying to win that prize. So the odds against him are ten to one.|Sześć osób już zginęło, próbując zdobyć tę nagrodę. Zakłady stoją więc dziesięć do jednego przeciwko niemu.|11360|MAY 1927|.3
e3|You bet everything you have. And this time, Rothstein sits down across from you, so he can watch your face.|Stawiasz wszystko, co masz. I tym razem Rothstein siada naprzeciwko, żeby patrzeć ci w twarz.|11360-0|MAY 1927|.8
e4|The plane takes off on a Friday morning. And now there's nothing you can do, for thirty-three and a half hours.|Samolot startuje w piątek rano. I teraz przez trzydzieści trzy i pół godziny nie możesz nic zrobić.|0|MAY 20, 1927|.5
e5|He didn't take a radio, because it was too heavy. So nobody knows where he is.|Nie zabrał radia, bo było za ciężkie. Nikt więc nie wie, gdzie jest.|0|MAY 20, 1927|.5
e6|He hasn't slept in two days. Somewhere over the ocean, he starts seeing ghosts in the plane, and they give him directions. That's real, he wrote about it later.|Nie spał od dwóch dni. Gdzieś nad oceanem zaczyna widzieć w samolocie duchy, które podają mu kierunek. To prawda, sam to później opisał.|0|MAY 21, 1927|.5
e7|And you know he makes it. You've known it your whole life. But it's four in the morning, there's a gangster looking at you, and you start to wonder.|I wiesz, że mu się uda. Wiesz to od zawsze. Ale jest czwarta rano, gapi się na ciebie gangster i zaczynasz mieć wątpliwości.|0|MAY 21, 1927|.4
e8|Was it Lindbergh who made it? Or was he the one who disappeared?|Czy to Lindberghowi się udało? Czy to on był tym, który zaginął?|0|MAY 21, 1927|1.6
e9|And then, on Saturday evening, a box on Dottie's shelf starts talking. He's in Paris.|I wtedy, w sobotę wieczorem, pudełko na półce Dottie zaczyna mówić. Jest w Paryżu.|0|MAY 21, 1927|1.0
e10|A hundred and fifty thousand people run onto the field. The whole shop is screaming. Your eleven thousand is now a hundred and twenty-four.|Sto pięćdziesiąt tysięcy ludzi wbiega na lotnisko. Cały sklep wrzeszczy. Z twoich jedenastu tysięcy robi się sto dwadzieścia cztery.|0-124960|MAY 21, 1927|.5
e11|And you're just staring at the box. You ask Dottie what that thing is.|A ty wpatrujesz się w to pudełko. Pytasz Dottie, co to takiego.|124960|MAY 21, 1927|.4
e12|She says, it's a radio. Everybody's getting one.|Mówi: „To radio. Wszyscy je teraz kupują”.|124960|MAY 21, 1927|1.0
e13|Radio.|Radio.|124960|MAY 21, 1927|2.0
f1|So you go to Wall Street, and you buy the Radio Corporation of America. The hottest stock in the country. Everybody just calls it, Radio.|Idziesz więc na Wall Street i kupujesz Radio Corporation of America. Najgorętsze akcje w kraju. Wszyscy mówią na nie po prostu: Radio.|124960|JUNE 1927|.3
f2|And here's the best part about the 1920s. You only pay a tenth of the price. Your broker lends you the rest.|I oto najlepsza rzecz w latach dwudziestych. Płacisz tylko jedną dziesiątą ceny. Resztę pożycza ci makler.|124960|JUNE 1927|.3
f3|So with a hundred and twenty-four thousand dollars, you buy more than a million dollars of Radio. If it goes down just ten percent, you lose everything.|Mając więc sto dwadzieścia cztery tysiące dolarów, kupujesz Radio za ponad milion. Jeśli spadnie o zaledwie dziesięć procent, tracisz wszystko.|124960|JUNE 1927|.7
f4|It does not go down.|Nie spada.|124960-300000|1928|.8
f5|In 1928 alone, it goes from eighty-five dollars to four hundred and twenty. And you're holding on with ten times your own money.|W samym 1928 roku skacze z osiemdziesięciu pięciu dolarów na czterysta dwadzieścia. A ty trzymasz się tego za dziesięciokrotność własnych pieniędzy.|300000-4000000|1928|.4
f6|One million. Three million. Seven million. You buy a penthouse. You buy a car. You buy Calvin a better car.|Milion. Trzy miliony. Siedem milionów. Kupujesz apartament na dachu. Kupujesz samochód. Kupujesz Calvinowi lepszy samochód.|4000000-7000000|1928|.8
f7|And every night, you sit with Dottie and complain. You tell her that where you come from, suitcases have wheels. Bread is already sliced. And there's a mouse who owns half of Florida.|I co wieczór siedzisz z Dottie i narzekasz. Opowiadasz, że tam, skąd jesteś, walizki mają kółka. Chleb jest już pokrojony. A pewna mysz jest właścicielką połowy Florydy.|7000000|1928|.3
f8|Dottie never laughs. She just keeps writing.|Dottie nigdy się nie śmieje. Tylko dalej pisze.|7000000|1928|1.0
g1|And then one evening, a car stops next to you, and a door opens. It's not really a question.|I pewnego wieczoru zatrzymuje się przy tobie samochód i otwierają się drzwi. To nie jest pytanie.|7000000|OCT 1928|.5
g2|Rothstein works out of a restaurant called Lindy's. He doesn't drink. He doesn't smoke. And in two years, you've never been wrong.|Rothstein urzęduje w restauracji Lindy's. Nie pije. Nie pali. A ty przez dwa lata ani razu się nie pomyliłeś.|7000000|OCT 1928|.4
g3|Well, except for the bull.|No, poza bykiem.|7000000|OCT 1928|.9
g4|He pushes up your sleeve. Four lines, all crossed out. And then the last one.|Podciąga ci rękaw. Cztery linijki, wszystkie skreślone. I ta ostatnia.|7000000|OCT 1928|.4
g5|And he says, what happens in October?|I mówi: „Co się stanie w październiku?”|7000000|OCT 1928|1.4
g6|If you tell him, he doesn't need you anymore. And people he doesn't need tend to move to the bottom of the river.|Jeśli mu powiesz, przestaniesz być potrzebny. A niepotrzebni zwykle przeprowadzają się na dno rzeki.|7000000|OCT 1928|.5
g7|So you tell him something else. You once watched half of a documentary about him. And you say, on November fourth, don't go to the Park Central Hotel.|Mówisz mu więc coś innego. Obejrzałeś kiedyś połowę dokumentu o nim. I mówisz: „Czwartego listopada nie idź do hotelu Park Central”.|7000000|OCT 1928|.6
g8|He laughs so hard he has to put down his fork. Nobody tells Arnold Rothstein where not to go.|Śmieje się tak, że aż musi odłożyć widelec. Nikt nie będzie mówił Arnoldowi Rothsteinowi, dokąd ma nie iść.|7000000|OCT 1928|.7
g9|On November fourth, 1928, his phone rings. It's about a card game. He puts on his hat, and he walks to the Park Central Hotel.|Czwartego listopada 1928 roku dzwoni jego telefon. Chodzi o grę w karty. Zakłada kapelusz i idzie do hotelu Park Central.|7000000|NOV 4, 1928|1.6
g10|And he never comes back. That really happened.|I już nie wraca. To się wydarzyło naprawdę.|7000000|NOV 4, 1928|.8
g11|You knew. You told him. And it didn't change a thing.|Wiedziałeś. Powiedziałeś mu. I nic to nie zmieniło.|7000000|NOV 1928|1.3
h1|So now there's one line left. The crash. October, twenty-something, 1929. The rain took the rest.|Została więc jedna linijka. Krach. Październik, dwudziesty któryś, 1929. Resztę zabrał deszcz.|7000000-12000000|SEPT 1929|.6
h2|In September, you sell everything. Twelve million dollars. And you bet all of it against the entire stock market.|We wrześniu sprzedajesz wszystko. Dwanaście milionów dolarów. I całość stawiasz przeciwko całej giełdzie.|12000000|SEPT 1929|.4
h3|If prices fall, you win. If they go up, you owe more money than there is in most countries.|Jeśli ceny spadną, wygrywasz. Jeśli wzrosną, jesteś winien więcej pieniędzy, niż mają niektóre kraje.|12000000|OCT 1929|.5
h4|October twenty-first. Nothing. Twenty-second. Nothing. Twenty-third. A little crack.|Dwudziesty pierwszy października. Nic. Dwudziesty drugi. Nic. Dwudziesty trzeci. Małe pęknięcie.|12000000|OCT 21-23, 1929|.7
h5|And on Thursday the twenty-fourth, the bell rings, and the floor falls out.|A w czwartek dwudziestego czwartego dzwoni dzwonek i podłoga się zapada.|12000000-20000000|OCT 24, 1929|1.0
h6|Eleven percent, right at the opening. Everybody is selling, nobody is buying, and the machine that prints the prices is hours behind.|Jedenaście procent na samym otwarciu. Wszyscy sprzedają, nikt nie kupuje, a maszyna drukująca ceny ma kilka godzin opóźnienia.|20000000-45000000|OCT 24, 1929|.3
h7|By lunch, you have sixty million dollars. Dottie says, take it and go home.|W porze obiadu masz sześćdziesiąt milionów dolarów. Dottie mówi: „Bierz i wracaj do domu”.|45000000-60000000|OCT 24, 1929|.4
h8|And you look at your arm. Twenty-something. Is this it?|A ty patrzysz na rękę. Dwudziesty któryś. Czy to już?|60000000|OCT 24, 1929|1.3
h9|And then a man in a very nice suit walks out onto the floor. The biggest banks in New York have given him a pile of money, and he starts buying everything, at the top of his voice.|I wtedy na parkiet wychodzi mężczyzna w bardzo dobrym garniturze. Największe banki Nowego Jorku dały mu górę pieniędzy, a on zaczyna kupować wszystko, na cały głos.|60000000|OCT 24, 1929|.3
h10|And the market turns around. You watch sixty million dollars turn into four, in about an hour.|I giełda zawraca. Patrzysz, jak w jakąś godzinę z sześćdziesięciu milionów robią się cztery.|60000000-4000000|OCT 24, 1929|1.0
h11|You can still walk away with four million dollars. That's more money than anyone in your family has ever seen. Or you can trust a smudge.|Wciąż możesz odejść z czterema milionami. Nikt w twojej rodzinie nie widział takich pieniędzy. Albo możesz zaufać rozmazanej plamie.|4000000|OCT 25, 1929|1.4
h12|You trust the smudge.|Ufasz plamie.|4000000|OCT 27, 1929|1.0
h13|Monday. It drops thirteen percent. It's the worst day in the history of the stock market. So you take everything you just won, and you bet it again.|Poniedziałek. Spadek o trzynaście procent. Najgorszy dzień w historii giełdy. Bierzesz więc wszystko, co właśnie wygrałeś, i stawiasz jeszcze raz.|4000000-90000000|OCT 28, 1929|.6
h14|Ninety million dollars. Dottie has stopped telling you to take it.|Dziewięćdziesiąt milionów dolarów. Dottie przestała mówić, żeby je brać.|90000000|OCT 28, 1929|.9
h15|Tuesday. October twenty-ninth.|Wtorek. Dwudziesty dziewiąty października.|90000000|OCT 29, 1929|1.3
h16|Sixteen million shares. There are companies that nobody will buy, at any price. That day, fourteen billion dollars disappears.|Szesnaście milionów akcji. Są firmy, których nikt nie chce kupić za żadną cenę. Tego dnia znika czternaście miliardów dolarów.|90000000-640000000|OCT 29, 1929|.4
h17|And one of them is yours.|A jeden z nich jest twój.|640000000-1000000000|OCT 29, 1929|3.6
i1|One billion dollars. It took you three years, one month, and six days.|Miliard dolarów. Zajęło ci to trzy lata, jeden miesiąc i sześć dni.|1000000000|OCT 29, 1929|.8
i2|So the next morning, you put on a nice hat, and you go to collect it.|Następnego ranka zakładasz więc elegancki kapelusz i idziesz go odebrać.|1000000000|OCT 30, 1929|.5
i3|The first broker is closed. The second broker is carrying out the furniture. The third broker asks if you could lend him twenty dollars.|Pierwszy makler ma zamknięte. Drugi makler wynosi meble. Trzeci makler pyta, czy nie pożyczysz mu dwudziestu dolarów.|1000000000|OCT 30, 1929|.9
i4|And that's when you finally do the math. When you win a bet, somebody has to pay you. And you just bet against everybody.|I dopiero wtedy naprawdę to liczysz. Kiedy wygrywasz zakład, ktoś musi ci zapłacić. A ty założyłeś się ze wszystkimi.|1000000000|OCT 30, 1929|1.0
i5|A real trader named Jesse Livermore made about a hundred million dollars in that crash, and it got him so many death threats that he hired a bodyguard.|Prawdziwy gracz, Jesse Livermore, zarobił w tamtym czasie około stu milionów dolarów i dostał tyle gróźb, że wynajął ochroniarza.|1000000000|OCT 30, 1929|.3
i6|You wanted ten times that. And there just wasn't that much money left in the building.|Ty chciałeś dziesięć razy więcej. A w całym budynku po prostu nie zostało tyle pieniędzy.|1000000000-0|OCT 30, 1929|1.2
i7|One broker does pay you. He's very sorry, and he gives you everything he has left. It's a hundred dollars.|Jeden makler ci płaci. Bardzo przeprasza i oddaje ci wszystko, co mu zostało. To sto dolarów.|0-100|OCT 30, 1929|1.6
i8|So you walk back across the city. There's a line in front of every bank. And you knew this was coming for three years. You had it written on your arm. And you never told anybody.|Wracasz więc pieszo przez miasto. Przed każdym bankiem stoi kolejka. A ty wiedziałeś o tym od trzech lat. Miałeś to zapisane na ręce. I nikomu nie powiedziałeś.|100|OCT 30, 1929|1.3
i9|Dottie is packing up the shop, because nobody's buying hats. So you put your hundred dollars on the counter. It won't buy a billion of anything. But it'll pay the rent.|Dottie pakuje sklep, bo nikt już nie kupuje kapeluszy. Kładziesz więc swoje sto dolarów na ladzie. Miliarda z tego nie będzie. Ale starczy na czynsz.|100-0|OCT 30, 1929|.9
i10|And then you go down to the subway, you sit down, and you close your eyes.|A potem schodzisz do metra, siadasz i zamykasz oczy.|0|OCT 30, 1929|2.2
j1|And you wake up in 2026. You've got nine percent battery, and forty-one dollars in the bank.|I budzisz się w 2026 roku. Masz dziewięć procent baterii i czterdzieści jeden dolarów na koncie.|41|2026|.7
j2|So could you become a billionaire if you went back a hundred years? Yes. For about eighteen hours.|Czy można więc zostać miliarderem, cofając się o sto lat? Tak. Na jakieś osiemnaście godzin.|41|2026|1.0
j3|And then somebody sits down next to you. And she's wearing a really nice hat.|I wtedy ktoś siada obok ciebie. I ma naprawdę ładny kapelusz.|41|2026|.9
j4|She says her great-grandmother left very strict instructions. This train, this seat, this exact minute. Because apparently, you never stop talking.|Mówi, że jej prababcia zostawiła bardzo dokładne instrukcje. Ten pociąg, to miejsce, dokładnie ta minuta. Bo podobno buzia ci się nie zamyka.|41|2026|.5
j5|And then she opens a notebook. And you know that handwriting.|A potem otwiera zeszyt. I znasz to pismo.|41|2026|1.0
j6|Page one. Suitcases with wheels. Page two. Bread, already sliced. A mouse who owns half of Florida. Phones with no wires. Movies in your living room.|Strona pierwsza. Walizki na kółkach. Strona druga. Pokrojony chleb. Mysz, która ma pół Florydy. Telefony bez kabla. Filmy w salonie.|41|2026|.4
j7|Two hundred and twelve things. Everything you ever complained about.|Dwieście dwanaście rzeczy. Wszystko, na co kiedykolwiek narzekałeś.|41|2026|.9
j8|You thought you only knew five things about the future. You knew hundreds. You just thought they were too boring to write down.|Myślałeś, że wiesz o przyszłości tylko pięć rzeczy. Wiedziałeś setki. Po prostu wydawały ci się zbyt nudne, żeby je zapisać.|41|2026|1.0
j9|So Dottie took your hundred dollars, she opened the notebook, and she started at the top.|Dottie wzięła więc twoje sto dolarów, otworzyła zeszyt i zaczęła od góry.|100|1930|.4
j10|Bread. Television. A very large swamp in Florida. Wheels. She was never early, and she was never late. She just checked them off, one at a time, for sixty years.|Chleb. Telewizja. Bardzo duże bagno na Florydzie. Kółka. Nigdy nie była za wcześnie ani za późno. Po prostu odhaczała je po kolei, przez sześćdziesiąt lat.|100-2000000000|1930-1990|.8
j11|And then the woman hands you one more piece of paper. It's a betting slip, from 1926. And she says, did you ever actually read this?|A potem kobieta podaje ci jeszcze jeden papier. To kwit z zakładu z 1926 roku. I mówi: „Czy ty to w ogóle kiedyś przeczytałeś?”|41|2026|.8
j12|You did not.|Nie.|41|2026|.9
j13|It says, partners. Fifty-fifty. On everything.|Jest tam napisane: „Wspólnicy. Pół na pół. Od wszystkiego”.|41|2026|1.6
j14|One billion dollars.|Miliard dolarów.|41-1000000041|2026|3.0
j15|And it was the same hundred dollars the whole time. It just needed somebody who was listening.|I to przez cały czas było to samo sto dolarów. Potrzebowało tylko kogoś, kto słucha.|1000000041|2026|1.0
j16|She gives you a form, so they can send you the money. And she gives you a pen. And you sign it.|Daje ci formularz, żeby można było wysłać pieniądze. I daje ci długopis. A ty podpisujesz.|1000000041|2026|.5
j17|Without reading it.|Bez czytania.|1000000041|2026|5.0'''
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
        for k,l in enumerate(L):
            e=L[k+1]['a']-.05 if k+1<len(L) else t
            f.write(f"Dialogue: 0,{ts(l['a'])},{ts(e)},E,{wrap(l['en'],82)}\nDialogue: 0,{ts(l['a'])},{ts(e)},P,{wrap(l['pl'],100)}\n")
    print(len(L),'linii',sum(len(l['en'].split()) for l in L),'słów',J['dur'],'s',J['dur']/60)
