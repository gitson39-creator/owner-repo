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
