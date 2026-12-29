# Sposób „INK” — długie filmy 2D „Could You…?” (wzorzec: ends), od 26.12.2026

Analiza: `analizy/ends_analiza.md`. Silnik i próbka: `narzedzia/projekty/en0/`, wynik `styl_ink_test.mp4`. Nie mieszać z Roblox / KING / kreskówką / anime.
Nie kopiować postaci, scen, tekstów ani nazwy kanału „ends”: własny bohater (niebieski, żółta bluza), własne tematy.

## Narzędzie
- NIE Blender: canvas 2D w Chromium. `ink.js` (kontur, kreskowanie, IK), `hero.js` (bohater, tłum), `scene.js` (ujęcia jako funkcja czasu), `render.js <katalog> 30 4` (450 klatek 1080p ≈ 12 s), `snd.py` (muzyka i efekty numpy).
- `render.js <katalog> 1.2,3.4,` = klatki próbne.

## Głos INK
- „Mark - Natural Conversations” `UgBBYS2sOqTuMpoF3BR0`, **eleven_v4**, stability .5, similarity .8, speaker boost, bez przyspieszania (wybrany po teście, użyty w filmie 1).
- Pauzy: „Well.” i przed puentą; 2–5 s samego obrazu po najważniejszych liczbach.

## Scenariusz
- 8–16 min, ~165 słów/min, 2. osoba, czas teraźniejszy, krótkie zdania, spokojny ton. ~14–15 tys. znaków na 16 min.
- Hook do 20 s: sytuacja → przewaga → „should be pretty easy, right?” → pierwsza porażka. Potem pętle: pomysł widza → sukces → liczba → haczyk.
- Licznik na ekranie. Upadek w połowie. Rozwiązanie widoczne od początku. Ostatnie zdanie wraca do hooka.
- Fakty sprawdzone, źródła w opisie, zaznaczone co zmyślone.

## Obraz i montaż
- Bohater: jedyny nasycony kolor, biała obwódka, bez konturu. Tłum kremowy z tuszem. Osobna paleta dla miejsca.
- Nowe zdarzenie co 1–2 s, cięcie średnio co 4–6 s, ciągły wolny ruch kamery, każde zdanie = metafora wizualna, w tle ukryte żarty (kot).
- Dźwięk do każdego ruchu, muzyka milknie przed puentą. −14 do −16 LUFS.

## Dopracować przed pełnym filmem
Obrót głowy i profil, chód po scenie, więcej typów postaci, bogatszy pierwszy plan i cienie, ruch ust, lepsze próbki instrumentów CC0. Próbka jest prostsza od wzorca.

## Silnik pełnego filmu (en1, 26.12.2026) — kopiować jako punkt startu
- `narzedzia/projekty/en1/`: `script.py` → `tts.py` → `voqa.py` → `assemble.py` (times.json ze słowami) → `film.js` (ujęcia przypięte do słów przez `W('seg','słowo')`) → `render.js` → `sound.py` → `mixqa.py` + `asrmix.py` → ffmpeg. Miniatury: `thumb.js`. Pełny render 16 tys. klatek ≈ 5–6 min.
- `sound.py`: muzyka zmienia się co rozdział i milknie przed puentą; efekty przypięte do tych samych słów co obraz; ściszanie pod głosem; ciche tło otoczenia, żeby cisza nie była martwa. Mastering: +3,6 dB i limiter z nadpróbkowaniem → −14,6 LUFS, szczyt −1,7 dBFS.
- Kontrole: przegląd co 50. klatki, skan błysków 1-klatkowych i zamrożeń (różnice klatek 160×90), ASR gotowego miksu względem scenariusza.
- Lekcje: tabliczki rysowane przed bohaterem w kodzie chowają się za jego głową → stawiać z boku; telefon w dłoni: dłoń trzyma dół ekranu, tekst nad dłonią.
- Lekcja (film 1): przegląd klatek co 1,7 s to za mało. Przycięta głowa w 1,3 s wyszła dopiero przy gęstszym. Zawsze przeglądać co 0,5 s i osobno pierwsze 3 sekundy co 0,1 s. Limit wysyłki pliku: 400 MB.

