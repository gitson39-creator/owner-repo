# SPOSÓB „ROBLOX” (filmy w stylu Roblox) — NIE MIESZAĆ ZE SPOSOBEM „KRESKÓWKA”

Używać TYLKO, gdy użytkownik zamawia film typu Roblox (np. „In this town…”, WEATHER GIANT, ANIMAL TALK, DRAGON TOWN).
Wzorzec: „Black John” (TikTok @benzzstoriezz). Pełna analiza: `analizy/black_john_analiza.md`.
Zatwierdzone przez użytkownika: WEATHER GIANT (03.12.2026) — „jest świetnie, głos idealny, historia super ułożona”.

## 1. GŁOS ROBLOX (OSTATECZNY — NIGDY NIE ZMIENIAĆ)
- ElevenLabs: **Scruffy Duck – Energetic & Raspy, voice_id `8VJBrRk4O7tFoB5kqxa6`**
- model `eleven_v3`, stability **0.5** (Natural), similarity **0.8**
- obróbka `voiceproc.py`: **atempo ×1.23, ton BEZ ZMIAN**, skracane tylko pauzy > 0,32 s
- kilka nagrań, wybór najbardziej równego względem WEATHER GIANT (`scratchpad/vfeat.py`)
- ZAKAZ: pitch/asetrate/rubberband, innego głosu (Max, Liam, Harry — NIE), speech-to-speech
- Ten głos NIE jest głosem do sposobu „kreskówka”.

## 2. Historia (formuła wzorca)
hook w 1. zdaniu → 3 fakty → bohater i jego „moc”/cecha → incydent/wyzwanie → postacie (imię + cecha, tabliczki) → dedukcja na detalach → sprytny plan/triumf → fałszywe zwycięstwo → zwrot → osobisty cliffhanger + bass hit.
Wariant „In this town, [absurdalna zasada]… except me” → gagi → zdarzenie → eskalacja → callback-twist. Długość 1:00–1:30 (max 2:00). Zdania krótkie, 1. osoba, czas przeszły, ~235 słów/min.

## 3. Obraz
- Blender 4.2 Eevee, postacie Roblox (blokowe), twarze-naklejki (faces3), warstwowe fryzury swoop/bob, tabliczki imion z linią do głowy (fit_tag).
- Stonowane kolory (AgX, nasycenie ~0,78 grade), miękkie GI, DOF w zbliżeniach, bez przepalonych bieli.
- **Grading w KAŻDYM filmie: `eq=gamma=1.06:contrast=1.04:saturation=1.06` (+4% jasności, +4% koloru) — nie więcej.**
- Pełna scenografia (pierwszy/średni/dalszy plan zapełnione).
- **Każde ujęcie ma ruch kamery** (vlerp/drift), nigdy statyczne. Cięcie co ~1 s, obraz = dosłownie słowo lektora.
- Pionowo 1080×1920, 30 fps; w pionie: dwie głowy obok siebie ≥8 j. odległości, twarze od przodu (±45°), tabliczka nad głową dz ≥1,5.

## 4. Montaż i dźwięk
- BEZ muzyki; tylko głos + mocne SFX w zwrotach (glitch, bass hit, finałowy boom).
- fx.py: czerwone błyski 1 kl., glitch RGB, białe błyski, ściemnienia; przejścia przez obiekty.
- Napisy: 1 słowo, biała zaokrąglona czcionka z cieniem, ~78% wysokości, pop-in.
- −14 LUFS, szczyt < −1 dBFS, plik do repo < 100 MB.

