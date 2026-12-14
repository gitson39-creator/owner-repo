# k12 TURTLE HOUSE: specyfikacja po rundzie 2 analizy wzorca KING

Źródło: `analizy/king_analiza.md` rozdz. 14 i `analizy/king_runda2_notatki.md`. Lektor, napisy i muzyka zostają bez zmian (dźwięk zgodny z wzorcem). Przebudowie podlega obraz.

## A. Postacie

Reguły wspólne (wszystkie postacie i zwierzęta):
- Matowe: roughness 1, specular 0, skóra = diffuse + ~40% emisji koloru bazowego.
- Kontur #2E0905: głowa 0,066·R, ciało 0,055·R.
- Rękawy i ręce: promień 0,23·R. Dłonie-rękawice: 0,3×0,2×0,34·R z liniami palców.
- Rysy twarzy: linie 2,5–3% średnicy głowy, brwi ~5%, bez odblasku w oczach.
- Rumieńce i zarost tylko tam, gdzie wpisano niżej.

| Postać | Wzorzec | Wygląd |
|---|---|---|
| Ajschylos młody (AESY) | młody król / degustator | Czarna czapka włosów z falistą linią i złotą opaską. Biała tunika-beczułka z rysowanymi fałdami i fioletową szarfą ze złotym brzegiem. Skóra #F2BD6F. Pieprzyk. |
| Ajschylos stary (AESO) | starzec z koroną | Łysy (połysk tylko na czubku: gag „jak skała”), złoty wieniec laurowy. Biała broda „zmięta folia”, białe wąsy-kokarda, białe krzaczaste brwi. Oczy: pełne czarne owale. Zmarszczki łukami. Szata fioletowa ze złotymi pasami. |
| Wróżka (FT) | truciciel | Kaptur ciemnozielony #1E3A1E z jaśniejszą lamówką, czarna grzywka, blada twarz #F0E2C8. Uśmieszek złośliwy z jednym zębem, ciężkie powieki. Szata do ziemi, złote kolczyki. Kula świeci zielono-fioletowo z bloomem. |
| Królowie w teatrze | król / generałowie | Korony z 7–9 szpicami i kamieniami, fioletowe szaty, czarne brody. Jeden z wąsem. |
| Przyjaciele | kucharz, generał | Chusta w grochy, wąsy rysowane, kolorowe tuniki (turkus, oranż, czerwień). |
| Tłum | goście uczty | Instancje 6 wariantów (fryzura, opaska, kolor szaty). W planie ogólnym mogą stać tyłem. |
| Sęp | nowy | Brązowo-złote pióra z rysowanymi liniami, jaśniejsza głowa z czarną „brodą” piór (sęp brodaty), oczy rysowane, gniewne brwi, kontur. |
| Żółw | nowy | Zielona skóra matowa, pancerz z teksturą heksagonów i ciemnymi liniami, oczy rysowane (przerażone w locie). |
| Mewa | nowy | Biała z szarymi skrzydłami, żółty dziób z czerwoną kropką, oczy rysowane. |
| Chłopak na parkingu | chłopiec z food trucka | Niebieska czapka, bluza z kapturem (np. zielona), cienkie nogi w dresie, białe buty, uśmiech z zębami. |

## B. Scenografie (palety z k-means wzorca)