## GĘSTOŚĆ — obowiązkowa od filmu 2 (film 1 odrzucony jako „nudny, nic się nie dzieje”)
- Cel z `python3 narzedzia/projekty/en2/m.py <film> <nazwa>`: piksele w ruchu ≥ 11,8%, pola w ruchu ≥ 45%, martwe klatki ≤ 5%, linie ≥ 21,5%. Nie oddawać filmu poniżej.
- Przed pełnym renderem ZAWSZE `python3 pomiar.py od:do` (en5): ta sama miara, 15 s filmu mierzy się w ok. 12 s. W en5 zmierzyłem ruch dopiero po pełnym renderze i trzeba było renderować drugi raz.
- Długie sceny w jednym miejscu (zasada nadrzędna) robią się martwe, jeśli kamera stoi: `camK` w `en5/stage.js` ma stałe płynięcie (43 px, okres ok. 8 s, zoom ±1,2%), a postacie kołysanie tułowia, głowy i dłoni, mocniejsze przy mówieniu.
- Tło pełne, 4–12 osób w ujęciu, ktoś przechodzi z przodu, każde zdanie = osobny gag z rekwizytem, ujęcia > 5 s dzielić.
- Temat: fantazja, którą widz sam miał, z jasną zasadą i licznikiem (nie wykład). Bohater w tarapatach co kilkanaście sekund.

## KOLEJNOŚĆ PRACY — na stałe
1. Scenariusz → `en2/script.py` (czasy szacowane 165 słów/min, napisy EN+PL w `pod.ass`).
2. Obraz bez dźwięku. Podgląd: obraz 1080p + pasek 200 px pod spodem z tekstem lektora po angielsku i polsku. 0 znaków ElevenLabs.
3. Dopiero po akceptacji: głos, czasy z nagrania, dźwięk, wersja bez paska.

## Silnik en2 (punkt startu kolejnych filmów)
`ink.js` + `chars.js` + `kit.js` (ludzie, tłum, sklepy, atrium, korytarz, strefa jedzenia, pokój, ulica, meble) → `film.js`, `film2.js` (ujęcia `S_('linia','słowo',(u,d,t)=>…)`) → `film_end.js` → `render.js`. `sheet.sh <nazwa> <od> <do> <krok>` = arkusze kontrolne.
- Lewy górny róg (x<450, y<260) zajmuje licznik: nic ważnego tam nie stawiać. `n:0` w `hall` = domyślny tłum, pusty korytarz to `n:.001`.

## TEMAT — zasada od 26.12.2026
Tylko historia: bohater cofa się w czasie, zna przyszłość, ma jeden konkretny cel i liczbę do pobicia. Najpierw 3 pomysły do wyboru albo temat podany przez użytkownika.

## NAPIĘCIE — budowa scenariusza z en3 (Titanic)
- Odliczanie na ekranie przez cały film, potem drugie odliczanie, i liczba do pobicia (712 z 2207).
- Ponumerowane plany, każdy zawodzi z innego, prawdziwego powodu, a porażka pogarsza sytuację.
- 3–4 stałe postacie i drobiazgi z początku (łyżka, taca, ludzie z kotłowni), które wracają jako rozwiązanie.
- W środku decyzja moralna, w której wiedza o przyszłości nie wystarcza. Na końcu ostatnie miejsce i koszt dla bohatera.
- Prawdziwe fakty jako najmocniejsze zwroty („Shut up, I am busy”). Finał zamyka się pętlą i otwiera następną historię.

## Silnik en3 (najnowszy punkt startu)
`en3/ship.js` (statek, pokłady, kotłownia, radio, mostek, łodzie, licznik) + `film.js`, `film2.js`, `film3.js`. `bash rev.sh <nazwa> <od s> <do s>` = po 2 kadry z każdego ujęcia w kilka sekund; oglądać przed pełnym renderem.
- Napisy i dymki: x > 450 przy górze kadru (licznik), dymek nie wyżej niż y = 140 przy zbliżeniu kamery.
- `en3/life.js` (nakładka, wczytywana przed `film_end.js`): kołysanie i powolny ruch kamery, gesty postaci bez podanej pozy, przechodnie na pierwszym planie, mewy, ochrona napisów przed przycięciem i licznikiem. Bez niej film miał 7,7% ruchu, z nią 13,9%. Lista `NOFG` = zbliżenia i sceny ciche bez przechodniów.
- Noc: tusz na granacie znika, więc linie fal rysować jaśniejsze od tła, nie INK.
- Ujęcia krótsze niż 0,9 s wypisać przed renderem (skrypt planu ujęć): zwykle to zły punkt zaczepienia słowa.

## Dźwięk (po akceptacji niemej wersji)
Kolejność: tekst.py → tts.py 1 → voqa.py/voshow.py → assemble.py (czasy z głosu) → shots.js + late.js + arkusz ujęć → render → mk_sound.py/dzwiek.sh → mixqa.py + asrmix.py → montaż. Muzyka z epoki filmu, jeden powracający motyw bohatera, cisza przed największym żartem. Wzór: narzedzia/projekty/en3.

## NOWE ZASADY OBRAZU od filmu 4 (Titanic odrzucony jako tragiczny)
- Tło BEZ czarnego konturu: płaskie plamy, cieniowanie w tym samym kolorze, mgiełka. Tusz tylko na postaciach i rekwizytach w grze.
- Sylwetki mają się różnić na pierwszy rzut oka (beczka, tyczka, trójkąt, gruszka, dziecko). Kreskowanie z boku, nigdy przez twarz.
- Każda scena to gag, który się zmienia: zaczyna się w jednym stanie, kończy w innym. Tabliczka z napisem to nie gag.
- Zakaz sztucznych przechodniów przed kamerą. Nic nie zachodzi na twarz bohatera.
- Nie projektować pod wskaźnik ruchu.

