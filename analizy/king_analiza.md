# Analiza wzorca: „The Invincible King” (Mitrydates VI), short 74 s — wersja 2 (pogłębiona)

Plik od użytkownika: `The_Invincible_King_shorts.mp4`.
Parametry zmierzone (ffprobe): **480×854**, 30 kl/s, H.264 1,15 Mb/s, AAC 128 kb/s, **74,05 s**, wbudowana okładka PNG 1280×720.
Metadane mówią tylko, że plik pobrano z YouTube (enkoder „Google”, Lavf). Każda z 2220 klatek jest inna (brak powtórzonych klatek).

Analiza trwała ponad godzinę (start 07:15:55 UTC 14.12.2026). Co zrobiono:
- obejrzane **wszystkie 2220 klatek** (arkusze 270×480) oraz 10 kl/s na arkuszach z czasem; notatki klatka po klatce są w rozdziale 11;
- 26 klatek w pełnej rozdzielczości 480×854 do detali postaci, twarzy, dłoni, tekstur;
- pomiar ruchu kamery dla każdej klatki (afiniczny model ruchu z OpenCV: przesunięcie, obrót, skala, ostrość);
- wykrycie cięć i przenikań z residuum po kompensacji ruchu;
- kolor: nasycenie i jasność co 2 s, percentyle luminancji, paleta dominująca (k-means);
- dźwięk: separacja głos/podkład (demucs), poziomy co 0,5 s, tonacja i tempo podkładu, wykrywanie SFX (strumień widmowy);
- głos: ASR z czasami słów, F0 i zakres (parselmouth), podobieństwo barwy do 40+ głosów ElevenLabs (resemblyzer);
- napisy: wycinki pasa napisów, pozycja, wysokość, liczba słów na grupę, wyprzedzenie względem mowy;
- research narzędzi autora (rozdział 10).

> Poprawka względem wersji 1: wersja 1 podawała „nowe ujęcie co 0,8–1,5 s (~55 ujęć)” i rozdzielczość 1080×1920. **Oba stwierdzenia były błędne.**
> Pomiary pokazują ok. **14 ciągłych scen** (średnio 5,3 s) połączonych krótkimi przenikaniami. W każdej scenie kamera bez cięcia,
> szarpnięciami i przelotami, przeskakuje na nowy obiekt co ok. 1–2 s. Dlatego wygląda to jak szybki montaż, choć cięć prawie nie ma.

---

## 1. Historia: na czym oparta i jak zbudowana

**Prawdziwy fakt historyczny opowiedziany jak absurdalna anegdota.** Mitrydates VI z Pontu codziennie pił małe dawki trucizn, żeby się uodpornić (stąd słowo „mitrydatyzm”). Pokonany przez Rzymian próbował się otruć, trucizna nie zadziałała, więc kazał zabić się strażnikowi.

| Czas | Blok | Treść | Funkcja |
|---|---|---|---|
| 0,0–5,8 | **HOOK-paradoks** | „Degustator upił łyk i padł martwy. Więc król wypił resztę i poprosił o dolewkę.” | Niemożliwe zdanie, widz musi wiedzieć „dlaczego” |
| 5,9–17,4 | **„You see,” nr 1: retrospekcja** | Ojciec otruty; chłopiec codziennie pije truciznę: „jedna kropla, potem dwie…” | Wyjaśnienie supermocy |
| 17,6–26,8 | **Eskalacja, lista 3+1** | Kucharze, generałowie, nawet synowie; potem otruta cała uczta | Rytm „próba → porażka”, każda pozycja to nowy gag |
| 27,0–30,8 | **Status** | „Przez 25 lat nikt nie mógł go zabić. Nawet armia rzymska.” | Szczyt potęgi |
| 31,0–39,3 | **Zwrot (czas teraźniejszy)** | Syn otwiera bramy, pałac otoczony, nie da się prowadzić w łańcuchach | Upadek |
| 39,5–51,2 | **Próba** | Trucizna w rękojeści miecza, córki umierają pierwsze, on czeka… i czeka | Napięcie |
| 51,4–55,0 | **Ironia** | Choruje, ale nie umiera; Rzymianie wyważają drzwi | Supermoc staje się klątwą |
| 55,1–61,2 | **„You see,” nr 2: współczesna analogia** | Ostry sos: najpierw pali, po roku pijesz z butelki | Zasada wytłumaczona na codziennym przykładzie |
| 61,3–67,0 | **Puenta** | „Nauczył ciało pokonywać truciznę i teraz pokonuje każdą, nawet tę.” | Domknięcie paradoksu |
| 67,2–73,9 | **Ostatni rozkaz** | Podaje miecz strażnikowi: „Kill me.” | Koniec na słowie, bez CTA |

Zasady pisania:
- **273 słowa / 73,9 s = 222 słowa/min** mowy (bardzo gęsto), zdania 3–15 słów, zero wstępu i zero „subscribe”.
- Czas przeszły do zwrotu, potem **czas teraźniejszy** („opens”, „takes out”, „drinks”), co daje poczucie relacji na żywo.
- Konkretne liczby i obrazy, które da się narysować („one drop, then two”, „25 years”, „his two daughters”).
- Każde zdanie jest dosłownie zilustrowane (słowo „cooks” → kucharz na ekranie, „sons” → synowie z tortem).
- Ostatnie zdanie odwraca pierwsze, a film kończy się w ostatniej klatce mowy (73,9 s, bez wyciemnienia).
- Ten sam przepis opisują źródła o kanałach tego typu: niemożliwe pierwsze zdanie → eskalacja → śmieszny moment → „You see…” → zdanie końcowe, które odwraca początek.

## 2. Głos

- ElevenLabs, męski narrator: ciepły, lekko chropowaty, amerykański, „opowiadacz z uśmiechem”.
- **F0 mediana 118 Hz** (p5 83, p95 199 Hz), **zakres 15,1 półtonu**, czyli bardzo ekspresyjna intonacja.
- Pauzy: 27 pauz >0,15 s, mediana 0,20 s, maks. 0,36 s. Nigdy dłuższej ciszy.
- Głośność −14,2 LUFS, LRA 2,5 (mocno skompresowany, równy poziom).
- Podobieństwo barwy (resemblyzer, ten sam tekst testowy, 1 = identyczny):

| Głos / ustawienia | Podobieństwo | F0 | Zakres | Uwagi |
|---|---|---|---|---|
| **Arthur Casual `sfJopaWaOtauCD3HKX6Q`, eleven_v3, stab 0,5, + pausetrim + atempo 1,12** | **0,915** (pełny lektor TURTLE HOUSE) | 102 Hz | 12,7 st | Najbliżej wzorca, 216 sł./min |
| Arthur, eleven_v3, surowy | 0,899 | 102 Hz | 12,3 st | Za wolny (163 sł./min) bez skrócenia pauz |
| Joel | 0,877 | 97 Hz | — | 144 sł./min, za wolny |
| Arthur, multilingual_v2 | 0,876–0,884 | 98–105 Hz | 8,4–10,1 st | Zbyt płaska intonacja |
| Alloway (nasz dotychczasowy głos „kreskówka”) | 0,859–0,864 | 172–175 Hz | — | Wysokość głosu daleko od wzorca |
| Marty | 0,842 | 164 Hz | — | — |
| „Christopher” (nazwa z opisów tego stylu w sieci), najlepszy podgląd | 0,72–0,75 | 125 Hz | 16,8 st | Barwa wyraźnie inna |

