# Sposób „KING” — kreskówka 3D jak „The Invincible King” (od 14.12.2026)

Ten styl zastępuje stary sposób „kreskówka 3D” (k10/k11) przy filmach robionych na wzór „The Invincible King”.
Pełna analiza wzorca z pomiarami: `analizy/king_analiza.md`. Nie mieszać z metodą Roblox ani ze starą kreskówką (Alloway).

## 1. Scenariusz
- 240–260 słów na ~72–74 s (≈215–222 słowa/min mowy). Prawdziwa historia podana jak absurdalna anegdota.
- Bloki: **hook-paradoks** (0–6 s) → **„You see,” + retrospekcja** → **eskalacja (lista 3+1 gagów)** → **status („For years…”)** →
  **zwrot w czasie teraźniejszym** → **próba/napięcie** → **„You see,” nr 2 = współczesna analogia** → **puenta** → **krótkie zdanie końcowe odwracające pierwsze**.
- Każde zdanie musi dać się narysować (konkretny obraz). Koniec na ostatnim słowie, bez CTA, bez wyciemnienia.

## 2. Głos (ElevenLabs)
- **Arthur Casual `sfJopaWaOtauCD3HKX6Q`, model `eleven_v3`, stability 0.5, similarity 0.9, style 0.5, speaker boost.**
- Nagrać 2 duble całości, wybrać lepszy (podobieństwo do wzorca liczone `vt/sc.py` + ASR).
- Obróbka: `pt.py` (skraca pauzy >0,24 s do 0,19 s) → `atempo=1.12`. Wynik ~216 sł./min, podobieństwo 0,915 do narratora wzorca.
- Jeśli ASR źle słyszy słowo: wygenerować samo zdanie 3×, sprawdzić ASR na wycinku, wkleić w ciszy między zdaniami (wyrównanie głośności RMS, fade 10 ms).
- `words.json` = słowa ze scenariusza + czasy z ASR (format `[słowo, t0, t1]`).

## 3. Postacie (`kr/common/kgc.py`, `faces.py`, `cloth.py`)
- `KChar(key, atlas, H=1.55, cloth_tex=..., skirt=..., hair='cap'|'fringe', beard='short'|'long', hat='wreath', ...)`:
  głowa-kula (średnica ≈0,30 wzrostu), tułów-beczka z tokarki (UV: front u=0,75), ręce/nogi-kapsuły na pustych obiektach (ramię, łokieć, biodro, kolano), dłoń-bułka z kciukiem, uszy 3D, włosy-czapka/wianuszek, broda 3D z „guzowatym” Displace.
- Twarz: **atlas 22 min** (`ATLAS=1 python3 faces.py <dir> <key> '<styl json>'`, siatka 6×4 komórek po 640 px), rzutowany z przodu w przestrzeni obiektu. Zmiana miny: `C.set_expr('laugh')` (przestawia przesunięcie UV, bez przeładowania obrazu). Otrucie/choroba/bladość: `C.set_sick(k)`.
- Styl twarzy (runda 2): linie 2–3% średnicy głowy, brwi ~5%, oczy ciężkie powieki BEZ odblasku, nos gruby „L”, rumieńce i zarost tylko wyjątkowo; starcy: pełne czarne pionowe owale oczu, zmarszczki łukami, białe wąsy-„kokarda”.
- Ubrania: `cloth.py` (baza + pasy brzegowe z meandrem/kropkami, szarfa po skosie, pas, emblemat, fałdy).
- Kontur: odwrócona powłoka (Solidify, flip normals), grubość głowa 0,066·R, ciało 0,055·R (≈3,3% średnicy głowy), kolor **#2E0905** (ciemny czerwonobrązowy, nie czarny). **Materiał konturu jest przezroczysty dla promieni cienia** (Light Path → Is Shadow Ray) — bez tego kontur rzuca cień na całą postać i twarz robi się szara i ziarnista (to był błąd starych filmów k10/k11).
- Materiały postaci: MATOWE (roughness 1, specular 0); skóra = diffuse + ~40% emisji koloru bazowego (rozrzut luminancji oświetlonej twarzy ≤0,12, jak wzorzec 0,68–0,79). Połysk tylko złoto/metal.
- Skóra bazowa **#F0BE78** (w renderze daje ~#F8C675 jak wzorzec). Widok kolorów **Standard** (nie AgX — AgX odbarwia, to był jeden z powodów bladości k10/k11).
- Miny zmieniać co 0,2–0,6 s, na akcentowane słowa. Postać nigdy nie stoi martwo (oddech, kołysanie, gesty).

