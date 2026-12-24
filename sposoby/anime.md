# Sposób „ANIME” — 60–75 s anime w Blenderze (cel-shading), od 24.12.2026 (pierwszy film: an1 „Temptation of Christ”)

Darmowa ścieżka bez GPU: Blender 4.2 Eevee + cel-shading + kontur, głos ElevenLabs, muzyka numpy, efekty anime w montażu.
Nie mieszać z Roblox / KING / kreskówką. Kod wzorcowy: `narzedzia/projekty/an1/` (ac.py = rdzeń, world.py = świat i obsada, shots.py = ujęcia).

## 1. Scenariusz
- Hook 1 zdanie (0–3 s) → historia → kulminacja z okrzykiem → spokojne zakończenie. ~150–200 słów.
- **Tematy biblijne: tekst DOSŁOWNIE wg Biblii (NIV), żadnych dodanych cudów/rekwizytów/rogów/aureoli** (życzenie użytkownika: „ma to byc w 100% zgodne z biblia”). Narrator może dodać tylko 1-zdaniowy hook zgodny z treścią.

## 2. Głosy (ElevenLabs, `eleven_multilingual_v2`) — stałe dla stylu
- Narrator N = Brian `nPczCjzI2devNBz1zQrb` {stab 0.45, sim 0.8, style 0.35, boost}; obróbka: kompresor.
- Bohater/Jezus J = Joel `Xju4Klbc1r0SkckSAl5Q` {0.55, 0.8, 0.25}; obróbka: lekkie echo.
- Antagonista/szatan S = Callum `N2lVS1w4EtoT3dr4eOWO` {0.4, 0.8, 0.5}; obróbka: pitch ×0.92 (asetrate+atempo) + echo.
- `assemble.py`: cięcie ciszy, RMS 0.1 na linię, przerwy GAP między liniami → vo.wav + lines.json; ASR (faster-whisper small.en przez PCM z ffmpeg) → words.json `[słowo, t0, t1, mówca, linia]`.

## 3. Wygląd (ac.py)
- Toon: Diffuse → Shader to RGB → próg 0.32 (ColorRamp constant) → mix(cień, baza) → Emission. Kontur: odwrócona powłoka Solidify, materiał przezroczysty dla promieni cienia.
- Postać AChar: szata-tokarka do ziemi, głowa-jajo z atlasem twarzy anime (mkfaces.py: duże oczy z odblaskiem, 22 miny), włosy z kosmyków (lock), peleryna, mitenki. Fale wiatru (Wave modifier sterowany czasem).
- Niebo: gradient + słońce + malowane chmury-karty (mktex.py). Kadr 720×1280, SAMPLES 8, ~19 s/klatkę/worker (3 workery).
- Zbliżenia ZAWSZE helperem `cu(postać, dystans, side, up)` liczonym od kierunku twarzy (offsety w osiach świata dawały kamerę za głową).

## 4. Montaż (finish.py z k19 finish_king)
- Napisy 1–2 słowa, kolor wg mówcy: N biały/czarny kontur, J kremowo-złoty/brązowy kontur, S biały/karmazynowy kontur.
- Efekty per ujęcie (`shot(..., fx=...)`): speed (linie prędkości), speed_soft, vertigo, impact (2 klatki biały flash + 2 klatki negatyw + linie), title (karta tytułowa).
- Muzyka music_an.py: D-moll smyczki + chór „aah” + taiko na przejściach, rozwiązanie D-dur z dzwonkami; MUSDB −17 dB pod głosem. SFX z narzedzia/sfx (498, 2408 jako wiatr, 1492, 2345, 2903, 2405, 2350, 871). −14 LUFS.