## Silnik en4 (najnowszy punkt startu)
`en4/ink.js` (kreska, tekst) + `art.js`, `hero.js`, `cast.js` (postacie) + `sets*.js` (miejsca) + `core.js` (kamera, licznik, `S_`) → `film1–4.js` → `film_end.js`. Czasy i napisy: `script.py`.
- Przegląd zawsze w tej kolejności: 2–3 kadry z każdego ujęcia → pierwsza klatka po każdym cięciu → 2 klatki na sekundę z gotowego renderu → test skoków i zastygnięć.
- Postać za ladą: jej spódnica i nogi muszą być niżej niż blat, inaczej wygląda, jakby stała na ladzie.
- Tytuł na tablicy: co najmniej 70 px od góry, bo najazd kamery go ucina.
- Licznik zajmuje x<560, y<220 przy kwocie miliarda. Cylinder i ręce w górze też tam wchodzą.
- Pointa z kilkoma postaciami: ten, o kogo chodzi, rysowany na końcu i na środku.
- `cached(klucz, …)`: klucz musi zawierać KAŻDY parametr, od którego zależy tło (błąd z tablicą na zapleczu: raz była, raz jej nie było). Test: `en4/klucze.js`.
- Bohater siedzący za stołem: `nolegs:1`, inaczej spod blatu wystaje pasek butów.
- Klatki z JPG mają matrycę BT.601: przy końcowym kodowaniu przeliczać na BT.709.


## ZASADA NADRZĘDNA od 28.12.2026: WIDZ ZAWSZE WIE, GDZIE JEST BOHATER, KTO TO JEST I CO ROBI
(film 4 odrzucony za „losowe sceny”; pełna analiza: `analizy/ends_analiza.md`, trzecia analiza. Ta sekcja wygrywa z każdą wcześniejszą zasadą tego pliku.)

**Temat**
- Bohater sam zarabia rękami: buduje, sprzedaje, wozi, kupuje. ZAKAZ fabuły, w której tylko obstawia lub ogląda cudze wydarzenia.
- 6–8 dużych miejsc na film. Jeden pomysł na pieniądze = jedno miejsce = jedna osoba. Miejsca, które widz rozpozna bez podpisu.

**Miejsce**
- Najpierw tabela miejsc, potem scenariusz, na końcu ujęcia. Każde ujęcie ma wpisane: miejsce, kto w kadrze, co bohater robi ciałem.
- Wejście do nowego miejsca: lektor nazywa je w pierwszym zdaniu + szeroki kadr z bohaterem + napis w świecie + 2–3 znaki rozpoznawcze.
- Bohater przemieszcza się na ekranie (idzie, jedzie, leci) i niesie rekwizyt z poprzedniego miejsca. Żadnych skoków bez drogi.
- W miejscu zostajemy 20–45 s i dzieje się w nim 5–8 rzeczy po kolei. Zmienia się sytuacja, kadr i stan miejsca, a nie tło.
- Każde miejsce ma własną paletę i układ. ZAKAZ generycznej pierzei jako tła do wszystkiego.
- ZAKAZ promieni, pustej panoramy, wykresu w próżni i ręki na tle. Metafora musi być miejscem (podłoga, ściany, drzwi, bohater w środku) i ma wracać.

**Ludzie**
- Jedno miejsce-dom z jedną osobą, ok. 20% filmu, minimum 8 powrotów, zawsze ten sam kadr i te same rekwizyty. Osoba wchodzi przed 1:30 przez zdarzenie, chce jednej prostej rzeczy, reaguje na każdą wygraną i klęskę, starzeje się z bohaterem.
- Najwyżej 4 inne ważne postacie, każda na stałe w swoim miejscu.

**Progi (sprawdza `python3 narzedzia/analiza_wzorca/licz.py`, przed renderem i po nim)**
- bohater w całości w konkretnym miejscu: min. 75% czasu; wstawki i pustka razem: maks. 8%, sama pustka: maks. 1%;
- średni pobyt: min. 11 s; zmian tła: maks. 7 na minutę; miejsce-dom: min. 18% filmu;
- TEST NIEMY: dla losowych 20 kadrów bez napisów odpowiedź na „gdzie, kto, co robi” musi być oczywista. Jeden niejasny kadr = poprawka.

