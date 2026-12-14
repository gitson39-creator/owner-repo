# k12 TURTLE HOUSE — runda 4 analizy (2026-12-14, 19:25 UTC)

## A. Werdykt filmu v3 (`turtle_house.mp4`, 72,48 s)

The film is **not identical** to the reference, so the loop continues.

| miara (2 kl./s, 540 px) | wzorzec | v2 | **v3** | próg §F r3 | wynik |
|---|---|---|---|---|---|
| sat | 0.712 | 0.833 | 0.662 | — | ok (−7%) |
| lum | 0.317 | 0.235 | 0.310 | 0.28–0.36 | ✅ |
| edge | 0.144 | 0.041 | **0.081** | ≥0.10 | ❌ |
| dark | 0.128 | — | 0.102 | — | ok |
| red | 0.278 | 0.387 | 0.299 | ≤0.33 | ✅ |
| gold | 0.305 | 0.106 | 0.193 | ≥0.20 | ❌ (barely) |
| purple | 0.199 | 0.113 | 0.159 | — | closer |
| skin median | 0.100 | 0.013 | 0.077 | ≥0.06 | ✅ |
| skin >3% | 84% | 31% | **69%** | ≥75% | ❌ |
| highlights | 0.140 | 0.037 | 0.113 | ≥0.08 | ✅ |
| local std | 0.079 | — | 0.049 | — | ❌ |
| edge bands (top/mid/bottom) | .090/.148/.177 | — | .036/.070/.120 | — | ❌ |

## B. Where the missing edges are (per-shot measurement: raw render vs finished film)

| ujęcie | raw | final | treść |
|---|---|---|---|
| s01 | 0.027 | 0.039 | the orb covers ~60% of the frame (rmin 0.62), a smooth red table |
| s04 | 0.032 | 0.049 | tent close-ups: flat dark hood, orb |
| s13 | 0.030 | 0.066 | hill: sky gradient + flat golden ground |
| s14 | 0.014 | 0.036 | sky only + smooth eagle and turtle |
| s15 | 0.014 | 0.028 | eagle/turtle close-ups, no feathers or scutes |
| s16 | 0.027 | 0.037 | parking: empty asphalt, cyan sky, smooth clam |
| s17 | 0.026 | 0.056 | eagle wing filling the frame (no texture) |
| s18 | 0.029 | 0.078 | camera from below → sky as background |
| s20/s21 | 0.04 | 0.05 | tent again (orb) |
| s02–s12, s19 | 0.08–0.18 | 0.12–0.25 | **already at or above the reference** |

**Conclusion:** finishing (unsharp 200) raises edge by ~1.7×, so it is not the cause. The cause is the **content** of 10 of 21 shots: large smooth surfaces (sky, orb, eagle, turtle, asphalt), which the reference does not have.

## C. Visual comparison (9 low-edge frames vs 9 reference frames of the same kind)

1. In the reference **every surface carries a pattern**: Greek-key borders, rugs with motifs, coins on the carpet, tiles, gold trim. Even the Roman legion frame is dense: hundreds of figures, tree rows, shadows.
2. Its animals and objects are not smooth plastic: things have drawn detail (flame, dust, the steam of breath).
3. There are **floating particles** (motes, sparks, glitter, dust) in front of the camera in many frames, e.g. "so strong", "are breaking", "teaching", "burns".
4. The camera almost never looks at bare sky; the background is always architecture or ground.
5. A person is in the frame in almost every frame (84%). We have long stretches with animals only (s14–s17).

## D. Repair plan for round 4 (implemented)

| # | zmiana | ujęcia |
|---|---|---|
| D1 | Feather textures (scallops with ink outlines) on the eagle, gull and pigeons | s14–s18 |
| D2 | Turtle shell: thick 16 px grooves, growth rings, 3 shades of scute; patterned plastron; spotted skin | s14–s18 |
| D3 | Ribbed clam | s16 |
| D4 | Asphalt: cracks, oil stains, arrows, yellow line | s16 |
| D5 | Parking lot: 3 lines of bunting, 6 more cars, 5 signs, 10 bollards, 3 kids watching (faces) | s16 |
| D6 | Hill: +250 stones, tufts and flowers by the seat and the rock; fence; temple ruin of 5 columns; denser grass texture | s13–s18 |
| D7 | Tent: orb light 40→18, orb emission 2.5→1.2; s01 camera 1.35 m from the orb (was 0.73) so the fortune teller shows behind it; vision segment rmin 0.75 | s01, s04, s20 |
| D8 | Fortune teller's hood with gold moons; tablecloth crimson with Greek-key bands and medallions | s01, s04, s20, s21 |
| D9 | 46 glowing dust motes in front of the lens (camera-parented, size scaled to the field of view) | all |
| D10 | s14 second segment and s18 first segment: camera above the subject (ground in the background, not sky) | s14, s18 |

## E. Gates for v4 (stricter than r3)

- edge ≥ 0.11 (film), no shot with raw edge < 0.04
- skin >3% ≥ 75%, skin median ≥ 0.07
- gold ≥ 0.20, purple ≥ 0.15, red ≤ 0.33
- lum 0.28–0.36, highlights ≥ 0.10
- visual: no frame with more than 40% bare sky or a single smooth surface