Wniosek: w stylu KING używamy **Arthura na eleven_v3** (nie Allowaya). Szczegóły w `sposoby/king.md`.

## 3. Muzyka i dźwięki (zmierzone na rozdzielonych ścieżkach)

- **Podkład ciągły od 0 do końca**, poziom prawie stały: −37…−46 dB RMS na odcinkach 0,5 s; średnio **24,9 dB pod głosem**. Brak duckingu.
- Tonacja: chroma z dominantą **A**, potem D i E (A-dur, harmonia I–IV–V), dopasowanie do profilu Krumhansla 0,77.
- Tempo: autokorelacja obwiedni daje **~117,5 BPM**.
- Pasmo: 47% energii poniżej 150 Hz, 28% w 150–500 Hz, 15% w 0,5–2 kHz. Na spektrogramie: trzymane akordy smyczkowe/padowe 300–900 Hz plus krótkie, szarpane nuty melodii do ~2,5 kHz (pizzicato/marimba). Spokojny, „bajkowy” storytelling, bez perkusji na pierwszym planie.
- **SFX rzadkie, tylko na zdarzenia** (12 wyraźnych transjentów w 74 s): 7,1/7,7 s plusk trucizny · 12,7/13,2 s krople · 29,2 s przelot · 42,2 s uderzenie i syk kwasu · 53,4/53,9/54,6 s walenie w drzwi ×3 · 58,3 s ogień i woda · 63,7 s płomień kosza · 73,5 s mocne uderzenie na „Kill me”.
- Brak whooshów na każdym ruchu kamery i brak ambientu tła.

## 4. Napisy

- **161 grup** po średnio **1,7 słowa**, mediana czasu na ekranie **0,43 s**. Grupa pojawia się **~0,09 s przed** początkiem słowa.
- Pozycja: blok tekstu y 589–620 z 854, czyli **środek na ~70,8% wysokości**, wysokość liter ~3,6% wysokości kadru (~70 px przy 1920).
- **Rozmiar fontu skalibrowany** (szerokość 5 znanych napisów w pełnych klatkach vs ten sam tekst wyrenderowany Montserrat ExtraBold): **33,4–34,2 px przy 480 szer. = ~76 px przy 1080 szer.**
- Font Montserrat ExtraBold/Black, biały, cienki ciemny obrys, miękki cień. Bez animacji, bez kolorowania słów, interpunkcja zostaje („kid,”, „palace.”).

## 5. Postacie i modele (detale z pełnych klatek)

**Proporcje i bryły**
- Głowa to **kula** (lekko spłaszczona). Skóra **ciepła, żółto-pomarańczowa**: mediana koloru skóry w wyrenderowanych klatkach (5 twarzy, piksele w obszarze twarzy) to **#F8C675 … #FBD9A1** (nie różowa, nie blada). Dorosły ok. **3,5–4 głowy wzrostu**, dziecko ok. 4 (cienkie, długie nogi).
- Tułów to **beczka/fasolka** węższa od głowy u szczupłych, szersza u grubych (degustator, strażnik). Ręce i nogi to **cienkie tuby**. Ubranie to po prostu kolor i tekstura na tułowiu.
- Dłonie: zaokrąglone „bułki” z kciukiem i **narysowanymi liniami palców**, czasem pierścień; gruby kontur.
- Uszy: małe półkole 3D po bokach głowy, z konturem.
- Włosy: gładka czarna „czapka” z poszarpanym brzegiem (chłopiec), kręcona bryła (córka), łysina z opaską (degustator).
- Brody: 3D futrzane (biała u starca, czarna u dorosłego). Wąsy i białe brwi starca są **narysowane** na teksturze twarzy.
- Korony, diademy, hełmy z grzebieniem, kielichy, miecze to osobne bryły 3D z połyskiem (złoto błyszczy).

**Twarze (najważniejsza cecha stylu)**
- Rysowane 2D na kuli (tekstura). Grube czarne linie: oczy owalne z białkiem i małą źrenicą albo kropki, grube pędzlowe brwi, nos jako linia z dziurką, szerokie usta z rzędem zębów.
- Dodatki: rumieńce, krople potu, łzy, pieprzyk, kropki zarostu, zmarszczki.
- **Mina zmienia się co 0,2–0,6 s**, praktycznie na każde akcentowane słowo (np. 10,8–15,6 s: ok. 12 zmian w 4,8 s).
- Repertuar: smug (przymknięte powieki + uśmieszek), śmiech „^^” z zębami, oczy-spirale, „><” z zaciśniętymi zębami, przerażenie (okrągłe oczy, falista buzia), łzy, sen, smutna podkówka, gniew z zębami, skóra **zielono-żółta po otruciu**.

**Kontur i cieniowanie**
- Gruby kontur (odwrócona powłoka) **tylko na postaciach i ich rekwizytach**; na otoczeniu brak konturu geometrycznego, ale linie krawędzi są **narysowane w teksturach** (runda 2, rozdz. 14). Kolor konturu: ciemny czerwonobrązowy, nie czarny.
- Cieniowanie **miękkie** (nie twarde cel), ciepłe światło kluczowe, rzucane cienie (słońce, pergola).
- Tłum: instancje jednego modelu (legion rzymski, goście uczty, żołnierze z pochodniami).

## 6. Otoczenie, kolor, światło

- **11 różnych scenografii w 74 s**: sala tronowa, nocny taras, spiżarnia, sala uczty, mury miasta, pole z armią, nocna ulica z bramą, nocny dziedziniec, sypialnia, sala z drzwiami, food truck (współczesność).
- Każda scenografia jest **gęsta**: wzory na każdej powierzchni (meander, gwiazdy, półksiężyce, romby, pasy), gobeliny, dywany, kolumny, pochodnie, wazy, girlandy.
- Rekwizyt pierwszego planu w kadrze bardzo często (kielich, amfora, zasłona, słup), nieostry, daje głębię.
- **Pomiar koloru (wzorzec vs nasz stary film k11 „Beer Flood”):**

| Miara | Wzorzec KING | Nasz k11 | Wniosek |
|---|---|---|---|
| Nasycenie, mediana | **0,69** (p25 0,51, p75 0,86) | 0,43 | Nasz obraz był wyblakły |
| Luminancja, mediana | **0,34** | 0,48 | Wzorzec ciemniejszy, „gęstszy” |
| Luminancja p10 / p90 | 0,14 / 0,69 | 0,23 / 0,75 | Wzorzec ma głębokie cienie i mocne światła |

