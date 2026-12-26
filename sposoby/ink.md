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