**Historia (czwarta analiza, 28.12.2026)**
- Test spójnika: między każdymi dwiema scenami da się wstawić tylko „ale” albo „więc”. Jeśli pasuje „a potem”, scena wylatuje.
- Każdy krok: pomysł, który widz sam by miał → powód, czemu to nie takie proste → bohater robi coś rękami → konkretny wynik w dolarach i ile brakuje.
- Klęska w środku wynika z decyzji bohatera. Lekcja z niej steruje następnymi krokami.
- Rozwiązanie finału stoi w kadrze od pierwszej wizyty w miejscu-domu i jest wymienione w każdej epoce.
- Ostatnia scena wraca do przedmiotu lub kłopotu z pierwszej minuty.
- Progi (`en5/sprawdz.py`): so+but+because min. 28 na 1000 słów, zdań od „And” maks. 20, licznik bez niewyjaśnionych skoków. Zero wspólnych ciągów 6 słów z narracją wzoru.
- Pasek z napisami jest POD obrazem: `pad=1920:1280:0:0`. W en5 dałem `0:200` i pasek trafił na górę, a napisy na obraz. Po KAŻDYM kodowaniu obejrzeć klatki z gotowego mp4, nie tylko z odcinków.
- Zasypianie i przejścia w czerń: czerń najwyżej 0,3 s (w en5 było 1,5 s już w 3. sekundzie filmu).
- Pasek mieści najwyżej 2 linie EN + 2 linie PL. Długie kwestie `script.py` dzieli między zdaniami; przed kodowaniem `python3 napisy.py` (8 s) sprawdza, czy nic nie wchodzi na obraz i czy języki się nie stykają. W en5 4-liniowe kwestie wypchnęły polski napis na obraz.


## ZASADY HISTORII od 29.12.2026 (en5 odrzucony jako „najnudniejszy”)
- **Pierwszy kadr jest PO zdarzeniu.** Bohater już w kłopocie, wokół tłum. Zakaz: zasypianie, jazda, siedzenie, czarny ekran, wprowadzenie.
- W pierwszych 12 s ok. 10 różnych zdarzeń w obrazie. Cała sytuacja w jednym zdaniu.
- Cel ≤ 15 s, pierwszy cios ≤ 22 s, zegar ≤ 35 s, pytanie wprost do widza ≤ 40 s.
- Słowa jednoznaczne: sprawdzić każdy rzeczownik, czy nie ma drugiego znaczenia („car”).
- Jedna myśl na film, zapisana jednym zdaniem przed scenariuszem. Każdy rozdział ją sprawdza. Sukces rodzi następną klęskę.
- Krok zaczyna pomysł WIDZA, nie bohatera. Porażka ma jeden konkretny, prawdziwy powód.
- Rozwiązanie w kadrze od 1. minuty i w każdym rozdziale. Rzeczy wracają.
- Zdania średnio 13–15 słów, najwyżej ok. 10% króciutkich, na cios. Cisza 2–3 s PO puencie.
- Kadr zmienia się ok. 20 razy na minutę (pierwsza minuta 25+), ale MIEJSCE zostaje. Mierzyć: `narzedzia/analiza_wzorca/ciecia.py`. Długie ujęcie tylko, gdy coś w nim rośnie.
- Rozdziały łączy przedmiot albo ruch, nie cięcie. Jedna postać z tła żyje własnym życiem i się starzeje.
- Kolor pokazuje stan świata. Prawdziwe historie mają osobną, stałą formę.
- Ten sam widok postępu wraca 3–4 razy. Ostatni kadr zbiera rzeczy z początku.
- Nie wysyłać historii do akceptacji: od razu film niemy (polecenie z 29.12).

## TECHNIKA en6 (29.12.2026), wzór do następnych filmów
- Krótkie ujęcia przez `S_(kwestia, słowo, rysunek)`: 2–4 na kwestię, średnio 2,6 s. Złe słowo-kotwica nie wywraca pliku, tylko wypisuje „SLOWO …”. Pułapka: `S_('j1','one')` bierze PIERWSZE „one” w kwestii, przy powtórkach dawać `['one',1]`.
- Przegląd: `en6/klatki.sh katalog` (początek i koniec każdego ujęcia), `en6/ujecia.py` (jeden zakres), `node klucze.js 0:.36` (część ujęć).
- Rodzaje ujęć na zmianę: miejsce szeroko → zbliżenie twarzy → duży rekwizyt na promieniach (`GAG`) → karta „TRUE STORY” w sepii (`TRUE6`) dla prawdziwych wydarzeń.
- Licznik majątku zmienia się dopiero na słowie, na którym obraz to pokazuje (`NWT`), inaczej zdradza puentę.
- Miniatury (29.12): dużo akcji w kadrze + napis, z którego wiadomo o czym film (cel i stawka, np. „STUCK IN 1925 / MAKE $1 BILLION”). Nie jedno losowe słowo. Wzór: `narzedzia/projekty/en6/thumb6.js`, kontrola w 168×94.