- Paleta dominująca: królewski fiolet #67094C / #6C117F / #2E0A5A, złoto #E2A01A / #D58E27, karmin #9D0D09, skóra #E7D4B4. Noc: fioletowo-niebieska #441595 / #3B20A1 z ciepłymi pochodniami. Dzień: niebo #1FB7F2, piaskowiec #C4A86A.
- Światło: kolorowe źródła praktyczne (pochodnie, świece, księżyc), **bloom** na ogniu, **smugi wolumetryczne**, **DOF z bokeh** w części ujęć, cząsteczki (krople, iskry, gruz, para, ogień).

## 7. Animacja

- Pełne ruchy ciała: picie, upadek sztywno „jak deska”, jedzenie udka, skradanie, płacz, podawanie miecza, osunięcie się.
- Gagi fizyczne: sterczące sztywne nogi trupa, twarz w dziurze drzwi, zionięcie ogniem, kalendarz zrywający kartki, piramida butelek.
- Postacie nigdy nie stoją martwo: oddech, kołysanie, gesty rąk.

## 8. Kamera (zmierzona dla każdej klatki)

- **Nigdy nie stoi**: 1 z 2219 klatek prawie bez ruchu; średni przepływ 6,55 px/klatkę przy szerokości 270 px (2,4% szerokości na klatkę), mediana 5,0, p90 14,6. 67% klatek rusza się szybciej niż 3 px/klatkę.
- Rytm: **62 szybkie szarpnięcia** (mediana 0,28 s, p90 0,63 s) przeplatane wolnym dryfem (mediana 0,57 s, p90 2,3 s). Czyli szarpnięcie co ok. 1,2 s.
- Kierunek: przeważa jazda w prawo (obraz ucieka w lewo) i **ciągły najazd** (skala +8…+112%/s w scenach). Obroty do 5,7°/klatkę na szarpnięciach, holenderski przechył w scenie choroby.
- **Mocny motion blur**: ostrość spada do 0,45× przy szybkim ruchu (korelacja ruch–ostrość −0,57).
- Obiektyw bardzo szeroki (~16–20 mm ekwiwalentu), postacie i rekwizyty dosłownie przy obiektywie (kielich, butelka, łańcuchy), mocne zniekształcenie perspektywy przy ujęciach z dołu.

Profil ruchu scen:

| Scena (s) | Czas | Śr. ruch px/kl | Najazd %/s | Szarpnięcia |
|---|---|---|---|---|
| 0,00–5,65 | 5,7 | 6,0 | +8 | 1 |
| 5,65–9,95 | 4,3 | 8,2 | +16 | 2 |
| 9,95–15,87 | 5,9 | 6,7 | +14 | 2 |
| 15,87–17,30 | 1,4 | 4,2 | +35 | 0 |
| 17,30–21,50 | 4,2 | 9,2 | −4 | 4 |
| 21,50–26,75 | 5,2 | 9,4 | +25 | 2 |
| 26,75–30,75 | 4,0 | 5,6 | +19 | 4 |
| 30,75–34,45 | 3,7 | 6,5 | −24 | 2 |
| 34,45–39,20 | 4,8 | 8,1 | +63 | 2 |
| 39,20–53,00 | 13,8 | 6,3 | +24 | 13 |
| 53,00–54,90 | 1,9 | 5,4 | +112 | 0 |
| 54,90–61,00 | 6,1 | 4,4 | +32 | 0 |
| 61,00–62,75 | 1,8 | 13,8 | +65 | 1 |
| 62,75–74,00 | 11,2 | 5,2 | +15 | 4 |

## 9. Montaż

- **~14 ciągłych scen** (średnio 5,3 s). Granice: 5,65 przenikanie · 9,95 przenikanie · 15,87 cięcie przez zasłonę · 17,3 przenikanie z obrotem/zoomem · 21,5 przenikanie · 26,75 · 30,75 · 34,45 · 39,2 przenikania · 53,0 twarde cięcie · 54,9 przenikanie · 61,0 przenikanie · 62,75 przejście przez słup na pierwszym planie.
- Przenikania trwają **4–6 klatek (0,13–0,2 s)** i zawsze dzieją się w ruchu kamery.
- Twarde cięcia tylko 3 (15,87 · 30,77 · 53,0), każde w punkcie zwrotnym.
- **Przejścia przez obiekt pierwszego planu** (zasłona, słup, drewniana belka) zamiast cięcia.
- W scenie kamera szarpnięciem/przelotem przechodzi na nowy obiekt co ~1–2 s, więc subiektywnie „nowe ujęcie co sekundę”.
- Upływ czasu obrazem: kreski na ścianie, starzenie postaci, kalendarz JAN 1 → DEC 31, piramida butelek.

## 10. Czego używa autor (research + wnioski)

Źródła o tym typie kanału (opisy, nie dowód co do tego konkretnego filmu):
- sozai.app, transkrypcja filmu „Tried making viral cartoon shorts using only Claude”: komercyjny „szablon” oparty na Claude robi takie shorty lokalnie; opis stylu: „a ball for a head with a drawn on face, a little bean body, stick arms and legs”, „the camera's always moving”, napisy „one word at a time”, głos „Christopher”, ~240 słów w 65 s. https://sozai.app/transcript/tried-making-viral-cartoon-shorts-using-only-claude/index.md
- aifire.co: 3D shorty z Claude Code sterującym Blenderem. https://www.aifire.co/p/how-to-make-3d-animated-ai-youtube-shorts-with-claude-code
- mindstudio.ai i picsart.com: Blender MCP, czyli Claude steruje Blenderem przez Pythona. https://www.mindstudio.ai/blog/claude-blender-mcp-real-world-performance · https://picsart.com/blog/create-with-blender-mcp-and-picsart-mcp-in-claude/
- Deklaracje wydajności w tych źródłach to marketing, niezweryfikowane.

Wnioski z obrazu:
- **Blender (Eevee)** sterowany skryptami: bloom, motion blur, DOF, wolumetria, instancje tłumu.
- Postacie z prostych brył + **wymienne tekstury twarzy 2D**; brody i włosy jako osobne siatki; kontur odwróconą powłoką.
- Scenografie i rekwizyty z malowanymi teksturami (część zapewne z gotowych bibliotek modeli).
- **ElevenLabs** (głos), biblioteka muzyki „storytelling” + pojedyncze SFX, napisy Montserrat.
- Ostateczny plik 480×854 to kopia pobrana z YouTube, więc oryginalnej rozdzielczości autora nie znamy.

## 11. Notatki klatka po klatce (10 kl/s, cały film)

