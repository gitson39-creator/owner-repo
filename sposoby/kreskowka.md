# SPOSÓB „KRESKÓWKA” (filmy w stylu RicksClips) — NIE MIESZAĆ ZE SPOSOBEM „ROBLOX”

Używać, gdy użytkownik zamawia film typu kreskówka (wzorzec: „Why Perfect Railroads Don't Work”, RicksClips).
Pełna analiza wzorca: `analizy/railroads_analiza.md`. Starsza analiza tego samego kanału: `ANALIZA_RICKSCLIPS.md`.

## 1. GŁOS KRESKÓWKA (≠ głos Roblox Scruffy Duck!)
- Cel (pomiar wzorca): mężczyzna ~20–30 lat, jasny, uśmiechnięty, amerykański; F0 ~197 Hz, rozpiętość ~19 półtonów, ~201 słów/min, pauzy 0,16–0,30 s.
- Klon głosu twórcy NIE (prawdziwa osoba, brak zgody). Najbliższy głos z biblioteki ElevenLabs:
  **GŁOS KRESKÓWKA = „Alloway – Expressive and Upbeat”, voice_id `0OxMUDKJ89sOQwHSDFPx`** (ustalone 03.12.2026 ~22:45 UTC)
  - model: **eleven_multilingual_v2**
  - ustawienia: **stability 0.30, similarity_boost 0.95, style 0.50, use_speaker_boost true, speed 1.15**
  - wynik vs wzorzec (resemblyzer): sim 0.882 / simFull 0.908 — NAJLEPSZY z 12 098 przeszukanych głosów i ~40 testów TTS; tempo ×1.04 (≈ wzorzec, ~207 słów/min), F0 ~179 Hz.
  - Każdy fragment generować 2× i brać ujęcie z wyższym sim (rozrzut między ujęciami ~0.01–0.02). Skrypt: `scratchpad/ref6/tts_s.py`, ocena: `scratchpad/ref6/cmp.py`.
  - Odrzucone (gorsze): Pharaoh 3 (Qziuou6kCJ2R3w53L2Zs) v3/m2, Murph, Crofty, Skylar, Supernal, Jamie, Dexter, David, Motivational Coach, Bilbop, George, Liam; Alloway v3 (0.826).
- Obróbka: BEZ przyspieszania (speed 1.15 w ElevenLabs już daje tempo wzorca). Jeśli trzeba dociąć długość: tylko atempo ≤ 1.05, nigdy zmiana tonu. Pauzy > 0,30 s skracane do ~0,25 s.
- !!! NIGDY nie używać tu głosu Roblox (Scruffy Duck 8VJBrRk4O7tFoB5kqxa6) ani jego obróbki ×1.23. I odwrotnie: Alloway NIGDY w filmach Roblox.

## 2. Historia (formuła)
- Tytuł: „Why …” / „The … Who/That …” / „How … Worked” — paradoks, nie zdradza odpowiedzi. Opis = tytuł.
- !!! (07.12, użytkownik) NIE zaczynać każdego tytułu/haka od „Why he…”. „Why” było tylko jednym przykładem z wzorca. Hak ma być RÓŻNY za każdym razem i maksymalnie zachęcający: szokujące zdanie, liczba, absurdalny fakt, kontrast („Lions ate every cow in the village. Except the ones with eyes on their butts.”). Historie mają być SZALONE / pojebane, z prawdziwym faktem w zwrocie.
- 1. zdanie = dziwne działanie bohatera bez wyjaśnienia (hak-zagadka).
- „You see,” → świat i stawka (2 zdania).
- Bezimienny bohater („he/she”), czas teraźniejszy, 3. osoba, mowa potoczna.
- Antagonista (szef/rywal) z 1–2 krótkimi kwestiami dialogowymi (krzyk, potem drwina).
- Dołek: bohater przegrywa/ośmieszony (gazety, tłum odchodzi).
- „Then … something weird happens.” → zwrot dzięki PRAWDZIWEMU zjawisku/faktowi (nie nazywać go wprost).
- Mierzalne, wizualne detale (liczby, monety, kartki, miesiące).
- Ironia (antagonista cieszy się z rzeczy, która dowodzi racji bohatera).
- „Meanwhile, …” zapowiedź katastrofy u rywala.
- Kulminacja i KONIEC W ŚRODKU AKCJI, bez morału; ostatnie zdanie łączy się z pierwszym (pętla).
- ~210–220 słów, 62–65 s.

## 3. Obraz (Blender 4.2 Eevee, LOOK 2.0, osobny projekt od Roblox)
- Postacie: płaskie rysowane 2D karty (PIL → tekstury z alfą) skierowane do kamery: biała okrągła głowa z grubym czarnym konturem, twarz 2D z wymiennymi minami (oczy kropki/łuki/kółka/spirale, grube brwi, usta kreska/uśmiech z zębami/„o”, kropla potu), rysowane włosy i kapelusze, kolorowa fasolka-tułów z detalami ubrania i konturem; ręce i nogi = cienkie czarne linie 3D z kropką na końcu (animowane). Cień na ziemi.
- Świat: stylizowany „malowany” 3D, ciepłe nasycone kolory (nasycenie ~0,48), ostre słońce, błękitne niebo z chmurami, bloom, DOF w zbliżeniach, gęste rekwizyty, teksty w świecie (gazety, transparenty, szyldy).
- Efekty jako metafory (kolor = temperatura, para z uszu, kolor zalewający twarz, iskry, dym, wybuchy).
- Kamera ZAWSZE w ruchu: najazdy, orbity, jazdy nisko przy ziemi, przeloty dronem, spadanie, przechyły; postacie wychylają się w obiektyw.
- Przejścia: przenikanie 6–7 klatek z ruchem w obu ujęciach (główne), przeloty z rampą prędkości + rozmycie ruchu, przeloty przez obiekty (okno, ściana), szarpnięcie w dół + przenikanie. Twarde cięcia rzadko.
- Mimika zmienia się 2–4× na ujęcie zgodnie ze słowami. Obraz = dosłownie słowa lektora.

## 4. Dźwięk
- Muzyka wesoła, dzwonkowa/pizzicato ~117 BPM, G-dur, gra CAŁY film, ~20 dB pod głosem (NIE „Describe It” — wzorzec ma inną; własna kompozycja w tym charakterze).
- SFX dosłowne w kluczowych miejscach (piła, młot, stukot, trzask, wybuch), ciche „whoosh” przy przejściach.
- −14 LUFS, mocna kompresja.

## 5. Napisy
- Biała gruba zaokrąglona czcionka (Nunito Black), cienki czarny obrys + miękki cień, MAŁA (~3% wysokości), 1–2 słowa z interpunkcją, wyśrodkowana na ~70% wysokości, bez animacji i kolorów.

## 6. Grading
- Zasada ogólna użytkownika (+4% jasności i koloru) dotyczyła Roblox; tu obraz z założenia jasny i nasycony jak wzorzec (jasność ~0,44, nasycenie ~0,48) — mierzyć i dopasować do wzorca.

## 7. POTOK PRODUKCJI (narzędzia — scratchpad kr/common/, kopia opisu tutaj)
1. Scenariusz `kN/script.txt` (~220 słów) → głos Alloway (2 ujęcia `vo_a/vo_b.mp3`) → `vosc.py` (ocena: podobieństwo, tempo, F0, przerwy, błędy ASR) → wybór lepszego → `pausetrim.py` (cisze >0,30 s skracane do 0,25 s, energia, nie znaczniki whispera) → ewent. atempo ≤1,04 → `vo.wav` → `asrw.py` → `words.json` (słowa + czasy).
2. Postacie: `cast.py` (głowa: fryzura/kapelusz/wąsy/rzęsy/kolor skóry; tułów: strój) → `gen_art.py` → `art/chars/<postać>_<mina>.png` (14 min). Czerwona twarz = osobna mina z `skin=(242,92,78)` (np. `k2_mayor_red`, `_redyell`).
3. Napisy w świecie: `signs.py` (`banner`, `newspaper(pic=…)` z własnym obrazkiem, `label`, `calendar`) → `kN/mktex.py` → `kN/tex/`.
4. Blender: `kb.py` (rdzeń: materiały, prymitywy, karty-postacie `Char`, `look()`, `shot()`, tryby `stills`/`frames`/`tails`, haki `POST`) + `kN/world.py` (świat) + `kN/shots.py` (ujęcia od czasów słów, granica ujęcia = start słowa − 0,05 s) → `kN/mk.sh` skleja `build.py`.
5. Testy: `kN/stills.sh "0,1,2"` (360 px, 4 próbki) → przegląd WSZYSTKICH ujęć przed renderem.
6. Render: `common/qk.sh <film> <TAG> <plik.mp4> [czekaj_na_plik napis]` — 3 procesy, klatki 720×1280 SAMPLES 8, powtarza do kompletu, potem „ogony” (7 klatek poprzedniego ujęcia dalej → przenikania z ruchem), potem `finish.py`.
7. `finish.py`: przenikania 7 klatek (wyjątki `hardcuts.json`), napisy 1–2 słowa (Nunito Black 66 px, biały + czarny obrys 7 + cień, 70% wysokości), skalowanie Lanczos do 1080×1920 + wyostrzenie, grading (nasycenie 1,12, kontrast 1,05, lekko ciepło), x264 crf 19; audio: głos + muzyka (−20 dB pod głosem) + SFX z `sfx.json` (poziom względem głosu) + **ducking** (SFX nigdy bliżej niż 7 dB od głosu, gdy lektor mówi) + kompresor + loudnorm −14 LUFS. Tryb `AUDIO_ONLY=1` do sprawdzenia miksu, `MAXF=n` do próby.
8. Muzyka: `music.py out.wav czas [napięcie_od] [ziarno] [napięcie_do]` — własna kompozycja (dzwonki + pizzicato Karplus-Strong + bas + shaker, 117 BPM, G-Em-C-D; w napięciu Em-C-Am-B).
9. SFX: Mixkit (podglądy `assets.mixkit.co/active_storage/sfx/<id>/<id>-preview.mp3`), katalog `snd4/cat.json`, pliki `snd4/sfx/s<id>.mp3`; własne syntetyczne od id 9001 (9001 = korek „pop”). Każdy film: `kN/sfx.py` → `sfx.json`; kontrola `fxcheck.py` (okna, gdzie tło zbliża się do głosu).
LEKCJE: słońce musi świecić OD STRONY KAMERY na główne fasady (inaczej front w cieniu i niebieskie podłoże od nieba); skala obiektów z `cyl/box` = wymiar/2 — przy animacji skali mnożyć bazę, nie wpisywać 1; deszcz blisko obiektywu wygląda jak słupy → `rain_cull` w POST; kamera nie może wchodzić w markizy/dachy (sprawdzać y kamery względem budynków); w kadrze 9:16 szerokość = wysokość × 0,56 — postacie trzymać blisko środka.

### Lekcje 04.12 (k3)
- `look(pos, tgt, fov)` — fov to PIONOWY kąt w stopniach: WIĘKSZY = SZERZEJ. Kadr 9:16: poziomy ≈ tan(v/2)·0.5625. Napis 8–9 m z ~12 m → fov ≈ 70.
- `sign()` domyślnie (90,0,0) patrzy na −Y. Szyld oglądany od strony +Y (fronty sklepów na południu ulicy) wymaga `rot=(90, 0, 180)`, inaczej napis jest lustrzany (błąd złapany w k2 i k3 przed renderem).
- Panorama między dwoma obiektami (szopa ↔ pałac): ruch kamery skoncentrowany w środku ujęcia `k = smooth(clamp((t/d-0.38)/0.24))`, żeby kadr nie stał na pustym tle.
- Zamglone szkło: blisko szyby `fog()` ≤ 0.15, inaczej cały kadr jest mleczny.
- Fala/woda przy kamerze na wysokości butów: niska (z-skala ~0.05), inaczej wygląda jak niebieskie pagórki.
- **Prędkość renderu (EEVEE na CPU):** ~90% czasu klatki to cienie (test: bez cieni 9 s vs 83 s). `EE.shadow_resolution_scale = 0.5` (już w `common/kb.py`) → 3–4× szybciej, różnica wizualnie zerowa (średnio 0.1–2.5/255, tylko szum tekstur). Przed długim renderem zawsze zmierzyć czas 1 klatki; jeśli >45 s — najpierw profilować (warianty TV w `k3/ptest/tb.py`).
- **Martwe końce ujęć:** `k = smooth(t/d)` ma zerową prędkość na początku i końcu → przy statycznych postaciach kadr stoi ~1 s (freezedetect). Używać `k = 0.5*t/d + 0.5*smooth(t/d)` albo dodać liniowy dryf kamery. Po renderze skanować klatki (runy ≥12 klatek z różnicą <0.3/255) i poprawiać przed wysłaniem.
