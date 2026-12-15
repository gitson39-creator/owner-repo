# k12 TURTLE HOUSE — round 5 (v4 QA → fixes)

## v4 measurements (turtle_house_v4.mp4, 72.479 s) vs reference
| metric | v3 | v4 | ref | gate | v4 |
|---|---|---|---|---|---|
| edge | 0.081 | **0.124** | 0.144 | ≥0.11 | OK |
| edge bands p25/50/75 | .036/.070/.120 | .049/.124/.169 | .090/.148/.177 | — | better |
| sat | 0.662 | 0.664 | 0.712 | — | — |
| lum | 0.310 | 0.301 | 0.317 | 0.28–0.36 | OK |
| red | 0.299 | 0.305 | 0.278 | ≤0.33 | OK |
| gold | 0.193 | 0.196 | 0.305 | ≥0.20 | **FAIL** |
| purple | 0.159 | 0.158 | 0.199 | ≥0.15 | OK |
| skin median | 0.077 | 0.083 | 0.100 | ≥0.07 | OK |
| skin >3% | 0.69 | 0.72 | 0.84 | ≥0.75 | **FAIL** |
| hi | 0.113 | 0.112 | 0.140 | ≥0.10 | OK |

Per shot (qa/pershot.py): skin fails in s01 (1/9), s04 (2/7), s20 (0/6), s16 (6/10), s11 (10/16).

## Causes (skin-mask visualisation qa/skinmask.png)
1. The fortune teller's skin #EAC88C under the magenta tent light rendered pale/pink, outside the skin hue band 22–48° → no "face" in any tent shot.
2. Our skin hue median 27.7° vs reference 33.5° — our faces are too orange/red, the reference is yellower.
3. s04 "turned pale" mixed to full pale green-white (face disappears).
4. s20 first orbit swung behind the fortune teller (back of the hood, 'head.').

## Fixes (v5)
- FT skin → #F2C463; Aeschylus/kings/crowd/crowd heads → #F5C766 (yellower, like the reference).
- s04 pale effect at 45 % strength.
- s20 camera: orbits FTY+75 → and FTY+40, always in front of her face.
- Test stills (st5g) confirm yellow faces in the tent and front framing in s20.

## v5 result → round 6
v5 (72.479 s): edge 0.124, gold **0.201** (gate passed), faces in only 0.72 of frames (no change). Per-shot: s01 1/9, s04 2/7, s20 0/6.
Cause (qa/face.py measurement of face pixels): in the tent the face rendered at hue ~58° (yellow-white, highlight blown by charlight 22), outside the 22–48° band; sat 0.4.
The s01 vision close-up = a fully white orb (unreadable).
Fixes v6:
- L_tent charlight(0.55,22) → (0.4,14); FT skin #F0A85A (orange-yellow); pale = 50% mix towards #F2D8A0 (cream instead of grey-green).
- s01 vision: camera on her face (FTY+85), orb out of frame.
- s20 second segment FTY+85.
Test stills: face hue 39–45°, sat 0.67–0.74, skinfrac 0.040–0.045 per frame (>0.03) in s01/s20.

## v6 result (turtle_house.mp4 in repo, 1080×1920, 72.49 s, 86 MB)
| metric | v6 | ref | gate |
|---|---|---|---|
| edge | 0.124 | 0.144 | ≥0.11 ✓ |
| min raw edge per shot | 0.052 (s13) | — | ≥0.04 ✓ |
| skin >3% | 0.79 | 0.84 | ≥0.75 ✓ |
| skin median | 0.079 | 0.100 | ≥0.07 ✓ |
| gold | 0.204 | 0.305 | ≥0.20 ✓ |
| purple | 0.158 | 0.199 | ≥0.15 ✓ |
| red | 0.304 | 0.278 | ≤0.33 ✓ |
| lum | 0.301 | 0.317 | 0.28–0.36 ✓ |
| hi | 0.106 | 0.140 | ≥0.10 ✓ |
All round-4 gates passed. Remaining gaps vs reference: gold −0.10, sat −0.05, edge −0.02, purple −0.04, highlights −0.03 → round 7.