| Czas | Co widać |
|---|---|
| 0,0–1,6 | Sala tronowa. Kamera nisko, szeroki kąt, wolny najazd + łuk w prawo. Degustator (łysy, fioletowa opaska, biała toga z fioletową szarfą, rękawiczkowa dłoń) trzyma złoty kielich, mina smug. 1,2–1,5 pije: oczy zamknięte, rumieńce, usta „o”. Na 1. planie nieostry kieliszek wina. Podłoga ze złotych płytek, fioletowy chodnik z meandrem. Tło: czerwone ściany, fioletowe sztandary ze złotymi półksiężycami, misa z ogniem (bloom). Złoty tron z czerwonym medalionem. |
| 1,6–1,9 | Szarpnięcie w prawo odsłania króla: czarna futrzana broda, złota korona z klejnotami, fioletowa szata. Degustator: oczy-spirale, falista buzia. |
| 2,0–2,2 | Degustator „><”, zaciśnięte zęby, głowa robi się zielono-żółta. |
| 2,2–3,0 | Kamera unosi się i patrzy w dół; degustator pada do tyłu sztywno jak deska. |
| 3,0–3,4 | Przelot nad leżącym: sterczące sztywne nogi i ręce trupa na 1. planie, król w tle. |
| 3,4–3,9 | Ten sam ruch kończy się na królu z góry, opuszcza się do twarzy; król unosi kielich. Konfetti/iskry. |
| 4,0–4,9 | Król od dołu: pije z zamkniętymi oczami, śmiech „^^”, potem smug. Kamera krąży. Sztandary, pochodnia, girlandy. |
| 5,0–5,6 | Odjazd w bok: sługa (ciemna skóra, opaska, pot, szeroko otwarte oczy) nalewa z dzbana; król śmieje się z zębami. |
| 5,6–5,9 | Przenikanie 4–5 klatek do nocnego tarasu (retrospekcja). |
| 6,0–7,0 | Taras nocą, jazda L→P. Chłopiec (czarne włosy, złoty diadem, biała tunika) biegnie z czerwonym drewnianym mieczykiem, „^^”. Truciciel w zielonym kapturze, smug. Pergola z pnączami, kolumny jońskie, latarnie-kule, posągi, fioletowe niebo z gwiazdami, posadzka różowo-biała w kwadraty, okrągły stół mozaikowy. |
| 7,0–7,4 | Zbliżenie: truciciel wlewa świecący zielony płyn z fiolki do złotego kielicha (krople, poświata). Ciepłe światło z lewej, fioletowe otoczenie. |
| 7,5–7,9 | Szarpnięcie do ojca (biała futrzana broda, korona) — pije; na 1. planie nieostra amfora czerwonofigurowa. |
| 8,0–8,5 | Ojciec „><”, spada z ławy; płyn chlapie, kielich spada. |
| 8,5–8,9 | Szybki przelot nad stołem (motion blur). |
| 9,0–9,9 | Chłopiec przerażony (okrągłe oczy, ręce na policzkach), truciciel trzyma rękę na jego ramieniu. Kielich z zieloną poświatą. Najazd. 9,9 przenikanie. |
| 10,0–10,7 | Spiżarnia: belki stropu, tynk, wysokie okno ze smugą wolumetryczną, półki ze świecącymi zielonymi fiolkami, drabina, dzbany, czerwona zasłona na 1. planie. Jazda w prawo; drewniany słup przechodzi przez obiektyw = przejście. |
| 10,8–11,9 | Starszy chłopiec (szara tunika, diadem, kropki zarostu, pieprzyk) wychodzi zza gobelinu ze słońcem, skrada się. Miny co ~0,3 s: neutralna → szeroko otwarte oczy → przymrużone → przestraszone z potem. Gest wskazania. |
| 12,0–12,9 | Groźne brwi; kamera okrąża go od przodu do tyłu (tył głowy: czarna czapka włosów), odsłania półki z zielonymi butelkami i kreski liczenia dni na ścianie. Łyżeczka w dłoni. |
| 13,0–13,9 | Ekstremalne zbliżenie od dołu (głowa ogromna): z fiolki spada duża świecąca zielona kropla. „o” → połyka z zatkanym nosem → „><” z zębami → druga kropla. |
| 14,0–15,5 | Seria kropel; mina coraz pewniejsza. Kresek przybywa. Kamera lekko „z ręki”, ciągły dryf. Mina zmienia się co 0,2–0,4 s. |
| 15,6–15,8 | Wydyma policzki, ręka przy ustach, odchodzi. |
| 15,87 | Twarde cięcie przez czerwoną zasłonę (zasłona zakrywa kadr i odjeżdża). |
| 16,1–17,2 | Dorosły (czarna broda, fioletowa tunika, złoty wieniec) wypija cały złoty kielich; kielich podjeżdża pod obiektyw. Wielki śmiech z zębami, rumieńce. Ściana pełna kresek. |
| 17,3 | Przenikanie z obrotem/zoomem do sali tronowej: kucharz (czerwona chusta w kropki, koszula w paski, fartuch, wąsik) podaje parującą miskę. Za tronem ogromna złota aureola z promieni. |
| 18,0–18,9 | Kamera okrąża kucharza; król je, miska zasłania twarz. Kucharz: chytre oczy → zaskoczenie. |
| 18,9–19,9 | Ruch bez cięcia do generała (hełm z czerwonym grzebieniem, skórzany pancerz, czerwony płaszcz, pteruges): podaje kielich; król obgryza udko; generał zawiedziony. |
| 20,0–21,5 | Synowie (pomarańczowe tuniki, wianki, „^^”) niosą tort z zieloną polewą. Król wgryza się; miny synów rzedną. Zielone żłobkowane kolumny, okna z niebem, fioletowe ściany, misy z ogniem, stół z jedzeniem. |
| 21,5 | Przenikanie z kręceniem do widoku z góry na salę uczty: długie stoły, posadzka w romby, okrągły czerwony dywan. Kamera opada. |
| 22,0–23,0 | Generał wlewa truciznę do ogromnego złotego kotła; czerwone wino staje się świecąco zielone, zielony blask na otoczeniu. |
| 23,1–23,5 | Szybki przelot nad stołami (silny motion blur). |
| 23,6–24,2 | Niski symetryczny widok wzdłuż stołu: kasetonowy sufit, żyrandole ze świecami, drzwi na końcu, goście po obu stronach (powielone postacie), kurczaki, kielichy. |
| 24,3–24,9 | Szarpnięcie w prawo przez posadzkę do okrągłego fioletowego dywanu z księżycem i gwiazdą. |
| 25,0–25,9 | Ruch wzdłuż stołu do króla na tronie: je udko, zadowolony; na 1. planie głowa martwego gościa na stole. |
| 26,0–26,6 | Król gryzie udko, „^^”, potem smug; najazd. |
| 26,7–26,8 | Bardzo krótkie przenikanie do dnia: mury miasta. |
| 26,8–29,2 | Król w złotej zbroi i hełmie z fioletowym grzebieniem na blankach z piaskowca (narysowane rysy). Za nim miasto: czerwone dachy, białe domy, pałac z kolumnadą, niebieskie niebo z chmurami, wbite włócznie. Śmiech, potem groźnie, kpiący gest. |
| 29,3–29,9 | Przelot nad blankami odsłania zielone pole z armią rzymską w blokach. |
| 30,0–30,7 | Nisko nad armią: legioniści z czerwonymi tarczami, chorąży z orłem; puchate drzewa, wieże obozu, góry, rzeka; ostre słońce i długie cienie. |
| 30,8–32,9 | Noc, ulica: płyty z rysami, pochodnia, wózki; syn-zdrajca (zielona tunika, broda, szara peleryna) ze złowieszczym śmiechem pcha wielką bramę. Kamera okrąża. |
| 33,0–33,9 | Tunel bramy z ciepło oświetlonego piaskowca, za wrotami setki Rzymian w ciepłym blasku. |
| 34,0–34,4 | Brama z ogromnym bokeh latarni u góry kadru. |
| 34,4–35,9 | Przenikanie do nocnego dziedzińca: wielki księżyc, kamienny pałac, żółte okna, fioletowe sztandary, setki żołnierzy z pochodniami. Najazd i opadanie. |
| 36,0–37,3 | Rzymski oficer idzie prosto na kamerę z łańcuchami (ogniwa 3D), wściekły; za nim wóz-klatka. Łańcuchy pod obiektywem. |
| 37,4–37,9 | Kamera mija go i jedzie w górę po ścianie pałacu. |
| 38,0–39,1 | Balkon: stary król (biała broda, krzaczaste białe brwi, korona, czerwona peleryna) patrzy ponuro w dół. |
| 39,2 | Przenikanie do wnętrza: twarz króla bardzo blisko od dołu. Wąsy i brwi narysowane 2D, broda 3D. |
| 39,6–40,9 | Zbliżenia dłoni: odkręca rękojeść miecza (skóra, złote pierścienie, czerwony kamień). |
| 41,0–41,9 | Wyjmuje czerwoną fiolkę, unosi; surowa → chytra mina. Niebieskie płytki, tarcze na ścianie. |
| 42,0–43,1 | Kamera przy stopach: kropla czerwonej trucizny pęka płytki, wypala krater, para, odłamki, czerwone światło. |
| 43,2–43,4 | Kamera wznosi się wzdłuż ciała króla do planu sypialni: łoże z baldachimem, dwie córki (turkus i róż, diademy). |
| 43,5–45,9 | Prawie statycznie z dryfem: król z zakrzywioną szablą; córki: neutralne → zmartwione → łzy. |
| 46,0–46,9 | Turkusowa córka bierze fiolkę i pije. |
| 47,0–47,3 | Różowa (kręcone włosy 3D, kokarda) pije z zdecydowaną miną. |
| 47,4–48,4 | Obie leżą na dywanie z zamkniętymi oczami; kamera przesuwa się nad nimi do króla. |
| 48,5–48,9 | Król smutny (zamknięte oczy, podkówka). |
| 49,0–49,3 | Wypija resztę fiolki (dymek); czerwona dziura w posadzce. |
| 49,4–49,9 | Jazda w prawo do kandelabru ze świecami (bloom) i klepsydry. |
| 50,0–50,5 | Panorama przez fioletową zasłonę łoża (zasłona = przejście). |
| 50,5–51,9 | Król stoi z dłońmi na jelcu, czeka; skóra stopniowo żółknie/zielenieje, pot. |
| 52,0–52,9 | Zbliżenie: żółto-zielona głowa, pot, zaciśnięte zęby („nie umrę”). |
| 53,0 | Twarde cięcie. |
| 53,1–53,9 | Fioletowa sala z kolumnami, wielkie drewniane drzwi trzęsą się, pył i iskry. Najazd. |
| 54,0–54,4 | Drzazgi lecą z drzwi. |
| 54,5–54,8 | Przez dziurę przebija się twarz rzymskiego żołnierza (szalone oczy, ogromne usta). |
| 54,9 | Przenikanie do współczesności. |
| 55,0–55,9 | Food truck z tacos (turkus, markiza w paski, żarówki, kalendarz „JAN 1”). Zjazd kamery do chłopca (pomarańczowa bluza, czapka) z taco i sosem. |
| 56,0–56,9 | Polewa sosem, je, smug → „^^”. |
| 57,0–57,9 | Chłopiec „><” zieje ogniem, para z głowy. |
| 58,0–58,4 | Para z głowy, łzy, chlapie wodą. |
| 58,4–59,0 | Kalendarz zrzuca kartki; stos butelek rośnie. |
| 59,1–59,9 | Butelki w piramidzie; kalendarz DEC 31; chłopiec spokojny. |
| 60,0–60,9 | Pije sos z butelki; butelka przy obiektywie. |
| 61,0 | Przenikanie do spiżarni: dziesiątki zielonych butelek, ściana w kreskach. |
| 62,0–62,7 | Szybki przelot między półkami; słupek przechodzi przez kadr = przejście. |
| 62,8–63,2 | Sypialnia: kosz z ogniem na trójnogu, leżące córki, król w głębi. |
| 63,3–63,9 | Kamera mija ogień, dojeżdża do króla siedzącego bezwładnie przy łożu; zielona twarz. |
| 64,0–65,9 | Król osunięty, nogi rozrzucone, pot; usta: zaciśnięte zęby / podkówka. Najazd i unoszenie. |
| 66,0–66,9 | Ujęcie z wysoka z przechyłem; czerwona plama na podłodze; zmęczony → gniewny. |
| 67,0–67,9 | Zjazd do twarzy: groźne brwi → opadające powieki, korona przekrzywiona. |
| 68,0–68,5 | Zielona twarz, potem odjazd w prawo za nogi. |
| 68,6–69,1 | Szybki przejazd obok kandelabru; w tle strażnik. |
| 69,2–69,9 | Szarpnięcie przez zasłonę; król trzyma drżącą szablę; strażnik wchodzi w kadr. |
| 70,0–70,5 | Nisko przy nogach strażnika (spódnica w kratę); drżąca szabla, iskry. |
| 70,5–71,9 | Strażnik ogromny na 1. planie (blond, kolczuga, krata) płacze; król podaje mu szablę. Złoty kasetonowy sufit. |
| 72,0–72,8 | Król półprzymknięte oczy, „ostatni rozkaz”; strażnik bierze szablę. |
| 73,0–73,9 | Strażnik z szablą płacze; „Kill me.” Koniec w tej klatce, bez wyciemnienia i bez CTA. |

