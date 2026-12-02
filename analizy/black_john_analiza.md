# Analiza wzorca: „Black John” (TikTok @benzzstoriezz), 2:06 + outro

Plik: `scratchpad/ref5/ref.mp4` (576×1024, 30 fps, 130,9 s; treść do 126,6 s, potem 4 s planszy TikToka).

## 1. Głos (najważniejsze)
- **Ten sam lektor co we wzorcu „Everyone Is Born With A Million Dollar”** (podobieństwo resemblyzer 0,905; to ten sam twórca). Max (nasz lektor DRAGON/SUPERPOWER) = 0,674 → INNY głos.
- Najbliżej w bibliotece ElevenLabs: Scruffy Duck – Energetic & Raspy (8VJBrRk4O7tFoB5kqxa6) 0,828; Little Dude II 0,805. (Szukanie poszerzone – patrz sekcja 11.)
- Charakter: młody chłopak/nastolatek, jasny, lekko chrapliwy, pewny siebie, „opowiadacz”. NIE piskliwy.
- F0 mediana ~189 Hz (p5 117, p95 311) – rozpiętość ~17 półtonów → żywa intonacja: akcent na słowach kluczowych, podnoszenie na pytaniach („And the scariest part?”), opadanie na końcach zdań, cichszy/wolniejszy na mrocznych zdaniach.
- **Tempo: 235 słów/min** (496 słów w 126,6 s). Przerwy między słowami 0 s, między zdaniami 0,10–0,30 s (max 0,40). Brak dłuższych pauz – ciągły potok, ale naturalny (NIE sztucznie przyspieszony – brak efektu „robota”).
- Dialogi wypowiada ten sam lektor, lekko „aktorsko” (inna intonacja: „You'll never catch me.”, „challenge accepted”, „funny.”).
- Głośność stała (LRA 1,4 LU), całość −20 LUFS (zrzut z TikToka).
- Wniosek dla nas: głos ma brzmieć naturalnie z ElevenLabs w natywnym tempie (lub ustawieniem speed w API), BEZ atempo ×1,27 i BEZ przesuwania tonu – to właśnie dawało „robota”.

## 2. Muzyka i dźwięki
- **Brak muzyki w tle** (tło po separacji demucs −62 dBFS, ~38 dB pod głosem = cisza). Cały film niesie sam głos.
- SFX bardzo oszczędne, tylko w punktach kulminacyjnych:
  - 111,6–113,5 s: szum/glitch (płaskie widmo) gdy komputer „zaczyna migać”.
  - 119,9–120,3 s: niski bas/uderzenie (~60 Hz) z czerwonym błyskiem („I know what you did”).
  - 125,4–127,5 s: najgłośniejsze niskie uderzenie (bass drop / boom) na finałowym „He was watching me.” + czerwone światło.
- Wniosek: cisza + głos = pełna uwaga na historii; dźwięk wchodzi dopiero jako „cios” w zwrotach akcji.

## 3. Historia i jej ułożenie (co trzyma widza)
| czas | funkcja | treść |
|---|---|---|
| 0–4 | HOOK: świat + zagrożenie w 1. zdaniu | „In my town, a mysterious serial killer named Black John…” |
| 4–16 | eskalacja tajemnicy, 3 fakty o złoczyńcy, pytanie retoryczne | znak buźki, policja bezradna, „And the scariest part? He always seems to know…” |
| 16–30 | bohater + jego wyjątkowa umiejętność (lista 4–5 cech, krótkie zdania) | „My name is… not an ordinary detective… My brain is my biggest weapon.” |
| 30–40 | INCYDENT + wyzwanie | wiadomości w kawiarni, „You'll never catch me.” → „challenge accepted” |
| 40–54 | drużyna: szybkie przedstawienie 4 postaci (imię + 1 cecha) z tabliczkami | Tesla (szefowa), Kim (przesłuchujący), Wayne (zabawny/silny), Grace (komputery) |
| 54–61 | konflikt / niedowierzanie | „You think you can catch Black John?” „No, I know I can.” |
| 61–82 | dedukcja krok po kroku (detale, które inni pomijają) | plama po kawie, kubek po złej stronie, pusta szuflada |
| 82–106 | sprytny plan + triumf | pusta teczka, „funny… I never said the document contained a name” |
| 106–113 | fałszywe zwycięstwo → ZWROT | „just when we thought…”, komputer miga |
| 113–126 | podwójny cliffhanger, osobisty | „Good job… you're still playing my game”, „I know what you did years ago”, „He was watching me.” |
- Zasady: każde zdanie albo dodaje informację, albo podnosi stawkę. Co 10–15 s nowy „haczyk” (pytanie, wyzwanie, zwrot). Bohater kompetentny i pewny siebie (satysfakcja). Konkretne, wizualne detale (plama, kubek, teczka). Koniec otwarty, osobisty – widz chce części 2.
- Zdania krótkie (śr. ~10 słów), mowa potoczna, czas przeszły 1. os.

## 4. Montaż / cięcia
- Ujęcie zmienia się średnio co ~0,8–1,5 s, w intro (0–16 s) jeszcze szybciej; najdłuższe ujęcia ~3–4 s tylko przy telewizorze z wiadomościami / ekranie komputera (tekst do przeczytania).
- Każde ujęcie ilustruje DOSŁOWNIE to, co mówi lektor w tej chwili (słowo → obraz: „coffee stain” = zbliżenie plamy, „empty drawer” = szuflada, „computer” = monitor).
- Rodzaje przejść:
  1. Twarde cięcia na słowie kluczowym.
  2. **Przejścia przez obiekt**: kamera „przelatuje” przez włosy/głowę/ramię postaci albo szybko przesuwa się po bliskim obiekcie (rozmyta płaszczyzna zasłania kadr) i odsłania nowe ujęcie (68,0 s włosy, 69,5 s twarz, 71,0 s oko, 77,6 s ramię, 87 s drewno).
  3. Błysk: 1 klatka całego ekranu czerwona (113,5; 120,0) w momencie grozy.
  4. Biały „flash”/prześwietlenie przy zmianie czasu (30,0–30,5 s: ciemność → biel → kawiarnia).
  5. Glitch RGB / aberracja chromatyczna na scenach z komputerem i w finale.

## 5. Ruch kamery
- Kamera NIGDY nie stoi: powolny najazd (push-in) na twarze, łuk/orbita wokół postaci, jazda za idącą postacią (CBI 40–43 s), dron z góry na miasto opadający do ulicy (0–2,3 s – jedno płynne ujęcie), szybkie zbliżenia w kaskadzie na znak buźki (8,5–10 s: 6 coraz bliższych ujęć).
- Częste ekstremalne zbliżenia: oko, usta, kubek, plama, kropla potu – i szerokie ujęcia lokacji jako „oddech”.
- Lekkie kołysanie (handheld) przy napięciu.

## 6. Wygląd, modele, światło
- Styl Roblox premium (blokowe głowy R15), ale z **dopracowanymi modelami**: warstwowe fryzury z teksturą pasm (bardzo charakterystyczne), garnitury z klapami, krawaty, koszule, faktury materiałów.
- Twarze = naklejki 2D: owalne czarne oczy z 2 białymi blikami, cienkie brązowe brwi, usta (uśmieszek, otwarte „o”, zaciśnięte), krople potu. Mina zmienia się w trakcie ujęcia zgodnie z tekstem (uśmiech → szok przy „my smile disappeared”).
- Światło: miękkie GI (Roblox „Future”), łagodne cienie, bloom, głębia ostrości przy zbliżeniach, winieta. Pory dnia: zachód słońca fioletowo-różowy (intro), dzień biuro (zimne, jasne), finał – czerwone światło na złoczyńcy, monitory CAM 02.
- Policyjne koguty: plamy czerwone/niebieskie migające po ścianach (8–12 s) – dynamika nawet w statycznym kadrze.
- Lokacje gęsto zabudowane detalami (biuro z tablicą dowodów, regały, kubki, monitory, plakaty).

### 6a. Pomiary obrazu (wzorzec vs nasze filmy)
| | jasność śr. | kontrast | nasycenie | 95. percentyl jasności |
|---|---|---|---|---|
| wzorzec | 0,48 | 0,17 | **0,25** | 0,80 |
| SUPERPOWER TOWN | 0,57 | 0,24 | **0,57** | 0,95 |
| DRAGON TOWN | 0,59 | 0,20 | 0,42 | 0,98 |
- **Nasze filmy są ponad 2× za bardzo nasycone i mają przepalone biele** → efekt „rysunku dziecka”. Wzorzec: stonowane, naturalne kolory (beż, szarości, cegła, granat), miękki kontrast, żadnych czystych barw podstawowych, biel nigdy nie dochodzi do 1,0.
- Ruch kamery: ~1/3 klatek ma wyraźne przesunięcie obrazu (intro 46–48%, reszta 25–39%); poza tym powolne najazdy/zoom. Ruch spokojny, nie szarpany.

## 7. Grafika na ekranie
- Napisy: JEDNO słowo naraz, biała gruba zaokrąglona czcionka (styl Nunito/Poppins ExtraBold), miękki ciemny cień (bez grubego obrysu), środek poziomo, ~78% wysokości, rozmiar ~6% wysokości kadru; słowa kluczowe większe (pop ×1,2–1,4).
- Tabliczki postaci: ciemnogranatowy prostokąt z kolorową ramką (czerwona = zły, niebieska = drużyna), IMIĘ białe pogrubione + rola mała kolorowa, cienka linia z kropką do głowy postaci. Pojawiają się przy przedstawieniu postaci.
- Teksty w świecie zsynchronizowane z lektorem: TV „BREAKING NEWS / BLACK JHON ATTACKS AGAIN”, „YOU'LL NEVER CATCH ME”, komputer pisze „GOOD JOB, SPONGEBOB” literka po literce dokładnie w tempie mowy, karty podejrzanych pojawiają się jedna po drugiej.

## 8. Animacje
- Postacie: chód, gesty rąk (wskazywanie, uniesienie), obrót głowy, wstawanie (Kim zrywa się i blokuje wyjście), pocenie się. Proste, ale ciągłe – w każdym ujęciu coś się rusza (postać, kamera, światło albo tekst).

## 9. Napięcie i ciekawość (mechanizmy)
1. Pytania retoryczne i zapowiedzi („And the scariest part?”).
2. Obietnica wyzwania („You'll never catch me” → „challenge accepted”).
3. Detale pokazywane w zbliżeniu zanim padnie wniosek – widz próbuje zgadnąć.
4. Fałszywe zwycięstwo tuż przed zwrotem.
5. Zwrot osobisty w ostatnich 5 s + mocny dźwięk + czerwone światło → komentarze „part 2?”.

## 10. Do zastosowania u nas (checklista)
- Lektor naturalny w tempie ~230–235 słów/min, bez atempo/pitch; przerwy 0,1–0,3 s.
- Bez muzyki (albo ledwo słyszalna); SFX tylko w zwrotach; finałowy bass hit.
- Cięcie co ~1 s, każde słowo-klucz = obraz; przejścia przez obiekty; błyski; glitch.
- Kamera zawsze w ruchu; ekstremalne zbliżenia detali.
- Tabliczki z imionami przy przedstawianiu postaci; tekst w świecie pisany w rytm mowy.
- Napisy 1 słowo, biała zaokrąglona czcionka z cieniem, ~78% wysokości.
- Modele: lepsze fryzury (warstwy), ubrania z detalami, mimika zmieniana w ujęciu.
- Historia: hook w 1. zdaniu → 3 fakty → bohater i jego „moc” → wyzwanie → drużyna → śledztwo/dedukcja → triumf → zwrot → osobisty cliffhanger.

## 11. Wynik szukania głosu w ElevenLabs
- Przeszukane ~11 500 publicznych angielskich głosów (8 860 wcześniej + 2 638 nowych, 150+ zapytań). Ten konkretny głos **nie jest publiczny** (prywatny klon twórcy). Najbliższy: **Scruffy Duck – Energetic & Raspy (8VJBrRk4O7tFoB5kqxa6)**; żaden inny głos nie przekracza 0,8.
- Test na identycznym tekście (pierwsze 16 s wzorca): wzorzec czyta go w **16,06 s**; Scruffy v3 naturalnie 19,7 s → wzorzec jest przyspieszony ok. **×1,23 z zachowaniem tonu** (jak „speed” w CapCut). Scruffy v3 stability 0.5 + atempo 1,23 = **16,07 s** i najwyższe podobieństwo (0,857). Podnoszenie tonu (resample) pogarsza dopasowanie (0,79).
- **Ustawienia docelowe:** Scruffy Duck, eleven_v3, stability 0.5 (Natural), similarity 0.8, potem tempo ×1,23 (atempo, bez zmiany tonu), naturalne pauzy z nagrania (NIE skracać ich sztucznie do stałej długości – to dawało „robota”).

## 12. Dziennik ujęć (co widać, jak kamera, jakie światło)
| czas | ujęcie / kamera | światło |
|---|---|---|
| 0,0–2,3 | dron nad miastem o zmierzchu → płynne opadanie na ulicę, postać złoczyńcy idzie w stronę kamery | zachód słońca fiolet/róż, latarnie, ciepłe okna |
| 2,3–3,2 | najazd na twarz z tabliczką BLACK JHON / SERIAL KILLER, uśmieszek | kontra ciepła |
| 3,2 | ekstremalne zbliżenie twarzy (pół twarzy, oko, uśmiech) | |
| 3,3–8,0 | miejsce zbrodni: taśma POLICE LINE, pachołki, obrys kredą, buźka na ceglanym murze; kamera sunie wzdłuż muru | migające koguty: czerwone/niebieskie plamy na ścianach |
| 8,0–10,0 | kaskada coraz bliższych ujęć buźki (6 cięć) | czerwono-niebieskie pulsowanie |
| 10,0–13,0 | policjanci przy radiowozach, szersze ujęcia ulicy | koguty |
| 13,0–16,0 | złoczyńca na dachu obserwuje (zza muru), najazd na twarz | zmierzch |
| 16,0–16,5 | niebo z ptakami (oddech, zmiana tematu) | dzień |
| 16,5–19,0 | bohater idzie chodnikiem, tabliczka SPONGEBOB JANE / DETECTIVE, najazd | dzień, miękkie słońce |
| 19,0–24,0 | ilustracje cech: otwarta książka nad głową, przechodnie, buty w zbliżeniu | |
| 24,0–26,0 | ekstremalne zbliżenie spoconej twarzy (kłamca), potem pewna twarz bohatera | |
| 26–30 | bohater bez broni (gest), zbliżenia twarzy, „mózg” → zbliżenie | |
| 30,0–30,5 | czerń → biały błysk (przejście czasu) | |
| 30,5–33 | kawiarnia: bohater przy stoliku z kawą, ruch kamery wokół | ciepłe wnętrze |
| 33–38 | telewizor: BREAKING NEWS → VICTIM #7 / BLACK JHON ATTACKS AGAIN → YOU'LL NEVER CATCH ME (powolny najazd) | ekran świeci w półmroku |
| 38–40 | śmiech bohatera, „challenge accepted”, przejście przez ramię | |
| 40–43 | CBI HEADQUARTERS: jazda za bohaterem przez wejście do biura | zimne, jasne świetlówki |
| 43–54 | przedstawienie drużyny: każdy członek = 1 ujęcie szerokie + najazd na twarz z tabliczką (TESLA LISON / TEAM LEADER, KIM JONG YUNG, WAYNE BIGSBY / AGENT, GRACE VAN BELT / COMPUTER EXPERT), tablica dowodów z ofiarami | biuro |
| 54–61 | dialog Tesla ↔ bohater: przeciwujęcia, miny (szok, pewność) | |
| 61–65 | nowe miejsce zbrodni (biuro z buźką na ścianie), drużyna szuka | teal ściany, lampa |
| 65–72 | regały/odciski palców, przejście przez włosy, kubek kawy, plama, zbliżenia detali | |
| 72–82 | bohater mówi wnioski (zbliżenie twarzy), pusta szuflada (zbliżenie), Grace przy komputerze | |
| 82–86 | ekran komputera: INBOX → 3 karty podejrzanych pojawiają się kolejno (D. COLE, M. REYES, T. VANCE) | |
| 86–89 | Tesla vs bohater, „different plan” | |
| 89–103 | pokój przesłuchań: 3 podejrzanych przy stole, pusta teczka CONFIDENTIAL, zbliżenia twarzy (zmieszanie, pot) | ciemny szary pokój, lampa z góry, kontrastowo |
| 103–108 | Kim wstaje i blokuje wyjście, Tesla w szoku | |
| 108–113 | „finally found a lead” → laptop miga, glitch RGB | aberracja chromatyczna |
| 113–118 | ekran: biała buźka + napis pisany literka po literce GOOD JOB, SPONGEBOB, czerwony błysk 1 klatki | |
| 118–122 | twarz bohatera (pewna) → czerwona buźka I KNOW WHAT YOU DID YEARS AGO | czerwony błysk |
| 122–124 | twarz: uśmiech znika → szok | |
| 124–126,6 | kamera monitoringu w rogu sufitu (najazd) → czerwony ekran → złoczyńca przed monitorami CAM 02, oświetlony na czerwono, uśmiech, ciemność | czerwone światło, bass hit |

## 13. Przejścia – szczegóły klatkowe
- **Przez włosy** (2034–2057): kamera przyspiesza do przodu w tył głowy (ease-in ~12 klatek), włosy wypełniają kadr (~5 klatek), cięcie wewnątrz na ekstremalne zbliżenie twarzy, które dalej leci w oko (kolejne przejście).
- **Przez oko → czerń → nowa scena z ostrością** (894–923): mrugnięcie (3 klatki zamknięte oczy), najazd w źrenicę, czerń 6–7 klatek, cięcie na prześwietlony, rozmyty kadr (bokeh) i powolne ostrzenie (rack focus) na nową scenę.
- **Glitch → odsłona → czerwony błysk** (3396–3410): 3 klatki pasków RGB, cięcie na buźkę, potem **półprzezroczysta czerwona nakładka 4 klatki** na słowie grozy.
- **Finał** (3720–3797): przyspieszający najazd na czerwoną diodę kamery (20 klatek) aż wypełni ekran → czerwień ciemnieje do czerni (~10 klatek) → rozjaśnienie na złoczyńcę, powolny najazd, czerwony puls 5 klatek na „was watching”, uśmiech rośnie w szeroki na „me”.
- Postacie **mrugają** (3 klatki), miny zmieniają się na słowie.
- Napis: każde nowe słowo wchodzi w 1. klatce większe (~×1,15) i od razu wraca do normy (pop); napisy zostają także na czarnych klatkach.

## 14. Akcenty w głosie (pomiar wysokości/głośności słów)
- Akcentowane: pierwsze słowo zdania („Every”, „My”, „One”, „She”) i przymiotniki/słowa-klucze („mysterious”, „creepy”, „scariest”, „nobody”, „always”, „tiny”, „straight”, „noticed”, „killer”).
- Końce zdań opadają (średnio −1,4 półtonu, do −7,8), pytania idą w górę (+1 do +4 półtonów).
- Dla ElevenLabs v3: interpunkcja (pytajniki, wielokropki, wykrzykniki), krótkie zdania, ewentualnie tagi v3 ([excited], [whispers], [mischievously]) oszczędnie – żeby uzyskać ten sam efekt.

## 15. Animacja postaci i ruch – szczegóły
- Otwarcie: jedno ciągłe ujęcie dźwigowe 0–2,3 s (z wysoka nad dachami, kamera opada i obraca się na ulicę), w kadrze idzie złoczyńca prosto na kamerę, kamera dalej się cofa → płynne „wejście” w historię bez cięcia.
- Gesty ilustrują słowa: „I don't carry a gun” = postać rozkłada ręce (wzruszenie), kamera odjeżdża od twarzy do planu średniego; ręka postaci wjeżdża w obiektyw = przejście („need fancy equipment”).
- Chód: klasyczny chód Roblox (wymach rąk i nóg), postacie wchodzą w kadr i z niego wychodzą.
- Zasada: w każdej klatce coś się rusza – kamera, postać, światło lub tekst.

## 16. Podsumowanie – czego nam brakowało (porównanie z naszymi filmami)
1. Głos: Max przyspieszony + przesunięty ton → „robot”. Wzorzec: głos chłopięcy (≈Scruffy) z naturalną intonacją ×1,23.
2. Kolory: nasze 2× za nasycone i prześwietlone → wzorzec stonowany, realistyczne światło.
3. Muzyka: my – ciągła muzyka; wzorzec – cisza i tylko głos, SFX w zwrotach.
4. Historia: my – lista gagów i prosty twist; wzorzec – detektywistyczne napięcie, bohater z umiejętnością, drużyna z imionami, dedukcja, fałszywe zwycięstwo i osobisty cliffhanger.
5. Montaż: przejścia przez obiekty, błyski, glitch, tabliczki z imionami, ekrany z tekstem pisanym w rytm mowy, mruganie.

## 17. Dodatkowe obserwacje z pełnego przeglądu 6 kl./s (cały film)
- **Zmiana miejsca = przejście przez niebo**: kamera szybko odchyla się w górę na niebo z ptakami/chmurami i opada w nowej lokacji (16,3–17,2 s).
- **Rekwizyty-metafory pojawiają się nad głową** (otwarta książka przy „read people like an open book”, iskierki przy „my brain”).
- Ujęcia nisko przy ziemi (stopy przechodniów przy „tiny details”) – zmiana perspektywy.
- **Dialogi**: przeciwujęcia twarzy, usta otwierają się na sylabach (kłapanie), brwi i oczy reagują, mrugnięcie lub mrugnięcie jednym okiem (wink) na puentę; postać mówiąca dostaje 2–3 s w jednym ujęciu z lekkim najazdem.
- Tabliczka imienia wskakuje w chwili wypowiedzenia imienia (linia „wyrasta” do głowy).
- Pokój przesłuchań: jasna lampa nad stołem, ciemne szare ściany, mocny kontrast – kino noir.
- Para nad kubkiem kawy, unoszące się drobinki (liście, kurz) – żywe tło.