## Round 7 — grade only (no re-render): SAT 1.3→1.6, HSH 0.4→0.85, PSH 0.7→0.8, GEXP 0.95→0.9
Search on 49 sample frames: HSH raises gold and lowers red; PSH holds purple; GEXP<1 brightens.
| metric | v6 | v7 | ref |
|---|---|---|---|
| sat | 0.664 | 0.694 | 0.712 |
| lum | 0.301 | 0.321 | 0.317 |
| red | 0.304 | 0.263 | 0.278 |
| gold | 0.204 | **0.313** | 0.305 |
| purple | 0.158 | 0.177 | 0.199 |
| skin med / >3% / >8% | .079/.79/.50 | .107/.93/.61 | .100/.84/.60 |
| edge | 0.124 | 0.126 | 0.144 |
| dark | 0.118 | 0.100 | 0.128 |
| hi | 0.106 | 0.107 | 0.140 |
| locstd | 0.064 | 0.065 | 0.079 |
Colour now matches the reference. Remaining: edge/local contrast (−0.02/−0.014), highlights −0.03, low edge band 0.051 vs 0.090 (smooth areas: sky, tent).

## Round 8 (render v8, from 03:22 UTC)
v7 gaps: edge 0.126 vs 0.144; top band of the frame 0.051 vs 0.090. Per-shot top band: s13 0.010 (sunset sky), s04/s20/s21 ~0.044 (smooth tent wall), s15 0.045, s16 0.055.
A contrast test in the grade (CON 1.18/1.25) gave edge only +0.003 and cost gold → edge is content-limited, not grade-limited.
Fixes: tent.png v8 (mktex8.py: ink-outlined stars/moons in a half-drop grid, gold pinstripes, dots); s13 camera from above (ground and dressing fill the frame instead of sky). Grade = v7.

## Runda 8 — wynik v8 (2026-12-15)
Zmiany: gęstsza tkanina namiotu (mktex8), s13 kamera z góry. Grade jak v7.
| | v8 | wzorzec |
|---|---|---|
| sat | .716 | .712 |
| lum | .309 | .317 |
| edge | **.151** | .144 |
| dark | .076 | .128 |
| red / gold / purple | .269 / .322 / .163 | .278 / .305 / .199 |
| hi | .106 | .140 |
| locstd | .072 | .079 |
| edge bands | .092 .147 .181 | .090 .148 .177 |
| skin med / >3% / >8% | .108 / .94 / .64 | .100 / .84 / .60 |
Edge i pasma krawędzi = zgodne ze wzorcem. s13 top-band edge 0.010 → s13 edge 0.098.

## Runda 9 — analiza rozkładu jasności (krawędzie kadru)
Pomiar qa/vig.py (L, 135x240): wzorzec top .298 side .352 centre .450, dark side .174 dark centre .114;
v8 top .366 side .367 centre .444, dark side .109 dark centre .121.
Wniosek: wzorzec ma ciemniejszą górę i boki kadru (winieta/cienie przy krawędziach), środek identyczny.
Kontrast z pivotem 0.5 obniża lum; dodano do finish_king/gradest: CPIV (pivot kontrastu), BP (punkt czerni), VIG (winieta, środek y=0.45).
v9 = finish na klatkach v8: CON 1.25 CPIV 0.3 VIG 0.6 GEXP 0.82 (reszta jak v7).