## 12. Co było nie tak w naszych filmach k10/k11 (powód odrzucenia)

1. **Kolor**: mediana nasycenia 0,43 vs 0,69 we wzorcu; za jasno i blado.
2. **Postacie za małe i za daleko**; we wzorcu głowa zajmuje 25–40% szerokości kadru w planach średnich, kamera przy postaci.
3. **Puste scenografie**; wzorzec ma wzory na każdej powierzchni i rekwizyty na 1. planie.
4. **Kamera**: za mało ruchu, brak szarpnięć co ~1,2 s, brak motion blur.
5. **Twarze**: za mało zmian min; wzorzec zmienia minę co 0,2–0,6 s.
6. **Głos**: Alloway ma F0 ~173 Hz, wzorzec 118 Hz; Arthur v3 jest znacznie bliżej.
7. **Napisy, muzyka**: trzeba dokładnie odtworzyć pozycję 70,8%, grupy 1–2 słów i podkład ~25 dB pod głosem.

## 13. Kalibracja naszego potoku na wzorcu (k12, stille st3–st6)

Każdą poprawkę sprawdziłem na stillach k12 ułożonych obok klatek wzorca (`ref_king/sheets/s12, s42, s54`).

| Cecha | Wzorzec | k12 st3 (przed) | k12 st4–st6 (po) |
|---|---|---|---|
| Kierunek postaci | zawsze przodem lub 3/4 do kamery | część tyłem (yaw 180/200) | `yaw_to()`: przodem/3/4 we wszystkich 21 ujęciach |
| Odległość kamery | głowa+tors, ~0,6–1,2 m, kamera celuje w głowę | 2–5 m, postać mała | 0,5–1,3 m, cel = `C.headw()` |
| Gęstość scenografii | girlandy, lampiony, wzory, rekwizyty na 1. planie | gołe ulice | proporczyki, lampiony, amfory, stragany z markizami, banery, krzewy, kwiaty |
| Akcesorium głowy | złota opaska/korona | brak | złoty wieniec (opaska) Ajschylosa |
| Broda starca | spiczasta, włochata, pod ustami | kula zasłaniająca usta | toczony klin pod ustami + szum |
| Nasycenie/luminancja (mediana) | 0,69 / 0,34 | 0,49 / 0,54 | grade SAT 1,3, GEXP 1,18, CON 1,06 → ok. 0,66 / 0,48 (dzień; wzorzec ma więcej wnętrz) |
| Motion blur na szarpnięciach | silny | brak | post-blur w `finish_king.py` (sąsiednie klatki tego samego ujęcia, waga z różnicy klatek) |

