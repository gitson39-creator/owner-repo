# Analiza wzorca Roblox: „The RAINBOW Credit Card” (99,5 s)

Start analizy: 2026-12-15 18:29 UTC. Plik wzorca: `scratchpad/ref_rb/ref.mp4`.

Narzędzia i pliki pośrednie w `scratchpad/ref_rb/`:
- `cuts.py`, `diffs.json`, `shots.json`: cięcia i lista ujęć.
- `cam_ref.json`: ruch kamery (cammot).
- `words.json`, `asr.out`: transkrypcja słowo po słowie.
- `sep/`: rozdzielone głos i muzyka.
- `aud.py`: pomiary dźwięku.
- `r2/`: klatki co 0,5 s.
- `s10/`, `sheets/`: arkusze klatek 10 kl./s i 2 kl./s.
- `full/`: pełne klatki 480×854.

Zakres analizy: cały film obejrzany na arkuszach 2 kl./s (200 klatek) i 10 kl./s (995 klatek), szczegóły na pełnych klatkach.

## 0. Plik

| Cecha | Wartość |
|---|---|
| Obraz | 480×854, 30 kl./s, H.264 ~0,53 Mb/s (TikTok/Shorts) |
| Długość | 99,5 s |
| Dźwięk | AAC 44,1 kHz stereo |
| Głośność | **−8,9 LUFS**, LRA 1,9 LU (bardzo głośno i bardzo równo) |
| Okładka | Dołączony obraz PNG 1280×720 |

## 1. Historia (transkrypcja w `ref_rb/asr.out`)

**Format:** „In this town, I found X…”. Narracja w 1. osobie, czas przeszły. Bohater Peter („me”), przyjaciel Leo, sympatia Rose.

| Czas | Część | Treść |
|---|---|---|
| 0–2,6 s | Hak | „In this town, I found a rainbow credit card lying on the road.” Pierwsze zdanie = przedmiot + absurd. |
| 2,7–10,5 s | Wątpliwość → test | „thought some kid made it with markers” → przypadkiem płaci nią za chipsy → „somehow, it worked!” → PS5 → „That worked too!” |
| 10,7–24,6 s | Drabina zakupów | Gaming PC → każda gra → PS Plus na 100 lat → kumpel prosi o pada → „I bought him the entire GameStop” → sympatia chce różowego iPhone'a → „entire Apple Store”. |
| 21,2–24,6 s | Podrzucony trop | „Rose noticed a tiny pencil symbol on my receipts… I thought it was just the bank's logo.” Wraca w zwrocie akcji. |
| 24,7–32 s | Mem-gag | McDonald's, nuggetsy gratis na zawsze → „ice cream machine was still broken” → „paid NASA a million dollars… Even NASA couldn't fix it.” |
| 32–49 s | Konflikt osobisty i władza | Pała z matmy → „bought the entire school” → sam jest dyrektorem → świadectwo z A+ z lunchu → nauczycielka pisze ten sam test, jeden błąd → „I called her mom” → koza zamieniona w salę VIP do grania. |
| 49–80 s | Skala w górę | Dzieciaki z innych szkół → miasto → dzieciaki z innych stanów → „So I bought America!” → prezydent, 3 prawa → Leo wiceprezydentem (urodziny świętem, w każdy piątek, weekend 5 dni) → milion Robuksów dla subskrybentów (Leo z konta babci) → dzieci z innych krajów → „entire planet” → Księżyc jako park trampolin. |
| 80–92 s | Zwrot | „Your credit card payment is due” → „Pay now” → zamiast pieniędzy pytanie z matmy → Rose czyta drobny druk: „for every dollar you spend, you have to solve one homework question” → „I owed a hundred trillion math questions.” Zwrot wiąże trop z ołówkiem i wątek szkoły/zadań. |
| 92–98 s | Kara | Dyrektor podjeżdża pod Biały Dom z 20 ciężarówkami zadań: „Good morning, Mr. President. Ready for some extra credit?” |
| 98–99,5 s | CTA + pętla | „What would you buy if you found this card?” Ostatnie ujęcie = karta na asfalcie, jak pierwsze, więc film się zapętla. |

**Powtarzany refren:** „So I bought the entire X” (×7: GameStop, Apple Store, school, town, America, planet; Księżyc prawie).

**Rytm:** jedno zdanie = jeden szczebel eskalacji (2–4 ujęcia). Co ~10 s skok skali. Dwa memy znane widzom: zepsuta maszyna do lodów w McDonald's, „konto babci”. Liczby absurdalnie duże (100 lat, milion Robuksów, 100 bilionów).

**Długość:** 467 słów, 21 zdań w 10 częściach.

## 2. Głos

| Cecha | Wartość |
|---|---|
| Głos | Chłopięcy, młody, jasny, bardzo energiczny (styl „roblox story”) |
| F0 mediana | **225 Hz** (p5 156, p95 347) |
| Zakres | 13,8 półtonu (bardzo ekspresyjny) |
| Tempo | **282 słowa/min** (467 słów w 99 s); mediana słowa 0,18 s |
| Pauzy | Praktycznie zero: 58 przerw >0,1 s, mediana 0,14 s, **maks. 0,26 s** |

Podobieństwo barwy (resemblyzer): wzorzec sam ze sobą 0,955. **Nasz głos Roblox (Scruffy Duck v3, DANCE TOWN) do wzorca: 0,880.** Nasz F0 ~192 Hz, czyli niżej niż wzorzec.

Zasada z `sposoby/roblox.md`: głos Roblox = Scruffy Duck, NIE zmieniać. Zostaje. Do dopasowania:
- tempo 282 sł./min, czyli szybciej niż nasze ~235;
- pauzy przycięte do ≤0,26 s.

## 3. Muzyka i dźwięki (zmierzone na rozdzielonych ścieżkach, demucs)

**Podkład gra cały czas**, około **16 dB pod głosem** (głos −13,8 dB, tło −29,9 dB RMS na 0,5 s). Poziom stały (p10–p90: −32…−28 dB), bez duckingu.

**Dwa utwory, zmiana dokładnie na 27,7 s.** Zmiana wypada na „But the ice cream machine…”, po gagu „nuggets free forever”, na początku drugiej, większej części historii.

| Cecha | Utwór 1 (0–27,7 s) | Utwór 2 (27,7–99,5 s) |
|---|---|---|
| Brzmienie | Lekki, „psotny” pizzicato/marimba/dzwonki | Ten sam charakter + **bas i stopa** (niskie pasmo z −32 dB do −3 dB względem średnich) |
| Tempo | ~92 BPM (lub 184) | ~108 BPM |
| Tonacja | F#/C#/D/A | E♭ (D#, G#, G, A#, F) |
| Pasma | Bez basu, energia 300–1500 Hz | 22% <150 Hz, 38% 150–500, 40% 0,5–2 kHz, ~1% powyżej 2 kHz |

Pętla melodii w utworze 1 trwa ~9,3 s.

**SFX: prawie brak.** Szybkie zdarzenia w paśmie >4 kHz to głównie hi-hat muzyki (regularnie co ~0,95 s). Nie ma whooshów na cięciach ani ambientu.

## 4. Napisy