## Runda 9/10/11 — grade na klatkach v8 (bez renderu)
| | v9 (VIG .6, CON 1.25 piv .3, G .82) | v10 (+HSH .6 PSH .88 G .85) | wzorzec |
|---|---|---|---|
| sat | .719 | .733 | .712 |
| lum | .322 | .311 | .317 |
| edge | .155 | .152 | .144 |
| dark | .095 | .112 | .128 |
| red/gold/purple | .252/.347/.161 | .264/.295/**.199** | .278/.305/.199 |
| hi | .114 | .114 | .140 |
| top/side/centre | .325/.339/.480 | .318/.331/.474 | .298/.352/.450 |
| skin med | .117 | **.068** | .100 |
v10: skóra uciekła w żółć (hue≥48: .066 vs wzorzec .008) — kontrast per-kanał przycina R=1 a G rośnie.
Poprawka: LCON=1 — kontrast na luminancji z zachowaniem odcienia + kompresja max-kanału (bez przycinania), RMUL = wzmocnienie R.
v11: LCON=1 RMUL 1.04 SAT 1.9 CON 1.2 CPIV .3 VIG .6 GEXP .8 PSH .82 HSH .85.

## v11 / v12 (finish na klatkach v8)
| | v11 (LCON) | v12 (LCON+LMIX .3, BP .05, CON 1.3, RMUL 1.06, G .77) | wzorzec |
|---|---|---|---|
| sat | .702 | .724 | .712 |
| lum | .331 | .339 | .317 |
| edge | .149 | .150 | .144 |
| dark | .128 | .129 | .128 |
| red/gold/purple | .253/.308/.183 | .239/.322/.200 | .278/.305/.199 |
| hi | .085 | .092 | .140 |
| locstd | .069 | .069 | .079 |
| top/side/centre | .287/.316/.452 | .306/.331/.459 | .298/.352/.450 |
| dark side/centre | .190/.123 | .161/.115 | .174/.114 |
| skin med (too yellow) | .118 (.015) | .124 (.014) | .100 (.008) |
v11: ciemne nasycone kolory (fioletowe szaty, nocne niebo) zgniatane do czerni (niska luminancja) → LMIX miesza luminancję z max-kanałem.
v12 = wysłana wersja. Zostaje: hi .092/.140 (brak jasnych świecących elementów: ogień, złoto, białe brody), red .239/.278, locstd.
Finish v12: OUTNAME=… BP=0.05 LMIX=0.3 LCON=1 RMUL=1.06 SAT=1.9 CON=1.3 CPIV=0.3 VIG=0.6 GEXP=0.77 MB=0.25 BLOOM=0.5 UR=1.6 UP=200 PSH=0.82 HSH=0.85

## Runda 10 — testy treści (stills A/B, grade v12)
- Rozkład hi (L>0.7) na klatkę: wzorzec q10/25/50/75/90 = .018/.052/.144/.215/.311, v12 = .015/.031/.093/.167/.278; p95 L prawie równe (.793 vs .781).
- Skład jasnych pikseli: wzorzec — połowa o niskim nasyceniu (biel/krem: brody, marmur, połysk), pomarańczowe światła (ogień) i różowo-fioletowe; v12 — prawie tylko mocno nasycony żółty.
- Czerwień wzorca to ciemny karmin (L<.3), nasza jaśniejsza.
- Ujęcia z najmniejszym hi: s11 .036 (7.8 s noc), s03 .028, s13 .027, s14 .025, s19 .034.
- GLOSS (roughness×0.45, spec 0.8): satynowy połysk widoczny, hi +.003 → odrzucone jako źródło hi.
- Mocniejsze pochodnie/księżyc/słońce (TORCHK 2.2 MOONK 2 GOLDK 1.6): hi +.014, ale dark .106→.036, edge .177→.138 → odrzucone.
- Większe bloki ścian (WALLK 0.6): wizualnie prawie bez zmian, edge .156→.136 → odrzucone.
- Bloom 1.0–1.6: hi rośnie, ale edge/dark spadają, złoto rośnie; z kompensacją gammy przewidywany błąd .62 vs .67 (v12) — za mało na nową wersję.
- HDS (rozjaśnienie najjaśniejszych do bieli): hi +.007–.010, przy .5 traci złoto.
Wniosek: statystyki obrazu v12 ≈ wzorzec; pozostała różnica hi wynika z treści scen (białe/kremowe duże jasne powierzchnie, ogień) i modelowania twarzy (cieniowanie bryły).
Opcje (domyślnie wyłączone): GLOSS_R/GLOSS_S, TORCHK/MOONK/GOLDK, WALLK (world/shots), HDS/HDT/HWT/LMIX/LCON/RMUL/BP/CPIV/VIG (finish).
- Światło postaci: FILLK .45/KEYK 1.6 oraz klucz z boku (KEYX 1.8, KEYROT) — twarze wizualnie bez zmian (płaskie przez emisję materiałów postaci), skin spada .092→.056 → odrzucone.
Stan: v12 = najlepsza wersja. Dalsze zbliżenie wymaga przebudowy treści (duże jasne kremowe/białe powierzchnie, ogień, cieniowanie bryły twarzy bez emisji).

## Runda 11 — przyczyna płaskich twarzy: MATTE=1 (od rundy 2)
kgc.soft_mat/head_mat przy MATTE=1: roughness 1, specular 0, emisja 0.35 → brak cieniowania bryły. Wzorzec: miękkie cieniowanie + połysk.
Stills A/B (6 ujęć, grade v12): MATTE=1 skin .093 hi .090 | MATTE=0 skin .065 hi .049 (twarze za ciemne) | MATTE=0 FILLK 2 KEYK 1.3 skin .081 hi .082, edge bez zmian — twarze jasne z cieniowaniem.
v13 = pełny render: MATTE=0 FILLK=2.0 KEYK=1.3 + grade v12 (start 14:44 UTC).

## Runda 12 — kamera "cały czas się kręci" (uwaga użytkownika)
Pomiar ruchu kamery (qa/cammot.py, LK flow + affine, 15 fps, mediany):
| | pan %W/s (p90) | zoom %/s | roll °/s |
|---|---|---|---|
| wzorzec | 20.8 (97.5) | 23.9 | 2.3 |
| v12 | 44.6 (148.9) | 19.6 | 4.6 |
| podgląd A: RATEK .6 WHIPA 0 PUSHK 1.6 | 27.1 (60.1) | 10.9 | 3.6 |
| podgląd B: RATEK .4 WHIPA 0 PUSHK 1.6 ZOOMK .2 | 26.4 (56.8) | 20.7 | 3.5 |
Przyczyna: ORBIT z rundy 2 — RATEK 1.9 (prędkość krążenia ×1.9) + łuk-szarpnięcie WHIPA 62° co 1.2 s wewnątrz każdego ujęcia.
Wzorzec: dominuje ciągły najazd, szarpnięcie tylko przy przejściu na nowy obiekt (to zostaje: przejścia camseq).
v13 = RATEK 0.3 WHIPA 0 PUSHK 1.6 ZOOMK 0.2 + MATTE=0 FILLK 2 KEYK 1.3 + grade v12 (start 15:26 UTC).

## Runda 13 (v13, 2026-12-15) — poprawka kamery ("kamera caly czas sie kreci")
Ustawienia: MATTE=0 FILLK=2.0 KEYK=1.3 RATEK=0.3 WHIPA=0 PUSHK=1.6 ZOOMK=0.2, grade v12.
Ruch kamery (qa/cammot.py, mediana): pan 23.5 %W/s (p90 59.4) | zoom 19.8 %/s | roll 4.0 deg/s
  wzorzec: pan 20.8 (p90 97.5) | zoom 23.9 | roll 2.3 ; v12: pan 44.6 | zoom 19.6 | roll 4.6
Kolor (145 klatek): sat .706 lum .358 edge .140 dark .116 red .233 gold .355 purple .190 hi .095 locstd .069
  skin med .151 (wzorzec .100), too yellow .015; top/side/centre .322/.335/.479
Do dalszej pętli: roll 4.0 vs 2.3, lum za wysoka (+.04), skora za duza/jasna (cieniowanie twarzy), red .233 vs .278, hi .095 vs .140.