**Wniosek:** dopiero po tych zmianach stille k12 mają tę samą gramatykę obrazu co wzorzec: duże twarze blisko, gęste i kolorowe tło, ciepły i nasycony kolor, rozmyte szarpnięcia.

**Korekta (runda 2):** powyższy wniosek był błędny. Użytkownik ocenił k12 jako niepodobny i miał rację. Pomiary z rozdziału 14 pokazują, że k12 różni się od wzorca jasnością (2×), ilością detalu (3×), paletą (niebiesko-zielona zamiast czerwono-złoto-fioletowej), tempem kamery (2,5× wolniej) i wyglądem postaci (połysk, cienkie kończyny, drobne rysy twarzy).

## 14. Runda 2 (14.12, od 08:14 UTC): pomiary szczegółowe i lista różnic k12 ↔ wzorzec

Materiał: 148 klatek co 0,5 s w natywnej rozdzielczości 480×854 (`ref_king/a2/f_*.png`), zbliżenia twarzy, dłoni i tekstur (`a2/z/`), sekwencje 10 kl./s (mimika, animacja), skrypt metryk `a2/metrics.py` (kopia w repo: `narzedzia/king_metrics.py`). Notatki robocze: `a2/notes2.md` (kopia: `analizy/king_runda2_notatki.md`).

### 14.1 Metryki obrazu (mediany; klatka 270 px, pas 5–62% wysokości, bez napisów)

| | nasycenie | luminancja | gradient | krawędzie | ciemne px | czerwień | złoto/oranż | fiolet | błękit | zieleń |
|---|---|---|---|---|---|---|---|---|---|---|
| **Wzorzec (148 kl.)** | **0,71** | **0,32** | **0,056** | **0,145** | **0,123** | **0,28** | **0,30** | **0,20** | 0,005 | 0,003 |
| k12 podgląd (50 kl.) | 0,51 | 0,68 | 0,017 | 0,040 | 0,010 | 0,02 | 0,07 | 0,00 | 0,61 | 0,10 |
| k12 stille st4+st6 | 0,49 | 0,62 | 0,027 | 0,058 | 0,019 | 0,01 | 0,12 | 0,00 | 0,21 | 0,05 |

Per scena wzorca: wnętrza ciepłe nas. 0,71–0,95, lum. 0,22–0,30, krawędzie 0,12–0,20; noc na zewnątrz lum. 0,28–0,32 z fioletem 0,14–0,50; jedyny dzienny plener historyczny (mury) lum. 0,57, błękit 0,32, krawędzie **0,21** (najwięcej detalu w filmie).

Dodatkowo: ostrość (wariancja Laplasjanu, 270 px) wzorzec 1375, k12 434. Ruch kamery (przepływ, px/kl. przy 270 px) wzorzec 6,55 / mediana 5,0 / p90 14,6, k12 2,46 / 2,40 / 4,48.

**Cele QA na następny film (sprawdzane `metrics.py` na podglądzie przed renderem):** nasycenie ≥0,65; luminancja 0,28–0,38; krawędzie ≥0,12; ciemne px ≥0,08; czerwień+złoto+fiolet ≥0,6; błękit ≤0,10; ruch kamery średnio ≥5,5 px/kl., p90 ≥12.

### 14.2 Udział scenografii i planów
- Czas: **wnętrza ciepłe ~62%**, noc na zewnątrz ~16%, dzień na zewnątrz ~22% (w tym współczesny food truck 8%). k12: ~75% dzienny plener z niebem.
- Plany (148 kl.): zbliżenie 21%, plan średni/pełny 1–3 postaci 49% (często dwie postacie ciasno, nachodzące na siebie), plan ogólny lub insert rekwizytu 30%. Makro części ciała (dłonie na brzuchu, rękojeść) z 20–30 cm.
- Kamera przeważnie lekko z góry (20–45°), z lotu ptaka na salę; z dołu rzadko.

### 14.3 Postacie: pomiary
- **Kontur**: kolor (41,0,0)…(66,25,21), ciemny czerwonobrązowy; grubość ≈ **3,3% średnicy głowy**. k12: (37,29,27) szaroczarny, 4,7%.
- **Skóra**: mediana #F2BD6F; rozrzut luminancji na oświetlonej twarzy tylko 0,68–0,79, czyli cieniowanie prawie płaskie i **matowe** (zero odblasków). Chory starzec #DECE6C. k12: wyraźny gradient i połysk na głowie, rękach, włosach.
- **Proporcje** (pomiar linijką, chłopiec 56,4 s): ~2,7–3,0 głowy wzrostu, tułów ~0,9 głowy, nogi ~0,7 głowy, szerokość tułowia ~0,8 głowy; k12 ma 3,3 głowy i nogi 0,86 głowy → R = H/6,0, nogi 0,21 H.
- **Kończyny**: rękaw/ręka średnicy **0,22–0,23 średnicy głowy** (k12: 0,13). Nogi cienkie ~0,12 (chłopiec) albo grube w szatach/spodniach (król, fioletowe rurki ~0,25). Dłoń = duża rękawica (0,35–0,4 średnicy głowy) z 3–4 narysowanymi liniami palców i kciukiem.
- **Twarz**: rysy grube (2–3% głowy; brwi ~5%), oczy ciężkie półelipsy bez odblasku, pod okiem łuk worka, nos gruby „L” z dziurką, pieprzyk; usta od kreski do szerokich otwartych z zębami (~50% szerokości głowy przy śmiechu). Rumieńce tylko u jednej postaci. k12: rysy ~1,2%, oczy-kropki z odblaskiem, rumieńce i zarost u wszystkich, cienki nos.
- **Mówienie**: usta zmieniają kształt co 0,1–0,3 s (lip-flap podmianą ust); oczy i brwi co 0,5–1 s; głowa kiwa się ±10–15°, ciało kołysze ±8–10°.
- **Korona** starca: 9 smukłych szpiców z kulkami, 5 kamieni w obręczy; złoto to jedyny błyszczący materiał postaci.
- **Brody i wąsy**: broda wygląda jak „zmięta folia”: siatka z silnym, drobnym szumem, białe grzbiety, szare zagłębienia, postrzępiony brzeg, bez konturu (makro 41,3 s). Wąsy starca białe w kształcie kokardy z konturem; wąsy ochroniarza blond kręcone.