| Zestaw | Ujęcia | Paleta / światło | Gęstość i rekwizyty |
|---|---|---|---|
| Namiot wróżki (W) | s01, s04, s20, s21 | #AB0904, #71074D, #ED9E0B, #50231B. Ciepłe świece z bloomem, fioletowe wypełnienie, cienie #220C1F. | Ściany z tkanin w pasy z gwiazdami i półksiężycami, okrągły stół z obrusem w romby, kula na złotej podstawie, świeczniki, półki ze słojami, dywan z meandrem. Rekwizyt na 1. planie: kula, kielich, karty. |
| Teatr nocą (N/W) | s03, s19 | #631923, #E89618, #3C1DA2, #352527. Pochodnie co 3 m, księżyc z poświatą, gwiazdy. | Półkole trybun z tłumem (~150 instancji), skene z kolumnami i fioletowymi banerami, królowie na złotych tronach w 1. rzędzie, kotary. Przelot kamery nad tłumem. |
| Ulica nocą (N) | s02, s05, s07, s10 | #662216, #A23E0F, #DF7A17, #49309D. Pochodnie na murach, okna świecące żółto, lampiony. | Duże płyty bruku z grubym granatowym konturem, mury z rysowanymi blokami, drewniane drzwi z okuciami, wozy, amfory, girlandy i lampiony nad ulicą, stragan z jedzeniem, tawerna z ciepłymi oknami. |
| Pole nocą / burza (N) | s06, s09 | #3C1DA2, #352527, #995FCA. Księżyc, gwiazdy. Przy burzy błysk i deszcz/śnieg jako smugi. | Ognisko z żarem (ciepłe źródło), tobołek, oliwki, kamienie z rysowanymi krawędziami. |
| Miasto w trzęsieniu (N) | s11 | Noc + pożary: #DF7A17 i fiolet. | Białe domy z czerwonymi dachami, pękające mury, drzazgi, kurz, ludzie w koszulach nocnych. Ajschylos siedzi na zewnątrz z miską oliwek. |
| Mur z kreskami (N/W) | s12 | #AE6A2E, #EEBA71 + fiolet. | Mur pokryty kreskami liczenia (pęczki po 5), ognisko, przelot kamery wzdłuż muru. |
| Drzewo w zachodzie (Z) | s08 | Złota godzina: niebo pomarańcz-róż-fiolet, słońce nisko, długie cienie. | Drzewo oliwne-lizak z teksturą liści, zwoje papirusu, kałamarz. |
| Wzgórze Sycylii (Z) | s13, s15, s17, s18 | Jak wyżej. Teren z teksturą trawy i ścieżek, góry low-poly w tle, drzewa-lizaki, skały z rysowanymi krawędziami. | Ruiny kolumn, kwiaty, krzewy. Skała, na którą ptaki zrzucają żółwie, z pękniętymi skorupami wokół. |
| Niebo (Z) | s14 | Gradient pomarańcz → fiolet, płaskie malowane smugi chmur, słońce z bloomem. | Sęp z żółwiem, przelot kamery. |
| Parking i bar (D) | s16 | #B80A2A, #0E6672, #F1B441, #1274E6. Dzień, niebo prawie poza kadrem. | Kolorowy bar z owocami morza (falbana z półkoli, sznur żarówek, szyld), kolorowe auta, asfalt z plamami i liniami, mewa z małżem. |

Tekstury (mktex.py, 512 px):
- Każda ma ciemne krawędzie (2–4% kafla), odręczne pęknięcia i plamy jak akwarela.
- Ornamenty: meander, romby, gwiazdy, półksiężyce.
- Posadzki z lekkim połyskiem.

## C. Kamera (cel: średni przepływ ≥5,5 px/kl. przy 270 px, p90 ≥12)
- Każde ujęcie: ciągły najazd albo jazda boczna przez cały czas, a co ~1,2 s szarpnięcie (0,2–0,6 s) na nowy obiekt z post-blurem.
- Kamera lekko z góry (20–45°), szeroki obiektyw (fov 65–85°), głowa 25–40% szerokości w planach średnich.
- Udział planów: zbliżenia 21%, średnie 49%, ogólne i inserty 30%.
- Przejścia między scenami:
  - przenikanie 4–6 klatek w ruchu (podwójna ekspozycja);
  - albo wycierka zasłoną lub kolumną w 1. planie;
  - albo przelot przez bramę.
  - Twarde cięcie tylko na zwrotach: s11 (trzęsienie), s18 (uderzenie).
- Hook s01:
  - 0–1,2 s: najazd z kulą na obiektywie;
  - 1,2–2,4 s: łuk kamery na Ajschylosa;
  - ~2,4 s: w kuli zielona wizja spadającego domu;
  - 3,1 s: szarpnięcie.

## D. Efekty
- Bloom w finish dla ognia, świec, kuli, księżyca i słońca.
- Żar i iskry nad pochodniami i ogniskami.
- Drzazgi i kurz przy trzęsieniu.
- Krople potu 3D i strumienie łez w zbliżeniach.
- Gwiazdki i kurz przy uderzeniu żółwia.
- Smugi światła w namiocie.

## E. Kontrola (przed pełnym renderem)
1. Stille wszystkich 21 ujęć obok klatek wzorca z tabeli 14.7: tablice `board*.jpg`.
2. `narzedzia/king_metrics.py` na stillach i na podglądzie. Cele:
   - nasycenie ≥0,65;
   - luminancja 0,28–0,38;
   - krawędzie ≥0,12;
   - ciemne piksele ≥0,08;
   - czerwień + złoto + fiolet ≥0,6;
   - błękit ≤0,10.
3. Przepływ kamery na podglądzie: średnio ≥5,5, p90 ≥12.
4. Jeśli którykolwiek punkt nie przechodzi albo tablice nie wyglądają jak wzorzec, wracam do analizy (runda 3). Dopiero potem pełny render.