## 5. Produkcja (techniczne)
- parts/*.py → `bash mk.sh` → build.py (po każdej edycji parts ZAWSZE mk.sh przed stills).
- Render: `common/q4f.sh <dir> <TAG>` (3 procesy, QSAMP=3), montaż `chain.sh` → `finish.sh`.
- Przegląd klatek co godzinę, poprawa złych ujęć (ucięte postacie, tył głowy, puste połowy kadru), usuwanie starych klatek.
- Kontener restartuje się przy bezczynności: waiter w tle (≤2 h) + send_later co 60 min.
- Świat bazowy (b_base) ma pierścień wzgórz (Hill, R 300–420 wokół (0,200)): plan postawiony poza miastem (np. y < −90) może znaleźć się WEWNĄTRZ wzgórza (zielony „sufit” w kadrze). Przy nowym planie zawsze usuwać Hill/Mtn/Cap w promieniu ~190 od niego.
- Plakietki z imieniem: bez patyczka pod spodem (fit_tag przesuwa plakietkę i patyczek przecina twarz).
- Podczas pełnego renderu (3 procesy) NIE puszczać równolegle stills — OOM zabija proces renderu (sprawdzać `dmesg`, liczyć klatki na zakres).
- Kontrolne klatki: szukać tyłu głowy, kamery wewnątrz ściany (szara pustka), filarów zasłaniających obiekt, ucięte popupy.
- tex_plane jest zwrócony do −Y: napis oglądany od +Y jest lustrzany (obrócić rot z=π); płaski na podłodze: rot x=−90°, z=π.
- Rekwizyty skalowane w park_all wracają do skali 1 — skalę (krople, żyłka) ustawiać jawnie w każdym ujęciu. Żyłka: line() ze skalą 0,045.
- Zagadkowy obiekt w kadrze → skrypt-sonda (build.py + apply(t) + lista obiektów przy punkcie/kamerze) zamiast zgadywania.
- Pion 9:16: poziome pole widzenia ~30°, więc dwie postacie stawiać w głębi (jedna za drugą), nie obok siebie.

## 6. WARIANT „RAINBOW” (od 15.12.2026, wzorzec „The RAINBOW Credit Card”) — nadpisuje pkt 2–4, gdy zamówienie dotyczy tego stylu
Pełna analiza: `analizy/rainbow_analiza.md` (karta celów §41). Plan pierwszego filmu: `analizy/rr_plan.md`.
- **Głos:** ten sam Scruffy Duck v3 (stab 0,5, sim 0,8) — ZMIENIA SIĘ tylko obróbka: pauzy ≤0,14 s, **atempo ~1,58** (cel 270–290 sł./min), EQ HPF 70 + 1,5 dB @3 kHz i @200 Hz; nadal ZERO pitch/asetrate/rubberband.
- **Historia:** „In this town, I found X…” → test przypadkiem → refren „So I [verb] the entire X” → podrzucony trop (drobny symbol na przedmiocie) → mem → władza → skala do planety → zwrot przez drobny druk → kara (dorosły z „20 ciężarówkami”) → CTA „What would you … if you found this …?” + pętla do 1. ujęcia.
- **Obraz:** jasno i biało (lum 0,66, wnętrza 0,75, sat ~0,18), materiały Roblox z drobnym szumem, okna na ulicę we wnętrzach, panele świetlne na suficie; klasyczne duże decale twarzy (bez rumieńców, bez idle); szyldy Montserrat Black.
- **Kamera: ≥65% statyczna** (to ODWROTNOŚĆ starej zasady „każde ujęcie ma ruch”), pushe liniowe ~8%/s, finał długi najazd + flara. Ujęcia mediana 0,87 s, cięcie na onsecie słowa, nowe zdanie = cięcie, tylko twarde cięcia, ZERO fx/glitchy/błysków.
- **Gagi:** podmiana szyldu (obrót/zjazd/opad), stempel, liczniki co klatkę, stosy rosnące, UI telefonu na cały kadr, rysowanie po rekwizycie, mina zmieniana na słowie-kluczu; 1 akcja na ujęcie.
- **Dźwięk:** muzyka ciągła 15–17 dB pod głosem (U1 pluck 92 BPM bez basu → twarde cięcie ~28% → U2 108 BPM z kickiem i basem), **bez SFX**, master −9 LUFS.
- **Napisy:** Montserrat ExtraBold 76 px @1080, biały, obrys 4–5 px, twardy cień dx2 dy5, środek y=62,3%, 1 słowo, małe litery, bez animacji.
- **QA vs wzorzec:** `king_metrics.py`, `kr/k12/qa/cammot.py`, `ref_rb/alive.py`, `ref_rb/cuts.py` — porównanie liczb z kartą celów; poprawki do skutku.