## 4. Scenografia i światło
- Każda scena gęsta: wzory na ścianach/podłogach/tkaninach, rekwizyty, rekwizyt pierwszego planu blisko obiektywu.
- Kolor docelowy (cały film): **nasycenie mediana ≈0,69, luminancja mediana ≈0,34** (sprawdzać skryptem statystyk na klatkach). Stare filmy miały 0,43 / 0,48 — za blado.
- Noc: fiolet-granat (#441595/#3B20A1) + ciepłe pochodnie/świece/okna. Dzień: niebo #1FB7F2, piaskowiec #C4A86A, mocne słońce z cieniami.
- Bloom na ogniu, smugi wolumetryczne gdzie pasuje, DOF z bokeh w części ujęć, cząsteczki (krople, kurz, iskry, płatki śniegu).

## 5. Kamera
- Bardzo szeroki obiektyw (pionowe FOV ~70–90°), kamera przy postaci, głowa 25–40% szerokości kadru w planach średnich. Udział planów: zbliżenia 21%, średnie 49%, ogólne/inserty 30%.
- **Nigdy nie stoi**: ciągły najazd (+8…+60%/s) lub jazda w bok, szarpnięcie/przelot co ~1,2 s (0,2–0,6 s), potem wolny dryf.
- Scena = ciągły ruch kamery 4–6 s, w scenie przejścia szarpnięciem na kolejne obiekty co 1–2 s.
- Mocny motion blur (Eevee motion blur lub w post przy szarpnięciach).

## 6. Montaż
- ~13–15 scen. Między scenami przenikanie **4–6 klatek** w ruchu, czasem przejście przez obiekt na 1. planie (zasłona, słup). Twarde cięcia tylko w 2–3 punktach zwrotnych.

## 7. Napisy
- Montserrat ExtraBold, biały, cienki ciemny obrys + miękki cień, bez animacji. Grupy 1–2 słów (średnio 1,7), pojawiają się 0,09 s przed słowem.
- Środek tekstu na **70,8% wysokości**; **Montserrat ExtraBold 76 px przy 1080×1920** (skalibrowane na wzorcu), obrys ~3 px.

## 8. Dźwięk
- Podkład ciągły, spokojny „storytelling” (trzymane akordy + szarpana melodia), ok. 117 BPM, **~25 dB pod głosem**, bez duckingu.
- SFX tylko na zdarzenia (~10–12 na film). Całość −14 LUFS.

## 9. Kontrola przed wysłaniem
- Arkusz stopklatek obok klatek wzorca (ta sama skala), statystyki koloru, napisy na 70,8%, ASR całego lektora, długość ~72–74 s.
- Nie pisać użytkownikowi „gotowe”, dopóki obraz nie wygląda jak wzorzec.

## Poprawki z kalibracji k12 (obowiązkowe)
- **Kierunek postaci**: zawsze `yaw_to(poz_postaci, poz_kamery, ±20)` (przód postaci = −Y). Postać tyłem do kamery = błąd.
- **Kamera**: celować w `C.headw()`, ustawiać ją 0,5–1,3 m od głowy (plan „głowa + tors”), fov 58–72°. Plany ogólne to ~30% czasu (przeloty nad tłumem, inserty rekwizytów), ale zawsze w ruchu.
- **Siedząca postać przy stole**: podnieść ją na pufę (z ≈ 0,24), a kamerę ustawić ~0,15 m nad oczami, żeby blat nie zasłaniał twarzy.
- **Scenografia**: proporczyki (`bunting`), lampiony, amfory, stragany z pasiastymi markizami, banery na ścianach, krzewy i kwiaty; rekwizyty także na 1. planie.
- **Wzgórze z kuli**: współrzędne obiektu to jednostkowa kula, więc `box` = gęstość × promień (6,6 dla r=30). Wysokość terenu bierz z `hz(x, y)`.
- **Akcesoria i broda**: złota opaska (`hat='wreath'`); broda to toczony klin pod ustami (lathe), nie kula.
- **Tłum na trybunach**: z = wysokość TOPU stopnia; włosy jako większa kula przesunięta w tył (inaczej z-fighting).
- **Montaż**: `FIN=finish_king.py SAT=1.3 GEXP=1.18 CON=1.06 MB=1` (post motion blur na szarpnięciach).
- **Podgląd ruchu**: najpierw `prev.sh` (252 px, co 2. klatka), dopiero potem render końcowy.

## Runda 2 analizy (14.12, nadrzędne wobec powyższego) — szczegóły: `analizy/king_analiza.md` rozdz. 14
- **Pora i miejsce**: ~62% ciepłe wnętrza, ~16% noc na zewnątrz, ~22% dzień. Jeśli fabuła dzieje się w plenerze, przenieść ją w noc (pochodnie, księżyc) albo w złotą godzinę. Niebo w kadrze ograniczać.
- **Kończyny**: rękawy/ręce 0,2–0,23 średnicy głowy; nogi cienkie (0,12) albo grube w szatach; dłonie-rękawice ~0,4 średnicy głowy z 3–4 liniami palców i kciukiem.
- **Broda**: biała „zmięta folia” — drobny, silny szum (noise ~0,02 R, siła ~0,12 R) z postrzępionym brzegiem.
- **Mówienie**: lip-flap co 0,1–0,3 s; oczy/brwi co 0,5–1 s; głowa ±10–15°, ciało ±8–10°.
- **Scenografia**: bez konturu geometrycznego; linie krawędzi, pęknięcia, plamy i ornamenty w teksturach 512 px; posadzki z lekkim odbiciem; cienie barwione na fiolet (#220C1F–#3B0F22 wnętrza, #71606A dzień).
- **Niebo**: dzień = gradient + płaskie malowane smugi chmur (bez chmur 3D); noc = fiolet, gwiazdy, księżyc z poświatą.
- **Efekty**: bloom ognia/świec/trucizny (emisja rzuca kolor na postać), smugi światła we wnętrzach, drzazgi, dym, para, krople potu 3D, strumienie łez, płynna zmiana koloru skóry przy chorobie.
- **Przejścia**: przenikanie z ruchem (podwójna ekspozycja ~0,2 s), zasłona/kolumna w 1. planie jako wycierka, przelot przez bramę/mur.
- **Hook**: puenta lub śmierć widoczna w pierwszych 3 s, jedno ciągłe ujęcie z 3–4 zmianami kadru.
- **QA liczbowe** (`narzedzia/king_metrics.py` (kopia robocza `ref_king/a2/metrics.py`) na podglądzie): nasycenie ≥0,65; luminancja 0,28–0,38; krawędzie ≥0,12; ciemne px ≥0,08; czerwień+złoto+fiolet ≥0,6; błękit ≤0,10; ruch kamery średnio ≥5,5 px/kl. (270 px), p90 ≥12. Nie spełnia → nie renderować, wrócić do analizy.