### 14.4 Scenografia: pomiary i wygląd
- Brak konturu geometrycznego na scenografii. Linie są w teksturach: ciemne krawędzie bloków, odręczne pęknięcia, plamy jak akwarela, ornamenty (meander, romby, gwiazdy, półksiężyce).
- Tekstury niskiej rozdzielczości (schodki pikseli na dywanach), więc wygląd „asset z gry”.
- Posadzki z lekkim odbiciem; ściany czerwone ze złotym ornamentem; kolumny żłobkowane ze złotymi opaskami; sufity kasetonowe; zasłony fioletowe z fałdami.
- Niebo dzienne to gradient z **płaskimi malowanymi smugami chmur** (k12: bryły chmur 3D). Noc: fiolet #441595, gwiazdy, księżyc z poświatą.
- Plener dzienny: białe domy z czerwonymi dachami, drzewa-lizaki, góry low-poly, setki instancji żołnierzy, twarde długie cienie.

### 14.5 Lista poprawek dla k12 (wykonać PO analizie, w tej kolejności)
1. **Materiały postaci**: skóra, ubranie i włosy matowe (roughness 1, specular 0); skóra = mieszanka diffuse + ok. 40% emisji koloru bazowego, cel: rozrzut luminancji twarzy ≤0,12. Połysk tylko na złocie i metalu.
2. **Kontur**: kolor #2E0905; grubość głowy 0,066 R, ciała 0,055 R.
3. **Proporcje i kończyny**: R = H/6,0, nogi 0,21 H; arm_r 0,23 R, leg_r 0,12 R (cienkie) lub 0,2–0,25 R w szatach/spodniach; rękawy w kolorze stroju z jasnym paskiem; rękawice 0,3×0,2×0,34 R z liniami palców w teksturze.
4. **Atlas twarzy od nowa**: linie ×2,5; oczy ciężkie powieki bez odblasku; grube brwi-belki; nos „L”; bez rumieńców i zarostu domyślnie; zestaw ust do lip-flapu (kreska, otwarte z zębami, grymas z zębami, falka) zmieniany co 0,1–0,3 s w trakcie mowy.
5. **Broda Ajschylosa (starzec)**: biała „zmięta folia”: klin z subdivision i silnym drobnym szumem (noise ~0,02 R, siła ~0,12 R), postrzępiony brzeg, bez konturu.
6. **Scenografie przeprojektowane pod udział wzorca**, ujęcie po ujęciu według tabeli 14.6: namiot wróżki (wnętrze), teatr, ulica, pole i miasto nocą, wzgórze i niebo w złotej godzinie, pełny dzień tylko parking (~7%).
7. **Tekstury malowane** (mktex.py): każda bryła z teksturą o rysowanych ciemnych krawędziach, pęknięciach i ornamencie; rozdzielczość 512 px; gęste wzory na każdej powierzchni.
8. **Niebo**: dzień = gradient #1FB7F2 + płaskie smugi chmur w shaderze świata (usunąć chmury 3D); noc = fiolet, gwiazdy, księżyc z bloomem.
9. **Światło**: wnętrza ciepłe pomarańczowe + fioletowe wypełnienie, praktyczne źródła z bloomem, odbicia posadzek (SSR); dzień twarde słońce, długie cienie.
10. **Kamera**: średni przepływ ≥5,5 px/kl., szarpnięcie co ~1,2 s, ciągły najazd, przejścia przez przelot nad przeszkodą + przenikanie 4–6 klatek; kadry lekko z góry; 21/49/30% planów.
11. **Efekty**: bloom ognia i świec, iskry i żar, krople potu 3D, strumienie łez, para, gruz przy trzęsieniu, smugi światła we wnętrzach.
12. **Kontrola**: przed pełnym renderem podgląd → `metrics.py` → porównanie z celami z 14.1 i ze stykówką wzorca. Jeśli nie spełnia celów albo nie wygląda tak samo, wracam do analizy (pętla „do skutku”).

### 14.6 Mapowanie ujęć k12 na scenografie zgodne z udziałem wzorca
Lektor zostaje bez zmian (czasy z `words.json`). Zmienia się tylko obraz. Oznaczenia: W = wnętrze ciepłe, N = noc na zewnątrz, Z = złota godzina / zachód (ciepła paleta mimo pleneru), D = dzień.

| Ujęcie | Czas (s) | Tekst | Było | Będzie |
|---|---|---|---|---|
| s01 | 0,0–4,6 | wróżka przepowiada | namiot | **W** namiot: zakapturzona wróżka (jak truciciel), w kuli zielona wizja spadającego domu (hook w 3 s), szarpnięcie na Ajschylosa |
| s02 | 4,6–6,6 | nigdy nie wszedł do domu | ulica dzień | **N** ulica nocą, ciepło świecące drzwi domu, on odskakuje |
| s03 | 6,6–11,4 | sztuki, królowie, płaczące tłumy | teatr dzień | **N** teatr nocą: pochodnie, tłum, królowie na złotych tronach, przelot nad tłumem |
| s04 | 11,4–14,9 | wróżka chwyta dłoń | namiot | **W** namiot, zbliżenia dłoni (makro) i twarzy |
| s05 | 14,9–16,4 | wyprowadził się tej nocy | ulica | **N** ulica z lampionami, tobołek |
| s06 | 16,4–17,7 | spał na polach | pole noc | **N** pole, księżyc z poświatą, gwiazdy |
| s07 | 17,7–18,9 | jadł na ulicy | ulica dzień | **N** stragan nocą, lampiony, girlandy |
| s08 | 18,9–20,5 | pisał pod drzewem | pole dzień | **Z** drzewo oliwne w zachodzie słońca |
| s09 | 20,5–23,9 | deszcz, śnieg | pole | **N** burza nocą, fiolet + błyskawica |
| s10 | 23,9–27,1 | przyjaciele się śmieją, ptaki | ulica dzień | **N** przed tawerną nocą (ciepłe okna), ptaki na łysinie |
| s11 | 27,1–34,9 | trzęsienie ziemi | miasto dzień | **N** miasto nocą: walące się domy, ogień, gruz, ludzie w koszulach nocnych; on na zewnątrz je oliwki |
| s12 | 34,9–37,1 | latami żaden dach | ulica | **N/W** kreski liczenia na murze przy ognisku (upływ czasu jak półki z butelkami) |
| s13 | 37,1–42,5 | starzec na Sycylii | wzgórze dzień | **Z** wzgórze w złotej godzinie, drzewa-lizaki, góry, długie cienie |
| s14 | 42,5–45,2 | sęp z żółwiem | niebo | **Z** niebo zachodzące, pomarańcz-róż-fiolet, malowane chmury |
| s15 | 45,2–49,8 | ptaki zrzucają żółwie | skała | **Z** skała w zachodzie |
| s16 | 49,8–55,1 | mewa i małż na parkingu | parking | **D** współczesny parking jak food truck (jedyny pełny dzień, ~7%): girlandy, kolorowe auta, tekstury |
| s17 | 55,1–59,3 | łysina jak skała | wzgórze | **Z** widok z góry, łysina błyszczy w słońcu |
| s18 | 59,3–64,6 | puszcza, spada, uderza | wzgórze | **Z** spadanie z blurem, uderzenie, gwiazdki |
| s19 | 64,6–67,6 | największy pisarz nie żyje | wzgórze | **N** teatr nocą: płaczący tłum, królowie (powrót do sceny z s03) |
| s20 | 67,6–70,6 | wróżka miała rację | namiot | **W** namiot, wróżka z uśmieszkiem |
| s21 | 70,6–72,2 | to był dom żółwia | żółw | **W** żółw na stole wróżki obok kuli, zbliżenie |

