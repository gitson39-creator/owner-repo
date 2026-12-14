# k12 TURTLE HOUSE: runda 3 analizy (2026-12-14, 15:30 UTC)

**Wejście:** pełny render k12 v2 (`turtle_house.mp4`, 72,5 s) porównany ze wzorcem `The_Invincible_King_shorts.mp4`.
- Próbkowanie: 2 kl./s, 145 klatek naszych i 148 wzorca.
- Narzędzia: `narzedzia/king_metrics.py` oraz `qa/r3.py`, który dodaje wielkość twarzy, światła, kontrast lokalny i krawędzie w pasach kadru.

## 1. Wyniki pomiarów

| Miara (mediana) | Wzorzec | k12 v2 | Ocena |
|---|---|---|---|
| Nasycenie | 0,712 | 0,833 | za wysokie |
| Luminancja | 0,317 | 0,235 | za ciemno |
| Krawędzie (edge) | 0,144 | 0,041 | 3,5× za mało |
| Ciemne piksele | 0,128 | 0,166 | ok / lekko za dużo |
| Czerwień | 0,278 | 0,387 | za dużo |
| Złoto/pomarańcz | 0,305 | 0,106 | 3× za mało |
| Fiolet | 0,199 | 0,113 | za mało |
| **Twarz w kadrze: mediana powierzchni** | **0,100** | **0,013** | twarze 8× za małe |
| Klatki z twarzą >3% | 84% | 31% | |
| Klatki z twarzą >8% | 60% | 6% | |
| Jasne światła (L>0,7) | 0,140 | 0,037 | 4× za mało |
| Kontrast lokalny (std 9×9) | 0,079 | 0,039 | 2× za mało |
| Krawędzie: góra / środek / dół | 0,090 / 0,148 / 0,177 | 0,015 / 0,042 / 0,060 | góra kadru u nas pusta |

**Przebieg w czasie** (okna 6 s, twarz / jasne światła):
- Wzorzec trzyma twarz 0,04–0,37 i światła 0,03–0,19 przez cały film.
- My mamy twarz 0,00–0,03 przez cały film, a jasne światła prawie zero poza parkingiem.

## 2. Przyczyny

1. **Finish niszczy ostrość i jasność.**
   - `MB=1` (post motion blur) obniża edge z 0,066 do 0,045.
   - `GEXP=1.18` jako wykładnik >1 PRZYCIEMNIA półtony: lum spada z 0,300 do 0,250.
   - Test na 60 klatkach:

     | Ustawienia | edge | lum |
     |---|---|---|
     | `MB=0`, `GEXP=0.85`, unsharp 150% | 0,085 | 0,359 |
     | dotychczasowe | 0,045 | 0,255 |

2. **Kadrowanie odwrotne niż we wzorcu.**
   - Wzorzec jest „postaciocentryczny”: prawie każda klatka to plan średni lub zbliżenie postaci z głową na ~25–45% szerokości kadru, a za nią gęsta scenografia.
   - W rundzie 2 BŁĘDNIE oddaliłem kamerę (`RK=1.3`, wymuszone wysokie ujęcie). Powstały plany ogólne z małymi postaciami albo ujęcia bez postaci: niebo s14, wzgórza s13/s15/s17/s18, mur s12, parking s16.
3. **Postacie i sceny za ciemne.**
   - Wzorzec oświetla twarze jasno nawet w nocy (twarz jest najjaśniejszym elementem kadru).
   - Ma też dużo jasnych źródeł: złote obramowania, świece, okna, korony.
   - U nas noc zabija postacie (FILL 0,35), a złota w scenografii jest mało.
4. **Paleta.**
   - Za dużo czerwieni: ceglany bruk, czerwone mury i dywany.
   - Za mało złota (złote ramy, meandry, kolumny, ciepłe światło).
   - Za mało fioletu (draperie, szaty, cienie).
5. **Gęstość detalu.**
   - Krawędzie wzorca to geometria: kolumny, schody, meandry, korony, meble, rekwizyty w 1. planie.
   - U nas krawędzie dają głównie szumy tekstur, a góra kadru to gładkie niebo lub ciemność.

## 3. Plan zmian (runda 3), kolejność wykonania

### A. Finish
- `MB=0.25`, `BLOOM=0.5`, `GEXP=0.85`, `SAT=1.15`, `CON=1.08`.
- Unsharp: radius 1.6, percent 150.

### B. Kamera
- `RK=0.62`.
- Minimalna wysokość 0,30·R zamiast 0,55·R.
- Cel na wysokości głowy (bez obniżania o 0,18·R).
- Każde ujęcie musi mieć twarz postaci na ≥8% kadru przez ≥60% czasu.

Ujęcia bez postaci dostają postać na 1. planie:

| Ujęcie | Zmiana |
|---|---|
| s12 (mur z kreskami) | orbita na AESY/AESO przy murze; kreski za postacią |
| s13–s18 (wzgórze, niebo) | orbity na twarz AESO; sęp i żółw w zbliżeniu (s14) |
| s16 (parking) | mewa i małż w dużym planie |

### C. Światło na postaciach
- `FILL` zależny od presetu: namiot 0,6, noc 0,65, złota godzina 0,5.
- Lampa „key” podążająca za kamerą (area, ciepła) skierowana na cel ujęcia.
- Twarze mają być najjaśniejszym elementem.

### D. Paleta scen
- Bruk ulicy: piaskowo-złoty zamiast czerwonej cegły.
- Mury: ochra/złoto z fioletowymi cieniami.
- Dodać złote obramowania i meandry na ścianach, drzwiach i trybunach.
- Draperie fioletowe w namiocie i teatrze.

### E. Gęstość
- Rekwizyty w górnej części kadru: girlandy, lampiony, belki, banery, gałęzie.
- Kolumny i obramowania.

### F. Kontrola przed pełnym renderem (bez wyjątków)
Stille wszystkich 21 ujęć przez finish (`gradest`) oraz `r3.py`. Progi:

| Miara | Próg |
|---|---|
| Twarz: mediana | ≥0,06 |
| Klatki z twarzą >3% | ≥75% |
| Jasne światła | ≥0,08 |
| edge | ≥0,10 |
| lum | 0,28–0,36 |
| Złoto | ≥0,2 |
| Czerwień | ≤0,33 |

Nie przechodzi → runda 4 analizy, nie render.