- **Jedno słowo naraz, zawsze**, małe litery jak z ASR („gamestop”, „mcdonald's”, „ps5”), z interpunkcją („credit?”).
- Zmiana napisu dokładnie na początku słowa: mediana −0,007 s (p25 −0,027, p75 +0,013). Wszystkie 467 słów dopasowane.
- Font **Montserrat ExtraBold, 34 px przy szerokości 480 = ~76 px przy 1080** (szerokości „chicken” 143 px, „gamestop” 181 px).
- Biały, cienki czarny obrys (~1,5 px przy 480 → ~3–4 px przy 1080) i miękki cień.
- **Środek napisu na y ≈ 531–534 z 854 = 62,3% wysokości** (nie 78% jak w starych Robloxach).
- Bez animacji pop, bez kolorów, bez tła.

## 5. Kamera i montaż (zmierzone)

**Cięcia:** 107 ujęć w 99,5 s.

| Długość ujęcia | Wartość |
|---|---|
| Średnia | 0,93 s |
| Mediana | 0,87 s |
| p10 | 0,40 s |
| p90 | 1,45 s |
| Min / maks | 0,13 s / 2,6 s |

Histogram długości ujęć:

| Przedział [s] | 0–0,4 | 0,4–0,6 | 0,6–0,8 | 0,8–1,0 | 1,0–1,2 | 1,2–1,5 | 1,5–2 | 2–3 |
|---|---|---|---|---|---|---|---|---|
| Liczba ujęć | 10 | 11 | 15 | 30 | 19 | 12 | 7 | 3 |

**Wszystkie przejścia to twarde cięcia.** Nie ma przenikań, whip-panów ani błysków.

**Ruch kamery (cammot, cały film):**

| Miara | Wartość |
|---|---|
| Kamera stoi | **68% czasu** |
| Pan | mediana 0,3 %W/s (p90 6,5) |
| Zoom | mediana 0,4 %/s (p90 8,9) |
| Roll | mediana 0,2°/s |

Ujęcia według ruchu kamery:

| Ruch | Liczba ujęć |
|---|---|
| Statyczna | 74 |
| Wolny najazd (zoom 3–15%/s) | 15 |
| Panorama | 9 |
| Odjazd | 5 |
| Nieokreślone | 4 |

Wyjątki to krótkie wjazdy z wyhamowaniem w 3–5 klatek (6,4 s, 83,8 s), przejście przez drzwi (44–45 s: koza → sala VIP) i odchylenie w dół (lot nad fontanną do ciężarówek, 94 s).

Ruch daje **montaż i animacja postaci/rekwizytów**, nie kamera.

**Typy ujęć (107):**

| Typ | Liczba | Udział | Przykłady |
|---|---|---|---|
| Postać/postacie, MCU–MS | ~55 | 51% | Głowa 30–50% szerokości kadru w zbliżeniach |
| Wstawki z rekwizytem | ~15 | 14% | Karta na asfalcie z błyskiem, terminal, paragon, świadectwo, test 99%, czek, młotek, router, tył karty z drobnym drukiem |
| Szyldy, fasady, plany ogólne | ~22 | 21% | „LEVEL UP GAMES”, „SOLD!”, „BURGER BARN”, „NUGGETS FREE FOREVER”, „SPACE AGENCY”, „PETER'S SCHOOL”, „WELCOME TO MAPLETON / NOW OWNED BY PETER”, mapa USA „SOLD”, tablica praw, kalendarz, Ziemia z tabliczką SOLD, Księżyc, Biały Dom, kolumna ciężarówek |
| Płaskie ekrany UI 2D (telefon/aplikacja na cały kadr) | ~10 | 9% | Wiadomości „Messages (9,999+)”, Rainbow Bank „Your credit card payment is due / PAY NOW”, „Processing payment…”, „Money not accepted”, „PAYMENT METHOD: MATH 48÷6=?”, „AMOUNT OWED” z licznikiem, „PETER PLAYS 99,999,999 subscribers” |

**Obraz = dosłownie słowo lektora**, a prawie każde ujęcie ma tekst w świecie gry. Tabliczki, szyldy i ekrany niosą żart.

## 6. Postacie (Roblox R6, wygląd z prawdziwego Robloxa)

- Klasyczne ciało R6: tułów 2×2×1, ręce i nogi 1×2×1, głowa zaokrąglony walec. Kolor skóry jasny beż (#F2D3B3 / #EAC9A5).
- **Ubrania to tekstury Robloxa** (shirt/pants), z namalowanymi fałdami i cieniami:
  - Peter: czarny garnitur z białym kołnierzykiem i czarnym krawatem, rękawy z białym paskiem przy mankiecie.
  - Leo: fioletowa bluza z cieniowaniem, czarne spodnie z białymi butami.
  - Rose: czerwony gorset w drobny wzór, czarna plisowana spódniczka, nogi w kolorze skóry, czerwone buty w kropki.
  - Kasjer: zielona bluza z kapturem i białym t-shirtem.
  - Nauczycielka: żółta bluzka.
  - Dyrektor: granatowy garnitur, smycz z identyfikatorem „PRINCIPAL”.
  - Inżynierowie NASA: kaski (pomarańczowy, biały), swetry w romby.
- **Włosy = siatki UGC z teksturą pasm.** Peter: blond, zaczesane na bok, warstwowe kosmyki. Leo: brązowe, potargane. Rose: długie fale z czerwonymi różami. Nauczycielka: siwy bob z okularami. Dyrektor łysy z wąsami i grubymi okularami. Postacie tła: czapki z daszkiem, czapka z propellerem.
- **Twarze = klasyczne naklejki Robloxa**, zmieniane między ujęciami, a czasem w trakcie (0,7 s: neutralna → „O”):
  - neutralna kropki + kreska;
  - „shocked” (owalne oczy z białym blaskiem, usta „O”);
  - szeroki uśmiech „Super Super Happy” (zęby jako zygzak);
  - złośliwy uśmiech;
  - oczy-gwiazdki z czerwonym uśmiechem;
  - serduszka w oczach (Rose);
  - zła (brwi V);
  - krzyżyki w oczach.

  Linie czarne, grube. Biały odblask w oczach tylko w minach „shocked”/„worried”; neutralna = pełne czarne owale (patrz §17, §25).
- **Animacja:**
  - **bez idle** (postać zamrożona między akcjami – patrz §26), gesty ramion (wskazanie, uniesione ręce, trzymanie przedmiotu w dłoni);
  - schylanie się po kartę, obrót głowy do kamery;
  - postacie wychylają się zza szyldu;
  - brak lip-syncu (usta to naklejka).
- Zbliżenia są ciasne: głowa 33–50% szerokości kadru. Plany średnie: 2–3 postacie w rzędzie, od przodu albo od tyłu (widok zza pleców na szyld).

## 7. Otoczenie, światło, kolor

- **Świat jak w Roblox Studio** (oświetlenie Future/ShadowMap): jasny dzień, niebieskie niebo, miękkie cienie i lekki bloom świetlówek.
- Wnętrza: białe ściany, jasne posadzki z materiałów Robloxa (Marble z żyłkami, granit/Slate, deski Wood, asfalt z ziarnem). Akcenty marek w mocnych kolorach: fiolet/żółty GameStop, czerwono-żółty Burger Barn, różowy sklep z telefonami, granat/czerwień/drewno w Gabinecie Owalnym.
- Plenery: przedmieście Robloxa z domkami, pasami, latarniami, kulistymi drzewami, płotami i samochodami. Szkoła z cegły z flagą USA. Kosmos z kulą Ziemi i Księżycem.

Metryki obrazu (199 klatek co 0,5 s, 540 px, pas 5–62% wysokości):

| Metryka | Wzorzec | DANCE TOWN | MINUS AURA |
|---|---|---|---|
| Nasycenie | **0,182** | 0,542 | 0,443 |
| Luminancja | **0,661** | 0,361 | 0,393 |
| Krawędzie | **0,089** | 0,069 | 0,081 |
| Ciemne (L<0,12) | **0,079** | 0,079 | 0,031 |
| Błękit | **0,046** | 0,466 | 0,131 |
| Czerwień | 0,032 | 0,030 | 0,207 |
| Złoto/pomarańcz | 0,080 | 0,130 | 0,098 |
| Rozkład jasności (góra/boki/środek) | 0,618 / 0,562 / 0,567 | 0,393 / 0,338 / 0,314 | — |
| Ruch kamery: pan (mediana, %W/s) | 0,3 | 2,9 | 2,8 |
| Ruch kamery: zoom (mediana, %/s) | 0,4 | 4,2 | 4,3 |
| Kamera stoi | **68%** | 17% | 12% |

Dodatkowo dla wzorca:
- jasność klatek p10/mediana/p90: 0,34 / 0,58 / 0,80;
- prawie białe piksele: 8,3% kadru;
- ciemne klatki (L<0,3): 7,5%;
- grad 0,042, zieleń 0,024, fiolet 0,004.

**Wniosek: wzorzec jest jasny, biały i umiarkowanie nasycony.** Nasze Robloxy są 2× za ciemne, 2,5–3× za nasycone i niebieskie. Kamera w naszych filmach ciągle jedzie, we wzorcu stoi.

## 8. Lista różnic: nasz stary sposób Roblox → wzorzec RAINBOW (do zrobienia)

| # | Element | Było u nas | Ma być (wzorzec) |
|---|---|---|---|
| 1 | Muzyka | Brak | Podkład cały czas, −16 dB pod głosem, 2 utwory, zmiana w ~28% filmu na mocniejszy z basem |
| 2 | Głośność | −14 LUFS | ~−9 LUFS, LRA ~2 |
| 3 | Tempo głosu | ~235 sł./min | 282 sł./min, pauzy ≤0,26 s (głos zostaje: Scruffy Duck) |
| 4 | Napisy | 78% wysokości, pop-in | 62,3% wysokości, Montserrat ExtraBold 76 px, biały, cienki obrys, cień, jedno słowo, małe litery, bez animacji |
| 5 | Kamera | Zawsze w ruchu | ~70% statycznych ujęć, reszta wolny najazd; ujęcia co 0,87 s, twarde cięcia, bez błysków i glitchy |
| 6 | Kolor/światło | Ciemne, niebieskie, mocno nasycone | Jasny dzień/białe wnętrza, lum ~0,66, sat ~0,18, materiały Robloxa |
| 7 | Postacie | — | R6 z teksturą ubrań, włosy z kosmyków, klasyczne naklejki twarzy z odblaskiem w oczach; ciasne zbliżenia (głowa 33–50% szerokości) |
| 8 | Struktura ujęć | — | 51% postacie, 14% wstawki z rekwizytem, 21% szyldy/plany ogólne, 9% ekrany UI 2D |
| 9 | Żarty | — | Tekst w świecie gry (SOLD!, NOW OWNED BY…, liczniki), rekwizyty wjeżdżają lub spadają w kadr |
| 10 | Historia | — | Hak z przedmiotem → test → drabina „So I bought the entire X” → podrzucony trop → memy → władza → skala do planety → zwrot przez drobny druk → kara → pytanie CTA + pętla do pierwszego ujęcia |

## 9. Notatki klatka po klatce (wybrane, 10 kl./s)

- **0,0–1,0 s:** Peter idzie po pasach. Twarz neutralna, na „found” zmienia się w „O”. Karta leży na asfalcie z przodu kadru.
- **1,1–1,8 s:** Wstawka karty na asfalcie (Rainbow Bank, 1234 5678 9 10 11, jak flamastrem). Biały błysk przesuwa się po karcie.
- **1,9–2,6 s:** Peter schyla się (pochylenie tułowia ~60°), ręka do karty.
- **2,7–4,0 s:** Peter trzyma kartę przy twarzy. Plan MCU na ulicy z domkami.
- **4,1–5,3 s:** Sklep z daleka: biel, zielona lada, regał z kolorowymi paczkami. Peter wchodzi z lewej.
- **6,4 s:** Szybki wjazd na dłoń podającą kartę.
- **6,7 s:** Zbliżenie Petera, buzia „:(”.
- **17,0 s:** „SOLD!” wjeżdża czerwonym bannerem na fasadę GameStop.
- **25,4 s:** Okrągła tabliczka „SOLD!” wlatuje z lewej przy głowie Petera.
- **26,6 s:** Szyld „NUGGETS FREE FOREVER! by order of Peter” opada z sufitu (obrót na zawiasie).
- **29,0 s:** Szyld „SPACE AGENCY rocket repair division”. Głowy inżynierów wynurzają się zza lady.
- **29,8 s:** Czek „PAY TO: SPACE AGENCY $1,000,000.00, FOR: fix the ice cream machine, Peter”.
- **37,4–40,2 s:** Świadectwo: MATH/SCIENCE/READING/GYM A+, LUNCH A+ w czerwonej obwódce z gwiazdką. Najpierw rekwizyt, potem płaski kadr 2D.
- **44–45 s:** Drzwi „DETENTION” → szyld zamienia się na „VIP GAMING ROOM” → przejście przez drzwi.
- **51 s:** Telefon „Messages (9,999+)”: „Kid in Texas: Peter pls cancel my homework too!!”.
- **54–55,8 s:** Tablica „THIS WEEK”. Kartki z prawami przypinają się po kolei, potem zbliżenie „LAW #1 EVERY KID MUST HAVE A GAMING SETUP” (font maszynowy, brązowy).
- **56,6 s:** Młotek sędziowski uderza w pudełko z kartką „HOMEWORK”.
- **63,8–66,5 s:** Kalendarz „NATIONAL HOLIDAY”. Rose dopisuje „LEO'S B-DAY”, piątek, potem „NEW WEEK: SAT SAT SUN SUN SUN”.
- **69,3–71,2 s:** Ekran „PETER PLAYS”, licznik subskrypcji rośnie 1 204 657 → 99 999 999.
- **72,5 s:** Ekran laptopa „SUBSCRIBED ✓ GrannyKnits1952”.
- **76–78 s:** Ziemia z tabliczką „SOLD!”, Księżyc z kartą, park trampolin na Księżycu.
- **81–84 s:** Ekran Rainbow Bank. Kciuk stuka „PAY NOW” → kółko „Processing payment…” → przekreślony $ „Money not accepted” → „PAYMENT METHOD: MATH, Question 1 of 100,000,000,000,000, 48 ÷ 6 = ?”.
- **87,3–89,9 s:** Tył karty, żółte podkreślenie zdania „PETER, FOR EVERY DOLLAR YOU SPEND, YOU HAVE TO SOLVE ONE HOMEWORK QUESTION.” Kamera powoli najeżdża.
- **90,5–91,4 s:** „AMOUNT OWED” na czarnym tle, licznik rośnie co klatkę (499 496 445 → 76 488 077 956 407), na końcu czerwony.
- **92,6–96,2 s:** Brama Białego Domu, ciężarówki z reflektorami. Dyrektor odwraca głowę do kamery. Lot z góry nad fontanną na kolumnę żółto-czerwonych ciężarówek.
- **97,6 s:** Wywrotki sypią kartki.
- **98 s:** Karta na asfalcie (pętla do początku).

## 10. Narzędzia żartu (z przeglądu 10 kl./s, wszystkie 995 klatek)

Wzorzec opiera się na kilku powtarzalnych chwytach, które trzeba odtworzyć.

1. **Podmiana szyldu (~10 razy).** Stary napis znika, nowy wchodzi:
   - banner „SOLD! / NOW OWNED BY” zjeżdża z góry na szyld sklepu (17,0 s; 20,4 s);
   - okrągła tabliczka „SOLD!” wlatuje z boku (25,4 s);
   - szyld „NUGGETS FREE FOREVER” opada z sufitu, obracając się na zawiasie (26,6 s);
   - „MAPLETON SCHOOL” odpada, a „PETER'S SCHOOL” wsuwa się z boku (35,5 s);
   - plakietka „PRINCIPAL” przewraca się i wpada „PRINCIPAL PETER” (36,7 s);
   - „DETENTION” obraca się w „VIP GAMING ROOM” (44,6 s);
   - „WELCOME TO MAPLETON” przewraca się do tyłu i odsłania „NOW OWNED BY PETER” (49,5 s);
   - pieczątka „SOLD” na mapie USA (52,3 s);
   - tabliczka „SOLD!” na patyku wbija się w Ziemię (76,5 s).
2. **Liczniki kręcące się co klatkę (3 razy).** „GIVEAWAY R$ 5 739 → 1 000 000”, „PETER PLAYS 1 204 551 → 99 999 999 subscribers”, „AMOUNT OWED 499 496 445 → 76 488 077 956 407” (na końcu czerwony).
3. **Przedmioty sypią się albo rosną w kadrze.** Gry wpadają do wózka i piętrzą się (11,8–13,2 s), paragon drukuje się aż do podłogi (13,2–15 s), wywrotki sypią kartki (97,6 s), balony.
4. **Ekrany telefonu/aplikacji na cały kadr.** Wiadomości dopisują się po jednej (51 s, 73 s), aplikacja banku przechodzi przez stany: wezwanie → kciuk stuka → spinner → przekreślony $ → pytanie z matmy.
5. **Rysowanie na rekwizycie.** Czerwone kółko samo obrysowuje „LUNCH A+” (39,3 s), czerwony ✗ pojawia się przy pytaniu 4 (42,9 s), Rose dopisuje w kalendarzu „LEO'S B-DAY” → „EVERY FRIDAY” → „NEW WEEK” (64–66,5 s).
6. **Twarz zmienia się w trakcie ujęcia na słowie-kluczu** (na „found”, „crush”, „soon”). Postać odwraca głowę do kamery na swoje imię (Leo 15,0 s, dyrektor 93,5 s).
7. **Wstawki z błyskiem.** Biały błysk przesuwa się po karcie (1,1 s; 24,2 s; 98,7 s), gwiazdka-flara na końcu filmu.
8. **Plan ogólny „z góry”** dla skali: miasto z lotu ptaka (50 s), kolumna ciężarówek (94 s), Ziemia i Księżyc w kosmosie.

## 11. Wnioski produkcyjne (sposób RAINBOW dla Roblox)

- Każde zdanie lektora dostaje 2–4 ujęcia:
  - zbliżenie postaci z naklejką twarzy pasującą do słowa;
  - wstawkę/szyld/ekran z tekstem, który dosłownie pokazuje słowo;
  - czasem plan średni grupy.
- Ujęcia **0,4–1,5 s**, przeważnie statyczne kamery.
- Ruch w kadrze: animacja postaci, podmiany szyldów, liczniki, spadające przedmioty.
- Każdy szczebel eskalacji kończy się „podmianą szyldu” lub „pieczątką”, czyli wizualnym podpisem „to teraz moje / zrobione”.

## 12. Pomiary dodatkowe

**Ruch wewnątrz kadru** (udział zmienionych pikseli na klatkę, bez cięć, 135×240):

| Film | Mediana | p75 | p90 | Klatki prawie nieruchome (<0,2%) |
|---|---|---|---|---|
| **Wzorzec** | **0,025** | 0,072 | 0,140 | **33%** |
| DANCE TOWN | 0,093 | 0,156 | 0,227 | 2% |
| MINUS AURA | 0,051 | 0,098 | 0,164 | 7% |

U nas obraz rusza się 2–4× za dużo. Wzorzec jest spokojny, a ruch jest celowy: gest, podmiana szyldu, licznik.

**Głos wzorca** (ścieżka po demucs):

| Cecha | Wzorzec | Nasz (mix DANCE TOWN) |
|---|---|---|
| Środek ciężkości widma | 2161 Hz | 1905 Hz |
| Pasmo 2–4 kHz | 13,9% | 8,4% |
| Pasmo <200 Hz | 2,8% | 9,4% |
| Rozrzut RMS p10–p90 | 4,4 dB | 5,3 dB |
| Crest | 13,5 dB | 15,3 dB |

Wniosek dla naszego głosu (wstępny, pomiar na miksie DANCE TOWN przed atempo): górnoprzepustowy ~150 Hz, +3–4 dB w 2–4 kHz, mocniejsza kompresja. **Zastąpione przez §21** (pomiar po atempo 1,585 – różnica pasm prawie znika).

**Harmonia muzyki** (chroma, akordy):
- Utwór 1 (0–27,7 s): D-dur / h-moll, akordy D, F#m, Bm, A(#). Górna linia melodii w oktawie 5 (D5–A5, staccato ósemkami).
- Utwór 2 (27,7–99,5 s): Es-dur / c-moll, pętla Cm–E♭–A♭–E♭ oraz F–A♭–Fm–Dm–E♭, 108 BPM, stopa i bas.

**Paleta** (k-means 16, klatki co 1 s):

| Grupa | Kolory | Udział |
|---|---|---|
| Ciepłe złamane biele i szarości | #DEDCD1 19,4% · #BEBBB3 12,1% · #EAEDEB 10,7% | **42%** |
| Czernie (garnitury, kontury, ekrany) | #010203 10,7% · #171419 5,8% | 16,5% |
| Brązy (drewno, włosy) | #943B21 6,2% · #633017 3,6% · #AA6D42 3,6% | 13,4% |
| Szarości chłodne | #5A616E · #2F3E41 · #8D8E90 | 14,6% |
| Akcenty | żółty #D6C33E 3,7% · błękit nieba #6EADCE 3,5% · niebieski #1454B6 2,9% · fiolet #9621CE 1,6% · zieleń #4BA962 1,5% | ~13% |

Biel ma lekko ciepłą temperaturę.

**Kroje pisma:**
- Napisy lektora: Montserrat ExtraBold, biały.
- UI aplikacji/telefonu: Montserrat Bold/SemiBold (ciemny tekst na jasnoszarym, przyciski zielone z zaokrągleniem).
- Szyldy i tabliczki: gruby, okrągły, ozdobny krój (typu Luckiest Guy / Lilita One / Fredoka Bold), żółty na czerwonym lub granatowym, biały z cieniem.
- Prawa na tablicy: krój maszynowy, brązowy (typu Special Elite).
- Odręczne dopiski: marker (typu Permanent Marker).

## 13. Głos: test naszego głosu Roblox na tekście wzorca (0–13,04 s)

Scruffy Duck, eleven_v3, stab 0,5, sim 0,8.

| Wariant | Podobieństwo do wzorca | F0 | Długość | ASR prob |
|---|---|---|---|---|
| Surowy | 0,920 | 211 Hz | 21,44 s | — |
| Pauzy ≤0,14 s + atempo 1,23 | **0,927** | 220 Hz | 16,82 s (za wolno) | — |
| Pauzy ≤0,14 s + atempo 1,45 | 0,924 | 241 Hz | 14,26 s | 0,987 |
| Pauzy ≤0,14 s + **atempo 1,585** | 0,922 | 241 Hz | **13,04 s = wzorzec** | **0,985** |
| Wzorzec (ten sam odcinek) | 0,981 | 226 Hz | 13,04 s | 0,980 (cały film) |

Uwagi:
- `voice_settings.speed` w v3 nie działa: przy 1,2 wyszło 20,27 s zamiast 21,44.
- Przy atempo 1,585 mowa jest tak samo wyraźna jak we wzorcu (ASR 0,985 vs 0,980).
- Głos wzorca zaczyna się od razu w 0,00 s i kończy na 99,46 s, czyli bez wstępu i bez wybrzmienia.

**Ustawienia lektora dla sposobu RAINBOW:**
- Scruffy Duck v3 (jak zawsze dla Roblox);
- pauzy skrócone do ≤0,14 s;
- atempo ~1,58 (dobrane tak, by tempo wyszło ~282 sł./min);
- EQ: ~~HPF 150 Hz, +3 dB 2–4 kHz, kompresja~~ → **wg §21: HPF 70 Hz, +1,5 dB @3 kHz, +1,5 dB @200 Hz, bez kompresji** (pomiar po atempo; stara rada przesadzała);
- start 0,0 s.

## 14. Pełna lista ujęć (107) z tekstem lektora

| # | Czas | Kamera | Słowa | Obraz |
|---|---|---|---|---|
| 1 | 0.00–1.07 | push | In this town, I found a | Peter idzie po pasach, MS, karta na asfalcie z przodu |
| 2 | 1.07–1.90 | push | rainbow credit card | Wstawka: karta na asfalcie z błyskiem |
| 3 | 1.90–2.70 | pan | lying on the road. | Peter schyla się po kartę, MCU |
| 4 | 2.70–4.07 | static | I thought some kid had made it with markers, | Peter trzyma kartę, ulica |
| 5 | 4.07–5.37 | static | but when I went to buy a bag of chips, | Sklep: plan ogólny, Peter wchodzi |
| 6 | 5.37–6.37 | static | I handed the cashier the wrong | Wstawka: terminal na ladzie |
| 7 | 6.37–6.73 | pull | card. | Dłoń podaje kartę (szybki wjazd) |
| 8 | 6.73–7.80 | static | And somehow, it worked! | Kasjer CU, terminal APPROVED |
| 9 | 7.80–8.77 | static | So I went straight to GameStop | Fasada LEVEL UP GAMES, Peter wchodzi |
| 10 | 8.77–9.90 | static | and bought a PS5. | Peter i pudełko CONSOLE 5, ręka sprzedawcy |
| 11 | 9.90–10.70 | static | That worked too! | Peter unosi konsolę, oczy-gwiazdki |
| 12 | 10.70–11.83 | static | Then I bought a gaming PC, | Peter przy gaming PC, neon |
| 13 | 11.83–13.20 | static | every single game in the store, and | Wózek, gry wpadają i piętrzą się |
| 14 | 13.20–15.00 | static | PlayStation Plus for the next hundred years. | Kasa, paragon drukuje się do podłogi, ONLINE PLUS 100 YEARS?! |
| 15 | 15.00–16.20 | static | When Leo asked for a controller, | Leo odwraca się z padem, CU |
| 16 | 16.20–16.83 | static | I bought him the entire | Peter wręcza kartę Leo |
| 17 | 16.83–17.73 | static | GameStop. | Banner SOLD! NOW OWNED BY zjeżdża na GameStop |
| 18 | 17.73–18.43 | pan | My crush, Rose, | Peter ECU, twarz → serduszka |
| 19 | 18.43–19.53 | static | wanted a pink iPhone, | Rose w różowym sklepie, MS |
| 20 | 19.53–20.23 | pan | so I bought her an entire | Rose i Peter, Peter się odwraca |
| 21 | 20.23–21.20 | static | Apple Store. | Szyld PHONE PALACE + banner SOLD |
| 22 | 21.20–21.83 | static | Rose noticed a | Rose z paragonem, Peter obok |
| 23 | 21.83–23.30 | ? | tiny pencil symbol on my receipts, | Wstawka: ikonka ołówka (ECU) |
| 24 | 23.30–24.10 | pan | but I thought it was just the | Rose zdziwiona, Peter macha ręką |
| 25 | 24.10–24.67 | static | bank's logo. | Wstawka: karta z logo, błysk |
| 26 | 24.67–25.33 | static | Then we got hungry, | Trójka przed Burger Barn, od przodu |
| 27 | 25.33–25.70 | pull | so I bought | Peter, tabliczka SOLD wlatuje |
| 28 | 25.70–26.20 | push | McDonald's | Fasada BURGER BARN, plan ogólny |
| 29 | 26.20–26.70 | static | and made chicken | Trójka od tyłu przed tablicą MENU |
| 30 | 26.70–27.07 | static | nuggets free | Szyld spada z sufitu |
| 31 | 27.07–27.63 | static | forever. | NUGGETS FREE FOREVER! + trójka |
| 32 | 27.63–28.97 | static | But the ice cream machine was still broken. | Leo przy zepsutej maszynie do lodów |
| 33 | 28.97–29.77 | static | I paid NASA a | Szyld SPACE AGENCY rocket repair division, głowy wynurzają się |
| 34 | 29.77–30.90 | static | million dollars to fix it. | Czek PAY TO: SPACE AGENCY $1,000,000 |
| 35 | 30.90–32.03 | static | Even NASA couldn't fix it. | Inżynierowie NASA przy maszynie |
| 36 | 32.03–33.00 | static | The next morning, my math teacher | Klasa: nauczycielka przy tablicy |
| 37 | 33.00–33.60 | pan | gave me an | Peter w ławce, kartka testu |
| 38 | 33.60–33.80 | ? | F | Test z czerwonym F (krótko) |
| 39 | 33.80–35.07 | push | because I'd spent all night gaming. | Peter w fotelu gamingowym nocą, oczy-gwiazdki |
| 40 | 35.07–35.47 | static | So I bought the | Peter zły, przed szkołą |
| 41 | 35.47–36.33 | push | entire school. | Szkoła: MAPLETON SCHOOL → PETER’S SCHOOL |
| 42 | 36.33–37.40 | static | I made myself the principal and | Gabinet: plakietka PRINCIPAL → PRINCIPAL PETER |
| 43 | 37.40–38.50 | pan | printed my own report card. | Świadectwo na czerwonym tle |
| 44 | 38.50–39.30 | static | I even gave myself an | Peter za biurkiem trzyma świadectwo |
| 45 | 39.30–40.27 | static | A -plus in lunch. | Świadectwo 2D, kółko wokół LUNCH A+ |
| 46 | 40.27–41.17 | static | Then I made my teacher take | Nauczycielka i Peter w klasie |
| 47 | 41.17–41.90 | static | the same math test. | Nauczycielka CU z testem |
| 48 | 41.90–43.13 | static | She got one question wrong, | Test 99%, ✗ przy pytaniu 4 |
| 49 | 43.13–43.57 | static | so I called | Peter z telefonem Calling Teacher’s Mom |
| 50 | 43.57–43.90 | static | her mom. | Nauczycielka w szoku |
| 51 | 43.90–45.03 | static | I also turned detention into | Drzwi DETENTION, Peter |
| 52 | 45.03–45.20 | ? | a | Przejście przez drzwi |
| 53 | 45.20–46.27 | push | VIP gaming room. | Sala VIP, Leo w fotelu |
| 54 | 46.27–47.30 | push | Soon, kids from other schools | Leo gra, uśmiech |
| 55 | 47.30–48.13 | static | started begging me to cancel | Dzieci za płotem z transparentami |
| 56 | 48.13–49.10 | static | their homework too. | Peter przed szkołą z kartką zadań |
| 57 | 49.10–49.70 | static | So I bought the entire | WELCOME TO MAPLETON |
| 58 | 49.70–50.37 | pull | town. | NOW OWNED BY PETER → miasto z lotu ptaka |
| 59 | 50.37–51.07 | static | Then kids from other | Peter przy biurku z telefonem |
| 60 | 51.07–51.70 | static | states started messaging | Ekran: Messages (9,999+) |
| 61 | 51.70–52.10 | static | me. | Peter w szoku z telefonem |
| 62 | 52.10–53.13 | static | So I bought America! | Mapa USA, pieczątka SOLD |
| 63 | 53.13–53.93 | static | As president, I introduced | Gabinet Owalny: PRESIDENT PETER |
| 64 | 53.93–54.73 | static | three new laws. | Tablica THIS WEEK, kartki z prawami |
| 65 | 54.73–55.10 | static | Every | Peter uśmiech |
| 66 | 55.10–55.80 | static | kid must | LAW #1 EVERY KID MUST HAVE A GAMING SETUP |
| 67 | 55.80–56.00 | static | have | (krótkie) |
| 68 | 56.00–56.60 | pull | a gaming setup. | Zestaw gamingowy VICTORY / LEVEL 9 |
| 69 | 56.60–57.57 | static | Homework is illegal. | Młotek uderza w HOMEWORK |
| 70 | 57.57–59.30 | static | And parents must ask their kids for permission | Rodzic pyta dziecko o zgodę, router |
| 71 | 59.30–60.57 | static | before turning off the Wi -Fi. | Rodzic, router |
| 72 | 60.57–62.13 | pan | Then I made Leo the vice president. | VICE PRESIDENT LEO, balony |
| 73 | 62.13–62.93 | pull | He made his birthday a | Przyjęcie urodzinowe |
| 74 | 62.93–63.77 | static | national holiday. | Kalendarz NATIONAL HOLIDAY |
| 75 | 63.77–65.87 | static | Then Rose moved his birthday to every Friday. | Rose dopisuje w kalendarzu |
| 76 | 65.87–66.97 | static | She even made weekends five | EVERY FRIDAY → NEW WEEK |
| 77 | 66.97–67.70 | static | days long. | Rose i chłopaki, uśmiech |
| 78 | 67.70–68.53 | push | To celebrate, I gave | Peter uśmiech |
| 79 | 68.53–69.33 | static | a million Robux | GIVEAWAY R$ licznik |
| 80 | 69.33–71.27 | push | to everyone who subscribed to my YouTube channel. | PETER PLAYS licznik subów |
| 81 | 71.27–72.27 | static | Leo even subscribed using | Leo z laptopem |
| 82 | 72.27–73.23 | static | his grandma's account. | Ekran SUBSCRIBED GrannyKnits1952 |
| 83 | 73.23–74.53 | static | But now, kids from other countries | Ekran wiadomości z całego świata |
| 84 | 74.53–76.03 | push | wanted me to ban their homework too. | Peter prezydent, krzyżyki w oczach |
| 85 | 76.03–77.47 | push | So I bought the entire planet! | Ziemia + tabliczka SOLD |
| 86 | 77.47–78.40 | static | I was about to buy the moon | Księżyc z kartą |
| 87 | 78.40–80.10 | static | and turn it into a giant trampoline park | Park trampolin na Księżycu |
| 88 | 80.10–80.90 | static | when my phone buzzed. | Peter za biurkiem, twarz → O |
| 89 | 80.90–82.07 | push | Your credit card payment is due. | Ekran Rainbow Bank PAY NOW |
| 90 | 82.07–82.93 | static | I tapped pay now. | Kciuk stuka w telefon |
| 91 | 82.93–83.80 | static | But instead of asking for money, | Spinner Processing payment |
| 92 | 83.80–84.00 | pan |  | Money not accepted |
| 93 | 84.00–84.13 | ? | it | (krótkie) Peter |
| 94 | 84.13–84.70 | static | showed me a math | PAYMENT METHOD: MATH |
| 95 | 84.70–85.17 | static | question. Rose | Peter w szoku |
| 96 | 85.17–87.27 | static | quickly read the tiny words on the back of my card. | Rose czyta tył karty |
| 97 | 87.27–89.87 | push | Peter, for every dollar you spend, you have to solve one homework | Tył karty, drobny druk podkreślony |
| 98 | 89.87–90.53 | push | question. | Peter w szoku |
| 99 | 90.53–91.53 | static | I owed a hundred trillion | AMOUNT OWED licznik |
| 100 | 91.53–92.57 | static | math questions. | Prezydent Peter + Rose + Leo |
| 101 | 92.57–93.37 | static | Suddenly, my school | Brama Białego Domu, ciężarówki |
| 102 | 93.37–94.30 | static | principal pulled up outside the | Dyrektor odwraca się, CU |
| 103 | 94.30–96.23 | static | White House with 20 trucks full of homework. | Z góry: fontanna → kolumna ciężarówek |
| 104 | 96.23–97.13 | static | Good morning, Mr. President. | Dyrektor: Good morning |
| 105 | 97.13–97.57 | pan | Ready for some | Dyrektor, smycz PRINCIPAL |
| 106 | 97.57–98.03 | static | extra credit? | Wywrotki sypią kartki |
| 107 | 98.03–99.47 | push | What would you buy if you found this card? | Karta na asfalcie, najazd + flara (pętla) |

**Cięcie na granicy słowa:** mediana 0,000 s od początku najbliższego słowa (p25 −0,032, p75 +0,033), 92% cięć w ±0,1 s. Cięcia często wypadają tuż przed rzeczownikiem-pointą (rainbow, card., McDonald’s, nuggets, forever., F, VIP, entire), który dostaje własne ujęcie z szyldem lub wstawką.

## 15. Kadrowanie wszystkich 107 ujęć (środkowa klatka każdego ujęcia, `ref_rb/mid/sheet_1-3.png`)

| Plan | Liczba | Udział | Numery ujęć |
|---|---|---|---|
| CU/ECU (głowa 35–60% szerokości) | 13 | 12% | 7, 15, 16, 18, 47, 50, 56, 61, 77, 78, 81, 102, 104 |
| MCU (głowa + tors) | 17 | 16% | 3, 4, 8, 10, 11, 12, 27, 37, 39, 40, 49, 59, 88, 92, 95, 98, 105 |
| MS (cała postać lub 2–3 postacie, często zza biurka/lady) | 30 | 28% | — |
| WS / fasada / szyld / kosmos / z lotu ptaka | 17 | 16% | — |
| Wstawka rekwizytu (z góry 45–70° albo od frontu) | 22 | 21% | — |
| Ekran 2D na cały kadr | 8 | 7% | — |

Wysokość i kierunek kamery:
- Prawie zawsze na wysokości oczu postaci lub lekko wyżej (5–15° w dół).
- Szyldy i fasady z dołu lub na wprost. Rekwizyty z góry.
- Postacie przeważnie od przodu lub w 3/4. Widok zza pleców (≈10 ujęć) tylko gdy grupa patrzy na szyld, tablicę lub ekran.
- Często pierwszy plan: blat, lada, biurko z plakietką (PRESIDENT PETER, PRINCIPAL), który zasłania dolną część kadru.

Kompozycja:
- Postać w środku kadru albo lekko z boku.
- Napis wypada na torsie postaci (62% wysokości), więc głowa jest nad napisem, w pasie 25–50% wysokości.

Ciągłość:
- Ten sam plan zdjęciowy trwa 2–6 ujęć (np. GameStop: ujęcia 9–17, Gabinet Owalny: 63–100 z przerwami).
- Po wyjściu na wstawkę albo ekran wraca się do postaci w tym samym planie.

## 16. Jak takie filmy są robione (research)
- (hipoteza z researchu, nie z pomiaru) Kanały „In this town…” nagrywają sceny w **Roblox Studio** (własne mapy z darmowych modeli Toolbox), postacie = awatary R6 graczy/UGC.
- Animacja: **Moon Animator 2** albo wbudowany Animation Editor; kamera ustawiana skryptem / Moon (keyframe'y kamery), stąd 68% statycznych ujęć i krótkie, liniowe pushe.
- Montaż w CapCut/Premiere: cięcia co ~0,9 s na onsetach słów, napisy jedno słowo (Montserrat ExtraBold, biały + cienki czarny kontur), muzyka biblioteczna pod głosem bez duckingu, głos TTS przyspieszony.
- Oświetlenie: domyślne Roblox „Future/ShadowMap”, jasne, białe wnętrza, miękkie cienie, lekki bloom lamp sufitowych, połyskliwa marmurowa podłoga (odbicia).
- Źródła: devforum.roblox.com/t/how-to-make-roblox-animations-for-trailersyoutube/2572053 ; videohighlight.com/v/qGhhl_mp5Pk ; devforum.roblox.com/t/how-to-do-highlight-animation-effect/3935040
- Wniosek dla nas (Blender): EEVEE, światło dzienne białe (bez niebieskiego nieba w kadrze wnętrz), ambient wysoki, cienie miękkie, bloom na lampach, podłoga z teksturą marmuru + lekki połysk; kamera = statyczne kadry + krótkie liniowe pushe.

## 17. Katalog twarzy (decale) – szczegóły do odtworzenia
Wszystkie twarze: płaskie czarne kreski na kremowej/beżowej skórze (#F2D9B8–#EAD3B0), BEZ rumieńców, BEZ brwi brązowych (brwi = czarne grube kreski tylko w wybranych minach).
1. **neutral** – dwa pionowe czarne owale (oczy, ~8% szer. głowy) + krótka pozioma kreska ust. Najczęstsza.
2. **O / zdziwienie** – oczy-owale + małe czarne „o” usta (czasem czerwone wnętrze).
3. **smug/grin** – szeroki biały uśmiech z zębami (czarny obrys), oczy łuki ^ ^ lub zmrużone.
4. **wściekła** – brwi ukośne \ / grube, oczy kreski, usta krzywa lub „O” z zębami; wąsy dla dorosłych.
5. **zmartwiona** – brwi /\ smutne, oczy z białym błyskiem, usta falista linia (~).
6. **zakochana** – różowe serca zamiast oczu (półprzezroczyste) + kreska „u”.
7. **chciwość** – zielone $ w oczach + ogromny biały uśmiech.
8. **szaleństwo** – żółte gwiazdki w oczach + czerwone otwarte usta z obwódką.
9. **płacz/pot** – kropla potu niebieska przy skroni (decal dodatkowy).
10. **zirytowana** (kobieta) – półprzymknięte oczy z rzęsami, płaska kreska.
Grubość kreski ≈ 3–4% szer. głowy; brak gradientów; twarz zmienia się na słowo-klucz (cięcie, nie morph).
Fryzury: UGC „strand” (pasma, kępki), jasny blond, brąz, kręcone; dużo objętości ponad głową. Ubrania: tekstury koszul (garnitur czarny z białą koszulą i krawatem, bluzy), spodnie z teksturą dżinsu.
Głowa: klasyczny walec Roblox z zaokrągleniem, szer. ~1,2× tułowia/2.

## 18. Oświetlenie i plan
- Wnętrza: biel/kremy, kolorowe akcenty (prostokąty kolorowe na ścianie, czerwona lada, żółty szyld), sufit biały z lampą-bloomem.
- Cienie: miękkie, krótkie, kontaktowe pod postaciami; brak mocnych kontrastów; twarz zawsze oświetlona frontalnie.
- Plener: niebo jasnoniebieskie przechodzące w biel przy horyzoncie, mgła/haze rozjaśniająca dal, domki podmiejskie, asfalt szary z białymi pasami.
- Podłoga: marmur szary/biały z żyłkami i połyskiem.
- Kolor: niskie nasycenie całości (sat 0.18) – akcenty nasycone, ale tylko na małej powierzchni.

## 19. Parametry ruchów kamery (do skryptu ujęć)
- push (15×): mediana 1,07 s, zoom 7,8 %/s (≈ +8% skali na ujęcie), dryf 4 %W/s → w Blenderze: dolly-in ~6–8% dystansu na 1 s, liniowo (bez ease).
- pull (5×): 0,6 s, −4,7 %/s, pan 8,7 %W/s.
- pan (9×): 0,7 s, 4,2 %W/s – powolny, liniowy.
- static (74×): pan < 0,5 %W/s → kamera absolutnie nieruchoma (zero szumu/handheld).
- Brak roll, brak whipów, brak shake.

## 20. Akordy muzyki (chroma CQT per takt)
- Utwór 1 (0–27,7 s, takt 2,61 s @92 BPM): cykl 4 taktów ≈ **D – F#m – F# – Bm** (powtórzony). Jasny centroid 1320 Hz, pizzicato/pluck + dzwonki, bez basu.
- Utwór 2 (27,7 s–koniec, takt 2,22 s @108 BPM): **Cm – Cm – Eb – Eb – Ab – Eb**…, potem **F – Ab – Fm – Dm(°) – Eb**. Ciemniejszy (centroid 992 Hz), stopa + bas.
- Do syntezy: U1 = D, F#m, Bm, F# (pluck sinus+trójkąt z szybkim zanikiem, arpeggio 1/8), U2 = Cm, Eb, Ab, Fm (pad + bas 1/4 + kick na 1 i 3, hat 1/8).

## 21. Korekta EQ głosu (pomiar pasm, głos po atempo 1,585)
| | centroid | <300 Hz | 300–2k | 2–4k | 4–8k |
|---|---|---|---|---|---|
| wzorzec | 2035 | 0.087 | 0.503 | 0.246 | 0.163 |
| Scruffy bez EQ | 2007 | 0.072 | 0.533 | 0.219 | 0.175 |
| HPF150 +3dB@3k + kompresja (stara rada §13) | 2138 | 0.062 | – | 0.255 | – |
| **HPF70, +1,5 dB@3k, +1,5 dB@200** | **2033** | 0.074 | 0.517 | 0.235 | 0.173 |
Wniosek: stara rada (HPF 150 + kompresja) przesadza. Finalnie: `highpass=f=70,equalizer=f=3000:t=q:w=1:g=1.5,equalizer=f=200:t=q:w=1:g=1.5`, bez kompresora (dynamika p95/p50 już 3,1 dB vs 3,2 dB wzorca).

## 22. Ekrany UI 2D – specyfikacja (2. przegląd arkuszy s_02, s_06)
- **Aplikacja telefonu** (81–84 s): pełny kadr, tło jasnoszare #E9E9E7, nagłówek marki w kolorze (różowy #E0287A), treść Montserrat Bold ciemnoczerwona/czarna wyśrodkowana, przycisk-pigułka zielony #2ECC71 z białym tekstem „PAY NOW”; potem spinner (fioletowy pierścień) „Processing payment…”, potem przekreślony czerwoną kreską zielony „$” + „Money not accepted”. Każdy stan = osobne ujęcie 0,5–0,8 s.
- **Licznik długu** (90–91 s): czarne tło, „AMOUNT OWED” czerwono-pomarańczowy, liczba biała z przecinkami rosnąca co klatkę, „MATH QUESTIONS” pod spodem.
- **Quiz** (84 s): kremowe tło, „PAYMENT METHOD: MATH” czerwony mały, „Question 1 of 100,000,000,000,000” szary, duże „48 ÷ 6 = ?” czarne, szary przycisk.
- **Drobny druk** (87–89 s): kartka na biurku 3D, tekst czarny Montserrat Black wersalikami z **żółtym podświetleniem** linii (#F7EB6B), mała etykieta „Peter” w ramce nad tekstem → u nas „Max”.
- **Wiadomości** (51 s): „Messages (9,999+)” nagłówek, dymki szare zaokrąglone, tekst czarny.
- **Szyld wjeżdża/spada** (26–27 s): żółty szyld obraca się i opada w kadr (0,3 s), potem statyczny.
- **Czek** (30 s): biały czek „PAY TO: …”, kwota zielona rosnąca.
- **Kolumna ciężarówek** z lotu ptaka (94–95 s): rzędy kolorowych ciężarówek na alei → u nas 20 ciężarówek brokułów (ujęcie 89) z góry.
- Tabliczki imienne „PRESIDENT PETER” = czarna plakietka z żółtym tekstem na pierwszym planie biurka → u nas „ASSISTANT NOAH”, „MAX” przy mównicy.

## 23. Drugi przegląd (s_03, s_05, s_07) – dodatkowe chwyty
- **Ujęcie zza głowy (OTS)**: kamera tuż za czubkiem głowy bohatera, patrzymy na ekran/kalendarz (64–71 s) – włosy zajmują dolną 1/3 kadru; idealne pod nasze ujęcia TV (21, 22, 31, 33, 64) zamiast płaskiego UI.
- **Pisanie po rekwizycie**: różowy marker dopisuje na kalendarzu (64–66 s) – kolejne stany tekstu co ujęcie.
- **Licznik subskrypcji rośnie** między ujęciami (1,2 mln → 7,2 → 47,9 → 99,9 mln) – liczba zmienia się co cięcie, nie płynnie.
- **Etykieta SOLD! na patyku** wbita w planetę (76–77 s) – zabawkowa skala; kosmos = czarne tło + gwiazdy, Ziemia kreskówkowa (niebieska, zielone łaty, białe chmury-kulki).
- **Raport/test na biurku** z bliska, lekko pod kątem (37–42 s), duże czerwone „A+/F”, zielone ptaszki.
- **Szyld zmienia treść** (DETENTION → VIP GAMING ROOM, 44 s) – ten sam kadr, podmiana tekstu = gag.
- **Pętla końcowa**: ostatnie 3 ujęcia = przedmiot na asfalcie z błyskiem (glint przesuwa się po karcie), identyczne jak ujęcie 2 – plus pytanie CTA.
- Plener: niebo bladoniebieskie, słońce z bloomem w kadrze (97,5 s), ciężarówki z reflektorami, papiery latające w powietrzu.
- Twarz dorosłych mężczyzn: wąsy siwe + grube okulary (dyrektor) – u nas nauczycielka z okularami.

## 24. Jasność i nasycenie per ujęcie (107 ujęć, środek ujęcia, pas 5–62% wys.)
- lum: p10 0,22 / **mediana 0,66** / p90 0,89; sat: p10 0,02 / **mediana 0,20** / p90 0,52.
- Ujęcia „plenerowe” (niebo/niebieskie, 39): lum 0,60, sat 0,31. Wnętrza (68): lum **0,75**, sat **0,14**.
- Ciemne ujęcia (<0,30): 16 z 107 (15%) – czarne garnitury w CU, neonowy sklep gier, kosmos, ekran AMOUNT OWED, fotel gamingowy nocą.
- Cel dla nas: wnętrza białe/kremowe lum 0,7–0,8; plener 0,6 z bladym niebem; ~15% ujęć ciemnych (kosmos, noc u Noaha, TV w ciemnym salonie, czarne ekrany UI) – nie więcej.

## 25. Materiały i skóra (zbliżenia 8× pikseli)
- Skóra: bardzo jasny krem **#F3E9D6** (dziewczyna), chłopak #EAD3B0; bez cieniowania twarzy poza łagodnym spadkiem światła.
- Twarz neutral (z bliska): oczy = wysokie owale (h:w ≈ 1,6), kolor prawie czarny #1E1712, rozstaw ≈ 0,45 szer. głowy, na wysokości 40% od góry; usta = pozioma kreska z zaokrąglonymi końcami, szer. ≈ 0,32 szer. głowy, grub. ≈ 4%.
- Powierzchnie mają **delikatny szum materiału Roblox** (Plastic/Fabric – drobne „włókno” na żółtej ścianie, aksamitna faktura czerwonego topu) → w Blenderze: Noise Texture skala ~300–600, siła bump 0,05–0,1, wariacja koloru ±3%. Nie gładki plastik.
- Ubrania: spódnica z teksturą (plisy, nadruk serduszek), top z puszystą fakturą – tekstury 2D na prostych bryłach.
- Napis: biały, czarny obrys ~2 px @480 (≈ 4,5 px @1080) **plus ciemny cień przesunięty w dół** ~2 px @480 (≈ 4–5 px @1080), lekkie rozmycie – efekt „wypukły”.

## 26. Trzeci przegląd 10 kl./s (z_03: 15–22,5 s) – ruch wewnątrz ujęcia
- Zasada: **najwyżej JEDNA akcja na ujęcie**, reszta zamrożona (brak idle-kołysania, brak oddychania, brak mrugania).
- Akcje i czasy: obrót postaci o ~150° w 0,6 s (Leo, kl. 150–156); wyciągnięcie ręki z kartą 0,5 s (162–167); banner SOLD! zjeżdża z góry w 0,35 s i stoi (169–172); podniesienie kartki 0,4 s (212–217); ołówek – powolny dryf/obrót kamerą.
- **Zmiana twarzy w trakcie ujęcia bez cięcia** dokładnie na słowie-kluczu (neutral → serduszka na „crush”, kl. 177→178) – podmiana tekstury w 1 klatce.
- Postać stojąca w MS: zupełnie nieruchoma przez 1 s (Rose, 184–194).
- Wniosek do animacji: pose() statyczne, jedna interpolacja ease-out 0,3–0,6 s na ujęcie (ręka/obrót/wjazd szyldu), set_face na onsecie słowa-klucza.
- z_09 (60–67,5 s): szyld „HAPPY NATIONAL LEO DAY” **pojawia się skokowo** w trakcie ujęcia (kl. 624, bez animacji); nagłówek kalendarza zmienia się skokowo NATIONAL HOLIDAY → EVERY FRIDAY → NEW WEEK dokładnie na słowie (kl. 652, 667) przy niemal stałym kadrze → podmiana tekstur na onsecie słowa = główny gag. Machnięcie ręką Leo 0,3 s (609–612). Ujęcia kalendarza: powolny najazd.
- z_13 (90–97,5 s): licznik AMOUNT OWED zmienia się **co klatkę** (wykładniczo, 10⁸→10¹³ w 0,3 s), na końcu liczba robi się czerwona i nieczytelna. Dyrektor **odwraca głowę** do kamery w 0,3 s (kl. 934–937) = „reveal”. Ujęcie z lotu ptaka: **pochylenie kamery w górę** od fontanny do alei z kolumną ciężarówek w 1,2 s (943–955) – jedyny dłuższy ruch kamery, użyty jako odsłona skali → u nas ujęcie 89 (20 ciężarówek brokułów).
- z_01 (0–7,5 s): otwarcie = bohater **idzie w stronę kamery** (chód Roblox: nogi ±35°, ręce ±35°, ~2 kroki/s) przy powolnym najeździe; twarz O na „found”. Wstawka karty: **błysk (glint) przesuwa się ukośnie** po karcie w 0,3 s. Podniesienie: szybki najazd + opuszczenie kamery do schylającej się postaci (0,8 s). W planie ogólnym sklepu bohater **wchodzi z lewej** chodem (1,3 s) – chód jest dozwolony jako ta „jedna akcja”.
- z_05 (30–37,5 s): **obrót szyldu o 180° wokół osi pionowej** w 0,4 s (MAPLETON SCHOOL → PETER'S SCHOOL, kl. 355–359) – druga strona ma nowy tekst; **fotel obraca się** i odsłania bohatera (363–366, 0,4 s); tabliczka PRINCIPAL **przewraca się i podmienia** na PRINCIPAL PETER (368–370); dłoń kładzie test na ławce (330–337, 0,7 s); obłok dymu (szare kule rosnące 0,3 s) przy naprawie maszyny; kwota na czeku zmienia cyfry co kilka klatek.
  → u nas: baner „SCHOOL YEAR” obraca się na „SKIPPED!” (ujęcie 39), tablica sceny recitalu obraca się na „THE END” (63), kalendarz MON podmiana (50).
- z_07 (45–52,5 s): **wiadomości dopisują się jedna po drugiej** co ~0,15–0,2 s (lista rośnie w dół, kl. 511–516); szyld WELCOME TO MAPLETON **obraca się** (kamera lekko obiega, 494–497) i odsłania NOW OWNED BY PETER; **pieczątka SOLD pojawia się skokowo** na mapie na słowie „bought” (524); fotel gamingowy obraca się do kamery (455–460); dzieci za kratą płotu z transparentami (plan ogólny, warstwa krat na pierwszym planie).
  → u nas: Messages (ujęcie 53) z dopisywaniem; mapa USA + stempel CHRISTMAS skokowo (55); Noah na fotelu obraca się (59/60).
- z_11 (75–82,5 s): tabliczka SOLD! na patyku **zjeżdża z góry i wbija się** w planetę (0,4 s, kl. 765–769); Ziemia/Księżyc stoją, kamera bez ruchu; na Księżycu postacie **skaczą na trampolinach** (ciągły ruch góra-dół w planie ogólnym – wyjątek od „jednej akcji”, bo to tło-gag); przycisk PAY NOW lekko pulsuje; kciuk stuka w telefon (0,2 s). Twarz bohatera zamyka oczy (zadowolenie) → O na „buzz” – podmiana w ujęciu.
  → u nas: planeta Ziemia z tabliczką „YEAR 3000” wbijaną z góry (67); kosmici machają transparentami (71).
- z_12 (82,5–90 s): spinner **obraca się** (fioletowy łuk); czerwona kreska **rośnie przez zielony $** w 0,1 s; Rose **podnosi kartę do oczu** (0,3 s, 857–863) twarz O; **drobny druk trzymany 2,6 s – najdłuższe ujęcie filmu** (873–898), kadr nieruchomy, żółte podświetlenie, napisy lektora lecą po tekście → u nas ujęcie 82 (cała kwestia „Max, every second you skip…” w JEDNYM długim, nieruchomym kadrze ~2,3 s).
**Koniec trzeciego przeglądu (wszystkie 15 arkuszy 10 kl./s).**

## 27. Obsada i czas ekranowy (z opisów 107 ujęć; dolna granica)
- Bohater (Peter) ≥32 ujęć / ≥26% czasu (realnie ~40% z ujęciami, gdzie jest w tle), przyjaciel Leo 7 ujęć / 7%, sympatia Rose 8 / 9%, nauczycielka 4 / 3%, dyrektor 3 / 2% (finał), rodzice 2, kasjer 1, NASA 1, tłum dzieci 1.
- Pozostałe ~50% czasu: szyldy, rekwizyty, ekrany UI, plany ogólne miejsc – **połowa filmu to nie postacie**.
- U nas (storyboard): Max ~31 ujęć, Noah 5, Lily 8, mama 5, nauczycielka 3, Mikołaj 2, kosmici 2, dzieci 2 → zgodne proporcje.

## 28. Włosy i ubrania z bliska (Leo, 6,8 s)
- Włosy kręcone UGC: **dziesiątki zakrzywionych płatków** (spłaszczone, podwinięte „listki” 0,15–0,3 szer. głowy), kolor średni brąz #8A5A3A z ciemnym spodem #4A2E1E i jasnymi krawędziami #B07A50, silny self-shadow między płatkami; objętość +40% ponad głowę, grzywka zasłania górę czoła i brwi.
- Twarz Leo: oczy = małe czarne pionowe kapsułki (h ≈ 0,14 szer. głowy), **brwi = grube czarne skośne kreski** (lekko zmarszczone), usta = krótka pozioma kapsułka. Skóra opalona #E8C49A.
- Bluza: płaska tekstura 2D „classic shirt” – zielona #2BD12B, czarne sznurki **pikselowe ze schodkowymi krawędziami**, biała koszulka pod spodem z ciemnym konturem, zamek błyskawiczny jako pikselowy pasek. Ręce = ten sam materiał (rękawy) do nadgarstka.
- Światło: kluczowe z przodu-góry, lekko z lewej; brak ostrych cieni na twarzy.
- Peter (blond): włosy „spiky quiff” z cienkich ostrych pasm w górę-w prawo, kolor #E2C58A z ciemniejszymi korzeniami #A88A58.

## 29. Poziomy w czasie i przejście muzyki
- Głos (stem demucs, okna 3 s): −13,0…−14,6 dB RMS – stały; muzyka −28,3…−31,4 dB → **muzyka 15–17 dB pod głosem przez cały film**, bez duckingu, bez narastania na końcu.
- Przejście U1→U2 (~27,7 s): **twarde cięcie bez przejścia** (U1 ma rytmiczne pulsowanie pluck −26/−42 dB, od 27,8 s U2 równy poziom −31…−33 dB z basem). Brak efektu, brak ciszy.
- Do miksu: voice −14 dB RMS, music −30 dB RMS; master limiter do ~−9 LUFS.

## 30. Errata po przeczytaniu całości
- §6 „idle z lekkim kołysaniem” → poprawione: brak idle (pomiar 10 kl./s, §26).
- §6 odblaski w oczach → tylko w niektórych minach; neutralna bez odblasku.
- §2 „pauzy ≤0,26 s” → cel produkcyjny wg testu §13: pauzy przycinane do ≤0,14 s + atempo ~1,58 (maks. 0,26 s to górna granica wzorca).
- §12 rada EQ (HPF 150, +3 dB, kompresja) → zastąpiona §21 (HPF 70, +1,5 dB @3k i @200 Hz, bez kompresji).

## 31. Ujęcia a zdania (pomiar words.json × shots.json)
- 48 zdań; **ujęć na zdanie: mediana 3** (rozkład: 1×5, 2×13, 3×15, 4×9, 5×4, 6×1, 7×1); zdanie mediana 9 słów / 1,9 s.
- **4,36 słowa na ujęcie**.
- **45 z 47 zdań zaczyna się cięciem** (±0,12 s) → nowe zdanie = nowe ujęcie, prawie zawsze.
- Nasz storyboard: 425 słów / 96 ujęć = 4,4 sł./ujęcie ✓; zdania 1-ujęciowe (L6, L13, L23–25, L32, L36) ≈ 7 ✓.

## 32. Kalibracja napisu (dopasowanie renderu PIL do kadru „gamestop”, 8,6 s)
- Siatka parametrów (stroke 1–3, cień dx 0–1, dy 0–5, pozycja): najlepsze dopasowanie **Montserrat ExtraBold 34 px, obrys 2 px, cień czarny przesunięty dx +1, dy +2 px** (przy 480 szer.).
- Przy 1080×1920 (×2,25): **font 76 px, obrys 4–5 px, cień dx +2, dy +5 px**, cień twardy (bez rozmycia lub rozmycie ≤1 px), czarny 100%.
- Szerokość „gamestop” z obrysem: wzorzec 184 px, nasz render 183 px ✓.

## 33. Utwór 1 – barwa i rytm do syntezy
- Onsety: 164 w 27,5 s, **IOI mediana 0,163 s = szesnastki przy 92 BPM** (p25 0,116, p75 0,209).
- Obwiednia: spadek do −20 dB w **~0,20 s** → krótki pluck (pizzicato/marimba), bez sustainu.
- Harmoniczne/perkusja: +20,8 dB → prawie bez perkusji; szczyt widma 721 Hz (~F#5), centroid 1328 Hz.
- Dźwięki (chroma na onsetach): C#, F#, A, D, B, A# – arpeggia akordów **F#m / D / Bm / F#** w oktawie 5, szesnastkami.
- Synteza: sinus + 2. i 3. harmoniczna (0,4/0,15), atak 3 ms, zanik wykładniczy τ≈0,06 s; drugi głos dzwonek (sinus ×4 częst., cichszy −12 dB) na ćwierćnutach; bez basu i bębnów.

## 34. Utwór 2 – barwa i rytm do syntezy
- Tempo **107,7 BPM**; harmoniczne/perkusja **+6,8 dB** (dużo więcej perkusji niż U1); centroid 990 Hz (ciemniej).
- Bas: f0 mediana **67 Hz ≈ C2** → bas gra prymy akordów Cm/Eb/Ab/Fm w oktawie 2; ósemki.
- Onsety ogółem co ~0,186 s (≈ szesnastki/ósemki z synkopą).
- Synteza: kick (sinus 55→40 Hz, 120 ms) na 1 i 3 + lekki na „i” po 2; hi-hat (szum HP 7 kHz, 30 ms) ósemki −18 dB; bas piłokształtny przez LP 400 Hz, ósemki; pluck jak U1 w oktawie 4–5 grający arpeggia; pad cichy −10 dB.

## 35. Krzywa tempa (okna 10 s)
| okno | 0–10 | 10–20 | 20–30 | 30–40 | 40–50 | 50–60 | 60–70 | 70–80 | 80–90 | 90–100 |
|---|---|---|---|---|---|---|---|---|---|---|
| sł./min | **324** | 270 | 294 | 306 | 288 | 246 | 252 | 270 | 306 | 246 |
| ujęć | 11 | 9 | 14 | 11 | 13 | 13 | 9 | 7 | 11 | 9 |
- **Hak najszybszy (324 sł./min)**, środek równy 250–300, zwrot (80–90 s) przyspiesza do 306, kara/CTA wolniej (246). Gęstość cięć 7–14 / 10 s; najwolniej montowane 70–80 s (kosmos, długie plany).
- Dla nas: w głosie nie zmieniamy tempa sztucznie (jedno atempo), ale hak (L1–L2) pisany krótkimi słowami → wyjdzie szybszy; w zwrocie więcej cięć.

## 36. Czwarty przegląd 10 kl./s – arkusze parzyste
- z_02 (7,5–15 s): bohater **wchodzi tyłem do kamery przez drzwi** sklepu (WS, 1 s); konsola **unoszona nad głowę** (0,3 s) z oczami-gwiazdkami; **światła RGB komputera zmieniają kolor** co ~0,3 s (jedyny „ambient” ruch); **wózek zapełnia się** – pudełka gier pojawiają się po jednym co ~2 klatki i piętrzą (cała sekunda, 118–131); **paragon wydłuża się** do podłogi (13–15 s) z napisem TOTAL na końcu; szyld sklepu z dołu, przycięty u góry.
- z_04 (22,5–30 s): wstawka ołówka zupełnie statyczna 0,8 s; błysk przechodzi po karcie (242–243, 2 klatki); okrągła tabliczka SOLD **wlatuje z lewej** przy głowie (255–256); **tablica menu i żółty szyld opadają z sufitu, wahając się na zawiasie** (263–268, 0,5 s); głowy inżynierów **wynurzają się zza lady** (290–297, 0,7 s); trójka postaci od przodu stoi idealnie nieruchomo 0,6 s.
  → u nas: stos testów rośnie po jednym (ujęcie 17), góra brokułów rośnie (93), szyld „NO MORE MONDAYS” opada z zawiasem (52), ekran „SKIP AD” (TV) jak RGB – miganie dozwolone.
- z_06 (37,5–45 s): **czerwone kółko rysuje się samo** wokół LUNCH A+ (animacja kreski 0,5 s, 394–399) na płaskim ekranie 2D; czerwony ✗ pojawia się skokowo przy pytaniu 4 (429) na słowie „wrong”; szyld DETENTION **obraca się o 90°** i wraca jako VIP GAMING ROOM (446–448); bohater unosi telefon „Calling Teacher's Mom” do kadru (432–433).
- z_08 (52,5–60 s): fotel obraca się i odsłania bohatera (533–535); **kartki praw przypinają się po kolei** do tablicy (skokowo, 542–545); **młotek uderza** w pudełko HOMEWORK (zamach w dół 0,3 s, 567–572); rodzic podnosi kartkę zgody.
  → u nas: czerwony krzyżyk rysuje się na kalendarzu MON (50), stempel „SKIPPED” skokowo na teście (17), kartka DETENTION podawana do kadru (37).
- z_10 (67,5–75 s): wielki uśmiech „celebrate” trzymany 0,7 s bez ruchu; licznik GIVEAWAY skacze co klatkę (5 739 → 1 000 000 w 0,25 s, potem stoi); licznik subskrypcji **stoi 5 klatek, potem rośnie wykładniczo** do 99 999 999 i staje; nowa mina Leo **„:3” złośliwa** (ukośne zamknięte oczy + kocie usta „w”); lista wiadomości rośnie o 1 wpis co ~0,15 s.
- z_14 (97,5–99,5 s): wywrotki sypią kartki – **cząsteczki papieru lecą w powietrzu** z bloomem słońca; **ostatnie ujęcie: ciągły najazd ~1,5 s od daleka do bliska (≈ +60% skali)** na przedmiot na asfalcie, w ostatnich klatkach **gwiazdka-flara** (krzyżowy błysk) na przedmiocie → ostatnie ujęcie ma najmocniejszy najazd w filmie.
  → u nas: ujęcia 95–96 (pilot na asfalcie) – długi najazd + flara krzyżowa; mina „:3” dla Noaha/Lily przy psotach (np. 63, 59).
**Koniec czwartego przeglądu – wszystkie 15 arkuszy 10 kl./s obejrzane dwukrotnie.**

## 37. Prozodia lektora (pYIN na stemie głosu × words.json)
- Mediana F0 224 Hz. Refren „the entire X”: „entire” 237–262 Hz, X 241–270 Hz (**+10–20% nad medianą**), a na szczycie eskalacji „entire planet!” **329 → 380 Hz (+70%)** – krzyk radości.
- Słowa z „!” (4): mediana **376 Hz** (+68%). Słowa kończące zdanie: F0 jak reszta (222 Hz), ale **dłuższe: 0,26 s vs 0,18 s** (wydłużenie frazy zamiast spadku tonu).
- Wniosek do skryptu v3: wykrzykniki TYLKO na szczytach (u nas: „my room was already clean!”, „That worked too!”, „straight to Christmas!”, „free Wi-Fi forever!”), refren „So I skipped…” zwykłą kropką; Scruffy v3 sam podnosi ton na „!” (sprawdzić w nagraniu: F0 słów z „!” ≥ +40%).

## 38. Kroje szyldów – test porównawczy (render vs kadr „SOLD! / OWNED BY”)
- Porównano Luckiest Guy, Lilita One, Montserrat Black, Fredoka: **wzorzec = Montserrat Black** (geometryczne okrągłe O i D, szerokie litery, płaskie zakończenia) – NIE krój „komiksowy”. To samo: „NUGGETS FREE FOREVER!”, „PRESIDENT PETER”, „PETER PLAYS”, „AMOUNT OWED”.
- Wyjątki: „BURGER BARN” – skondensowany gruby (≈ Lilita One); „LAW #1…” – maszynowy (≈ Special Elite), brązowy; dopiski – marker (Permanent Marker).
- Pobrane do `scratchpad/fonts/`: Montserrat-VF (warianty Thin…Black), LilitaOne, LuckiestGuy, SpecialElite, Fredoka-VF, PermanentMarker. (Uwaga: stare Fredoka.ttf/Nunito.ttf miały 378 B – były uszkodzone, usunięte.)
- Poprawka §12 („gruby, okrągły, ozdobny krój typu Luckiest Guy”) → **Montserrat Black** dla większości szyldów.

## 39. Trzeci przegląd środkowych klatek (mid/sheet_1) – scenografia wnętrz
- Wnętrza mają **duże okna na ulicę** (widać domki, auta, niebo) – to one rozjaśniają kadr i dają błękit w tle wnętrz (ujęcia 5, 6, 8, 10, 32, 35, 36).
- **Sufit często w kadrze**: biały z prostokątnymi panelami świetlnymi (emisja + bloom) – ujęcia 29–30, 33, 35; kamera wtedy na wysokości pasa postaci, lekko w górę.
- Lady/blaty: kolorowe (zielona, żółta, czerwona w cegiełki), blat jasny marmur; regały z kolorowymi kostkami-pudełkami (gry) = tanie wypełnienie kolorem.
- Plan „od tyłu” (29, 30): trzy postacie tyłem przed tablicą menu – czytelny układ do szyldów.
- CU (7, 18): kamera na wysokości oczu, głowa ~55% szerokości, tło = jasna ściana z kolorowymi prostokątami (rozmyte lekko przez niską rozdzielczość, nie DOF).
- mid/sheet_2 (37–72): ujęcia „władzy” (prezydent/dyrektor) **z dołu, z wysokości blatu** – plakietka z nazwiskiem na pierwszym planie zajmuje dolne 25–35% kadru (63, 65, 67, 72); szyldy plenerowe od frontu z trawą w dole kadru (57, 58); szkoła z cegły z flagą z lekko dolnej perspektywy (40, 55); tablica zielona z kredowymi napisami w tle klasy (46, 49) – zawsze tekst w tle związany z treścią.
  → u nas: Noah „ASSISTANT NOAH” plakietka z dołu (59), Max przy mównicy „MAX · CLASS OF SKIP” (42–43), tablica „MATH CLASS” z kredą (16).
- mid/sheet_3 (73–107): ekrany UI stanowią zwarty blok w zwrocie (89–94: 4 z 6 ujęć to ekrany) → zwrot opowiadany „interfejsem”; kosmos = czarne tło z kropkami gwiazd, planety-kule z łatkami; finał w plenerze: kamera nisko przy ziemi, auta z reflektorami, białe kartki-cząsteczki; ostatnie ujęcie: przedmiot na asfalcie z białymi pasami po bokach (kadr z góry, ~60°).
  → u nas zwrot (73–84) też blokiem UI: ekran pilota TIME LOAN DUE, drobny druk, licznik YEARS SKIPPED.

## 40. Mina „shocked” i ręka R6 z bliska (2,6 s)
- Oczy: czarne owale (h:w ≈ 1,25) z **białą kropką-odblaskiem w lewym górnym rogu** (~30% średnicy oka); rozstaw ≈ 0,35 szer. głowy, nieco bliżej siebie niż w neutralnej.
- Usta: czarne „O” (pionowy owal, ~0,22 szer. głowy) z **białym błyskiem/zębami w środku** (biały półksiężyc u góry).
- Ręka R6 = koniec ramienia bez dłoni: prostopadłościan w kolorze skóry od mankietu w dół (~35% długości ramienia); mankiet = pikselowy biały pasek z czarną kreską.
- Asfalt: ciemnoszary #4E5566 z gęstym jasnym ziarnem (granulat, skala ziarna ~1/200 szer. kadru), pasy białe matowe #F2F2F2, krawężnik jasny.
- Fasady tła: kremowe ściany #E8E2D0, niebieskie drzwi/okna #2D63C8, bordowe daszki #8E3A4A.
- Miny specjalne (34,3 / 43,3 / 68,0 s): **gwiazdki** = żółte 4-ramienne gwiazdy z czarnym obrysem w miejscu oczu + ogromne czerwone usta-półksiężyc z czarnym grubym obrysem (zajmują dolne 45% twarzy); **zła** = brwi grube ukośne ku środkowi, oczy wąskie kreski, usta poziome z ząbkiem/wykrzywione; **mega-uśmiech „celebrate”** = biały szeroki półksiężyc z czarnym grubym obrysem od ucha do ucha, oczy łuki ^^ (ukryte za grzywką). Wszystkie płaskie, bez cieniowania, wypełniają 70–90% szerokości twarzy – **miny są duże, czytelne z daleka**.

## 41. KARTA CELÓW (podsumowanie do produkcji i QA)
| Obszar | Cel (wzorzec) | Jak mierzymy |
|---|---|---|
| Długość | ~90–100 s, start głosu 0,00 s | ffprobe |
| Głos | Scruffy v3, pauzy ≤0,14 s, atempo ~1,58 → 270–290 sł./min; F0 ~225–240 Hz; EQ §21 | whisper + pYIN |
| Głośność | −9 LUFS, LRA ≤3; muzyka 15–17 dB pod głosem | ebur128, demucs |
| Muzyka | U1 pluck 92 BPM (F#m/D/Bm/F#), bez basu → twarde cięcie ~28% filmu → U2 108 BPM Cm/Eb/Ab/Fm z kickiem i basem | ucho + chroma |
| SFX | brak | — |
| Napisy | Montserrat ExtraBold 76 px, biały, obrys 4–5 px, cień dx2 dy5, środek y=62,3%, 1 słowo, małe litery, zmiana na onsecie | klatki |
| Cięcia | ~100 ujęć, mediana 0,87 s, p10 0,4, p90 1,45; 90%+ na onsecie słowa; nowe zdanie = cięcie; tylko twarde | cuts.py |
| Kamera | statyczna ≥65% czasu; pushe liniowe ~8%/s; finał długi najazd | cammot.py |
| Ruch w kadrze | mediana 0,025, ≥30% klatek prawie nieruchomych; 1 akcja na ujęcie | alive.py |
| Kadry | CU 12%, MCU 16%, MS 28%, WS/szyld 16%, wstawki 21%, UI 7–12% | ręcznie |
| Obraz | lum 0,66 (wnętrza 0,75), sat 0,18–0,20, edge ~0,09, dark ~0,08, blue ~0,05 | king_metrics.py |
| Postacie | R6, tekstury ubrań 2D, włosy z płatków/pasm, decale klasyczne duże; bez idle | oko |
| Gagi | podmiana szyldu (obrót/zjazd/opad), stempel, liczniki co klatkę, stosy rosną, UI telefonu, rysowanie po rekwizycie, mina na słowie | storyboard |
| Pętla | ostatnie ujęcie = pierwsze ujęcie przedmiotu, najazd + flara | oko |

## 42. Porównanie obrazowe: DANCE TOWN (nasz) vs wzorzec – konkretne błędy do uniknięcia
1. **Ośnieżone góry i pagórki w tle** – we wzorcu tło to domki, kuliste drzewa, latarnie i blade niebo; gór brak. → usunąć pierścień gór/wzgórz z b_base.
2. **Noc i ciemne granaty** (ok. 40% kadrów DT) – wzorzec 85% jasnych ujęć. → noc tylko w ujęciach 60–61 (Noah), kosmos 67.
3. **Bryły zbyt zaokrąglone (bevel 0,12–0,26)** – wzorzec: ostrzejsze R6 (bevel ~0,04–0,06 tułów/kończyny, głowa walec). → rbox bev ≤0,06.
4. **Twarze małe, „kawaii”, brązowe brwi, uśmiech z zębami w kącie** – wzorzec: duże czarne decale (oczy 0,14 szer. głowy, miny 70–90% twarzy). → nowe decale.
5. **Pływające tabliczki-etykiety („PLAN 1”, „MAYOR”, „STATUE”)** – we wzorcu brak etykiet UI nad głowami; tekst jest W ŚWIECIE (szyld, plakietka na biurku, tablica). → zero fit_tag.
6. **Szerokokątna perspektywa i kamera z dołu tuż przy postaci** (zniekształcenia) – wzorzec: ogniskowa umiarkowana (pion. FOV ~40–50°), kamera na wysokości oczu. → fov 40–45°, dystans większy.
7. **Ubrania jednolite + doklejone bryły (kieszeń, sznurki 3D)** – wzorzec: tekstury 2D na prostych bryłach (sznurki, krawat, koszula NARYSOWANE). → tekstury PIL na tułów/ręce/nogi.
8. **Nuty/efekty latające, disco, światła kolorowe** – wzorzec: brak efektów, poza celowymi gagami. → bez dekoracyjnych FX.
9. **Napis niżej i bez grubego obrysu/cienia** → §32.

## 43. Na jakim słowie pada cięcie (106 cięć)
- **58% cięć na słowie funkcyjnym** rozpoczynającym frazę („I” 10, „So” 8, „and” 6, „Then” 6, „But” 5, „the/a” 8) – czyli cięcie na początku frazy/zdania; **42% na słowie treściowym** (rzeczownik-pointa: „gamestop”, „nuggets”, „planet”…).
- Reguła montażowa: cięcie (a) na początku każdego zdania i frazy po przecinku/spójniku, (b) dodatkowo tuż przed rzeczownikiem-pointą, który dostaje własną wstawkę/szyld. Storyboard 96 ujęć trzyma tę regułę (słowa-cięcia: „So”, „Then”, „Lily”, rzeczowniki).

## 44. Zakres tonalny i balans bieli (100 klatek)
- Luminancja p1/p5/p50/p95/p99 = 0,00 / 0,00 / 0,61 / 0,93 / 0,97 → **pełna czerń obecna** (garnitury, ekrany, kosmos), **biele wysokie, ale prawie nieprzepalone** (>0,98 tylko 0,7% pikseli).
- Jasne piksele (L>0,85): R 0,901, G 0,904, B 0,858 → **biel lekko ciepła** (B −5%). Ustawić światło #FFF6E8 i/lub grade: B ×0,96 w światłach.
- Grade końcowy: bez podnoszenia czerni, bez kontrastu „filmowego”; ewentualny lekki S-curve tylko gdy lum < 0,6.

## 45. Ile klatek w ujęciu „żyje” (próg >1% zmienionych pikseli)
- Mediana ujęcia: **62% klatek z ruchem** (p25 37%, p75 89%); całkowicie nieruchomych ujęć tylko **13/107**; ujęć ruchomych >80% klatek: 35.
- Łącznie 61% klatek ma ruch >1% (pushe, gesty, liczniki, wjazdy), ale ruch jest MAŁY (mediana zmienionych pikseli 2,5%).
- Korekta planu technicznego: render „tylko klatek dynamicznych” zaoszczędzi ~35–40% (nie 50%). Nie zamrażać całych ujęć na siłę – każde ujęcie ma mieć 1 małą akcję lub wolny push.

## 46. Okładka (cover.png 1280×720, auto-miniatura YouTube z ~61 s)
- Kadr wyższej jakości niż plik 480p: **drewno biurka = realistyczna tekstura słojów** (Roblox Wood), plakietka czarna z **złotym Montserrat ExtraBold** („VICE PRESIDENT LEO”), balony błyszczące (gładki plastik z odblaskiem), ściana kremowa #F1E9C2, drzwi białe.
- Wniosek: oryginał był ostry (wgrany co najmniej 720p) – miękkość pliku wzorca to kompresja pobrania. **Nie rozmywamy celowo**; render 720p → 1080 lanczos wystarczy.
- Ta sama miniatura pokazuje, że YouTube wybrał kadr z mega-uśmiechem + plakietką → warto mieć w środku filmu wyrazisty kadr „postać + tabliczka z tytułem” (u nas ujęcie 59 „ASSISTANT NOAH”).

## 47. Weryfikacja synchronizacji słów (ASR na stemie głosu vs na miksie)
- Whisper large-v3-turbo na czystym głosie (demucs) vs na miksie: **467 = 467 słów, różnica onsetów mediana 0,000 s, p90 |Δ| 0,020 s** → words.json jest dokładny do 1 klatki; wszystkie pomiary cięć/napisów (§4, §14, §31, §43) są wiarygodne.
- Dla nas: timing napisów i cięć liczyć whisperem na czystym głosie przed dodaniem muzyki (ten sam model).