Udział po zmianie: W ~22%, N ~44%, Z ~27%, D ~7%. Wnętrza nadal poniżej wzorca (62%), ale paleta całego filmu (czerwień, złoto, fiolet, prawie bez błękitu) mieści się w celach z 14.1, bo noc i zachód dają te same barwy co wnętrza wzorca.

### 14.7 Wzorzec kompozycji dla każdego ujęcia k12 (czas klatki wzorca do odtworzenia)
| Ujęcie | Klatki wzorca | Co przenieść |
|---|---|---|
| s01 | 0,0–3,6 | wolny najazd z rekwizytem na obiektywie (kula zamiast kielicha), łuk kamery odsłania drugą postać, w ~2,4 s „puenta” w kuli, szarpnięcie w górę |
| s02 | 31,0–32,5 | ulica nocą, pochodnia na ścianie z bloomem, kamera prowadzi idącą postać, płyty z grubym konturem |
| s03 | 21,5–24,5 + 34,5–35,5 + 17,5–19,5 | przelot nisko nad tłumem, tłum z pochodniami pod księżycem, królowie MS przy złotych tronach |
| s04 | 9,5 + 40,0–41,5 | przerażona postać z zakapturzoną za plecami; makro dłoni, punch-in na twarz |
| s05 | 31,0 | idąca postać nocą, wóz, pochodnia |
| s06 | 5,5–6,0 + 34,5 | księżyc z poświatą, gwiazdy, przenikanie |
| s07 | 55,5–56,5 | jedzenie przy stoliku pod sznurem żarówek/lampionów, MS |
| s08 | 27,0–28,5 | MS postaci przed teksturowaną bryłą, miasto w tle, ciepłe światło |
| s09 | 63,0 + 42,0 | ciepłe źródło (ognisko) w ciemności, insert z efektem (deszcz/śnieg) |
| s10 | 19,0–21,0 | 3 postacie ciasno wokół bohatera, śmiech z zębami |
| s11 | 30,0 + 53,0–54,5 + 2,4–3,0 | plan ogólny miasta, gruz i drzazgi, sztywny upadek z kamerą w dół |
| s12 | 61,0–62,5 + 16,5 | przelot wzdłuż ściany z kreskami liczenia |
| s13 | 30,0 → 39,5 | plan ogólny wzgórza z drzewami-lizakami i górami → zbliżenie starca z brodą |
| s14 | 29,5–30,0 | przelot kamery przez przeszkodę do nowej przestrzeni (niebo) |
| s15 | 42,0–42,5 | insert uderzenia z odpryskami |
| s16 | 55,0–60,5 | kolorowy bar, chłopak w czapce i bluzie, niebo poza kadrem |
| s17 | 65,5–67,9 | spocona łysina w zbliżeniu, holenderski przechył, krople potu 3D |
| s18 | 67,2 + 2,4–3,0 | punch-in z blurem, sztywny upadek |
| s19 | 44,0–48,0 | płaczące twarze (białe oczy, niebieskie strumienie łez), ciasna grupa |
| s20 | 7,0 | zbliżenie zakapturzonej z uśmieszkiem i zielonym blaskiem |
| s21 | 73,5 | koniec w pół akcji, bez outro |

### 14.8 Braki naszego potoku względem wzorca (przegląd kodu kb.py / finish_king.py)
| Cecha wzorca | Nasz potok dziś | Co dodać |
|---|---|---|
| Bloom ognia, świec, trucizny, księżyca | brak (Eevee Next nie ma już przełącznika bloom; brak węzła Glare i brak bloomu w finish) | bloom w `finish_king.py`: progowanie jasnych pikseli, rozmycie gaussa w 2 skalach, dodanie ~0,35–0,6 |
| Odbicia na posadzkach | `use_raytracing` domyślnie wyłączone (RT=0) | RT=1 tylko w ujęciach z błyszczącą posadzką albo udawane odbicie (lustrzana kopia z niską opacją) |
| Smugi światła we wnętrzach (god rays) | brak | stożki/klin z materiałem emisyjno-przezroczystym (tani zamiennik wolumetrii na CPU) |
| Podwójna ekspozycja przy przenikaniu | jest (tails + blend XF klatek) | zostawić 4–6 klatek, zawsze w ruchu kamery |
| Motion blur szarpnięć | post-blur (`MB`) | zostawić; kamera musi się szybciej ruszać, inaczej blur nie zadziała |
| Kolor | grade SAT/GEXP/CON | zostaje jako dostrojenie; główna zmiana to treść kadru (rozdz. 14.1) |
| Cząsteczki (żar, drzazgi, kurz, konfetti) | pojedyncze obiekty ręcznie | prosty system cząstek w Pythonie per klatka (pozycja = f(t), emisja) |

### 14.9 Tablice „wzorzec | nasz” dla wszystkich 21 ujęć (`ref_king/a2/z/board0-2.jpg`)
Każde ujęcie k12 (stille st3/st4) obok klatki wzorca z tabeli 14.7. Wspólne różnice we wszystkich 21 parach:
- W 17 z 21 par nasz kadr to zielona trawa i błękitne niebo, a wzorzec to ciemnoczerwone, fioletowe i złote wnętrze albo noc.
- Nasze tło jest puste (gładkie ściany, trawa z kropkami kwiatów). Wzorzec ma wzór na każdej powierzchni i rekwizyt na 1. planie.
- Nasza postać wygląda jak „kołek”: wysoki gładki biały walec togi, cienkie patyczki rąk, gładka błyszcząca głowa z rumieńcami. We wzorcu jest beczułka z liniami zbroi lub szaty, grube rękawy, matowa płaska skóra, ciężkie rysy.
- Nasze zwierzęta (orzeł, żółw, mewa) są gładkie i błyszczące jak zabawki. Trzeba im dać te same reguły: mat, rysowane oczy, tekstury piór i pancerza z liniami.
- Kompozycja: s03 (teatr) i s11 (trzęsienie ziemi) nie mają żadnego tłumu ani gęstości, a odpowiadające im ujęcia wzorca (uczta, drzwi) są najgęstsze w filmie.
Wniosek: poprawki z 14.5 i mapowanie z 14.6 trzeba wykonać w całości. Pojedyncze korekty nie wystarczą.
